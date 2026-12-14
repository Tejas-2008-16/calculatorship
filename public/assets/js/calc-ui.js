/* calc-ui.js — Shared UI controller for all 18 Calculatorship calculators */
(function (root) {
  var inrFormatter = new Intl.NumberFormat('en-IN', { maximumFractionDigits: 0 });

  function formatINR(num) {
    if (!Number.isFinite(num)) return '—';
    return '\u20B9' + inrFormatter.format(Math.round(num));
  }

  function formatMagnitude(num) {
    if (!Number.isFinite(num) || num < 1000) return '';
    if (num >= 1e7) return (num / 1e7).toFixed(2).replace(/\.00$/, '') + ' crore';
    if (num >= 1e5) return (num / 1e5).toFixed(2).replace(/\.00$/, '') + ' lakh';
    if (num >= 1e3) return (num / 1e3).toFixed(1).replace(/\.0$/, '') + ' thousand';
    return '';
  }

  function updateRangeProgress(range) {
    var min = parseFloat(range.min) || 0;
    var max = parseFloat(range.max) || 100;
    var val = parseFloat(range.value) || 0;
    var pct = max > min ? ((val - min) / (max - min)) * 100 : 0;
    pct = Math.max(0, Math.min(100, pct));
    range.style.setProperty('--progress', pct.toFixed(2) + '%');
  }

  function syncSliders(form) {
    var ranges = form.querySelectorAll('input[type="range"][data-sync]');
    for (var i = 0; i < ranges.length; i++) {
      (function (range) {
        var targetId = range.getAttribute('data-sync');
        var numInput = document.getElementById(targetId);
        if (!numInput) return;

        updateRangeProgress(range);

        range.addEventListener('input', function () {
          numInput.value = range.value;
          updateRangeProgress(range);
          updateMagnitudeHint(numInput);
        });

        numInput.addEventListener('input', function () {
          var val = parseFloat(numInput.value);
          if (Number.isFinite(val)) {
            var min = parseFloat(range.min);
            var max = parseFloat(range.max);
            range.value = Math.min(max, Math.max(min, val));
            updateRangeProgress(range);
          }
          updateMagnitudeHint(numInput);
        });

        updateMagnitudeHint(numInput);
      })(ranges[i]);
    }
  }

  function updateMagnitudeHint(input) {
    if (!input || input.type !== 'number') return;
    var id = (input.id || input.name || '').toLowerCase();
    var isMoney = /amount|principal|sip|lumpsum|salary|income|rent|deposit|ctc|basic|da|tax|gst|price|cost|expense|corpus/.test(id);
    if (!isMoney) return;
    var hintId = input.id + '-hint';
    var hintEl = document.getElementById(hintId);
    if (!hintEl) {
      hintEl = document.createElement('div');
      hintEl.id = hintId;
      hintEl.className = 'calc-magnitude-hint';
      input.insertAdjacentElement('afterend', hintEl);
    }
    var val = parseFloat(input.value);
    var text = formatMagnitude(val);
    hintEl.textContent = text ? formatINR(val) + ' (' + text + ')' : '';
  }

  function renderDonutSvg(partA, partB, labelA, labelB) {
    var total = partA + partB;
    if (!Number.isFinite(total) || total <= 0) return '';
    var pctA = (partA / total) * 100;
    var r = 36;
    var c = 2 * Math.PI * r;
    var dashA = (pctA / 100) * c;
    var alt = (labelA || 'Principal') + ' ' + pctA.toFixed(0) + '%, ' + (labelB || 'Returns') + ' ' + (100 - pctA).toFixed(0) + '%';
    return '<svg class="calc-donut" width="96" height="96" viewBox="0 0 96 96" role="img" aria-label="' + alt + '">' +
      '<circle cx="48" cy="48" r="' + r + '" fill="none" stroke="var(--chart-2)" stroke-width="12" />' +
      '<circle cx="48" cy="48" r="' + r + '" fill="none" stroke="var(--chart-1)" stroke-width="12" stroke-dasharray="' + dashA.toFixed(1) + ' ' + c.toFixed(1) + '" transform="rotate(-90 48 48)" />' +
      '</svg>';
  }

  function restoreFromUrl(form) {
    if (!root.URLSearchParams) return;
    var params = new URLSearchParams(root.location.search);
    params.forEach(function (val, key) {
      var el = form.elements[key] || document.getElementById(key);
      if (!el) return;
      if (el.type === 'checkbox') {
        el.checked = val === '1' || val === 'true';
      } else if (el.type === 'number' || el.type === 'range') {
        var num = parseFloat(val);
        if (!Number.isFinite(num)) return;
        var min = el.min !== '' ? parseFloat(el.min) : -Infinity;
        var max = el.max !== '' ? parseFloat(el.max) : Infinity;
        el.value = String(Math.min(max, Math.max(min, num)));
      } else {
        el.value = val;
      }
    });
  }

  function buildShareUrl(form) {
    var params = new URLSearchParams();
    var els = form.querySelectorAll('input, select');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (el.type === 'range' || !el.id) continue;
      if (el.type === 'checkbox') {
        params.set(el.id, el.checked ? '1' : '0');
      } else if (el.value !== '') {
        params.set(el.id, el.value);
      }
    }
    return root.location.origin + root.location.pathname + '?' + params.toString();
  }

  function initCalculator(config) {
    var form = document.getElementById('calc-form');
    var resultsEl = document.getElementById('calc-results');
    var errorEl = document.getElementById('calc-error');
    var resetBtn = document.getElementById('calc-reset');
    if (!form || !resultsEl || !config || typeof config.compute !== 'function') return;

    restoreFromUrl(form);
    syncSliders(form);

    function run() {
      if (errorEl) {
        errorEl.textContent = '';
        errorEl.hidden = true;
      }
      try {
        var values = config.readInputs(form);
        var output = config.compute(values);
        var html = config.renderResults(output, formatINR);
        if (output && Number.isFinite(output.invested) && Number.isFinite(output.returns)) {
          html = renderDonutSvg(output.invested, Math.max(0, output.returns), 'Invested', 'Returns') + html;
        } else if (output && Number.isFinite(output.principal) && Number.isFinite(output.interest || output.totalInterest)) {
          html = renderDonutSvg(output.principal, Math.max(0, output.interest || output.totalInterest), 'Principal', 'Interest') + html;
        }
        var discMap = root.CalculatorshipDisclaimers || {};
        if (config.id && discMap[config.id]) {
          html += '<p class="calc-short-note">' + discMap[config.id] + '</p>';
        }
        html += '<div class="calc-actions-bar">' +
          '<button type="button" class="btn btn-secondary btn-sm" id="calc-copy-summary">Copy result summary</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="calc-copy-link">Copy link with inputs</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="calc-share">Share</button>' +
          '<button type="button" class="btn btn-secondary btn-sm" id="calc-print">Print / Save PDF</button>' +
          '</div>';
        resultsEl.innerHTML = html;

        var copySummaryBtn = document.getElementById('calc-copy-summary');
        if (copySummaryBtn && navigator.clipboard) {
          copySummaryBtn.addEventListener('click', function () {
            var primary = resultsEl.querySelector('.result-value');
            var text = (document.querySelector('h1') ? document.querySelector('h1').textContent : 'Result') + ': ' + (primary ? primary.textContent : resultsEl.textContent.slice(0, 120));
            navigator.clipboard.writeText(text).then(function () {
              copySummaryBtn.textContent = 'Copied';
              setTimeout(function () { copySummaryBtn.textContent = 'Copy result summary'; }, 1500);
            });
          });
        }

        var copyLinkBtn = document.getElementById('calc-copy-link');
        if (copyLinkBtn && navigator.clipboard) {
          copyLinkBtn.addEventListener('click', function () {
            navigator.clipboard.writeText(buildShareUrl(form)).then(function () {
              copyLinkBtn.textContent = 'Link copied';
              setTimeout(function () { copyLinkBtn.textContent = 'Copy link with inputs'; }, 1500);
            });
          });
        }
        var shareBtn = document.getElementById('calc-share');
        if (shareBtn) {
          shareBtn.addEventListener('click', function () {
            var shareUrl = buildShareUrl(form);
            if (navigator.share) {
              navigator.share({ title: document.title, url: shareUrl }).catch(function () {});
            } else if (navigator.clipboard) {
              navigator.clipboard.writeText(shareUrl).then(function () {
                shareBtn.textContent = 'Link copied';
                setTimeout(function () { shareBtn.textContent = 'Share'; }, 1500);
              });
            }
          });
        }
        var printBtn = document.getElementById('calc-print');
        if (printBtn) {
          printBtn.addEventListener('click', function () {
            window.print();
          });
        }
      } catch (err) {
        if (errorEl) {
          errorEl.textContent = err.message || 'Please enter valid numbers.';
          errorEl.hidden = false;
        }
        resultsEl.innerHTML = '<p class="calc-empty-state">Enter valid inputs to see your estimate.</p>';
      }
    }

    form.addEventListener('input', run);
    form.addEventListener('change', run);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      run();
    });

    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        form.reset();
        var ranges = form.querySelectorAll('input[type="range"][data-sync]');
        for (var i = 0; i < ranges.length; i++) {
          updateRangeProgress(ranges[i]);
          var numInput = document.getElementById(ranges[i].getAttribute('data-sync'));
          if (numInput) updateMagnitudeHint(numInput);
        }
        run();
      });
    }

    run();
  }

  root.CalculatorshipUI = {
    formatINR: formatINR,
    formatMagnitude: formatMagnitude,
    init: initCalculator,
    initCalculator: initCalculator
  };
})(typeof window !== 'undefined' ? window : globalThis);
