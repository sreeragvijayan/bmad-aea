# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0.2,<7"]
# ///
"""Tests for the v0.2 engine: generic checks, pack views, Phase C, accessType and phase-scoped diff.
Run: uv run --with pytest --with pyyaml pytest tests/aea"""

import copy
import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_aea_model as base  # noqa: E402

aea_model, valid_model = base.aea_model, base.valid_model

PACK = Path(aea_model.DEFAULT_RULE_PACK)


def phase_c_model():
    model = valid_model()
    model["business"]["elements"].append({"id": "info-customer", "type": "Business Information", "name": "Customer record", "source": "vision 3"})
    model["business"]["relationships"] += [
        {"source": "ou-retail", "type": "association", "target": "app-portal", "label": "owns"},
        {"source": "ou-ops", "type": "association", "target": "app-kyc", "label": "owns"},
    ]
    model["application"] = {
        "layer": "application",
        "elements": [
            {"id": "app-portal", "type": "Logical Application Component", "name": "Onboarding Portal", "source": "Information Systems Architecture, Inventory, AP1"},
            {"id": "app-kyc", "type": "Logical Application Component", "name": "KYC Engine", "source": "Information Systems Architecture, Inventory, AP2"},
            {"id": "asvc-intake", "type": "Information System Service", "name": "Application Intake", "source": "Information Systems Architecture, Inventory, AP1"},
            {"id": "data-customer", "type": "Data Entity", "name": "Customer", "source": "Information Systems Architecture, Inventory, AP3"},
        ],
        "relationships": [
            {"source": "app-portal", "type": "realization", "target": "asvc-intake"},
            {"source": "asvc-intake", "type": "serving", "target": "proc-open-account"},
            {"source": "app-kyc", "type": "realization", "target": "cap-kyc"},
            {"source": "app-portal", "type": "access", "target": "data-customer", "access": "write"},
            {"source": "app-kyc", "type": "access", "target": "data-customer", "access": "read"},
            {"source": "data-customer", "type": "realization", "target": "info-customer"},
        ],
    }
    for q in model["business"]["open_questions"]:
        q["owner"] = "Chief Operating Officer"
    return model


