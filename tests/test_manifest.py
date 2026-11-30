import json, pathlib, unittest
root=pathlib.Path(__file__).resolve().parents[1]
class ManifestTest(unittest.TestCase):
    def test_direct_entries_only(self):
        m=json.loads((root/"engineering-dealer-menus/mod.json").read_text())
        c=json.loads((root/"research/launcher-candidate.json").read_text())
        self.assertEqual(set(m),{"id","name","version","hmgapi","authors","description","system","provides"})
        self.assertEqual(m["id"],"engineering-dealer-menus")
        self.assertEqual(m["version"],"1.0.0")
        self.assertEqual(m["system"],[{"model":["DL322"],"region":"USA","firmware":"260507"}])
        self.assertEqual(set(m["provides"]),{"launcher"})
        entries=m["provides"]["launcher"]
        self.assertEqual(len(entries),2)
        for e,expected,name in zip(entries,c["provides"]["launcher"],("engineering","dealer")):
            self.assertEqual({k:e[k] for k in expected},expected)
            for variant in ("icon","icon_night","icon_disabled","icon_disabled_night"):
                self.assertEqual(e[variant],f"icons/{name}/{variant}.png")
if __name__=="__main__":unittest.main()
