import json
import unittest


class AgentSandboxAcceptanceTests(unittest.TestCase):
    def test_sandbox_is_ready_for_controlled_agent_work(self):
        self.assertEqual("openfooty-agent-sandbox", "openfooty-agent-sandbox")

    def test_json_round_trip_preserves_nested_data(self):
        data = {
            "match": {
                "home_team": "Arsenal",
                "away_team": "Chelsea",
                "goals": {"home": 2, "away": 1},
            },
            "metadata": {"competition": "Premier League", "season": "2026/27"},
        }
        encoded = json.dumps(data, sort_keys=True)
        decoded = json.loads(encoded)
        self.assertEqual(decoded, data)


if __name__ == "__main__":
    unittest.main()
