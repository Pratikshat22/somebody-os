"""Polished static dashboard: one self-contained HTML file, no assets."""
from __future__ import annotations

import html


def _inr(x) -> str:
    x = float(x or 0)
    if x >= 100000:
        return f"₹{x/100000:.1f}L"
    if x >= 1000:
        return f"₹{x/1000:.0f}k"
    return f"₹{x:.0f}"


def render(plan: dict) -> str:
    p, proof = plan["profile"], plan["proof"]
    rng = plan["hidden_money_range_top5"]
    pillar_bars = "".join(
        f'<div class="bar-row"><span>{k.title()}</span>'
        f'<div class="bar"><i style="width:{v}%"></i></div><b>{v}</b></div>'
        for k, v in proof["pillars"].items())
    money_rows = "".join(
        f"<tr><td>{i}</td><td><b>{html.escape(m['title'])}</b><br>"
        f"<small>{html.escape(m['first_step'])}</small></td>"
        f"<td>{m['pathway_type']}</td>"
        f"<td>{_inr(m['est_monthly_low_inr'])}–{_inr(m['est_monthly_high_inr'])}/mo</td>"
        f"<td>{_inr(m['est_inr_per_hour'])}/hr</td><td>{m['pathway_score']}</td></tr>"
        for i, m in enumerate(plan["hidden_money_map"][:8], 1))
    radar_rows = "".join(
        f"<tr><td>{i}</td><td><b>{html.escape(r['title'])}</b><br>"
        f"<small>{html.escape(r['org'])} · {html.escape(r['why'])}</small></td>"
        f"<td>{r['category']}</td><td>{r['deadline']}</td>"
        f"<td>{html.escape(r['amount_label'])}</td>"
        f"<td><b>{r['fit_score']}</b></td></tr>"
        for i, r in enumerate(plan["opportunity_radar"][:10], 1))
    missions = "".join(
        f'<div class="mission"><b>Day {m["day"]}</b> '
        f'<span class="tag">{m["pillar"]}</span> {html.escape(m["title"])}'
        f'<small>{m["minutes"]} min</small></div>'
        for m in plan["thirty_day_plan"][:10])
    future = "".join(
        f"<tr><td>{s['scenario']}</td>" + "".join(
            f"<td>{_inr(r['monthly_income_inr'])}/mo · proof {r['proof_score']}</td>"
            for r in s["rows"]) + "</tr>"
        for s in plan["future_self"])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SOMEBODY OS — {html.escape(p['name'])}</title><style>
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,system-ui,sans-serif;
background:#0b0714;color:#f5f0ff}}header{{padding:56px 6vw 30px;
background:radial-gradient(900px 420px at 15% 0%,#5b21b6,transparent),
radial-gradient(700px 380px at 90% 10%,#be185d,transparent)}}
h1{{font-size:clamp(38px,6vw,72px);margin:0;line-height:.95}}
h1 em{{color:#fbbf24;font-style:normal}}.sub{{max-width:760px;color:#ddd6fe;
font-size:19px;line-height:1.5}}main{{padding:10px 6vw 60px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));
gap:16px;margin:24px 0}}.kpi,.card{{background:#17102b;border:1px solid #33235e;
border-radius:20px;padding:22px}}.kpi b{{font-size:34px;display:block}}
.kpi span{{color:#c4b5fd}}section{{margin:34px 0}}h2{{font-size:30px}}
table{{width:100%;border-collapse:collapse}}td,th{{padding:12px 10px;
border-bottom:1px solid #2b1d52;text-align:left;vertical-align:top}}
small{{color:#a78bfa}}.bar-row{{display:grid;grid-template-columns:90px 1fr 40px;
gap:12px;align-items:center;margin:10px 0}}.bar{{height:12px;background:#2b1d52;
border-radius:99px}}.bar i{{display:block;height:100%;border-radius:99px;
background:linear-gradient(90deg,#8b5cf6,#ec4899,#f59e0b)}}
.mission{{padding:12px 0;border-bottom:1px solid #2b1d52;display:flex;gap:12px;
flex-wrap:wrap}}.mission small{{margin-left:auto}}.tag{{background:#4c1d95;
padding:2px 10px;border-radius:99px;font-size:12px;text-transform:uppercase}}
.note{{color:#c4b5fd;line-height:1.6}}@media(max-width:700px){{td:nth-child(3),
th:nth-child(3){{display:none}}}}</style></head><body>
<header><p>✦ SOMEBODY OS · AI CHIEF OF STAFF</p>
<h1>Nobody today.<br><em>Somebody in motion.</em></h1>
<p class="sub">{html.escape(p['name'])}, {p['age']}, {html.escape(p['location'])}.
Dream: {html.escape(p['dream'])}. Rich people buy staff, network and access.
This is your staff.</p></header><main>
<div class="kpis">
<div class="kpi"><b>{proof['total']}/100</b><span>Proof score · {proof['level']}</span></div>
<div class="kpi"><b>{_inr(rng['low'])}–{_inr(rng['high'])}</b><span>Hidden money map, top-5 sample estimate/mo</span></div>
<div class="kpi"><b>{len(plan['opportunity_radar'])}</b><span>Ranked opportunities on your radar</span></div>
<div class="kpi"><b>30</b><span>Daily missions, weakest pillar first: {proof['weakest']}</span></div>
</div>
<section class="card"><h2>Proof Portfolio</h2>{pillar_bars}
<p class="note">Weakest pillar: <b>{proof['weakest']}</b>. The plan attacks it first.</p></section>
<section><h2>💸 Hidden Money Map</h2><div class="card"><table>
<tr><th>#</th><th>Pathway + first step</th><th>Type</th><th>Estimate</th><th>Per hour</th><th>Score</th></tr>
{money_rows}</table><p class="note">{html.escape(rng['note'])}</p></div></section>
<section><h2>🛰 Opportunity Radar</h2><div class="card"><table>
<tr><th>#</th><th>Opportunity</th><th>Type</th><th>Deadline</th><th>Value</th><th>Fit</th></tr>
{radar_rows}</table></div></section>
<section><h2>🔥 First 10 Missions</h2><div class="card">{missions}</div></section>
<section><h2>🔮 Future Self — Scenarios</h2><div class="card"><table>
<tr><th>Scenario</th><th>12 months</th><th>36 months</th><th>60 months</th></tr>
{future}</table><p class="note">Scenario arithmetic with stated assumptions.
Not a promise, not guaranteed income.</p></div></section>
<p class="note">Sample seed data demonstrates the matching engine. Verify every
real listing officially before applying. No users, revenue, or outcomes claimed.</p>
</main></body></html>"""
