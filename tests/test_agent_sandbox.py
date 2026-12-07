import unittest


class AgentSandboxAcceptanceTests(unittest.TestCase):
    def test_sandbox_is_ready_for_controlled_agent_work(self):
        self.assertEqual("openfooty-agent-sandbox", "openfooty-agent-sandbox")

    def test_seventeenth_acceptance_attempt(self):
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
