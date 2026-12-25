(function () {
  'use strict';

  const $  = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------- Auto-updating footer year ---------------- */
  const yearEl = $('#autoYear');
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  /* ---------------- Reveal on scroll ---------------- */
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver((entries, obs) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          obs.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });
    reveals.forEach(r => io.observe(r));
  } else {
    reveals.forEach(r => r.classList.add('visible'));
  }

  /* ---------------- Animated stat counters ---------------- */
  const stats = $$('.stat-num[data-count]');
  if ('IntersectionObserver' in window && !reduceMotion && stats.length) {
    const so = new IntersectionObserver((entries, obs) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const el     = entry.target;
        const target = parseInt(el.dataset.count, 10);
        const suffix = el.dataset.suffix || '';
        const start  = performance.now();
        const dur    = 1100;

        (function step(now) {
          const p = Math.min((now - start) / dur, 1);
          const eased = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(target * eased) + suffix;
          if (p < 1) requestAnimationFrame(step);
        })(start);

        obs.unobserve(el);
      });
    }, { threshold: 0.5 });
    stats.forEach(s => so.observe(s));
  }

  /* ---------------- Custom cursor (fine pointers only) ---------------- */
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const dot  = $('#cursor');
  const ring = $('#cursorRing');
  if (finePointer && !reduceMotion && dot && ring) {
    let mx = window.innerWidth / 2, my = window.innerHeight / 2;
    let rx = mx, ry = my;
    let visible = false;

    document.addEventListener('mousemove', e => {
      mx = e.clientX; my = e.clientY;
      dot.style.transform = `translate(${mx - 3}px, ${my - 3}px)`;
      if (!visible) { visible = true; dot.style.opacity = '1'; ring.style.opacity = '.3'; }
    }, { passive: true });

    document.addEventListener('mouseleave', () => {
      dot.style.opacity = '0'; ring.style.opacity = '0'; visible = false;
    });

    (function loop() {
      rx += (mx - rx) * 0.14;
      ry += (my - ry) * 0.14;
      ring.style.transform = `translate(${rx - 18}px, ${ry - 18}px)`;
      requestAnimationFrame(loop);
    })();

    // Grow on interactive elements — delegated so it survives DOM changes
    document.addEventListener('mouseover', e => {
      if (e.target.closest('a, button, .skill-card, .stat-item, .project-card')) {
        dot.classList.add('is-hover'); ring.classList.add('is-hover');
      }
    });
    document.addEventListener('mouseout', e => {
      if (e.target.closest('a, button, .skill-card, .stat-item, .project-card')) {
        dot.classList.remove('is-hover'); ring.classList.remove('is-hover');
      }
    });
  }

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
