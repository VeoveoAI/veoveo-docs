// Qualification driver. Attach only to the builder-owned tab via the existing relay.
import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { setTimeout as sleep } from 'node:timers/promises';
import { connect } from '/Users/rozgo/VeoveoAI/tools/devtools-relay/client.mjs';

const env = process.env;
const base = new URL(env.NEXUS_CHROME_BASE_URL ?? 'http://127.0.0.1:8791/gallery-8e253f1/');
const targetId = env.NEXUS_CHROME_TARGET_ID;
const destination = env.NEXUS_CHROME_OUTPUT;
const mode = env.NEXUS_PULL_MODE ?? 'all';
const timeoutMs = Number(env.NEXUS_CHROME_TIMEOUT_MS ?? 480_000);
const settleTick = Number(env.NEXUS_PULL_SETTLE_TICK ?? 240);
const siteRoot = env.NEXUS_CHROME_SITE_ROOT;
const productUrl = new URL(env.NEXUS_PULL_PRODUCT_URL ?? 'box-pile/', base);
const traceUrl = env.NEXUS_PULL_TRACE_URL ? new URL(env.NEXUS_PULL_TRACE_URL, base) : null;
if (!targetId || !destination || !['production', 'trace', 'all'].includes(mode)
    || !['localhost', '127.0.0.1'].includes(base.hostname)
    || !Number.isSafeInteger(timeoutMs) || timeoutMs < 5_000
    || !Number.isSafeInteger(settleTick) || settleTick < 20
    || (mode !== 'production' && !traceUrl)) {
  throw new Error('Set NEXUS_CHROME_TARGET_ID, NEXUS_CHROME_OUTPUT, and NEXUS_PULL_TRACE_URL for trace/all.');
}
for (const url of [productUrl, traceUrl].filter(Boolean)) {
  if (url.origin !== base.origin || url.hash || !url.pathname.endsWith('/')) {
    throw new Error('Each case must be a directory on the base localhost origin');
  }
}
if (mode === 'all' && productUrl.pathname === traceUrl.pathname) {
  throw new Error('Product and instrumented diagnostic artifacts must have distinct paths');
}
await fs.mkdir(path.dirname(destination), { recursive: true });
await fs.mkdir(destination); // Refuse to overwrite or append to previous evidence.

const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const timeUs = () => Math.round((performance.timeOrigin + performance.now()) * 1000);
const digits = value => Number.isSafeInteger(value) && value >= 0;
const vec = (value, length) => Array.isArray(value) && value.length === length && value.every(Number.isFinite);
const failed = message => { throw new Error(message); };
const require = (condition, message) => { if (!condition) failed(message); };
const relay = await connect();
let sessionId;
let active;

async function bounded(label, promise, ms = 15_000) {
  let timer;
  try {
    return await Promise.race([
      promise,
      new Promise((_, reject) => { timer = setTimeout(() => reject(new Error(`${label} timeout after ${ms} ms`)), ms); }),
    ]);
  } finally {
    clearTimeout(timer);
  }
}
const send = (method, params = {}, ms) => bounded(method, relay.send(method, params, sessionId), ms);
async function evaluate(expression, ms) {
  const reply = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true }, ms);
  if (reply.exceptionDetails) failed(reply.exceptionDetails.exception?.description ?? reply.exceptionDetails.text);
  require(reply.result && Object.hasOwn(reply.result, 'value'), 'Runtime.evaluate gave no JSON value');
  return reply.result.value;
}

const pageExpression = `({
  href: location.href,
  visibility: document.visibilityState,
  focus: document.activeElement?.id ?? null,
  progress: document.querySelector('#progress')?.textContent ?? null,
  error: document.querySelector('#error')?.textContent.trim() ?? null,
  canvas: document.querySelector('#nexus-canvas')?.getBoundingClientRect().toJSON() ?? null,
  viewport: [innerWidth, innerHeight, devicePixelRatio],
  wall_us: Math.round((performance.timeOrigin + performance.now()) * 1000),
  resources: performance.getEntriesByType('resource').filter(e => e.name.includes('nexus_gallery')).map(e => ({
    url:e.name, transfer_bytes:e.transferSize, decoded_body_bytes:e.decodedBodySize, duration_ms:e.duration
  })),
  status: window.nexusGallery?.status?.() ?? null
})`;

