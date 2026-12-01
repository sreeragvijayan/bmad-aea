# Example: messy memo, Phase A to Phase B

**Illustrative sample data only.** Northbridge Financial is fictional, and its financial-services setting is an example; `aea` itself is industry-agnostic.

- `ceo-memo.md`: the unstructured input.
- `docs/`: the Architecture Vision (with its review rubric) and the Statement of Architecture Work that `aea-phase-a-vision` coached. Both are still drafts, with 16 open decisions, because the memo leaves those decisions open.
- `architecture/model/`: Phase A seeded `motivation.yaml` and `strategy.yaml`. Phase B then added `business.yaml` and refined strategy, with nothing removed, renamed or retyped.
- `architecture/views/`, `architecture/exports/`: rendered views and the ArchiMate Open Exchange XML.

**Results:**
- The model has 57 elements and 68 relationships.
- `check --phase b` reports 0 errors and 3 `owner-pending` warnings.
- `check --phase a` reports 0 errors and 5 `measure-pending` warnings. No KPI was invented: unmeasured objectives name who owns setting the measure.
- `trace` lines up all vision labels and open decisions.

Reproduce from the repository root:

```bash
M=skills/aea/bmod-aea/scripts/aea_model.py
P=skills/aea/bmod-aea/scripts/togaf-archimate-rules.yaml
R=examples/messy-memo-phase-a-to-b/architecture
uv run $M check --repository $R --rule-pack $P --phase b
uv run $M trace --repository $R --rule-pack $P --vision examples/messy-memo-phase-a-to-b/docs/aea-architecture-vision-northbridge-onboarding/aea-architecture-vision-northbridge-onboarding.md
uv run $M export --repository $R --rule-pack $P --format archimate-xml
```
