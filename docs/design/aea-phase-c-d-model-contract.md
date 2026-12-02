# Phase C + D model contract

Approved 2026-12-01 (Chief Architect / project owner). Locked for v0.2.0 (Phase C), v0.3.0 (Phase D) and v0.4.0 (Preliminary). Later phases add rule-pack data only: no model-schema change, no checker change.

This contract is original design work. It carries no specification text and no specification section references. Every rule in `aea-rules.yaml` states its own `rationale` and how it was signed off (`verified_via`).

## Model files

One YAML file per ArchiMate® layer in `{architecture_repository}/model/`; the file name is the layer, and a relationship lives in the file of its source element's layer (unchanged since v0.1).

| Phase | Writes | May not touch |
|---|---|---|
| C (v0.2.0) | `application.yaml`: applications, application services, interfaces, functions and processes, **and Data Entities and data components**; may append `Requirement` and `Constraint` elements to `motivation.yaml` | any existing element outside `application.yaml` (Phase A drivers, goals, objectives, stakeholders and principles included); strategy, business, technology |
| D (v0.3.0) | `technology.yaml`; may append `Requirement` and `Constraint` to `motivation.yaml` | as C, plus `application.yaml` |
| Preliminary (v0.4.0) | `motivation.yaml`: Principles, as any other motivation element (optionally `attributes: {principle_scope: architecture}`) | everything else |

Data has no file of its own: data entities sit with the applications in the Application layer, so a `data.yaml` would need a layer outside the exchange format's set. `diff --phase <p>` enforces the table through the phase's `layers`, `types` and `append_only` in the rule pack (`added_outside_phase`, `changed_outside_phase`; `changed` uses a per-element digest, so a reworded description counts).

## Elements and id prefixes

Ids stay kebab-case and unique across the repository; prefixes are convention, not checked.

| Phase | TOGAF® entity name (`type` in the YAML) | ArchiMate® element type | Prefix | Rule |
|---|---|---|---|---|
| C | Logical Application Component, Physical Application Component | Application Component | `app-` | E24, E25 |
| C | Information System Service | Application Service | `asvc-` | E26 |
| C | Application Interface | Application Interface | `aif-` | E34 (house rule; named channels only) |
| C | Application Function | Application Function | `afn-` | E35 (house rule) |
| C | Application Process | Application Process | `aproc-` | E36 (house rule; named only) |
| C | Data Entity | Data Object | `data-` | E23 |
| C | Logical Data Component, Physical Data Component | Data Object | `dcmp-` | E32, E33 (house rule) |
| D | Technology Service | Technology Service | `tsvc-` | E27 |
| D | Logical Technology Component | System Software | `sys-` | E28 (mapping kept) |
| D | Physical Technology Component | Node | `node-` | E29 (mapping kept) |
| D, reserved | Device, Communication Network, Path, Artifact, Technology Interface, Technology Function | same | `dev-` `net-` `path-` `art-` `tif-` `tfn-` | next free E ids in v0.3.0 |

Rule ids are not reserved in advance: they are never reused, so each phase takes the next free number when it adds an entry.

## Relationships

In the pack now (v0.4.0): R34 Application Service serving Business Process, Function, Role or Actor; R35 Application Component realization Capability or Application Service; R36 Data Object realization Business Object; R37 Technology Service serving Application Component; R38 Node composition or aggregation System Software; **R39–R41 Application Component, Function or Process access Data Object** (practitioner review, 2026-12-01). The generic R01–R05 (association; same-type specialization, composition, aggregation; influence into motivation) cover the rest, including any core element influencing a Principle.

**Pending practitioner sign-off and local Archi import verification.** None of these is in the pack, and none ships `unverified`; until one is signed off the checker reports it as "not in rule pack". Each is signed off by (1) practitioner review by the Chief Architect and (2) a local round trip: a small model using the relationship, exported with `aea_model.py export --format archimate-xml`, imported into Archi without warnings and re-exported unchanged. It then enters the pack at the next free R id with `status: verified`, `verified_via: practitioner-review` or `archi-import`, and a one-sentence `rationale`.

| # | Phase | Source | Relationship | Target | Intent |
|---|---|---|---|---|---|
| 1 | C | Application Component | assignment | Application Function, Application Process | which application performs a function or process |
| 2 | C | Application Function, Application Process | realization | Application Service | what delivers an application service |
| 3 | C | Application Component | composition | Application Interface | the channels an application exposes |
| 4 | C | Application Interface | assignment | Application Service | which channel offers which service |
| 5 | C | Application Service | serving | Application Component, Function, Process | application-to-application dependencies |
| 6 | C | Application Component | flow | Application Component | the application communication view |
| 7 | C | Application Function, Application Process | realization | Business Process, Business Function | business behaviour an application automates |
| 8 | C | Application Component (physical) | realization | Application Component (logical) | which product realizes a logical application |
| 9 | C | Application Component, Application Service, Data Object | realization | Requirement, Constraint | Requirement/Constraint realization |
| 10 | D | Node, Device, System Software | assignment | Technology Function, Artifact | what a platform runs or holds |
| 11 | D | Technology Function; Node, System Software | realization | Technology Service | what delivers a technology service |
| 12 | D | Artifact | realization | Data Object, Application Component | the deployable form of data and applications |
| 13 | D | Communication Network, Path | association | Node, Device | how platforms connect |
| 14 | D | Node | composition, aggregation | Device | the devices a node is built from (extends R38) |

**Principles.** A core element that realizes a Requirement or Constraint (row 9, once signed off) reaches a Principle through R15 and R16, already in the pack; influence on a Principle needs nothing new (R05). The Preliminary Phase therefore only adds Principles.

## Checks, views and gap types

A phase's completeness checks are rule-pack data. A check with no `kind` is built into the checker (`source-traced`, `question-owned`, the Phase A and B checks). `kind: related` (each `subject` has `min`..`max` relationships of a type to or from `other`, optionally with a `label`) and `kind: reaches` (each `subject` reaches an `anchors` element along `along` steps) are configured entirely in the pack; `pending: true` turns a failure with an open question about the element into a `<check>-pending` warning. Phase C uses G18–G24; Phase D's (every Node hosts something, every Technology Service realized, every Application Component served) are expressible in the same two kinds.

Views are the pack's top-level `views` section, apart from the rules: `catalog` or `matrix`, each written only when the model holds an element of its `rows` types. Gap types are `phases.<p>.gap_types`. Phase D adds its views and gap types as data.

## Exchange file

ArchiMate® 3.2 Model Exchange File Format, namespace `http://www.opengroup.org/xsd/archimate/3.0/` (unchanged; the namespace is an interoperability identifier). `xsi:type` is the element type name without spaces (`ApplicationComponent`, `ApplicationService`, `ApplicationInterface`, `ApplicationFunction`, `ApplicationProcess`, `DataObject`; for D `Node`, `Device`, `SystemSoftware`, `TechnologyService`, `CommunicationNetwork`, `Path`, `Artifact`, `TechnologyInterface`, `TechnologyFunction`). An `access` relationship with `access: read | write | readwrite | access` gets `accessType="Read | Write | ReadWrite | Access"`; with none, the attribute is left out and the access mode is unstated.

Determinism: elements sorted by id; relationships by (source, type, target, label, access), identified by the first 12 hex digits of the SHA-1 of `source|type|target|label`, plus `|access` only when an access mode is set (so v0.1 identifiers do not move), with a counter on collision; fixed property definitions; two-space indent; LF only; no paths. Every file `aea_model.py` writes (views, report, snapshot, export) is LF on every platform, and the check report names the rule pack by file name only.
