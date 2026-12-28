// Shared Chrome/Chromium lookup for the node scripts. Mirrors find_chrome() in setup/doctor.py.
// Usage: const CHROME = require('./find_chrome.js')();   // throws a clear error if no browser is found
const fs = require('fs'), path = require('path'), os = require('os');
const onPath = n => { for (const d of (process.env.PATH || '').split(path.delimiter)) { if (!d) continue; const p = path.join(d, n); if (fs.existsSync(p)) return p; } return null; };
module.exports = function findChrome() {
  const env = process.env.CHROME_PATH; if (env && fs.existsSync(env)) return env;
  const c = [];
  if (process.platform === 'win32') {
    for (const r of [process.env.ProgramFiles, process.env['ProgramFiles(x86)'], process.env.LOCALAPPDATA]) if (r) c.push(path.join(r, 'Google', 'Chrome', 'Application', 'chrome.exe'));
  } else if (process.platform === 'darwin') {
    for (const b of ['/Applications', path.join(os.homedir(), 'Applications')]) c.push(path.join(b, 'Google Chrome.app', 'Contents', 'MacOS', 'Google Chrome'));
  } else {
    for (const n of ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser']) c.push(onPath(n));
    c.push('/snap/bin/chromium');
  }
  const found = c.find(p => p && fs.existsSync(p)); if (found) return found;
  throw new Error('Google Chrome / Chromium not found. Run the setup (setup/install.ps1 on Windows, setup/install.sh on macOS/Linux) or set CHROME_PATH to the browser executable.');
};
