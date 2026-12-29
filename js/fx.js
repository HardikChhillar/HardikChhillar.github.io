(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const all = (s) => [...document.querySelectorAll(s)];
  const once = (node, fn) => new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); fn(); } }, { threshold: .2 }).observe(node);

  // Coarse blocks that sharpen. rect is where the whole image would be drawn on the canvas.
  const sharpen = (x, img, [dx, dy, dw, dh], done) => {
    const tiny = document.createElement('canvas'), t = tiny.getContext('2d'), steps = [56, 36, 24, 16, 10, 6, 3];
    let i = 0;
    (function next() {
      if (i === steps.length) return done();
      tiny.width = Math.max(1, dw / steps[i] | 0); tiny.height = Math.max(1, dh / steps[i] | 0);
      t.drawImage(img, 0, 0, tiny.width, tiny.height);
      x.imageSmoothingEnabled = false; x.clearRect(0, 0, x.canvas.width, x.canvas.height); x.drawImage(tiny, dx, dy, dw, dh);
      i++; setTimeout(next, 90);
    })();
  };

  // ---------- night sky over the campus ----------
  const sky = document.getElementById('stars');
  if (sky && !calm) {
    const x = sky.getContext('2d');
    let stars = [], shot = null, ready = false;
    const size = () => {
      sky.width = sky.clientWidth; sky.height = sky.clientHeight;
      stars = Array.from({ length: sky.width / 6 | 0 }, () => ({ x: Math.random() * sky.width, y: Math.random() * sky.height * .7, r: Math.random() * 1.3 + .3, p: Math.random() * 7 }));
    };
    size(); addEventListener('resize', size);
    const img = new Image();
    img.onload = () => {
      const w = sky.width <= 700 ? img.width * 260 / img.height : Math.max(sky.width, 1280), h = w * img.height / img.width;
      sharpen(x, img, [(sky.width - w) / 2, sky.height - h, w, h], () => { ready = true; });
    };
    img.onerror = () => { ready = true; };
    img.src = 'assets/iitr.webp';
    let seen = true;
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(sky);
    requestAnimationFrame(function twinkle(now) {
      requestAnimationFrame(twinkle);
      if (!ready || !seen) return;
      x.clearRect(0, 0, sky.width, sky.height);
      x.fillStyle = '#fff';
      for (const s of stars) { x.globalAlpha = .25 + .6 * Math.abs(Math.sin(now / 900 + s.p)); x.fillRect(s.x, s.y, s.r, s.r); }
      if (!shot && Math.random() < .006) shot = { x: Math.random() * sky.width, y: Math.random() * sky.height * .3, t: 0, d: Math.random() < .5 ? -1 : 1 };
      if (shot) {
        shot.t++; const hx = shot.x + shot.d * shot.t * 9, hy = shot.y + shot.t * 4;
        const g = x.createLinearGradient(hx, hy, hx - shot.d * 90, hy - 40); g.addColorStop(0, '#fff'); g.addColorStop(1, 'transparent');
        x.globalAlpha = 1 - shot.t / 50; x.strokeStyle = g; x.lineWidth = 1.6; x.beginPath(); x.moveTo(hx, hy); x.lineTo(hx - shot.d * 90, hy - 40); x.stroke();
        if (shot.t > 50) shot = null;
      }
      x.globalAlpha = 1;
    });
  }

  // ---------- the portrait window can be dragged by its title bar ----------
  const bar = document.querySelector('.winbar');
  if (bar) {
    const win = bar.parentElement; let from = null, x = 0, y = 0;
    bar.addEventListener('pointerdown', (e) => { from = [e.clientX - x, e.clientY - y]; bar.setPointerCapture(e.pointerId); });
    bar.addEventListener('pointermove', (e) => { if (!from) return; x = e.clientX - from[0]; y = e.clientY - from[1]; win.style.translate = `${x}px ${y}px`; });
    bar.addEventListener('pointerup', () => { from = null; });
  }

  if (calm) return;

  // ---------- the headline types itself ----------
  const typed = document.getElementById('typed');
  if (typed) {
    const words = typed.dataset.words.split('|');
    let w = 0, n = words[0].length, step = -1;
    typed.classList.add('typing');
    (function type() {
      const word = words[w]; n += step; typed.textContent = word.slice(0, n) || '\u00a0';
      let wait = step > 0 ? 70 : 35;
      if (step > 0 && n === word.length) { step = -1; wait = 2600; }
      else if (step < 0 && n <= 0) { step = 1; w = (w + 1) % words.length; wait = 300; }
      setTimeout(type, wait);
    })();
  }

  // ---------- screenshots arrive as pixels ----------
  all('.project > img, .shot img').forEach((img) => once(img, () => {
    const go = () => {
      const box = img.parentElement, c = document.createElement('canvas');
      c.width = img.offsetWidth; c.height = img.offsetHeight; c.className = 'pix'; c.setAttribute('aria-hidden', 'true');
      c.style.left = `${img.offsetLeft}px`; c.style.top = `${img.offsetTop}px`;
      box.style.position = 'relative'; box.append(c);
      const k = Math.max(c.width / img.naturalWidth, c.height / img.naturalHeight);
      sharpen(c.getContext('2d'), img, [(c.width - img.naturalWidth * k) / 2, 0, img.naturalWidth * k, img.naturalHeight * k], () => c.remove());
    };
    img.complete ? go() : img.addEventListener('load', go, { once: true });
  }));

  // ---------- headings decode ----------
  all('main h2').forEach((h) => once(h, () => {
    const text = h.textContent, glyphs = '01<>{}[]=+*/#_;';
    if (h.children.length) return;
    h.setAttribute('aria-label', text);
    let n = 0;
    const timer = setInterval(() => {
      n += Math.max(1, text.length / 18);
      h.textContent = text.slice(0, n) + [...text.slice(n)].map((ch) => ch === ' ' ? ' ' : glyphs[Math.random() * glyphs.length | 0]).join('');
      if (n >= text.length) { clearInterval(timer); h.textContent = text; }
    }, 35);
  }));

  // ---------- light follows the pointer across cards ----------
  all('.project, .why li, .metric').forEach((card) => {
    card.classList.add('spot');
    card.addEventListener('pointermove', (e) => { const r = card.getBoundingClientRect(); card.style.setProperty('--x', `${e.clientX - r.left}px`); card.style.setProperty('--y', `${e.clientY - r.top}px`); });
  });
})();