relay.on(message => {
  if (!active || message.sessionId !== sessionId) return;
  const { method, params = {} } = message;
  if (!['Runtime.exceptionThrown', 'Runtime.consoleAPICalled', 'Log.entryAdded'].includes(method)) return;
  const detail = params.exceptionDetails;
  const text = params.entry?.text ?? detail?.exception?.description ?? detail?.text
    ?? params.args?.map(arg => arg.value ?? arg.description).join(' ') ?? null;
  const event = {
    method, text, wall_us: timeUs(), cdp_timestamp_ms: params.timestamp ?? params.entry?.timestamp ?? null,
    level: params.entry?.level ?? params.type ?? (detail ? 'error' : null),
    url: params.entry?.url ?? detail?.url ?? params.stackTrace?.callFrames?.[0]?.url ?? null,
  };
  active.console.push(event);
  const prefix = 'NEXUS_PULL_TRACE ';
  if (text?.startsWith(prefix)) {
    try {
      active.trace.push(JSON.parse(text.slice(prefix.length)));
    } catch (error) {
      active.faults.push(`trace JSON: ${error.message}`);
    }
  }
});

function scenarioUrl(source, label, params = {}) {
  const target = new URL(source);
  target.searchParams.set('deterministic', 'true');
  target.searchParams.set('fixed-per-frame', '1');
  target.searchParams.set('qualification-case', label);
  for (const [key, value] of Object.entries(params)) target.searchParams.set(key, String(value));
  return target;
}

async function page({ startup = false } = {}) {
  if (timeUs() > active.deadline_us) failed('case wall-clock deadline expired');
  let value;
  try {
    value = await evaluate(pageExpression);
  } catch (error) {
    if (startup && !active.page && /context|no JSON value/i.test(error.message)) {
      active.transient.push({ wall_us: timeUs(), error: error.message });
      return null;
    }
    throw error;
  }
  if (value.href !== active.url) {
    if (startup) return null;
    failed(`unexpected navigated page ${value.href}`);
  }
  active.page = value;
  require(!value.error && value.progress !== 'Error', `page error: ${value.error}`);
  if (value.status) {
    require(value.status.example === 'Box pile (4,000)', `wrong example: ${value.status.example}`);
    require(value.status.error === null, `Nexus error: ${JSON.stringify(value.status.error)}`);
    require(value.status.observation?.first_invalid_tick == null, 'Nexus physics audit reported an invalid tick');
  }
  return value;
}

async function until(label, test, ms = 12_000) {
  const deadline = Math.min(timeUs() + ms * 1000, active.deadline_us);
  while (timeUs() < deadline) {
    if (active.faults.length) failed(active.faults.join('; '));
    const result = await test();
    if (result) return result;
    await sleep(28);
  }
  failed(`${label} timeout`);
}

async function live(label, predicate, ms, startup = false) {
  return until(label, async () => {
    const value = await page({ startup });
    return value?.status && predicate(value.status, value) ? value : null;
  }, ms);
}

function logStatus(label, row) {
  active.milestones.push({ label, wall_us: timeUs(), page_wall_us: row.wall_us, status: row.status });
}

const paused = value => value?.diagnostics?.physics?.paused;
const tick = value => value.submitted_tick;
const spring = value => value.interaction?.spring;
async function input(label, method, params) {
  const row = { label, method, parameters: params, wall_us: timeUs(), acknowledged_us: null };
  active.input.push(row);
  await send(method, params);
  row.acknowledged_us = timeUs();
}

