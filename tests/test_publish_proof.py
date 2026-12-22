import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "labs" / "publish-proof"
spec = importlib.util.spec_from_file_location("publish_proof", ROOT / "scripts" / "check.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class PublishProofTest(unittest.TestCase):
    def setUp(self):
        self.ledger = json.loads((ROOT / "examples" / "ready.json").read_text(encoding="utf-8"))
        self.now = mod.parse_time("2026-12-08T13:00:00Z")

    def report(self):
        return mod.evaluate(self.ledger, self.now)

    def has(self, code, status="BLOCK"):
        r = self.report()
        self.assertEqual(r["status"], status)
        self.assertIn(code, [f["code"] for f in r["findings"]])

    def test_ready(self):
        self.assertEqual(self.report()["status"], "PASS")
    def test_fixture_blocked(self):
        self.ledger = json.loads((ROOT / "examples" / "blocked.json").read_text(encoding="utf-8"))
        self.has("publication_date_changed")
    def test_stale_headline(self):
        self.ledger["published_at"] = "2026-12-06T12:00:00Z"
        self.has("stale_headline")
    def test_evergreen_not_headline(self):
        self.ledger.update(kind="guide", headline=False, published_at="2026-11-01T12:00:00Z")
        self.assertEqual(self.report()["status"], "PASS")
    def test_future(self):
        self.ledger["published_at"] = "2026-12-09T12:00:00Z"
        self.has("future_timestamp")
    def test_timezone(self):
        self.ledger["published_at"] = "2026-12-08T12:00:00"
        self.has("invalid_timestamp")
    def test_missing_source(self):
        self.ledger["claims"][0]["source_ids"] = ["x"]
        self.has("unlinked_claim")
    def test_no_evidence(self):
        self.ledger["claims"][0]["evidence"] = ""
        self.has("missing_evidence_note")
    def test_uncertain(self):
        self.ledger["claims"][0]["state"] = "uncertain"
        self.has("uncertain_claim", "REVIEW")
    def test_stale_check(self):
        self.ledger["sources"][0]["checked_at"] = "2026-12-06T12:00:00Z"
        self.has("source_check_stale", "REVIEW")
    def test_cover(self):
        self.ledger["cover"]["rights"] = "unknown"
        self.has("unresolved_cover_rights")
    def test_no_alt(self):
        self.ledger["cover"]["rights"] = "owned"
        self.has("missing_alt_text", "REVIEW")
    def test_url_credentials(self):
        self.ledger["sources"][0]["url"] = "https://user:pass@example.org"
        self.has("invalid_source_url")
    def test_duplicate_source(self):
        self.ledger["sources"].append(copy.deepcopy(self.ledger["sources"][0]))
        self.has("missing_or_duplicate_source_id")
    def test_bad_input_types(self):
        self.ledger["claims"] = [{"source_ids": [{}], "state": []}]
        self.has("unlinked_claim")
    def test_duplicate_json(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=mod.pairs)
    def test_no_mutation(self):
        before = copy.deepcopy(self.ledger)
        self.assertEqual(self.report(), self.report())
        self.assertEqual(before, self.ledger)
