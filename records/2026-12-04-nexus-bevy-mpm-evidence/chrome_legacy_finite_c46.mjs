import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { setTimeout as sleep } from 'node:timers/promises';
import { connect } from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';

const env = process.env;
const base = new URL(env.NEXUS_CHROME_BASE_URL);
const output = path.resolve(env.NEXUS_CHROME_OUTPUT ?? '');
const timeout = Number(env.NEXUS_CHROME_TIMEOUT_MS ?? 600_000);
const fixedPerFrame = Number(env.NEXUS_CHROME_FIXED_PER_FRAME ?? 4);
const siteRoot = env.NEXUS_CHROME_SITE_ROOT;
const revision = env.NEXUS_CHROME_REVISION;
const deterministic = env.NEXUS_CHROME_DETERMINISTIC === '1';
const controls = env.NEXUS_CHROME_CONTROLS === '1';
let targetId = env.NEXUS_CHROME_TARGET_ID;
let ownsTarget = false;
const createTarget = env.NEXUS_CHROME_NEW_TARGET === '1';
const suite = env.NEXUS_CHROME_SUITE ?? 'mpm';
const short = [1, 60, 180];
const medium = [1, 60, 180, 300];
const terrain = [1, 2, 3, 15, 30, 60, 120, 240, 300, 600];
const legacy = {
  'dynamic-insertion': ['Dynamic insertion', [1, 2, 3, 999, 1000]],
  'dynamic-insertion-2d': ['2D Dynamic insertion (20,000)', [1, 2, 3, 799, 800]],
  'box-pile': ['Box pile (4,000)', [1, 2, 60, 240, 600]],
  'pyramid': ['Pyramid (42,925 cubes)', [1, 2, 3, 20, 60, 120, 180, 240, 360, 480, 600]],
  'compound-colliders': ['Compound colliders (10,000)', [1, 2, 3, 60, 120]],
  'compound-colliders-2d': ['2D Compound colliders (4,000)', [1, 2, 3, 60, 120, 600]],
  'joint-lattice': ['Joint lattice (64 × 64)', [1, 60, 120]],
  'joints': ['Joints (multibody)', [1, 60, 120, 300]],
  'multibody-pendulum': ['Multibody Pendulum (20 links)', terrain],
  'prismatic-joints': ['Prismatic Joints (120,000 sliders)', terrain],
  'trimesh': ['Trimesh (14,200)', terrain],
  'polyline': ['Polyline (30,000)', terrain],
  'dam-break': ['Dam break', [1, 60, 120, 240, 300, 600]],
  'sand-emitter': ['Sand emitter', [1, 11, 21, 1381, 1391]],
};
const mpm = {
  'cantilever-beam-2d': ['Cantilever beam (2D)', short],
  'sand-emitter-2d': ['Sand emitter (2D)', short],
  'sand-2d': ['Sand (2D)', short],
  'elasticity': ['Elasticity (2D)', short],
  'elastic-cut-2d': ['Elastic cut (2D)', short],
  'cohesion-sweep': ['Cohesion sweep', short],
  'snowballs': ['Snowballs', short],
  'hourglass': ['Hourglass', medium],
  'dam-break': ['Dam break', short],
  'cantilever-beam': ['Cantilever beam (3D)', short],
  'sand-emitter': ['Sand emitter', short],
  'sand': ['Sand (3D)', short],
  'heightfield': ['Heightfield', short],
  'elastic-cut': ['Elastic cut (3D)', short],
  'erosion': ['Erosion', medium],
  'snow': ['Snow', short],
  'jelly-drop': ['Jelly drop', short],
};
const caps = {
  'sand-emitter-2d': [mpm['sand-emitter-2d'][0], [1041, 1051]],
  'sand-emitter': [mpm['sand-emitter'][0], [1381, 1391]],
  'erosion': [mpm.erosion[0], [2479, 2482]],
};
const delivery = {
  'cantilever-beam-2d': [mpm['cantilever-beam-2d'][0], [1]],
  'sand-emitter-2d': [mpm['sand-emitter-2d'][0], [1]],
  'cantilever-beam': [mpm['cantilever-beam'][0], [1]],
  'sand-emitter': [mpm['sand-emitter'][0], [1]],
};
const dimensions2d = new Set([
  'cantilever-beam-2d', 'sand-2d', 'sand-emitter-2d', 'elasticity', 'elastic-cut-2d',
  'cohesion-sweep', 'snowballs', 'hourglass', 'dam-break', 'dynamic-insertion-2d',
  'compound-colliders-2d', 'joint-lattice', 'polyline',
]);
const suites = { mpm, legacy, caps, delivery, all: { ...mpm, ...legacy } };
if (!Object.hasOwn(suites, suite) || !revision || !env.NEXUS_CHROME_OUTPUT ||
    Boolean(targetId) === createTarget || !Number.isSafeInteger(timeout) || timeout < 1_000 ||
    !Number.isSafeInteger(fixedPerFrame) || fixedPerFrame < 1 ||
    !['localhost', '127.0.0.1'].includes(base.hostname) || base.protocol !== 'http:' ||
    base.username || base.password || base.hash || base.search || !base.pathname.endsWith('/')) {
  throw new Error('Provide a localhost gallery base, fresh output and revision. Set exactly one of TARGET_ID or NEW_TARGET=1');
}
const defaults = suites[suite];
const catalog = { ...legacy, ...mpm, ...defaults };
const explicit = process.argv.slice(2);
const timeoutOverrides = JSON.parse(env.NEXUS_CHROME_CASE_TIMEOUTS ?? '{}');
const cases = (explicit.length ? explicit : Object.keys(defaults)).map(input => {
  // slug or slug=1,60,180. Case labels stay tied to actual route.
  const [label, custom, ...rest] = input.split('=');
  if (rest.length || !Object.hasOwn(catalog, label)) throw new Error(`Unknown route/case ${input}`);
  if (custom !== undefined && !/^\d+(?:,\d+)*$/.test(custom)) throw new Error(`Invalid ticks for ${label}`);
  const [example, defaultTicks] = catalog[label];
  const ticks = custom === undefined ? defaultTicks : custom.split(',').map(Number);
  if (ticks.some((tick, i) => !Number.isSafeInteger(tick) || tick <= (ticks[i - 1] ?? 0))) {
    throw new Error(`Ticks must be positive and strictly increasing for ${label}`);
  }
  const url = new URL(`${label}/`, base);
  url.searchParams.set('probe-ticks', ticks.join(','));
  url.searchParams.set('fixed-per-frame', String(fixedPerFrame));
  url.searchParams.set('deterministic', String(deterministic));
  const limit = timeoutOverrides[label] ?? timeout;
  if (!Number.isSafeInteger(limit) || limit < 1_000) throw new Error(`Invalid timeout for ${label}`);
  return { label, example, url, ticks, limit, dimension: dimensions2d.has(label) ? 2 : 3,
    dir: path.join(output, label) };
});
if (new Set(cases.map(item => item.label)).size !== cases.length) throw new Error('Route labels must be unique');
await fs.mkdir(path.dirname(output), { recursive: true });
await fs.mkdir(output); // A failed or pending attempt still has its own artifact directory.
const resultPath = path.join(output, 'summary.json');
const suiteStarted = performance.now();
const suiteRows = [];
const writeJson = (name, payload) => fs.writeFile(name, JSON.stringify(payload, null, 2) + '\n', { flag: 'wx' });

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const elapsed = started => Math.round(performance.now() - started);
async function bounded(label, promise, ms = 20_000) {
  let timer;
  try {
    return await Promise.race([
      promise,
      new Promise((_, reject) => { timer = setTimeout(() => reject(new Error(`${label} CDP response timeout after ${ms}ms`)), ms); }),
    ]);
  } finally {
    clearTimeout(timer);
  }
}