const keys = {
  Shift: { key: 'Shift', code: 'ShiftLeft', windowsVirtualKeyCode: 16 },
  Space: { key: ' ', code: 'Space', windowsVirtualKeyCode: 32 },
  N: { key: 'n', code: 'KeyN', windowsVirtualKeyCode: 78 },
};
async function key(name, type, modifiers = 0) {
  await input(`${name}-${type}`, 'Input.dispatchKeyEvent', {
    ...keys[name], type, modifiers, timestamp: timeUs() / 1e6,
  });
}
async function tap(name, modifiers = 0) {
  await key(name, 'rawKeyDown', modifiers);
  await sleep(65);
  await key(name, 'keyUp', modifiers);
}
async function mouse(label, type, point, { button = 'none', buttons = 0, modifiers = 0 } = {}) {
  await input(label, 'Input.dispatchMouseEvent', {
    type, x: point.x, y: point.y, button, buttons, modifiers, timestamp: timeUs() / 1e6,
    ...(type === 'mouseMoved' ? {} : { clickCount: 1 }),
  });
}
function pointIn(canvas, x, y) {
  require(canvas && canvas.width > 200 && canvas.height > 200, 'missing usable viewport');
  return { x: Math.round(canvas.x + x * canvas.width), y: Math.round(canvas.y + y * canvas.height) };
}
function takeTrace(targetTick) {
  return active.trace.find(row => row.tick === targetTick);
}

async function screenshot(name) {
  const screenshot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false }, 20_000);
  const png = Buffer.from(screenshot.data, 'base64');
  require(png.length >= 24 && png.subarray(0, 8).toString('hex') === '89504e470d0a1a0a'
    && png.toString('ascii', 12, 16) === 'IHDR', 'invalid Chrome PNG');
  const filename = path.join(active.directory, `${name}.png`);
  await fs.writeFile(filename, png, { flag: 'wx' });
  active.screenshots.push({
    path: filename, bytes: png.length, sha256: sha(png), width: png.readUInt32BE(16),
    height: png.readUInt32BE(20), wall_us: timeUs(), last_status_tick: active.page?.status?.submitted_tick ?? null,
  });
}

async function settle() {
  const ready = await live('WASM startup and first solver step', (status, row) =>
    status.ready === true && status.shared_device === true && status.deterministic === true
      && status.diagnostics?.device?.wgpu_backend === 'BrowserWebGpu'
      && tick(status) > 0 && row.visibility === 'visible', timeoutMs, true);
  logStatus('ready', ready);
  const focus = pointIn(ready.canvas, 0.52, 0.50);
  await mouse('enter-canvas', 'mouseMoved', focus);
  await mouse('focus-left-down', 'mousePressed', focus, { button: 'left', buttons: 1 });
  await mouse('focus-left-up', 'mouseReleased', focus, { button: 'left' });
  await live('canvas focus', (_, row) => row.focus === 'nexus-canvas');
  await live('settled minimum tick', status => tick(status) >= settleTick, timeoutMs);
  await tap('Space');
  const stopped = await live('pause', status => paused(status) === true && status.authored_tick === tick(status));
  const confirmed = await live('stable paused tick', status => paused(status) === true && tick(status) === tick(stopped.status));
  require(confirmed.status.active_bodies === 4001 && confirmed.status.active_colliders === 4001, 'wrong Box pile population');
  logStatus('settled', confirmed);
  await screenshot('settled');
  return confirmed;
}

async function acquire(settled) {
  const candidates = [[.50,.56],[.45,.57],[.55,.57],[.45,.49],[.55,.49],[.41,.60],[.59,.60],[.50,.65],[.36,.53],[.64,.53],[.50,.44]];
  if (env.NEXUS_PULL_PICK) {
    const chosen = env.NEXUS_PULL_PICK.split(',').map(Number);
    require(vec(chosen, 2) && chosen.every(n => n > .18 && n < .82), 'NEXUS_PULL_PICK requires two safe fractions');
    candidates.unshift(chosen);
  }
  // Exercise untouched sky and the fixed floor before grabbing from the settled pile.
  if (mode === 'production') candidates.unshift([.96,.04],[.95,.21]);
  let requests = settled.status.interaction?.pick_requests;
  require(digits(requests), 'gallery has no interaction status');
  for (const [x, y] of candidates) {
    const position = pointIn(settled.canvas, x, y);
    await mouse('move-to-candidate', 'mouseMoved', position);
    await key('Shift', 'rawKeyDown', 8);
    await mouse('shift-left-down', 'mousePressed', position, { button: 'left', buttons: 1, modifiers: 8 });
    const row = await live('GPU pick completion', status => {
      require(paused(status) === true && tick(status) === tick(settled.status), 'physics changed during paused GPU pick');
      return status.interaction?.pick?.request_id > requests;
    }, 30_000);
    const pick = row.status.interaction.pick;
    logStatus('pick-' + pick.outcome, row);
    requests = pick.request_id;
    if (pick.outcome === 'hit') {
      require(pick.sampled_tick === tick(settled.status) && pick.requested_after_tick === tick(settled.status),
        'pick was not sampled from the paused solver tick');
      require(pick.hit?.request_id === requests && /^\d+$/.test(pick.hit.entity)
        && vec(pick.hit.local_point, 3) && vec(pick.hit.world_point, 3) && pick.hit.distance > 0,
      'invalid dynamic pick identity or position');
      require(row.status.interaction.pick_readback_bytes === 48 * row.status.interaction.pick_completions,
        'primitive pick did not use one 48-byte result per completed ray');
      return { position, fractions: [x, y], pick };
    }
    await mouse('release-unsuitable-candidate', 'mouseReleased', position, { button: 'left', modifiers: 8 });
    await key('Shift', 'keyUp');
    require(['fixed', 'miss'].includes(pick.outcome), `unexpected pick ${pick.outcome}`);
  }
  failed('no dynamic body hit at any bounded candidate location');
}

