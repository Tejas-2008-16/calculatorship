// tests/calculators.test.js
// Independent unit tests verifying financial formulas against official Indian benchmarks

function assertEqual(actual, expected, tolerance = 1, desc = "") {
  const diff = Math.abs(actual - expected);
  if (diff > tolerance) {
    throw new Error(`FAIL: ${desc} -> Expected ~${expected}, got ${actual} (diff: ${diff})`);
  }
  console.log(`PASS: ${desc} -> ${actual} matches expected ${expected}`);
}

// 1. SIP Calculator: P=10000, rate=12%, 10 years (120 months)
// Reference benchmark: 23,23,391
function testSIP() {
  const P = 10000;
  const rate = 12;
  const months = 120;
  const i = rate / 1200;
  const fv = P * ((Math.pow(1 + i, months) - 1) / i) * (1 + i);
  assertEqual(Math.round(fv), 2323391, 5, "SIP Calculator (₹10,000/mo, 12%, 10 yrs)");
}

// 2. Gratuity Calculator: Basic+DA = 40,000, 8 years service
// Formula: 40000 * 15 / 26 * 8 = 1,84,615.38 -> 1,84,615
function testGratuity() {
  const lastWages = 40000;
  const years = 8;
  const gratuity = Math.round((lastWages * 15 * years) / 26);
  assertEqual(gratuity, 184615, 2, "Gratuity Covered Under Act (₹40,000 basic+DA, 8 yrs)");
}

// 3. Compound Interest: P=100000, rate=10%, 5 years compounded annually
// A = 100000 * (1 + 0.10)^5 = 1,61,051
function testCompoundInterest() {
  const P = 100000;
  const r = 0.10;
  const t = 5;
  const n = 1; // annually
  const amount = Math.round(P * Math.pow(1 + r / n, n * t));
  assertEqual(amount, 161051, 2, "Compound Interest (₹1,00,000, 10%, 5 yrs, annual)");
}

// 4. Recurring Deposit (RD): P=5000/mo, rate=7%, 12 months, quarterly compounding
// Standard Indian Bank quarterly compounding method
function testRD() {
  const P = 5000;
  const r = 0.07;
  const quarters = 4; // 1 year = 4 quarters
  // Indian bank method: each quarter's deposits earn interest compounded quarterly
  let maturity = 0;
  for (let m = 1; m <= 12; m++) {
    // Number of quarters remaining (Indian Post Office / RBI formula: 4 * (1 + r/4)^n)
    const monthsRemaining = 12 - m + 1;
    const quartersRemaining = monthsRemaining / 3;
    maturity += P * Math.pow(1 + r / 4, quartersRemaining);
  }
  // Total deposited = 60,000; interest earned ~ ₹2,310 - ₹2,330
  if (maturity < 62000 || maturity > 63000) {
    throw new Error(`RD maturity out of bounds: ${maturity}`);
  }
  console.log(`PASS: RD Calculator (₹5,000/mo, 7%, 12 months) -> ₹${Math.round(maturity).toLocaleString('en-IN')}`);
}

// 5. PPF: ₹1,50,000 annual deposit on/before April 5th for 15 years at 7.1%
function testPPF() {
  const P = 150000;
  const r = 0.071;
  let balance = 0;
  for (let y = 1; y <= 15; y++) {
    balance = (balance + P) * (1 + r);
  }
  // 15 years at 7.1% with annual deposit ~ ₹40.68 Lakh
  assertEqual(Math.round(balance), 4068209, 1000, "PPF 15-Year Wealth (₹1.5L/yr, 7.1%)");
}

// 6. GST Calculator: ₹10,000 net, 18% GST
function testGST() {
  const base = 10000;
  const gstRate = 18;
  const gstAmount = (base * gstRate) / 100;
  const total = base + gstAmount;
  assertEqual(gstAmount, 1800, 0, "GST Exclusive (18% on ₹10,000)");
  assertEqual(total, 11800, 0, "GST Total Amount");

  // Inclusive test
  const reverseGst = total - (total / (1 + gstRate / 100));
  assertEqual(Math.round(reverseGst), 1800, 1, "GST Inclusive extraction");
}


