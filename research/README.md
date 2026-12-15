# Research records

[All claims](CLAIMS.md) · [Credits and candidates](CONTEXT.md) · [Prior work](PRIOR-ART.md) · [Descent](DESCENT-SOURCES.md) · [Sources](SOURCES.md) · [Reading](READING.md)

After editing a record or changing citations, run `python3 -B tools/generate_manifest.py` and `python3 -B tools/build_research_index.py` from the repository root. Both accept `--check`. The second script generates the claim and URL indexes offline. Edit the underlying records or cited files to correct an entry. Keep the manually curated reading list separate from proof citations.

The [results catalogue](../Results.md) and [theorem index](../THEOREMS.md) link to readable statements. Each statement links to its versioned JSON record. This is an archive. “Open” records where a method stopped, even if a later theorem settled the original problem. Each record describes one mathematical claim or question at its stated scope. The detailed mathematics stays in the existing proof notes and certificates.

## Editing the reader guides

Edit detailed arguments in the [catalogue chapters](catalogue/). Each section links to its records. The [catalogue index](../Results.md), [question index](CLAIMS.md), [topic pages](results/abc.md), [source index](SOURCES.md), [Lean guide](../lean/README.md) and [proof guide](../proofs/README.md) are generated. Edit the underlying record to correct a statement, assumption or evidence description. Put editorial comparisons with prior work in `research/contributions.json` under the stable record ID. The topic introductions and assignment of proof families live in `tools/result_guide.py`. Keep existing topic paths and record anchors stable.

Link readers to `research/results/TOPIC.md#record-id`. Each entry links back to its JSON source. Run `python3 -B tools/generate_manifest.py` and `python3 -B tools/build_research_index.py` when changing the records. Both accept `--check`.

## Write a record

1. Copy the closest [open question](records/force-forbidden-base-divisor.json), [mixed written and formal proof](records/frey-forbidden-base-divisors.json), [bounded computation](records/cohn-first-two-doublings.json), [refuted claim](records/height-bound-without-power-hypotheses.json) or [inconclusive investigation](records/three-designated-exponents.json). Save it as `research/records/<id>.json` with the same ID inside. IDs are lower-case words separated by hyphens.
2. Write the question and the quantified claim. In `hypotheses`, use `setting` for the objects or defining assumptions, `reported` for an input result with a cited source, and `extra` for a restriction added by this argument. In `connection`, name the family of counterexamples excluded or the proof obligation discharged. In `remaining`, state the missing implication or cases.
3. Describe the method and enter the outcome and supporting evidence. Mark evidence that covers the stated claim with `covers: claim` and evidence for an intermediate step or control with `covers: support`. For a refutation, claim coverage means the witness or argument refutes the quantified claim under its own hypotheses.
4. Use the same ID as evidence accumulates on a claim. Preserve earlier bounds, witnesses and proof scope in its evidence or linked records. Give a changed claim a new ID and link it with `related`. Relations point **from the new record to the earlier record**. For instance, `depends_on` names a prerequisite, while `supersedes` identifies a replaced formulation. Each record can be cited at a particular Git commit.
5. Keep the root README focused on the outcome and link to the [comparison](../proofs/BealComparison.md). In each new or substantively revised results section, link the applicable records with descriptive labels. One section can cover several claims with different outcomes.

## Evidence and outcomes

| Outcome | Evidence required |
| --- | --- |
| `open` | A precise target and remaining question. Supporting results or controls can be attached as they become available. |
| `proved` | A written proof or Lean proof covering the entire stated claim under the recorded hypotheses. Identify any formalized sublemmas separately. |
| `refuted` | An admissible counterexample with its values, or a written or formal proof of the claim’s negation. State which hypotheses the witness satisfies. |
| `bounded` | A reproducible calculation with its exact input range, command and observed result. Phrase the claim with that finite scope. |
| `inconclusive` | A source for what was attempted and the specific reason it left the question unresolved. Include any bounds or controls used. |

Each evidence item names an artifact and describes what it establishes. Use paths relative to the **repository root**, optionally with a Markdown section anchor, or an external HTTP(S) URL. For Lean evidence give the qualified declaration and checking command. For computations give the domain, the root-relative replay command and inputs sufficient to reproduce the run. Record external data versions or hashes, and tool versions or seeds when the outcome depends on them.

`based_on` can pin the source revision used to frame the question. An evidence item’s `revision` identifies the commit at which its check was reported. Evidence introduced alongside a record can cite a path in the same Git tree. Both revision fields take full commit IDs when supplied. The repository [schema](record.schema.json) uses version 2. The earlier experimental format recorded individual generated search runs. Such runs can be cited as evidence for a research record.

## Validate and find records

From the repository root, run the following command with Python 3.10+ in an environment containing [the dependency](requirements.txt).

```sh
python3 -B tools/verify_research_records.py
```

With uv, a fresh checkout can validate in one command.

```sh
uv run --with-requirements research/requirements.txt python -B tools/verify_research_records.py
```

Append `--list` to list every results section alongside its record IDs or legacy status. The check verifies the schema, local source paths and Markdown anchors, record relationships, the link to the comparison and catalogue coverage. It reads the evidence metadata. Run the recorded mathematical commands separately when checking a result.

Every historical section of the [results catalogue](../Results.md) links to its structured records. The records cite the original proofs and computation logs with their stated scope. The [legacy inventory](legacy-sections.txt) is empty. Add new findings directly in the standard format. CI checks that no new result enters the legacy inventory.

## Interactive map

[Browse the route tables](ROUTES.md#route-status) or download `beal-pathway` from a [successful build](https://github.com/xangma/beal-lean/actions/workflows/pathway.yml) and open `index.html`. The map works offline. Its evidence links point to the corresponding GitHub revision.

To build locally, install Pandoc and Mermaid CLI (`mmdc`) and run `./tools/build-pathway.sh` from the repository root. Open `_site/index.html`. The script also accepts an output path. The [tables](ROUTES.md) and [diagram source](../tools/pathway.mmd) are separate so readers can browse the tables without rendering the entire graph.
