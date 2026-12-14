/* calculators.test.js — Zero-dependency Node test suite for Calculatorship */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const core = require('../public/assets/js/calc-core.js');

function loadGolden(slug) {
  const p = path.join(__dirname, 'golden', slug + '.json');
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

// Batch A: sip, lumpsum, cagr-calculator, compound-interest-calculator, simple-interest-calculator, inflation-calculator
test('Batch A: SIP calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('sip');
  assert.ok(golden);
  const res = core.sip(10000, 12, 10, 0);
  assert.equal(res.invested, 1200000);
  assert.ok(res.totalValue > 2300000);
  assert.throws(() => core.sip(-100, 12, 10));
});

test('Batch A: Lumpsum calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('lumpsum');
  assert.ok(golden);
  const res = core.lumpsum(100000, 12, 10);
  assert.equal(res.invested, 100000);
  assert.equal(res.totalValue, 310585);
  assert.equal(core.lumpsum(0, 12, 10).totalValue, 0);
});

test('Batch A: CAGR calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('cagr-calculator');
  assert.ok(golden);
  const res = core.cagr(100000, 200000, 5);
  assert.equal(res.cagrPercent, 14.87);
  assert.throws(() => core.cagr(0, 200000, 5));
});

test('Batch A: Compound Interest calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('compound-interest-calculator');
  assert.ok(golden);
  const res = core.compoundInterest(100000, 10, 2, 1);
  assert.equal(res.totalAmount, 121000);
  assert.equal(res.interest, 21000);
});

test('Batch A: Simple Interest calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('simple-interest-calculator');
  assert.ok(golden);
  const res = core.simpleInterest(100000, 10, 2);
  assert.equal(res.interest, 20000);
  assert.equal(res.totalAmount, 120000);
});

test('Batch A: Inflation calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('inflation-calculator');
  assert.ok(golden);
  const res = core.inflation(100000, 6, 10);
  assert.equal(res.futureCost, 179085);
  assert.equal(res.purchasingPower, 55839);
});

// Batch B: emi-calculator, fd-calculator, scss-calculator, ssy-calculator, epf-calculator, nps-calculator
test('Batch B: EMI calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('emi-calculator');
  assert.ok(golden);
  const res = core.emi(3000000, 8.5, 20);
  assert.equal(res.monthlyEmi, 26035);
  assert.throws(() => core.emi(100000, 8.5, 0));
});

test('Batch B: FD calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('fd-calculator');
  assert.ok(golden);
  const res = core.fd(100000, 7, 5, 4);
  assert.equal(res.totalAmount, 141478);
});

test('Batch B: SCSS calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('scss-calculator');
  assert.ok(golden);
  const res = core.scss(1500000, 8.2);
  assert.equal(res.quarterlyInterest, 30750);
  assert.equal(res.totalInterest, 615000);
});

test('Batch B: SSY calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('ssy-calculator');
  assert.ok(golden);
  const res = core.ssy(150000, 8.2, 15, 21);
  assert.equal(res.invested, 2250000);
  assert.ok(res.maturityValue > 7000000);
});

test('Batch B: EPF calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('epf-calculator');
  assert.ok(golden);
  const res = core.epf(30000, 12, 3.67, 8.25, 25, 0);
  assert.equal(res.employeeContribution, 1080000);
  assert.ok(res.totalCorpus > 4000000);
});

test('Batch B: NPS calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('nps-calculator');
  assert.ok(golden);
  const res = core.nps(5000, 10, 30, 60, 40, 6);
  assert.equal(res.invested, 1800000);
  assert.ok(res.totalCorpus > 10000000);
});

// Batch C: income-tax-calculator, advance-tax-calculator, hra-calculator, in-hand-salary-calculator, gratuity-calculator, gst-calculator
test('Batch C: Income Tax calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('income-tax-calculator');
  assert.ok(golden);
  assert.equal(core.incomeTax(1275000, 'new', 0).totalTax, 0);
  assert.ok(core.incomeTax(1500000, 'new', 0).totalTax > 0);
});

test('Batch C: Advance Tax calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('advance-tax-calculator');
  assert.ok(golden);
  const res = core.advanceTax(100000, 20000);
  assert.equal(res.netTax, 80000);
  assert.equal(res.q1, 12000);
  assert.equal(core.advanceTax(9000, 0).q1, 0);
});

test('Batch C: HRA calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('hra-calculator');
  assert.ok(golden);
  const res = core.hra(600000, 0, 240000, 180000, true);
  assert.equal(res.exemptHra, 120000);
  assert.equal(res.taxableHra, 120000);
});

test('Batch C: In-Hand Salary calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('in-hand-salary-calculator');
  assert.ok(golden);
  const res = core.inHandSalary(1200000, 21600, 2400, 'new');
  assert.equal(res.annualTax, 0);
  assert.equal(res.monthlyInHand, 98000);
});

test('Batch C: Gratuity calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('gratuity-calculator');
  assert.ok(golden);
  const res = core.gratuity(50000, 10, true);
  assert.equal(res.gratuityAmount, 288462);
});

test('Batch C: GST calculator [UNVERIFIED-AGAINST-OLD-CODE]', () => {
  const golden = loadGolden('gst-calculator');
  assert.ok(golden);
  const ex = core.gst(10000, 18, 'exclusive');
  assert.equal(ex.gstAmount, 1800);
  assert.equal(ex.totalAmount, 11800);
  const inc = core.gst(11800, 18, 'inclusive');
  assert.equal(inc.netAmount, 10000);
});
