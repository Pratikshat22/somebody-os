# Defence Walkthrough — SOMEBODY OS

## The story in 30 seconds
Rich people buy staff, network and access. Nobodies get advice. SOMEBODY OS
is a chief of staff for people without connections: profile in, hidden
money map + opportunity radar + 30 daily missions + proof score out.

## How I built it
1. **Modelled becoming somebody as five pillars** — money, proof, network,
   access, skill. If a pillar is weak, the plan attacks it first.
2. **Designed a SQLite schema** — profiles, opportunities, money pathways,
   missions, plus skill-tag join tables so matching is relational, not
   hard-coded if-else chains.
3. **Wrote the matching in SQL** — CTEs compute skill overlap per profile;
   eligibility (education, age), remote/location, women-focused boost,
   amount and proof/access value combine into a fit score; `RANK()` and
   `NTILE()` window functions rank overall and per category.
4. **Python explains and plans** — every radar row carries a plain-English
   "why", the proof portfolio scores five pillars 0–100, the 30-day plan
   rotates missions weakest-pillar-first, and future-self scenarios print
   their assumptions next to the numbers.
5. **Mirrored the engine in JavaScript** so the web product runs fully
   locally — no login, no upload, private by design. A parity test checks
   the JS proof score equals the Python one for the sample profile.
6. **Tested everything** — 10 Python tests + Node assertions: seed counts,
   SQL ranking, all sample profiles, proof bounds, scenario labelling,
   dashboard honesty, determinism, custom profiles.

## Numbers I can defend
- 48 sample opportunities, 36 money pathways, 60 missions, 4 sample profiles.
- Meera sample: proof 50/100, top fit 92.8 (Women in STEM Scholarship,
  2/2 skills, remote, women-focused, 35 days left at seed date).
- Hidden-money top-5 for Meera: ₹55k–₹240k/month sample estimate range,
  explicitly labelled overlapping and not guaranteed.
- 10 Python tests + Node engine tests passing.

## What I will not claim
No users, no revenue, no guaranteed income, no selection prediction.
Seed listings are sample data; production needs verified ingestion with
official links and expiry checks.

## Core knowledge it uses
- B.Sc. Computer Science: relational schema design, SQL joins/CTEs/window
  functions, Python engine, JavaScript client, testing.
- M.Sc. Physics: systems modelling, scoring under uncertainty, scenario
  analysis with stated assumptions, sensitivity to weakest constraints.
- Data background: ranking, normalisation, explainable scores.

## What I would learn/build next
Verified listing ingestion with deduplication and expiry, outcome tracking
(applied → replied → earned) to calibrate fit scores honestly, referral
graph features, and localisation beyond English/Hinglish.
