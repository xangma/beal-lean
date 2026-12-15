"""Build browsable claim and citation indexes from the archive, without network access."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
from urllib.parse import urlsplit

from generate_manifest import ROOT, RECORDS_DIR, _classify_programme, _extract_files


def topic(record):
    name = _classify_programme(record)
    if name.startswith("Signature"):
        return "Fixed signatures"
    key = record["id"] + " " + record["source"].lower()
    for label, terms in [
        ("Heights and abc", "abc|spectral|vanishing|siegel|witt|mordell|ordinary-test|height|three-power-factors"),
        ("Descent and traces", "descent|selmer|trace|twist|chabauty|conic|quartic|quintic|companion|paired"),
        ("Frey curves and modular methods", "frey|modular|representation|isogen|division|conductor|yao|elliptic|inertia"),
        ("Local and radical tests", "local|radical|witness|reciprocal|dyadic|adic|support|squarefree|prime"),
        ("Powers and identities", "power|binomial|cubic|cube|ratio|unit|factor|exponent"),
    ]:
        if re.search(terms, key):
            return label
    return "Other reductions and controls"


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
    files = defaultdict(set)
    direct = defaultdict(set)
    for row in rows:
        key = row["id"]
        for url in urls(json.dumps(row, ensure_ascii=False)):
            direct[url].add(key)
    for pattern in ("README.md", "Results.md", "proofs/*.md", "lean/*.lean", "scripts/*",
                    "research/PRIOR-ART.md", "research/DESCENT-SOURCES.md", "research/CONTEXT.md",
                    "research/README.md", "research/METHODS.md", "research/HISTORY.md",
                    "research/ROUTES.md", "research/REPRODUCE.md", "lakefile.toml"):
        for path in sorted(ROOT.glob(pattern)):
            if path.is_file():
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
            sources += ["In the records · " + ", ".join(f"[{key}](records/{key}.json)"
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
        for key in re.findall(r"\]\(records/([\w-]+)\.json\)", line):
            methods[key] = f"[method](METHODS.md#{section})"

    groups = defaultdict(list)
    for row in rows:
        groups[topic(row)].append(row)
    counts = Counter(r["outcome"] for r in rows)
    counts_text = " · ".join(f"{n} {status}" for status, n in counts.most_common())
    index = ["# Claims and investigations", "", f"**{len(rows)} records** · {counts_text}", "",
             "[OpenAI proved Beal’s conjecture](../proofs/BealComparison.md). An open entry marks a question "
             "left by a particular approach. Each question opens the full claim with its assumptions, evidence and remaining gap. "
             "Read the outcome under those assumptions. A proof of a conditional statement, a failed "
             "test and a verified identity have different implications. The topic grouping is heuristic. "
             "No outcome establishes novelty. See [the priority review](PRIOR-ART.md) and "
             "[the list of candidates](CONTEXT.md).", "",
             "The evidence column reflects each record’s own scope. “Part” means that kind of evidence "
             "only supports a step. The source column gives direct web references first. Where none are "
             "recorded, “file” gives leads from associated proof notes or code, which may discuss other "
             "claims. “Method” links to a separately researched comparison. A dash marks an outstanding gap. Follow related records "
             "for inherited dependencies.", "", "[Source index](SOURCES.md) · [Theorem index](../THEOREMS.md) "
             "· [Results](../Results.md) · [Record guide](README.md)", ""]
    for label, entries in sorted(groups.items()):
        index.append(f"- [{label}](#{label.lower().replace(' ', '-')}) ({len(entries)})")
    index.append("")
    stats = Counter()
    for label, entries in sorted(groups.items()):
        index += ["## " + label, "", "| Question and record | Outcome | Evidence | Sources |",
                  "|---|---|---|---|"]
        for row in entries:
            key = row["id"]
            question = " ".join(row["question"].split()).replace("|", "∣").replace("[", r"\[").replace("]", r"\]")
            path = row["source"]
            related = refs[key]
            prefix = ""
            if not related:
                extracted = _extract_files(row)
                related = set().union(*(refs[f] for d in ("proofs", "scripts", "lean") for f in extracted[d]))
                prefix = "file " if related else ""
            stats["file" if prefix else "direct" if related else "gap"] += 1
            cites = prefix + " ".join(f"[{a}](SOURCES.md#{a.lower()})" for a in sorted(related))
            if key in methods:
                cites = (cites + " " + methods[key]).strip()
            index.append(f"| [{question}](records/{key}.json) | {row['outcome']} | "
                         f"[{evidence(row)}](../{path}) | {cites or '—'} |")
        index.append("")
    index[4:4] = [f"Source coverage includes {stats['direct']} records with direct web links, "
                  f"{stats['file']} with file leads only and {stats['gap']} without either. "
                  "See the [method review](METHODS.md) for the original gaps. None of these counts measures originality.", ""]
    return {"CLAIMS.md": index, "SOURCES.md": sources}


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
            path.write_text(data)


if __name__ == "__main__":
    main()
