/* pages/fuel-cost-calculator.js — Page-specific controller for Fuel Cost Calculator */
"use strict";

(function () {
  var calc = window.EverydayCalc;
  var ui = window.CalculatorshipUI;
  var form = document.getElementById('calc-form');
  var distEl = document.getElementById('inp-distance');
  var tripEl = document.getElementById('inp-trip-type');
  var mileageEl = document.getElementById('inp-mileage');
  var priceEl = document.getElementById('inp-fuel-price');
  var resultsEl = document.getElementById('calc-results');
  var errorEl = document.getElementById('calc-error');
  var resetBtn = document.getElementById('calc-reset');

  if (!calc || !ui || !form || !resultsEl) return;

  function showError(msg) {
    if (!errorEl) return;
    errorEl.textContent = msg || '';
    errorEl.hidden = !msg;
  }

  function run() {
    try {
      var out = calc.calculateFuelCost(
        parseFloat(distEl.value),
        parseFloat(mileageEl.value),
        parseFloat(priceEl.value),
        tripEl.value === 'round-trip'
      );
      showError('');
      var fmt = ui.formatINRPaise;
      var html = '';
      html += '<div class="stat-row"><span>Total Distance</span><strong>' + out.totalDistance.toFixed(2) + ' km</strong></div>';
      html += '<div class="stat-row"><span>Estimated Fuel Needed</span><strong>' + out.fuelRequiredLitres.toFixed(2) + ' L</strong></div>';
      html += '<div class="stat-row"><span>Cost per km</span><strong>' + fmt(out.costPerKm) + ' / km</strong></div>';
      html += '<div class="stat-row"><span>Estimated Fuel Cost</span><strong class="result-value">' + fmt(out.totalCost) + '</strong></div>';
      resultsEl.innerHTML = html;
    } catch (err) {
      showError(err.message || 'Please enter valid numbers.');
      resultsEl.innerHTML = '<p class="calc-empty-state">Enter valid trip details to estimate fuel cost.</p>';
    }
  }

  form.addEventListener('input', run);
  form.addEventListener('change', run);
  form.addEventListener('submit', function (e) { e.preventDefault(); run(); });

  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      form.reset();
      run();
    });
  }

  run();
})();
