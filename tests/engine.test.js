// Run: node tests/engine.test.js
const assert = require("assert");
const fs = require("fs");
const path = require("path");
global.window = global;
eval(fs.readFileSync(path.join(__dirname, "..", "docs", "data.js"), "utf8"));
const engine = require(path.join(__dirname, "..", "docs", "engine.js"));
const data = global.SOMEBODY_DATA;

assert.strictEqual(data.opportunities.length, 48);
assert.strictEqual(data.pathways.length, 36);
assert.strictEqual(data.missions.length, 60);

for (const key of Object.keys(data.profiles)) {
  const plan = engine.run(data, data.profiles[key]);
  assert.strictEqual(plan.thirty_day_plan.length, 30, key);
  assert.ok(plan.opportunity_radar.length > 5, key);
  assert.ok(plan.proof.total >= 0 && plan.proof.total <= 100, key);
  assert.strictEqual(plan.future_self.length, 3, key);
}

const meera = engine.run(data, data.profiles.meera);
assert.ok(meera.opportunity_radar[0].fit_score > 80);
assert.strictEqual(meera.proof.total, 50); // parity with Python engine
assert.ok(meera.hidden_money_range_top5.high >
          meera.hidden_money_range_top5.low);

console.log("engine.test.js: all assertions passed");
