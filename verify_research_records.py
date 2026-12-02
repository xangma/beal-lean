"""Check research records, evidence references, the active question and catalogue coverage."""

import argparse
from functools import lru_cache
from html import unescape
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
RECORD_LINK = re.compile(r"\[[^\]\n]+\]\((?:\./)?research/records/([^/)]+)\.json\)")
ACTIVE_LINK = re.compile(
    r"\[Research record\]\((?:\./)?research/records/([^/)]+)\.json\)"
)
HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*)")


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


def inventory(text):
    return {s for s in text.splitlines() if s.strip() and not s.startswith("#")}


def check(root, base=None):
    anchors.cache_clear()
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

    active = sections(root / "README.md").get("Current direction", "")
    question = re.search(r"^###\s+(.+)$", active, re.M)
    active_ids = ACTIVE_LINK.findall(active)
    if not question or len(active_ids) != 1 or active_ids[0] not in records:
        raise ValueError(
            "README Current direction needs a question and one [Research record] link"
        )
    if records[active_ids[0]]["question"] != question[1].strip():
        raise ValueError(f"active question differs from record {active_ids[0]}")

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
    for title, body in sections(root / "Results.md").items():
        if title == "Reproduce":
            continue
        ids = RECORD_LINK.findall(body)
        unknown = set(ids) - records.keys()
        if unknown:
            raise ValueError(f"Results.md / {title}: unknown record {sorted(unknown)}")
        if not ids and title not in legacy:
            raise ValueError(
                f"Results.md / {title}: new result needs a research record link"
            )
        if ids and title in legacy:
            raise ValueError(
                f"{title}: remove migrated section from the legacy inventory"
            )
        catalog[title] = ids
    stale = legacy - catalog.keys()
    if stale:
        raise ValueError(f"legacy inventory contains missing sections: {sorted(stale)}")
    return records, active_ids[0], catalog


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
        records, active, catalog = check(ROOT, args.base)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
    if args.list:
        for title, ids in catalog.items():
            print(f"{title}\t{', '.join(ids) if ids else 'legacy'}")
    linked = sum(bool(ids) for ids in catalog.values())
    print(
        f"{len(records)} records, {linked} catalogue sections with records, {len(catalog) - linked} legacy. Active record: {active}"
    )
