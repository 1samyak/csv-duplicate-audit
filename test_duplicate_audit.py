from io import StringIO
import unittest
from duplicate_audit import find_duplicates


class DuplicateTests(unittest.TestCase):
    def test_composite_key(self):
        result = find_duplicates(StringIO("a,b\nx,1\nx,2\nx,1\n"), ["a", "b"])
        self.assertEqual(result["groups"], [[2, 4]])

    def test_missing_not_duplicates(self):
        result = find_duplicates(StringIO("a,b\nx,\nx,\nx,1\n"), ["a", "b"])
        self.assertEqual(result["missing_key_lines"], [2, 3])
        self.assertEqual(result["duplicate_rows"], 0)

    def test_excess_count(self):
        result = find_duplicates(StringIO("a\nx\nx\n x \n"), ["a"])
        self.assertEqual(result["duplicate_rows"], 2)

    def test_bad_keys(self):
        for keys in ([], ["b"], ["a", "a"]):
            with self.subTest(keys=keys), self.assertRaises(ValueError):
                find_duplicates(StringIO("a\nx\n"), keys)

    def test_ragged(self):
        with self.assertRaises(ValueError):
            find_duplicates(StringIO("x,y\n1\n"), ["x"])


if __name__ == "__main__":
    unittest.main()
