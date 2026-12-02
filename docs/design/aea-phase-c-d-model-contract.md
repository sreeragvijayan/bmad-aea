# Phase C + D model contract

Approved 2026-12-01 (Chief Architect / project owner). Locked for v0.2.0 (Phase C), v0.3.0 (Phase D) and v0.4.0 (Preliminary). Later phases add rule-pack data only: no model-schema change, no checker change.

This contract is original design work. It carries no specification text and no specification section references. Every rule in `aea-rules.yaml` states its own `rationale` and how it was signed off (`verified_via`).

## Model files

One YAML file per ArchiMate® layer in `{architecture_repository}/model/`; the file name is the layer, and a relationship lives in the file of its source element's layer (unchanged since v0.1).

| Phase | Writes | May not touch |
|---|---|---|
| C (v0.2.0) | `application.yaml`: applications, application services, interfaces, functions and processes, **and Data Entities and data components**; may append `Requirement` and `Constraint` elements to `motivation.yaml`, and `owns` associations (Organization Unit to application) to `business.yaml` | any existing element outside `application.yaml` (Phase A drivers, goals, objectives, stakeholders and principles included); strategy, business, technology |
| D (v0.3.0) | `technology.yaml`; may append `Requirement` and `Constraint` to `motivation.yaml` | as C, plus `application.yaml` |
| Preliminary (v0.4.0) | `motivation.yaml`: Principles, as any other motivation element (optionally `attributes: {principle_scope: architecture}`) | everything else |

Data has no file of its own: data entities sit with the applications in the Application layer, so a `data.yaml` would need a layer outside the exchange format's set. `diff --phase <p>` enforces the table through the phase's `layers`, `types`, `append_only` and `append_relationships` in the rule pack (`added_outside_phase`, `changed_outside_phase`, `relationships_outside_phase`; `changed` uses a per-element digest, so a reworded description counts). Snapshots record relationships from v0.2.0; a diff against an older snapshot reports elements only.

Each phase's `source_pattern` and `source_hint` set the form an in-phase element's `source` takes: Phase A cites `Architecture Vision, <section>, <label>`; Phase C cites `Information Systems Architecture, <section>, <label>` or a vision item; both accept `assumption`. A Requirement or Constraint a later phase appends to motivation cites that phase's document, which Phase A's pattern accepts. This widening of Phase A's pattern (G10) was accepted on 2026-12-02 so `check --phase a` stays clean once Phase C appends. Phase D (v0.3.0) extends it the same way, adding its own document's citation form to Phase A's `source_pattern` and `source_hint` and to G10's rule text, so the Requirements and Constraints it appends pass Phase A's check too.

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

In the pack (v0.4.0):
- R34 Application Service serving Business Process, Function, Role or Actor; R35 Application Component realization Capability or Application Service; R36 Data Object realization Business Object; R37 Technology Service serving Application Component; R38 Node composition or aggregation System Software.
- R39–R41 Application Component, Function or Process access Data Object (practitioner review, 2026-12-01).
- R42–R52 (2026-12-02), each `verified_via: [practitioner-review, archi-import]`:

| Rule | Source | Relationship | Target | Archi smoke test |
|---|---|---|---|---|
| R42 | Application Component | assignment | Application Function, Application Process | T1a, T1b |
| R43 | Application Function | realization | Application Service | T2a |
| R44 | Application Process | realization | Application Service | T2b |
| R45 | Application Component | composition | Application Interface | T3 |
| R46 | Application Interface | assignment | Application Service | T4 |
| R47 | Application Service | serving | Application Component, Function, Process | T5a–T5c |
| R48 | Application Component | flow | Application Component | T6 |
| R49 | Application Component (physical) | realization | Application Component (logical) | T8a |
| R50 | Application Component | realization | Requirement, Constraint | T9a, T9b |
| R51 | Application Service | realization | Requirement, Constraint | T9c, T9d |
| R52 | Data Object | realization | Requirement, Constraint | T9e, T9f |

