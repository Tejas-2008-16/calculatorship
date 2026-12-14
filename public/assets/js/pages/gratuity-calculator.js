/* pages/gratuity-calculator.js — Page-specific calculator initialization */
"use strict";

document.addEventListener('DOMContentLoaded', function () {
      var core = window.CalculatorshipCore;
      window.CalculatorshipUI.init({
        id: 'gratuity-calculator',
        readInputs: function (form) { return { salary: parseFloat(form.elements['salary'].value), years: parseFloat(form.elements['years'].value) }; },
        compute: function (v) { return core.gratuity(v.salary, v.years, true); },
        renderResults: function (out, fmt) { return '<div class="stat-row"><span>Years Counted</span><strong>' + out.yearsCounted + '</strong></div>' + '<div class="stat-row"><span>Gratuity Amount</span><strong>' + fmt(out.gratuityAmount) + '</strong></div>'; }
      });
    });