class PhaseCTest(unittest.TestCase):
    # The base test case's helpers, without collecting its tests a second time.
    write, run_cli, check, rules_hit = base.AeaModelTest.write, base.AeaModelTest.run_cli, base.AeaModelTest.check, base.AeaModelTest.rules_hit

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        self.write(phase_c_model())

    def tearDown(self):
        self.tmp.cleanup()

    def findings(self, result, rule):
        return [f for f in result["findings"] if f["rule"] == rule]

    def drop(self, model, **match):
        rels = model["application"]["relationships"]
        model["application"]["relationships"] = [r for r in rels if any(r.get(k) != v for k, v in match.items())]

    # ------------------------------------------------------------ check

    def test_phase_c_model_passes(self):
        code, result = self.check("c")
        self.assertEqual(code, 0, result["findings"])
        self.assertEqual(result["counts"]["unverified_rules_in_pack"], 0)

    def test_phase_c_model_still_passes_phase_b(self):
        code, result = self.check("b")
        self.assertEqual(code, 0, result["findings"])

    def test_unknown_phase_is_a_usage_error(self):
        code, _ = self.check("z")
        self.assertEqual(code, 2)

    def test_orphan_application_fails_and_open_question_downgrades(self):
        model = phase_c_model()
        self.drop(model, source="app-kyc", type="realization")
        self.write(model)
        code, result = self.check("c")
        self.assertEqual(code, 1)
        self.assertEqual([f["element"] for f in self.findings(result, "application-justified")], ["app-kyc"])
        self.assertEqual(self.findings(result, "application-justified")[0]["rule_id"], "G19")
        model["application"]["open_questions"] = [{"about": "app-kyc", "question": "What does the KYC engine serve?", "owner": "Head of KYC"}]
        self.write(model)
        code, result = self.check("c")
        self.assertEqual(code, 0, result["findings"])
        self.assertEqual(len(self.findings(result, "application-justified-pending")), 1)

    def test_application_reaches_business_through_its_service(self):
        model = phase_c_model()
        self.drop(model, source="asvc-intake", type="serving")
        self.write(model)
        _, result = self.check("c")
        self.assertEqual([f["element"] for f in self.findings(result, "application-justified")], ["app-portal"])

    def test_application_owner_none_or_two(self):
        model = phase_c_model()
        model["business"]["relationships"] = [r for r in model["business"]["relationships"] if r["target"] != "app-portal"]
        self.write(model)
        _, result = self.check("c")
        self.assertEqual([f["element"] for f in self.findings(result, "application-owned")], ["app-portal"])
        model["business"]["relationships"] += [
            {"source": "ou-retail", "type": "association", "target": "app-portal", "label": "owns"},
            {"source": "ou-ops", "type": "association", "target": "app-portal", "label": "owns"},
        ]
        self.write(model)
        _, result = self.check("c")
        owned = self.findings(result, "application-owned")
        self.assertEqual(len(owned), 1)
        self.assertIn("at most 1", owned[0]["message"])

    def test_unrealized_service_fails(self):
        model = phase_c_model()
        self.drop(model, source="app-portal", type="realization")
        self.write(model)
        _, result = self.check("c")
        self.assertEqual([f["element"] for f in self.findings(result, "service-realized")], ["asvc-intake"])

    def test_unmapped_data_entity_fails_both_ways(self):
        model = phase_c_model()
        self.drop(model, source="data-customer")
        self.drop(model, type="access")
        self.write(model)
        _, result = self.check("c")
        self.assertEqual(len(self.findings(result, "data-entity-mapped")), 1)
        self.assertEqual(len(self.findings(result, "data-entity-accessed")), 1)

    def test_eliminated_application_needs_nothing(self):
        model = phase_c_model()
        model["application"]["elements"].append({"id": "app-legacy", "type": "Physical Application Component", "name": "Legacy CRM", "source": "Information Systems Architecture, Inventory, AP4", "gap": "eliminated"})
        self.write(model)
        code, result = self.check("c")
        self.assertEqual(code, 0, result["findings"])

    def test_application_process_sequencing_forbidden_in_phase_c(self):
        model = phase_c_model()
        model["application"]["elements"] += [
            {"id": "aproc-a", "type": "Application Process", "name": "Capture", "source": "Information Systems Architecture, Inventory, AP5"},
            {"id": "aproc-b", "type": "Application Process", "name": "Score", "source": "Information Systems Architecture, Inventory, AP5"},
        ]
        model["application"]["relationships"].append({"source": "aproc-a", "type": "triggering", "target": "aproc-b"})
        self.write(model)
        _, result = self.check("c")
        forbidden = self.findings(result, "phase-c-forbidden")
        self.assertEqual([f["rule_id"] for f in forbidden], ["G16"])

    def test_access_mode_is_validated(self):
        model = phase_c_model()
        model["application"]["relationships"][3]["access"] = "delete"
        model["application"]["relationships"][0]["access"] = "read"
        self.write(model)
        _, result = self.check("c")
        messages = " ".join(f["message"] for f in self.findings(result, "schema"))
        self.assertIn("'delete'", messages)
        self.assertIn("applies only to an `access` relationship", messages)

    def test_function_and_process_may_access_data(self):
        model = phase_c_model()
        model["application"]["elements"].append({"id": "afn-score", "type": "Application Function", "name": "Risk Scoring", "source": "Information Systems Architecture, Inventory, AP6"})
        model["application"]["relationships"].append({"source": "afn-score", "type": "access", "target": "data-customer", "access": "readwrite"})
        self.write(model)
        _, result = self.check("c")
        self.assertEqual(self.findings(result, "not-in-rule-pack"), [])

    def test_gap_counts_cover_phase_c_types(self):
        _, with_c = self.check("c")
        self.write(valid_model())
        _, without_c = self.check("b")
        self.assertEqual(with_c["gaps"]["not_assessed"] - without_c["gaps"]["not_assessed"], 4)  # 2 apps, 1 service, 1 data entity

    # ------------------------------------------------------------ export

    def export(self, out):
        return self.run_cli("export", "--repository", str(self.repo), "--format", "archimate-xml", "--out", str(out))

    def test_export_writes_access_type_deterministically(self):
        first, second = self.repo / "a.xml", self.repo / "b.xml"
        self.assertEqual(self.export(first)[0], 0)
        self.assertEqual(self.export(second)[0], 0)
        data = first.read_bytes()
        self.assertEqual(data, second.read_bytes())
        self.assertNotIn(b"\r", data)
        self.assertNotIn(str(self.repo).encode("utf-8"), data)
        ns = {"a": aea_model.ARCHIMATE_NS}
        xsi = f"{{{aea_model.XSI_NS}}}type"
        root = ET.fromstring(data)
        access = {(r.get("source"), r.get("target")): r.get("accessType") for r in root.findall("a:relationships/a:relationship", ns) if r.get(xsi) == "Access"}
        self.assertEqual(access, {("id-app-portal", "id-data-customer"): "Write", ("id-app-kyc", "id-data-customer"): "Read"})
        types = {e.get("identifier"): e.get(xsi) for e in root.findall("a:elements/a:element", ns)}
        self.assertEqual(types["id-app-portal"], "ApplicationComponent")
        self.assertEqual(types["id-asvc-intake"], "ApplicationService")
        self.assertEqual(types["id-data-customer"], "DataObject")

    def test_access_without_mode_keeps_v01_bytes(self):
        model = phase_c_model()
        for rel in model["application"]["relationships"]:
            rel.pop("access", None)
        self.write(model)
        out = self.repo / "x.xml"
        self.export(out)
        root = ET.fromstring(out.read_bytes())
        self.assertFalse([r for r in root.iter() if r.get("accessType")])

    # ------------------------------------------------------------ render

    def render(self):
        return self.run_cli("render", "--repository", str(self.repo))

    def test_pack_views_render_only_with_their_rows(self):
        self.write(valid_model())
        self.render()
        views = self.repo / "views"
        self.assertFalse((views / "application-portfolio.md").exists())
        self.write(phase_c_model())
        code, result = self.render()
        self.assertEqual(code, 0)
        for file in ("application-portfolio.md", "information-system-services.md", "application-business.md", "application-data.md", "data-trace.md"):
            data = (views / file).read_bytes()
            self.assertNotIn(b"\r", data, file)
            self.assertNotIn(str(self.repo).encode("utf-8"), data, file)

    def test_rendered_views_content(self):
        self.render()
        views = self.repo / "views"
        portfolio = (views / "application-portfolio.md").read_text(encoding="utf-8")
        self.assertIn("| Onboarding Portal `app-portal` | Logical Application Component | Retail Banking | Application Intake |  |  |", portfolio)
        self.assertIn("| KYC Engine `app-kyc` | Logical Application Component | Group Operations |  | Identity Verification |  |", portfolio)
        crud = (views / "application-data.md").read_text(encoding="utf-8")
        self.assertIn("| KYC Engine `app-kyc` | R |", crud)
        self.assertIn("| Onboarding Portal `app-portal` | W |", crud)
        business = (views / "application-business.md").read_text(encoding="utf-8")
        self.assertIn("| Onboarding Portal `app-portal` |  |  |  | x |", business)  # via its service, to Open Account
        trace = (views / "data-trace.md").read_text(encoding="utf-8")
        self.assertIn("| Customer `data-customer` | Data Entity | Customer record | KYC Engine, Onboarding Portal |  |", trace)

    def test_rendering_is_reproducible(self):
        self.render()
        first = {p.name: p.read_bytes() for p in (self.repo / "views").glob("*.md")}
        self.render()
        second = {p.name: p.read_bytes() for p in (self.repo / "views").glob("*.md")}
        self.assertEqual(first, second)

    def test_gap_analysis_covers_application_types(self):
        model = phase_c_model()
        model["application"]["elements"][0]["gap"] = "new"
        self.write(model)
        self.render()
        gap = (self.repo / "views" / "gap-analysis.md").read_text(encoding="utf-8")
        self.assertIn("## Logical Application Component", gap)

    # ------------------------------------------------------------ diff

    def diff_after(self, change):
        snap = self.repo / "snap.json"
        self.run_cli("snapshot", "--repository", str(self.repo), "--out", str(snap))
        model = phase_c_model()
        change(model)
        self.write(model)
        return self.run_cli("diff", "--repository", str(self.repo), "--since", str(snap), "--phase", "c")[1]

    def test_diff_phase_c_allows_application_and_new_requirements(self):
        def change(model):
            model["application"]["elements"].append({"id": "app-crm", "type": "Logical Application Component", "name": "CRM", "source": "Information Systems Architecture, Inventory, AP7"})
            model["motivation"]["elements"].append({"id": "req-audit", "type": "Requirement", "name": "Audit every KYC decision", "source": "Information Systems Architecture, Inventory, AP8"})
        result = self.diff_after(change)
        self.assertEqual(sorted(e["id"] for e in result["added"]), ["app-crm", "req-audit"])
        self.assertEqual(result["added_outside_phase"], [])
        self.assertEqual(result["changed_outside_phase"], [])

    def test_diff_phase_c_flags_other_types_and_layers(self):
        def change(model):
            model["motivation"]["elements"].append({"id": "goal-new", "type": "Goal", "name": "New goal", "source": "x"})
            model["business"]["elements"].append({"id": "ou-new", "type": "Organization Unit", "name": "New unit", "source": "x"})
        result = self.diff_after(change)
        self.assertEqual(sorted(e["id"] for e in result["added_outside_phase"]), ["goal-new", "ou-new"])

    def test_diff_phase_c_flags_any_edit_to_phase_a_elements(self):
        def change(model):
            model["motivation"]["elements"][0]["description"] = "reworded"  # drv-churn: content only, same name
            model["motivation"]["elements"] = [e for e in model["motivation"]["elements"] if e["id"] != "goal-growth"]
            model["motivation"]["relationships"] = [r for r in model["motivation"]["relationships"] if "goal-growth" not in (r["source"], r["target"])]
            model["application"]["elements"][0]["name"] = "Digital Onboarding Portal"
        result = self.diff_after(change)
        self.assertEqual([e["id"] for e in result["changed"]], ["app-portal", "drv-churn"])
        outside = {e["id"]: e["removed"] for e in result["changed_outside_phase"]}
        self.assertEqual(outside, {"drv-churn": False, "goal-growth": True})

    def test_diff_without_digest_in_old_snapshot(self):
        snap = self.repo / "old.json"
        self.run_cli("snapshot", "--repository", str(self.repo), "--out", str(snap))
        state = json.loads(snap.read_text(encoding="utf-8"))
        for el in state["elements"].values():
            el.pop("digest")
        snap.write_text(json.dumps(state), encoding="utf-8")
        _, result = self.run_cli("diff", "--repository", str(self.repo), "--since", str(snap), "--phase", "c")
        self.assertEqual(result["changed"], [])

    def test_diff_phase_c_tracks_relationships(self):
        def change(model):
            model["business"]["relationships"].append({"source": "ou-ops", "type": "association", "target": "app-portal", "label": "owns"})  # allowed append
            model["business"]["relationships"].append({"source": "ou-ops", "type": "association", "target": "cap-kyc"})  # not an `owns` link
            model["business"]["relationships"] = [r for r in model["business"]["relationships"] if not (r["source"] == "ou-retail" and r.get("label") == "owns" and r["target"] == "app-portal")]
            model["application"]["relationships"].append({"source": "app-kyc", "type": "realization", "target": "asvc-intake"})
        result = self.diff_after(change)
        self.assertEqual(len(result["relationships_added"]), 3)
        self.assertEqual([r["relationship"] for r in result["relationships_removed"]], ["ou-retail -[association:owns]-> app-portal"])
        outside = {r["relationship"]: r["removed"] for r in result["relationships_outside_phase"]}
        self.assertEqual(outside, {"ou-ops -[association]-> cap-kyc": False, "ou-retail -[association:owns]-> app-portal": True})

    def test_diff_flags_removed_relationship_in_append_only_layer(self):
        def change(model):
            model["motivation"]["relationships"] = model["motivation"]["relationships"][1:]
        result = self.diff_after(change)
        self.assertEqual([r["removed"] for r in result["relationships_outside_phase"]], [True])

    def test_diff_against_pre_v02_snapshot_skips_relationships(self):
        snap = self.repo / "old.json"
        self.run_cli("snapshot", "--repository", str(self.repo), "--out", str(snap))
        state = json.loads(snap.read_text(encoding="utf-8"))
        state.pop("relationships")
        snap.write_text(json.dumps(state), encoding="utf-8")
        _, result = self.run_cli("diff", "--repository", str(self.repo), "--since", str(snap), "--phase", "c")
        self.assertNotIn("relationships_added", result)
        self.assertNotIn("relationships_outside_phase", result)

    def test_phase_c_source_must_cite_the_input(self):
        model = phase_c_model()
        model["application"]["elements"][0]["source"] = "the CIO said so"
        model["application"]["elements"][1]["source"] = "Architecture Vision, Drivers, D1"
        model["application"]["elements"][2]["source"] = "assumption"
        self.write(model)
        _, result = self.check("c")
        self.assertEqual([f["element"] for f in self.findings(result, "source-traced")], ["app-portal"])

    def test_interface_needs_one_owning_application(self):
        model = phase_c_model()
        model["application"]["elements"].append({"id": "aif-mobile", "type": "Application Interface", "name": "Mobile channel", "source": "assumption"})
        self.write(model)
        _, result = self.check("c")
        self.assertEqual([f["element"] for f in self.findings(result, "interface-owned")], ["aif-mobile"])
        model["application"]["relationships"].append({"source": "app-portal", "type": "composition", "target": "aif-mobile"})
        self.write(model)
        _, result = self.check("c")
        self.assertEqual(self.findings(result, "interface-owned"), [])

    def test_application_behaviour_may_not_realize_business_behaviour(self):
        model = phase_c_model()
        model["application"]["elements"].append({"id": "afn-capture", "type": "Application Function", "name": "Capture", "source": "assumption"})
        model["application"]["relationships"].append({"source": "afn-capture", "type": "realization", "target": "proc-open-account"})
        self.write(model)
        _, result = self.check("c")
        forbidden = self.findings(result, "phase-c-forbidden")
        self.assertEqual([f["rule_id"] for f in forbidden], ["G26"])
        self.assertIn("R34", forbidden[0]["message"])


