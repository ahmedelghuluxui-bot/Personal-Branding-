{
  // Year + Gaza clock
  const y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
  const gt = document.getElementById('gaza-time');
  const tick = () => { if (gt) gt.textContent = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Gaza' }).format(new Date()); };
  tick(); setInterval(tick, 30000);

  // Sticky nav border
  const nav = document.querySelector('.nav');
  const onScroll = () => nav && nav.classList.toggle('is-scrolled', window.scrollY > 8);
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Typing word in hero
  const el = document.querySelector('.type');
  if (el && !reduce) {
    const words = el.dataset.words.split(',');
    let w = 0, i = words[0].length, deleting = true;
    const step = () => {
      if (deleting) { i--; if (i <= 0) { deleting = false; w = (w + 1) % words.length; } }
      else { i++; if (i >= words[w].length) { deleting = true; el.textContent = words[w]; return setTimeout(step, 2200); } }
      el.textContent = words[w].slice(0, Math.max(i, 0));
      setTimeout(step, deleting ? 45 : 85);
    };
    setTimeout(step, 2200);
  }

  // Reveal on scroll + count up + process line
  if (!reduce && 'IntersectionObserver' in window) {
    const targets = document.querySelectorAll('.section__head, .card, .svc, .step, .ab, .stat-card, .metric, .review, .contact__inner, .cs-section, .cs-fig');
    targets.forEach(t => t.classList.add('reveal'));
    const io = new IntersectionObserver((entries) => {
      entries.forEach(en => {
        if (!en.isIntersecting) return;
        en.target.classList.add('is-in'); io.unobserve(en.target);
        const num = en.target.querySelector('[data-count]');
        if (num) {
          const end = +num.dataset.count, suf = num.dataset.suffix || '', t0 = performance.now();
          const run = (t) => { const p = Math.min(1, (t - t0) / 1200); num.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(run); };
          requestAnimationFrame(run);
        }
      });
    }, { threshold: 0.15 });
    targets.forEach(t => io.observe(t));
    const proc = document.querySelector('.process');
    if (proc) { const pio = new IntersectionObserver(([en]) => { if (en.isIntersecting) { proc.classList.add('is-in'); pio.disconnect(); } }, { threshold: 0.4 }); pio.observe(proc); }
  } else {
    document.querySelector('.process')?.classList.add('is-in');
  }

  // Work filters
  const fullWork = document.body.dataset.page === 'work';
  const filters = document.querySelectorAll('.filter');
  filters.forEach(btn => btn.addEventListener('click', () => {
    const f = btn.dataset.filter;
    filters.forEach(b => { const on = b === btn; b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on); });
    document.querySelectorAll('.work .card').forEach(c => c.classList.toggle('is-hidden', f === 'all' ? (!fullWork && !c.dataset.featured) : c.dataset.cat !== f));
  }));

  // Shots lightbox
  const lb = document.getElementById('lightbox');
  if (lb) {
    const lbImg = lb.querySelector('img'), lbT = lb.querySelector('.lightbox__title');
    document.querySelectorAll('.shot').forEach(s => s.addEventListener('click', () => {
      lbImg.src = s.dataset.full; lbImg.alt = s.dataset.title; lbT.textContent = s.dataset.title;
      lb.showModal();
    }));
    lb.querySelector('.lightbox__close').addEventListener('click', () => lb.close());
    lb.addEventListener('click', (ev) => { if (ev.target === lb) lb.close(); });
  }

  // Reviews carousel
  const rv = document.getElementById('reviews');
  document.querySelectorAll('.reviews__nav .round-btn').forEach(b => b.addEventListener('click', () => {
    if (!rv) return; const card = rv.querySelector('.review');
    rv.scrollBy({ left: (+b.dataset.dir) * ((card ? card.offsetWidth : 400) + 20), behavior: reduce ? 'auto' : 'smooth' });
  }));
  rv?.addEventListener('keydown', (ev) => { if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') { ev.preventDefault(); rv.scrollBy({ left: (ev.key === 'ArrowRight' ? 1 : -1) * 420, behavior: 'smooth' }); } });

  // Copy email
  document.querySelectorAll('.copy').forEach(btn => btn.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(btn.dataset.copy); btn.textContent = 'Copied'; }
    catch { btn.textContent = 'Select & copy'; }
    setTimeout(() => (btn.textContent = 'Copy'), 1800);
  }));

  // Contact form: sends to Ahmed's inbox via FormSubmit
  const form = document.getElementById('contact-form');
  if (form) {
    const status = form.querySelector('.form__status');
    form.addEventListener('submit', async (ev) => {
      ev.preventDefault();
      let ok = true;
      form.querySelectorAll('[required]').forEach(inp => {
        const bad = !inp.value.trim() || (inp.type === 'email' && !/^\S+@\S+\.\S+$/.test(inp.value));
        inp.closest('.field').classList.toggle('is-invalid', bad); if (bad && ok) { inp.focus(); ok = false; }
      });
      if (!ok) { status.className = 'form__status is-err'; status.textContent = 'Please fill in your name, a valid email and a few lines.'; return; }
      const btn = form.querySelector('button[type=submit]'); btn.disabled = true;
      status.className = 'form__status'; status.textContent = 'Sending…';
      try {
        const res = await fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) });
        if (!res.ok) throw new Error(res.status);
        form.reset(); status.className = 'form__status is-ok'; status.textContent = 'Thanks! Your message is on its way. I will reply within 24 hours.';
      } catch {
        status.className = 'form__status is-err';
        status.innerHTML = 'Could not send right now. Email me at <a href="mailto:ahmedelghuluxui@gmail.com">ahmedelghuluxui@gmail.com</a> or use WhatsApp.';
      } finally { btn.disabled = false; }
    });
  }
}

// Back to top: #top is the sticky header, so jumping to it doesn't scroll. Scroll the page instead.
document.querySelectorAll('a[href="#top"]').forEach(a => a.addEventListener('click', ev => {
  ev.preventDefault();
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  history.replaceState(null, '', location.pathname + location.search);
}));
