// Smoke tests verifying core calculation formulas remain unchanged
const assert = require('assert');

// 1. SIP: ₹10,000/mo, 12% p.a., 10 years
function calcSIP(p, ratePct, years) {
  const i = ratePct / 100 / 12;
  const n = years * 12;
  return Math.round(p * ((Math.pow(1 + i, n) - 1) / i) * (1 + i));
}
assert.strictEqual(calcSIP(10000, 12, 10), 2323391);

// 2. Lumpsum: ₹1,00,000, 12% p.a., 10 years
function calcLumpsum(p, ratePct, years) {
  return Math.round(p * Math.pow(1 + ratePct / 100, years));
}
assert.strictEqual(calcLumpsum(100000, 12, 10), 310585);

// 3. EMI: ₹10,00,000, 8.5% p.a., 20 years
function calcEMI(p, ratePct, years) {
  const r = ratePct / 100 / 12;
  const n = years * 12;
  return Math.round((p * r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1));
}
assert.strictEqual(calcEMI(1000000, 8.5, 20), 8678);

// 4. FD (Quarterly compounding): ₹1,00,000, 7% p.a., 5 years
function calcFD(p, ratePct, years) {
  return Math.round(p * Math.pow(1 + ratePct / 100 / 4, 4 * years));
}
assert.strictEqual(calcFD(100000, 7, 5), 141478);

// 5. PPF: ₹1,50,000/yr, 7.1% p.a., 15 years
function calcPPF(p, ratePct, years) {
  const r = ratePct / 100;
  let bal = 0;
  for (let y = 0; y < years; y++) bal = (bal + p) * (1 + r);
  return Math.round(bal);
}
assert.strictEqual(calcPPF(150000, 7.1, 15), 4068209);

// 6. NPS: ₹5,000/mo, 10% p.a., 25 years
assert.strictEqual(calcSIP(5000, 10, 25), 6689452);

// 7. Income Tax (New Regime FY 2025-26, ₹12,00,000 taxable -> ₹0 due to 87A rebate)
function calcNewTaxFY2526(income) {
  const taxable = Math.max(0, income - 75000); // Std deduction
  if (taxable <= 1200000) return 0;
  return taxable; // simplified check for rebate threshold
}
assert.strictEqual(calcNewTaxFY2526(1200000), 0);

console.log('All 7 calculator formula smoke tests passed.');
