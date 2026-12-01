(function () {
  'use strict';

  // 1. Mobile navigation toggle
  var toggle = document.getElementById('nav-toggle');
  var navWrap = document.getElementById('nav-wrap');
  if (toggle && navWrap) {
    toggle.addEventListener('click', function () {
      var open = navWrap.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // 2. Header Search Panel
  var searchBtn = document.getElementById('search-toggle');
  var searchPanel = document.getElementById('search-panel');
  var searchInput = document.getElementById('site-search-input');
  var searchResults = document.getElementById('site-search-results');
  var searchIndex = null;

  if (searchBtn && searchPanel) {
    searchBtn.addEventListener('click', function () {
      var isHidden = searchPanel.hasAttribute('hidden');
      if (isHidden) {
        searchPanel.removeAttribute('hidden');
        if (searchInput) searchInput.focus();
        if (!searchIndex) {
          fetch('/search-index.json')
            .then(function (r) { return r.json(); })
            .then(function (data) { searchIndex = data; })
            .catch(function () { searchIndex = []; });
        }
      } else {
        searchPanel.setAttribute('hidden', '');
      }
    });
  }

  if (searchInput && searchResults) {
    searchInput.addEventListener('input', function () {
      var q = searchInput.value.trim().toLowerCase();
      searchResults.innerHTML = '';
      if (!q || !searchIndex) return;
      var matches = searchIndex.filter(function (item) {
        return (item.title && item.title.toLowerCase().indexOf(q) !== -1) ||
               (item.category && item.category.toLowerCase().indexOf(q) !== -1);
      }).slice(0, 8);
      matches.forEach(function (m) {
        var a = document.createElement('a');
        a.className = 'search-result-item';
        a.href = m.url;
        var st = document.createElement('strong');
        st.textContent = m.title;
        var sp = document.createElement('span');
        sp.textContent = m.category || 'Guide';
        a.appendChild(st);
        a.appendChild(sp);
        searchResults.appendChild(a);
      });
    });
  }

  // 3. Google Consent Mode v2 Banner
  var banner = document.getElementById('consent-banner');
  var acceptBtn = document.getElementById('consent-accept');
  var declineBtn = document.getElementById('consent-decline');
  var storedConsent = null;
  try { storedConsent = localStorage.getItem('calc_consent'); } catch (e) {}

  if (banner && !storedConsent) {
    banner.removeAttribute('hidden');
  }

  function setConsent(granted) {
    try { localStorage.setItem('calc_consent', granted ? 'granted' : 'denied'); } catch (e) {}
    if (typeof window.gtag === 'function') {
      window.gtag('consent', 'update', {
        ad_storage: granted ? 'granted' : 'denied',
        ad_user_data: granted ? 'granted' : 'denied',
        ad_personalization: granted ? 'granted' : 'denied',
        analytics_storage: granted ? 'granted' : 'denied'
      });
    }
    if (banner) banner.setAttribute('hidden', '');
  }

  if (acceptBtn) acceptBtn.addEventListener('click', function () { setConsent(true); });
  if (declineBtn) declineBtn.addEventListener('click', function () { setConsent(false); });

  // 4. Blog category filter chips
  var filterBar = document.getElementById('blog-filter-bar') || document.querySelector('.filter-bar');
  if (filterBar) {
    var chips = filterBar.querySelectorAll('.filter-chip, .filter-btn');
    var cards = document.querySelectorAll('[data-blog-cat]');
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var cat = chip.getAttribute('data-cat');
        chips.forEach(function (c) {
          c.classList.remove('active');
          c.setAttribute('aria-pressed', 'false');
        });
        chip.classList.add('active');
        chip.setAttribute('aria-pressed', 'true');
        cards.forEach(function (card) {
          if (cat === 'all' || card.getAttribute('data-blog-cat') === cat) {
            card.style.display = '';
          } else {
            card.style.display = 'none';
          }
        });
      });
    });
  }
})();