function pullTargets(settled, hit) {
  const [x, y] = hit.fractions;
  const sign = hit.pick.hit.world_point[0] + hit.pick.hit.world_point[1] > 0 ? -1 : 1;
  return [
    pointIn(settled.canvas, x + 0.10 * sign, y + 0.05),
    pointIn(settled.canvas, x + 0.20 * sign, y + 0.09),
    pointIn(settled.canvas, x + 0.14 * sign, y + 0.18),
  ];
}
const moveHeld = position => mouse('shift-left-drag', 'mouseMoved', position, { buttons: 1, modifiers: 8 });
async function release(position) {
  await mouse('shift-left-up', 'mouseReleased', position, { button: 'left', modifiers: 8 });
  await key('Shift', 'keyUp');
}
function assertSpring(status, hit) {
  const held = spring(status);
  require(held?.entity === hit.pick.hit.entity && held.request_id === hit.pick.request_id
    && held.created_tick === hit.pick.hit.created_tick && JSON.stringify(held.local_point) === JSON.stringify(hit.pick.hit.local_point)
    && vec(held.target, 3) && digits(held.first_applied_tick) && held.first_applied_tick > hit.pick.sampled_tick
    && digits(held.last_applied_tick) && held.last_applied_tick >= held.first_applied_tick && held.applied_ticks > 0,
  'missing or misattributed point spring');
  return held;
}

async function singleStep(previous, modifiers) {
  await tap('N', modifiers);
  const state = await live('single fixed tick', status => tick(status) >= previous + 1);
  require(tick(state.status) === previous + 1 && paused(state.status) === true && state.status.authored_tick === previous + 1,
    `single input advanced ${previous} → ${tick(state.status)}`);
  await until(`trace at exact tick ${previous + 1}`, () => takeTrace(previous + 1), 18_000);
  return state;
}

async function production(settled, hit, targets) {
  await tap('Space', 8);
  const grabbed = await live('spring first applied', status => spring(status)?.request_id === hit.pick.request_id);
  const first = assertSpring(grabbed.status, hit);
  logStatus('first-applied', grabbed);
  for (const [index, point] of targets.slice(0, 2).entries()) {
    await moveHeld(point);
    const goal = first.first_applied_tick + (index + 1) * 18;
    const moved = await live('continuous drag', status => tick(status) >= goal && spring(status)?.last_applied_tick >= goal);
    logStatus('drag', moved);
  }
  await release(targets[1]);
  const released = await live('spring released', status => digits(spring(status)?.released_tick));
  const last = assertSpring(released.status, hit);
  require(last.released_tick === last.last_applied_tick + 1, 'nonconsecutive release tick');
  logStatus('released', released);
  await live('motion after release', status => tick(status) >= last.released_tick + 20);
  await tap('Space');
  const final = await live('final pause', status => paused(status) === true && tick(status) === status.authored_tick);
  require(spring(final.status).applied_ticks === last.applied_ticks, 'spring continued after release');
  const poses = [grabbed, ...active.milestones.filter(row => row.label === 'drag').map(row => ({status: row.status})), released, final]
    .flatMap(row => row.status.observation?.poses ?? []).filter(pose => pose.entity === hit.pick.hit.entity && vec(pose.translation, 3));
  require(poses.length >= 2 && new Set(poses.map(pose => JSON.stringify(pose.translation))).size > 1,
    'selected body motion not captured in bounded product poses');
  logStatus('final', final);
  await screenshot('released');
}

