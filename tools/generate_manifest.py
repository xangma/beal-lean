"""Generate research/manifest.json and THEOREMS.md from research/records/*.json."""

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
RECORDS_DIR = ROOT / "research" / "records"
MANIFEST_PATH = ROOT / "research" / "manifest.json"
THEOREMS_PATH = ROOT / "THEOREMS.md"
RESULTS_PATH = ROOT / "Results.md"

DIR_BUCKETS = ("proofs", "lean", "scripts", "data")


def _clean_local_path(src: str) -> str | None:
    if not src or src.startswith(("http://", "https://")):
        return None
    path_part = src.split("#", 1)[0].lstrip("./")
    return path_part or None


def _extract_files(record: dict) -> dict[str, list[str]]:
    buckets: dict[str, set[str]] = {b: set() for b in DIR_BUCKETS}
    candidates = [record.get("source", "")]
    for h in record.get("hypotheses", []):
        if "source" in h:
            candidates.append(h["source"])
    for ev in record.get("evidence", []):
        if "source" in ev:
            candidates.append(ev["source"])
    for raw in candidates:
        path = _clean_local_path(raw)
        if not path:
            continue
        top = path.split("/", 1)[0]
        if top in buckets:
            buckets[top].add(path)
    return {k: sorted(v) for k, v in buckets.items()}


def _classify_programme(rec: dict) -> str:
    rid = rec["id"]
    text = " ".join(
        [
            rid,
            rec.get("claim", ""),
            rec.get("connection", ""),
            " ".join(_extract_files(rec)["proofs"]),
        ]
    ).lower()

    if any(k in text for k in ("(3,5,p)", "(3, 5, p)", "threefivep", "3-5-p", "x^5+y^3=z^p", "x⁵+y³=z^p")):
        return "Signature (3, 5, p)"
    if any(k in text for k in ("(3,4,p)", "(3, 4, p)", "threefourp", "3-4-p", "a^4+b^3=c^p", "864a1", "864b1")):
        return "Signature (3, 4, p)"
    if any(k in text for k in ("(7,7,", "(7, 7,", "sevensevenp", "7-7-p", "7-7-n", "a^7+b^7=c")):
        return "Signature (7, 7, p) / (7, 7, n)"
    if any(k in text for k in ("(11,11,", "(11, 11,", "elevenelevenp", "11-11-p", "11-11-n", "a^{11}+b^{11}", "a^11+b^11")):
        return "Signature (11, 11, p) / (11, 11, n)"
    if any(k in text for k in ("(13,13,", "(13, 13,", "thirteenthirteenp", "13-13-p", "13-13-n", "a^{13}+b^{13}", "a^13+b^13")):
        return "Signature (13, 13, p) / (13, 13, n)"
    if any(k in text for k in ("(19,19,", "(19, 19,", "nineteennineteenn", "19-19-n", "a^{19}+b^{19}")):
        return "Signature (19, 19, n)"
    if any(
        k in text
        for k in (
            "(5,5,p)", "(5, 5, p)", "fivefivep", "5-5-p",
            "(3,3,p)", "(3, 3, p)", "3-3-p", "a^3+b^3=c^p",
            "(2,3,p)", "(2, 3, p)", "2-3-p", "a^2+b^3=c^p",
        )
    ):
        return "Signatures (5, 5, p), (3, 3, p), and (2, 3, p)"
    if any(k in text for k in ("reciprocal", "witness", "modular degree", "modular-degree", "total-failure", "total-witness")):
        return "Reciprocal Witnesses & Modular Degree"
    return "General Beal, Frey, Radical & Height Obstructions"


PROGRAMME_ORDER = [
    "Signature (3, 5, p)",
    "Signature (3, 4, p)",
    "Signature (7, 7, p) / (7, 7, n)",
    "Signature (11, 11, p) / (11, 11, n)",
    "Signature (13, 13, p) / (13, 13, n)",
    "Signature (19, 19, n)",
    "Signatures (5, 5, p), (3, 3, p), and (2, 3, p)",
    "Reciprocal Witnesses & Modular Degree",
    "General Beal, Frey, Radical & Height Obstructions",
]


def _results_section_map() -> dict[str, list[str]]:
    """Map record_id -> list of Results.md section anchors."""
    if not RESULTS_PATH.is_file():
        return {}
    mapping: dict[str, list[str]] = {}
    current_slug = None
    for line in RESULTS_PATH.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##[ \t]+(.+)$", line)
        if m:
            title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m.group(1)).strip()
            current_slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            continue
        if current_slug:
            for rid in re.findall(r"research/records/([^/)]+)\.json", line):
                mapping.setdefault(rid, [])
                if current_slug not in mapping[rid]:
                    mapping[rid].append(current_slug)
    return mapping


