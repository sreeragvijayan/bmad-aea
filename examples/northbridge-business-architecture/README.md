# Example: Northbridge business architecture (Phase B)

**Illustrative sample data only.** Northbridge Financial is fictional, and its financial-services setting is an example; `aea` itself is industry-agnostic.

- `architecture-vision.md`: a written vision used as Phase B's input. It was written before `aea-phase-a-vision` existed, so it is not in that skill's labelled template.
- `architecture/model/`: the Phase B model, covering capabilities, value streams, ownership, motivation and gap status.
- `architecture/views/`, `architecture/exports/`: rendered views and the ArchiMate Open Exchange XML.

**Results:**
- The model has 57 elements and 82 relationships.
- `check --phase b` reports 0 errors and 6 warnings.
- The export is the checker's regression baseline: rerunning it must reproduce `archimate-model.xml` byte for byte.
- Its open questions predate the `owner` field and its sources are free text, so it is judged by Phase B's checks only. `check --phase a` is not meant for it.

Reproduce from the repository root:

```bash
M=skills/aea/bmod-aea/scripts/aea_model.py
P=skills/aea/bmod-aea/scripts/togaf-archimate-rules.yaml
R=examples/northbridge-business-architecture/architecture
uv run $M check --repository $R --rule-pack $P --phase b
uv run $M export --repository $R --rule-pack $P --format archimate-xml
```
