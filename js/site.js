const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

// digital rain behind the hero only, paused when off screen
const c = document.querySelector('.hero canvas');
if (c && !still) {
  const x = c.getContext('2d');
  let drops = [], on = true, last = 0;
  const size = () => { c.width = c.clientWidth; c.height = c.clientHeight; drops = Array.from({ length: Math.ceil(c.width / 18) }, () => Math.random() * c.height); };
  size(); addEventListener('resize', size);
  new IntersectionObserver(([e]) => { on = e.isIntersecting; }).observe(c);
  requestAnimationFrame(function draw(t) {
    requestAnimationFrame(draw);
    if (!on || t - last < 70) return;
    last = t;
    x.fillStyle = 'rgba(5,8,7,.14)'; x.fillRect(0, 0, c.width, c.height);
    x.fillStyle = '#3dfc8f'; x.font = '14px monospace';
    drops.forEach((y, i) => { x.fillText('01<>{}=+#'[Math.random() * 9 | 0], i * 18, y); drops[i] = y > c.height && Math.random() > .97 ? 0 : y + 18; });
  });
}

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