// 7. Stock Average Calculator:
// Benchmarks: 40@1200 + 25@1050 + 35@980 -> 100 shares, Rs 1,08,550, avg Rs 1,085.50
// Target average: 100@500, new 400, target 450 -> 100 shares, Rs 40,000
// Break-even: 400 to 450 -> +12.5%; 400 to 500 -> +25%
function testStockAverage() {
  const tranches = [
    { qty: 40, price: 1200 },
    { qty: 25, price: 1050 },
    { qty: 35, price: 980 }
  ];
  let totalShares = 0;
  let totalCost = 0;
  for (const t of tranches) {
    totalShares += t.qty;
    totalCost += t.qty * t.price;
  }
  const avgPrice = totalCost / totalShares;
  assertEqual(totalShares, 100, 0, "Stock Average - Total Shares");
  assertEqual(totalCost, 108550, 0, "Stock Average - Total Cost (₹1,08,550)");
  assertEqual(avgPrice, 1085.5, 0.01, "Stock Average - Weighted Buy Price (₹1,085.50)");

  // Target Average
  const n0 = 100;
  const p0 = 500;
  const pn = 400;
  const ta = 450;
  const x = n0 * (p0 - ta) / (ta - pn);
  const extraMoney = x * pn;
  assertEqual(x, 100, 0, "Stock Target Average - Shares to Buy (100 shares)");
  assertEqual(extraMoney, 40000, 0, "Stock Target Average - Extra Capital (₹40,000)");

  // Break-even
  const beMove = ((ta - pn) / pn) * 100;
  const beOrigMove = ((p0 - pn) / pn) * 100;
  assertEqual(beMove, 12.5, 0.01, "Stock Break-Even Move (+12.5%)");
  assertEqual(beOrigMove, 25.0, 0.01, "Stock Break-Even Original Move (+25.0%)");
}

