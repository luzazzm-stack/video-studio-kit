// Read a website's REAL brand style so the video uses the site's own colours and font (never invent a palette).
// Usage: node site_style.js <url>
// Prints: most-used background colours (by painted area), text colours, border colours, font families + weights
// (by amount of text), CSS custom properties that hold colours, and the logo <img>/<svg> sources.
const path = require('path'), fs = require('fs');
const { chromium } = require(path.join(path.resolve(__dirname, '..'), 'tools', 'node_modules', 'playwright-core'));
const CHROME = require('./find_chrome.js')(), open = require('./open_page.js');
if (!process.argv[2]) { console.log('usage: node site_style.js <url>'); process.exit(1); }
(async () => {
  const b = await chromium.launch({ executablePath: CHROME, headless: true }); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  try { await open(p, process.argv[2]); } catch (e) { console.error(`FAILED ${process.argv[2]}: ${e.message.split('\n')[0]}`); await b.close(); process.exit(1); }
  const r = await p.evaluate(() => {
    const cnt = {}, fonts = {};
    for (const el of document.querySelectorAll('body *')) {
      const s = getComputedStyle(el), bb = el.getBoundingClientRect(), area = Math.min(bb.width * bb.height, 2e6); if (!area) continue;
      for (const [k, v] of [['bg', s.backgroundColor], ['text', s.color], ['border', s.borderTopWidth !== '0px' ? s.borderTopColor : null]]) {
        if (!v || v === 'rgba(0, 0, 0, 0)') continue; const key = k + ' ' + v; cnt[key] = (cnt[key] || 0) + (k === 'bg' ? area : (el.innerText || '').length); }
      if (el.innerText && el.children.length === 0) { const f = s.fontFamily.split(',')[0].replace(/"/g, '') + ' ' + s.fontWeight; fonts[f] = (fonts[f] || 0) + el.innerText.length; }
    }
    const vars = {}; const cs = getComputedStyle(document.documentElement);
    for (const sh of document.styleSheets) { try { for (const ru of sh.cssRules) if (ru.selectorText === ':root') for (const n of ru.style) if (n.startsWith('--')) vars[n] = cs.getPropertyValue(n).trim(); } catch (e) {} }
    const logos = [...document.querySelectorAll('img,svg')].filter(e => /logo/i.test((e.getAttribute('src') || '') + (e.getAttribute('alt') || '') + (e.getAttribute('class') || ''))).map(e => e.getAttribute('src') || '<inline svg>').slice(0, 5);
    return { colours: Object.entries(cnt).sort((a, b) => b[1] - a[1]).slice(0, 20), fonts: Object.entries(fonts).sort((a, b) => b[1] - a[1]).slice(0, 8),
      colourVars: Object.entries(vars).filter(([k, v]) => /#|rgb|hsl|oklch/.test(v)).slice(0, 30), logos };
  });
  console.log(JSON.stringify(r, null, 1)); await b.close();
})();