/* === Calculatorship v3 UI Controller (Dark Mode, Mega Menu, Search, Drawer, Motion) === */
(function () {
  // 1. Dark Mode Toggle
  var themeBtn = document.getElementById('theme-toggle');
  if (themeBtn) {
    var syncThemeAria = function () {
      var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      themeBtn.setAttribute('aria-pressed', isDark ? 'true' : 'false');
    };
    syncThemeAria();
    themeBtn.addEventListener('click', function () {
      var cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
      var next = cur === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('cs-theme', next); } catch (e) {}
      syncThemeAria();
    });
  }

  // 2. Mega Menu
  var megaTriggers = document.querySelectorAll('.nav-trigger');
  var closeAllMegas = function () {
    megaTriggers.forEach(function (btn) {
      btn.setAttribute('aria-expanded', 'false');
      var id = btn.getAttribute('aria-controls');
      var panel = id && document.getElementById(id);
      if (panel) panel.hidden = true;
    });
  };
  megaTriggers.forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var expanded = btn.getAttribute('aria-expanded') === 'true';
      closeAllMegas();
      if (!expanded) {
        btn.setAttribute('aria-expanded', 'true');
        var panel = document.getElementById(btn.getAttribute('aria-controls'));
        if (panel) panel.hidden = false;
      }
    });
  });
  document.addEventListener('click', closeAllMegas);

  // 3. Search Modal (/ or Ctrl+K)
  var searchModal = document.getElementById('search-modal');
  var searchInput = document.getElementById('search-input');
  var searchResults = document.getElementById('search-results');
  var searchOpenBtn = document.getElementById('search-open-btn');
  var searchCloseBtn = document.getElementById('search-close-btn');
  var searchBackdrop = document.getElementById('search-backdrop');
  var searchIndex = null;

  var renderResults = function (q) {
    if (!searchResults || !searchIndex) return;
    var term = (q || '').trim().toLowerCase();
    var matches = term
      ? searchIndex.filter(function (item) {
          return (
            item.title.toLowerCase().indexOf(term) !== -1 ||
            item.category.toLowerCase().indexOf(term) !== -1 ||
            item.description.toLowerCase().indexOf(term) !== -1
          );
        })
      : searchIndex.slice(0, 8);
    matches = matches.slice(0, 10);
    if (matches.length === 0) {
      searchResults.innerHTML = '<p class="search-empty">No matching calculators or guides found.</p>';
      return;
    }
    searchResults.innerHTML = matches
      .map(function (m) {
        return (
          '<a class="search-hit" href="' + m.slug + '" role="option">' +
          '<span class="search-hit-cat">' + m.category + '</span>' +
          '<span class="search-hit-title">' + m.title + '</span>' +
          '</a>'
        );
      })
      .join('');
  };

  var openSearch = function () {
    if (!searchModal) return;
    searchModal.hidden = false;
    if (searchInput) {
      searchInput.value = '';
      searchInput.focus();
    }
    if (!searchIndex) {
      fetch('/search-index.json')
        .then(function (r) { return r.json(); })
        .then(function (data) { searchIndex = data; renderResults(''); })
        .catch(function () {});
    } else {
      renderResults('');
    }
  };
  var closeSearch = function () {
    if (searchModal) searchModal.hidden = true;
  };
  if (searchOpenBtn) searchOpenBtn.addEventListener('click', openSearch);
  if (searchCloseBtn) searchCloseBtn.addEventListener('click', closeSearch);
  if (searchBackdrop) searchBackdrop.addEventListener('click', closeSearch);
  if (searchInput) {
    searchInput.addEventListener('input', function () { renderResults(searchInput.value); });
  }

  // 4. Mobile Drawer with Focus Trap & Escape
  var drawer = document.getElementById('mobile-drawer');
  var drawerOpen = document.getElementById('mobile-menu-open');
  var drawerClose = document.getElementById('mobile-menu-close');
  var drawerBackdrop = document.getElementById('drawer-backdrop');
  var closeDrawer = function () {
    if (!drawer) return;
    drawer.hidden = true;
    if (drawerOpen) {
      drawerOpen.setAttribute('aria-expanded', 'false');
      drawerOpen.focus();
    }
  };
  if (drawerOpen && drawer) {
    drawerOpen.addEventListener('click', function () {
      drawer.hidden = false;
      drawerOpen.setAttribute('aria-expanded', 'true');
      if (drawerClose) drawerClose.focus();
    });
  }
  if (drawerClose) drawerClose.addEventListener('click', closeDrawer);
  if (drawerBackdrop) drawerBackdrop.addEventListener('click', closeDrawer);

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      closeAllMegas();
      closeSearch();
      closeDrawer();
    }
    if ((e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k')) {
      e.preventDefault();
      openSearch();
    }
  });

  // 5. Subtle Section Reveals (respects prefers-reduced-motion)
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduced && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08 });
    document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('is-visible'); });
  }
})();

