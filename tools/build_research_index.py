"""Build browsable claim and citation indexes from the archive, without network access."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
from urllib.parse import urlsplit

from generate_manifest import ROOT, RECORDS_DIR
from result_guide import TOPICS, build_guides, chapter, files_for, plain, reading_path


def urls(text):
    for match in re.finditer(r"""https?://[^\s<>'"`\[\]{}\\]+""", text):
        url = match[0].rstrip(".,:;*|")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1].rstrip(".,:;")
        # Keep exact anchors and versions in the source files. Merge page locators here.
        url = url.split("#")[0]
        if urlsplit(url).hostname and "." in urlsplit(url).hostname:
            yield url


def link_label(url):
    label = url.split("://", 1)[1].rstrip("/")
    if len(label) > 88:
        label = label.split("/")[0] + "/…/" + "/".join(label.split("/")[-2:])
    return label.replace("|", "%7C")


def evidence(row):
    kinds = []
    for kind, label in [("written_proof", "written"), ("lean_proof", "Lean"),
                        ("computation", "calculation"), ("counterexample", "counterexample")]:
        items = [e for e in row["evidence"] if e["kind"] == kind]
        if items:
            suffix = "" if any(e["covers"] == "claim" for e in items) else " (part)"
            kinds.append(label + suffix)
    return ", ".join(kinds) or "see record"


