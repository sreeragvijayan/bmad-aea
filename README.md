# aea: Automated Enterprise Architecture for BMad

`aea` is an independent [BMad](https://github.com/bmad-code-org/BMAD-METHOD) module for enterprise architecture. It runs an **ADM-style phased workflow based on the TOGAF® Standard** and keeps one governed model in which **TOGAF® Content Metamodel entities are mapped to ArchiMate® 3.2 element types**. Every phase writes into the same model, and a deterministic checker holds it to a practitioner-verified rule pack. So the architecture review board and the next phase can act on the model without having been in the room.

`aea` and its agent are **universal and industry-agnostic**. Nothing in the skills, rules or checker assumes a sector: they work from whatever business context you bring, whether that's an executive memo, a strategy brief or a transformation problem statement.

## What's in it

| Member | What it does |
|---|---|
| **Vijay, Chief Enterprise Architect** (`aea-agent-chief-architect`) | Leads the ADM-style phases. He challenges a vague strategy before it is modelled, judges which phase comes next from the model rather than from impression, and gives an architecture review board readiness verdict. He hands solution design to BMad's System Architect. |
| **Phase A: Architecture Vision** (`aea-phase-a-vision`) | Coaches the Architecture Vision and Statement of Architecture Work through `bmad-facilitate`. It turns stakeholders, drivers, goals, measurable objectives, principles, constraints and in-scope capabilities into the model, each traced to a labelled vision item. |
| **Phase B: Business Architecture** (`aea-phase-b-biz-arch`) | Builds on Phase A's model with no reformatting. It covers the capability map, value streams and stages, capability ownership, motivation traceability, baseline-vs-target gap analysis, and ArchiMate Model Exchange File Format export. |
| **Phase C: Information Systems Architecture** (`aea-phase-c-info-systems`) | Data and application architecture together, on Phase B's model. It coaches the Information Systems Architecture through `bmad-facilitate`, then models Data Entities, logical and physical applications, information system services, interfaces, data access and application ownership in the Application layer, with an application gap analysis. API, schema and database design go to BMad's System Architect. |

Vijay's menu:

| Code | Does |
|---|---|
| `AV` | Phase A vision and statement of work |
| `BA` | Phase B business architecture |
| `DA` | Phase C information systems (data and application) architecture |
| `GA` | Gap analysis with candidate roadmap components, for the latest phase reached |
| `RC` | Rule check for the latest phase reached |
| `RR` | Review board readiness |
| `EX` | ArchiMate Model Exchange File Format export |

Phase D (technology, planned for v0.3.0) and the Preliminary Phase (v0.4.0) are not built yet. Vijay says so, and offers to record the request as an open question in the model.

## The rule pack

`skills/aea/bmod-aea/scripts/aea-rules.yaml` holds **116 rules**:
- **80 verified**: by practitioner review (`verified_via: practitioner-review`), and for the newest application-layer rules also by a local Archi import and validator run (`[practitioner-review, archi-import]`);
- **36 house rules**, method policy adopted and signed off as such;
- **0 unverified**.

Every rule has a permanent id (E, R or G), a status, a one-sentence `rationale` written for this project, how it was verified (`verified_via`), and who signed it off and when. The pack is original work: it carries no specification text and no specification section references.

The pack covers three things:
- **Entity mapping:** TOGAF entity name to ArchiMate element type and layer.
- **Allowed relationships:** which relationship types may link which element types, for example an Application Component accessing a Data Object.
- **Per-phase rules:** for example, every objective is measured or names who owns setting the measure; every goal answers a driver; every capability and application has one owner; every Data Entity holds business information and is used by an application; and Phases B and C keep out process flow.

To tailor it, copy the file and point `modules.aea.rule_pack` at your copy. `aea_model.py rules --status unverified` lists anything you add that is not yet signed off.

## `aea_model.py`

The model is plain YAML, one file per ArchiMate layer, under your architecture repository. One script, shipped to `_bmad/aea/scripts/`, works on it:

| Command | Does |
|---|---|
| `check --phase a\|b\|c` | Schema, relationship and phase completeness checks. `--report` writes Markdown. |
| `trace --vision <doc>` | Lines up every labelled vision item and open decision with the model. |
| `render` | Writes the capability map, value streams, ownership, motivation trace and gap analysis views, and for Phase C the application portfolio, services, application-to-business, application-to-data and data trace views. |
| `export --format archimate-xml` | Writes ArchiMate® 3.2 Model Exchange File Format XML, which opens in Archi and other exchange-capable tools. |
| `diff --since <snapshot> --phase` | Elements and relationships added, removed, renamed, retyped or changed, plus open-question changes, since a snapshot; with `--phase`, what that phase may not touch. |
| `snapshot`, `rules`, `schema` | Supporting commands. |

It needs only Python 3.11+ and `pyyaml`; `uv run` resolves both.

## Install

You need [BMad](https://github.com/bmad-code-org/BMAD-METHOD) 7.1.0 or later, with `bmad-facilitate`, and [uv](https://docs.astral.sh/uv/).

```bash
npx skills add sreeragvijayan/bmad-aea/skills/aea --skill '*' -y
```

Then ask your agent to run `bmad setup aea`. It asks one question, where the architecture repository lives (default `{project-root}/architecture`), and installs the checker and rule pack into `_bmad/aea/scripts/`.

## Quick start

1. **Talk to Vijay:** "talk to Vijay" or "which ADM phase is next?"
2. **Phase A:** "write an architecture vision from docs/memo.md". The skill coaches the vision, then the statement of work, and seeds the model's motivation and strategy layers.
3. **Phase B:** "run phase B". It builds the capability map, value streams and ownership on Phase A's model, checks it, and renders the views.
4. **Phase C:** "run phase C" with your application inventory or landscape notes. It coaches the Information Systems Architecture and models applications, services, data and ownership on Phase B's model.
5. **Review:** "is our architecture ready for the review board?"
6. **Export:** "export the model to ArchiMate XML", then open `architecture/exports/archimate-model.xml` in Archi.

## Examples

`examples/` holds two worked examples. Both use **illustrative sample data only**: Northbridge Financial is a fictional firm, and its financial-services setting is an example, not a scope.

- `examples/messy-memo/`: an unstructured CEO memo taken through Phase A, then Phase B, then a messy CIO email taken through Phase C, with zero reformatting between them.
- `examples/northbridge-business-architecture/`: a Phase B business architecture built from a written vision. It also serves as the checker's regression baseline.

## Known limits (v0.2)

- `trace` matches open decisions to open questions by the label they mention and by count, not by question wording or owner.
- Phases A, B and C are built; Phase D and the Preliminary Phase are planned.
- Phase C stops at named interfaces: API contracts, schemas and hosting are out of scope.

## Development

```bash
uv run --with pytest --with pyyaml pytest tests/aea
```

`evals/` holds trigger queries for each skill and a routing matrix (`evals/suites/aea-routing/`) for BMad's `bmad-eval`. `docs/design/` keeps the build plans.

## License

Apache License 2.0. See [LICENSE](LICENSE).

## Trademarks and independence

TOGAF® and ArchiMate® are registered trademarks of The Open Group. `aea` is an independent project: it is not affiliated with, sponsored by or endorsed by The Open Group. The names are used only to say which methods the module works with, and only as adjectives (the TOGAF® Standard, ArchiMate® 3.2 element types, the ArchiMate® Model Exchange File Format).

No Open Group specification text, table or section reference is included in this repository, in its rule pack, or in the prompts and instructions it gives AI agents. The skills, rules and checker are original work; each rule states its own rationale and was signed off by practitioner review or as a house rule. Practitioners who need the specifications should obtain them from The Open Group.
