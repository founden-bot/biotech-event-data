import io
import json
import unittest
from unittest.mock import patch

from newscience import (
    NewScience,
    __version__,
    coverage,
    discoveries,
    evaluate_paper,
    evaluate_portfolio,
    expected_readouts,
    fda_decisions,
    mcp_tools,
)
from newscience.cli import main as cli_main


class TestNewSciencePortfolioUnit(unittest.TestCase):
    def test_version(self):
        self.assertEqual(__version__, "0.3.1")

    def test_portfolio_payload_and_formats(self):
        client = NewScience()
        with patch.object(client, "post", return_value={"summary": {"integrity_grade": "A"}}) as m:
            res = client.evaluate_portfolio(
                identifiers=["10.1038/s41586-021-03819-2"],
                portfolio_name="Unit Test",
                format="json",
            )
            self.assertEqual(res["summary"]["integrity_grade"], "A")
            m.assert_called_once_with(
                "/api/v1/evaluate-portfolio",
                {
                    "format": "json",
                    "identifiers": ["10.1038/s41586-021-03819-2"],
                    "portfolio_name": "Unit Test",
                },
                expect_text=False,
            )

    def test_portfolio_markdown_cli(self):
        with patch.object(NewScience, "evaluate_portfolio", return_value="# Portfolio Report\n") as m:
            buf = io.StringIO()
            with patch("sys.stdout", buf):
                rc = cli_main(["portfolio", "10.1038/s41586-021-03819-2", "--format", "markdown", "--name", "Demo"])
            self.assertEqual(rc, 0)
            self.assertIn("# Portfolio Report", buf.getvalue())
            m.assert_called_once()


class TestNewScienceLive(unittest.TestCase):
    def test_evaluate_portfolio(self):
        res = evaluate_portfolio(
            identifiers=["10.1038/s41586-021-03819-2", "10.1038/nature25792"],
            portfolio_name="CI Live Portfolio Test",
            format="json",
        )
        self.assertIn("summary", res)
        self.assertEqual(res["summary"]["evaluated_count"], 2)
        self.assertIn("integrity_grade", res["summary"])
        self.assertIn("markdown_dossier", res)
        self.assertIn("CI Live Portfolio Test", res["markdown_dossier"])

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
