/* pages/gst-calculator.js — Page-specific calculator initialization */
"use strict";

document.addEventListener('DOMContentLoaded', function () {
      var core = window.CalculatorshipCore;
      window.CalculatorshipUI.init({
        id: 'gst-calculator',
        readInputs: function (form) { return { amount: parseFloat(form.elements['amount'].value), rate: form.elements['rate'].value, mode: form.elements['mode'].value }; },
        compute: function (v) { return core.gst(v.amount, Number(v.rate), v.mode); },
        renderResults: function (out, fmt) { return '<div class="stat-row"><span>Net Amount</span><strong>' + fmt(out.netAmount) + '</strong></div>' + '<div class="stat-row"><span>Total GST</span><strong>' + fmt(out.gstAmount) + '</strong></div>' + '<div class="stat-row"><span>CGST</span><strong>' + fmt(out.cgst) + '</strong></div>' + '<div class="stat-row"><span>SGST</span><strong>' + fmt(out.sgst) + '</strong></div>' + '<div class="stat-row"><span>Total Amount</span><strong>' + fmt(out.totalAmount) + '</strong></div>'; }
      });
    });
