import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const pages = ['index.html', ...readdirSync(join(root, 'work')).map((f) => `work/${f}`)];
const read = (p) => readFileSync(join(root, p), 'utf8');

test('local links and anchors exist, no phone number is published', () => {
  for (const p of pages) {
    const html = read(p);
    assert.doesNotMatch(html, /\+91[ -]?[0-9]{5}|tel:/, p);
    for (const [, url] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
      if (/^(https?:|mailto:|data:)/.test(url)) continue;
      const [path, hash] = url.split('#');
      const file = path ? join(dirname(p), path) : p;
      assert.ok(existsSync(join(root, file)), `${p}: ${url}`);
      if (hash) assert.ok(read(file).includes(`id="${hash}"`), `${p}: ${url}`);
    }
  }
});

test('every page has a title, description and social preview', () => {
  for (const p of pages) for (const s of ['<title>', 'name="description"', 'og:title', 'og:image']) assert.ok(read(p).includes(s), `${p} ${s}`);
});

test('every case study has all its sections', () => {
  const heads = ['Problem', 'Why existing approaches fell short', 'My role', 'Architecture', 'Data flow', 'Stack', 'Engineering decisions', 'Results', 'Testing and evaluation', 'Limitations and status', 'Demo and screenshots'];
  for (const p of pages.slice(1)) for (const h of heads) assert.ok(read(p).includes(`<h2>${h}</h2>`), `${p}: ${h}`);
});

test('the withdrawn score is never shown without saying so', () => {
  for (const p of pages) if (/0\.82/.test(read(p))) assert.match(read(p), /withdrawn|invalid/i, p);
});

test('every project map calls only boxes that exist', () => {
  let maps = 0;
  for (const p of pages) for (const [, json] of read(p).matchAll(/<script type="application\/json">(.*?)<\/script>/gs)) {
    for (const flow of JSON.parse(json)) {
      maps++;
      const ids = new Set(flow.nodes.map((n) => n[0]));
      for (const [a, b] of flow.calls) assert.ok(ids.has(a) && ids.has(b), `${p} ${flow.name}: ${a} → ${b}`);
    }
  }
  assert.equal(maps, 16);
});
