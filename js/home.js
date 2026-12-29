(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (id) => document.getElementById(id);

  if ($('rain') && !calm) {
    const l = document.createElement('div');
    l.id = 'loader'; l.textContent = 'HARDIK.SYS // INITIALIZING';
    document.body.append(l); setTimeout(() => l.classList.add('done'), 700);
  }

  // scroll reveals and count-ups
  document.documentElement.classList.add('js');
  const io = new IntersectionObserver((es) => es.forEach(({ isIntersecting, target }) => {
    if (!isIntersecting) return;
    io.unobserve(target); target.classList.add('in');
    const n = target.querySelector('[data-to]');
    if (!n || calm) return;
    const to = +n.dataset.to, places = (n.dataset.to.split('.')[1] || '').length;
    let start;
    requestAnimationFrame(function step(t) {
      const p = Math.min(1, (t - (start ??= t)) / 1200);
      n.textContent = (to * (1 - (1 - p) ** 3)).toLocaleString('en-US', { minimumFractionDigits: places, maximumFractionDigits: places }) + n.dataset.suffix;
      if (p < 1) requestAnimationFrame(step);
    });
  }), { threshold: 0.15 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  const fit = (c) => { const d = Math.min(devicePixelRatio, 2); c.width = c.clientWidth * d; c.height = c.clientHeight * d; const x = c.getContext('2d'); x.setTransform(d, 0, 0, d, 0, 0); return x; };
  const chars = '01<>{}=+#';
  const pick = () => chars[Math.random() * chars.length | 0];

  // hero: code rain plus a turning globe of characters
  const rain = $('rain'), globe = $('globe');
  if (rain && globe) {
    let r, g, drops, on = true, last = 0;
    const N = 520, pts = Array.from({ length: N }, (_, i) => { const y = 1 - (2 * (i + .5)) / N, s = Math.sqrt(1 - y * y), a = i * 2.39996; return [Math.cos(a) * s, y, Math.sin(a) * s, pick()]; });
    const size = () => { r = fit(rain); g = fit(globe); drops = Array.from({ length: Math.ceil(rain.clientWidth / 20) }, () => Math.random() * rain.clientHeight); };
    const drawGlobe = (t) => {
      const w = globe.clientWidth, h = globe.clientHeight, R = Math.min(w, h) * .4, a = t * .00012;
      g.clearRect(0, 0, w, h); g.font = '12px monospace';
      for (const [x, y, z, ch] of pts) {
        const rx = x * Math.cos(a) + z * Math.sin(a), rz = z * Math.cos(a) - x * Math.sin(a);
        g.fillStyle = `rgba(61,252,143,${.06 + (rz + 1) * .17})`;
        g.fillText(ch, w / 2 + rx * R, h * .45 + y * R);
      }
    };
    size(); addEventListener('resize', () => { size(); drawGlobe(0); });
    drawGlobe(0);
    if (!calm) {
      new IntersectionObserver(([e]) => { on = e.isIntersecting; }).observe(rain);
      requestAnimationFrame(function loop(t) {
        requestAnimationFrame(loop);
        if (!on || t - last < 50) return;
        last = t;
        drawGlobe(t);
        r.globalCompositeOperation = 'destination-out'; r.fillStyle = 'rgba(0,0,0,.12)'; r.fillRect(0, 0, rain.clientWidth, rain.clientHeight);
        r.globalCompositeOperation = 'source-over'; r.fillStyle = '#3dfc8f'; r.font = '14px monospace';
        drops.forEach((y, i) => { r.fillText(pick(), i * 20, y); drops[i] = y > rain.clientHeight && Math.random() > .97 ? 0 : y + 17; });
      });
    }
  }

  // portrait drawn in characters; falls back to the photo if pixels cannot be read (file://)
  const face = $('face');
  if (face) {
    const img = new Image();
    img.onload = () => {
      const x = fit(face), w = face.clientWidth, h = face.clientHeight, cols = 70, rows = Math.round(cols * h / w * .6);
      const off = document.createElement('canvas'); off.width = cols; off.height = rows;
      const o = off.getContext('2d'); o.drawImage(img, img.width * .2, img.height * .02, img.width * .6, img.height * .66, 0, 0, cols, rows);
      try {
        const d = o.getImageData(0, 0, cols, rows).data;
        x.font = `${w / cols * 1.6}px monospace`;
        for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
          const k = (j * cols + i) * 4, v = (d[k] * .3 + d[k + 1] * .59 + d[k + 2] * .11) / 255;
          const fade = Math.max(0, Math.min(1, (1.15 - Math.hypot((i / cols - .5) / .38, (j / rows - .55) / .55)) * 2.5));
          x.fillStyle = `rgba(61,252,143,${Math.min(1, v * v * 1.8) * fade})`;
          x.fillText(' .:-=+*#%@'[Math.min(9, v * 10 | 0)], i * w / cols, (j + 1) * h / rows);
        }
      } catch { x.drawImage(img, 0, 0, w, h); }
    };
    img.src = face.dataset.src;
  }
})();

// signal paths: a pulse walks the steps and explains each one
document.querySelectorAll('.signal').forEach((box) => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const steps = [...box.querySelectorAll('li')], say = box.querySelector('.say'), play = box.querySelector('.play');
  let at = 0, paused = false, seen = false;
  const show = (n) => {
    at = n;
    steps.forEach((s, i) => { s.classList.toggle('lit', i <= n); s.classList.toggle('on', i === n); });
    say.textContent = `${n + 1}/${steps.length} ${steps[n].classList.contains('fix') ? 'SOLVED HERE · ' : ''}${steps[n].querySelector('button').dataset.say}`;
  };
  const pause = (v) => { paused = v; play.textContent = v ? 'Play' : 'Pause'; };
  steps.forEach((s, i) => { s.querySelector('button').onclick = () => { pause(true); show(i); }; });
  play.onclick = () => pause(!paused);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(box);
  show(0);
  setInterval(() => { if (seen && !paused) show((at + 1) % steps.length); }, 1800);
});
