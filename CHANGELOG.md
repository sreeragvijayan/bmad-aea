# Changelog

## 0.4.0 - 2026-12-05

Preliminary Phase: Architecture Principles (principles only).

- **New skill `aea-preliminary`.** Coaches an Architecture Principles document (new template `aea-architecture-principles`) through `bmad-facilitate`: each principle's statement, rationale and implications, precedence between principles, and who grants dispensations. It then writes each principle as a `Principle` in `motivation.yaml`, with `id` prefix `pr-`, a `source` of `Architecture Principles, <section>, PR<n>` (or the vision principle it restates, or `assumption`), and optionally `attributes: {principle_scope: architecture}` for principles that govern architecture work. It writes nothing else and changes no Phase A to D element. Enterprise-wide principles are kept apart from the principles an Architecture Vision states for one initiative; design principles for a single system go to Winston.
- Vijay: new `PR` menu item; `{phase}` is `preliminary` when only `motivation.yaml` exists; `RC` and `EX` offer `PR`; `GA` offers the next phase when only principles exist. The Preliminary Phase comes first when the enterprise has no agreed principles, but does not block Phase A.
- Rule pack 0.6.0 (139 rules: 90 verified, 49 house rules, 0 unverified). New phase `preliminary` (Motivation layer, Principle type only). G35-G36: Preliminary source tracing and question ownership (house rules). No new element or relationship rule: Principle (E08) and its links (R01-R05, R14-R16) were already in the pack. Phase A's `source_pattern`, `source_hint` and G10 accept `Architecture Principles, <section>, PR<n>`, so `check --phase a` stays clean once the Preliminary Phase has written.
- One view: `principles.md`, a catalog of every Principle with its source, the goals and outcomes it protects and the requirements and constraints that serve it.
- `examples/northbridge-business-architecture` gains the rendered `views/principles.md` for its two vision principles; its other views and its export are unchanged byte for byte.
- No checker logic or model schema change: the Preliminary Phase is rule-pack data. Framework tailoring and metamodel extensions (such as Capability Instance or Policy) are deferred. Module version 0.4.0; routing knows the Preliminary Phase.

## 0.3.0 - 2026-12-02

Phase D: Technology Architecture.

- **New skill `aea-phase-d-tech-arch`.** Coaches a Technology Architecture document (new template `aea-technology-architecture`) through `bmad-facilitate`, then models technology services, system software, nodes, devices, technology functions, artifacts, networks and paths in `technology.yaml`, and appends Requirements and Constraints to `motivation.yaml`. Gated on Phase C's model; sizing, configuration and product selection go to Winston.
- Vijay: new `TA` menu item; `{phase}` is `d` once `technology.yaml` exists; `GA` runs the Phase D gap analysis; `RC` and `EX` offer `TA`.
- Rule pack 0.5.0 (137 rules: 90 verified, 47 house rules, 0 unverified). E37-E42 map Device, Communication Network, Path, Artifact, Technology Interface and Technology Function (house rules). R53-R62 (technology assignment, service realization, artifact realization of applications and data, node composition and aggregation of devices, and Node and Technology Service realizing Requirement and Constraint) were signed off by practitioner review and a local Archi import (D1-D5, TA1-TA2); network and path links need no new rule, as R01 allows association. G30-G34: Phase D source tracing, question ownership, every Node hosts something, every Technology Service realized, every Application Component served.
- `phases.d`: Technology layer plus append-only Requirements and Constraints; no relationships outside its layers. Phase A's and Phase C's `source_pattern` and `source_hint` (and G10, G18) accept `Technology Architecture, <section>, <label>`, so `check --phase a` and `--phase c` stay clean once Phase D appends.
- Three views: `technology-portfolio.md`, `technology-application.md`, `deployment.md`.
- **Example** `examples/messy-memo/` extended through Phase D from the Head of Infrastructure's notes; its snapshot now records the model before Phase D.
- No checker logic changed: Phase D is rule-pack data. Module version 0.3.0; routing knows Phase D.
- Routing evals (bmad-eval, Sonnet, 3 runs per query): routing matrix 74/74 and the five trigger files 89/89 pass. Cross-skill near misses moved from the trigger files, where each skill runs alone and the nearest one always fires, into the routing matrix, where every skill is present. Vijay's skill now states that a single system's or platform's technical architecture is Winston's.

## 0.2.0 - 2026-12-02

Phase C: Information Systems Architecture, data and application together.

