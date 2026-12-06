# Module plan: aea

Approved 2026-11-30.

- Code `aea`, prefix `aea-`. Record `skills/aea/bmod-aea/`; members `skills/aea/aea-<name>/`. Version `0.1.0`. `update_source` `github:<owner>/<repo>/skills/aea` (placeholder until the repo is pushed).
- Standard: TOGAF 10 Content Metamodel mapped to ArchiMate 3.2, layers Strategy, Motivation, Business, Application, Technology. No BIZBOK.

## Members, in build order

| # | Member | Gets done | Shape | Status |
|---|---|---|---|---|
| 1 | `aea-phase-b-biz-arch` | Business architecture from the vision: capabilities, value streams, ownership, rule check (Strategy, Motivation, Business layers) | plain skill, script-backed | built 2026-11-30 |
| 2 | `aea-phase-a-vision` | Architecture Vision and Statement of Architecture Work coached through `bmad-facilitate`; seeds the model's motivation and top-level capabilities | plain skill wrapping two templates in `bmod-aea/doc-templates/` | built 2026-11-30 |
| 3 | `aea-preliminary` | Enterprise architecture principles, recorded as Principles in the Motivation layer (v0.4.0). Framework tailoring and metamodel extensions (Capability Instance, Policy, ...) deferred | plain skill wrapping one template in `bmod-aea/doc-templates/` | built 2026-12-03 (principles only) |
| 4 | `aea-phase-c-data-app` | Data and application architecture traced to capabilities (Application layer) | plain skill | planned |
| 5 | `aea-phase-d-technology` | Technology architecture (Technology layer) | plain skill | planned |
| — | `aea-agent-chief-architect` | Vijay, Chief Enterprise Architect: persona and menu over the phase skills | agent (stateless) | built 2026-11-30 |

Phase E+ (Implementation & Migration layer) out of scope for now.

## Shared

- Rule pack `aea-rules.yaml` (all five layers) and checker `aea_model.py`, shipped by Phase B into `_bmad/aea/scripts/` and reused by C and D.
- Config question `architecture_repository`, default `{project-root}/architecture`, team.
- Config default `rule_pack`, `{project-root}/_bmad/aea/scripts/aea-rules.yaml`, team.
- Roster: Vijay, Chief Enterprise Architect 🏛️ (`aea-agent-chief-architect`, built 2026-11-30), in `roster.toml`. Menu today: AV (invokes `aea-phase-a-vision`), BA and GA (invoke `aea-phase-b-biz-arch`), RC, RR and EX (module scripts). Codes reserved for phases still to build: PR Preliminary, DA Phase C, TA Phase D (all three built since: DA in v0.2.0, TA in v0.3.0, PR in v0.4.0).
- Requires `bmad` 7.1.0 and `bmad-facilitate` (Phase A templates); recommends `bmad-ingest`.

## Rests on

- Core ADM spine chosen over full cycle or business-only.
- Phase B is a workflow skill; an agent persona comes later.
- The planned agent persona is named Vijay, Chief Enterprise Architect (decided 2026-11-30); Phase B stays a workflow skill and is wired into Vijay's menu when the agent is built.
- Source lives in this repo at `skills/aea/`, installed by others with `npx skills add`.
- Standard switched from BIZBOK to TOGAF 10 Content Metamodel + ArchiMate 3.2.
