"""SOMEBODY OS engine: SQL matching + Python planning.

Rich people buy three things: staff, network, and access. This engine is
the staff layer for everyone else: it ranks hidden money and opportunities
against a profile (in SQL), scores proof, builds a 30-day mission plan,
and projects future-self scenarios with labelled assumptions.
"""
from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path

from .data import PROFILES, seed_rows

ROOT = Path(__file__).resolve().parent.parent
PILLARS = ["money", "proof", "network", "access", "skill"]


def build_db(db_path: str | Path = ":memory:") -> sqlite3.Connection:
    if str(db_path) != ":memory:" and Path(db_path).exists():
        Path(db_path).unlink()  # rebuild seed DB deterministically
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    con.executescript((ROOT / "sql" / "schema.sql").read_text())
    opps, opp_skills, pathways, path_skills, missions = seed_rows()
    con.executemany(
        "INSERT INTO opportunities VALUES (:opportunity_id,:title,:org,"
        ":category,:location,:is_remote,:deadline,:amount_inr,:amount_label,"
        ":min_education_level,:min_age,:max_age,:women_focus,:effort_hours,"
        ":proof_value,:access_value,:is_sample)", opps)
    con.executemany("INSERT INTO opportunity_skills VALUES "
                    "(:opportunity_id,:skill)", opp_skills)
    con.executemany(
        "INSERT INTO money_pathways VALUES (:pathway_id,:title,:pathway_type,"
        ":est_monthly_low_inr,:est_monthly_high_inr,:effort_hours_month,"
        ":min_education_level,:women_focus,:is_remote,:first_step,:is_sample)",
        pathways)
    con.executemany("INSERT INTO pathway_skills VALUES "
                    "(:pathway_id,:skill)", path_skills)
    con.executemany(
        "INSERT INTO missions VALUES (:mission_id,:pillar,:title,:detail,"
        ":minutes,:proof_points,:min_day)", missions)
    con.executescript((ROOT / "sql" / "views.sql").read_text())
    con.commit()
    return con


def add_profile(con: sqlite3.Connection, profile_id: str, p: dict) -> None:
    con.execute(
        "INSERT OR REPLACE INTO profiles VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (profile_id, p["name"], p["age"], p.get("gender"), p["location"],
         p["education"], p["education_level"], p["income_goal_monthly_inr"],
         p.get("current_income_monthly_inr", 0), p["hours_per_day"],
         p["dream"], p.get("projects_count", 0), p.get("network_count", 0),
         p.get("events_count", 0)))
    con.execute("DELETE FROM profile_skills WHERE profile_id=?", (profile_id,))
    con.executemany("INSERT INTO profile_skills VALUES (?,?)",
                    [(profile_id, s.lower()) for s in p["skills"]])
    con.commit()


def proof_score(p: dict) -> dict:
    """0-100 proof portfolio across five pillars, with the weakest named."""
    pillars = {
        "skills": min(100, 18 * len(p["skills"])),
        "projects": min(100, 22 * p.get("projects_count", 0)),
        "network": min(100, round(p.get("network_count", 0) * 1.2)),
        "money": min(100, round(100 * p.get("current_income_monthly_inr", 0)
                                / max(1, p["income_goal_monthly_inr"]))),
        "access": min(100, 18 * p.get("events_count", 0)),
    }
    total = round(sum(pillars.values()) / len(pillars))
    weakest = min(pillars, key=pillars.get)
    level = ("Nobody" if total < 25 else "Becoming" if total < 50 else
             "Somebody in motion" if total < 75 else "Somebody")
    return {"total": total, "pillars": pillars, "weakest": weakest,
            "level": level}


def future_projection(p: dict, proof_total: int) -> list[dict]:
    """Scenario arithmetic only. Assumptions are returned with the numbers."""
    scenarios = []
    for name, monthly_growth, proof_gain in [
            ("Conservative", 0.04, 1.0), ("Base", 0.09, 2.0),
            ("Bold", 0.16, 3.5)]:
        rows = []
        income = max(p.get("current_income_monthly_inr", 0), 5000)
        for months in (12, 36, 60):
            projected = income * (1 + monthly_growth) ** months
            rows.append({
                "months": months,
                "monthly_income_inr": round(min(projected,
                    p["income_goal_monthly_inr"] * 3)),
                "proof_score": min(100, round(proof_total
                                              + proof_gain * months / 3)),
            })
        scenarios.append({
            "scenario": name,
            "assumption": (f"Income compounds {monthly_growth:.0%}/month from "
                           f"₹{income:,.0f} if missions and applications "
                           "continue; capped at 3x goal. Scenario, not a "
                           "promise."),
            "rows": rows})
    return scenarios


