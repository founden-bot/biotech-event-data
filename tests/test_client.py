import unittest
from newscience import NewScience, coverage, fda_decisions, expected_readouts, mcp_tools


class TestNewScienceLive(unittest.TestCase):
    def test_coverage(self):
        c = coverage()
        self.assertGreater(c["total"], 500)
        self.assertGreater(c["total_events"], 3000)

    def test_fda_decisions(self):
        d = fda_decisions()
        self.assertGreater(d["count"], 50)
        self.assertIsInstance(d["decisions"], list)

    def test_expected_readouts(self):
        r = expected_readouts()
        self.assertGreater(r["count"], 100)

    def test_jpm_schedule(self):
        j = NewScience().jpm_schedule()
        self.assertEqual(j["conference"]["id"], "jpm-healthcare-2027")

    def test_mcp_tools(self):
        tools = mcp_tools()
        self.assertGreaterEqual(len(tools), 30)


if __name__ == "__main__":
    unittest.main()