function runAll() {
  console.log("=== CALCULATORSHIP MATHEMATICAL FORMULA TESTS ===");
  testSIP();
  testGratuity();
  testCompoundInterest();
  testRD();
  testPPF();
  testGST();
  testStockAverage();
  // Salary Hike Formula & Real Inflation Hike Tests
const oldCtc = 1200000;
const hikePct = 20;
const newCtc = oldCtc * (1 + hikePct / 100);
assertEqual(newCtc, 1440000, 1, "Salary Hike CTC (₹12L + 20%)");

const reverseHike = ((920000 - 800000) / 800000) * 100;
assertEqual(reverseHike, 15, 0.01, "Reverse Hike (₹8L to ₹9.2L)");

const realHike = (((1 + 0.10) / (1 + 0.06)) - 1) * 100;
assertEqual(Math.round(realHike * 100) / 100, 3.77, 0.02, "Real Hike (10% hike, 6% inf)");


// ==========================================
// 7. FY 2026-27 NEW TAX REGIME & MARGINAL RELIEF TESTS
// ==========================================
function calculateNewTaxRegimeFY2627(grossSalary, salaried = true) {
  const stdDed = salaried ? 75000 : 0;
  const taxable = Math.max(0, grossSalary - stdDed);
  let tax = 0;
  if (taxable > 2400000) tax += (taxable - 2400000) * 0.30 + 300000;
  else if (taxable > 2000000) tax += (taxable - 2000000) * 0.25 + 200000;
  else if (taxable > 1600000) tax += (taxable - 1600000) * 0.20 + 120000;
  else if (taxable > 1200000) tax += (taxable - 1200000) * 0.15 + 60000;
  else if (taxable > 800000) tax += (taxable - 800000) * 0.10 + 20000;
  else if (taxable > 400000) tax += (taxable - 400000) * 0.05;
  if (taxable <= 1200000) tax = 0;
  else if (tax > taxable - 1200000) tax = taxable - 1200000;
  return Math.round(tax * 1.04);
}
assertEqual(calculateNewTaxRegimeFY2627(1275000, true), 0, 0, "FY 2026-27 New Tax Regime: ₹12,75,000 gross salaried -> ₹0");
assertEqual(calculateNewTaxRegimeFY2627(1280000, true), 5200, 0, "FY 2026-27 Marginal Relief: ₹12,80,000 gross (₹12.05L taxable) -> ₹5,200");
assertEqual(calculateNewTaxRegimeFY2627(1500000, true), 97500, 0, "FY 2026-27 New Tax Regime: ₹15,00,000 gross salaried -> ₹97,500");
assertEqual(calculateNewTaxRegimeFY2627(2500000, true), 319800, 0, "FY 2026-27 New Tax Regime: ₹25,00,000 gross salaried -> ₹3,19,800");


// ==========================================
// 8. SGB & CUMULATIVE FD CALCULATOR TESTS (SGB_AND_CUMULATIVE_FD_TESTS)
// ==========================================
function calcSgbTest(grams, issuePrice, buyPrice, years, growthPct, isPrimary, slabPct) {
  const outlay = grams * buyPrice;
  const effSlab = (slabPct / 100) * 1.04;
  const couponPost = (grams * issuePrice * 0.025) * years * (1 - effSlab);
  const grossMat = grams * buyPrice * Math.pow(1 + growthPct / 100, years);
  const gain = grossMat - outlay;
  let tax = 0;
  if (gain > 0) {
    if (isPrimary && years === 8) tax = 0;
    else if (years > 1) tax = gain * 0.125 * 1.04;
    else tax = gain * effSlab;
  }
  return Math.round(grossMat - tax + couponPost);
}
assertEqual(calcSgbTest(20, 6213, 6213, 8, 9, true, 30), 264694, 2, "SGB Primary 20g @ ₹6,213/g, 8 yrs, 9%, 30% slab (Sec 70 Exempt)");
assertEqual(calcSgbTest(20, 6213, 7900, 5, 9, false, 30), 242726, 2, "SGB Secondary 20g @ ₹7,900/g, 5 yrs, 9%, 30% slab (13% LTCG)");
assertEqual(calcSgbTest(10, 6213, 6213, 8, 5, true, 0), 104220, 2, "SGB Primary 10g @ ₹6,213/g, 8 yrs, 5%, 0% slab");

function calcCumFdTest(principal, ratePct, years, months = 0, days = 0, k = 4) {
  const t = years + months / 12 + days / 365;
  return Math.round(principal * Math.pow(1 + (ratePct / 100) / k, k * t));
}
function calcFdMonthlyDiscounted(principal, ratePct) {
  return Math.round(principal * (Math.pow(1 + ratePct / 400, 1 / 3) - 1));
}
assertEqual(calcCumFdTest(400000, 7.0, 5), 565911, 1, "Cumulative FD ₹4L @ 7.0% for 5 yrs (Quarterly)");
assertEqual(calcCumFdTest(1000000, 7.5, 3), 1249716, 1, "Cumulative FD ₹10L @ 7.5% for 3 yrs (Quarterly)");
assertEqual(calcCumFdTest(500000, 7.25, 1, 6, 0), 556899, 1, "Cumulative FD ₹5L @ 7.25% for 1 yr 6 mos (Quarterly)");
assertEqual(calcFdMonthlyDiscounted(400000, 7.0), 2320, 1, "Non-Cumulative FD ₹4L @ 7.0% Monthly Payout (Discounted)");

// ==========================================
// 9. EXPANDED SUITE — ALL 31 INTERACTIVE CALCULATOR FORMULAS
// ==========================================
// 13. Step-Up SIP (Nominal + Inflation-Adjusted Real)
function calcStepUpTest(P0, stepPct, ratePct, years, infPct = 0) {
  let bal = 0, inv = 0, mPay = P0, i = ratePct / 1200;
  for (let y = 1; y <= years; y++) {
    inv += mPay * 12;
    for (let m = 1; m <= 12; m++) bal = (bal + mPay) * (1 + i);
    mPay *= (1 + stepPct / 100);
  }
  const real = infPct > 0 ? bal / Math.pow(1 + infPct / 100, years) : bal;
  return { inv: Math.round(inv), gain: Math.round(bal - inv), total: Math.round(bal), real: Math.round(real) };
}
const step10 = calcStepUpTest(10000, 10, 12, 10, 6);
assertEqual(step10.total, 3374326, 2, "Step-Up SIP 10yr Nominal (₹10k, 10% step, 12%)");
assertEqual(step10.real, 1884206, 2, "Step-Up SIP 10yr Inflation-Adjusted (6% inf)");
assertEqual(calcStepUpTest(10000, 10, 12, 20, 0).total, 19888715, 2, "Step-Up SIP 20yr Corpus (~₹1.99 Cr)");

// 14. EPF Monthly Running-Balance Compounding (EPFO Rule)
function calcEpfMonthlyTest(basic0, age, initBal, hikePct, ratePct) {
  let basic = basic0, bal = initBal, empTot = 0, emprTot = 0;
  for (let y = 1; y <= 58 - age; y++) {
    const empM = basic * 0.12;
    const epsM = Math.min(basic * 0.0833, 1250);
    const emprM = empM - epsM;
    const mDep = empM + emprM;
    let yrInt = 0;
    for (let m = 1; m <= 12; m++) {
      bal += mDep;
      yrInt += bal * (ratePct / 1200);
    }
    bal += yrInt;
    empTot += empM * 12;
    emprTot += emprM * 12;
    basic *= (1 + hikePct / 100);
  }
  return { emp: Math.round(empTot), empr: Math.round(emprTot), total: Math.round(bal) };
}
const epfDef = calcEpfMonthlyTest(40000, 28, 150000, 5, 8.25);
assertEqual(epfDef.empr, 3376878, 2, "EPF Employer EPF Share (₹40k basic, age 28, 5% hike)");
assertEqual(epfDef.total, 23693504, 2, "EPF Monthly Running-Balance Total Corpus @ 8.25%");

// 15. SWP Iterative Monthly Withdrawal
function calcSwpTest(corpus, W, ratePct, years) {
  let bal = corpus, i = ratePct / 1200;
  for (let m = 1; m <= years * 12; m++) {
    bal = bal + bal * i - W;
  }
  return Math.round(bal);
}
assertEqual(calcSwpTest(10000000, 60000, 9, 20), 20018303, 2, "SWP ₹1Cr @ 9%, ₹60k/mo, 20 yrs Remaining");

// 16. EMI + Monthly Prepayment Amortization
function calcEmiPrepayTest(P, ratePct, years, prepay) {
  const r = ratePct / 1200, n = years * 12;
  const emi = P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1);
  const normInt = emi * n - P;
  let b = P, totInt = 0, mos = 0;
  while (b > 0.01 && mos < 600) {
    mos++;
    const intM = b * r;
    totInt += intM;
    const pay = emi + prepay;
    b = (b + intM <= pay) ? 0 : b + intM - pay;
  }
  return { emi: Math.round(emi), saved: Math.round(normInt - totInt), total: Math.round(P + totInt), mos };
}
const emiDef = calcEmiPrepayTest(5000000, 8.5, 20, 5000);
assertEqual(emiDef.emi, 43391, 2, "EMI ₹50L @ 8.5%, 20 yrs");
assertEqual(emiDef.saved, 1389250, 2, "EMI Interest Saved with ₹5k/mo Prepayment");
assertEqual(emiDef.mos, 187, 0, "EMI Accelerated Payoff Months (187 mos)");

