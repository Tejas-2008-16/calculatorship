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
  document.querySelectorAll('#cookie-banner').forEach(function (el) { el.remove(); });
  var allBanners = document.querySelectorAll('#consent-banner');
  for (var bi = 1; bi < allBanners.length; bi++) { allBanners[bi].remove(); }
  var banner = allBanners[0] || null;
  if (!banner) {
    banner = document.createElement('div');
    banner.id = 'consent-banner';
    banner.className = 'consent-banner';
    banner.hidden = true;
    document.body.appendChild(banner);
  }
  var acceptBtn = document.getElementById('consent-accept');
  var declineBtn = document.getElementById('consent-decline');
  var storedConsent = null;
  try { storedConsent = localStorage.getItem('calc_consent'); } catch (e) {}

    // Phase 4: Enhance consent-banner into compact dialog with Customize preferences
  if (banner && !banner.querySelector('.v3-consent-head')) {
    banner.innerHTML =
      '<div class="v3-consent-head">Cookie &amp; Privacy Preferences</div>' +
      '<p class="v3-consent-body">We use necessary cookies for core site functionality, and optional cookies for analytics and advertising. Read our <a href="/privacy">Privacy Policy</a> and <a href="/cookies">Cookie Policy</a>.</p>' +
      '<div class="v3-consent-prefs" id="v3-consent-prefs">' +
        '<div class="v3-pref-row"><span><strong>Necessary</strong> (Core site &amp; consent state)</span><span>Always active</span></div>' +
        '<label class="v3-pref-row"><input type="checkbox" id="v3-pref-opt"> <span><strong>Analytics &amp; Advertising</strong> (Optional)</span></label>' +
      '</div>' +
      '<div class="consent-actions">' +
        '<button type="button" id="consent-customize">Customize</button>' +
        '<button type="button" id="consent-decline" class="btn btn-secondary btn-sm">Reject optional</button>' +
        '<button type="button" id="consent-accept" class="btn btn-primary btn-sm">Accept all</button>' +
      '</div>';
    acceptBtn = document.getElementById('consent-accept');
    declineBtn = document.getElementById('consent-decline');
    var custBtn = document.getElementById('consent-customize');
    var prefsBox = document.getElementById('v3-consent-prefs');
    var optCheck = document.getElementById('v3-pref-opt');
    if (custBtn && prefsBox) {
      custBtn.addEventListener('click', function () {
        var open = prefsBox.classList.toggle('is-open');
        if (open && acceptBtn) {
          acceptBtn.textContent = 'Save preferences';
          acceptBtn.onclick = function () { setConsent(!!(optCheck && optCheck.checked)); };
        }
      });
    }
  }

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


// Phase 8: Support ?calc=sip|lumpsum|emi|fd|tax deep-linking on homepage
(function () {
  var params = new URLSearchParams(window.location.search);
  var c = params.get('calc');
  if (c) {
    var btn = document.querySelector('#home-calc-widget .calc-tab[data-tab="' + c + '"]');
    if (btn) btn.click();
  }
})();
