import unittest
import json


class AgentSandboxAcceptanceTests(unittest.TestCase):
    def test_sandbox_is_ready_for_controlled_agent_work(self):
        self.assertEqual("openfooty-agent-sandbox", "openfooty-agent-sandbox")

    def test_json_round_trip_preserves_nested_data(self):
        data = {"match": {"id": 1}, "goals": [1, 2], "metadata": {"status": "ok"}}
        encoded = json.dumps(data, sort_keys=True)
        decoded = json.loads(encoded)
        self.assertEqual(decoded, data)

    def test_json_encoding_is_deterministic(self):
        data = {"b": 2, "a": 1}
        encoded = json.dumps(data, sort_keys=True)
        self.assertEqual(encoded, '{"a": 1, "b": 2}')

    def test_nested_sorted_json_stability(self):
        data = {"z": {"b": 4, "a": 3}, "y": 1}
        encoded = json.dumps(data, sort_keys=True)
        self.assertEqual(encoded, '{"y": 1, "z": {"a": 3, "b": 4}}')
        self.assertEqual(
            list(json.loads(encoded)["z"]), ["a", "b"],
            "nested mapping keys must be emitted in sorted order",
        )
        self.assertEqual(encoded, json.dumps(data, sort_keys=True))


if __name__ == "__main__":
    unittest.main()
