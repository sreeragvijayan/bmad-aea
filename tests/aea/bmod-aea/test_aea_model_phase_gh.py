# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0.2,<7"]
# ///
"""Tests for v0.6 Phases G and H: rule pack 0.8.0, phases `g` and `h` (G45-G48), the source widening of the
earlier phases, append-only diffs, the two skills, their document templates and their registration.
Run: uv run --with pytest --with pyyaml pytest tests/aea"""

import copy
import re
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_aea_model as base  # noqa: E402
from test_aea_model_phase_ef import phase_ef_model  # noqa: E402

aea_model = base.aea_model
PACK = Path(aea_model.DEFAULT_RULE_PACK)
ROOT = Path(__file__).resolve().parents[3]
IG = "Implementation Governance"
CM = "Change Management"


def phase_g_model():
    """The Phase E/F model with what a Phase G governance run appends: contract conditions and a dispensation as
    Requirements and Constraints, and a compliance-review milestone in the implementation layer."""
    model = phase_ef_model()
    model["motivation"]["elements"] += [
        {"id": "req-ig-cc1", "type": "Requirement", "name": "KYC Engine logs every identity decision", "source": f"{IG}, Architecture contracts, CC1"},
        {"id": "con-ig-ds1", "type": "Constraint", "name": "Manual fallback allowed until Q3", "source": f"{IG}, Dispensations, DS1"},
    ]
    impl = model["implementation"]
    impl["elements"].append({"id": "iev-ig-review", "type": "Implementation Event", "name": "KYC compliance review passed", "source": f"{IG}, Compliance assessments, CA1"})
    impl["relationships"] += [
        {"source": "wp-kyc", "type": "realization", "target": "req-ig-cc1"},
        {"source": "dlv-kyc", "type": "realization", "target": "con-ig-ds1"},
        {"source": "iev-ig-review", "type": "triggering", "target": "pl-target"},
    ]
    impl["open_questions"] = [{"about": "con-ig-ds1", "question": "Is the manual fallback extended past Q3?", "owner": "Architecture Review Board chair"}]
    return model


def phase_h_model():
    """The Phase G model with what a Phase H change review appends: a change requirement and its open question."""
    model = phase_g_model()
    model["motivation"]["elements"].append(
        {"id": "req-cm-hr1", "type": "Requirement", "name": "Onboarding supports a second identity provider", "source": f"{CM}, Change requirements, HR1"})
    model["implementation"]["relationships"].append({"source": "wp-platform", "type": "realization", "target": "req-cm-hr1"})
    model["implementation"]["open_questions"].append(
        {"about": "req-cm-hr1", "question": "Does a second identity provider need a new ADM cycle?", "owner": "Chief Enterprise Architect"})
    return model


class RulePackV08Test(unittest.TestCase):
    def setUp(self):
        self.data = yaml.safe_load(PACK.read_text(encoding="utf-8"))
        self.pack = aea_model.RulePack(self.data, PACK)

    def test_pack_is_080_with_nothing_unverified(self):
        self.assertEqual(self.data["version"], base.PACK_VERSION)
        counts = {}
        for _, entry in self.pack.entries():
            counts[entry["status"]] = counts.get(entry["status"], 0) + 1
        self.assertEqual({k: counts.get(k, 0) for k in base.PACK_STATUS}, base.PACK_STATUS)

    def test_phase_g_and_h_configuration(self):
        for phase, ids in (("g", {"G45": "source-traced", "G46": "question-owned"}), ("h", {"G47": "source-traced", "G48": "question-owned"})):
            p = self.pack.phases[phase]
            self.assertEqual((p["layers"], p["types"], p["append_only"], p["append_relationships"], p["gap_types"], p["forbidden"]),
                             (["implementation", "motivation"], {"motivation": ["Requirement", "Constraint"]}, ["implementation", "motivation"], [], [], []), phase)
            self.assertEqual({c["id"]: c["check"] for c in p["completeness"]}, ids, phase)
            for c in p["completeness"]:
                self.assertEqual((c["status"], c["verified_via"], c["verified_on"]), ("house-rule", "house-rule", "2026-12-07"), c["id"])

    def test_no_new_element_or_relationship_rule(self):
        self.assertEqual(sorted(r["id"] for r in self.pack.relationships)[-1], "R73")
        self.assertEqual(max(e["id"] for e in self.pack.elements.values()), "E47")

    def test_phase_g_and_h_source_patterns(self):
        good = [f"{IG}, Architecture contracts, AC1", f"{IG}, Dispensations, DS2", f"{CM}, Change requests, CR1", f"{CM}, Triage, CT12",
                "Migration Plan, Work packages, WP1", "Architecture Principles, Data principles, PR3", "assumption"]
        bad = ["steering committee minutes", f"{IG}, AC1", f"{CM} section 2", f"{CM}, Change requests, change-1", "Implementation Plan, Contracts, AC1"]
        for phase in ("g", "h"):
            pattern = self.pack.phases[phase]["source_pattern"]
            for ok in good:
                self.assertTrue(pattern.match(ok), (phase, ok))
            for no in bad:
                self.assertFalse(pattern.match(no), (phase, no))
        self.assertIn(IG, self.pack.phases["g"]["source_hint"])
        self.assertIn(CM, self.pack.phases["h"]["source_hint"])

    def test_earlier_phases_accept_g_and_h_sources(self):
        for source in (f"{IG}, Architecture contracts, CC1", f"{CM}, Change requirements, HR1"):
            for phase in ("a", "c", "d", "ef"):
                self.assertTrue(self.pack.phases[phase]["source_pattern"].match(source), (phase, source))
            self.assertFalse(self.pack.phases["preliminary"]["source_pattern"].match(source), source)
        for phase in ("a", "c", "d", "ef"):
            self.assertIn(IG, self.pack.phases[phase]["source_hint"], phase)
            self.assertIn(CM, self.pack.phases[phase]["source_hint"], phase)

    def test_a_g_check_without_its_house_rule_sign_off_is_rejected(self):
        data = copy.deepcopy(self.data)
        del next(c for c in data["phases"]["g"]["completeness"] if c["id"] == "G45")["verified_on"]
        with self.assertRaises(aea_model.InputError):
            aea_model.RulePack(data, PACK)