async function instrumented(settled, hit, targets) {
  const start = tick(settled.status);
  let current = start;
  const step = async modifiers => {
    const result = await singleStep(current, modifiers);
    current = tick(result.status);
    return result;
  };
  const grabbed = await step(8);
  assertSpring(grabbed.status, hit);
  logStatus('first-applied', grabbed);
  const baseline = new Set(takeTrace(current).contact_slots);
  const stages = [18, 24, 16];
  for (const [index, target] of targets.entries()) {
    await moveHeld(target);
    for (let count = 0; count < stages[index]; count += 1) {
      const status = await step(8);
      assertSpring(status.status, hit);
      if (count === 0 || count + 1 === stages[index]) logStatus('drag', status);
    }
    if (active.trace.some(row => row.contact_slots.some(slot => slot !== 0 && !baseline.has(slot)))) break;
  }
  await screenshot('held');
  const lastMove = active.input.findLast(row => row.label === 'shift-left-drag').parameters;
  await release(lastMove);
  const released = await step(0);
  const last = assertSpring(released.status, hit);
  require(last.released_tick === current && last.last_applied_tick + 1 === current, 'incorrect exact release tick');
  logStatus('released', released);
  let final = released;
  for (let count = 0; count < 16; count += 1) final = await step(0);
  require(spring(final.status).applied_ticks === last.applied_ticks, 'spring continued after release');
  logStatus('final', final);
  await screenshot('released');
  const trace = active.trace.filter(row => row.tick > start && row.tick <= current);
  const slot = trace[0]?.selected;
  require(trace.length === current - start && digits(slot) && slot !== 0
    && trace.every(row => row.selected === slot && row.sampled_bodies.some(body => body.entity === hit.pick.hit.entity
      && body.slot === slot && vec(body.p, 3) && vec(body.q, 4) && vec(body.v, 3) && vec(body.w, 3))),
  'trace did not preserve full exact tick or actor identity');
  const partners = [...new Set(trace.flatMap(row => row.contact_slots))].sort((a, b) => a - b);
  const checkpoints = trace.map(row => row.tick);
  active.control = {
    selected_slot: slot, observed_contact_slots: partners,
    first_applied_tick: last.first_applied_tick, released_tick: last.released_tick, checkpoints,
  };
  return active.control;
}

async function noInput(control) {
  const terminal = control.checkpoints.at(-1);
  const complete = await live('unpulled exact control complete', value => value.complete === true, timeoutMs, true);
  const status = complete.status;
  require(status.shared_device === true && status.deterministic === true
    && status.authored_tick === terminal && status.target_tick === terminal && tick(status) === terminal
    && status.interaction.pick_requests === 0 && status.interaction.spring === null
    && JSON.stringify(status.checkpoints.map(row => row.tick)) === JSON.stringify(control.checkpoints)
    && status.checkpoints.every(row => row.observation?.tick === row.tick && row.observation?.first_invalid_tick === null),
  'unpulled control was not an exact, interaction-free repeat');
  await until('matched GPU diagnostic trace', () => {
    return control.checkpoints.every(target => takeTrace(target)?.selected === control.selected_slot);
  }, 20_000);
  logStatus('control-complete', complete);
  await screenshot('control');
}

