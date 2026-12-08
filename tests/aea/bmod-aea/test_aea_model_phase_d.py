# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0.2,<7"]
# ///
"""Tests for v0.3 Phase D: rule pack 0.5.0, technology relationships, source widening, checks, diff, views and export.
Run: uv run --with pytest --with pyyaml pytest tests/aea"""

import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_aea_model as base  # noqa: E402
from test_aea_model_phase_c import phase_c_model  # noqa: E402

aea_model = base.aea_model
PACK = Path(aea_model.DEFAULT_RULE_PACK)
EXAMPLE = Path(__file__).resolve().parents[3] / "examples" / "messy-memo" / "architecture"
TA = "Technology Architecture"


def phase_d_model():
    model = phase_c_model()
    model["motivation"]["elements"] += [
        {"id": "req-tr-resilience", "type": "Requirement", "name": "Survives one server loss", "source": f"{TA}, Requirements and constraints, TR1"},
        {"id": "con-tc-residency", "type": "Constraint", "name": "Customer data stays in country", "source": f"{TA}, Requirements and constraints, TC1"},
    ]
    model["technology"] = {
        "layer": "technology",
        "elements": [
            {"id": "tsvc-hosting", "type": "Technology Service", "name": "Application Hosting", "source": f"{TA}, Technology services, TS1"},
            {"id": "sys-runtime", "type": "Logical Technology Component", "name": "Container Runtime", "source": f"{TA}, Logical technology components, LT1"},
            {"id": "node-platform", "type": "Physical Technology Component", "name": "Onboarding Platform", "source": f"{TA}, Physical technology components, PT1"},
            {"id": "dev-server", "type": "Device", "name": "Rack Server", "source": f"{TA}, Devices, DV1"},
            {"id": "tfn-scheduling", "type": "Technology Function", "name": "Workload Scheduling", "source": f"{TA}, Technology functions, TF1"},
            {"id": "art-portal-image", "type": "Artifact", "name": "Portal Image", "source": f"{TA}, Artifacts, AR1"},
            {"id": "net-lan", "type": "Communication Network", "name": "Data Centre LAN", "source": f"{TA}, Networks, NW1"},
            {"id": "path-link", "type": "Path", "name": "Replication Link", "source": "Information Systems Architecture, Inventory, AP1"},
        ],
        "relationships": [
            {"source": "tsvc-hosting", "type": "serving", "target": "app-portal"},
            {"source": "tsvc-hosting", "type": "serving", "target": "app-kyc"},
            {"source": "node-platform", "type": "composition", "target": "sys-runtime"},
            {"source": "node-platform", "type": "composition", "target": "dev-server"},
            {"source": "node-platform", "type": "assignment", "target": "tfn-scheduling"},
            {"source": "dev-server", "type": "assignment", "target": "art-portal-image"},
            {"source": "tfn-scheduling", "type": "realization", "target": "tsvc-hosting"},
            {"source": "art-portal-image", "type": "realization", "target": "app-portal"},
            {"source": "net-lan", "type": "association", "target": "node-platform"},
            {"source": "path-link", "type": "association", "target": "dev-server"},
            {"source": "node-platform", "type": "realization", "target": "req-tr-resilience"},
            {"source": "tsvc-hosting", "type": "realization", "target": "con-tc-residency"},
        ],
    }
    return model


