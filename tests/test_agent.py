
import json,os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from gym_contract_checker.core import analyze,chart_svg,DEMO
from gym_contract_checker.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestCore(unittest.TestCase):
    def test_demo_count(self): self.assertEqual(analyze(DEMO)["count"],len(DEMO))
    def test_demo_totals_positive(self):
        r=analyze(DEMO); self.assertGreater(r["total"],0); self.assertGreaterEqual(r["stake"],0)
    def test_score_range(self): self.assertTrue(0<=analyze(DEMO)["score"]<=100)
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): analyze([])
    def test_chart_deterministic(self): self.assertEqual(chart_svg(),chart_svg())
    def test_chart_has_palette(self): self.assertIn("#fb7185",chart_svg())

    def test_high_fee_flagged(self):
        r=analyze(DEMO); self.assertTrue(any("high_cancellation_fee" in i["notes"] for i in r["items"]))
    def test_exit_cheaper_than_stay(self):
        r=analyze(DEMO); self.assertGreater(r["stake"],0)
    def test_finished_contract(self):
        r=analyze([{"label":"x","monthly":100,"months_total":12,"months_used":12,"cancellation_fee":50,"notice_days":30,"auto_renew":False,"freeze_months":0}])
        self.assertEqual(r["total"],0); self.assertEqual(r["items"][0]["remaining_months"],0)

class TestTrilingual(unittest.TestCase):
    def test_selector_and_storage(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"','localStorage','ara1586-lang'): self.assertIn(s,PAGE)
    def test_three_dictionaries_same_keys(self):
        for key in ("subtitle","disclaimer","analyze","total","stake"):
            self.assertEqual(PAGE.count('"'+key+'":'),3,key)
    def test_readmes_link_each_other(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            txt=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
    def test_legal_disclaimer_present(self):
        self.assertIn("not legal advice",PAGE)
if __name__=="__main__": unittest.main()
