from __future__ import annotations

import argparse
import json
from pathlib import Path

from .dashboard import render
from .data import PROFILES
from .engine import ROOT, build_db, run_profile, write_reports


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="somebody-os",
        description="SOMEBODY OS — AI chief of staff for nobodies "
                    "becoming somebodies.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("demo", help="run a sample profile end to end")
    d.add_argument("--profile", default="meera", choices=list(PROFILES))
    d.add_argument("--output-dir", default=str(ROOT / "reports"))
    c = sub.add_parser("custom", help="run your own profile")
    c.add_argument("--name", required=True)
    c.add_argument("--age", type=int, required=True)
    c.add_argument("--gender", default="")
    c.add_argument("--location", required=True)
    c.add_argument("--education", required=True)
    c.add_argument("--education-level", type=int, default=3,
                   help="1 school .. 5 postgraduate")
    c.add_argument("--skills", required=True,
                   help="comma separated, e.g. python,sql,writing")
    c.add_argument("--income-goal", type=float, default=100000)
    c.add_argument("--current-income", type=float, default=0)
    c.add_argument("--hours-per-day", type=float, default=2)
    c.add_argument("--dream", required=True)
    c.add_argument("--projects", type=int, default=0)
    c.add_argument("--network", type=int, default=0)
    c.add_argument("--events", type=int, default=0)
    c.add_argument("--output-dir", default=str(ROOT / "reports"))
    sub.add_parser("profiles", help="list sample profiles")
    args = ap.parse_args(argv)

    if args.cmd == "profiles":
        for k, p in PROFILES.items():
            print(f"{k}: {p['name']}, {p['age']}, {p['location']} — {p['dream']}")
        return 0

    if args.cmd == "demo":
        plan = run_profile(args.profile)
    else:
        plan = run_profile(profile={
            "name": args.name, "age": args.age, "gender": args.gender,
            "location": args.location, "education": args.education,
            "education_level": args.education_level,
            "income_goal_monthly_inr": args.income_goal,
            "current_income_monthly_inr": args.current_income,
            "hours_per_day": args.hours_per_day, "dream": args.dream,
            "projects_count": args.projects, "network_count": args.network,
            "events_count": args.events,
            "skills": [s.strip().lower() for s in args.skills.split(",")]})
    out = Path(args.output_dir)
    write_reports(plan, out)
    (out / "dashboard.html").write_text(render(plan))
    # Persist the seeded SQLite database as evidence of the SQL layer.
    con = build_db(out / "somebody_os.db")
    con.close()
    proof = plan["proof"]
    print(f"SOMEBODY OS — {plan['profile']['name']}")
    print(f"Proof score {proof['total']}/100 ({proof['level']}), "
          f"weakest: {proof['weakest']}")
    print(f"Hidden money top-5 sample estimate: "
          f"₹{plan['hidden_money_range_top5']['low']:,.0f}–"
          f"₹{plan['hidden_money_range_top5']['high']:,.0f}/month "
          "(labelled estimate, not guaranteed)")
    print("Top opportunities:")
    for r in plan["opportunity_radar"][:5]:
        print(f"  {r['fit_score']:>5}  {r['title']} ({r['category']}, "
              f"deadline {r['deadline']}) — {r['why']}")
    print(f"Reports + dashboard in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