class PhaseGHTest(unittest.TestCase):
    write, run_cli = base.AeaModelTest.write, base.AeaModelTest.run_cli

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "repo"
        self.repo.mkdir()
        self.pack = str(PACK)
        self.write(phase_h_model())

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, phase):
        return self.run_cli("check", "--repository", str(self.repo), "--rule-pack", self.pack, "--phase", phase)

    def findings(self, result, rule):
        return [f for f in result["findings"] if f["rule"] == rule]

    def element(self, model, eid):
        return next(el for layer in model.values() for el in layer.get("elements", []) if el["id"] == eid)

    # ------------------------------------------------------------ passing models

    def test_phase_g_model_passes_g(self):
        self.write(phase_g_model())
        code, result = self.check("g")
        self.assertEqual(code, 0, result["findings"])
        self.assertEqual(result["counts"]["error"], 0)

    def test_phase_h_model_passes_g_and_h(self):
        for phase in ("g", "h"):
            code, result = self.check(phase)
            self.assertEqual(code, 0, (phase, result["findings"]))

    def test_earlier_phases_accept_g_and_h_appends(self):
        appended = {"req-ig-cc1", "con-ig-ds1", "iev-ig-review", "req-cm-hr1"}
        for phase in ("a", "c", "d", "ef"):
            _, result = self.check(phase)
            self.assertEqual([f for f in self.findings(result, "source-traced") if f.get("element") in appended], [], phase)
        for phase in ("c", "d", "ef"):
            code, result = self.check(phase)
            self.assertEqual(code, 0, (phase, result["findings"]))

    def test_shipped_pack_needs_no_extra_rule(self):
        _, result = self.check("h")
        self.assertEqual((self.findings(result, "not-in-rule-pack"), result["counts"]["unverified_rules_in_pack"]), ([], 0))

    # ------------------------------------------------------------ G45 / G47: source form

    def test_phase_g_source_form_is_enforced_g45(self):
        model = phase_g_model()
        self.element(model, "req-ig-cc1")["source"] = "steering committee minutes"
        self.element(model, "iev-ig-review")["source"] = "compliance review, slide 3"
        self.write(model)
        code, result = self.check("g")
        self.assertEqual(code, 1)
        self.assertEqual(sorted(f["element"] for f in self.findings(result, "source-traced")), ["iev-ig-review", "req-ig-cc1"])
        self.assertIn(IG, self.findings(result, "source-traced")[0]["message"])
        self.assertIn("source-traced", aea_model.RulePack(yaml.safe_load(PACK.read_text(encoding="utf-8")), PACK).completeness("g"))

    def test_phase_h_source_form_is_enforced_g47(self):
        model = phase_h_model()
        self.element(model, "req-cm-hr1")["source"] = "ops review notes"
        self.write(model)
        code, result = self.check("h")
        self.assertEqual(code, 1)
        self.assertEqual([f["element"] for f in self.findings(result, "source-traced")], ["req-cm-hr1"])
        self.assertIn(CM, self.findings(result, "source-traced")[0]["message"])

    def test_elements_outside_g_and_h_are_not_source_checked_by_them(self):
        """Business-layer elements stay outside Phases G and H, so a bad source there is not theirs to flag."""
        model = phase_h_model()
        model["business"]["elements"][0]["source"] = "ops review notes"
        self.write(model)
        for phase in ("g", "h"):
            _, result = self.check(phase)
            self.assertEqual(self.findings(result, "source-traced"), [], phase)

    # ------------------------------------------------------------ G46 / G48: question ownership

    def test_unowned_open_question_fails_g46(self):
        model = phase_g_model()
        del model["implementation"]["open_questions"][0]["owner"]
        self.write(model)
        code, result = self.check("g")
        self.assertEqual(code, 1)
        self.assertEqual([(f["element"], f["severity"]) for f in self.findings(result, "question-owned")], [("con-ig-ds1", "error")])

    def test_unowned_open_question_fails_g48(self):
        model = phase_h_model()
        model["implementation"]["open_questions"][1]["owner"] = ""
        self.write(model)
        code, result = self.check("h")
        self.assertEqual(code, 1)
        self.assertEqual([f["element"] for f in self.findings(result, "question-owned")], ["req-cm-hr1"])

    # ------------------------------------------------------------ diff: append only

    def snapshot(self, model):
        snap = Path(self.tmp.name) / "snap.json"
        self.write(model)
        self.run_cli("snapshot", "--repository", str(self.repo), "--rule-pack", self.pack, "--out", str(snap))
        return snap

    def diff(self, snap, phase):
        return self.run_cli("diff", "--repository", str(self.repo), "--rule-pack", self.pack, "--since", str(snap), "--phase", phase)

    def test_diff_phase_g_allows_appends_only(self):
        snap = self.snapshot(phase_ef_model())
        self.write(phase_g_model())
        code, result = self.diff(snap, "g")
        self.assertEqual(code, 0)
        self.assertEqual((result["added_outside_phase"], result["changed_outside_phase"], result["relationships_outside_phase"]), ([], [], []))
        self.assertEqual(sorted(e["id"] for e in result["added"]), ["con-ig-ds1", "iev-ig-review", "req-ig-cc1"])

    def test_diff_phase_h_flags_an_edit_to_an_earlier_work_package(self):
        snap = self.snapshot(phase_g_model())
        model = phase_h_model()
        self.element(model, "wp-kyc")["name"] = "KYC automation, rescoped"
        model["implementation"]["relationships"] = [r for r in model["implementation"]["relationships"] if r.get("target") != "dlv-platform"]
        self.write(model)
        _, result = self.diff(snap, "h")
        self.assertEqual([e["id"] for e in result["changed_outside_phase"]], ["wp-kyc"])
        self.assertEqual([(r["relationship"], r["removed"]) for r in result["relationships_outside_phase"]], [("wp-platform -[realization]-> dlv-platform", True)])