let relay;
try {
  relay = await bounded('local approved relay', connect(), 4_000);
} catch (error) {
  const pending = ['ECONNREFUSED', 'ENOENT'].includes(error.code) || /timeout/i.test(error.message);
  await writeJson(resultPath, { revision, status: pending ? 'pending' : 'error', reason: error.message, cases: [] });
  console.error(error.message);
  process.exit(pending ? 3 : 1);
}
let sessionId;
let record;
const send = (method, params = {}, ms) => bounded(method, relay.send(method, params, sessionId), ms);
async function evaluate(expression, ms) {
  const reply = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }, ms);
  if (reply.exceptionDetails) {
    const detail = reply.exceptionDetails;
    throw new Error(detail.exception?.description ?? detail.text);
  }
  if (!reply.result || !Object.hasOwn(reply.result, 'value')) throw new Error('Runtime.evaluate returned no JSON value');
  return reply.result.value;
}

const samplePage = `({
  href: location.href,
  title: document.title,
  dom_progress: document.querySelector('#progress')?.textContent ?? null,
  dom_error: document.querySelector('#error')?.textContent.trim() ?? null,
  dom_diagnostics: document.querySelector('#diagnostics')?.textContent ?? null,
  focus: document.activeElement?.id ?? null,
  bundle: document.documentElement.dataset.bundle ?? './nexus_gallery.js',
  visibility: document.visibilityState,
  canvas: document.querySelector('canvas')?.getBoundingClientRect().toJSON() ?? null,
  canvas_pixels: [...document.querySelectorAll('canvas')].map(canvas => [canvas.width, canvas.height]),
  viewport: [innerWidth, innerHeight, devicePixelRatio],
  time_origin_ms: performance.timeOrigin,
  resources: performance.getEntriesByType('resource').filter(row => /nexus_gallery\.(js|wasm)$|nexus_gallery_bg\.wasm$/.test(new URL(row.name).pathname)).map(row => ({
    url: row.name, initiator: row.initiatorType, start_ms: row.startTime,
    duration_ms: row.duration, transfer_bytes: row.transferSize,
    encoded_body_bytes: row.encodedBodySize, decoded_body_bytes: row.decodedBodySize,
    delivery_type: row.deliveryType ?? null, response_status: row.responseStatus ?? null,
    next_hop_protocol: row.nextHopProtocol
  })),
  status: window.nexusGallery?.status?.() ?? null
})`;

