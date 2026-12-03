// Year
document.getElementById('year').textContent = new Date().getFullYear();

// Sticky nav border
const nav = document.querySelector('.nav');
const onScroll = () => nav.classList.toggle('is-scrolled', window.scrollY > 8);
onScroll();
window.addEventListener('scroll', onScroll, { passive: true });

const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// Typing cursor in hero
const el = document.querySelector('.type');
if (el && !reduce) {
  const words = el.dataset.words.split(',');
  let w = 0, i = words[0].length, deleting = true;
  const tick = () => {
    const word = words[w];
    if (deleting) {
      i--;
      if (i <= 0) { deleting = false; w = (w + 1) % words.length; }
    } else {
      i++;
      if (i >= words[w].length) { deleting = true; el.textContent = words[w]; return setTimeout(tick, 2200); }
    }
    el.textContent = words[deleting ? w : w].slice(0, Math.max(i, 0));
    setTimeout(tick, deleting ? 45 : 85);
  };
  setTimeout(tick, 2200);
}

// Reveal on scroll
if (!reduce && 'IntersectionObserver' in window) {
  const targets = document.querySelectorAll('.section__head, .card, .services li, .process li, .review, .about__body, .contact__inner');
  targets.forEach(t => t.classList.add('reveal'));
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  targets.forEach(t => io.observe(t));
}

// Copy email
document.querySelectorAll('.copy').forEach(btn => {
  btn.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(btn.dataset.copy); btn.textContent = 'Copied'; }
    catch { btn.textContent = 'Press Ctrl+C'; }
    setTimeout(() => (btn.textContent = 'Copy'), 1800);
  });
});
