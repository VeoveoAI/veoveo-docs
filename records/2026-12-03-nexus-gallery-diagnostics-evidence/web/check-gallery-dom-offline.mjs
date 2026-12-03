import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { SourceTextModule, SyntheticModule, createContext } from 'node:vm';

const [templatePath, siteRoot, outputPath] = process.argv.slice(2);
if (!templatePath || !siteRoot || !outputPath) {
  throw new Error('Usage: node --experimental-vm-modules check-gallery-dom-offline.mjs TEMPLATE SITE_ROOT OUTPUT_JSON');
}

const cases = {
  'dynamic-insertion': 'Dynamic insertion',
  'box-pile': 'Box pile (4,000)',
  joints: 'Joints (multibody)',
  'sand-emitter': 'Sand emitter',
  'dam-break': 'Dam break',
  'joint-lattice': 'Joint lattice (64 × 64)',
};
const hash = contents => createHash('sha256').update(contents).digest('hex');

function mockPage(html, failInit) {
  const selectors = ['progress', 'error', 'name', 'diagnostics', 'nexus-canvas'];
  const elements = new Map();
  const handlers = new Map();
  const timers = [];
  const started = Promise.withResolvers();
  const readiness = Promise.withResolvers();
  const imports = [];
  let statusJson = '';
  let statusReads = 0;
  let focusOptions;
  for (const id of selectors) {
    const match = html.match(new RegExp(`<([a-z0-9]+)\\b([^>]*\\bid="${id}"[^>]*)>(.*?)<\\/\\1>`, 's'));
    assert.ok(match, `Missing ${id} in packaged HTML`);
    elements.set(`#${id}`, { textContent: match[3], hidden: /\bhidden\b/.test(match[2]) });
  }
  assert.match(html, /<canvas\b[^>]*\btabindex="0"/);
  assert.match(html, /<p\b[^>]*\bid="error"[^>]*\brole="alert"/);
  const canvas = elements.get('#nexus-canvas');
  const doc = {
    title: html.match(/<title>(.*?)<\/title>/)?.[1],
    activeElement: null,
    querySelector(selector) {
      assert.ok(elements.has(selector), `Unexpected selector ${selector}`);
      return elements.get(selector);
    },
  };
  canvas.focus = options => { doc.activeElement = canvas; focusOptions = options; };
  canvas.addEventListener = (type, callback, options) => {
    assert.ok(!handlers.has(type), `Duplicate ${type} listener`);
    handlers.set(type, { callback, options });
  };
  const window = {};
  const context = createContext({
    window, document: doc,
    setInterval(callback, delay) { timers.push({ callback, delay }); return timers.length; },
  });
  const mock = new SyntheticModule(['default', 'status_json'], function () {
    this.setExport('default', async () => { started.resolve(); await readiness.promise; });
    this.setExport('status_json', () => { statusReads++; return statusJson; });
  }, { context, identifier: 'synthetic:nexus_gallery.js' });

  const script = html.match(/<script type="module">([\s\S]*?)<\/script>/)?.[1];
  assert.ok(script, 'Missing inline module');
  const module = new SourceTextModule(script, {
    context,
    importModuleDynamically: async specifier => {
      imports.push(specifier);
      assert.equal(specifier, './nexus_gallery.js');
      await mock.link(() => assert.fail('Unexpected input to mock WASM module'));
      await mock.evaluate();
      return mock;
    },
  });
  return {
    module, elements, window, doc, timers, canvas, script, imports,
    async begin() {
      await module.link(() => assert.fail('Unexpected static import'));
      const evaluating = module.evaluate({ timeout: 1000 });
      await Promise.race([
        started.promise,
        evaluating.then(() => assert.fail('Inline module did not invoke WASM initialization')),
      ]);
      return { evaluating };
    },
    async ready(evaluating) {
      if (failInit) readiness.reject(new Error('synthetic WASM initialization failure'));
      else readiness.resolve();
      await evaluating;
    },
    setStatus(status) { statusJson = JSON.stringify(status); },
    reads: () => statusReads,
    trigger(type) {
      const listener = handlers.get(type);
      assert.ok(listener, `Missing ${type} handler`);
      let prevented = 0;
      listener.callback({ preventDefault: () => { prevented++; } });
      return { prevented, passive: listener.options?.passive, preventScroll: focusOptions?.preventScroll };
    },
  };
}

