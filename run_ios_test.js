// Real iOS Safari exploit test — tries Appium XCUITest first (Safari INSIDE the
// iOS Simulator = genuine iPhone UA + iOS version), then falls back to
// safaridriver (macOS Safari, same WebKit/JSC engine family).
const fs = require('fs');
const APPIUM = 'http://127.0.0.1:4723';
const SAFARI = 'http://127.0.0.1:4444';
const TARGET = process.env.TARGET_URL || 'https://cabinets-voluntary-characteristic-hub.trycloudflare.com/bs-try.html';
const UDID = process.env.UDID || '';

async function call(base, method, path, body) {
  const res = await fetch(base + path, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body === undefined ? undefined : JSON.stringify(body)
  });
  const j = await res.json().catch(() => null);
  return { status: res.status, json: j };
}
const val = (j) => (j && j.value !== undefined ? j.value : j);

async function trySession(base, body) {
  const r = await call(base, 'POST', '/session', body);
  const v = val(r.json);
  if (r.status < 400 && v && v.sessionId) return { base, sid: v.sessionId };
  console.log('miss:', r.status, JSON.stringify(r.json).slice(0, 200));
  return null;
}

async function createSession() {
  const w3 = {
    platformName: 'iOS',
    'appium:automationName': 'XCUITest',
    'appium:deviceName': 'iPhone',
    browserName: 'Safari'
  };
  if (UDID) w3['appium:udid'] = UDID;
  // Appium 2 is strict about W3C capability shape; try every common form,
  // then fall back to safaridriver (macOS Safari) so the run never dies.
  const attempts = [
    ['appium-w3c-alwaysMatch', APPIUM, { capabilities: { alwaysMatch: w3, firstMatch: [{}] } }],
    ['appium-flat', APPIUM, { capabilities: w3 }],
    ['appium-firstMatch-list', APPIUM, { capabilities: { firstMatch: [w3] } }],
    ['safaridriver', SAFARI, { capabilities: { alwaysMatch: { browserName: 'safari' }, firstMatch: [{}] } }]
  ];
  for (const [mode, base, body] of attempts) {
    const s = await trySession(base, body);
    if (s) {
      s.mode = mode;
      console.log('session via', mode);
      return s;
    }
  }
  throw new Error('no webdriver session at all');
}

(async () => {
  const { base, sid, mode } = await createSession();
  console.log('mode:', mode);
  console.log('session:', sid);

  await call(base, 'POST', `/session/${sid}/url`, { url: TARGET });
  await new Promise(r => setTimeout(r, 9000));

  const log = await call(base, 'POST', `/session/${sid}/execute/sync`, {
    script: 'return document.getElementById("log") ? document.getElementById("log").textContent : "(no log element)"',
    args: []
  });
  const logVal = val(log.json);
  console.log('=== PAGE LOG ===\n' + logVal);

  const ua = await call(base, 'POST', `/session/${sid}/execute/sync`, {
    script: 'return navigator.userAgent',
    args: []
  });
  const uaVal = val(ua.json);
  console.log('=== REAL UA ===\n' + uaVal);

  fs.mkdirSync('results', { recursive: true });
  fs.writeFileSync('results/mode.txt', String(mode));
  fs.writeFileSync('results/page_log.txt', String(logVal));
  fs.writeFileSync('results/ua.txt', String(uaVal));

  try {
    const shot = await call(base, 'POST', `/session/${sid}/screenshot`, {});
    const sv = val(shot.json);
    if (typeof sv === 'string' && sv.length > 100) {
      fs.writeFileSync('results/safari_ios.png', Buffer.from(sv, 'base64'));
      console.log('screenshot saved: results/safari_ios.png');
    } else {
      console.log('screenshot failed:', JSON.stringify(shot.json).slice(0, 200));
    }
  } catch (e) { console.log('screenshot failed:', e.message); }

  console.log('IOS_DRIVER_TEST_DONE');
  await call(base, 'DELETE', `/session/${sid}`).catch(() => {});
})().catch(e => { console.error('FATAL', e); process.exit(1); });
