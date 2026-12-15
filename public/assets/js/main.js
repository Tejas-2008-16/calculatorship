/* main.js — Accessible navigation, sticky header shadow, scroll reveal & count-up helper */
document.documentElement.classList.add('js');

document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.getElementById('nav-toggle');
  var nav = document.getElementById('nav-wrap');
  if (toggle && nav) {
    function closeMenu() {
      toggle.setAttribute('aria-expanded', 'false');
      nav.classList.remove('is-open');
      document.body.classList.remove('nav-open');
    }
    toggle.addEventListener('click', function () {
      var expanded = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!expanded));
      nav.classList.toggle('is-open', !expanded);
      document.body.classList.toggle('nav-open', !expanded);
      if (!expanded) {
        var firstLink = nav.querySelector('a');
        if (firstLink) firstLink.focus();
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) {
        closeMenu();
        toggle.focus();
      }
    });
    var links = nav.querySelectorAll('a');
    var currentPath = window.location.pathname.replace(/\/$/, '') || '/';
    for (var i = 0; i < links.length; i++) {
      links[i].addEventListener('click', closeMenu);
      var href = links[i].getAttribute('href');
      if (href && (href === currentPath || (href === '/' && currentPath === '/index.html'))) {
        links[i].setAttribute('aria-current', 'page');
      }
    }
  }

  var header = document.querySelector('.site-header');
  if (header) {
    window.addEventListener('scroll', function () {
      header.classList.toggle('is-scrolled', window.scrollY > 8);
    }, { passive: true });
  }

  var reveals = document.querySelectorAll('.reveal');
  if (reveals.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      for (var j = 0; j < entries.length; j++) {
        if (entries[j].isIntersecting) {
          entries[j].target.classList.add('is-visible');
          io.unobserve(entries[j].target);
        }
      }
    }, { threshold: 0.15 });
    for (var k = 0; k < reveals.length; k++) io.observe(reveals[k]);
  } else {
    for (var m = 0; m < reveals.length; m++) reveals[m].classList.add('is-visible');
  }

  /* Calculators hub category filter (progressive enhancement) */
  var filterBtns = document.querySelectorAll('.hub-filter-btn');
  var hubCards = document.querySelectorAll('.hub-card[data-category]');
  if (filterBtns.length && hubCards.length) {
    for (var f = 0; f < filterBtns.length; f++) {
      filterBtns[f].addEventListener('click', function () {
        var cat = this.getAttribute('data-filter');
        for (var b = 0; b < filterBtns.length; b++) {
          var isActive = filterBtns[b] === this;
          filterBtns[b].classList.toggle('is-active', isActive);
          filterBtns[b].setAttribute('aria-pressed', String(isActive));
        }
        for (var c = 0; c < hubCards.length; c++) {
          var match = cat === 'all' || hubCards[c].getAttribute('data-category') === cat;
          hubCards[c].hidden = !match;
        }
      });
    }
  }
});

window.CalculatorshipMotion = {
  countUp: function (el, target, fmt) {
    if (!el || !Number.isFinite(target)) return;
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      el.textContent = fmt(target);
      return;
    }
    var start = performance.now();
    var duration = 350;
    function step(now) {
      var t = Math.min(1, (now - start) / duration);
      var eased = 1 - Math.pow(1 - t, 3);
      el.textContent = fmt(target * eased);
      if (t < 1) requestAnimationFrame(step);
      else el.textContent = fmt(target);
    }
    requestAnimationFrame(step);
  }
};


document.addEventListener('DOMContentLoaded', function () {
  var copyEmailBtn = document.getElementById('doc-copy-email');
  if (copyEmailBtn && navigator.clipboard) {
    copyEmailBtn.addEventListener('click', function () {
      var email = copyEmailBtn.getAttribute('data-email') || '';
      if (!email) return;
      navigator.clipboard.writeText(email).then(function () {
        copyEmailBtn.textContent = 'Copied';
        setTimeout(function () { copyEmailBtn.textContent = 'Copy email'; }, 2000);
      });
    });
  }
});

document.addEventListener('DOMContentLoaded', function () {
  var strip = document.querySelector('.calc-strip');
  var activeChip = strip ? strip.querySelector('.calc-strip-link.is-active') : null;
  if (strip && activeChip) {
    var left = activeChip.offsetLeft - (strip.clientWidth / 2) + (activeChip.offsetWidth / 2);
    strip.scrollLeft = Math.max(0, left);
  }
});

/* Hide empty category headings on calculators hub when filtering */
document.addEventListener('click', function (e) {
  var btn = e.target.closest('.hub-filter-btn');
  if (!btn) return;
  var filter = btn.getAttribute('data-filter');
  var headings = document.querySelectorAll('main h2');
  Array.prototype.forEach.call(headings, function (h2) {
    var next = h2.nextElementSibling;
    if (!next || !next.classList.contains('grid')) return;
    if (filter === 'all') {
      h2.style.display = '';
      next.style.display = '';
      return;
    }
    var hasVisible = next.querySelector('.hub-card[data-category="' + filter + '"]');
    h2.style.display = hasVisible ? '' : 'none';
    next.style.display = hasVisible ? '' : 'none';
  });
});
