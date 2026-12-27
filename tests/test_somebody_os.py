import sqlite3
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from somebody_os.data import PROFILES, seed_rows
from somebody_os.engine import build_db, proof_score, run_profile
from somebody_os.dashboard import render


class TestSomebodyOS(unittest.TestCase):
    def test_seed_counts(self):
        opps, _, pathways, _, missions = seed_rows()
        self.assertEqual(len(opps), 48)
        self.assertEqual(len(pathways), 36)
        self.assertEqual(len(missions), 60)
        self.assertTrue(all(o["is_sample"] == 1 for o in opps))

    def test_sql_views_rank(self):
        con = build_db()
        from somebody_os.engine import add_profile
        add_profile(con, "meera", PROFILES["meera"])
        rows = con.execute(
            "SELECT * FROM v_opportunity_match WHERE profile_id='meera' "
            "ORDER BY fit_score DESC").fetchall()
        self.assertGreater(len(rows), 20)
        self.assertGreaterEqual(rows[0]["fit_score"], rows[-1]["fit_score"])
        self.assertEqual(rows[0]["overall_rank"], 1)
        cats = con.execute("SELECT * FROM v_category_radar "
                           "WHERE profile_id='meera'").fetchall()
        self.assertGreaterEqual(len(cats), 5)
        con.close()

    def test_sql_uses_window_functions(self):
        views = (Path(__file__).parent.parent / "sql" / "views.sql").read_text()
        for token in ("RANK() OVER", "NTILE(4) OVER", "WITH skill_match AS"):
            self.assertIn(token, views)

    def test_meera_plan_complete(self):
        plan = run_profile("meera")
        self.assertEqual(len(plan["thirty_day_plan"]), 30)
        self.assertEqual(len(plan["opportunity_radar"]), 15)
        self.assertEqual(len(plan["hidden_money_map"]), 10)
        self.assertGreater(plan["opportunity_radar"][0]["fit_score"], 80)
        self.assertIn("none is guaranteed",
                      plan["hidden_money_range_top5"]["note"])

    def test_all_sample_profiles(self):
        for key in PROFILES:
            plan = run_profile(key)
            self.assertEqual(len(plan["thirty_day_plan"]), 30, key)
            self.assertGreater(len(plan["opportunity_radar"]), 5, key)
            self.assertTrue(0 <= plan["proof"]["total"] <= 100, key)

    def test_proof_score_bounds(self):
        empty = dict(PROFILES["sana"], skills=[], projects_count=0,
                     network_count=0, events_count=0,
                     current_income_monthly_inr=0)
        self.assertEqual(proof_score(empty)["level"], "Nobody")
        strong = dict(PROFILES["kabir"], skills=["a"] * 8, projects_count=9,
                      network_count=200, events_count=9,
                      current_income_monthly_inr=120000)
        self.assertEqual(proof_score(strong)["total"], 100)

    def test_future_scenarios_labelled(self):
        plan = run_profile("aarav")
        self.assertEqual(len(plan["future_self"]), 3)
        for s in plan["future_self"]:
            self.assertIn("not a promise", s["assumption"])
            self.assertEqual([r["months"] for r in s["rows"]], [12, 36, 60])

    def test_dashboard_honest_and_polished(self):
        html = render(run_profile("meera"))
        for token in ("SOMEBODY OS", "Hidden Money Map", "Opportunity Radar",
                      "Sample seed data", "Not a promise"):
            self.assertIn(token, html)
        self.assertNotIn("http://", html)
        self.assertNotIn("https://", html)

    def test_deterministic(self):
        a, b = run_profile("sana"), run_profile("sana")
        self.assertEqual(
            [r["opportunity_id"] for r in a["opportunity_radar"]],
            [r["opportunity_id"] for r in b["opportunity_radar"]])
        self.assertEqual(a["proof"], b["proof"])

    def test_custom_profile(self):
        p = dict(name="Test", age=24, gender="female", location="Jaipur",
                 education="BTech", education_level=3,
                 income_goal_monthly_inr=80000, current_income_monthly_inr=0,
                 hours_per_day=2, dream="Build", projects_count=1,
                 network_count=10, events_count=0,
                 skills=["python", "writing"])
        plan = run_profile(profile=p)
        self.assertEqual(plan["profile"]["name"], "Test")
        self.assertGreater(len(plan["hidden_money_map"]), 0)


if __name__ == "__main__":
    unittest.main()