relay.on(message => {
  if (!record || message.sessionId !== sessionId) return;
  const { method, params = {} } = message;
  if (['Page.domContentEventFired', 'Page.loadEventFired'].includes(method)) {
    record.navigation_events.push({ method, elapsed_ms: elapsed(record.started) });
    return;
  }
  if (!['Runtime.exceptionThrown', 'Runtime.consoleAPICalled', 'Log.entryAdded'].includes(method)) return;
  const detail = params.exceptionDetails;
  const text = params.entry?.text ?? detail?.exception?.description ?? detail?.text
    ?? params.args?.map(arg => arg.value ?? arg.description).join(' ') ?? null;
  record.browser_events.push({
    elapsed_ms: elapsed(record.started), method, text,
    level: params.entry?.level ?? params.type ?? (detail ? 'error' : null),
    url: params.entry?.url ?? detail?.url ?? params.stackTrace?.callFrames?.[0]?.url ?? null,
  });
});

function terminalErrors(status, ticks) {
  if (!status) return ['missing gallery status'];
  const terminal = ticks.at(-1);
  const faults = [];
  if (status.complete !== true || status.error !== null) faults.push('incomplete or error-bearing terminal status');
  if (status.shared_device !== true) faults.push('shared device not confirmed');
  if (status.deterministic !== deterministic) faults.push('actual solver mode differs from request');
  if (status.diagnostics?.device?.wgpu_backend !== 'BrowserWebGpu') faults.push('BrowserWebGpu device identity missing');
  for (const field of ['authored_tick', 'submitted_tick', 'target_tick']) {
    if (status[field] !== terminal) faults.push(`${field}=${status[field]} instead of ${terminal}`);
  }
  const rows = status.checkpoints;
  if (!Array.isArray(rows) || rows.length !== ticks.length
      || rows.some((row, index) => row.tick !== ticks[index] || row.observation?.tick !== ticks[index])) {
    faults.push('checkpoint receipts or observations do not exactly match requested ticks');
  } else if (rows.some(row => row.observation.first_invalid_tick !== null
      || row.observation.missing?.length || row.observation.discarded?.length
      || !(row.observation.readback_bytes > 0))) {
    faults.push('invalid simulation audit or missing readback bytes');
  }
  const capture = status.capture;
  if (capture?.tick !== terminal || capture.hud_excluded !== true || !(capture.width > 0 && capture.height > 0)
      || capture.rgba_bytes !== capture.width * capture.height * 4) {
    faults.push('missing or invalid exact-tick Bevy framebuffer capture');
  }
  return faults;
}

