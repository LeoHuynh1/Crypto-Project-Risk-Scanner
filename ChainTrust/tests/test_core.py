import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chaintrust_core import validate_request, parse_explorer_payload

class ChainTrustTests(unittest.TestCase):
    def test_valid_address(self):
        self.assertEqual(validate_request("1", "0x" + "a"*40), (True, None))
    def test_invalid_address(self):
        self.assertFalse(validate_request("1", "0x123")[0])
    def test_unknown_chain(self):
        self.assertFalse(validate_request("999", "0x" + "a"*40)[0])
    def test_verified_source(self):
        p = {"status":"1","result":[{"SourceCode":"contract X {}","ContractName":"X","CompilerVersion":"v0.8.20"}]}
        r = parse_explorer_payload(p, "1", "0x" + "a"*40, "fixed-time")
        self.assertTrue(r["ok"])
        self.assertTrue(r["source_reported_verified"])
        self.assertEqual(r["retrieved_at"], "fixed-time")
    def test_unverified_source(self):
        p = {"status":"1","result":[{"SourceCode":""}]}
        self.assertFalse(parse_explorer_payload(p, "1", "0x" + "a"*40)["source_reported_verified"])
    def test_empty_result(self):
        self.assertFalse(parse_explorer_payload({"status":"0","result":"none"}, "1", "0x" + "a"*40)["ok"])

if __name__ == "__main__":
    unittest.main()
