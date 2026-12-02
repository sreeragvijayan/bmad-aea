# Changelog

## 0.2.0 (unreleased)

Increment 1: engine and rule pack for Phase C. The `aea-phase-c-info-systems` skill is not built yet.

- Phase C + D model contract: `docs/design/aea-phase-c-d-model-contract.md`.
- **Rule pack renamed** from `togaf-archimate-rules.yaml` to `aea-rules.yaml` (path, `bmod.toml` scripts and `rule_pack` default, checker default, docs, tests, examples). Upgrading: point `modules.aea.rule_pack` in `_bmad/config.toml` at `{project-root}/_bmad/aea/scripts/aea-rules.yaml`, and rename any tailored copy you keep.
- **Clean-room rule metadata.** Each rule's specification `citation` is replaced by `rationale` (one sentence of engineering intent) and `verified_via` (`practitioner-review`, `archi-import` or `house-rule`); `id`, `status`, `verified_by` and `verified_on` are unchanged. The checker requires both, and rejects `citation` as an earlier schema, so a tailored copy needs the same edit. The repository no longer carries specification section references; README and NOTICE state trademark attribution and non-affiliation, and the skills use TOGAF® and ArchiMate® as adjectives only.
- Rule pack 0.4.0: 111 rules (80 verified, 31 house rules, 0 unverified). Adds E32-E36 (data components; Application Interface, Function and Process), R39-R41 (application elements access Data Object), R42-R52 (application assignment, realization, composition, serving and flow; physical realizes logical Application Component; application and data realize Requirement and Constraint), and Phase C (G16-G24). R42-R52 were signed off by practitioner review and a local Archi import; Data Object realizing Data Object failed that check and stays out, and application behaviour realizing business behaviour is left out by house policy. `verified_via` takes one method or a list.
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