def _escape_table_cell(text: str, max_len: int = 200) -> str:
    flat = " ".join(text.split())
    if len(flat) > max_len:
        flat = flat[: max_len - 1].rstrip() + "…"
    return flat.replace("|", "\\|")


def build_outputs() -> tuple[str, str]:
    records_by_id: dict[str, dict] = {}
    for path in sorted(RECORDS_DIR.glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        records_by_id[rec["id"]] = rec

    # Compute transitive proved cone via depends_on and extends
    cone_ids: set[str] = {rid for rid, r in records_by_id.items() if r["outcome"] == "proved"}
    queue = sorted(cone_ids)
    while queue:
        cur = queue.pop()
        rec = records_by_id.get(cur)
        if not rec:
            continue
        for rel in rec.get("related", []):
            if rel.get("relation") in {"depends_on", "extends"}:
                target = rel["id"]
                if target in records_by_id and target not in cone_ids:
                    cone_ids.add(target)
                    queue.append(target)

    active_cone: dict[str, set[str]] = {b: set() for b in DIR_BUCKETS}
    for rid in sorted(cone_ids):
        files = _extract_files(records_by_id[rid])
        for b in DIR_BUCKETS:
            active_cone[b].update(files[b])

    # Expand active data cone by scanning active scripts and proof notes for data/* filenames
    data_dir = ROOT / "data"
    if data_dir.is_dir():
        data_names = sorted(p.name for p in data_dir.iterdir() if p.is_file())
        if data_names:
            data_pat = re.compile(
                r"(?<![A-Za-z0-9_.-])(" + "|".join(re.escape(n) for n in data_names) + r")(?![A-Za-z0-9_.-])"
            )
            for rel in sorted(active_cone["scripts"] | active_cone["proofs"]):
                p = ROOT / rel
                if p.is_file():
                    text = p.read_text(encoding="utf-8", errors="replace")
                    for name in data_pat.findall(text):
                        active_cone["data"].add(f"data/{name}")

    outcome_counts: dict[str, int] = {}
    for rec in records_by_id.values():
        o = rec["outcome"]
        outcome_counts[o] = outcome_counts.get(o, 0) + 1

    manifest_records = []
    for rid in sorted(records_by_id):
        rec = records_by_id[rid]
        files = _extract_files(rec)
        manifest_records.append(
            {
                "id": rid,
                "outcome": rec["outcome"],
                "claim": rec["claim"],
                "proofs": files["proofs"],
                "lean": files["lean"],
                "scripts": files["scripts"],
                "data": files["data"],
                "related": rec.get("related", []),
                "remaining": rec["remaining"],
            }
        )

    manifest = {
        "summary": {
            "total_records": len(records_by_id),
            "outcomes": {k: outcome_counts[k] for k in sorted(outcome_counts)},
            "active_cone_counts": {b: len(active_cone[b]) for b in DIR_BUCKETS},
        },
        "active_file_cone": {b: sorted(active_cone[b]) for b in DIR_BUCKETS},
        "records": manifest_records,
    }
    manifest_text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"

    # Build THEOREMS.md
    sec_map = _results_section_map()
    proved_recs = [records_by_id[rid] for rid in sorted(records_by_id) if records_by_id[rid]["outcome"] == "proved"]
    open_recs = [records_by_id[rid] for rid in sorted(records_by_id) if records_by_id[rid]["outcome"] == "open"]
    archive_recs = [
        records_by_id[rid]
        for rid in sorted(records_by_id)
        if records_by_id[rid]["outcome"] in {"bounded", "inconclusive", "refuted"}
    ]

    grouped: dict[str, list[dict]] = {p: [] for p in PROGRAMME_ORDER}
    for rec in proved_recs:
        grouped[_classify_programme(rec)].append(rec)

    lines = [
        "# Theorem index and historical questions",
        "",
        "Generated from [research/records](research/records/) by `tools/generate_manifest.py`. "
        "See the [archive overview](README.md) and [file index](research/manifest.json).",
        "",
        "OpenAI proved Beal’s conjecture. Here `proved` means a result under the recorded assumptions. "
        "An `open` entry identifies an argument left incomplete in this archive. "
        "Follow the record for the full claim and the scope of any Lean proof.",
        "",
        f"- **Records** · {len(records_by_id)} total — "
        f"{outcome_counts.get('proved', 0)} `proved`, "
        f"{outcome_counts.get('open', 0)} `open`, "
        f"{outcome_counts.get('bounded', 0)} `bounded`, "
        f"{outcome_counts.get('inconclusive', 0)} `inconclusive`, "
        f"{outcome_counts.get('refuted', 0)} `refuted`",
        f"- **Files used by proved records** · "
        f"{len(active_cone['proofs'])} proof notes (`proofs/`), "
        f"{len(active_cone['lean'])} Lean files (`lean/`), "
        f"{len(active_cone['scripts'])} verification scripts (`scripts/`), "
        f"{len(active_cone['data'])} data files (`data/`)",
        "",
        "## Quick verification",
        "",
        "```sh",
        "lake build",
        "uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py",
        "python3 -B tools/generate_manifest.py --check",
        "```",
        "",
        "## Results under the recorded assumptions",
        "",
    ]

    def format_links(rec: dict) -> str:
        rid = rec["id"]
        files = _extract_files(rec)
        parts = [f"[record](research/records/{rid}.json)"]
        for p in files["proofs"][:2]:
            parts.append(f"[{Path(p).name}]({p})")
        for l in files["lean"][:2]:
            parts.append(f"[{Path(l).name}]({l})")
        for s in files["scripts"][:2]:
            parts.append(f"[{Path(s).name}]({s})")
        if rid in sec_map:
            parts.append(f"[catalogue](Results.md#{sec_map[rid][0]})")
        return " · ".join(parts)

    for prog in PROGRAMME_ORDER:
        recs = grouped[prog]
        if not recs:
            continue
        lines.append(f"### {prog} ({len(recs)})")
        lines.append("")
        lines.append("| Record | Claim | Artifacts |")
        lines.append("| --- | --- | --- |")
        for rec in recs:
            rid = rec["id"]
            claim = _escape_table_cell(rec["claim"], 180)
            artifacts = format_links(rec)
            lines.append(f"| `{rid}` | {claim} | {artifacts} |")
        lines.append("")

    lines.extend([
        f"## Questions left by these methods ({len(open_recs)})",
        "",
        "| Record | Question / Target | Remaining gap | Links |",
        "| --- | --- | --- | --- |",
    ])
    for rec in open_recs:
        rid = rec["id"]
        q = _escape_table_cell(rec["question"], 140)
        rem = _escape_table_cell(rec["remaining"], 140)
        lines.append(f"| `{rid}` | {q} | {rem} | {format_links(rec)} |")
    lines.append("")

    lines.extend([
        f"## Finite checks, inconclusive tests and refutations ({len(archive_recs)})",
        "",
        "<details>",
        f"<summary>Show {len(archive_recs)} non-proved records (dead ends, refuted guesses, and finite bounds)</summary>",
        "",
        "| Record | Outcome | Claim | Links |",
        "| --- | --- | --- | --- |",
    ])
    for rec in archive_recs:
        rid = rec["id"]
        claim = _escape_table_cell(rec["claim"], 160)
        lines.append(f"| `{rid}` | `{rec['outcome']}` | {claim} | {format_links(rec)} |")
    lines.extend(["", "</details>", ""])

    theorems_text = "\n".join(lines)
    return manifest_text, theorems_text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify research/manifest.json and THEOREMS.md are up to date",
    )
    args = parser.parse_args()

    manifest_text, theorems_text = build_outputs()
    if args.check:
        stale = []
        if not MANIFEST_PATH.is_file() or MANIFEST_PATH.read_text(encoding="utf-8") != manifest_text:
            stale.append(str(MANIFEST_PATH.relative_to(ROOT)))
        if not THEOREMS_PATH.is_file() or THEOREMS_PATH.read_text(encoding="utf-8") != theorems_text:
            stale.append(str(THEOREMS_PATH.relative_to(ROOT)))
        if stale:
            sys.exit(f"Manifest out of date ({', '.join(stale)}). Run: python3 -B tools/generate_manifest.py")
        print("Manifest and THEOREMS.md are up to date.")
        return 0

    MANIFEST_PATH.write_text(manifest_text, encoding="utf-8")
    THEOREMS_PATH.write_text(theorems_text, encoding="utf-8")
    print(f"Wrote {MANIFEST_PATH.relative_to(ROOT)} and {THEOREMS_PATH.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
