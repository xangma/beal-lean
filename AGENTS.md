# Research records

For each substantive result, failed investigation or change of direction, add or update a record in [research/records](research/records/) in the same change as the supporting work. Follow the [record guide](research/README.md) and [schema](research/record.schema.json). Routine editorial and tooling changes need no research record.

- State the precise question, quantifiers, hypotheses, candidate claim and what it would settle for Beal. Identify which assumptions the equation supplies and which the investigation adds.
- Record the method, finite domain where relevant, observed outcome, evidence and remaining gap. Give the exact scope of each written proof, Lean declaration, calculation or counterexample. A universal claim needs evidence covering that claim.
- Keep a stable ID for the same question and claim. Give a materially different claim a new ID, link it to its predecessor, and preserve the earlier evidence.
- Link the active question under `README.md` → `Current direction` to its record. Link each new or substantively revised result in `Results.md` to its record. Migrate a legacy section when its mathematical content changes.
- Before handoff or publication, run `uv run --with-requirements research/requirements.txt python -B verify_research_records.py` and the checks relevant to the mathematical claim. An environment with `jsonschema` installed can run the Python command directly. Include the record ID, outcome, evidence checked and remaining gap in the handoff.
