"""Controls for structural safeguards, not empirical tests of a physical theory."""

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from seed_g.graph import GraphError, load_json, mermaid, summary, validate  # noqa: E402


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.diffusion = load_json(ROOT / "data/graphs/diffusion.json")
        self.oscillators = load_json(ROOT / "data/graphs/oscillators.json")

    def test_known_fixtures_are_structurally_valid(self):
        for document in (self.diffusion, self.oscillators):
            self.assertEqual(validate(document), [])
            self.assertEqual(document["purpose"], "known_instrument_fixture")

    def test_unknown_reference_is_rejected(self):
        self.diffusion["relations"][-1]["inputs"].append("law.missing")
        self.assertIn("unknown node law.missing", "\n".join(validate(self.diffusion)))

    def test_duplicate_identifiers_are_rejected(self):
        self.diffusion["nodes"].append(copy.deepcopy(self.diffusion["nodes"][0]))
        self.assertIn("duplicate identifier", "\n".join(validate(self.diffusion)))

    def test_unknown_relation_kind_is_rejected(self):
        self.diffusion["relations"][-1]["kind"] = "looks_like_therefore_causes"
        self.assertTrue(validate(self.diffusion))

    def test_derivation_needs_premises_and_conditions(self):
        for key in ("inputs", "conditions"):
            document = copy.deepcopy(self.diffusion)
            document["relations"][-1][key] = []
            self.assertTrue(validate(document), key)

    def test_derivation_output_cannot_already_be_an_input_or_condition(self):
        for key in ("inputs", "conditions"):
            document = copy.deepcopy(self.diffusion)
            edge = document["relations"][-1]
            edge["outputs"] = [edge[key][0]]
            self.assertIn("an output cannot be its own premise", "\n".join(validate(document)), key)

    def test_context_and_quantity_role_are_required(self):
        for key in ("context", "quantity"):
            document = copy.deepcopy(self.diffusion)
            del document["nodes"][0][key]
            self.assertTrue(validate(document), key)

    def test_source_reference_must_resolve(self):
        self.diffusion["nodes"][0]["provenance"][0]["source"] = "source.missing"
        self.assertIn("unknown source", "\n".join(validate(self.diffusion)))

    def test_condition_is_typed_not_any_arbitrary_node(self):
        self.diffusion["relations"][-1]["conditions"] = ["quantity.diffusivity"]
        self.assertIn("not a condition node", "\n".join(validate(self.diffusion)))

    def test_cross_context_equivalence_requires_mapping(self):
        edge = self.oscillators["relations"][-1]
        edge["kind"] = "equivalence"
        del edge["mapping"]
        self.assertIn("cross-context reasoning requires", "\n".join(validate(self.oscillators)))

    def test_condition_only_context_mismatch_requires_mapping(self):
        self.diffusion["contexts"].append({"id": "context.other", "description": "A different model context."})
        condition_id = self.diffusion["relations"][-1]["conditions"][0]
        condition = next(n for n in self.diffusion["nodes"] if n["id"] == condition_id)
        condition["context"] = "context.other"
        self.assertIn("cross-context reasoning requires", "\n".join(validate(self.diffusion)))

    def test_relation_only_context_mismatch_requires_mapping(self):
        self.diffusion["contexts"].append({"id": "context.other", "description": "A different model context."})
        self.diffusion["relations"][-1]["context"] = "context.other"
        self.assertIn("cross-context reasoning requires", "\n".join(validate(self.diffusion)))

    def test_numerical_check_cannot_be_promoted_to_exact_equivalence(self):
        for status in ("numerical_checked", "empirical"):
            document = copy.deepcopy(self.oscillators)
            edge = document["relations"][-1]
            edge["kind"] = "equivalence"
            edge["verification"]["status"] = status
            self.assertIn("cannot certify exact equivalence", "\n".join(validate(document)))

    def test_checked_status_requires_an_evidence_locator(self):
        self.diffusion["relations"][-1]["verification"]["evidence"] = []
        self.assertIn("requires evidence locators", "\n".join(validate(self.diffusion)))

    def test_correlation_requires_a_data_basis(self):
        self.oscillators["relations"][-1]["kind"] = "correlation"
        self.assertIn("dataset/distribution basis", "\n".join(validate(self.oscillators)))

    def test_limit_requires_a_path_or_validity_statement(self):
        self.diffusion["relations"][-1]["kind"] = "limit"
        self.assertIn("limit-path statement", "\n".join(validate(self.diffusion)))

    def test_coupling_cycles_are_not_confused_with_proof_dependencies(self):
        first = copy.deepcopy(self.oscillators["relations"][-1])
        first["kind"] = "coupling"
        first["id"] = "relation.coupled_forward"
        second = copy.deepcopy(first)
        second["id"] = "relation.coupled_return"
        second["inputs"], second["outputs"] = second["outputs"], second["inputs"]
        self.oscillators["relations"] = [first, second]
        # This control only verifies that cycles can be represented. It is not
        # a physical assertion that the two standalone example devices interact.
        self.oscillators["purpose"] = "negative_control"
        self.assertEqual(validate(self.oscillators), [])

    def test_export_preserves_joint_premises(self):
        text = mermaid([self.diffusion])
        # Both authored laws point into the same relation node.
        node_order = sorted(n["id"] for n in self.diffusion["nodes"])
        edge_order = sorted(e["id"] for e in self.diffusion["relations"])
        relation_id = "g0_r" + str(edge_order.index("relation.derive_diffusion"))
        for premise in ("law.continuity", "law.fick"):
            node_id = "g0_n" + str(node_order.index(premise))
            self.assertIn(f"{node_id} --> {relation_id}", text)
        self.assertIn("-. condition .->", text)

    def test_export_is_deterministic_and_labels_are_inert(self):
        self.diffusion["nodes"][0]["label"] = 'rho\"\n<script>alert(1)</script>'
        original = mermaid([self.diffusion, self.oscillators])
        shuffled = copy.deepcopy(self.diffusion)
        shuffled["nodes"].reverse()
        shuffled["relations"].reverse()
        self.assertEqual(original, mermaid([self.oscillators, shuffled]))
        self.assertNotIn("<script>", original)
        self.assertIn("&quot;", original)

    def test_duplicate_json_keys_and_nonfinite_values_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            for content in ('{"id":"a","id":"b"}', '{"x":NaN}', '{"x":Infinity}',
                            '{"x":-Infinity}', '{"x":1e309}', '{"x":-1e309}'):
                path.write_text(content, encoding="utf-8")
                with self.assertRaises(GraphError):
                    load_json(path)

    def test_summary_does_not_assert_scientific_validation(self):
        item = summary(self.diffusion)
        self.assertIn("author-supplied", item["interpretation"])
        self.assertNotIn("empirical", item["declared_verification"])

    def test_cli_summary_and_export(self):
        command = [sys.executable, str(ROOT / "graph.py")]
        inputs = [str(ROOT / "data/graphs/diffusion.json"), str(ROOT / "data/graphs/oscillators.json")]
        expected_ids = {load_json(Path(path))["id"] for path in inputs}
        result = subprocess.run(command + ["summary"] + inputs, cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({item["id"] for item in json.loads(result.stdout)}, expected_ids)
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "map.mmd"
            result = subprocess.run(command + ["export"] + inputs + ["--output", str(output)], cwd=ROOT,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(output.read_text(encoding="utf-8").startswith("flowchart TD"))

    def test_cli_rejects_bad_input_without_writing_export(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "bad.json"
            output = Path(directory) / "map.mmd"
            source.write_text('{"schema_version":"invented"}', encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "graph.py"), "export", str(source),
                                     "--output", str(output)], cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
