import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { setTimeout as sleep } from 'node:timers/promises';
import { connect } from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';

const base = new URL(process.env.NEXUS_CHROME_BASE_URL ?? 'http://127.0.0.1:8791/gallery/');
const output = '/tmp/nexus-bevy-baselines-2026-12-02/validate-9473/chrome-exact';
const targetId = process.env.NEXUS_CHROME_TARGET_ID;
const timeout = Number(process.env.NEXUS_CHROME_TIMEOUT_MS ?? 480_000);
const siteRoot = process.env.NEXUS_CHROME_SITE_ROOT;
const defaults = {
  'dynamic-insertion': ['Dynamic insertion', '1,2,3,999,1000'],
  'box-pile': ['Box pile (4,000)', '1,60,240,600'],
  joints: ['Joints (multibody)', '1,60,120,300'],
  'sand-emitter': ['Sand emitter', '1,11,21,1381,1391'],
  'dam-break': ['Dam break', '1,60,120,240,300,600'],
  'joint-lattice': ['Joint lattice (64 × 64)', '1,60,120'],
};
const explicit = process.argv.slice(2);
if (!targetId || !Number.isSafeInteger(timeout) || timeout < 1_000 || explicit.length % 2) {
  throw new Error('Set NEXUS_CHROME_TARGET_ID to the owned task tab. Optional arguments are label URL pairs.');
}
const pairs = explicit.length
  ? explicit.filter((_, index) => index % 2 === 0).map((label, index) => [label, new URL(explicit[2 * index + 1], base)])
  : Object.entries(defaults).map(([label, [, ticks]]) => [label, new URL(`${label}/?probe-ticks=${ticks}&fixed-per-frame=4`, base)]);
const cases = pairs.map(([label, url]) => {
  const slug = url.pathname.split('/').filter(Boolean).at(-1);
  const example = defaults[slug]?.[0];
  const tickList = url.searchParams.get('probe-ticks') ?? '';
  const ticks = tickList.split(',').map(Number);
  if (!/^[a-z0-9][a-z0-9-]*$/.test(label) || !example || !['localhost', '127.0.0.1'].includes(url.hostname)
      || url.origin !== base.origin || url.hash || !/^\d+(?:,\d+)*$/.test(tickList)
      || ticks.some((tick, index) => !Number.isSafeInteger(tick) || tick <= (ticks[index - 1] ?? 0))) {
    throw new Error(`Invalid case ${label} ${url}`);
  }
  return { label, example, url, ticks, dir: path.join(output, label) };
});
if (new Set(cases.map(item => item.label)).size !== cases.length) throw new Error('Labels must be unique');
await fs.mkdir(output, { recursive: true });
for (const item of cases) {
  try {
    await fs.access(item.dir);
    throw new Error(`${item.dir} already exists. Choose a new label to preserve the previous attempt.`);
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
  }
}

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

