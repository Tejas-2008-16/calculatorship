/* rates.js — Statutory rates and constants copied from old code, each with official source and verifiedOn: null */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.CalculatorshipRates = factory();
  }
}(typeof self !== 'undefined' ? self : this, function () {
  return {
    ssyInterestRate: { value: 8.2, unit: '% p.a.', source: 'India Post / Ministry of Finance', verifiedOn: null },
    scssInterestRate: { value: 8.2, unit: '% p.a.', source: 'India Post / Ministry of Finance', verifiedOn: null },
    epfInterestRate: { value: 8.25, unit: '% p.a.', source: 'Employees\' Provident Fund Organisation (EPFO)', verifiedOn: null },
    newRegimeStdDeduction: { value: 75000, unit: 'INR', source: 'Income Tax Department', verifiedOn: null },
    newRegimeRebateLimit: { value: 1200000, unit: 'INR', source: 'Income Tax Department (Sec 87A)', verifiedOn: null },
    newRegimeSlabs: {
      value: [
        [400000, 0],
        [800000, 0.05],
        [1200000, 0.10],
        [1600000, 0.15],
        [2000000, 0.20],
        [2400000, 0.25],
        [Infinity, 0.30]
      ],
      unit: 'INR / rate',
      source: 'Income Tax Department (FY 2026-27)',
      verifiedOn: null
    },
    healthEducationCess: { value: 0.04, unit: 'rate', source: 'Income Tax Department', verifiedOn: null }
  };
}));