class RulePackV05Test(unittest.TestCase):
    def setUp(self):
        self.data = yaml.safe_load(PACK.read_text(encoding="utf-8"))
        self.pack = aea_model.RulePack(self.data, PACK)

    def test_pack_is_050_with_nothing_unverified(self):
        self.assertEqual(self.data["version"], base.PACK_VERSION)
        statuses = [e["status"] for _, e in self.pack.entries()]
        self.assertEqual((statuses.count("unverified"), statuses.count("verified"), statuses.count("house-rule")), tuple(base.PACK_STATUS.values()))
        self.assertEqual(sorted(self.pack.phases), ["a", "b", "c", "d", "ef", "g", "h", "preliminary"])

    def test_technology_element_mappings(self):
        expected = {"Device": ("E37", "Device"), "Communication Network": ("E38", "Communication Network"), "Path": ("E39", "Path"),
                    "Artifact": ("E40", "Artifact"), "Technology Interface": ("E41", "Technology Interface"), "Technology Function": ("E42", "Technology Function"),
                    "Technology Service": ("E27", "Technology Service"), "Logical Technology Component": ("E28", "System Software"), "Physical Technology Component": ("E29", "Node")}
        for togaf, (rule_id, archimate) in expected.items():
            entry = self.pack.elements[togaf]
            self.assertEqual((entry["id"], entry["archimate"], entry["layer"]), (rule_id, archimate, "technology"), togaf)
            if rule_id >= "E37":
                self.assertEqual((entry["status"], entry["verified_via"]), ("house-rule", "house-rule"), rule_id)

    def test_archi_verified_technology_relationships(self):
        """R53-R62: the links that passed practitioner review and the local Archi import (D1-D3, D5, TA1-TA2)."""
        allowed = [
            ("Node", "assignment", "Technology Function", "R53"), ("Node", "assignment", "Artifact", "R53"),
            ("Device", "assignment", "Technology Function", "R54"), ("Device", "assignment", "Artifact", "R54"),
            ("System Software", "assignment", "Technology Function", "R55"), ("System Software", "assignment", "Artifact", "R55"),
            ("Technology Function", "realization", "Technology Service", "R56"),
            ("Node", "realization", "Technology Service", "R57"),
            ("System Software", "realization", "Technology Service", "R58"),
            ("Artifact", "realization", "Data Object", "R59"), ("Artifact", "realization", "Application Component", "R59"),
            ("Node", "composition", "Device", "R60"), ("Node", "aggregation", "Device", "R60"),
            ("Node", "realization", "Requirement", "R61"), ("Node", "realization", "Constraint", "R61"),
            ("Technology Service", "realization", "Requirement", "R62"), ("Technology Service", "realization", "Constraint", "R62"),
        ]
        for source, kind, target, rule_id in allowed:
            rule = self.pack.allowing_rule(source, kind, target, "technology")
            self.assertIsNotNone(rule, (source, kind, target))
            self.assertEqual(rule["id"], rule_id, (source, kind, target))
            self.assertEqual((rule["status"], rule["verified_via"], rule["verified_on"]), ("verified", ["practitioner-review", "archi-import"], "2026-12-02"), rule_id)

    def test_network_and_path_links_use_r01(self):
        for source in ("Communication Network", "Path"):
            for target in ("Node", "Device"):
                self.assertEqual(self.pack.allowing_rule(source, "association", target, "technology")["id"], "R01")

    def test_near_misses_stay_out(self):
        near = [
            ("System Software", "realization", "Requirement"),  # dropped: not Archi-checked (R63 never added)
            ("Device", "realization", "Constraint"),
            ("Technology Function", "realization", "Requirement"),
            ("Artifact", "realization", "Application Service"),
            ("Device", "composition", "Node"),  # wrong direction for R60
            ("Node", "assignment", "Technology Service"),
            ("Technology Interface", "assignment", "Technology Service"),  # E41 is a mapping only
            ("Artifact", "assignment", "Node"),
        ]
        for source, kind, target in near:
            self.assertIsNone(self.pack.allowing_rule(source, kind, target, "technology"), (source, kind, target))

    def test_phase_d_configuration(self):
        d = self.pack.phases["d"]
        self.assertEqual((d["layers"], d["types"], d["append_only"], d["append_relationships"]), (["technology", "motivation"], {"motivation": ["Requirement", "Constraint"]}, ["motivation"], []))
        self.assertEqual([c["id"] for c in d["completeness"]], ["G30", "G31", "G32", "G33", "G34"])
        self.assertEqual(d["forbidden"], [])

    def test_source_patterns_accept_technology_architecture(self):
        good = f"{TA}, Requirements and constraints, TR1"
        for phase in ("a", "c", "d"):
            self.assertTrue(self.pack.phases[phase]["source_pattern"].match(good), phase)
            self.assertIn("Technology Architecture", self.pack.phases[phase]["source_hint"], phase)
        d = self.pack.phases["d"]["source_pattern"]
        for ok in (f"{TA}, Technology services, TS1", "Information Systems Architecture, Physical applications, AP4", "Architecture Vision, Constraints, C1", "assumption"):
            self.assertTrue(d.match(ok), ok)
        for bad in ("Technology Architecture section 3", f"{TA}, TS1", "Technology Architecture, Services, service one", "infra notes"):
            self.assertFalse(d.match(bad), bad)
        self.assertFalse(self.pack.phases["a"]["source_pattern"].match("Architecture Vision, Drivers, TR1"))  # vision labels stay narrow
        self.assertIn("Technology Architecture", self.pack.completeness("a")["source-traced"]["rule"])
        self.assertIn("Technology Architecture", self.pack.completeness("c")["source-traced"]["rule"])

    def test_phase_d_views(self):
        files = [v["file"] for v in self.pack.views]
        self.assertEqual(files[-5:-2], ["technology-portfolio.md", "technology-application.md", "deployment.md"])  # principles.md (v0.4) and work-packages.md (v0.5) follow