The generic R01–R05 (association; same-type specialization, composition, aggregation; influence into motivation) cover the rest, including any core element influencing a Principle and a physical data component specializing the Data Entity it stores (R02).

**How a relationship is signed off.** Practitioner review by the Chief Architect, then a local round trip: a throwaway model using the relationship is exported with the checker's own exporter, imported into Archi and run through its validator. Only then does it enter the pack at the next free R id with `status: verified`, `verified_via: [practitioner-review, archi-import]` and a one-sentence `rationale`; until then the checker reports it as "not in rule pack", and nothing ships `unverified`.

**Left out, and why.**
- Data Object realization Data Object (T8c): the Archi validator flagged it. A physical data component specializes its logical Data Entity instead (R02, which T8d confirmed).
- Application Function or Process realization Business Process or Business Function (T7a–T7d): excluded by house policy. Phase C shows an application supporting business behaviour through the Application Service that serves it (R43/R44, then R34), which keeps one route from applications to the business layer and leaves automation design to solution architecture.

**Pending for Phase D (v0.3.0)**, signed off the same way:

| # | Source | Relationship | Target | Intent |
|---|---|---|---|---|
| D1 | Node, Device, System Software | assignment | Technology Function, Artifact | what a platform runs or holds |
| D2 | Technology Function; Node, System Software | realization | Technology Service | what delivers a technology service |
| D3 | Artifact | realization | Data Object, Application Component | the deployable form of data and applications |
| D4 | Communication Network, Path | association | Node, Device | how platforms connect |
| D5 | Node | composition, aggregation | Device | the devices a node is built from (extends R38) |

**Principles.** A core element that realizes a Requirement or Constraint (R50–R52) reaches a Principle through R15 and R16; influence on a Principle needs nothing new (R05). The Preliminary Phase therefore only adds Principles.

## Checks, views and gap types

A phase's completeness checks are rule-pack data. A check with no `kind` is built into the checker (`source-traced`, `question-owned`, the Phase A and B checks). `kind: related` (each `subject` has `min`..`max` relationships of a type to or from `other`, optionally with a `label`) and `kind: reaches` (each `subject` reaches an `anchors` element along `along` steps) are configured entirely in the pack; `pending: true` turns a failure with an open question about the element into a `<check>-pending` warning. Phase C uses G18–G25 (G25: every Application Interface composed by exactly one Application Component) and forbids G16, G17 and G26–G29 (an Application Function or Process realizing a Business Process or Function; the message names the route through a service); Phase D's (every Node hosts something, every Technology Service realized, every Application Component served) are expressible in the same two kinds.

Views are the pack's top-level `views` section, apart from the rules: `catalog` or `matrix`, each written only when the model holds an element of its `rows` types. Gap types are `phases.<p>.gap_types`. Phase D adds its views and gap types as data.

## Exchange file

ArchiMate® 3.2 Model Exchange File Format, namespace `http://www.opengroup.org/xsd/archimate/3.0/` (unchanged; the namespace is an interoperability identifier). `xsi:type` is the element type name without spaces (`ApplicationComponent`, `ApplicationService`, `ApplicationInterface`, `ApplicationFunction`, `ApplicationProcess`, `DataObject`; for D `Node`, `Device`, `SystemSoftware`, `TechnologyService`, `CommunicationNetwork`, `Path`, `Artifact`, `TechnologyInterface`, `TechnologyFunction`). An `access` relationship with `access: read | write | readwrite | access` gets `accessType="Read | Write | ReadWrite | Access"`; with none, the attribute is left out and the access mode is unstated.

Determinism: elements sorted by id; relationships by (source, type, target, label, access), identified by the first 12 hex digits of the SHA-1 of `source|type|target|label`, plus `|access` only when an access mode is set (so v0.1 identifiers do not move), with a counter on collision; fixed property definitions; two-space indent; LF only; no paths. Every file `aea_model.py` writes (views, report, snapshot, export) is LF on every platform, and the check report names the rule pack by file name only.