const shaderError = /unresolved import|no shader registered|shader (?:error|module.*invalid|compilation.*fail)|failed to (?:compile|process|load).*shader|wgpu validation|validation error|error while parsing wgsl|error.*pipeline/i;
async function identify(url) {
  if (!siteRoot) return null;
  const root = path.resolve(siteRoot);
  function localPath(asset) {
    require(asset.origin === base.origin && asset.pathname.startsWith(base.pathname),
      'artifact URL outside staged gallery');
    const source = path.resolve(root, asset.pathname.slice(base.pathname.length));
    require(source.startsWith(`${root}${path.sep}`), 'artifact path outside package root');
    return source;
  }
  const htmlUrl = new URL('index.html', url);
  const html = await fs.readFile(localPath(htmlUrl), 'utf8');
  const bundle = html.match(/data-bundle="([^"]+)"/)?.[1] ?? './nexus_gallery.js';
  const javascript = new URL(bundle, url);
  const wasm = new URL('nexus_gallery_bg.wasm', javascript);
  return await Promise.all([htmlUrl, javascript, wasm].map(async asset => {
    const filename = localPath(asset);
    const bytes = await fs.readFile(filename);
    return { url: asset.href, path: filename, bytes: bytes.length, sha256: sha(bytes) };
  }));
}
async function runCase(label, url, run) {
  const directory = path.join(destination, label);
  await fs.mkdir(directory);
  const started = timeUs();
  active = { label, url: url.href, directory, started_us: started, deadline_us: started + timeoutMs * 1_000,
    page: null, input: [], transient: [], console: [], trace: [], milestones: [], screenshots: [], faults: [] };
  const record = active;
  let result;
  try {
    record.artifacts = await identify(url);
    record.revision = env.NEXUS_CHROME_REVISION;
    const nav = await send('Page.navigate', { url: url.href }, 40_000);
    require(!nav.errorText, `navigation: ${nav.errorText}`);
    result = await run();
  } catch (error) {
    record.faults.push(error.message);
    try { await screenshot('failure'); } catch (failure) { record.faults.push(`failure capture: ${failure.message}`); }
  }
  record.finished_us = timeUs();
  record.shader_errors = record.console.filter(row => shaderError.test(row.text ?? ''));
  record.console_errors = record.console.filter(row =>
    (row.level === 'error' || row.method === 'Runtime.exceptionThrown'
      || /%cERROR%c|NEXUS_PULL_ERROR/.test(row.text ?? '')) && !/\bfavicon\.ico\b/.test(row.url ?? ''));
  if (record.shader_errors.length || record.console_errors.length) record.faults.push('browser shader, console or runtime error');
  record.pass = record.faults.length === 0;
  await fs.writeFile(path.join(directory, 'summary.json'), JSON.stringify(record, null, 2) + '\n', { flag: 'wx' });
  console.log(JSON.stringify({ label, pass: record.pass, elapsed_ms: (record.finished_us - started) / 1000,
    input_events: record.input.length, trace_frames: record.trace.length, faults: record.faults }));
  if (!record.pass) process.exitCode = 1;
  active = null;
  return record.pass ? result : null;
}
try {
  const { targetInfo } = await send('Target.getTargetInfo', { targetId });
  require(targetInfo?.type === 'page'
    && (targetInfo.url === 'about:blank' || new URL(targetInfo.url).origin === base.origin),
  'Target is outside the owned task origin');
  ({ sessionId } = await send('Target.attachToTarget', { targetId, flatten: true }));
  await send('Page.enable');
  await send('Runtime.enable');
  await send('Log.enable');
  await send('Page.bringToFront');
  const pull = diagnostic => async () => {
    const settled = await settle();
    const hit = await acquire(settled);
    const targets = pullTargets(settled, hit);
    return diagnostic ? instrumented(settled, hit, targets) : production(settled, hit, targets);
  };
  if (mode !== 'trace') await runCase('production', scenarioUrl(productUrl, 'production'), pull(false));
  if (mode !== 'production') {
    const match = await runCase('instrumented', scenarioUrl(traceUrl, 'instrumented', { 'qual-trace': 1 }), pull(true));
    if (match) {
      const checkpoints = match.checkpoints.join(',');
      await runCase('no-input', scenarioUrl(traceUrl, 'no-input', {
        'probe-ticks': checkpoints,
        'qual-trace': 1,
        'qual-watch': match.selected_slot,
        'qual-extra': match.observed_contact_slots.join(','),
        'qual-from': match.checkpoints[0],
        'qual-until': match.checkpoints.at(-1),
      }), () => noInput(match));
    }
  }
} finally {
  if (sessionId) {
    try { await bounded('Target.detachFromTarget', relay.send('Target.detachFromTarget', { sessionId }), 5_000); }
    catch (error) { console.error(error.message); process.exitCode = 1; }
  }
  relay.close();
}