- **New skill `aea-phase-c-info-systems`.** Coaches an Information Systems Architecture document (new template `aea-information-systems-architecture`) through `bmad-facilitate`, then models Data Entities, data components, logical and physical applications, information system services, application functions, processes and interfaces, business support, data access and application ownership in `application.yaml`. Gated on Phase B's model; API, schema and database design go to Winston.
- Vijay: new `DA` menu item; `GA` runs the gap analysis for the latest phase reached (C or B); `{phase}` is `c` once `application.yaml` exists; `RC` and `EX` offer `DA`.
- Rule pack: G25 (every Application Interface composed by one Application Component) and G26-G29 (application behaviour may not realize business behaviour; the message names the route through a service), all house rules. 116 rules: 80 verified, 36 house rules, 0 unverified.
- Per-phase `source_pattern` and `source_hint` in the rule pack replace the checker's built-in Phase A citation check; Phase C cites `Information Systems Architecture, <section>, <label>`. Phase A's pattern also accepts a later phase's document for the Requirements and Constraints it appends.
- `snapshot` records relationships; `diff` reports `relationships_added` and `relationships_removed`, and with `--phase` `relationships_outside_phase`. A phase's `append_relationships` lets it add relationships outside its layers: Phase C may add `owns` associations to `business.yaml`.
- **Example renamed** from `examples/messy-memo-phase-a-to-b/` to `examples/messy-memo/`, and extended through Phase C from a messy CIO email.
- Module version 0.2.0; routing knows Phase C and sends API, schema and microservice design to Winston.

Earlier in 0.2.0 (increment 1): engine and rule pack for Phase C.

- Phase C + D model contract: `docs/design/aea-phase-c-d-model-contract.md`.
- **Rule pack renamed** from `togaf-archimate-rules.yaml` to `aea-rules.yaml` (path, `bmod.toml` scripts and `rule_pack` default, checker default, docs, tests, examples). Upgrading: point `modules.aea.rule_pack` in `_bmad/config.toml` at `{project-root}/_bmad/aea/scripts/aea-rules.yaml`, and rename any tailored copy you keep.
- **Clean-room rule metadata.** Each rule's specification `citation` is replaced by `rationale` (one sentence of engineering intent) and `verified_via` (`practitioner-review`, `archi-import` or `house-rule`); `id`, `status`, `verified_by` and `verified_on` are unchanged. The checker requires both, and rejects `citation` as an earlier schema, so a tailored copy needs the same edit. The repository no longer carries specification section references; README and NOTICE state trademark attribution and non-affiliation, and the skills use TOGAF® and ArchiMate® as adjectives only.
- Rule pack 0.4.0 (increment 1: 111 rules). Adds E32-E36 (data components; Application Interface, Function and Process), R39-R41 (application elements access Data Object), R42-R52 (application assignment, realization, composition, serving and flow; physical realizes logical Application Component; application and data realize Requirement and Constraint), and Phase C (G16-G24). R42-R52 were signed off by practitioner review and a local Archi import; Data Object realizing Data Object failed that check and stays out, and application behaviour realizing business behaviour is left out by house policy. `verified_via` takes one method or a list.
- Generic completeness checks (`kind: related`, `kind: reaches`) and generated views (top-level `views`: catalogs and matrices) configured in the rule pack; gap types per phase (`gap_types`).
- `--phase` accepts any phase the rule pack defines. `diff --phase` honours a phase's `types` and `append_only`, and reports `changed` and `changed_outside_phase`. Snapshots carry a per-element digest; older snapshots still diff.
- Export: `access: read | write | readwrite | access` on an access relationship becomes `accessType`; without it, the export is unchanged.
- Every written file is LF on every platform (views written on Windows were CRLF). The check report names the rule pack by file name, not path; the two example reports change in that line only.

## 0.1.0 (2026-12-01)

First release.

- Vijay, the Chief Enterprise Architect agent (menu: AV, BA, GA, RC, RR, EX).
- Phase A Architecture Vision and Statement of Architecture Work, through `bmad-facilitate` templates, seeding the motivation and strategy layers.
- Phase B Business Architecture: capability map, value streams and stages, ownership, motivation trace, gap analysis, ArchiMate Open Exchange XML export.
- Rule pack 0.3.0: 83 rules (66 verified against cited TOGAF 10 / ArchiMate 3.2 sections, 17 house rules, 0 unverified).
- `aea_model.py`: `check`, `trace`, `render`, `export`, `diff`, `snapshot`, `rules`, `schema`.
- Known limit: `trace` matches open decisions by label and count only.
