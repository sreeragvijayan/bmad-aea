# Example: messy memo, Phase A to Phases E and F

**Illustrative sample data only.** Northbridge Financial and every system it names are fictional, and its financial-services setting is an example; `aea` itself is industry-agnostic.

- `ceo-memo.md`: the unstructured input to Phases A and B.
- `cio-landscape-notes.md`: the unstructured input to Phase C, a CIO's email about the systems behind onboarding.
- `infrastructure-notes.md`: the unstructured input to Phase D, the Head of Infrastructure's note on what onboarding runs on.
- `transformation-office-notes.md`: the unstructured input to Phases E and F, the Transformation Office's note on what order the work goes in.
- `docs/`: the Architecture Vision (with its review rubric) and the Statement of Architecture Work that `aea-phase-a-vision` coached, the Information Systems Architecture that `aea-phase-c-info-systems` coached, the Technology Architecture that `aea-phase-d-tech-arch` coached, and the Migration Plan that `aea-phase-ef-migration` coached. All are drafts with their open decisions listed, because the inputs leave those decisions open.
- `architecture/model/`: Phase A seeded `motivation.yaml` and `strategy.yaml`. Phase B added `business.yaml` and refined strategy. Phase C added `application.yaml`, appended one Requirement to `motivation.yaml` and six `owns` links to `business.yaml`, and changed nothing else. Phase D added `technology.yaml` and appended one Requirement and one Constraint to `motivation.yaml`, and changed nothing else. Phases E and F added `implementation.yaml` (3 plateaus, 4 gaps, 5 work packages, 5 deliverables, 3 milestones), appended one Constraint to `motivation.yaml` and three work-package assignments to `business.yaml`, and changed nothing else.
- `architecture/views/`, `architecture/exports/`: rendered views and the ArchiMate Open Exchange XML. `views/.snapshot.json` is the model as it stood before Phases E and F. `views/roadmap.md` and `views/gaps.md` show the migration plan.

**Results:**
- The model has 115 elements and 254 relationships.
- `check --phase ef` reports 0 errors and 2 `work-package-owned-pending` warnings: who builds the onboarding platform, and whether Risk or Operations runs single identity verification, are not decided, and each has an open question naming who decides. Every new or enhanced element of Phases B to D is on the roadmap.
- `check --phase d` reports 0 errors and 2 `application-served-pending` warnings: where CRM and the IDV product are hosted is not known yet, and each has an open question naming who decides.
- `check --phase c` reports 0 errors and 4 pending warnings: CRM has no owner and supports no capability yet, and Customer and Account Application hold no Phase B business information yet. Each has an open question naming who decides.
- `check --phase b` reports 0 errors and 3 `owner-pending` warnings.
- `check --phase a` reports 0 errors and 5 `measure-pending` warnings. No KPI was invented: unmeasured objectives name who owns setting the measure.
- `trace` lines up all vision labels and open decisions.
- `diff --phase ef` against the snapshot: 21 elements and 116 relationships added, nothing removed or changed, nothing outside Phases E and F.
- Archi import of the Phase C export (2026-12-02): imported, and Archi's Validator reported 0 errors. Its only warnings were the expected unused-element and unused-relationship warnings, because the export carries no diagrams.
- Archi import of the Phase D export (94 elements, 138 relationships; 2026-12-02): imported, and Archi's Validator reported 0 errors. Its only warnings were the expected "not used in a View" warnings.
- The Phase E/F relationships in `exports/archimate-model.xml` (115 elements, 254 relationships) are the ones the Phase E/F smoke model checked in Archi on 2026-12-07 (0 errors); this export itself has not been imported yet.

Reproduce from the repository root:

```bash
M=skills/aea/bmod-aea/scripts/aea_model.py
P=skills/aea/bmod-aea/scripts/aea-rules.yaml
R=examples/messy-memo/architecture
uv run $M check --repository $R --rule-pack $P --phase ef
uv run $M check --repository $R --rule-pack $P --phase d
uv run $M check --repository $R --rule-pack $P --phase c
uv run $M check --repository $R --rule-pack $P --phase b
uv run $M trace --repository $R --rule-pack $P --vision examples/messy-memo/docs/aea-architecture-vision-northbridge-onboarding/aea-architecture-vision-northbridge-onboarding.md
uv run $M diff --repository $R --since $R/views/.snapshot.json --phase ef
uv run $M export --repository $R --rule-pack $P --format archimate-xml
```