def build_plan(con: sqlite3.Connection, profile_id: str, p: dict) -> dict:
    radar = [dict(r) for r in con.execute(
        "SELECT * FROM v_opportunity_match WHERE profile_id=? AND eligible=1 "
        "ORDER BY fit_score DESC LIMIT 15", (profile_id,))]
    for r in radar:
        r["why"] = _why(r, p)
    money = [dict(r) for r in con.execute(
        "SELECT * FROM v_money_map WHERE profile_id=? "
        "ORDER BY pathway_score DESC LIMIT 10", (profile_id,))]
    categories = [dict(r) for r in con.execute(
        "SELECT * FROM v_category_radar WHERE profile_id=? "
        "ORDER BY avg_fit DESC", (profile_id,))]
    proof = proof_score(p)
    missions = _thirty_day_plan(con, p, proof)
    top5 = money[:5]
    money_range = {
        "low": sum(m["est_monthly_low_inr"] for m in top5),
        "high": sum(m["est_monthly_high_inr"] for m in top5),
        "note": ("Sum of top-5 sample pathway estimates. Pathways overlap "
                 "and none is guaranteed; treat as a map, not a salary."),
    }
    return {
        "profile": {k: v for k, v in p.items()},
        "proof": proof,
        "hidden_money_map": money,
        "hidden_money_range_top5": money_range,
        "opportunity_radar": radar,
        "category_radar": categories,
        "thirty_day_plan": missions,
        "future_self": future_projection(p, proof["total"]),
        "honest_limits": [
            "Seed opportunities/pathways are sample data for the matching "
            "engine; verify every real listing on its official page.",
            "Money amounts are labelled estimates/scenarios, never "
            "guaranteed income.",
            "Fit score ranks relevance; it does not predict selection.",
        ],
    }


def _why(r: dict, p: dict) -> str:
    bits = []
    if r["skills_needed"]:
        bits.append(f"{r['skills_matched']}/{r['skills_needed']} skills match")
    bits.append("remote" if r["is_remote"] else r["location"])
    if r["women_focus"] and str(p.get("gender", "")).lower() == "female":
        bits.append("women-focused")
    bits.append(f"{r['days_left']} days left")
    return " · ".join(bits)


def _thirty_day_plan(con: sqlite3.Connection, p: dict, proof: dict) -> list:
    """One mission per day, rotating pillars, weakest pillar first."""
    by_pillar = {}
    for pillar in PILLARS:
        by_pillar[pillar] = [dict(r) for r in con.execute(
            "SELECT * FROM missions WHERE pillar=? ORDER BY min_day",
            (pillar,))]
    order = sorted(PILLARS, key=lambda x: proof["pillars"].get(
        {"money": "money", "proof": "projects", "network": "network",
         "access": "access", "skill": "skills"}[x], 50))
    plan, used = [], {k: 0 for k in PILLARS}
    for day in range(1, 31):
        pillar = order[(day - 1) % len(order)]
        idx = used[pillar] % len(by_pillar[pillar])
        used[pillar] += 1
        m = dict(by_pillar[pillar][idx])
        m["day"] = day
        m["fits_hours"] = m["minutes"] <= max(30, p["hours_per_day"] * 60)
        plan.append(m)
    return plan


def run_profile(profile_key: str = "meera",
                profile: dict | None = None) -> dict:
    con = build_db()
    p = profile or PROFILES[profile_key]
    pid = profile_key if profile is None else "custom"
    add_profile(con, pid, p)
    plan = build_plan(con, pid, p)
    counts = {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("opportunities", "money_pathways", "missions")}
    plan["database_counts"] = counts
    con.close()
    return plan


def write_reports(plan: dict, out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(plan, indent=2,
                                                     default=str))
    with open(out_dir / "opportunity_radar.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rank", "title", "org", "category", "location",
                    "deadline", "days_left", "amount_label", "fit_score",
                    "why"])
        for i, r in enumerate(plan["opportunity_radar"], 1):
            w.writerow([i, r["title"], r["org"], r["category"], r["location"],
                        r["deadline"], r["days_left"], r["amount_label"],
                        r["fit_score"], r["why"]])
    with open(out_dir / "hidden_money_map.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rank", "pathway", "type", "est_low", "est_high",
                    "hours_month", "est_per_hour", "score", "first_step"])
        for i, m in enumerate(plan["hidden_money_map"], 1):
            w.writerow([i, m["title"], m["pathway_type"],
                        m["est_monthly_low_inr"], m["est_monthly_high_inr"],
                        m["effort_hours_month"], m["est_inr_per_hour"],
                        m["pathway_score"], m["first_step"]])
    (out_dir / "thirty_day_plan.md").write_text(_plan_md(plan))
    return {"summary": str(out_dir / "summary.json")}


def _plan_md(plan: dict) -> str:
    p, proof = plan["profile"], plan["proof"]
    lines = [f"# SOMEBODY OS — 30-Day Plan for {p['name']}", "",
             f"Dream: {p['dream']}", "",
             f"Proof score: {proof['total']}/100 ({proof['level']}); "
             f"weakest pillar: {proof['weakest']}.", "",
             "Sample data and labelled estimates throughout. "
             "No income is guaranteed.", ""]
    for m in plan["thirty_day_plan"]:
        lines.append(f"- Day {m['day']} [{m['pillar']}] **{m['title']}** "
                     f"({m['minutes']} min) — {m['detail']}")
    return "\n".join(lines) + "\n"
