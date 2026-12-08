# Example: Northbridge business architecture (Phase B, with an ARB Charter and a business-only roadmap)

**Illustrative sample data only.** Northbridge Financial is fictional, and its financial-services setting is an example; `aea` itself is industry-agnostic.

- `architecture-vision.md`: a written vision used as Phase B's input. It was written before `aea-phase-a-vision` existed, so it is not in that skill's labelled template.
- `docs/aea-arb-charter-northbridge/`: an Architecture Review Board Charter of the kind `aea-preliminary` coaches as its optional step. A document only: it writes nothing to the model.
- `docs/aea-migration-plan-northbridge-business/`: a business-only Migration Plan (Phases E and F), planning capability change from the Phase B gap analysis alone, since there is no application or technology architecture yet.
- `architecture/model/`: the Phase B model, covering capabilities, value streams, ownership, motivation and gap status, plus `implementation.yaml` (3 plateaus, 4 gaps, 4 work packages, 4 deliverables, 1 milestone) and three work-package assignments appended to `business.yaml`. In v0.5 every open question was given the `owner` (a stakeholder role from the vision) that Phases E and F require; the question wording is unchanged.
- `architecture/views/`, `architecture/exports/`: rendered views and the ArchiMate Open Exchange XML.

**Results:**
- The model has 73 elements and 146 relationships (57 and 82 from Phase B).
- `check --phase b` reports 0 errors and 6 warnings. The Phase B views are byte for byte as before the roadmap was added.
- `check --phase ef` passes every Phase E/F check on the implementation layer (one `work-package-owned-pending` warning: who carries out "Verify once" follows the Identity Verification ownership dispute), and every enhanced element is on the roadmap. It also reports 6 `source-traced` errors on the Phase B Requirements and Constraints, whose free-text sources (`Architecture Vision §3`) predate the labelled source form; they are left as signed off.
- `diff --phase ef` against `views/.snapshot.json` (the model before the roadmap): 16 elements and 64 relationships added, nothing outside Phases E and F.
- The export is the checker's regression baseline: rerunning it must reproduce `archimate-model.xml` byte for byte.
- Its sources are free text, so `check --phase a` is not meant for it.

Reproduce from the repository root:

```bash
M=skills/aea/bmod-aea/scripts/aea_model.py
P=skills/aea/bmod-aea/scripts/aea-rules.yaml
R=examples/northbridge-business-architecture/architecture
uv run $M check --repository $R --rule-pack $P --phase b
uv run $M check --repository $R --rule-pack $P --phase ef
uv run $M diff --repository $R --since $R/views/.snapshot.json --phase ef
uv run $M export --repository $R --rule-pack $P --format archimate-xml
```
