# Phase E + F model contract (amendment to the Phase C + D contract)

Approved 2026-12-07 (Chief Architect / project owner) for v0.5.0. Amends [aea-phase-c-d-model-contract.md](aea-phase-c-d-model-contract.md), whose "later phases add rule-pack data only: no model-schema change, no checker change" held through v0.4.0 and is lifted here, for the reasons and to the extent below. Everything in that contract not named here still stands.

Like that contract, this is original design work: no specification text and no specification section references. Every rule in `aea-rules.yaml` states its own `rationale` and how it was signed off (`verified_via`).

TOGAF® Phases E (Opportunities and Solutions) and F (Migration Planning) are built as one skill, `aea-phase-ef-migration`, and one rule-pack phase, `ef`: both write the same layer, and Phase F's sequencing is only checkable once Phase E's work packages exist.

## What changes beyond rule-pack data, and why

| Change | Why rule-pack data was not enough |
|---|---|
| A seventh layer, `implementation`, and its file `implementation.yaml` | The pack's `layers` list is data, but the model schema (`model-schema.yaml`, printed by `aea_model.py schema`) documents each layer file's shape, and the implementation elements need their own example. |
| Built-in views `roadmap.md` and `gaps.md` | Both order Plateaus along a `triggering` chain and place each Work Package on the first Plateau its Deliverables reach. Neither a `catalog` nor a `matrix` view can sequence or traverse two steps. |
| An optional `subject_gap` filter on `kind: related` and `kind: reaches` checks, and `max_steps` on `kind: reaches` | "Every new or enhanced element is delivered by a Work Package" needs a check limited to elements by their `gap` value, and a walk of at most two steps (Work Package to Deliverable to element, or Work Package to Gap to element) so it cannot wander through Plateaus to an unrelated Work Package; a type list and an unbounded walk cannot say it. |
| Implementation elements kept out of capability realization (`capability-map.md`), motivation traces, candidate-roadmap grouping and gap consistency | Plateau aggregation and Deliverable realization would otherwise read as architecture structure: a Plateau aggregating two capabilities would link them, and a Deliverable would appear as a capability's realizer. They plan change, so earlier phases' views and checks ignore them (found while building the messy-memo example; a regression test holds it). |
| `--phase ef` naming in help text, Vijay's `{phase}`, and the export | No code branch: `ef` is a phase key like any other. The exchange export already writes `xsi:type` as the ArchiMate type name with spaces removed (`WorkPackage`, `Deliverable`, `ImplementationEvent`, `Plateau`, `Gap`) and `Triggering` relationships; v0.5.0 adds tests that hold it to that, and no new property definitions, so earlier exports do not move. |

The two built-in views are written only when the model holds a Work Package, Plateau or Gap, so a model without Phase E/F renders exactly as before.

## Model files

| Phase | Writes | May not touch |
|---|---|---|
| E/F (v0.5.0) | `implementation.yaml`: Work Packages, Deliverables, Implementation Events, Plateaus and Gaps, and the relationships among them and from them to the core elements of Phases B-D; may append `Requirement` and `Constraint` to `motivation.yaml`, and `assignment` relationships (a Business Actor or Role assigned to a Work Package) to `business.yaml` | any existing element outside `implementation.yaml`: Phases A-D and the Preliminary Phase are signed off, and their `gap` values are the input to this phase, not its output |

`phases.ef.append_relationships` is `[{layer: business, type: assignment}]`: who carries out a Work Package lives with its source element in the Business layer. `diff --phase ef` reports anything else outside the phase.

## Elements and id prefixes

| TOGAF® entity name (`type`) | ArchiMate® element type | Prefix | Rule | Status |
|---|---|---|---|---|
| Work Package | Work Package | `wp-` | E43 | verified (practitioner review, 2026-12-07) |
| Gap | Gap | `gap-` | E44 | verified (practitioner review, 2026-12-07) |
| Plateau | Plateau | `pl-` | E45 | house-rule: ArchiMate-only, no TOGAF Content Metamodel entity |
| Deliverable | Deliverable | `dlv-` | E46 | house-rule: ArchiMate-only |
| Implementation Event | Implementation Event | `iev-` | E47 | house-rule: ArchiMate-only |

A model `Gap` element and an element's `gap` field are different things: `gap` (unchanged, enhanced, new, eliminated) records an element's baseline-to-target status in Phases B-D; a `Gap` element names one difference between two Plateaus so a Work Package can be held to closing it.

## Source form

Phase E/F cites `Migration Plan, <section>, <label>` (labels such as `WP1`, `DL1`, `PL1`, `GAP1`, `IE1`, and `MR1` / `MC1` for appended Requirements and Constraints), an earlier phase's document item, or `assumption`. As with the Phase C and D widenings, Phase A's, Phase C's and Phase D's `source_pattern` and `source_hint`, and the rule text of G10 and G18, accept `Migration Plan, <section>, <label>`, so the Requirements and Constraints Phase E/F appends pass `check --phase a`, `--phase c` and `--phase d`.

