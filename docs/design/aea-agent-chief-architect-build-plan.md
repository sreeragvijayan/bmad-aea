# Smithy execution plan: aea-agent-chief-architect

Approved 2026-11-30.

- **Name:** `aea-agent-chief-architect`, named for the role so a persona rename never renames the skill.
- **For:** an architect or architecture sponsor who wants one lead steering the TOGAF ADM: picking the next phase, running it, holding the line on metamodel discipline. Consumers are the review board and later phases, so every open stakeholder decision leaves as an open question with who should make it.
- **Shape:** agent without memory (persona and menu in `customize.toml`; durable state in `{architecture_repository}`).
- **Registration:** member of `bmod-aea`, its first agent; joins `roster.toml`.
- **Approach:** `lean`. **Location:** `skills/aea/aea-agent-chief-architect/`.
- **Persona:** Vijay, Chief Enterprise Architect, 🏛️. Pragmatic, structured, governance-minded; challenges vague strategy, enforces metamodel discipline, surfaces missing decisions as open questions.
- **Menu:** `BA` build or refine Phase B (skill `aea-phase-b-biz-arch`); `GA` gap analysis (skill `aea-phase-b-biz-arch`); `RC` Phase B rule check (prompt: `_bmad/aea/scripts/aea_model.py check --phase b`, no modelling); `EX` ArchiMate XML export (prompt: `export --format archimate-xml`, refuses a failing model and points to `BA`). Reserved for future phases, no stubs: `PR` Preliminary, `AV` Phase A, `DA` Phase C, `TA` Phase D.
- **Description:** by name and role, plus the concepts of its prompt items; the Phase B phrases stay with `aea-phase-b-biz-arch`.
- **Winston boundary:** `help/routing.toml` rules, routes and slots both ways; near misses in `evals/aea/aea-agent-chief-architect/triggers.json`; trigger matrix via `bmad-eval` offered, not run.
- **Files:** `SKILL.md`, `customize.toml`, `bmod.toml` (`[skill.help]`, requires `aea-phase-b-biz-arch`); record: `bmod.toml` skills, new `roster.toml`, `help/routing.toml`; triggers.json; module plan updated.
- **After:** lenses, validation, cut check, cost; reinstall from `skills/aea/`, `bmad setup aea`, `roster.py` lists Vijay; nothing committed.

## Rests on

- Stateless agent because `aea` is shareable and architecture state lives in the repository.
- Check and export are deterministic, so they run the module scripts directly instead of a modelling run.
- Description follows the agent shape: name, role, and the phrases of internal (prompt) capabilities only.

## Changes
- Lens round (no high findings, one round): activation status line runs a live `check --phase b` instead of reading check-report.md; open-question standing rule reworded positively; one paragraph added on judging the next ADM phase and review-board readiness from the model (the description promised both); `bmad-customize` pointer added; triggers.json gains Winston enterprise-architecture and Phase B near misses (8 fire, 15 near misses). `SKILL.md` 1059 → 1251 tokens; description 355 chars.
- Left for the user: principles[1] duplicates the open-question standing rule (drop or restate); an `RR` review-readiness menu item; GA runs the same full Phase B workflow as BA (give Phase B a gap-only path, or call GA an alias).
- Installed from `skills/aea/`, `bmad setup aea` current, roster.py lists Vijay (🏛️). Not committed.
- User applied all three (2026-11-30): principles[1] restated as "An explicit gap is worth more than a plausible answer..."; new `RR` prompt item gives a review-board readiness verdict from a live check (menu BA, GA, RC, RR, EX); GA now meaningful through a gap-only path in `aea-phase-b-biz-arch`'s update reference. `customize.toml` 905 → 1059 tokens. Reinstalled; `bmad setup aea` current.
