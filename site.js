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
