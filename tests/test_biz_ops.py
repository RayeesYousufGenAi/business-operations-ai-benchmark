import unittest

from biz_ops.migration import validate_migration


class TestBizOps(unittest.TestCase):
    def test_detects_missing_duplicate_and_mismatched_records(self):
        src = [{"id": "1", "name": "Course A"}, {"id": "2", "name": "Course B"}]
        tgt = [{"id": "1", "name": "Course X"}, {"id": "1", "name": "Course X"}]
        res = validate_migration(src, tgt)
        self.assertFalse(res["valid"])
        self.assertEqual(res["missing_keys"], ["2"])
        self.assertEqual(res["duplicate_keys"], ["1"])
        self.assertEqual(res["mismatched_keys"], ["1"])


if __name__ == "__main__":
    unittest.main()
