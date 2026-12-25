(function () {
  'use strict';

  const $  = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

  /* ---------------- Auto-updating footer year ---------------- */
  const yearEl = $('#autoYear');
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  /* ---------------- Cloudflare email-obfuscation fallback ----------------
     Cloudflare's Scrape Shield rewrites mailto links into
     `[email protected]` + a decoder script at /cdn-cgi/. If that script is
     blocked (ad-blocker, strict CSP, offline copy) the placeholder text is
     left on screen. This decodes it ourselves so the address always shows. */
  function cfDecode(hex) {
    const key = parseInt(hex.substr(0, 2), 16);
    let out = '';
    for (let i = 2; i < hex.length; i += 2) {
      out += String.fromCharCode(parseInt(hex.substr(i, 2), 16) ^ key);
    }
    try { return decodeURIComponent(escape(out)); } catch (e) { return out; }
  }

  function fixObfuscatedEmails() {
    $$('.__cf_email__[data-cfemail]').forEach(el => {
      const addr = cfDecode(el.dataset.cfemail);
      if (!addr) return;
      el.textContent = addr;
      el.classList.remove('__cf_email__');
      const link = el.closest('a');
      if (link) link.href = 'mailto:' + addr;
    });

    $$('a[href*="/cdn-cgi/l/email-protection"]').forEach(a => {
      const hash = a.getAttribute('href').split('#')[1];
      if (!hash) return;
      const addr = cfDecode(hash);
      if (!addr) return;
      a.href = 'mailto:' + addr;
      const val = a.querySelector('.cl-value');
      if (val && /\[email\s*protected\]/i.test(val.textContent)) val.textContent = addr;
    });
  }
  fixObfuscatedEmails();
  window.addEventListener('load', () => setTimeout(fixObfuscatedEmails, 300));

  /* ---------------- Project filters (Projects page) ---------------- */
  const filterBtns = $$('.filter-btn');
  const projectsGrid = $('#projectsGrid');
  const filterStatus = $('#filterStatus');
  if (filterBtns.length && projectsGrid) {
    const cards = $$('.project-card', projectsGrid);
    filterBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
        const filter = btn.dataset.filter || 'all';
        let shown = 0;
        cards.forEach(card => {
          const cats = (card.dataset.categories || '').split(' ');
          const show = filter === 'all' || cats.includes(filter);
          card.hidden = !show;
          if (show) shown += 1;
        });
        if (filterStatus) {
          filterStatus.textContent = filter === 'all'
            ? `Showing all ${cards.length} projects.`
            : `Showing ${shown} of ${cards.length} projects.`;
        }
      });
    });
  }

  /* ---------------- Contact compose form (Contact page) ----------------
     This static site cannot send mail itself. The form opens the visitor's
     own email app with the message prefilled (mailto:) and says so plainly.
     Without JavaScript, the form's mailto action still works natively. */
  const contactForm = $('#contactForm');
  if (contactForm) {
    const formStatus = $('#formStatus');
    const formError  = $('#formError');
    contactForm.addEventListener('submit', e => {
      e.preventDefault();
      if (!contactForm.checkValidity()) {
        if (formError) {
          formError.textContent = 'Please complete the highlighted fields with a valid email address.';
          formError.hidden = false;
        }
        contactForm.reportValidity();
        return;
      }
      const data = new FormData(contactForm);
      const name    = String(data.get('name') || '').trim();
      const email   = String(data.get('email') || '').trim();
      const subject = String(data.get('subject') || '').trim();
      const message = String(data.get('message') || '').trim();
      const body = `${message}\n\n— ${name}\nReply to: ${email}`;
      const mailto = `mailto:mashaoleshaolin0@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      if (formError) formError.hidden = true;
      window.location.href = mailto;
      if (formStatus) {
        formStatus.textContent = 'Your email app should now open with your message addressed to mashaoleshaolin0@gmail.com. Nothing was sent through this website — press send in your email app to deliver it.';
        formStatus.hidden = false;
      }
    });
  }
})();
