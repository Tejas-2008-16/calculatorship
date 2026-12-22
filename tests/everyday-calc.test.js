/* everyday-calc.test.js — Unit & regression tests for Age, Discount, Fuel Cost, and Date Difference calculators */
const test = require('node:test');
const assert = require('node:assert/strict');
const calc = require('../public/assets/js/everyday-calc.js');

test('Age: normal calculation matches worked example (2000-01-15 to 2026-12-22)', () => {
  const res = calc.calculateAge('2000-01-15', '2026-12-22');
  assert.equal(res.years, 26);
  assert.equal(res.months, 11);
  assert.equal(res.days, 7);
  assert.equal(res.totalDays, 9838);
  assert.equal(res.nextBirthday, '2027-01-15');
  assert.equal(res.daysUntilNextBirthday, 24);
  assert.equal(res.nextBirthdayAdjustedLeapDay, false);
});

test('Age: leap-year birthday (29 Feb 2000) in non-leap and leap years', () => {
  const inNonLeap = calc.calculateAge('2000-02-29', '2025-03-01');
  assert.equal(inNonLeap.years, 25);
  assert.equal(inNonLeap.nextBirthday, '2026-02-28');
  assert.equal(inNonLeap.nextBirthdayAdjustedLeapDay, true);

  const beforeLeap = calc.calculateAge('2000-02-29', '2028-01-10');
  assert.equal(beforeLeap.nextBirthday, '2028-02-29');
  assert.equal(beforeLeap.nextBirthdayAdjustedLeapDay, false);
});

test('Age: rejects future DOB and invalid calendar dates', () => {
  assert.throws(() => calc.calculateAge('2030-01-01', '2026-12-22'), /cannot be later/);
  assert.throws(() => calc.calculateAge('2023-02-29', '2026-12-22'), /valid date of birth/);
  assert.throws(() => calc.calculateAge('', '2026-12-22'), /valid date of birth/);
});

test('Discount: single and stacked sequential discounts', () => {
  const single = calc.calculateDiscount(2000, 20, 0);
  assert.equal(single.firstDiscount, 400);
  assert.equal(single.totalSavings, 400);
  assert.equal(single.finalPrice, 1600);
  assert.equal(single.effectiveDiscountPercent, 20);

  const stacked = calc.calculateDiscount(2000, 20, 10);
  assert.equal(stacked.firstDiscount, 400);
  assert.equal(stacked.priceAfterFirst, 1600);
  assert.equal(stacked.secondDiscount, 160);
  assert.equal(stacked.totalSavings, 560);
  assert.equal(stacked.finalPrice, 1440);
  assert.equal(stacked.effectiveDiscountPercent, 28);
});

test('Discount: decimal percentages and invalid inputs', () => {
  const dec = calc.calculateDiscount(999, 12.5, 0);
  assert.equal(dec.firstDiscount, 124.88);
  assert.equal(dec.finalPrice, 874.13);
  assert.throws(() => calc.calculateDiscount(-10, 10, 0), /non-negative/);
  assert.throws(() => calc.calculateDiscount(100, 101, 0), /between 0 and 100/);
  assert.throws(() => calc.calculateDiscount(100, -5, 0), /between 0 and 100/);
  assert.throws(() => calc.calculateDiscount(100, 10, 150), /between 0 and 100/);
});

test('Fuel Cost: one-way, round-trip, and validation', () => {
  const oneWay = calc.calculateFuelCost(150, 15, 100, false);
  assert.equal(oneWay.totalDistance, 150);
  assert.equal(oneWay.fuelRequiredLitres, 10);
  assert.equal(oneWay.totalCost, 1000);
  assert.equal(oneWay.costPerKm, 6.67);

  const roundTrip = calc.calculateFuelCost(150, 15, 100, true);
  assert.equal(roundTrip.totalDistance, 300);
  assert.equal(roundTrip.fuelRequiredLitres, 20);
  assert.equal(roundTrip.totalCost, 2000);
  assert.equal(roundTrip.costPerKm, 6.67);

  assert.throws(() => calc.calculateFuelCost(0, 15, 100, false), /greater than zero/);
  assert.throws(() => calc.calculateFuelCost(100, 0, 100, false), /greater than zero/);
  assert.throws(() => calc.calculateFuelCost(100, 15, -5, false), /greater than zero/);
});

test('Date Difference: leap year exclusive vs inclusive and reverse order', () => {
  const ex = calc.calculateDateDifference('2024-01-01', '2024-12-31', false);
  assert.equal(ex.totalDays, 365);
  assert.equal(ex.years, 0);
  assert.equal(ex.months, 11);
  assert.equal(ex.days, 30);
  assert.equal(ex.weeks, 52);
  assert.equal(ex.remainingDays, 1);
  assert.equal(ex.reversed, false);

  const inc = calc.calculateDateDifference('2024-01-01', '2024-12-31', true);
  assert.equal(inc.totalDays, 366);
  assert.equal(inc.years, 1);
  assert.equal(inc.months, 0);
  assert.equal(inc.days, 0);
  assert.equal(inc.weeks, 52);
  assert.equal(inc.remainingDays, 2);

  const rev = calc.calculateDateDifference('2024-12-31', '2024-01-01', false);
  assert.equal(rev.totalDays, 365);
  assert.equal(rev.reversed, true);

  assert.throws(() => calc.calculateDateDifference('2025-02-29', '2025-03-01', false), /valid start date/);
  assert.throws(() => calc.calculateDateDifference('2024-01-01', 'invalid', false), /valid end date/);
});
