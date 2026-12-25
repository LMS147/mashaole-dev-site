(function () {
  'use strict';

  const $  = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

  /* ---------------- Mobile navigation ---------------- */
  const nav       = $('header nav');
  const hamburger = $('#hamburger');
  const navLinks  = $('#navLinks');
  const closeBtn  = $('#drawerClose');
  const overlay   = $('#navOverlay');

  if (!nav || !hamburger || !navLinks) return;

  function openMenu() {
    navLinks.classList.add('active');
    hamburger.setAttribute('aria-expanded', 'true');
    document.body.classList.add('nav-open');
    if (overlay) {
      overlay.hidden = false;
      requestAnimationFrame(() => overlay.classList.add('show'));
    }
    // move focus to the drawer's close button for keyboard users
    const first = closeBtn || navLinks.querySelector('a');
    if (first) first.focus({ preventScroll: true });
  }

  function closeMenu(returnFocus) {
    navLinks.classList.remove('active');
    hamburger.setAttribute('aria-expanded', 'false');
    document.body.classList.remove('nav-open');
    if (overlay) {
      overlay.classList.remove('show');
      setTimeout(() => { overlay.hidden = true; }, 350);
    }
    if (returnFocus) hamburger.focus({ preventScroll: true });
  }

  const isOpen = () => navLinks.classList.contains('active');

  hamburger.addEventListener('click', () => (isOpen() ? closeMenu(true) : openMenu()));
  if (closeBtn) closeBtn.addEventListener('click', () => closeMenu(true));
  if (overlay) overlay.addEventListener('click', () => closeMenu(false));
  $$('.nav-links a').forEach(a => a.addEventListener('click', () => closeMenu(false)));

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && isOpen()) closeMenu(true);
    // simple focus trap while the drawer is open
    if (e.key === 'Tab' && isOpen()) {
      const items = $$('#navLinks a, #navLinks button');
      const first = items[0], last = items[items.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  // Close the drawer if the viewport grows past the mobile breakpoint
  window.matchMedia('(min-width: 861px)').addEventListener('change', e => {
    if (e.matches && isOpen()) closeMenu(false);
  });

})();
