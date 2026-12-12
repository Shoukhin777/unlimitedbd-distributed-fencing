# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_stale(self):
        self.assertFalse(run(E)["results"][3]["accepted"])
    def test_value(self):
        self.assertEqual(run(E)["results"][-1]["resources"][0]["value"],"second")
    def test_same_epoch(self):
        d=copy.deepcopy(E);d["operations"][2]["epoch"]=1;self.assertFalse(run(d)["results"][2]["accepted"])
    def test_future(self):
        d=copy.deepcopy(E);d["operations"][1]["epoch"]=3;self.assertFalse(run(d)["results"][1]["accepted"])
    def test_no_grant(self):
        self.assertFalse(run({"operations":[E["operations"][1]]})["results"][0]["accepted"])
    def test_persist(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/"state.sqlite");run({"operations":E["operations"][:3]},db);self.assertFalse(run({"operations":[E["operations"][3]]},db)["results"][0]["accepted"])
    def test_invalid(self):
        d=copy.deepcopy(E);d["operations"][0]["epoch"]=0;self.assertRaises(ValueError,run,d)
    def test_conflict(self):
        d=copy.deepcopy(E);d["operations"][1]["owner"]="b";self.assertFalse(run(d)["results"][1]["accepted"])