const assetCache = new Map();
async function diskAssets(item, page) {
  if (!siteRoot || !page?.bundle) return null;
  const root = path.resolve(siteRoot);
  const script = new URL(page.bundle, item.url);
  if (script.origin !== base.origin || !script.pathname.startsWith(base.pathname)) {
    throw new Error('Bundle points outside the staged gallery');
  }
  const compiled = new URL('nexus_gallery_bg.wasm', script);
  const html = new URL('index.html', item.url);
  return Promise.all([html, script, compiled].map(async asset => {
    const source = path.resolve(root, asset.pathname.slice(base.pathname.length));
    if (!source.startsWith(`${root}${path.sep}`)) throw new Error('Asset escaped site root');
    if (!assetCache.has(source)) {
      const bytes = await fs.readFile(source);
      assetCache.set(source, { url: asset.href, path: source, bytes: bytes.length, sha256: sha256(bytes) });
    }
    return assetCache.get(source);
  }));
}

const firstDeliveredAsset = new Map();
function deliveryEvidence(row) {
  const assets = (row.page?.resources ?? []).map(receipt => {
    const prior = firstDeliveredAsset.get(receipt.url) ?? null;
    if (!prior) firstDeliveredAsset.set(receipt.url, row.label);
    const kind = receipt.transfer_bytes > 0 ? 'transfer-observed' :
      receipt.decoded_body_bytes > 0 ? 'zero-transfer-with-decoded-body' : 'unmeasured';
    return { ...receipt, prior_case_with_resource: prior, transfer_observation: kind };
  });
  return {
    bundle_path: row.page?.bundle ?? null,
    asset_urls: assets,
    js_seen: assets.some(asset => new URL(asset.url).pathname.endsWith('.js')),
    wasm_seen: assets.some(asset => new URL(asset.url).pathname.endsWith('.wasm')),
    note: 'First use refers to this matrix. Positive transfer establishes delivered bytes, not a cold browser compiler cache.',
  };
}

function samePage(page, item) {
  return page?.href === item.url.href;
}

