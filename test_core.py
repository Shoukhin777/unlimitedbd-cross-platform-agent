# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_snapshot(self):
        r=run(E)["samples"][0];self.assertEqual(r["agent"],"demo-agent");self.assertNotIn("hostname",r)
    def test_volume(self):
        r=run(E)["samples"][0]["volume"];self.assertGreater(r["total_bytes"],0);self.assertLessEqual(r["free_bytes"],r["total_bytes"])
    def test_memory(self):
        from core import parse_mem;self.assertEqual(parse_mem("MemTotal: 100 kB\nMemAvailable: 20 kB\n")["available_bytes"],20480)
    def test_invalid_memory(self):
        from core import parse_mem;self.assertRaises(ValueError,parse_mem,"MemTotal: 100 kB")
    def test_count(self):
        self.assertRaises(ValueError,run,dict(E,samples=0))
    def test_interval(self):
        self.assertRaises(ValueError,run,dict(E,samples=2,interval_seconds=0))
    def test_append(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"samples.jsonl";run(E,d,p);run(E,d,p);self.assertEqual(len(p.read_text().splitlines()),2)
    def test_invalid_volume(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"file";p.touch();self.assertRaises(ValueError,run,E,p)
