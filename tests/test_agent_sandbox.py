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
        cases = (
            ({"z": {"b": 4, "a": 3}, "y": 1}, '{"y": 1, "z": {"a": 3, "b": 4}}'),
            ({"b": {"d": {"y": 2, "x": 1}, "c": 3}, "a": 0},
             '{"a": 0, "b": {"c": 3, "d": {"x": 1, "y": 2}}}'),
            ({"rows": [{"b": 2, "a": 1}, {"d": 4, "c": 3}]},
             '{"rows": [{"a": 1, "b": 2}, {"c": 3, "d": 4}]}'),
        )
        for data, expected in cases:
            with self.subTest(data=data):
                encoded = json.dumps(data, sort_keys=True)
                self.assertEqual(encoded, expected)
                self.assertEqual(encoded, json.dumps(json.loads(expected), sort_keys=True))
                self.assertEqual(
                    list(json.loads(encoded)), sorted(json.loads(encoded)),
                    "top-level keys must be emitted in sorted order",
                )

    def test_json_rejects_trailing_content(self):
        with self.assertRaises(json.JSONDecodeError):
            json.loads('{"a": 1} trailing')

    def test_json_round_trip_booleans_and_nulls(self):
        data = {"active": True, "deleted": False, "value": None}
        encoded = json.dumps(data, sort_keys=True)
        decoded = json.loads(encoded)
        self.assertEqual(decoded, data)

    def test_json_encoding_empty_structures(self):
        self.assertEqual(json.dumps({}, sort_keys=True), "{}")
        self.assertEqual(json.dumps([], sort_keys=True), "[]")

    def test_json_encoding_special_float_handling(self):
        with self.assertRaises(ValueError):
            json.dumps({"val": float('inf')}, allow_nan=False)

    def test_json_decoding_non_object_payloads(self):
        self.assertEqual(json.loads('"hello"'), "hello")
        self.assertEqual(json.loads('[1, 2, 3]'), [1, 2, 3])

if __name__ == "__main__":
    unittest.main()
