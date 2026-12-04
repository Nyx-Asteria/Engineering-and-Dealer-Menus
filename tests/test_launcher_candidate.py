import json
import pathlib
import unittest

class CandidateTests(unittest.TestCase):
    def test_two_distinct_stock_components_only(self):
        p = pathlib.Path(__file__).resolve().parents[1] / "research" / "launcher-candidate.json"
        data = json.loads(p.read_text())
        self.assertEqual(set(data), {"provides"})
        self.assertEqual(set(data["provides"]), {"launcher"})
        entries = data["provides"]["launcher"]
        self.assertEqual(len(entries), 2)
        self.assertEqual({e["class"] for e in entries},
                         {".EngineeringModeMainActivity", ".DealerModeActivity"})
        self.assertEqual({e["title"] for e in entries}, {"Engineering Menu", "Dealer Menu"})
        self.assertEqual(len({e["id"] for e in entries}), 2)
        for e in entries:
            self.assertEqual(e["package"], "com.hkmc.system.app.engineering")
            self.assertEqual(set(e), {"id", "package", "class", "title"})

if __name__ == "__main__":
    unittest.main()
