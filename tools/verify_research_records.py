"""Check research records, evidence references, catalogue coverage, and repo cleanliness."""

import argparse
from functools import lru_cache
from html import unescape
import json
from pathlib import Path
import re
import subprocess
import sys
import tomllib
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator

from generate_manifest import build_outputs

ROOT = Path(__file__).resolve().parent.parent
RECORD_LINK = re.compile(r"\[[^\]\n]+\]\((?:\./|\.\./\.\./)?research/(?:records/([\w-]+)\.json|results/[\w-]+\.md#([\w-]+))\)")
HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*)")
ROOT_ALLOWLIST = {
    "README.md",
    "Results.md",
    "THEOREMS.md",
    "AGENTS.md",
    "lakefile.toml",
    "lake-manifest.json",
    "lean-toolchain",
}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def markdown_lines(path):
    """Omit fenced code while retaining the document's headings and links."""
    lines = []
    fence = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    return lines


def _extract_links_from_line(line):
    """Yield link targets from plain-prose Markdown links, ignoring code/math spans."""
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            ticks = j - i
            close = line.find("`" * ticks, j)
            if close != -1:
                i = close + ticks
                continue
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "$":
            if i + 1 < n and line[i + 1] == "$":
                close = line.find("$$", i + 2)
                if close != -1:
                    i = close + 2
                    continue
            else:
                j = i + 1
                found = -1
                while j < n:
                    if line[j] == "\\" and j + 1 < n:
                        j += 2
                        continue
                    if line[j] == "$":
                        found = j
                        break
                    j += 1
                if found != -1:
                    i = found + 1
                    continue
        if ch == "[":
            j = i + 1
            while j < n:
                if line[j] == "\\" and j + 1 < n:
                    j += 2
                    continue
                if line[j] == "`":
                    k = j
                    while k < n and line[k] == "`":
                        k += 1
                    close = line.find("`" * (k - j), k)
                    if close != -1:
                        j = close + (k - j)
                        continue
                if line[j] == "]":
                    break
                j += 1
            if j < n and line[j] == "]" and j + 1 < n and line[j + 1] == "(":
                k = j + 2
                while k < n and line[k] != ")" and not line[k].isspace():
                    k += 1
                if k < n and line[k] == ")" and k > j + 2:
                    yield line[j + 2:k]
                    i = k + 1
                    continue
        i += 1


def sections(path):
    result = {}
    title = None
    for line in markdown_lines(path):
        match = HEADING.match(line)
        if match and len(match[1]) < 3:
            title = match[2].strip() if len(match[1]) == 2 else None
            if title is not None:
                if title in result:
                    raise ValueError(f"{path.name}: duplicate section {title!r}")
                result[title] = []
        elif title is not None:
            result[title].append(line)
    return {title: "\n".join(lines) for title, lines in result.items()}


@lru_cache(maxsize=None)
def anchors(path):
    lines = markdown_lines(path)
    names = set(re.findall(r"""\b(?:id|name)=["']([^"']+)["']""", "\n".join(lines)))
    used = set()
    for line in lines:
        match = HEADING.match(line)
        if match:
            title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", match[2])
            title = unescape(re.sub(r"<[^>]+>", "", title)).strip()
            slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            number, name = 0, slug
            while name in used:
                number += 1
                name = f"{slug}-{number}"
            used.add(name)
    return names | used


def check_source(root, source):
    url = urlsplit(source)
    if url.scheme in {"http", "https"} and url.netloc:
        return
    rel = Path(unquote(url.path))
    if url.scheme or url.netloc or url.query or rel.is_absolute() or ".." in rel.parts:
        raise ValueError(f"expected a repository-relative path or web URL: {source}")
    path = (root / rel).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"missing source file: {source}")
    if url.fragment and (
        path.suffix != ".md" or unquote(url.fragment) not in anchors(path)
    ):
        raise ValueError(f"unknown Markdown anchor: {source}")