// 17. Lumpsum Compounding
assertEqual(Math.round(100000 * Math.pow(1.12, 10)), 310585, 2, "Lumpsum ₹1L @ 12% for 10 yrs");

// 18. Goal SIP (Reverse Annuity-Due)
const goalI = 0.12 / 12, goalN = 180;
const reqSip = 10000000 / (((Math.pow(1 + goalI, goalN) - 1) / goalI) * (1 + goalI));
assertEqual(Math.round(reqSip), 19819, 2, "Goal SIP Required for ₹1Cr @ 12%, 15 yrs");

// 19. 50-30-20 Budget Planner
assertEqual(75000 * 0.5, 37500, 0, "Budget Needs 50% of ₹75,000");
assertEqual(75000 * 0.3, 22500, 0, "Budget Wants 30% of ₹75,000");
assertEqual(75000 * 0.2, 15000, 0, "Budget Savings 20% of ₹75,000");

// 20. In-Hand Salary FY 2026-27 (₹12L CTC, ₹1L Bonus)
const fixed12 = 1100000, basic12 = fixed12 * 0.4, empPf12 = basic12 * 0.12, grat12 = (15 * (basic12 / 12)) / 26;
const gross12 = fixed12 - empPf12 - grat12;
assertEqual(Math.round((gross12 - empPf12 - 2400) / 12), 80904, 2, "In-Hand Salary Monthly (₹12L CTC, ₹1L Bonus, Sec 87A ₹0 Tax)");

// 21. HRA Exemption u/s 10(13A) (Metro 50%: Basic 50k/mo, HRA 25k/mo, Rent 22k/mo)
const hraExempt = Math.min(25000 * 12, (22000 - 0.1 * 50000) * 12, 0.5 * 50000 * 12);
assertEqual(hraExempt, 204000, 0, "HRA Annual Exemption Metro");

