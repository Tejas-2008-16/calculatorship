/* Calculatorship — Central Government-Set Small Savings & Statutory Rates Config
 * Valid until: 31 Dec 2026 (Q3 Tax Year 2026-27: 1 Oct 2026 – 31 Dec 2026)
 * Primary sources: Ministry of Finance (dea.gov.in), National Savings Institute (nsiindia.gov.in), India Post (indiapost.gov.in), EPFO (epfindia.gov.in), Income Tax Dept (incometax.gov.in)
 */
(function (root) {
  var RATES = {
    validUntil: "2026-12-31",
    validUntilLabel: "31 Dec 2026",
    notice: "Rates valid until 31 Dec 2026; check the official source for updates.",
    schemes: {
      ssy: {
        name: "Sukanya Samriddhi Yojana (SSY)",
        rate: 8.20,
        compounding: "annual",
        minDeposit: 250,
        maxDeposit: 150000,
        depositYears: 15,
        maturityYears: 21,
        validUntil: "2026-12-31",
        sourceUrl: "https://www.nsiindia.gov.in/"
      },
      scss: {
        name: "Senior Citizens Savings Scheme (SCSS)",
        rate: 8.20,
        payout: "quarterly",
        minDeposit: 1000,
        maxDeposit: 3000000,
        tenureYears: 5,
        extensionYears: 3,
        tdsThresholdSenior: 100000,
        tdsSection: "Section 393(1) of Income-tax Act, 2025 (old Section 194A)",
        validUntil: "2026-12-31",
        sourceUrl: "https://www.indiapost.gov.in/"
      },
      ppf: {
        name: "Public Provident Fund (PPF)",
        rate: 7.10,
        compounding: "annual",
        minDeposit: 500,
        maxDeposit: 150000,
        tenureYears: 15,
        validUntil: "2026-12-31",
        sourceUrl: "https://www.indiapost.gov.in/"
      },
      pomis: {
        name: "Post Office Monthly Income Scheme (POMIS)",
        rate: 7.40,
        payout: "monthly",
        maxSingle: 900000,
        maxJoint: 1500000,
        tenureYears: 5,
        validUntil: "2026-12-31",
        sourceUrl: "https://www.indiapost.gov.in/"
      },
      nsc: {
        name: "National Savings Certificate (NSC)",
        rate: 7.70,
        compounding: "annual",
        tenureYears: 5,
        validUntil: "2026-12-31",
        sourceUrl: "https://www.indiapost.gov.in/"
      },
      kvp: {
        name: "Kisan Vikas Patra (KVP)",
        rate: 7.50,
        compounding: "annual",
        maturityMonths: 115,
        validUntil: "2026-12-31",
        sourceUrl: "https://www.indiapost.gov.in/"
      },
      potd5: {
        name: "Post Office 5-Year Time Deposit (POTD)",
        rate: 7.50,
        compounding: "quarterly",
        validUntil: "2026-12-31",
        sourceUrl: "https://www.indiapost.gov.in/"
      },
      rd5: {
        name: "Post Office 5-Year Recurring Deposit (RD)",
        rate: 6.70,
        compounding: "quarterly",
        validUntil: "2026-12-31",
        sourceUrl: "https://www.nsiindia.gov.in/"
      }
    }
  };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = RATES;
  } else {
    root.CS_RATES = RATES;
  }
})(typeof window !== "undefined" ? window : globalThis);