def check_root_allowlist(root):
    extra = sorted(
        p.name
        for p in root.iterdir()
        if p.is_file() and not p.name.startswith(".") and p.name not in ROOT_ALLOWLIST
    )
    if extra:
        raise ValueError(
            f"unexpected file(s) in repository root (move to proofs/, lean/, scripts/, data/, or tools/): {extra}"
        )


def check_markdown_links(root):
    md_files = [
        root / "README.md",
        root / "Results.md",
        root / "THEOREMS.md",
        root / "AGENTS.md",
        *sorted((root / "research").glob("*.md")),
        *sorted((root / "research/results").glob("*.md")),
        *sorted((root / "research/catalogue").glob("*.md")),
        *sorted((root / "research/sources").glob("*.md")),
        *sorted((root / "lean").glob("*.md")),
        *sorted((root / "proofs").glob("*.md")),
    ]
    for md_path in md_files:
        fence = ""
        in_display_math = False
        for lineno, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
            marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
            if fence:
                if marker and marker[1].startswith(fence) and not marker[2].strip():
                    fence = ""
                continue
            if marker:
                fence = marker[1]
                continue
            if line.strip() == "$$":
                in_display_math = not in_display_math
                continue
            if in_display_math:
                continue
            for target in _extract_links_from_line(line):
                url = urlsplit(target.removeprefix("<").removesuffix(">"))
                if url.scheme in {"http", "https", "mailto"}:
                    continue
                if url.scheme or url.netloc:
                    raise ValueError(f"{md_path.relative_to(root)}:{lineno}: unsupported link {target}")
                if not url.path:
                    target_path = md_path
                else:
                    rel = Path(unquote(url.path))
                    if rel.is_absolute():
                        raise ValueError(f"{md_path.relative_to(root)}:{lineno}: absolute link {target}")
                    target_path = (md_path.parent / rel).resolve()
                    if not target_path.is_relative_to(root) or not target_path.exists():
                        raise ValueError(f"{md_path.relative_to(root)}:{lineno}: broken link {target}")
                if url.fragment:
                    if target_path.suffix != ".md" or not target_path.is_file():
                        raise ValueError(
                            f"{md_path.relative_to(root)}:{lineno}: anchor on non-Markdown target {target}"
                        )
                    if unquote(url.fragment) not in anchors(target_path):
                        raise ValueError(
                            f"{md_path.relative_to(root)}:{lineno}: unknown Markdown anchor {target}"
                        )


def check_lean_registration(root):
    lakefile = tomllib.loads((root / "lakefile.toml").read_text(encoding="utf-8"))
    registered = set()
    for lib in lakefile.get("lean_lib", []):
        registered.add(lib["name"])
    for exe in lakefile.get("lean_exe", []):
        registered.add(exe.get("root", exe["name"]))
    lean_stems = {p.stem for p in (root / "lean").glob("*.lean")}
    missing = sorted(lean_stems - registered)
    if missing:
        raise ValueError(f"unregistered Lean file(s) in lean/ missing from lakefile.toml: {missing}")


def check_manifest_freshness(root):
    manifest_text, theorems_text = build_outputs()
    manifest_path = root / "research" / "manifest.json"
    theorems_path = root / "THEOREMS.md"
    if not manifest_path.is_file() or manifest_path.read_text(encoding="utf-8") != manifest_text:
        raise ValueError("research/manifest.json is out of date; run python3 -B tools/generate_manifest.py")
    if not theorems_path.is_file() or theorems_path.read_text(encoding="utf-8") != theorems_text:
        raise ValueError("THEOREMS.md is out of date; run python3 -B tools/generate_manifest.py")


def inventory(text):
    return {s for s in text.splitlines() if s.strip() and not s.startswith("#")}