class PhaseDTest(unittest.TestCase):
    write, run_cli, check = base.AeaModelTest.write, base.AeaModelTest.run_cli, base.AeaModelTest.check

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        self.write(phase_d_model())

    def tearDown(self):
        self.tmp.cleanup()

    def findings(self, result, rule):
        return [f for f in result["findings"] if f["rule"] == rule]

    def drop(self, model, **match):
        rels = model["technology"]["relationships"]
        model["technology"]["relationships"] = [r for r in rels if any(r.get(k) != v for k, v in match.items())]

    # ------------------------------------------------------------ check

    def test_phase_d_model_passes(self):
        code, result = self.check("d")
        self.assertEqual(code, 0, result["findings"])
        self.assertEqual(result["counts"]["unverified_rules_in_pack"], 0)
        self.assertEqual(self.findings(result, "not-in-rule-pack"), [])

    def test_phase_c_check_accepts_phase_d_appends(self):
        code, result = self.check("c")
        self.assertEqual(code, 0, result["findings"])

    def test_phase_d_source_form_is_enforced(self):
        model = phase_d_model()
        model["technology"]["elements"][0]["source"] = "infra notes, page 2"
        model["motivation"]["elements"][-1]["source"] = "Technology Architecture section 4"
        self.write(model)
        code, result = self.check("d")
        self.assertEqual(code, 1)
        self.assertEqual(sorted(f["element"] for f in self.findings(result, "source-traced")), ["con-tc-residency", "tsvc-hosting"])

    def test_empty_node_fails_g32_and_devices_count(self):
        model = phase_d_model()
        self.drop(model, source="node-platform", type="composition", target="sys-runtime")
        self.drop(model, source="node-platform", type="assignment")
        self.write(model)
        code, _ = self.check("d")
        self.assertEqual(code, 0)  # still hosts the artifact through its device
        self.drop(model, source="dev-server", type="assignment")
        self.write(model)
        _, result = self.check("d")
        hosts = self.findings(result, "node-hosts")
        self.assertEqual([(f["element"], f["rule_id"]) for f in hosts], [("node-platform", "G32")])
        model["technology"]["open_questions"] = [{"about": "node-platform", "question": "What runs on the platform?", "owner": "Head of Infrastructure"}]
        self.write(model)
        code, result = self.check("d")
        self.assertEqual(code, 0, result["findings"])
        self.assertEqual(len(self.findings(result, "node-hosts-pending")), 1)

    def test_unrealized_technology_service_fails_g33(self):
        model = phase_d_model()
        self.drop(model, source="tfn-scheduling", type="realization")
        self.write(model)
        _, result = self.check("d")
        self.assertEqual([(f["element"], f["rule_id"]) for f in self.findings(result, "technology-service-realized")], [("tsvc-hosting", "G33")])

    def test_unserved_application_fails_g34_and_question_downgrades(self):
        model = phase_d_model()
        self.drop(model, source="tsvc-hosting", type="serving", target="app-kyc")
        self.write(model)
        _, result = self.check("d")
        self.assertEqual([(f["element"], f["rule_id"]) for f in self.findings(result, "application-served")], [("app-kyc", "G34")])
        model["technology"]["open_questions"] = [{"about": "app-kyc", "question": "Where is the KYC engine hosted?", "owner": "CIO"}]
        self.write(model)
        code, result = self.check("d")
        self.assertEqual(code, 0, result["findings"])
        self.assertEqual(len(self.findings(result, "application-served-pending")), 1)

    def test_unowned_question_fails_g31(self):
        model = phase_d_model()
        model["technology"]["open_questions"] = [{"about": "node-platform", "question": "Which data centre?"}]
        self.write(model)
        _, result = self.check("d")
        self.assertEqual(len(self.findings(result, "question-owned")), 1)

    def test_unchecked_technology_link_is_not_in_pack(self):
        model = phase_d_model()
        model["technology"]["relationships"].append({"source": "sys-runtime", "type": "realization", "target": "req-tr-resilience"})
        self.write(model)
        _, result = self.check("d")
        self.assertEqual(len(self.findings(result, "not-in-rule-pack")), 1)

    # ------------------------------------------------------------ diff

    def diff_after(self, change):
        snap = self.repo / "snap.json"
        self.write(phase_c_model())
        self.run_cli("snapshot", "--repository", str(self.repo), "--out", str(snap))
        model = phase_d_model()
        change(model)
        self.write(model)
        return self.run_cli("diff", "--repository", str(self.repo), "--since", str(snap), "--phase", "d")[1]

    def test_diff_phase_d_allows_technology_and_appended_motivation(self):
        result = self.diff_after(lambda model: None)
        self.assertEqual(len(result["added"]), 10)
        self.assertEqual(len(result["relationships_added"]), 12)
        self.assertEqual((result["added_outside_phase"], result["changed_outside_phase"], result["relationships_outside_phase"]), ([], [], []))

    def test_diff_phase_d_flags_application_and_other_changes(self):
        def change(model):
            model["application"]["elements"][0]["name"] = "Renamed Portal"
            model["application"]["elements"].append({"id": "app-new", "type": "Logical Application Component", "name": "New", "source": "assumption"})
            model["motivation"]["elements"].append({"id": "goal-new", "type": "Goal", "name": "New goal", "source": "assumption"})
            model["business"]["relationships"].append({"source": "ou-ops", "type": "association", "target": "app-portal", "label": "owns"})
        result = self.diff_after(change)
        self.assertEqual(sorted(e["id"] for e in result["added_outside_phase"]), ["app-new", "goal-new"])
        self.assertEqual([e["id"] for e in result["changed_outside_phase"]], ["app-portal"])
        self.assertEqual([r["relationship"] for r in result["relationships_outside_phase"]], ["ou-ops -[association:owns]-> app-portal"])

    # ------------------------------------------------------------ export and render

    def test_export_is_deterministic_with_technology_types(self):
        first, second = self.repo / "a.xml", self.repo / "b.xml"
        for out in (first, second):
            self.assertEqual(self.run_cli("export", "--repository", str(self.repo), "--format", "archimate-xml", "--out", str(out))[0], 0)
        data = first.read_bytes()
        self.assertEqual(data, second.read_bytes())
        self.assertNotIn(b"\r", data)
        ns, xsi = {"a": aea_model.ARCHIMATE_NS}, f"{{{aea_model.XSI_NS}}}type"
        root = ET.fromstring(data)
        types = {e.get("identifier"): e.get(xsi) for e in root.findall("a:elements/a:element", ns)}
        expected = {"id-tsvc-hosting": "TechnologyService", "id-sys-runtime": "SystemSoftware", "id-node-platform": "Node", "id-dev-server": "Device",
                    "id-tfn-scheduling": "TechnologyFunction", "id-art-portal-image": "Artifact", "id-net-lan": "CommunicationNetwork", "id-path-link": "Path"}
        self.assertEqual({k: types[k] for k in expected}, expected)

    def test_views_render_and_reproduce(self):
        self.run_cli("render", "--repository", str(self.repo))
        views = self.repo / "views"
        first = {p.name: p.read_bytes() for p in views.glob("*.md")}
        for file in ("technology-portfolio.md", "technology-application.md", "deployment.md"):
            self.assertIn(file, first)
            self.assertNotIn(b"\r", first[file], file)
        portfolio = first["technology-portfolio.md"].decode("utf-8")
        self.assertIn("| Onboarding Platform `node-platform` | Physical Technology Component | Container Runtime, Rack Server |  | Workload Scheduling |  |  |", portfolio)
        self.assertIn("| Rack Server `dev-server` | Device |  |  | Portal Image |  |  |", portfolio)
        deployment = first["deployment.md"].decode("utf-8")
        self.assertIn("| Portal Image `art-portal-image` | Onboarding Portal | Rack Server | Technology Architecture, Artifacts, AR1 |", deployment)
        matrix = first["technology-application.md"].decode("utf-8")
        self.assertIn("| Application Hosting `tsvc-hosting` | x | x |", matrix)
        self.run_cli("render", "--repository", str(self.repo))
        self.assertEqual(first, {p.name: p.read_bytes() for p in views.glob("*.md")})
        self.assertIn("## Technology Service", first["gap-analysis.md"].decode("utf-8"))