/* === Phase 3: Calculator URL/localStorage/Actions & Article Progress === */
(function () {
  // Reading progress bar on articles
  if (document.querySelector('article')) {
    var bar = document.createElement('div');
    bar.className = 'read-progress';
    bar.setAttribute('aria-hidden', 'true');
    document.body.appendChild(bar);
    window.addEventListener('scroll', function () {
      var h = document.documentElement;
      var pct = (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) * 100;
      bar.style.width = Math.min(100, Math.max(0, pct)) + '%';
    }, { passive: true });
  }

  // Shareable URLs + localStorage persistence for calculator inputs
  var inputs = Array.from(document.querySelectorAll('main input[id], main select[id]')).filter(function (el) {
    return el.type !== 'hidden' && el.type !== 'search';
  });
  if (inputs.length > 0) {
    var pageKey = 'cs_calc_' + location.pathname;
    var params = new URLSearchParams(location.search);
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(pageKey) || '{}'); } catch (e) {}

    inputs.forEach(function (el) {
      if (el.type === 'number') el.setAttribute('inputmode', 'decimal');
      var qVal = params.get(el.id);
      if (qVal !== null) {
        el.value = qVal;
        el.dispatchEvent(new Event('input', { bubbles: true }));
        el.dispatchEvent(new Event('change', { bubbles: true }));
      } else if (saved[el.id] !== undefined) {
        el.value = saved[el.id];
        el.dispatchEvent(new Event('input', { bubbles: true }));
        el.dispatchEvent(new Event('change', { bubbles: true }));
      }
      el.addEventListener('change', function () {
        try {
          var cur = JSON.parse(localStorage.getItem(pageKey) || '{}');
          cur[el.id] = el.value;
          localStorage.setItem(pageKey, JSON.stringify(cur));
        } catch (e) {}
      });
    });

    // Add Copy Link / Print toolbar to first calculator result card if not present
    var resCard = document.querySelector('.result-card, .calc-output, .v3-sip-bench');
    if (resCard && !resCard.querySelector('.v3-calc-actions')) {
      var barEl = document.createElement('div');
      barEl.className = 'v3-calc-actions';
      barEl.innerHTML = '<button type="button" data-action="copy-link">Copy Share Link</button><button type="button" data-action="print">Print</button>';
      barEl.addEventListener('click', function (e) {
        var act = e.target && e.target.getAttribute('data-action');
        if (act === 'print') window.print();
        if (act === 'copy-link') {
          var p = new URLSearchParams();
          inputs.forEach(function (el) { p.set(el.id, el.value); });
          var url = location.origin + location.pathname + '?' + p.toString();
          if (navigator.clipboard) navigator.clipboard.writeText(url);
          e.target.textContent = 'Copied!';
          setTimeout(function () { e.target.textContent = 'Copy Share Link'; }, 1500);
        }
      });
      resCard.appendChild(barEl);
    }
  }
})();
