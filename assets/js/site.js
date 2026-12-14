(() => {
  // Mobile menu
  const btn = document.querySelector('.menu-btn'), nav = document.getElementById('primary-nav');
  if (btn && nav) {
    const set = open => { btn.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); };
    btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
    document.addEventListener('click', e => { if (!e.target.closest('.site-header')) set(false); });
  }

  // Reveal on scroll
  const els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach(el => io.observe(el));
  } else els.forEach(el => el.classList.add('in'));

  // Services table of contents: highlight current section
  const toc = document.querySelectorAll('.svc-toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    const map = new Map([...toc].map(a => [a.getAttribute('href').slice(1), a]));
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { toc.forEach(a => a.classList.remove('active')); map.get(en.target.id)?.classList.add('active'); }
    }), { rootMargin: '-30% 0px -60% 0px' });
    document.querySelectorAll('.svc').forEach(s => io.observe(s));
  }

  // Project filters
  const grid = document.getElementById('project-grid');
  if (grid && !grid.hasAttribute('data-enhanced')) {
    const buttons = document.querySelectorAll('[data-filter]'), count = document.getElementById('filter-count');
    buttons.forEach(b => b.addEventListener('click', () => {
      const f = b.dataset.filter; let n = 0;
      buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      grid.querySelectorAll('.project').forEach(p => { const show = f === 'all' || p.dataset.sector === f; p.hidden = !show; if (show) { n++; p.classList.add('in'); } });
      count.textContent = n + (n === 1 ? ' project' : ' projects');
    }));
  }
})();
