'use strict';

(function () {
  var searchInput = document.getElementById('blog-search');
  var filterGroup = document.getElementById('blog-filters');
  var grid = document.getElementById('blog-grid');
  var countEl = document.getElementById('blog-count');
  var emptyEl = document.getElementById('blog-empty');

  if (!grid || !searchInput || !filterGroup) return;

  var cards = Array.prototype.slice.call(grid.querySelectorAll('.blog-card'));
  var total = cards.length;
  var activeCategory = 'all';

  function update() {
    var q = searchInput.value.trim().toLowerCase();
    var visible = 0;

    cards.forEach(function (card) {
      var cat = card.getAttribute('data-category') || '';
      var title = (card.getAttribute('data-title') || '').toLowerCase();
      var summary = (card.getAttribute('data-summary') || '').toLowerCase();

      var matchesCat = activeCategory === 'all' || cat === activeCategory;
      var matchesQuery = !q || title.indexOf(q) !== -1 || summary.indexOf(q) !== -1 || cat.toLowerCase().indexOf(q) !== -1;

      var show = matchesCat && matchesQuery;
      card.hidden = !show;
      if (show) visible += 1;
    });

    if (countEl) {
      if (activeCategory === 'all' && !q) {
        countEl.textContent = total + (total === 1 ? ' article' : ' articles');
      } else {
        countEl.textContent = 'Showing ' + visible + ' of ' + total;
      }
    }

    if (emptyEl) {
      emptyEl.hidden = visible > 0;
    }
  }

  searchInput.addEventListener('input', update);

  filterGroup.addEventListener('click', function (e) {
    var btn = e.target.closest('.hub-filter-btn');
    if (!btn) return;
    activeCategory = btn.getAttribute('data-filter') || 'all';

    var buttons = filterGroup.querySelectorAll('.hub-filter-btn');
    Array.prototype.forEach.call(buttons, function (b) {
      var isCurrent = b === btn;
      b.classList.toggle('is-active', isCurrent);
      b.setAttribute('aria-pressed', isCurrent ? 'true' : 'false');
    });

    update();
  });
})();
