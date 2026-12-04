import pathlib
import unittest
import xml.etree.ElementTree as ET

class ArtworkTests(unittest.TestCase):
    def test_source_icons_are_self_contained(self):
        root = pathlib.Path(__file__).resolve().parents[1] / "assets" / "source"
        a, b = [root / (name + ".svg") for name in ("engineering", "dealer")]
        self.assertNotEqual(a.read_bytes(), b.read_bytes())
        for p in (a, b):
            tree = ET.parse(p).getroot()
            self.assertEqual(tree.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertEqual(tree.attrib["viewBox"], "0 0 96 96")
            self.assertTrue(any(el.tag.endswith("}path") for el in tree.iter()))
            for el in tree.iter():
                self.assertIn(el.tag.split("}")[-1], {"svg", "g", "rect", "path"})
                self.assertFalse(any("href" in k or k.startswith("on") for k in el.attrib))

if __name__ == "__main__":
    unittest.main()
