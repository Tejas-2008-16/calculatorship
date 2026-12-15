/* Lightweight site interactions: nav drawer, scroll progress, back-to-top, slider fill */

const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function initNav() {
  const toggle = document.getElementById('nav-toggle');
  const navWrap = document.getElementById('nav-wrap');
  if (!toggle || !navWrap) return;

  const setOpen = (open) => {
    navWrap.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', String(open));
  };

  toggle.addEventListener('click', () => {
    const isOpen = toggle.getAttribute('aria-expanded') === 'true';
    setOpen(!isOpen);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      setOpen(false);
      toggle.focus();
    }
  });
}

function initScrollUI() {
  const progress = document.getElementById('reading-progress');
  const backToTop = document.getElementById('back-to-top');
  let ticking = false;

  const update = () => {
    ticking = false;
    const doc = document.documentElement;
    const maxScroll = doc.scrollHeight - window.innerHeight;
    if (progress && maxScroll > 0) {
      const pct = Math.min(100, Math.max(0, (window.scrollY / maxScroll) * 100));
      progress.style.width = `${pct.toFixed(2)}%`;
    }
    if (backToTop) {
      backToTop.hidden = window.scrollY < 320;
    }
  };

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(update);
    }
  }, { passive: true });

  if (backToTop) {
    backToTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: reducedMotion ? 'auto' : 'smooth' });
    });
  }

  update();
}

function updateSliderFill(el) {
  const min = parseFloat(el.min) || 0;
  const max = parseFloat(el.max) || 100;
  const val = parseFloat(el.value) || 0;
  const pct = max > min ? ((val - min) / (max - min)) * 100 : 0;
  el.style.setProperty('--fill', `${pct}%`);
}

function initSliders() {
  document.querySelectorAll('input[type="range"]').forEach(updateSliderFill);
  document.addEventListener('input', (e) => {
    if (e.target instanceof HTMLInputElement && e.target.type === 'range') {
      updateSliderFill(e.target);
    }
  });
}

initNav();
initScrollUI();
initSliders();

/* Scroll active calculator strip link into view on load */
document.addEventListener('DOMContentLoaded', function () {
  var activeStripLink = document.querySelector('.calc-strip-link.is-active');
  if (activeStripLink && typeof activeStripLink.scrollIntoView === 'function') {
    activeStripLink.scrollIntoView({ inline: 'center', block: 'nearest' });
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
