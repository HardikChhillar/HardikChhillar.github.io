(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const all = (s, r = document) => [...r.querySelectorAll(s)];

  // reading mode, remembered between pages
  const setLevel = (v) => { document.body.dataset.level = v; all('.level button').forEach((b) => b.setAttribute('aria-pressed', b.value === v)); try { localStorage.level = v; } catch {} };
  all('.level button').forEach((b) => { b.onclick = () => setLevel(b.value); });
  try { if (localStorage.level) setLevel(localStorage.level); } catch {}
  if (location.hash.match(/^#p\d$/)) setLevel('eng');

  // architecture diagrams
  all('.flow').forEach((f) => {
    const say = f.querySelector('.flow-say'), buttons = all('button', f);
    const show = (b) => { say.textContent = `${b.querySelector('b').textContent}: ${b.dataset.say}`; buttons.forEach((o) => o.setAttribute('aria-pressed', o === b)); };
    buttons.forEach((b) => { b.onmouseenter = b.onfocus = b.onclick = () => show(b); });
  });

  // skill matrix: highlight one project's skills
  const heads = all('.matrix th button');
  heads.forEach((b) => {
    b.setAttribute('aria-pressed', 'false');
    b.onclick = () => {
      const on = b.getAttribute('aria-pressed') !== 'true';
      heads.forEach((o) => o.setAttribute('aria-pressed', on && o === b));
      all('.matrix tr[data-used]').forEach((r) => r.classList.toggle('faded', on && !r.dataset.used.split(' ').includes(b.dataset.project)));
    };
  });

  // signal paths
  all('.signal').forEach((box) => {
    if (calm) return;
    const steps = all('li', box), say = box.querySelector('.say'), play = box.querySelector('.play');
    let at = 0, paused = false, seen = false;
    const open = box.closest('.open');
    const show = (n) => {
      at = n;
      steps.forEach((s, i) => { s.classList.toggle('lit', i <= n); s.classList.toggle('on', i === n); });
      say.textContent = `${n + 1}/${steps.length} ${steps[n].classList.contains('fix') ? (open ? 'BREAKS HERE · ' : 'SOLVED HERE · ') : ''}${steps[n].querySelector('button').dataset.say}`;
    };
    const pause = (v) => { paused = v; play.textContent = v ? 'Play' : 'Pause'; };
    steps.forEach((s, i) => { s.querySelector('button').onclick = () => { pause(true); show(i); }; });
    play.onclick = () => pause(!paused);
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(box);
    show(0);
    setInterval(() => { if (seen && !paused) show((at + 1) % steps.length); }, 1800);
  });

  // code panels
  all('.term').forEach((t) => {
    const code = t.querySelector('code'), skip = t.querySelector('.skip-type'), copy = t.querySelector('.copy');
    if (!copy) return;
    const full = code.textContent;
    skip.remove();
    copy.onclick = () => navigator.clipboard.writeText(full).then(() => { copy.textContent = 'Copied'; }, () => { copy.textContent = 'Select and copy'; });
  });

  // reveal and count-up
  if (!calm) {
    document.documentElement.classList.add('js');
    const io = new IntersectionObserver((es) => es.forEach(({ isIntersecting, target }) => {
      if (!isIntersecting) return;
      io.unobserve(target); target.classList.add('in');
      const n = target.querySelector('[data-to]');
      if (!n) return;
      let start;
      requestAnimationFrame(function step(t) {
        const p = Math.min(1, (t - (start ??= t)) / 900);
        n.textContent = Math.round(+n.dataset.to * (1 - (1 - p) ** 3)).toLocaleString('en-US');
        if (p < 1) requestAnimationFrame(step);
      });
    }), { threshold: 0.1 });
    all('.reveal').forEach((el) => io.observe(el));
  }

  // portrait drawn in characters; the photo itself is used if pixels cannot be read
  const face = document.getElementById('face');
  if (face && face.clientWidth) {
    const img = new Image();
    img.onload = () => {
      const d = Math.min(devicePixelRatio, 2); face.width = face.clientWidth * d; face.height = face.clientHeight * d;
      const x = face.getContext('2d'); x.scale(d, d);
      const w = face.clientWidth, h = face.clientHeight, cols = 64, rows = Math.round(cols * h / w * .6);
      const off = document.createElement('canvas'); off.width = cols; off.height = rows;
      const o = off.getContext('2d'); o.drawImage(img, img.width * .2, img.height * .02, img.width * .6, img.height * .66, 0, 0, cols, rows);
      try {
        const px = o.getImageData(0, 0, cols, rows).data;
        x.font = `${w / cols * 1.6}px monospace`;
        for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
          const k = (j * cols + i) * 4, v = (px[k] * .3 + px[k + 1] * .59 + px[k + 2] * .11) / 255;
          const fade = Math.max(0, Math.min(1, (1.15 - Math.hypot((i / cols - .5) / .38, (j / rows - .55) / .55)) * 2.5));
          x.fillStyle = `rgba(95,212,230,${Math.min(1, v * v * 1.8) * fade})`;
          x.fillText(' .:-=+*#%@'[Math.min(9, v * 10 | 0)], i * w / cols, (j + 1) * h / rows);
        }
      } catch { x.drawImage(img, 0, 0, w, h); }
    };
    img.src = face.dataset.src;
  }
})();
