import unittest
from pathlib import Path
from ddxplus_audit import read_json, decode_token, make_graph


class PreparationChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ref = Path(__file__).parent / "reference"
        cls.e = read_json(ref / "release_evidences.english.json")
        cls.c = read_json(ref / "release_conditions.english.v2.json")

    def test_binary_present(self):
        row = decode_token("E_91", self.e)
        self.assertEqual(row["value"], 1)
        self.assertFalse(row["is_default"])

    def test_default_is_not_positive(self):
        self.assertTrue(decode_token("E_57_@_V_123", self.e)["is_default"])
        self.assertTrue(decode_token("E_204_@_V_10", self.e)["is_default"])

    def test_invalid_values_fail(self):
        for token in ["E_9999", "E_56", "E_56_@_9999", "E_91_@_1"]:
            with self.subTest(token=token), self.assertRaises(ValueError):
                decode_token(token, self.e)

    def test_numeric_value(self):
        self.assertEqual(decode_token("E_56_@_4", self.e)["answer_en"], "4")

    def test_graph_does_not_depend_on_target(self):
        decoded = [decode_token("E_91", self.e)]
        a = {"AGE": "18", "SEX": "M", "PATHOLOGY": "URTI"}
        b = {"AGE": "18", "SEX": "M", "PATHOLOGY": "Pneumonia"}
        ga = make_graph(a, decoded, self.e, self.c)
        gb = make_graph(b, decoded, self.e, self.c)
        self.assertEqual(ga, gb)
        self.assertEqual(sum(n["type"] == "disease" for n in ga["nodes"]), 49)
        self.assertNotIn("PATHOLOGY", str(ga))


if __name__ == "__main__":
    unittest.main()