def frontmatter(text):
    return yaml.safe_load(text.split("---", 2)[1])


class PhaseGHSkillTest(unittest.TestCase):
    SKILLS = {"aea-phase-g-governance": ("aea-implementation-governance", "IG", "Implementation Governance"),
              "aea-phase-h-change-mgmt": ("aea-change-management", "CM", "Change Management")}

    def read(self, *parts):
        return ROOT.joinpath(*parts).read_text(encoding="utf-8")

    def test_skill_files_exist_and_name_their_template(self):
        for skill, (template, _, document) in self.SKILLS.items():
            folder = ROOT / "skills" / "aea" / skill
            for f in ("SKILL.md", "bmod.toml", "customize.toml", "references/update.md"):
                self.assertTrue((folder / f).is_file(), (skill, f))
            text = self.read("skills", "aea", skill, "SKILL.md")
            meta = frontmatter(text)
            self.assertEqual(meta["name"], skill)
            self.assertTrue(meta["description"].startswith(("Governs", "Manages")), skill)
            self.assertIn(f"the template `{template}`", text)
            self.assertIn("bmad-facilitate", text)
            self.assertIn(f"--phase {skill.split('-')[2]}", text)
            self.assertIn(f"`{document}, <section>, <label>`", text)
            self.assertIn("references/update.md", text)

    def test_skill_bmod_and_customize_are_valid(self):
        for skill in self.SKILLS:
            meta = tomllib.loads(self.read("skills", "aea", skill, "bmod.toml"))
            self.assertEqual((meta["skill"]["bmod"], meta["skill"]["source"]), ("bmod-aea", "github:sreeragvijayan/bmad-enterprise-architect-aea/skills/aea"))
            self.assertIn("bmad-facilitate", [s["skill"] for s in meta["skill"]["required_skills"]])
            self.assertTrue({"phase", "when", "not_when", "after", "writes"} <= set(meta["skill"]["help"]), skill)
            workflow = tomllib.loads(self.read("skills", "aea", skill, "customize.toml"))["workflow"]
            self.assertEqual(set(workflow), {"activation_steps_prepend", "activation_steps_append", "persistent_facts", "on_complete"})
        self.assertEqual(tomllib.loads(self.read("skills", "aea", "aea-phase-g-governance", "bmod.toml"))["skill"]["help"]["after"], ["aea-phase-ef-migration"])
        self.assertEqual(tomllib.loads(self.read("skills", "aea", "aea-phase-h-change-mgmt", "bmod.toml"))["skill"]["help"]["after"], ["aea-phase-g-governance"])

    def test_templates_follow_the_facilitate_shape(self):
        for skill, (template, _, _) in self.SKILLS.items():
            text = self.read("skills", "aea", "bmod-aea", "doc-templates", f"template-{template}.md")
            meta = frontmatter(text)
            self.assertEqual((meta["template"], meta["agents"], meta["mode"], meta["status"], meta["category"]), (template, [skill], "freeform", "draft", "architecture"))
            self.assertIn(f"template: {template}", text)
            self.assertIn(f"agents: [{skill}]", text)
            for header in ("purpose", "stance", "opening", "inputs", "writing", "done when"):
                self.assertIn(f"<!-- {header}:", text, (template, header))
            headings = [re.sub(r"[^a-z0-9]+", "-", h.lower()).strip("-") for h in re.findall(r"^## (.+)$", text, re.M)]
            self.assertEqual(headings, meta["facilitation_order"], template)
            self.assertEqual(headings[-1], "open-decisions")

    def test_governance_template_covers_its_sections(self):
        meta = frontmatter(self.read("skills", "aea", "bmod-aea", "doc-templates", "template-aea-implementation-governance.md"))
        self.assertTrue({"architecture-contracts", "compliance-assessments", "dispensations", "change-requests", "open-decisions"} <= set(meta["facilitation_order"]))
        meta = frontmatter(self.read("skills", "aea", "bmod-aea", "doc-templates", "template-aea-change-management.md"))
        self.assertTrue({"drift-observations", "value-realization", "change-requests", "triage", "open-decisions"} <= set(meta["facilitation_order"]))
        text = self.read("skills", "aea", "bmod-aea", "doc-templates", "template-aea-change-management.md")
        for outcome in ("incremental evolution", "targeted update", "new ADM cycle"):
            self.assertIn(outcome, text)

    def test_module_menu_and_routing_register_them(self):
        module = tomllib.loads(self.read("skills", "aea", "bmod-aea", "bmod.toml"))["bmod"]
        self.assertEqual(module["version"], base.MODULE_VERSION)
        menu = tomllib.loads(self.read("skills", "aea", "aea-agent-chief-architect", "customize.toml"))["agent"]["menu"]
        by_code = {m["code"]: m for m in menu}
        self.assertEqual(len(by_code), len(menu))  # codes are unique
        routes = [r["recommend"] for r in tomllib.loads(self.read("skills", "aea", "bmod-aea", "help", "routing.toml"))["routes"]]
        for skill, (_, code, _) in self.SKILLS.items():
            self.assertIn(skill, module["skills"])
            self.assertEqual(by_code[code].get("skill"), skill)
            self.assertIn(skill, routes)
        self.assertLess([m["code"] for m in menu].index("MP"), [m["code"] for m in menu].index("IG"))
        self.assertLess([m["code"] for m in menu].index("IG"), [m["code"] for m in menu].index("CM"))

    def test_vijay_knows_phases_g_and_h_are_built(self):
        text = self.read("skills", "aea", "aea-agent-chief-architect", "SKILL.md")
        self.assertIn("Phases A to H are all built", text)
        self.assertIn("`aea-phase-g-governance`", text)
        self.assertIn("`aea-phase-h-change-mgmt`", text)
        self.assertNotIn("ADM phases beyond the menu are not built", text)
        routing = self.read("skills", "aea", "bmod-aea", "help", "routing.toml")
        self.assertNotIn("Phases G and H (implementation governance, architecture change management) are not built", routing)

    def test_readme_menu_matches_vijays_menu(self):
        readme = self.read("README.md")
        menu = tomllib.loads(self.read("skills", "aea", "aea-agent-chief-architect", "customize.toml"))["agent"]["menu"]
        table = readme.split("### Vijay's menu", 1)[1].split("\n\n", 2)[1]
        self.assertEqual(re.findall(r"^\| `([A-Z]{2})` \|", table, re.M), [m["code"] for m in menu])
        self.assertNotIn("Phases G and H and metamodel extensions are not built", readme)
        self.assertNotIn("\x07", readme)
        self.assertNotIn("\x08", readme)


if __name__ == "__main__":
    unittest.main()