def outputs():
    rows = [json.loads(p.read_text()) for p in sorted(RECORDS_DIR.glob("*.json"))]
    records = {r["id"]: r for r in rows}
    files = defaultdict(set)
    direct = defaultdict(set)
    for row in rows:
        key = row["id"]
        for url in urls(json.dumps(row, ensure_ascii=False)):
            direct[url].add(key)
    for pattern in ("research/NOTATION.md", "README.md", "research/catalogue/*.md", "proofs/*.md", "lean/*.lean", "scripts/*",
                    "research/PRIOR-ART.md", "research/DESCENT-SOURCES.md", "research/CONTEXT.md",
                    "research/README.md", "research/METHODS.md", "research/HISTORY.md",
                    "research/ROUTES.md", "research/REPRODUCE.md", "lakefile.toml"):
        for path in sorted(ROOT.glob(pattern)):
            if path.is_file() and path != ROOT / "proofs/README.md":
                for url in urls(path.read_text()):
                    files[url].add(path.relative_to(ROOT).as_posix())

    links = sorted(set(direct) | set(files), key=lambda u: (urlsplit(u).netloc, u))
    refs = defaultdict(set)
    sources = ["# Sources by location", "",
               f"{len(links)} web addresses in the research records, notes, code and guides. "
               "The original files retain version and page locators. File links show where a URL occurs. "
               "Record links identify direct mentions, which can include comparisons or counterexamples.",
               "", "See [prior work](PRIOR-ART.md), [descent](DESCENT-SOURCES.md), "
               "[supplementary context](CONTEXT.md) and the separate [reading list](READING.md). "
               "The reading list is excluded from the counts. A URL inventory cannot capture every named "
               "theorem, implicit dependency or source read. Identifiers here are local to this revision.", ""]
    source_index = sources
    source_pages = {}
    destinations = {}
    for n, url in enumerate(links, 1):
        if (n - 1) % 75 == 0:
            name = f"sources/s{n:03d}.md"
            title = f"S{n:03d} to S{min(n + 74, len(links)):03d}"
            first = urlsplit(url).netloc
            last = urlsplit(links[min(n + 74, len(links)) - 1]).netloc
            span = first if first == last else f"{first} to {last}"
            source_index.append(f"- [{title}]({name}) · {span}")
            sources = [f"# Sources {title}", "", "[Source index](../SOURCES.md) · "
                       "[Results by question](../CLAIMS.md) · [Prior work](../PRIOR-ART.md)", ""]
            source_pages[name] = sources
        anchor = f"S{n:03d}"
        destinations[anchor] = f"../{name}#{anchor.lower()}"
        sources += [f"### {anchor}", "", f"[{link_label(url)}](<{url}>)", ""]
        if direct[url]:
            sources += ["In the records · " + ", ".join(f"[{key}](../{reading_path(records[key])})"
                                                 for key in sorted(direct[url])), ""]
        if files[url]:
            sources += ["In the files · " + ", ".join(f"[{Path(f).name}](../../{f})"
                                               for f in sorted(files[url])), ""]
        for item in direct[url] | files[url]:
            refs[item].add(anchor)

    methods = {}
    for line in (ROOT / "research/METHODS.md").read_text().splitlines():
        if line.startswith("## "):
            section = re.sub(r"[^\w -]", "", line[3:].strip().lower()).replace(" ", "-")
        for raw, guide in re.findall(r"\]\((?:records/([\w-]+)\.json|results/[\w-]+\.md#([\w-]+))\)", line):
            key = raw or guide
            methods[key] = f"METHODS.md#{section}"

    groups = defaultdict(list)
    for row in rows:
        groups[chapter(row)].append(row)
    counts = Counter(r["outcome"] for r in rows)
    counts_text = " · ".join(f"{n} {status}" for status, n in counts.most_common())
    index = ["# Results by question", "",
             "[What we contributed](CONTEXT.md) · [Notation](NOTATION.md) · "
             "[Proof notes](../proofs/README.md) · [Prior work](PRIOR-ART.md) · [Source index](SOURCES.md)", "",
             "Choose a topic for a survey, or follow an individual question for its full statement, assumptions, "
             "method, earlier inputs and limitations. The evidence label describes which checks are available.", "",
             f"**{len(rows)} records** · {counts_text}", "",
             "The outcomes describe individual arguments. A proved implication can have extra hypotheses. "
             "An open entry marks a gap at that stage of the investigation. "
             "[OpenAI proved Beal’s conjecture](../proofs/BealComparison.md).", "",
             "“Part” means the evidence of that type checks only a step. See the [Lean guide](../lean/README.md) "
             "for statements with full formal proofs recorded. Source numbers appear beside the corresponding "
             "statement. No status establishes priority.", "",
             "## Topics", ""]
    for slug, (label, _, _) in TOPICS.items():
        index.append(f"- [{label}](results/{slug}.md) ({len(groups[slug])})")
    index.append("")
    citations = {}
    stats = Counter()
    for slug, (label, _, _) in TOPICS.items():
        entries = groups[slug]
        index += ["## " + label, ""]
        for row in entries:
            key = row["id"]
            question = plain(row["question"]).replace("|", "&#124;")
            related = refs[key]
            prefix = ""
            if not related:
                extracted = files_for(row)
                related = set().union(*(refs[f] for d in ("proofs", "scripts", "lean") for f in extracted[d]))
                prefix = "file " if related else ""
            stats["file" if prefix else "direct" if related else "gap"] += 1
            cites = " ".join(f"[{a}]({destinations[a]})" for a in sorted(related))
            note = "Possible sources in related files" if prefix else "Sources cited in the record"
            citations[key] = f"**{note}** · {cites}" if related else ""
            index.append(f"- [{question}]({reading_path(row)}) · {row['outcome']} · {evidence(row)}")
        index.append("")
    index.extend([f"Source coverage includes {stats['direct']} records with direct web links, "
                  f"{stats['file']} with file leads only and {stats['gap']} without either. "
                  "See the [method review](METHODS.md) for the original gaps. None of these counts measures originality.", ""])
    return {"CLAIMS.md": index, "SOURCES.md": source_index, **source_pages, **build_guides(rows, methods, citations)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, lines in outputs().items():
        path = ROOT / "research" / name
        data = "\n".join(lines).rstrip() + "\n"
        if args.check:
            if not path.exists() or path.read_text() != data:
                raise SystemExit(f"Stale {name}. Run python3 -B tools/build_research_index.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(data)


if __name__ == "__main__":
    main()
