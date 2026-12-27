// SOMEBODY OS client engine. Mirrors the Python/SQL scoring so the web
// product runs fully locally: no login, no network, no data leaves device.
(function (global) {
  "use strict";
  var PILLARS = ["money", "proof", "network", "access", "skill"];

  function proofScore(p) {
    var pillars = {
      skills: Math.min(100, 18 * p.skills.length),
      projects: Math.min(100, 22 * (p.projects_count || 0)),
      network: Math.min(100, Math.round((p.network_count || 0) * 1.2)),
      money: Math.min(100, Math.round(100 * (p.current_income_monthly_inr || 0) /
        Math.max(1, p.income_goal_monthly_inr))),
      access: Math.min(100, 18 * (p.events_count || 0))
    };
    var total = Math.round(Object.values(pillars).reduce(function (a, b) {
      return a + b; }, 0) / 5);
    var weakest = Object.keys(pillars).reduce(function (a, b) {
      return pillars[a] <= pillars[b] ? a : b; });
    return { total: total, pillars: pillars, weakest: weakest,
      level: total < 25 ? "Nobody" : total < 50 ? "Becoming" :
        total < 75 ? "Somebody in motion" : "Somebody" };
  }

  function fitScore(o, p) {
    var matched = o.skills.filter(function (s) {
      return p.skills.indexOf(s) >= 0; }).length;
    var skillPart = o.skills.length === 0 ? 0.6 : matched / o.skills.length;
    var score = 34 * skillPart
      + (p.education_level >= o.min_education_level ? 16 : 0)
      + (p.age >= o.min_age && p.age <= o.max_age ? 8 : 0)
      + (o.is_remote || o.location.toLowerCase() ===
           String(p.location).toLowerCase() ? 12 : 3)
      + (o.women_focus && String(p.gender).toLowerCase() === "female" ? 8 : 0)
      + Math.min(12, o.amount_inr / 25000)
      + 0.5 * o.proof_value + 0.5 * o.access_value
      - Math.min(8, o.effort_hours / 4);
    return { score: Math.round(score * 10) / 10, matched: matched,
      eligible: p.education_level >= o.min_education_level &&
        p.age >= o.min_age && p.age <= o.max_age };
  }

  function pathwayScore(m, p) {
    var matched = m.skills.filter(function (s) {
      return p.skills.indexOf(s) >= 0; }).length;
    var mid = (m.est_monthly_low_inr + m.est_monthly_high_inr) / 2;
    return Math.round((10 * matched
      + (p.education_level >= m.min_education_level ? 20 : 0)
      + (m.women_focus && String(p.gender).toLowerCase() === "female" ? 15 : 0)
      + Math.min(30, mid / 1500)
      - Math.min(15, m.effort_hours_month / 3)) * 10) / 10;
  }

  function thirtyDayPlan(data, p, proof) {
    var map = { money: "money", proof: "projects", network: "network",
                access: "access", skill: "skills" };
    var order = PILLARS.slice().sort(function (a, b) {
      return proof.pillars[map[a]] - proof.pillars[map[b]]; });
    var used = {}, plan = [];
    for (var day = 1; day <= 30; day++) {
      var pillar = order[(day - 1) % order.length];
      var pool = data.missions.filter(function (m) {
        return m.pillar === pillar; });
      var idx = (used[pillar] = (used[pillar] || 0) + 1) - 1;
      var m = Object.assign({}, pool[idx % pool.length]);
      m.day = day;
      plan.push(m);
    }
    return plan;
  }

  function futureSelf(p, proofTotal) {
    return [["Conservative", 0.04, 1.0], ["Base", 0.09, 2.0],
            ["Bold", 0.16, 3.5]].map(function (s) {
      var income = Math.max(p.current_income_monthly_inr || 0, 5000);
      return { scenario: s[0],
        assumption: "Income compounds " + Math.round(s[1] * 100) +
          "%/month if missions continue; capped at 3x goal. Scenario, not a promise.",
        rows: [12, 36, 60].map(function (months) {
          return { months: months,
            monthly_income_inr: Math.round(Math.min(
              income * Math.pow(1 + s[1], months),
              p.income_goal_monthly_inr * 3)),
            proof_score: Math.min(100, Math.round(
              proofTotal + s[2] * months / 3)) };
        }) };
    });
  }

  function run(data, p) {
    p = Object.assign({}, p, { skills: p.skills.map(function (s) {
      return String(s).trim().toLowerCase(); }).filter(Boolean) });
    var proof = proofScore(p);
    var radar = data.opportunities.map(function (o) {
        var f = fitScore(o, p);
        return Object.assign({}, o, { fit_score: f.score,
          skills_matched: f.matched, eligible: f.eligible });
      }).filter(function (o) { return o.eligible; })
      .sort(function (a, b) { return b.fit_score - a.fit_score; })
      .slice(0, 15);
    var money = data.pathways.map(function (m) {
        return Object.assign({}, m, { pathway_score: pathwayScore(m, p),
          est_per_hour: Math.round(((m.est_monthly_low_inr +
            m.est_monthly_high_inr) / 2) / m.effort_hours_month) });
      }).sort(function (a, b) { return b.pathway_score - a.pathway_score; })
      .slice(0, 10);
    var top5 = money.slice(0, 5);
    return { profile: p, proof: proof, opportunity_radar: radar,
      hidden_money_map: money,
      hidden_money_range_top5: {
        low: top5.reduce(function (a, m) { return a + m.est_monthly_low_inr; }, 0),
        high: top5.reduce(function (a, m) { return a + m.est_monthly_high_inr; }, 0) },
      thirty_day_plan: thirtyDayPlan(data, p, proof),
      future_self: futureSelf(p, proof.total) };
  }

  var api = { run: run, proofScore: proofScore, fitScore: fitScore };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.SomebodyEngine = api;
})(typeof window !== "undefined" ? window : globalThis);
