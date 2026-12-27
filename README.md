# ✦ SOMEBODY OS — Nobody today. Somebody in motion.

**AI chief of staff for nobodies becoming somebodies.**

Rich people buy three things: **staff, network, and access.** Everyone else
gets told to "work hard" and figure it out alone. SOMEBODY OS is the staff
layer for the billions starting without connections — students, women,
first-generation earners, small-town dreamers.

Enter who you are. Get back a system:

1. **💸 Hidden Money Map** — scholarships, schemes, gigs, refunds, savings
   and selling pathways matched to your skills, ranked by estimated
   ₹/hour, each with a first step you can do today.
2. **🛰 Opportunity Radar** — jobs, grants, fellowships, events,
   competitions and gigs ranked by a transparent fit score with deadlines.
3. **🔥 30-Day Somebody Plan** — one mission a day across money, proof,
   network, access and skill, weakest pillar first.
4. **🏆 Proof Portfolio Score** — 0–100 across skills, projects, network,
   money and access. Nobody → Becoming → Somebody in motion → Somebody.
5. **🔮 Future Self** — 12/36/60-month scenarios with assumptions printed
   next to the numbers. Scenarios, never promises.

## 60-second CEO pitch

> "Every rich kid has a chief of staff. Every nobody has a phone full of
> screenshots and no system. SOMEBODY OS turns a profile into a ranked
> money map, an opportunity radar with deadlines, and one mission a day —
> then tracks proof until the world has to take you seriously. The market
> is everyone who was never handed a network: billions of people. We do
> not sell motivation. We sell the operating system motivation was
> supposed to come with."

## Try it

**Web product** (runs fully in your browser, nothing uploaded):

```bash
cd ~/workspace/projects/somebody-os
python3 -m http.server 8000 --directory docs
# open http://localhost:8000
```

Or open `docs/index.html` directly. Pick a sample life or enter yours,
tick off missions (saved locally), copy your Somebody card.

**Python + SQL engine:**

```bash
python3 -m somebody_os profiles
python3 -m somebody_os demo --profile meera
python3 -m somebody_os custom --name "Your Name" --age 21 --gender female \
  --location Bengaluru --education "MSc Physics" --education-level 5 \
  --skills "python,sql,writing" --income-goal 100000 --hours-per-day 3 \
  --dream "Build a company" --projects 3 --network 40 --events 2
python3 -m unittest discover -s tests -v
node tests/engine.test.js
```

Outputs land in `reports/`: `dashboard.html`, `summary.json`,
`opportunity_radar.csv`, `hidden_money_map.csv`, `thirty_day_plan.md`,
and the seeded SQLite database `somebody_os.db`.

## How it works

- **SQLite** holds 48 sample opportunities, 36 money pathways and 60
  missions with skill-tag join tables (`sql/schema.sql`).
- **Advanced SQL** does the matching: CTEs for skill overlap, eligibility
  and location logic, women-focused boosts, deadline handling, and
  `RANK()` / `NTILE()` window functions for overall and per-category
  ranking (`sql/views.sql`).
- **Python** explains every score ("3/3 skills match · remote ·
  women-focused · 35 days left"), computes the proof portfolio, builds
  the 30-day plan weakest-pillar-first, and projects future-self
  scenarios with labelled assumptions.
- **JavaScript mirror** (`docs/engine.js`) runs the same scoring
  client-side, verified against the Python engine in tests.

## Sample run (actual output, seed data)

| Sample profile | Proof | Level | Hidden money top-5 estimate/mo | Top radar match |
|---|---|---|---|---|
| Meera, 21, Bengaluru | 50/100 | Somebody in motion | ₹55k–₹240k | Women in STEM Scholarship, fit 92.8 |
| Aarav, 19, Indore | 21/100 | Nobody | ₹60k–₹285k | Data Entry to Analyst Bridge, fit 85.8 |
| Sana, 26, Lucknow | 23/100 | Nobody | ₹34k–₹170k | Scholarship: Rural Women, fit 86.5 |
| Kabir, 23, Pune | 73/100 | Somebody in motion | ₹87k–₹365k | Design Portfolio Grant, fit 82.0 |

Estimates are sample ranges for demonstrating ranking. Pathways overlap
and none is guaranteed.

## Honest limits

- Seed opportunities/pathways are **sample data**; production would ingest
  verified listings with official links and expiry checks. The schema,
  ranking and product would not change.
- Fit score ranks relevance; it does not predict selection.
- Money figures are labelled estimates and scenario arithmetic. No users,
  revenue, income outcomes or accuracy are claimed.
- Privacy: the web product processes everything locally.

## Why this is defensible

Built from an M.Sc. Physics + B.Sc. Computer Science toolkit: systems
thinking (five-pillar proof model), quantitative scoring with printed
assumptions, SQL ranking over a real schema, deterministic tests, and a
product a real nobody can open and use in one minute.