async function runCase(item) {
  await fs.mkdir(item.dir);
  record = {
    label: item.label, dimension: item.dimension, requested_url: item.url.href, ticks: item.ticks,
    revision, deterministic_request: deterministic, deadline_ms: item.limit,
    started_utc: new Date().toISOString(), started: performance.now(),
    timing_ms: { first_document: null, first_status: null, first_submitted_tick: null, complete: null, stable: null },
    last_activity: [], navigation_events: [], browser_events: [], polling_errors: [],
    page: null, status: null, screenshot: null, local_artifacts: null, assertion_failures: [],
  };
  const row = record;
  let previous = null;
  let activity = null;
  try {
    const nav = await send('Page.navigate', { url: item.url.href }, 40_000);
    if (nav.errorText) throw new Error(`navigation error ${nav.errorText}`);

    while (elapsed(row.started) < item.limit) {
      await sleep(350);
      let page;
      try {
        page = await evaluate(samplePage, Math.min(60_000, Math.max(1_000, item.limit - elapsed(row.started))));
      } catch (error) {
        row.polling_errors.push({ elapsed_ms: elapsed(row.started), error: error.message });
        if (row.status || !/context|CDP response timeout|no JSON value/i.test(error.message)) throw error;
        continue;
      }
      if (!samePage(page, item)) continue;
      row.timing_ms.first_document ??= elapsed(row.started);
      row.page = page;
      row.status = page.status;
      if (page.dom_error || page.dom_progress === 'Error') throw new Error(`page error ${page.dom_error || page.dom_progress}`);
      if (!row.status) continue;
      const status = row.status;
      row.timing_ms.first_status ??= elapsed(row.started);
      if (status.example !== item.example) throw new Error(`wrong example ${status.example}`);
      if (status.error !== null) throw new Error(`gallery error ${JSON.stringify(status.error)}`);
      if (status.submitted_tick > 0) row.timing_ms.first_submitted_tick ??= elapsed(row.started);
      const tag = `${status.submitted_tick}/${status.checkpoints?.length}/${status.complete}`;
      if (tag !== activity) {
        row.last_activity.push({ elapsed_ms: elapsed(row.started), submitted_tick: status.submitted_tick, receipts: status.checkpoints?.length, complete: status.complete });
        if (row.last_activity.length > 24) row.last_activity.shift();
        activity = tag;
      }
      if (status.complete !== true) continue;
      row.timing_ms.complete ??= elapsed(row.started);
      const terminal = JSON.stringify(status);
      if (previous === terminal) {
        const settled = await evaluate(`new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(${samplePage}))))`, 12_000);
        if (!samePage(settled, item) || settled.dom_error || JSON.stringify(settled.status) !== terminal) {
          throw new Error('terminal status changed across post-completion frames');
        }
        row.page = settled;
        row.status = settled.status;
        row.timing_ms.stable = elapsed(row.started);
        break;
      }
      previous = terminal;
    }
    if (row.timing_ms.stable === null) {
      const stage = row.timing_ms.first_status === null ? 'startup before first WASM report'
        : row.timing_ms.first_submitted_tick === null ? 'initial GPU setup before first tick'
        : 'checkpoint or final capture after physics started';
      throw new Error(`timed out after ${item.limit}ms during ${stage}`);
    }
    row.assertion_failures.push(...terminalErrors(row.status, item.ticks));
  } catch (error) {
    row.assertion_failures.push(error.message);
  }
  try {
    row.local_artifacts = await diskAssets(item, row.page);
    row.delivery = deliveryEvidence(row);
    if (suite === 'delivery' && (!row.delivery.js_seen || !row.delivery.wasm_seen)) {
      row.assertion_failures.push('delivery timing requires observed JS and WASM resource entries');
    }
  } catch (error) {
    row.assertion_failures.push(`asset identification: ${error.message}`);
  }
  try {
    const shot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false }, 60_000);
    const png = Buffer.from(shot.data, 'base64');
    const filename = path.join(item.dir, 'capture.png');
    await fs.writeFile(filename, png, { flag: 'wx' });
    const valid = png.length >= 24 && png.subarray(0, 8).toString('hex') === '89504e470d0a1a0a'
      && png.toString('ascii', 12, 16) === 'IHDR';
    row.screenshot = { path: filename, bytes: png.length, sha256: sha256(png), width: valid ? png.readUInt32BE(16) : null, height: valid ? png.readUInt32BE(20) : null };
    if (!valid || !row.screenshot.width || !row.screenshot.height) row.assertion_failures.push('invalid Chrome viewport PNG');
  } catch (error) {
    row.assertion_failures.push(`Chrome screenshot failed: ${error.message}`);
  }

  noteBrowserErrors(row);
  row.elapsed_ms = elapsed(row.started);
  row.finished_utc = new Date().toISOString();
  row.status_sha256 = row.status === null ? null : sha256(JSON.stringify(row.status));
  delete row.started;
  delete row.page?.status;
  row.pass = row.assertion_failures.length === 0;
  record = null;
  await writeJson(path.join(item.dir, 'summary.json'), row);
  console.log(JSON.stringify({ label: item.label, pass: row.pass, elapsed_ms: row.elapsed_ms, tick: row.status?.submitted_tick, timings: row.timing_ms, assertion_failures: row.assertion_failures }));
  return row.pass;
}

