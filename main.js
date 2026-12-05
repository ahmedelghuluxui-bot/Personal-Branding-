{
  // Year + Gaza clock
  const y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
  const gt = document.getElementById('gaza-time');
  const tick = () => { if (gt) gt.textContent = new Intl.DateTimeFormat('en-US', { hour: 'numeric', minute: '2-digit', hour12: true, timeZone: 'Asia/Gaza' }).format(new Date()); };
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
    const targets = document.querySelectorAll('.section__head, .card, .svc, .step, .ab, .stat-card, .metric, .rv-spot, .rv-side, .contact__inner, .cs-section, .cs-fig');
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

  // Process line: tell the travelling spark how far to go
  const procEl = document.querySelector('.process');
  const setPw = () => procEl && procEl.style.setProperty('--pw', procEl.offsetWidth + 'px');
  setPw(); window.addEventListener('resize', setPw);

  // Reviews: rotating spotlight. Auto-advances, pauses on hover/focus or when the tab is hidden.
  const rvRoot = document.getElementById('reviews');
  if (rvRoot && rvRoot.classList.contains('rv')) {
    const items = [...rvRoot.querySelectorAll('.rv-item')];
    const body = rvRoot.querySelector('.rv-body'), q = rvRoot.querySelector('.rv-q'), who = rvRoot.querySelector('.rv-who');
    const tag = rvRoot.querySelector('.rv-spot__top .platform-tag'), count = rvRoot.querySelector('.rv-count b');
    const bar = rvRoot.querySelector('.rv-bar i'), list = rvRoot.querySelector('.rv-list');
    const esc = (t) => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const starStr = (r) => { const f = Math.floor(+r + .25); return '★'.repeat(f) + '<span class="stars__off">' + '★'.repeat(5 - f) + '</span>'; };
    let cur = 0;
    const run = () => { if (reduce) return; bar.classList.remove('run'); void bar.offsetWidth; bar.classList.add('run'); };
    const show = (i, user) => {
      i = (i + items.length) % items.length; if (i === cur && !user) return;
      const d = items[i].dataset; cur = i;
      items.forEach((it, k) => { it.classList.toggle('is-on', k === i); k === i ? it.setAttribute('aria-current', 'true') : it.removeAttribute('aria-current'); });
      if (list && getComputedStyle(list).display !== 'none') list.scrollTo({ top: items[i].parentElement.offsetTop - list.offsetTop - 2, behavior: reduce ? 'auto' : 'smooth' });
      const swap = () => {
        q.innerHTML = '&ldquo;' + esc(d.q) + '&rdquo;'; q.classList.toggle('rv-q--long', d.q.length > 230);
        who.innerHTML = `<span><b>${esc(d.name)}</b><span>${esc(d.meta)}</span></span><span class="rv-stars" aria-label="${d.r} out of 5"><span class="stars" aria-hidden="true">${starStr(d.r)}</span> ${d.r}</span>`;
        tag.className = 'platform-tag platform-tag--' + d.plat; tag.textContent = d.plat[0].toUpperCase() + d.plat.slice(1);
        count.textContent = String(i + 1).padStart(2, '0');
        body.classList.remove('is-out');
      };
      if (reduce) swap(); else { body.classList.add('is-out'); setTimeout(swap, 320); }
      run();
    };
    bar.addEventListener('animationend', () => show(cur + 1));
    items.forEach((it, k) => it.addEventListener('click', () => show(k, true)));
    rvRoot.querySelectorAll('.rv-btn').forEach(b => b.addEventListener('click', () => show(cur + (+b.dataset.dir), true)));
    const pause = (on) => rvRoot.classList.toggle('is-paused', on);
    rvRoot.addEventListener('mouseenter', () => pause(true)); rvRoot.addEventListener('mouseleave', () => pause(rvRoot.contains(document.activeElement)));
    rvRoot.addEventListener('focusin', () => pause(true)); rvRoot.addEventListener('focusout', () => setTimeout(() => pause(rvRoot.matches(':hover') || rvRoot.contains(document.activeElement)), 0));
    document.addEventListener('visibilitychange', () => pause(document.hidden));
    // start only when the section is on screen
    new IntersectionObserver((en, ob) => { if (en[0].isIntersecting) { run(); ob.disconnect(); } }, { threshold: .3 }).observe(rvRoot);
  }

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
