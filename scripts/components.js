/* Calculatorship Design System — Accessible Component Behaviors */
(function () {
  // 1. Input + Slider sync
  document.querySelectorAll('[data-cs-combo]').forEach(function (combo) {
    var num = combo.querySelector('input[type="number"]');
    var range = combo.querySelector('input[type="range"]');
    if (!num || !range) return;
    num.addEventListener('input', function () { range.value = num.value; });
    range.addEventListener('input', function () { num.value = range.value; });
  });

  // 2. Tabs
  document.querySelectorAll('[data-cs-tabs]').forEach(function (root) {
    var tabs = root.querySelectorAll('[role="tab"]');
    var panels = root.querySelectorAll('[role="tabpanel"]');
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        var target = tab.getAttribute('aria-controls');
        tabs.forEach(function (t) { t.setAttribute('aria-selected', String(t === tab)); });
        panels.forEach(function (p) { p.hidden = (p.id !== target); });
      });
    });
  });

  // 3. Accordion (FAQ)
  document.querySelectorAll('[data-cs-accordion-trigger]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var expanded = btn.getAttribute('aria-expanded') === 'true';
      var panel = document.getElementById(btn.getAttribute('aria-controls'));
      btn.setAttribute('aria-expanded', String(!expanded));
      if (panel) panel.hidden = expanded;
    });
  });

  // 4. Mobile Drawer with Keyboard Focus Trap
  var openBtn = document.querySelector('[data-cs-drawer-open]');
  var drawer = document.querySelector('[data-cs-drawer]');
  var closeBtn = document.querySelector('[data-cs-drawer-close]');
  if (openBtn && drawer && closeBtn) {
    var getFocusable = function () {
      return drawer.querySelectorAll('a, button, [tabindex]:not([tabindex="-1"])');
    };
    var closeDrawer = function () {
      drawer.hidden = true;
      openBtn.setAttribute('aria-expanded', 'false');
      openBtn.focus();
    };
    openBtn.addEventListener('click', function () {
      drawer.hidden = false;
      openBtn.setAttribute('aria-expanded', 'true');
      closeBtn.focus();
    });
    closeBtn.addEventListener('click', closeDrawer);
    drawer.addEventListener('click', function (e) {
      if (e.target === drawer) closeDrawer();
    });
    drawer.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { closeDrawer(); return; }
      if (e.key !== 'Tab') return;
      var items = getFocusable();
      if (!items.length) return;
      var first = items[0], last = items[items.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault(); last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault(); first.focus();
      }
    });
  }

  // 5. Cookie Consent & Gated AdSense Loading
  function loadAdSense() {
    if (document.querySelector('script[data-cs-adsense]')) return;
    var s = document.createElement('script');
    s.async = true;
    s.crossOrigin = 'anonymous';
    s.dataset.csAdsense = '1';
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798';
    document.head.appendChild(s);
  }

  var consent = localStorage.getItem('cs_consent');
  if (consent === 'accepted') {
    loadAdSense();
  } else if (!consent) {
    var banner = document.createElement('div');
    banner.className = 'cs-consent';
    banner.setAttribute('role', 'dialog');
    banner.setAttribute('aria-label', 'Cookie Consent');
    banner.innerHTML =
      '<p class="cs-consent__text">We use cookies for analytics and Google AdSense. See our <a href="/privacy">Privacy</a> and <a href="/cookies">Cookie Policy</a>.</p>' +
      '<div class="cs-consent__actions">' +
      '<button type="button" class="cs-btn cs-btn--secondary" data-cs-decline>Decline</button>' +
      '<button type="button" class="cs-btn cs-btn--primary" data-cs-accept>Accept</button>' +
      '</div>';
    document.body.appendChild(banner);
    banner.querySelector('[data-cs-accept]').addEventListener('click', function () {
      localStorage.setItem('cs_consent', 'accepted');
      banner.hidden = true;
      loadAdSense();
    });
    banner.querySelector('[data-cs-decline]').addEventListener('click', function () {
      localStorage.setItem('cs_consent', 'declined');
      banner.hidden = true;
    });
  }
})();
