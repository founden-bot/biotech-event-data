import unittest
from newscience import (
    NewScience,
    coverage,
    discoveries,
    evaluate_paper,
    expected_readouts,
    fda_decisions,
    mcp_tools,
)


class TestNewScienceLive(unittest.TestCase):
    def test_evaluate_paper_doi(self):
        ev = evaluate_paper("10.1038/s41586-021-03819-2")
        self.assertIn("ndi", ev)
        self.assertGreater(ev["ndi"]["total_score"], 50)
        self.assertIn("paper", ev)

    def test_discoveries_cross_discipline(self):
        res = discoveries(limit=5)
        items = res.get("discoveries", res.get("items", []))
        self.assertGreaterEqual(len(items), 1)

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
        self.assertGreaterEqual(len(tools), 40)
        names = {t.get("name") for t in tools}
        self.assertIn("evaluate_paper", names)


if __name__ == "__main__":
    unittest.main()
