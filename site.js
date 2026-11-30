/* Calculatorship site.js — menu, consent banner, blog filter */
(function () {
  // 1. Mobile navigation toggle (links stay visible if JS is off)
  var nav = document.getElementById('site-nav');
  var btn = document.getElementById('nav-toggle');
  if (nav && btn) {
    nav.classList.add('is-collapsed');
    btn.setAttribute('aria-expanded', 'false');
    btn.addEventListener('click', function () {
      var collapsed = nav.classList.toggle('is-collapsed');
      btn.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
    });
  }

  // 2. Google Consent Mode v2 banner
  var CONSENT_KEY = 'calc_consent_v2';
  function applyConsent(granted) {
    if (typeof gtag === 'function') {
      var val = granted ? 'granted' : 'denied';
      gtag('consent', 'update', {
        ad_storage: val,
        ad_user_data: val,
        ad_personalization: val,
        analytics_storage: val
      });
    }
  }
  var saved = null;
  try { saved = localStorage.getItem(CONSENT_KEY); } catch (e) {}
  if (saved === 'granted') {
    applyConsent(true);
  } else if (!saved) {
    var banner = document.createElement('div');
    banner.className = 'consent-banner';
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-label', 'Cookie consent');
    banner.innerHTML =
      '<span>We use cookies for analytics and ads. You can accept or decline.</span>' +
      '<div class="consent-actions">' +
      '<button type="button" class="btn btn-secondary" id="consent-decline">Decline</button>' +
      '<button type="button" class="btn" id="consent-accept">Accept</button>' +
      '</div>';
    document.body.appendChild(banner);
    document.getElementById('consent-accept').addEventListener('click', function () {
      try { localStorage.setItem(CONSENT_KEY, 'granted'); } catch (e) {}
      applyConsent(true);
      banner.remove();
    });
    document.getElementById('consent-decline').addEventListener('click', function () {
      try { localStorage.setItem(CONSENT_KEY, 'denied'); } catch (e) {}
      applyConsent(false);
      banner.remove();
    });
  }

  // 3. Blog category filter
  var filterBtns = document.querySelectorAll('.filter-btn[data-cat]');
  var blogCards = document.querySelectorAll('.blog-card[data-cat]');
  if (filterBtns.length && blogCards.length) {
    filterBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        var cat = b.getAttribute('data-cat');
        filterBtns.forEach(function (x) { x.classList.remove('active'); });
        b.classList.add('active');
        blogCards.forEach(function (card) {
          card.style.display = (cat === 'all' || card.getAttribute('data-cat') === cat) ? '' : 'none';
        });
      });
    });
  }
})();
