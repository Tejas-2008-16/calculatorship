'use strict';

(function () {
  var searchInput = document.getElementById('blog-search');
  var grid = document.getElementById('blog-grid');
  var countEl = document.getElementById('blog-count');
  var emptyEl = document.getElementById('blog-empty');

  if (!grid || !searchInput) return;

  var cards = Array.prototype.slice.call(grid.querySelectorAll('.blog-card'));
  var total = cards.length;

  function update() {
    var q = searchInput.value.trim().toLowerCase();
    var visible = 0;

    cards.forEach(function (card) {
      var cat = card.getAttribute('data-category') || '';
      var title = (card.getAttribute('data-title') || '').toLowerCase();
      var summary = (card.getAttribute('data-summary') || '').toLowerCase();

      var matchesQuery = !q || title.indexOf(q) !== -1 || summary.indexOf(q) !== -1 || cat.toLowerCase().indexOf(q) !== -1;

      card.hidden = !matchesQuery;
      card.style.display = matchesQuery ? '' : 'none';
      if (matchesQuery) visible += 1;
    });

    if (countEl) {
      if (!q) {
        countEl.textContent = total + (total === 1 ? ' article' : ' articles');
      } else {
        countEl.textContent = 'Showing ' + visible + ' of ' + total;
      }
    }

    if (emptyEl) {
      emptyEl.hidden = visible > 0;
      emptyEl.style.display = visible > 0 ? 'none' : '';
    }
  }

  searchInput.addEventListener('input', update);
})();