def check(root, base=None):
    anchors.cache_clear()
    check_root_allowlist(root)
    check_lean_registration(root)
    check_manifest_freshness(root)
    check_markdown_links(root)
    # The diagram resolves links relative to the route tables in the offline guide.
    routes = root / "research" / "ROUTES.md"
    graph = (root / "tools" / "pathway.mmd").read_text(encoding="utf-8")
    for target in re.findall(r'^click \w+ "([^"]+)"', graph, re.M):
        if target.startswith("#"):
            if target[1:] not in anchors(routes):
                raise ValueError(f"diagram links to missing route {target}")
        else:
            dest = urlsplit(target)
            path = (routes.parent / dest.path).resolve().relative_to(root)
            check_source(root, str(path) + ("#" + dest.fragment if dest.fragment else ""))

    directory = root / "research"
    schema = json.loads((directory / "record.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    records = {}
    for path in sorted((directory / "records").glob("*.json")):
        try:
            record = json.loads(
                path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys
            )
            error = next(validator.iter_errors(record), None)
            if error:
                raise ValueError(f"{error.json_path}: {error.message}")
            if record["id"] != path.stem:
                raise ValueError("record ID must match filename")
            check_source(root, record["source"])
            for entry in [*record["hypotheses"], *record["evidence"]]:
                if "source" in entry:
                    check_source(root, entry["source"])
            records[path.stem] = record
        except ValueError as error:
            raise ValueError(f"{path.relative_to(root)}: {error}") from error
    for key, record in records.items():
        for link in record.get("related", []):
            if link["id"] == key or link["id"] not in records:
                raise ValueError(f"{key}: invalid related record {link['id']}")

    # The public archive points readers to the outcome of the search.
    comparison = "beal-statement-and-height-comparison"
    if comparison not in records:
        raise ValueError(f"missing comparison record {comparison}")
    source = records[comparison]["source"]
    if f"]({source})" not in (root / "README.md").read_text(encoding="utf-8"):
        raise ValueError(f"README needs a link to the comparison at {source}")

    legacy_path = "research/legacy-sections.txt"
    legacy = inventory((root / legacy_path).read_text())
    if base and set(base) != {"0"}:
        # The first change introducing the standard has no earlier inventory.
        git = ["git", "-C", str(root)]
        exists = subprocess.check_output(
            [*git, "ls-tree", "--name-only", base, "--", legacy_path], text=True
        )
        if exists:
            old = subprocess.check_output(
                [*git, "show", f"{base}:{legacy_path}"], text=True
            )
            added = legacy - inventory(old)
            if added:
                raise ValueError(f"new legacy exemptions since {base}: {sorted(added)}")
    catalog = {}
    pages = sorted((root / "research/catalogue").glob("*.md"))
    if not pages:
        raise ValueError("Missing catalogue pages")
    for title, body in (item for page in pages for item in sections(page).items()):
        if title in catalog:
            raise ValueError(f"Duplicate catalogue title {title}")
        if title == "Reproduce":
            continue
        ids = [raw or guide for raw, guide in RECORD_LINK.findall(body)]
        unknown = set(ids) - records.keys()
        if unknown:
            raise ValueError(f"Catalogue / {title}: unknown record {sorted(unknown)}")
        if not ids and title not in legacy:
            raise ValueError(
                f"Catalogue / {title}: new result needs a research record link"
            )
        if ids and title in legacy:
            raise ValueError(
                f"{title}: remove migrated section from the legacy inventory"
            )
        catalog[title] = ids
    stale = legacy - catalog.keys()
    if stale:
        raise ValueError(f"legacy inventory contains missing sections: {sorted(stale)}")
    return records, catalog


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--list",
        action="store_true",
        help="list result sections with record IDs or legacy status",
    )
    parser.add_argument(
        "--base",
        help="reject additions to the legacy inventory since this Git revision",
    )
    args = parser.parse_args()
    try:
        records, catalog = check(ROOT, args.base)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
    if args.list:
        for title, ids in catalog.items():
            print(f"{title}\t{', '.join(ids) if ids else 'legacy'}")
    linked = sum(bool(ids) for ids in catalog.values())
    print(
        f"{len(records)} records, {linked} catalogue sections with records, {len(catalog) - linked} legacy."
    )