class MessyMemoExampleTest(unittest.TestCase):
    """The shipped example is checked through every phase and its generated files match a fresh run."""
    run_cli = base.AeaModelTest.run_cli

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "architecture"
        shutil.copytree(EXAMPLE, self.repo)

    def tearDown(self):
        self.tmp.cleanup()

    def test_every_phase_check_has_no_errors(self):
        for phase in ("a", "b", "c", "d", "ef"):
            code, result = self.run_cli("check", "--repository", str(self.repo), "--phase", phase)
            self.assertEqual(code, 0, (phase, [f for f in result["findings"] if f["severity"] == "error"]))
        self.assertEqual((result["counts"]["elements"], result["counts"]["relationships"]), (115, 254))  # through Phases E and F (v0.5)

    def test_diff_phase_ef_stays_in_phase(self):
        """The committed snapshot is the model before Phases E and F (v0.5); before v0.5 it was the model before Phase D."""
        _, result = self.run_cli("diff", "--repository", str(self.repo), "--since", str(self.repo / "views" / ".snapshot.json"), "--phase", "ef")
        self.assertEqual((len(result["added"]), len(result["relationships_added"]), len(result["changed"])), (21, 116, 0))
        self.assertEqual((result["added_outside_phase"], result["changed_outside_phase"], result["relationships_outside_phase"]), ([], [], []))

    def test_committed_export_and_views_are_current(self):
        out = Path(self.tmp.name) / "fresh.xml"
        self.run_cli("export", "--repository", str(self.repo), "--format", "archimate-xml", "--out", str(out))
        self.assertEqual(out.read_bytes(), (EXAMPLE / "exports" / "archimate-model.xml").read_bytes())
        self.run_cli("render", "--repository", str(self.repo))
        for file in ("capability-map.md", "motivation-trace.md", "technology-portfolio.md", "technology-application.md", "deployment.md", "gap-analysis.md", "roadmap.md", "gaps.md", "work-packages.md"):
            self.assertEqual((self.repo / "views" / file).read_bytes(), (EXAMPLE / "views" / file).read_bytes(), file)


if __name__ == "__main__":
    unittest.main()