function noteBrowserErrors(row) {
  row.shader_diagnostics = row.browser_events.filter(event =>
    /unresolved import|no shader registered|shader (?:error|module.*invalid|compilation.*fail)|failed to (?:compile|process|load).*shader|wgpu validation|validation error|error while parsing wgsl|error.*pipeline/i.test(event.text ?? ''));
  row.console_errors = row.browser_events.filter(event =>
    (event.level === 'error' || event.method === 'Runtime.exceptionThrown' || /%cERROR%c/.test(event.text ?? ''))
    && !/\bfavicon\.ico\b/.test(event.url ?? ''));
  if (row.shader_diagnostics.length) row.assertion_failures.push('shader or pipeline diagnostics');
  if (row.console_errors.length) row.assertion_failures.push('browser console or runtime errors');
}

async function runControls(slug) {
  const example = legacy[slug][0];
  const url = new URL(`${slug}/`, base);
  url.searchParams.set('deterministic', 'true');
  url.searchParams.set('fixed-per-frame', '1');
  const directory = path.join(output, `controls-${slug}`);
  await fs.mkdir(directory);
  const row = {
    label: `controls-${slug}`, revision, url: url.href, started: performance.now(),
    started_utc: new Date().toISOString(), navigation_events: [], browser_events: [],
    assertion_failures: [], input: [], screenshots: [], snapshots: [],
  };
  record = row;
  async function page(startup = false) {
    let current;
    try {
      current = await evaluate(samplePage, 15_000);
    } catch (error) {
      if (startup && /context|no JSON value/i.test(error.message)) return null;
      throw error;
    }
    if (current?.href !== url.href) {
      if (startup) return null;
      throw new Error('Unexpected URL in live control lane');
    }
    if (current.dom_error || current.dom_progress === 'Error' || current.status?.error) {
      throw new Error(`Control page error: ${current.dom_error || current.status?.error || current.dom_progress}`);
    }
    const status = current.status;
    if (!status && startup) return null;
    if (!status || status.example !== example || status.shared_device !== true ||
        status.deterministic !== true || status.diagnostics?.device?.wgpu_backend !== 'BrowserWebGpu') {
      if (startup && status?.submitted_tick === 0 && status?.example === example) return null;
      throw new Error('Control page has invalid or wrong GPU status');
    }
    return current;
  }
  async function waitFor(label, predicate, limit, startup = false) {
    const deadline = performance.now() + limit;
    while (performance.now() < deadline) {
      const result = await page(startup);
      if (result && predicate(result)) return result;
      await sleep(160);
    }
    throw new Error(`${label} timeout`);
  }
  async function input(method, params) {
    const entry = { method, params, elapsed_ms: elapsed(row.started), ack_elapsed_ms: null };
    row.input.push(entry);
    await send(method, params);
    entry.ack_elapsed_ms = elapsed(row.started);
  }
  async function key(key, code, windowsVirtualKeyCode) {
    const binding = { key, code, windowsVirtualKeyCode };
    await input('Input.dispatchKeyEvent', { type: 'rawKeyDown', ...binding });
    await sleep(65);
    await input('Input.dispatchKeyEvent', { type: 'keyUp', ...binding });
  }
  const mouse = (type, x, y, extra) => input('Input.dispatchMouseEvent', { type, x, y, ...extra });
  async function clipShot(label, clip) {
    const reply = await send('Page.captureScreenshot', {
      format: 'png', clip, captureBeyondViewport: false,
    }, 20_000);
    const bytes = Buffer.from(reply.data, 'base64');
    if (bytes.length < 24 || bytes.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') {
      throw new Error('Invalid control capture PNG');
    }
    const filename = path.join(directory, `${label}.png`);
    await fs.writeFile(filename, bytes, { flag: 'wx' });
    const capture = { label, path: filename, sha256: sha256(bytes), bytes: bytes.length,
      dimensions: [bytes.readUInt32BE(16), bytes.readUInt32BE(20)] };
    row.screenshots.push(capture);
    return capture;
  }
  const physics = current => current?.status?.diagnostics?.physics;
  const tick = current => current?.status?.submitted_tick;
  const paused = current => physics(current)?.paused === true;
  try {
    const nav = await send('Page.navigate', { url: url.href }, 40_000);
    if (nav.errorText) throw new Error(nav.errorText);
    const initial = await waitFor('first solver tick', value => tick(value) >= 2, timeout, true);
    row.snapshots.push({ event: 'first solver tick', status: initial.status });
    const canvas = initial.canvas;
    if (!canvas || canvas.width < 200 || canvas.height < 200 || initial.visibility !== 'visible') {
      throw new Error('Canvas does not have a sufficiently large visible viewport');
    }
    const x = Math.round(canvas.x + canvas.width/2);
    const y = Math.round(canvas.y + canvas.height/2);
    await mouse('mouseMoved', x, y, { buttons: 0 });
    await mouse('mousePressed', x, y, { button: 'left', buttons: 1, clickCount: 1 });
    await mouse('mouseReleased', x, y, { button: 'left', buttons: 0, clickCount: 1 });
    if ((await page()).focus !== 'nexus-canvas') throw new Error('Real mouse input did not focus the canvas');
    await key(' ', 'Space', 32);
    await waitFor('Space pause', paused, 15_000);
    await sleep(700);
    const held = await page();
    await sleep(500);
    const stable = await page();
    if (!paused(held) || !paused(stable) || tick(held) !== tick(stable)) {
      throw new Error('Submitted tick did not hold while paused');
    }
    row.snapshots.push({ event: 'paused stable', status: stable.status });
    await key('n', 'KeyN', 78);
    const stepTick = tick(stable) + 1;
    await waitFor('one N step', current => paused(current) && tick(current) === stepTick, 15_000);
    await sleep(500);
    const afterStep = await page();
    if (!paused(afterStep) || tick(afterStep) !== stepTick) throw new Error('N step advanced more than one tick');
    row.snapshots.push({ event: 'one step', status: afterStep.status });

    const clip = { x: canvas.x + canvas.width * .24, y: canvas.y + canvas.height * .22,
      width: canvas.width * .52, height: canvas.height * .58, scale: 1 };
    let previousCamera = await clipShot('camera-before', clip);
    async function verifyCamera(name) {
      await sleep(500);
      const snapshot = await clipShot(`camera-after-${name}`, clip);
      const current = await page();
      if (previousCamera.sha256 === snapshot.sha256 || tick(current) !== stepTick || !paused(current)) {
        throw new Error(`${name} input did not visibly move the paused scene`);
      }
      row.snapshots.push({ event: `camera-${name}`, status: current.status });
      previousCamera = snapshot;
    }
    async function drag(button, buttons, dx, dy) {
      await mouse('mouseMoved', x, y, { buttons: 0 });
      await mouse('mousePressed', x, y, { button, buttons, clickCount: 1 });
      await sleep(80);
      for (const fraction of [.35, .7, 1]) {
        await mouse('mouseMoved', Math.round(x + dx * fraction), Math.round(y + dy * fraction), { button, buttons });
        await sleep(55);
      }
      await mouse('mouseReleased', x + dx, y + dy, { button, buttons: 0, clickCount: 1 });
    }
    await drag('left', 1, 75, 42);
    await verifyCamera('pan');
    if (slug === 'box-pile') {
      await drag('right', 2, -70, 35);
      await verifyCamera('orbit');
    }
    await mouse('mouseMoved', x, y, { buttons: 0 });
    await mouse('mouseWheel', x, y, { deltaX: 0, deltaY: -160, buttons: 0 });
    await verifyCamera('zoom');

    const hudClip = { x: canvas.x, y: canvas.y, width: canvas.width, height: canvas.height, scale: 1 };
    const shown = await clipShot('hud-before', hudClip);
    await key('h', 'KeyH', 72);
    await sleep(440);
    const hidden = await clipShot('hud-after', hudClip);
    if (shown.sha256 === hidden.sha256 || tick(await page()) !== stepTick) {
      throw new Error('H did not visibly toggle HUD at a fixed tick');
    }
    await key('h', 'KeyH', 72);
    await key(' ', 'Space', 32);
    const resumed = await waitFor('Space resume', current => !paused(current) && tick(current) > stepTick, 15_000);
    row.snapshots.push({ event: 'resumed', status: resumed.status });
  } catch (error) {
    row.assertion_failures.push(error.message);
  }
  noteBrowserErrors(row);
  row.pass = !row.assertion_failures.length;
  row.elapsed_ms = elapsed(row.started);
  delete row.started;
  record = null;
  await writeJson(path.join(directory, 'summary.json'), row);
  console.log(JSON.stringify({ label: row.label, pass: row.pass, assertion_failures: row.assertion_failures, elapsed_ms: row.elapsed_ms }));
  return row.pass;
}