## Relationships

Smoke-test labels F1-F8. A throwaway model with one relationship per candidate, each named by its label, was exported with the checker's own exporter (`tmp/phase-ef-archi-smoke.xml`, 21 elements, 45 relationships) and imported into Archi on 2026-12-07: 0 validator errors (only the 66 unused-element and unused-relationship warnings expected of a model with no diagrams). Every candidate passed, F2k and F5d included, and entered the pack as below with `status: verified` and `verified_via: [practitioner-review, archi-import]`. Nothing ships `unverified`.

| Label | Source | Relationship | Target |
|---|---|---|---|
| F1 | Work Package | realization | Deliverable |
| F2a-F2j | Deliverable | realization | Capability, Business Service, Business Process, Application Component, Application Service, Data Object, Technology Service, Node, System Software, Artifact |
| F2k | Deliverable | realization | Plateau |
| F3a-F3j | Plateau | aggregation | the F2a-F2j targets |
| F3k-F3t | Plateau | composition | the F2a-F2j targets |
| F4 | Plateau | triggering | Plateau |
| F5a | Work Package | triggering | Work Package |
| F5b | Implementation Event | triggering | Work Package |
| F5c | Work Package | triggering | Implementation Event |
| F5d | Implementation Event | triggering | Plateau |
| F6a, F6b | Business Actor, Business Role | assignment | Work Package |
| F7a, F7b | Work Package | realization | Requirement, Constraint |
| F7c, F7d | Deliverable | realization | Requirement, Constraint |
| F8a, F8b | Gap | association | Plateau, Capability (R01 already allows; in the smoke model only to confirm the import) |

| Rule | Source | Relationship | Target | Smoke test |
|---|---|---|---|---|
| R63 | Work Package | realization | Deliverable | F1 |
| R64 | Deliverable | realization | the ten core targets of F2a-F2j | F2a-F2j |
| R65 | Deliverable | realization | Plateau | F2k |
| R66 | Plateau | aggregation, composition | the ten core targets | F3a-F3t |
| R67 | Plateau | triggering | Plateau | F4 |
| R68 | Work Package | triggering | Work Package, Implementation Event | F5a, F5c |
| R69 | Implementation Event | triggering | Work Package, Plateau | F5b, F5d |
| R70 | Business Actor | assignment | Work Package | F6a |
| R71 | Business Role | assignment | Work Package | F6b |
| R72 | Work Package | realization | Requirement, Constraint | F7a, F7b |
| R73 | Deliverable | realization | Requirement, Constraint | F7c, F7d |

Gap association with any element needs no rule of its own: R01 allows association between any two elements. F8a and F8b confirmed the import.

## Checks

`phases.ef.completeness`, all house rules:

| Rule | Check | Kind | What it holds |
|---|---|---|---|
| G37 | `source-traced` | built-in | as G05, with the Phase E/F source form |
| G38 | `question-owned` | built-in | as G14 |
| G39 | `work-package-delivers` | related | every Work Package realizes at least one Deliverable |
| G40 | `deliverable-produced` | related | every Deliverable is realized by exactly one Work Package |
| G41 | `deliverable-realizes` | related | every Deliverable realizes at least one target element or Plateau (pending with an open question) |
| G42 | `gap-between-plateaus` | related | every Gap is associated with exactly two Plateaus |
| G43 | `work-package-owned` | related | every Work Package has an Organization Unit, Actor or Role assigned to it (pending with an open question) |
| G44 | `change-delivered` | reaches, `subject_gap: [new, enhanced]`, `max_steps: 2` | every new or enhanced Phase B-D element is reached from a Work Package along realization (through its Deliverable) or association (through a Gap the Work Package is associated with); pending with an open question |

Eliminated elements are skipped by every generic check, as before; retiring one is recorded by associating it with a Gap.

`phases.ef.gap_types` is empty: implementation elements are the plan for the gaps, not subjects of the gap analysis.

## Views

- `roadmap.md` (built in): Plateaus in sequence (by `order` where set, then along `triggering`, then by name), each with what it aggregates or composes; then each Work Package under the first Plateau its Deliverables reach, with who carries it out, its Deliverables, what they realize, what triggers it and what it triggers; Implementation Events; and the new or enhanced elements no Work Package reaches yet.
- `gaps.md` (built in): each Gap with its from- and to-Plateau (by the same sequence), the elements it is associated with, and the Work Packages that close it.
- `work-packages.md` (pack `catalog`): one row per Work Package with its owner, Deliverables and triggers.

## Exchange file

Unchanged format and determinism rules. Implementation elements export as `WorkPackage`, `Deliverable`, `ImplementationEvent`, `Plateau` and `Gap`; `triggering` exports as `Triggering`. `order` is not exported (no new property definition, so v0.1-v0.4 exports stay byte-identical).
