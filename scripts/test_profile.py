import copy
import json
from pathlib import Path
import unittest
from validate_profile import validate


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile = json.loads((Path(__file__).parent.parent / "assets/writing-profile.json").read_text())

    def test_valid(self):
        self.assertEqual(validate(self.profile), 1)

    def test_schema(self):
        self.profile["schema_version"] = True
        with self.assertRaises(ValueError):
            validate(self.profile)

    def test_extra_field(self):
        self.profile["profiles"][0]["raw_samples"] = ["private"]
        with self.assertRaises(ValueError):
            validate(self.profile)

    def test_approval(self):
        self.profile["profiles"][0]["status"] = "approved"
        with self.assertRaises(ValueError):
            validate(self.profile)

    def test_multiple(self):
        p = copy.deepcopy(self.profile["profiles"][0])
        p["language"], p["name"] = "ar", "Syrian"
        self.profile["profiles"].append(p)
        self.assertEqual(validate(self.profile), 2)

if __name__ == "__main__":
    unittest.main()
