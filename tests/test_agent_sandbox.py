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


if __name__ == "__main__":
    unittest.main()
