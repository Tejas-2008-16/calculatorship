/* Calculatorship calculators.js — all calculator logic, rates, validUntil dates */
window.CALC_RATES = {
  validUntil: '2027-03-31',
  ppf: 7.1,
  ssy: 8.2,
  nsc: 7.7,
  scss: 8.2,
  epf: 8.25,
  sgb_coupon: 2.5
};

(function () {
  function fmtINR(n) {
    return '₹' + Math.round(n).toLocaleString('en-IN');
  }

  // SIP Calculator
  var sipMonthly = document.getElementById('sip-monthly');
  var sipRate = document.getElementById('sip-rate');
  var sipYears = document.getElementById('sip-years');
  if (sipMonthly && sipRate && sipYears) {
    function updateSIP() {
      var p = Math.max(0, parseFloat(sipMonthly.value) || 0);
      var annualRate = Math.max(0, parseFloat(sipRate.value) || 0);
      var yrs = Math.max(1, parseInt(sipYears.value, 10) || 1);
      var n = yrs * 12;
      var r = annualRate / 12 / 100;
      var total = r > 0 ? p * ((Math.pow(1 + r, n) - 1) / r) * (1 + r) : p * n;
      var invested = p * n;
      var gains = total - invested;

      document.getElementById('sip-total').textContent = fmtINR(total);
      document.getElementById('sip-invested').textContent = fmtINR(invested);
      document.getElementById('sip-gains').textContent = fmtINR(gains);

      // Year-by-year table
      var tbody = document.getElementById('sip-table-body');
      if (tbody) {
        var rows = '';
        for (var y = 1; y <= yrs; y++) {
          var m = y * 12;
          var val = r > 0 ? p * ((Math.pow(1 + r, m) - 1) / r) * (1 + r) : p * m;
          var inv = p * m;
          rows += '<tr><td>Year ' + y + '</td><td>' + fmtINR(inv) + '</td><td>' + fmtINR(val - inv) + '</td><td>' + fmtINR(val) + '</td></tr>';
        }
        tbody.innerHTML = rows;
      }

      // Simple inline SVG bar chart (Invested vs Gains)
      var svg = document.getElementById('sip-chart');
      if (svg && total > 0) {
        var invW = Math.round((invested / total) * 400);
        var gainW = 400 - invW;
        svg.innerHTML =
          '<rect x="0" y="10" width="' + invW + '" height="28" rx="4" fill="#E5E7EB"/>' +
          '<rect x="' + invW + '" y="10" width="' + gainW + '" height="28" rx="4" fill="#0F6B4F"/>' +
          '<text x="0" y="56" font-size="12" fill="#4B5563">Invested (' + Math.round((invested / total) * 100) + '%)</text>' +
          '<text x="400" y="56" font-size="12" fill="#0F6B4F" text-anchor="end">Est. Returns (' + Math.round((gains / total) * 100) + '%)</text>';
      }
    }
    [sipMonthly, sipRate, sipYears].forEach(function (el) {
      el.addEventListener('input', updateSIP);
    });
    updateSIP();
  }
})();