let suiteStatus = 'pass';
let suiteError = null;
let closedOwnTarget = null;
try {
  // The attached socket is only the already listening local relay. A waiting
  // relay responds pending here; no operation starts a Chrome connection.
  if (createTarget) {
    ({ targetId } = await send('Target.createTarget', { url: 'about:blank', newWindow: true }));
    ownsTarget = true;
  }
  const { targetInfo } = await send('Target.getTargetInfo', { targetId });
  if (targetInfo.type !== 'page' || !(targetInfo.url === 'about:blank' || new URL(targetInfo.url).origin === base.origin)) {
    throw new Error('Provided target is outside the known gallery origin');
  }
  ({ sessionId } = await send('Target.attachToTarget', { targetId, flatten: true }));
  await send('Page.enable');
  await send('Runtime.enable');
  await send('Log.enable');
  await send('Page.bringToFront');
  for (const item of cases) {
    const passed = await runCase(item);
    suiteRows.push({ label: item.label, passed, artifact: path.join(item.dir, 'summary.json') });
    if (!passed) suiteStatus = 'fail';
  }
  if (controls) {
    for (const slug of ['box-pile', 'polyline']) {
      const passed = await runControls(slug);
      suiteRows.push({ label: `controls-${slug}`, passed, artifact: path.join(output, `controls-${slug}`, 'summary.json') });
      if (!passed) suiteStatus = 'fail';
    }
  }
} catch (error) {
  suiteError = error.message;
  suiteStatus = !sessionId && /waiting for the Chrome connection/i.test(error.message) ? 'pending' : 'fail';
} finally {
  if (sessionId) {
    try {
      await bounded('Target.detachFromTarget', relay.send('Target.detachFromTarget', { sessionId }), 5_000);
    } catch (error) {
      suiteError = [suiteError, error.message].filter(Boolean).join('; ');
      suiteStatus = 'fail';
    }
  }
  if (ownsTarget || (sessionId && env.NEXUS_CHROME_CLOSE_TARGET === '1')) {
    try {
      const reply = await bounded('Target.closeTarget', relay.send('Target.closeTarget', { targetId }), 5_000);
      closedOwnTarget = reply.success === true;
      if (!closedOwnTarget) throw new Error('Task target closure unconfirmed');
    } catch (error) {
      suiteError = [suiteError, error.message].filter(Boolean).join('; ');
      suiteStatus = 'fail';
    }
  }
  relay.close();
  await writeJson(resultPath, { revision, status: suiteStatus, error: suiteError, suite,
    deterministic_request: deterministic, elapsed_ms: elapsed(suiteStarted),
    created_task_target: ownsTarget, closed_task_target: closedOwnTarget, cases: suiteRows });
  process.exitCode = suiteStatus === 'pass' ? 0 : suiteStatus === 'pending' ? 3 : 1;
}
