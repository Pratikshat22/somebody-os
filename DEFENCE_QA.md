# Defence Q&A — SOMEBODY OS

**Is this just a to-do list with branding?**
No. The core is a matching engine: SQL ranks 48 opportunities and 36 money
pathways against a profile using skill overlap, eligibility, location,
deadlines and value. Missions are generated from the weakest proof pillar,
not a static list.

**Why SQL instead of doing everything in Python?**
Matching is relational: profiles × opportunities × skill tags. SQL CTEs and
window functions express ranking cleanly and scale to millions of listings
without rewriting the logic. Python handles explanation and planning.

**Are the money numbers real?**
They are labelled sample estimates demonstrating ranking. The product
prints "pathways overlap, none is guaranteed" wherever a range appears.
Claiming guaranteed income would be dishonest and is explicitly avoided.

**How is the fit score computed?**
34 points for skill overlap, 16 education eligibility, 8 age eligibility,
12 remote/location, 8 women-focused match, up to 12 for amount, proof and
access value, minus effort. Every row shows its "why" in plain English.

**What stops this being another motivation app?**
Deadlines, ranked applications, a proof score that only moves with shipped
work, and missions tied to the weakest pillar. It tracks becoming, not
feeling.

**Who pays, hypothetically?**
Hypothesis only: freemium for individuals, B2B2C through colleges, NGOs and
employers who need first-generation talent pipelines. No revenue claimed.

**Privacy?**
The web product runs client-side; profile data never leaves the device.
Mission ticks live in localStorage.

**What is the hardest technical part?**
Keeping Python, SQL and JavaScript scoring consistent. Solved with a
parity test and by treating SQL as the source of truth for ranking.

**What would break at scale?**
Listing freshness and trust. Production needs verified ingestion,
deduplication, expiry and scam screening before any listing is shown.

**Why you?**
M.Sc. Physics systems thinking plus B.Sc. CS building skill, and lived
experience of starting without a network. The product is the staff I
needed.
