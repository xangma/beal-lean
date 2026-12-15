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
    for pattern in ("research/NOTATION.md", "README.md", "Results.md", "proofs/*.md", "lean/*.lean", "scripts/*",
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
    for n, url in enumerate(links, 1):
        anchor = f"S{n:03d}"
        sources += [f"### {anchor}", "", f"[{link_label(url)}](<{url}>)", ""]
        if direct[url]:
            sources += ["In the records · " + ", ".join(f"[{key}]({reading_path(records[key])})"
                                                 for key in sorted(direct[url])), ""]
        if files[url]:
            sources += ["In the files · " + ", ".join(f"[{Path(f).name}](../{f})"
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
             "method, earlier inputs and limitations. The evidence link opens the proof or catalogue entry.", "",
             f"**{len(rows)} records** · {counts_text}", "",
             "The outcomes describe individual arguments. A proved implication can have extra hypotheses. "
             "An open entry marks a gap at that stage of the investigation. "
             "[OpenAI proved Beal’s conjecture](../proofs/BealComparison.md).", "",
             "“Part” means the evidence of that type checks only a step. See the [Lean guide](../lean/README.md) "
             "for statements with full formal proofs recorded. Source numbers lead to direct "
             "mentions in the record. “File” gives possible references from a related file and “method” links to "
             "a comparison with the literature. No status establishes priority.", "",
             "## Topics", ""]
    for slug, (label, _, _) in TOPICS.items():
        index.append(f"- [{label}](results/{slug}.md) ({len(groups[slug])})")
    index.append("")
    stats = Counter()
    for slug, (label, _, _) in TOPICS.items():
        entries = groups[slug]
        index += ["## " + label, "", "| Question | Outcome | Evidence | Sources |",
                  "|---|---|---|---|"]
        for row in entries:
            key = row["id"]
            question = plain(row["question"]).replace("|", "&#124;")
            path = row["source"]
            related = refs[key]
            prefix = ""
            if not related:
                extracted = files_for(row)
                related = set().union(*(refs[f] for d in ("proofs", "scripts", "lean") for f in extracted[d]))
                prefix = "file " if related else ""
            stats["file" if prefix else "direct" if related else "gap"] += 1
            cites = prefix + " ".join(f"[{a}](SOURCES.md#{a.lower()})" for a in sorted(related))
            if key in methods:
                cites = (cites + f" [method]({methods[key]})").strip()
            index.append(f"| [{question}]({reading_path(row)}) | {row['outcome']} | "
                         f"[{evidence(row)}](../{path}) | {cites or '—'} |")
        index.append("")
    index.extend([f"Source coverage includes {stats['direct']} records with direct web links, "
                  f"{stats['file']} with file leads only and {stats['gap']} without either. "
                  "See the [method review](METHODS.md) for the original gaps. None of these counts measures originality.", ""])
    return {"CLAIMS.md": index, "SOURCES.md": sources, **build_guides(rows, methods)}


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
