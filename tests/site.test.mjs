import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const pages = ['index.html', ...readdirSync(join(root, 'work')).map((f) => `work/${f}`)];

test('local links exist and no phone number is published', () => {
  for (const p of pages) {
    const html = readFileSync(join(root, p), 'utf8');
    assert.doesNotMatch(html, /\+91[ -]?[0-9]{5}|tel:/, p);
    for (const [, url] of html.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
      if (/^(https?:|mailto:|data:|#)/.test(url)) continue;
      assert.ok(existsSync(join(root, dirname(p), url.split('#')[0])), `${p}: ${url}`);
    }
  }
});

test('every project page shows three problems, each with code and a signal path', () => {
  for (const p of pages.filter((x) => x.startsWith('work/'))) {
    const html = readFileSync(join(root, p), 'utf8');
    for (const cls of ['class="problem"', 'class="signal"', 'class="term"']) assert.equal(html.split(cls).length - 1, 3, `${p} ${cls}`);
  }
});