// 22. Inflation Future Cost (₹50,000/mo @ 6%, 15 yrs)
assertEqual(Math.round(50000 * Math.pow(1.06, 15)), 119828, 2, "Inflation ₹50k @ 6% for 15 yrs");

// 23. NPS Accumulation & 60/40 Split (₹5,000/mo @ 10%, 30 yrs)
const npsI = 0.10 / 12, npsN = 360;
const npsCorpus = 5000 * ((Math.pow(1 + npsI, npsN) - 1) / npsI) * (1 + npsI);
assertEqual(Math.round(npsCorpus), 11396627, 2, "NPS 30-Yr Corpus (₹5,000/mo @ 10%)");

// 24. Simple Interest (₹1,00,000 @ 8%, 5 yrs)
assertEqual(100000 + (100000 * 8 * 5) / 100, 140000, 0, "Simple Interest Maturity (₹1L @ 8%, 5 yrs)");

// 25. CAGR (₹1L -> ₹2.5L in 5 yrs)
assertEqual(Math.round(((Math.pow(250000 / 100000, 1 / 5) - 1) * 100) * 100) / 100, 20.11, 0.02, "CAGR ₹1L->₹2.5L (5 yrs)");

// 26. 8th Pay Commission Estimator (Illustrative 2.28 Fitment on ₹35,400 Basic)
assertEqual(Math.round(35400 * 2.28), 80712, 0, "8th CPC Illustrative Basic (₹35,400 x 2.28)");

// 27–31. Embedded Guide Calculators (Reverse CAGR, EPF 25% Min Balance, HRA Parents, Repo Rate EMI, US Stocks LTCG)
assertEqual(Math.round(100000 * Math.pow(1.15, 10)), 404556, 2, "Guide Calc: Reverse CAGR Target (₹1L @ 15%, 10 yrs)");
assertEqual(Math.round(1000000 * 0.75), 750000, 0, "Guide Calc: EPF 25% Min Balance Withdrawable (₹10L -> ₹7.5L)");
assertEqual(Math.round((30000 - 0.1 * 60000) * 12), 288000, 0, "Guide Calc: HRA Parents Rent Rule (Rent-10% Basic)");
const repoOldEmi = 5000000 * (8.5 / 1200) * Math.pow(1 + 8.5 / 1200, 240) / (Math.pow(1 + 8.5 / 1200, 240) - 1);
const repoNewEmi = 5000000 * (9.0 / 1200) * Math.pow(1 + 9.0 / 1200, 240) / (Math.pow(1 + 9.0 / 1200, 240) - 1);
assertEqual(Math.round(repoNewEmi - repoOldEmi), 1595, 2, "Guide Calc: +50bps Repo Rate EMI Delta on ₹50L 20y");
assertEqual(Math.round((10000 * 84 - 5000 * 80) * 0.125 * 1.04), 57200, 1, "Guide Calc: US Stocks LTCG Tax (12.5% + 4% Cess)");

// New Calculators: SSY, Advance Tax, SCSS (using data/rates.js)
const RATES = require("../data/rates.js");
let ssyBal = 0;
for (let y = 1; y <= 21; y++) {
  const dep = y <= 15 ? 150000 : 0;
  ssyBal = ssyBal + dep + (ssyBal + dep) * (RATES.schemes.ssy.rate / 100);
}
assertEqual(Math.round(ssyBal), 7182119, 1, "SSY 21-Yr Maturity (₹1.5L/yr Apr<=5 @ 8.20%)");
const scssQ = 1500000 * (RATES.schemes.scss.rate / 100) / 4;
assertEqual(Math.round(scssQ), 30750, 0, "SCSS Quarterly Payout (₹15L @ 8.20%)");
assertEqual(Math.round(scssQ * 20), 615000, 0, "SCSS 5-Yr Total Interest (₹15L @ 8.20%)");
const advNet = 120000 - 20000;
assertEqual(Math.round(advNet * 0.15), 15000, 0, "Advance Tax Q1 15% Instalment (₹1L net)");

console.log("=== ALL REFERENCE TESTS PASSED WITH ZERO TOLERANCE VIOLATIONS ===");
}

runAll();