const relay = await connect();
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
  visibility: document.visibilityState,
  canvas: document.querySelector('canvas')?.getBoundingClientRect().toJSON() ?? null,
  canvas_pixels: [...document.querySelectorAll('canvas')].map(canvas => [canvas.width, canvas.height]),
  viewport: [innerWidth, innerHeight, devicePixelRatio],
  time_origin_ms: performance.timeOrigin,
  resources: performance.getEntriesByType('resource').filter(row => /nexus_gallery\.(js|wasm)$|nexus_gallery_bg\.wasm$/.test(new URL(row.name).pathname)).map(row => ({
    url: row.name, initiator: row.initiatorType, start_ms: row.startTime,
    duration_ms: row.duration, transfer_bytes: row.transferSize,
    encoded_body_bytes: row.encodedBodySize, decoded_body_bytes: row.decodedBodySize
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
  for (const field of ['authored_tick', 'submitted_tick', 'target_tick']) {
    if (status[field] !== terminal) faults.push(`${field}=${status[field]} instead of ${terminal}`);
  }
  const rows = status.checkpoints;
  if (!Array.isArray(rows) || rows.length !== ticks.length
      || rows.some((row, index) => row.tick !== ticks[index] || row.observation?.tick !== ticks[index])) {
    faults.push('checkpoint receipts or observations do not exactly match requested ticks');
  } else if (rows.some(row => row.observation.first_invalid_tick !== null
      || !(row.observation.readback_bytes > 0))) {
    faults.push('invalid simulation audit or missing readback bytes');
  }
  const capture = status.capture;
  if (capture?.tick !== terminal || !(capture.width > 0 && capture.height > 0)
      || capture.rgba_bytes !== capture.width * capture.height * 4) {
    faults.push('missing or invalid exact-tick Bevy framebuffer capture');
  }
  return faults;
}

async function diskAssets(item) {
  if (!siteRoot) return null;
  const root = path.resolve(siteRoot);
  const directory = path.resolve(root, `.${item.url.pathname}`);
  if (!directory.startsWith(`${root}${path.sep}`)) throw new Error('Asset directory escaped site root');
  return Promise.all(['index.html', 'nexus_gallery.js', 'nexus_gallery_bg.wasm'].map(async filename => {
    const source = path.join(directory, filename);
    const bytes = await fs.readFile(source);
    return { path: source, bytes: bytes.length, sha256: sha256(bytes) };
  }));
}

function samePage(page, item) {
  return page?.href === item.url.href;
}

async function runCase(item) {
  await fs.mkdir(item.dir);
  record = {
    label: item.label, requested_url: item.url.href, ticks: item.ticks,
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

    while (elapsed(row.started) < timeout) {
      await sleep(350);
      let page;
      try {
        page = await evaluate(samplePage, Math.min(15_000, Math.max(1_000, timeout - elapsed(row.started))));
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
      throw new Error(`timed out after ${timeout}ms during ${stage}`);
    }
    row.assertion_failures.push(...terminalErrors(row.status, item.ticks));
  } catch (error) {
    row.assertion_failures.push(error.message);
  }
  try {
    row.local_artifacts = await diskAssets(item);
  } catch (error) {
    row.assertion_failures.push(`asset identification: ${error.message}`);
  }
  try {
    const shot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false }, 20_000);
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

  row.shader_diagnostics = row.browser_events.filter(event =>
    /unresolved import|no shader registered|shader (?:error|module.*invalid|compilation.*fail)|failed to (?:compile|process|load).*shader|wgpu validation|validation error|error while parsing wgsl|error.*pipeline/i.test(event.text ?? ''));
  row.console_errors = row.browser_events.filter(event =>
    (event.level === 'error' || event.method === 'Runtime.exceptionThrown' || /%cERROR%c/.test(event.text ?? ''))
    && !/\bfavicon\.ico\b/.test(event.url ?? ''));
  if (row.shader_diagnostics.length) row.assertion_failures.push('shader or pipeline diagnostics');
  if (row.console_errors.length) row.assertion_failures.push('browser console or runtime errors');
  row.elapsed_ms = elapsed(row.started);
  row.finished_utc = new Date().toISOString();
  row.status_sha256 = row.status === null ? null : sha256(JSON.stringify(row.status));
  delete row.started;
  delete row.page?.status;
  row.pass = row.assertion_failures.length === 0;
  record = null;
  await fs.writeFile(path.join(item.dir, 'summary.json'), JSON.stringify(row, null, 2) + '\n', { flag: 'wx' });
  console.log(JSON.stringify({ label: item.label, pass: row.pass, elapsed_ms: row.elapsed_ms, tick: row.status?.submitted_tick, timings: row.timing_ms, assertion_failures: row.assertion_failures }));
  return row.pass;
}

try {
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
    if (!(await runCase(item))) process.exitCode = 1;
  }
} finally {
  if (sessionId) {
    try {
      await bounded('Target.detachFromTarget', relay.send('Target.detachFromTarget', { sessionId }), 5_000);
    } catch (error) {
      console.error(error.message);
      process.exitCode = 1;
    }
  }
  relay.close();
}
