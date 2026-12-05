/* Сладкарница „Принцес“ — small enhancements. The page works without this file. */
(() => {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const root = document.documentElement;

  /* ---- header: compact once the page moves; floating call button after the hero ---- */
  const header = $('.site-header');
  const hero = $('.hero');
  const fab = $('[data-fab]');
  const onScroll = () => {
    const y = window.scrollY;
    header.classList.toggle('is-stuck', y > 8);
    if (fab && hero) fab.classList.toggle('is-visible', y > hero.offsetTop + hero.offsetHeight - 200);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---- mobile menu ---- */
  const menuBtn = $('.menu-btn');
  const nav = $('#site-nav');
  const setMenu = (open) => {
    menuBtn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
  };
  menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menuBtn.focus(); }
  });
  // leaving the phone layout with the menu open must not leave the page locked
  window.matchMedia('(min-width: 1201px)').addEventListener('change', (e) => { if (e.matches) setMenu(false); });

  /* ---- current section in the menu ---- */
  const links = new Map($$('.site-nav ul a').map((a) => [a.getAttribute('href').slice(1), a]));
  if ('IntersectionObserver' in window) {
    // every section counts, so the hero and the reviews clear the highlight
    const spy = new IntersectionObserver((entries) => {
      entries.filter((e) => e.isIntersecting).forEach((e) => {
        links.forEach((l) => l.classList.remove('is-current'));
        const a = links.get(e.target.id);
        if (a) a.classList.add('is-current');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    $$('#main > section').forEach((s) => spy.observe(s));
  }

  /* ---- hero slideshow: the progress bar runs, and when it is full the next photo comes ---- */
  const show = $('[data-slideshow]');
  if (show) {
    const slides = $$('.slide', show);
    const dots = $$('[data-slide-to]', show);
    const caption = $('.hero__caption-text', show);
    const toggle = $('[data-slideshow-toggle]', show);
    let i = 0, paused = reduceMotion;
    const go = (n) => {
      slides[i].classList.remove('is-active');
      dots[i].classList.remove('is-active');
      dots[i].removeAttribute('aria-current');
      i = (n + slides.length) % slides.length;
      const s = slides[i];
      if (s.loading === 'lazy') s.loading = 'eager';
      void s.offsetWidth; // restart the slow zoom
      s.classList.add('is-active');
      dots[i].classList.add('is-active');
      dots[i].setAttribute('aria-current', 'true');
      caption.classList.add('is-swapping');
      setTimeout(() => { caption.textContent = s.dataset.caption; caption.classList.remove('is-swapping'); }, reduceMotion ? 0 : 300);
    };
    const setPaused = (p) => {
      paused = p;
      show.classList.toggle('is-paused', p);
      show.classList.toggle('is-playing', !p);
      toggle.setAttribute('aria-label', p ? 'Пусни смяната на снимките' : 'Спри смяната на снимките');
    };
    dots.forEach((d) => {
      d.addEventListener('animationend', () => { if (!paused && !reduceMotion && !document.hidden) go(i + 1); });
      d.addEventListener('click', () => go(+d.dataset.slideTo));
    });
    toggle.addEventListener('click', () => setPaused(!paused));
    window.addEventListener('load', () => slides.forEach((s) => { s.loading = 'eager'; }));
    setPaused(paused);
  }

  /* ---- rotating occasion word ---- */
  const words = $$('.rotator__word');
  if (words.length > 1 && !reduceMotion) {
    let w = 0;
    setInterval(() => {
      const cur = words[w];
      cur.classList.remove('is-active');
      cur.classList.add('is-leaving');
      setTimeout(() => cur.classList.remove('is-leaving'), 700);
      w = (w + 1) % words.length;
      words[w].classList.add('is-active');
    }, 2800);
  }

  /* ---- counters in the reviews ---- */
  const counters = $$('[data-count]');
  const runCounter = (el) => {
    const end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    const suffix = el.dataset.suffix || '', t0 = performance.now(), dur = 1600;
    const step = (t) => {
      const k = Math.min(1, (t - t0) / dur), v = end * (1 - Math.pow(1 - k, 3));
      el.textContent = v.toFixed(dec).replace('.', ',') + suffix;
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  /* ---- reveal on scroll, with a small stagger for siblings ---- */
  const reveals = $$('.reveal, .reveal-group, [data-count]');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.filter((e) => e.isIntersecting).forEach((e) => {
        const el = e.target;
        if (el.hasAttribute('data-count')) { runCounter(el); io.unobserve(el); return; }
        const sibs = [...el.parentElement.children].filter((c) => c.classList.contains('reveal'));
        const k = Math.max(0, sibs.indexOf(el));
        el.style.setProperty('--d', `${Math.min(k, 6) * 90}ms`);
        el.classList.add('is-in');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('is-in'));
  }

  /* ---- gallery: filter + show more ---- */
  const gallery = $('[data-gallery]');
  const items = $$('.gallery__item', gallery);
  const chips = $$('[data-filter]');
  const moreBtn = $('[data-gallery-more]');
  const status = $('[data-gallery-status]');
  const PAGE = 12;
  let filter = 'all', limit = PAGE;

  const matching = () => items.filter((it) => filter === 'all' || it.dataset.cat === filter);
  const render = (fromIndex = Infinity) => {
    const list = matching();
    items.forEach((it) => { it.hidden = true; it.classList.remove('is-new'); });
    list.forEach((it, n) => {
      if (n < limit) {
        it.hidden = false;
        if (n >= fromIndex && !reduceMotion) {
          it.style.setProperty('--n', String(n - fromIndex));
          void it.offsetWidth;
          it.classList.add('is-new');
        }
      }
    });
    moreBtn.parentElement.hidden = list.length <= limit;
    status.textContent = `Показани ${Math.min(limit, list.length)} от ${list.length} снимки.`;
  };
  const setFilter = (f) => {
    filter = f; limit = PAGE;
    chips.forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.filter === f)));
    render(0);
  };
  chips.forEach((c) => c.addEventListener('click', () => setFilter(c.dataset.filter)));
  moreBtn.addEventListener('click', () => {
    const before = limit;
    limit += PAGE;
    render(before);
    const firstNew = matching()[before];
    if (firstNew) $('.gallery__btn', firstNew).focus({ preventScroll: true });
  });
  $$('[data-filter-link]').forEach((a) => a.addEventListener('click', () => setFilter(a.dataset.filterLink)));
  render();

  /* ---- lightbox ---- */
  const dlg = $('[data-lightbox]');
  if (dlg && typeof dlg.showModal === 'function') {
    const fig = $('[data-lb-figure]', dlg);
    const img = $('[data-lb-img]', dlg);
    const cap = $('[data-lb-caption]', dlg);
    const cnt = $('[data-lb-count]', dlg);
    let list = [], idx = 0, opener = null;
    const showAt = (n) => {
      idx = (n + list.length) % list.length;
      const b = $('.gallery__btn', list[idx]);
      img.src = b.getAttribute('href');
      img.width = +b.dataset.w; img.height = +b.dataset.h;
      img.alt = b.dataset.caption;
      cap.textContent = b.dataset.caption;
      cnt.textContent = `${idx + 1} / ${list.length}`;
      fig.classList.remove('is-in'); void fig.offsetWidth; fig.classList.add('is-in');
    };
    gallery.addEventListener('click', (e) => {
      const b = e.target.closest('.gallery__btn');
      if (!b) return;
      e.preventDefault();
      list = matching();
      opener = b;
      showAt(list.indexOf(b.closest('.gallery__item')));
      dlg.showModal();
      root.classList.add('menu-open');
      $('[data-lb-close]', dlg).focus();
    });
    $('[data-lb-prev]', dlg).addEventListener('click', () => showAt(idx - 1));
    $('[data-lb-next]', dlg).addEventListener('click', () => showAt(idx + 1));
    $('[data-lb-close]', dlg).addEventListener('click', () => dlg.close());
    dlg.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') { e.preventDefault(); showAt(idx - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); showAt(idx + 1); }
    });
    dlg.addEventListener('click', (e) => { if (e.target === dlg || e.target.classList.contains('lightbox__inner')) dlg.close(); });
    dlg.addEventListener('close', () => { img.removeAttribute('src'); root.classList.remove('menu-open'); if (opener) opener.focus({ preventScroll: true }); });
    // swipe on touch screens
    let x0 = null;
    dlg.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    dlg.addEventListener('touchend', (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) showAt(idx + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }

  /* ---- today's opening hours ---- */
  const today = new Date().getDay();
  const row = $(`.hours tr[data-day="${today}"]`);
  if (row) row.classList.add('is-today');
})();
