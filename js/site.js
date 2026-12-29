const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

// terminal panels type once when they scroll into view
document.querySelectorAll('.term').forEach((t) => {
  const code = t.querySelector('code'), skip = t.querySelector('.skip-type'), copy = t.querySelector('.copy'), full = code.textContent;
  let timer;
  const done = () => { clearInterval(timer); code.textContent = full; skip.hidden = true; };
  copy.onclick = () => navigator.clipboard.writeText(full).then(() => { copy.textContent = 'Copied'; });
  skip.onclick = done;
  if (still) return done();
  new IntersectionObserver(([e], io) => {
    if (!e.isIntersecting) return;
    io.disconnect();
    let n = 0; code.textContent = '';
    timer = setInterval(() => { n += 12; code.textContent = full.slice(0, n); if (n >= full.length) done(); }, 16);
  }).observe(t);
});

const buttons = document.querySelectorAll('.level button');
buttons.forEach((b) => { b.onclick = () => { document.body.dataset.level = b.value; buttons.forEach((o) => o.setAttribute('aria-pressed', o === b)); }; });
