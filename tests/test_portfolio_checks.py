"""Offline tests for portfolio data integrity, claims checks, and public safety.

Run: python3 -m unittest discover -s tests -v
"""
import importlib.util
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class PortfolioChecksTest(unittest.TestCase):
    def test_claims_check_passes(self):
        mod = load_module("check_claims", ROOT / "tools" / "checks" / "check_claims.py")
        self.assertEqual(mod.main(), 0)

    def test_claims_check_scans_components(self):
        mod = load_module("check_claims", ROOT / "tools" / "checks" / "check_claims.py")
        with tempfile.TemporaryDirectory() as td:
            comp = Path(td) / "src" / "components" / "Fake.tsx"
            comp.parent.mkdir(parents=True)
            comp.write_text('export function Fake() { return <p>999K+ users</p>; }\n', encoding="utf-8")
            old_root = mod.ROOT
            try:
                mod.ROOT = Path(td)
                figs = mod.figures_in([comp])
                self.assertIn("999K+", figs)
            finally:
                mod.ROOT = old_root

    def test_public_safe_passes(self):
        mod = load_module("check_public_safe", ROOT / "tools" / "checks" / "check_public_safe.py")
        old_argv = sys.argv[:]
        try:
            sys.argv = ["check_public_safe.py"]
            self.assertEqual(mod.main(), 0)
        finally:
            sys.argv = old_argv

    def test_key_figures_exist_in_ledger(self):
        claims_ts = (ROOT / "src" / "data" / "claims.ts").read_text(encoding="utf-8")
        ledger = (ROOT / "docs" / "CLAIMS_LEDGER.md").read_text(encoding="utf-8")
        m = re.search(r"KEY_FIGURES\s*=\s*\[(.*?)\]", claims_ts, re.S)
        self.assertIsNotNone(m, "KEY_FIGURES array not found in src/data/claims.ts")
        figs = re.findall(r"'([^']+)'", m.group(1))
        self.assertGreaterEqual(len(figs), 1)
        tokens = set(re.findall(r"`([^`]+)`", ledger))
        for fig in figs:
            normalized = fig.lstrip("-")
            self.assertTrue(
                fig in tokens or normalized in tokens,
                f"KEY_FIGURE {fig!r} is missing from docs/CLAIMS_LEDGER.md",
            )

    def test_homepage_featured_case_studies_exist(self):
        cs_ts = (ROOT / "src" / "data" / "caseStudies.ts").read_text(encoding="utf-8")
        ids = set(re.findall(r"id:\s*'([a-z0-9-]+)'", cs_ts))
        m = re.search(r"homepageFeaturedCaseStudies\s*=\s*\[(.*?)\]", cs_ts, re.S)
        self.assertIsNotNone(m, "homepageFeaturedCaseStudies list missing")
        featured = re.findall(r"'([a-z0-9-]+)'", m.group(1))
        self.assertEqual(len(featured), 4)
        for fid in featured:
            self.assertIn(fid, ids, f"Featured case study {fid!r} missing from caseStudies")

    def test_no_placeholder_dates_in_case_studies(self):
        cs_ts = (ROOT / "src" / "data" / "caseStudies.ts").read_text(encoding="utf-8")
        dates = re.findall(r"publishedAt:\s*'([^']+)'", cs_ts)
        self.assertGreaterEqual(len(dates), 10)
        self.assertNotIn("2024-01-15", dates)


if __name__ == "__main__":
    unittest.main()
