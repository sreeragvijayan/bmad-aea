# aea: Automated Enterprise Architecture for BMad
# aea: Automated Enterprise Architecture for BMad

**aea** is an independent BMad module for structured enterprise architecture. It organizes architecture work into an Architecture Development Method (ADM)–style phased workflow backed by a single governed YAML model that exports to the ArchiMate® 3.2 Model Exchange File Format. Every phase writes into the same model, and a deterministic Python checker validates it against a transparent rule pack so architecture review boards and downstream phases can act on the model without having been in the room.

`aea` and its agent are universal and industry-agnostic. Nothing in the skills, rules, or checker assumes a specific sector: they work from whatever business context you bring, whether that is an executive memo, a strategy brief, or a transformation problem statement.

## What's in it

| Member | What it does |
| --- | --- |
| **Vijay, Chief Enterprise Architect** (`aea-agent-chief-architect`) | Leads the phased workflow. He challenges a vague strategy before it is modeled, judges which phase comes next from the model rather than from impression, and gives an architecture review board readiness verdict. He hands solution design to BMad's System Architect. |
| **Phase A: Architecture Vision** (`aea-phase-a-vision`) | Coaches the Architecture Vision and Statement of Architecture Work through `bmad-facilitate`. It turns stakeholders, drivers, goals, measurable objectives, principles, constraints, and in-scope capabilities into the model, each traced to a labeled vision item. |
| **Phase B: Business Architecture** (`aea-phase-b-biz-arch`) | Builds on Phase A's model with no reformatting. It covers the capability map, value streams and stages, capability ownership, motivation traceability, baseline-vs.-target gap analysis, and ArchiMate® Model Exchange XML export. |

### Vijay's menu

| Code | Does |
| --- | --- |
| `AV` | Phase A vision and statement of work |
| `BA` | Phase B business architecture |
| `GA` | Gap analysis with candidate roadmap components |
| `RC` | Rule check for the latest phase reached |
| `RR` | Review board readiness |
| `EX` | ArchiMate® Model Exchange XML export |

Phases C (data and application) and D (technology) are not built yet. Vijay states this explicitly and offers to record the request as an open question in the model.

## The rule pack

`skills/aea/bmod-aea/scripts/togaf-archimate-rules.yaml` holds 83 independently authored modeling and governance rules:

* **66 modeling rules**, practitioner-verified for consistency with standard enterprise architecture conventions and ArchiMate® 3.2 exchange interoperability;
* **17 house rules**, project-specific method policies adopted and signed off explicitly;
* **0 unverified rules**.

Every rule has a permanent ID (`E`, `R`, or `G`), a verification status, rationale metadata, and a record of who verified it and when.

The pack covers three areas:

* **Entity mapping:** maps enterprise architecture concepts to ArchiMate®-compatible element types and layers (for example, a Business Unit maps to a Business Actor, and a Policy maps to a Principle).
* **Allowed relationships:** constrains valid links between elements (for example, a Capability realizing a Goal or serving a Value Stream Stage).
* **Per-phase rules:** enforces governance gates (for example, every objective is measured or names who owns setting the measure, every goal answers a driver, every capability has one owner, and Phase B excludes detailed process flow).

To tailor the rules, copy the file and point `modules.aea.rule_pack` at your copy. `aea_model.py rules --status unverified` lists any rule you add that has not yet been reviewed and signed off.

## `aea_model.py`

The model is stored as plain YAML—one file per architecture layer—under your architecture repository. A single deterministic script, shipped to `_bmad/aea/scripts/`, operates on it:

| Command | Does |
| --- | --- |
| `check --phase a\|b` | Runs schema, relationship, and phase completeness checks. `--report` writes Markdown. |
| `trace --vision <doc>` | Lines up every labeled vision item and open decision with the model. |
| `render` | Writes the capability map, value streams, ownership, motivation trace, and gap analysis views. |
| `export --format archimate-xml` | Writes ArchiMate® 3.x Model Exchange File Format XML, which opens in Archi and other exchange-capable modeling tools. |
| `diff --since <snapshot> --phase` | Reports elements added, removed, renamed, or retyped, plus open-question changes since a snapshot. |
| `snapshot`, `rules`, `schema` | Supporting utilities. |

It requires only Python 3.11+ and `pyyaml`; `uv run` resolves both.

## Install

You need BMad 7.1.0 or later (with `bmad-facilitate`) and `uv`.

```bash
npx skills add sreeragvijayan/bmad-aea/skills/aea --skill '*' -y
