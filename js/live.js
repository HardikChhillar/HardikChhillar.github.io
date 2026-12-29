(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const all = (s, r = document) => [...r.querySelectorAll(s)];
  const NS = 'http://www.w3.org/2000/svg';
  const HUE = { you: '#ffb454', api: '#4dd8ff', code: '#5ef2a0', model: '#b794ff', data: '#6ea8ff', out: '#ff7ab6' };
  const el = (tag, attrs, parent) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); parent?.append(n); return n; };
  const watch = (node, fn) => new IntersectionObserver(([e]) => fn(e.isIntersecting)).observe(node);

  // ---------- project maps ----------
  all('.live').forEach((box) => {
    const data = JSON.parse(box.querySelector('script').textContent);
    const stage = box.querySelector('.stage'), log = box.querySelector('.calls'), info = box.querySelector('.info'), run = box.querySelector('.run');
    let flow, paths, groups, at = -1, t = 0, playing = !calm, seen = false, packet, narrow;

    const draw = () => {
      narrow = stage.clientWidth < 640;
      const nodes = Object.fromEntries(flow.nodes.map((n) => [n[0], n]));
      const cols = Math.max(...flow.nodes.map((n) => n[1])) + 1;
      const w = narrow ? 104 : 118, h = 54;
      const pos = (n) => narrow ? [n[2] * 114 + 2, n[1] * 92 + 6] : [n[1] * 146 + 6, n[2] * 100 + 10];
      stage.textContent = '';
      const svg = el('svg', { viewBox: narrow ? `0 0 340 ${cols * 92}` : `0 0 ${cols * 146 - 16} 290`, role: 'group', 'aria-label': `${flow.name} map` }, stage);
      if (!narrow) svg.style.maxWidth = `${cols * 190}px`;
      const wires = el('g', {}, svg);
      paths = flow.calls.map(([a, b]) => {
        const [ax, ay] = pos(nodes[a]), [bx, by] = pos(nodes[b]);
        let x1 = ax + w / 2, y1 = ay + h / 2, x2 = bx + w / 2, y2 = by + h / 2, d;
        if (narrow) { if (y1 === y2) d = `M${x1} ${y1}L${x2} ${y2}`; else { y1 = ay + h; y2 = by; d = `M${x1} ${y1}C${x1} ${y1 + 26} ${x2} ${y2 - 26} ${x2} ${y2}`; } }
        else if (x1 === x2) d = `M${x1} ${y1}L${x2} ${y2}`;
        else { const s = x2 > x1 ? 1 : -1; x1 += s * w / 2; x2 -= s * w / 2; d = `M${x1} ${y1}C${x1 + s * 30} ${y1} ${x2 - s * 30} ${y2} ${x2} ${y2}`; }
        const p = el('path', { d, class: 'wire' }, wires); p.style.stroke = HUE[nodes[b][5]]; return p;
      });
      groups = {};
      flow.nodes.forEach((n) => {
        const [x, y] = pos(n), g = el('g', { class: 'node', tabindex: 0, role: 'button', 'aria-label': `${n[3]}: ${n[6]}`, transform: `translate(${x} ${y})` }, svg);
        g.style.setProperty('--h', HUE[n[5]]);
        el('rect', { width: w, height: h, rx: 10 }, g);
        el('text', { x: w / 2, y: 23, class: 'name' }, g).textContent = n[3];
        el('text', { x: w / 2, y: 40, class: 'sub' }, g).textContent = n[4];
        const pick = () => { playing = false; run.textContent = 'Play'; info.textContent = `${n[3]} — ${n[6]}`; info.style.borderColor = HUE[n[5]]; all('li', log).forEach((li, i) => li.classList.toggle('rel', flow.calls[i][0] === n[0] || flow.calls[i][1] === n[0])); };
        g.addEventListener('click', pick);
        g.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } });
        groups[n[0]] = g;
      });
      packet = el('circle', { r: 5, class: 'packet' }, svg);
      if (at >= 0) light(at); else packet.style.display = 'none';
    };

    const light = (i) => {
      at = i; t = 0;
      const [from, to, name, payload] = flow.calls[i];
      paths.forEach((p, k) => p.classList.toggle('on', k === i));
      Object.entries(groups).forEach(([id, g]) => g.classList.toggle('on', id === from || id === to));
      all('li', log).forEach((li, k) => { li.classList.toggle('on', k === i); li.classList.remove('rel'); });
      info.textContent = `${i + 1}/${flow.calls.length}  ${name} — ${payload}`; info.style.borderColor = paths[i].style.stroke;
      packet.style.display = ''; packet.style.fill = paths[i].style.stroke;
      move(calm ? 1 : 0);
    };
    const move = (k) => { const p = paths[at].getPointAtLength(paths[at].getTotalLength() * k); packet.setAttribute('cx', p.x); packet.setAttribute('cy', p.y); };

    const load = (i) => {
      flow = data[i]; at = -1;
      log.textContent = '';
      flow.calls.forEach(([, , name, payload], k) => {
        const li = document.createElement('li'), b = document.createElement('button');
        b.type = 'button'; b.innerHTML = '<code></code><span></span>'; b.firstChild.textContent = name; b.lastChild.textContent = payload;
        b.onclick = () => { playing = false; run.textContent = 'Play'; light(k); move(1); };
        li.append(b); log.append(li);
      });
      info.textContent = 'Press a box or a call to inspect it.';
      draw();
    };

    all('[role=tab]', box).forEach((tab, i) => { tab.onclick = () => { all('[role=tab]', box).forEach((o) => o.setAttribute('aria-selected', o === tab)); playing = !calm; run.textContent = playing ? 'Pause' : 'Play'; load(i); }; });
    run.textContent = playing ? 'Pause' : 'Play';
    run.onclick = () => { playing = !playing; run.textContent = playing ? 'Pause' : 'Play'; };
    box.querySelector('.step').onclick = () => { playing = false; run.textContent = 'Play'; light((at + 1) % flow.calls.length); move(1); };
    watch(box, (v) => { seen = v; });
    load(0);
    let last = 0;
    requestAnimationFrame(function tick(now) {
      const dt = Math.min(50, now - last); last = now;
      if (playing && seen) { if (at < 0 || (t += dt) > 1700) light((at + 1) % flow.calls.length); else move(Math.min(1, t / 900)); }
      requestAnimationFrame(tick);
    });
    let timer; addEventListener('resize', () => { clearTimeout(timer); timer = setTimeout(() => { if ((stage.clientWidth < 640) !== narrow) draw(); }, 200); });
  });

  // ---------- code rain behind the hero ----------
  const rain = document.getElementById('rain');
  if (rain && !calm) {
    const x = rain.getContext('2d'), words = 'def POST{}[]0.7+0.3→embed()SQL;async=>GET/api torch.cat λ Σ', hues = ['#4dd8ff', '#b794ff', '#5ef2a0', '#ffb454', '#ff7ab6'];
    let drops = [], mx = -999, my = -999, seen = true, last = 0;
    const size = () => { rain.width = rain.clientWidth; rain.height = rain.clientHeight; drops = Array.from({ length: Math.ceil(rain.width / 18) }, () => Math.random() * -40); };
    size(); addEventListener('resize', size);
    rain.parentElement.addEventListener('pointermove', (e) => { const r = rain.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
    watch(rain, (v) => { seen = v; });
    requestAnimationFrame(function fall(now) {
      requestAnimationFrame(fall);
      if (!seen || now - last < 70) return;
      last = now;
      x.globalCompositeOperation = 'destination-out'; x.fillStyle = 'rgba(0,0,0,.16)'; x.fillRect(0, 0, rain.width, rain.height);
      x.globalCompositeOperation = 'source-over'; x.font = '13px monospace';
      drops.forEach((d, i) => {
        const px = i * 18, py = d * 18, near = Math.hypot(px - mx, py - my) < 110;
        x.globalAlpha = near ? 1 : .38; x.fillStyle = near ? '#fff' : hues[i % hues.length];
        x.fillText(words[(i * 7 + Math.floor(d)) % words.length] || '0', px, py);
        drops[i] = py > rain.height && Math.random() > .96 ? 0 : d + 1;
      });
    });
  }

  // ---------- portrait in coloured characters ----------
  const face = document.getElementById('face');
  if (face) {
    const img = new Image();
    img.onload = () => {
      const d = Math.min(devicePixelRatio, 2), w = face.clientWidth, h = face.clientHeight;
      face.width = w * d; face.height = h * d;
      const x = face.getContext('2d'); x.scale(d, d);
      const crop = [img.width * .31, img.height * .06, img.width * .38, img.height * .38];
      const code = "def match(item):score=0.7*semantic+0.3*fuzzy;return top(score,k=5)#";
      const cols = Math.min(120, Math.round(w / 3.4)), rows = Math.round(cols * h / w * .62), off = document.createElement('canvas'); off.width = cols; off.height = rows;
      const o = off.getContext('2d'); o.drawImage(img, ...crop, 0, 0, cols, rows);
      let px;
      try { px = o.getImageData(0, 0, cols, rows).data; } catch { x.drawImage(img, ...crop, 0, 0, w, h); return; }
      const blocks = document.createElement('canvas'); blocks.width = 40; blocks.height = 50; blocks.getContext('2d').drawImage(img, ...crop, 0, 0, 40, 50);
      const dots = [];
      for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
        const k = (j * cols + i) * 4, [r, g, b] = [px[k], px[k + 1], px[k + 2]], v = (r * .3 + g * .59 + b * .11) / 255;
        const nx = i / cols - .5, ny = j / rows - .5;
        const head = Math.hypot(nx / .33, (ny + .06) / .44), body = ny > .28 ? Math.hypot(nx / .5, (ny - .5) / .26) : 9;
        const fade = Math.max(.13, Math.min(1, (1.15 - Math.min(head, body)) * 3.5));
        if (v < .05) continue;
        const hx = (i + .5) * w / cols, cell = w / cols, hy = (j + .8) * h / rows, up = (c) => Math.max(0, Math.min(255, Math.round((c - 110) * 1.35 + 112)));
        dots.push({ size: cell, hx, hy, x: hx, y: hy, c: `rgba(${up(r)},${up(g)},${up(b)},${fade})`, s: code[dots.length % code.length] });
      }
      let mx = -999, my = -999, mode = 0, seen = true; // 0 code, 1 pixels, 2 photo
      x.font = `bold ${w / cols * 1.55}px monospace`; x.textAlign = 'center';
      const paint = () => {
        x.clearRect(0, 0, w, h);
        if (mode === 2) { x.drawImage(img, ...crop, 0, 0, w, h); return; }
        if (mode === 1) { x.imageSmoothingEnabled = false; x.drawImage(blocks, 0, 0, w, h); x.imageSmoothingEnabled = true; return; }
        for (const p of dots) {
          const dx = p.x - mx, dy = p.y - my, dist = Math.hypot(dx, dy);
          if (dist < 55 && dist > 0) { const f = (55 - dist) / 9; p.x += dx / dist * f; p.y += dy / dist * f; }
          p.x += (p.hx - p.x) * .09; p.y += (p.hy - p.y) * .09;
          x.fillStyle = dist < 55 ? '#4dd8ff' : p.c; x.globalAlpha = .78; x.fillRect(p.x - p.size / 2, p.y - p.size * .8, p.size * .86, p.size * .86); x.globalAlpha = 1; x.fillText(p.s, p.x, p.y);
        }
      };
      paint();
      face.addEventListener('pointermove', (e) => { const r = face.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
      face.addEventListener('pointerleave', () => { mx = my = -999; });
      const toggle = () => { mode = (mode + 1) % 3; face.setAttribute('aria-pressed', mode > 0); paint(); };
      face.addEventListener('click', toggle);
      face.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
      watch(face, (v) => { seen = v; });
      if (!calm) requestAnimationFrame(function loop() { if (seen && !mode) paint(); requestAnimationFrame(loop); });
    };
    img.src = face.dataset.src;
  }

  // ---------- code bubbles: drift, dodge the pointer, drag, open ----------
  const field = document.querySelector('.bubbles');
  if (field) {
    const card = document.querySelector('.bubble-card');
    const items = all('button', field).map((b, i) => ({ b, i, ox: 0, oy: 0, dx: 0, dy: 0, moved: false }));
    let mx = -999, my = -999, held = null, seen = false;
    field.addEventListener('pointermove', (e) => {
      mx = e.clientX; my = e.clientY;
      if (held) { const dx = e.clientX - held.sx, dy = e.clientY - held.sy; held.it.dx = held.bx + dx; held.it.dy = held.by + dy; if (Math.hypot(dx, dy) > 5) held.it.moved = true; if (calm) held.it.b.style.translate = `${held.it.dx}px ${held.it.dy}px`; }
    });
    field.addEventListener('pointerleave', () => { mx = my = -999; });
    addEventListener('pointerup', () => { held = null; });
    items.forEach((it) => {
      it.b.addEventListener('pointerdown', (e) => { it.moved = false; held = { it, sx: e.clientX, sy: e.clientY, bx: it.dx, by: it.dy }; });
      it.b.addEventListener('click', () => {
        if (it.moved) return;
        items.forEach((o) => o.b.setAttribute('aria-pressed', o === it));
        card.querySelector('code').textContent = it.b.textContent;
        card.querySelector('p').textContent = it.b.dataset.say;
        const a = card.querySelector('a'); a.href = it.b.dataset.href; a.textContent = `Open ${it.b.dataset.name} →`; a.hidden = false;
        card.style.setProperty('--h', getComputedStyle(it.b).getPropertyValue('--h'));
      });
    });
    watch(field, (v) => { seen = v; });
    if (!calm) requestAnimationFrame(function float(now) {
      requestAnimationFrame(float);
      if (!seen) return;
      for (const it of items) {
        if (held?.it === it || it.b.matches(':hover, :focus-visible')) continue;
        const r = it.b.getBoundingClientRect(), dx = r.x + r.width / 2 - mx, dy = r.y + r.height / 2 - my, d = Math.hypot(dx, dy) || 1;
        const push = d < 140 && d > 70 ? (140 - d) / 4 : 0;
        it.ox += (dx / d * push - it.ox) * .08; it.oy += (dy / d * push - it.oy) * .08;
        it.b.style.translate = `${it.dx + it.ox + Math.sin(now / 1400 + it.i) * 5}px ${it.dy + it.oy + Math.cos(now / 1100 + it.i * 2) * 6}px`;
      }
    });
  }

  // ---------- blueprint and training charts ----------
  all('.blueprint').forEach((f) => {
    const say = f.querySelector('.bp-say');
    all('button', f).forEach((b) => { b.onclick = () => { all('button', f).forEach((o) => o.setAttribute('aria-pressed', o === b)); f.dataset.view = b.value; say.textContent = b.dataset.say; }; });
  });
  all('.station').forEach((s) => {
    all('.tabs button', s).forEach((b) => { b.onclick = () => { all('.tabs button', s).forEach((o) => o.setAttribute('aria-pressed', o === b)); all('.run-panel', s).forEach((p) => { p.hidden = p.dataset.run !== b.value; }); }; });
  });
})();