async function verify(html, example, failInit) {
  const page = mockPage(html, failInit);
  const { evaluating } = await page.begin();
  const get = id => page.elements.get(`#${id}`);
  assert.deepEqual(page.imports, ['./nexus_gallery.js']);
  assert.equal(page.window.nexusGallery, undefined);
  assert.equal(get('progress').textContent, 'Loading');
  assert.equal(get('progress').hidden, false);
  assert.equal(get('diagnostics').textContent, 'Waiting for diagnostics');
  assert.equal(get('error').textContent, '');
  assert.equal(page.timers.length, 0);
  assert.equal(page.trigger('pointerdown').preventScroll, true);
  assert.equal(page.doc.activeElement, page.canvas);
  assert.equal(page.trigger('contextmenu').prevented, 1);
  const wheel = page.trigger('wheel');
  assert.equal(wheel.prevented, 1);
  assert.equal(wheel.passive, false);
  await page.ready(evaluating);
  if (failInit) {
    assert.equal(page.window.nexusGallery, undefined);
    assert.equal(page.timers.length, 0);
    assert.equal(get('progress').textContent, 'Error');
    assert.match(get('error').textContent, /synthetic WASM initialization failure/);
    return { initialization_failure: get('error').textContent, timer_started: false };
  }

  assert.equal(page.timers.length, 1);
  assert.equal(page.timers[0].delay, 250);
  assert.equal(page.reads(), 1);
  assert.equal(page.window.nexusGallery.status(), null);
  assert.equal(get('progress').hidden, false);
  const paused = {
    example, submitted_tick: 17, error: null,
    diagnostics: { physics: { paused: true }, hud_text: '59.8 FPS | 16.72 ms/frame\nTick 17 | 60 Hz fixed | paused' },
  };
  page.setStatus(paused);
  const plain = value => JSON.parse(JSON.stringify(value));
  assert.deepEqual(plain(page.window.nexusGallery.status()), paused);
  assert.equal(get('diagnostics').textContent, 'Waiting for diagnostics');
  page.timers[0].callback();
  assert.equal(get('progress').hidden, true);
  assert.equal(get('name').textContent, example);
  assert.equal(page.doc.title, `Nexus · ${example}`);
  assert.equal(get('diagnostics').textContent, paused.diagnostics.hud_text);
  assert.equal(get('error').textContent, '');
  const failed = {
    ...paused, error: 'synthetic validation error',
    diagnostics: { physics: { paused: true }, hud_text: 'Physics failed | synthetic device' },
  };
  page.setStatus(failed);
  assert.deepEqual(plain(page.window.nexusGallery.status()), failed);
  page.timers[0].callback();
  assert.equal(get('diagnostics').textContent, failed.diagnostics.hud_text);
  assert.equal(get('error').textContent, failed.error);
  assert.equal(page.timers.length, 1);
  return {
    focus_prevent_scroll: true, contextmenu_prevented: true, wheel_prevented: true,
    poll_interval_ms: page.timers[0].delay, paused_text: paused.diagnostics.hud_text,
    failed_text: get('diagnostics').textContent, failed_alert: get('error').textContent,
    sync_status_bridge: true,
  };
}

const template = readFileSync(templatePath);
const report = {
  kind: 'synthetic offline DOM/JSON interface test, no browser, WASM execution or GPU claim',
  node: process.version, template: resolve(templatePath), template_sha256: hash(template),
  pages: [], pass: false,
};
const start = performance.now();
for (const [slug, example] of Object.entries(cases)) {
  const path = resolve(siteRoot, slug, 'index.html');
  const row = { slug, path, pass: false };
  report.pages.push(row);
  try {
    const contents = readFileSync(path);
    row.bytes = contents.length;
    row.sha256 = hash(contents);
    assert.equal(row.sha256, report.template_sha256, 'shipped page differs from expected template');
    const html = contents.toString('utf8');
    row.inline_module_sha256 = hash(html.match(/<script type="module">([\s\S]*?)<\/script>/)?.[1] ?? '');
    row.success = await verify(html, example, false);
    row.failure = await verify(html, example, true);
    row.pass = true;
  } catch (error) {
    row.error = error.stack ?? String(error);
  }
}
report.pass = report.pages.every(row => row.pass);
report.elapsed_ms = Math.round(performance.now() - start);
writeFileSync(outputPath, JSON.stringify(report, null, 2) + '\n', { flag: 'wx' });
console.log(JSON.stringify({ pass: report.pass, cases: report.pages.length, elapsed_ms: report.elapsed_ms, output: outputPath }));
process.exitCode = report.pass ? 0 : 1;
