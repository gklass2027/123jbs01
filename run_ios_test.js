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

async function createSession() {
  // 1) Appium XCUITest -> Safari inside the booted iOS Simulator
  const caps = {
    platformName: 'iOS',
    'appium:automationName': 'XCUITest',
    'appium:deviceName': 'iPhone',
    browserName: 'Safari'
  };
  if (UDID) caps['appium:udid'] = UDID;
  const r = await call(APPIUM, 'POST', '/session', { capabilities: caps });
  const v1 = val(r.json);
  if (r.status < 400 && v1 && v1.sessionId) {
    return { base: APPIUM, sid: v1.sessionId, mode: 'appium-xcuitest (iOS Simulator Safari)' };
  }
  console.log('appium session failed (' + r.status + '):', JSON.stringify(r.json).slice(0, 300));
  // 2) Fallback: safaridriver (macOS Safari)
  const r2 = await call(SAFARI, 'POST', '/session', {
    capabilities: { alwaysMatch: { browserName: 'safari' }, firstMatch: [{}] }
  });
  const v2 = val(r2.json);
  if (r2.status < 400 && v2 && v2.sessionId) {
    return { base: SAFARI, sid: v2.sessionId, mode: 'safaridriver (macOS Safari)' };
  }
  throw new Error('no webdriver session: ' + JSON.stringify(r2.json).slice(0, 300));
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
