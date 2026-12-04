/* Бутикови торти „Сюрприз“ — small enhancements. The page works without this file. */
(() => {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---- sticky header border ---- */
  const header = $('.site-header');
  const onScroll = () => header.classList.toggle('is-stuck', window.scrollY > 8);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---- mobile menu ---- */
  const menuBtn = $('.menu-btn');
  const nav = $('#site-nav');
  const setMenu = (open) => {
    menuBtn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  };
  menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menuBtn.focus(); }
  });

  /* ---- hero slideshow ---- */
  const show = $('[data-slideshow]');
  if (show) {
    const slides = $$('.slide', show);
    const caption = $('.hero__caption-text', show);
    const count = $('.hero__count b', show);
    const toggle = $('[data-slideshow-toggle]', show);
    let i = 0, timer = null;
    const go = (n) => {
      slides[i].classList.remove('is-active');
      i = (n + slides.length) % slides.length;
      const s = slides[i];
      if (s.loading === 'lazy') s.loading = 'eager';
      s.classList.add('is-active');
      caption.textContent = s.dataset.caption;
      count.textContent = i + 1;
    };
    const play = () => { stop(); timer = setInterval(() => go(i + 1), 6000); show.classList.remove('is-paused'); toggle.setAttribute('aria-label', 'Спри смяната на снимките'); };
    const stop = () => { clearInterval(timer); timer = null; };
    const pause = () => { stop(); show.classList.add('is-paused'); toggle.setAttribute('aria-label', 'Пусни смяната на снимките'); };
    toggle.addEventListener('click', () => (timer ? pause() : play()));
    // warm the next images once the page has settled
    window.addEventListener('load', () => slides.forEach((s) => { s.loading = 'eager'; }));
    if (reduceMotion) pause(); else play();
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) stop(); else if (!show.classList.contains('is-paused')) play();
    });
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

  /* ---- reveal on scroll ---- */
  const reveals = $$('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    // small stagger for siblings that enter together
    const io = new IntersectionObserver((entries) => {
      let k = 0;
      entries.filter((e) => e.isIntersecting).forEach((e) => {
        e.target.style.setProperty('--d', `${Math.min(k++, 5) * 80}ms`);
        e.target.classList.add('is-in');
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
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
        if (n >= fromIndex && !reduceMotion) it.classList.add('is-new');
      }
    });
    moreBtn.parentElement.hidden = list.length <= limit;
    status.textContent = `Показани ${Math.min(limit, list.length)} от ${list.length} торти.`;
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
    };
    gallery.addEventListener('click', (e) => {
      const b = e.target.closest('.gallery__btn');
      if (!b) return;
      e.preventDefault();
      list = matching();
      opener = b;
      showAt(list.indexOf(b.closest('.gallery__item')));
      dlg.showModal();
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
    dlg.addEventListener('close', () => { img.removeAttribute('src'); if (opener) opener.focus(); });
    // simple swipe on touch screens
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