class RulePackV04Test(unittest.TestCase):
    def setUp(self):
        self.data = yaml.safe_load(PACK.read_text(encoding="utf-8"))

    def pack(self, data):
        return aea_model.RulePack(data, PACK)

    def test_shipped_pack_has_no_unverified_rule(self):
        pack = self.pack(self.data)
        self.assertEqual([e["id"] for _, e in pack.entries() if e["status"] == "unverified"], [])
        self.assertEqual(self.data["version"], base.PACK_VERSION)
        self.assertEqual(PACK.name, "aea-rules.yaml")

    def test_shipped_pack_is_clean_room(self):
        """Every rule explains itself in its own words; no specification citations or section numbers."""
        pack = self.pack(self.data)
        for _, entry in pack.entries():
            self.assertNotIn("citation", entry, entry["id"])
            self.assertTrue(entry["rationale"].strip(), entry["id"])
            methods = entry["verified_via"] if isinstance(entry["verified_via"], list) else [entry["verified_via"]]
            self.assertTrue(set(methods) <= {"practitioner-review", "archi-import", "house-rule"}, entry["id"])
        text = PACK.read_text(encoding="utf-8")
        for banned in ("citation", "Appendix", "§", "section:"):
            self.assertNotIn(banned, text)
        import re
        self.assertIsNone(re.search(r"\d{1,2}\.\d{1,2}\.\d{1,2}(?!\")", text.split(f'version: "{base.PACK_VERSION}"', 1)[1]))

    def test_views_are_their_own_section(self):
        self.assertIn("views", self.data)
        self.assertNotIn("views", self.data["phases"]["c"])
        self.assertEqual(len(self.pack(self.data).views), 10)

    def test_bad_view_is_rejected(self):
        for bad in ({"file": "../x.md"}, {"file": "gap-analysis.md"}, {"file": "a.md", "kind": "pie", "title": "t", "rows": ["Capability"]}):
            data = copy.deepcopy(self.data)
            data["views"].append(bad)
            with self.assertRaises(aea_model.InputError):
                self.pack(data)

    def test_bad_source_pattern_is_rejected(self):
        for bad in ({"source_pattern": "(unclosed", "source_hint": "x"}, {"source_pattern": "^x$"}):
            data = copy.deepcopy(self.data)
            data["phases"]["c"].update(bad)
            if "source_hint" not in bad:
                data["phases"]["c"].pop("source_hint")
            with self.assertRaises(aea_model.InputError):
                self.pack(data)

    def test_bad_append_relationship_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["phases"]["c"]["append_relationships"] = [{"layer": "business"}]
        with self.assertRaises(aea_model.InputError):
            self.pack(data)

    def test_bad_generic_check_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["phases"]["c"]["completeness"][1]["along"] = [{"relationship": "realization", "direction": "sideways"}]
        with self.assertRaises(aea_model.InputError):
            self.pack(data)

    def test_gap_types_fall_back_to_v01_set(self):
        data = copy.deepcopy(self.data)
        for spec in data["phases"].values():
            spec.pop("gap_types", None)
        self.assertEqual(self.pack(data).gap_types(), aea_model.GAP_MATRIX_TYPES)

    def test_archi_verified_application_relationships(self):
        """R42-R52: the links that passed practitioner review and the local Archi import (T1-T6, T8a, T9)."""
        pack = self.pack(self.data)
        allowed = [
            ("Application Component", "access", "Data Object", "R39"),
            ("Application Component", "assignment", "Application Function", "R42"),
            ("Application Component", "assignment", "Application Process", "R42"),
            ("Application Function", "realization", "Application Service", "R43"),
            ("Application Process", "realization", "Application Service", "R44"),
            ("Application Component", "composition", "Application Interface", "R45"),
            ("Application Interface", "assignment", "Application Service", "R46"),
            ("Application Service", "serving", "Application Component", "R47"),
            ("Application Service", "serving", "Application Function", "R47"),
            ("Application Service", "serving", "Application Process", "R47"),
            ("Application Component", "flow", "Application Component", "R48"),
            ("Application Component", "realization", "Application Component", "R49"),
            ("Application Component", "realization", "Requirement", "R50"),
            ("Application Component", "realization", "Constraint", "R50"),
            ("Application Service", "realization", "Requirement", "R51"),
            ("Application Service", "realization", "Constraint", "R51"),
            ("Data Object", "realization", "Requirement", "R52"),
            ("Data Object", "realization", "Constraint", "R52"),
            ("Data Object", "specialization", "Data Object", "R02"),
        ]
        for source, kind, target, rule_id in allowed:
            rule = pack.allowing_rule(source, kind, target, "application")
            self.assertIsNotNone(rule, (source, kind, target))
            self.assertEqual(rule["id"], rule_id, (source, kind, target))
            if rule_id >= "R42":
                self.assertEqual(rule["verified_via"], ["practitioner-review", "archi-import"], rule_id)

    def test_links_left_out_stay_out(self):
        pack = self.pack(self.data)
        self.assertIsNone(pack.allowing_rule("Data Object", "realization", "Data Object", "application"))  # failed the Archi check (T8c)
        for source in ("Application Function", "Application Process"):  # house policy (T7)
            for target in ("Business Process", "Business Function"):
                self.assertIsNone(pack.allowing_rule(source, "realization", target, "application"), (source, target))

    def test_verified_via_list_validation(self):
        def rule(**kw):
            entry = {"id": "R99", "source": "x", "type": "flow", "target": "y", "status": "verified", "rationale": "Test.",
                     "verified_by": "Tester", "verified_on": "2026-12-02", **kw}
            return aea_model.rule_problems(entry)
        self.assertEqual(rule(verified_via=["practitioner-review", "archi-import"]), [])
        self.assertEqual(rule(verified_via="archi-import"), [])
        for bad in ([], ["practitioner-review", "practitioner-review"], ["practitioner-review", "house-rule"], ["guess"], None):
            self.assertTrue(rule(verified_via=bad), bad)

if __name__ == "__main__":
    unittest.main()
