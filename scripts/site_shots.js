// Fresh, clean screenshots of a live website for a promo (real UI, no logins).
// Usage: node site_shots.js <url> <outdir> [--sections "Text A|Text B"] [--paths "about|pricing"]     (paths from the top of the site)
// Writes per path: m_<slug>.png (phone 430x972 @2.5x = 1075x2430, matches a 520x1174 phone screen)
//                  d_<slug>.png (desktop 1440x900 @1.5x) and, for each --sections text, m_<slug>_<n>.png
//                  scrolled so that text sits near the top. Fixed popups/chat bubbles/cookie bars are removed.
// Also writes site.json: page <title>, og:image, every <img> src with natural size (to find hi-res originals).
const path = require('path'), fs = require('fs');
const KIT = path.resolve(__dirname, '..');
const { chromium } = require(path.join(KIT, 'tools', 'node_modules', 'playwright-core'));
const CHROME = require('./find_chrome.js')(), open = require('./open_page.js');
const [url, out] = process.argv.slice(2); if (!url || !out) { console.log('usage: node site_shots.js <url> <outdir> [--sections "A|B"] [--paths "a|b"]'); process.exit(1); }
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1].split('|').filter(Boolean) : []; };
const sections = arg('--sections'), paths = ['', ...arg('--paths').map(p => {
  p = p.replace(/^[a-z]:[\\/](?:.*[\\/])?(?:git|msys64|cygwin64)(?=[\\/])/i, '');   // Git Bash on Windows turns "/pricing" into "C:/Program Files/Git/pricing"
  if (/^[a-z]:[\\/]/i.test(p)) { console.error(`"${p}" is a Windows folder, not a page: write --paths "pricing|plan" without the first slash`); process.exit(1); }
  return /^https?:/.test(p) ? p : '/' + p.replace(/^\/+/, ''); })];
fs.mkdirSync(out, { recursive: true });
const clean = () => { for (const b of document.querySelectorAll('button')) { const t = (b.innerText || b.getAttribute('aria-label') || '').trim().toLowerCase(); if (['decline', 'reject all', 'reject', 'accept', 'got it', 'close', 'ok'].includes(t)) try { b.click(); } catch (e) {} }
  for (const el of document.querySelectorAll('body *')) { const s = getComputedStyle(el); if ((s.position === 'fixed' || s.position === 'sticky') && el.getBoundingClientRect().top > 150) el.style.display = 'none'; } };
async function settle(p) { await p.waitForTimeout(2500); const h = await p.evaluate(() => document.body.scrollHeight);
  for (let y = 0; y < h; y += 600) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(180); } await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(1200); }
(async () => {
  const b = await chromium.launch({ executablePath: CHROME, headless: true }); const info = {}; let bad = 0;
  for (const pth of paths) {
    const slug = (pth.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'home'), u = pth ? new URL(pth, url).href : new URL(url).href;
    shots: for (const [kind, vp, dpr, mob] of [['m', { width: 430, height: 972 }, 2.5, true], ['d', { width: 1440, height: 900 }, 1.5, false]]) {
      const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: dpr, isMobile: mob, hasTouch: mob }); const p = await ctx.newPage();
      try { await open(p, u); } catch (e) { console.error(`FAILED ${u}: ${e.message.split('\n')[0]} (no picture saved)`); bad++; await ctx.close(); break shots; }
      await settle(p); await p.evaluate(clean); await p.waitForTimeout(400);
      await p.screenshot({ path: path.join(out, `${kind}_${slug}.png`) });
      if (kind === 'm') {
        let n = 0; for (const t of sections) { n++;
          const y = await p.evaluate(t => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let x; while ((x = w.nextNode())) if (x.textContent.trim().startsWith(t)) return x.parentElement.getBoundingClientRect().top + scrollY; return -1; }, t);
          if (y < 0) { console.log('section not found:', t); continue; }
          await p.evaluate(y => scrollTo(0, y), y - 90); await p.waitForTimeout(1200); await p.evaluate(clean); await p.screenshot({ path: path.join(out, `m_${slug}_${n}.png`) }); }
        info[u] = await p.evaluate(() => ({ title: document.title, og: (document.querySelector('meta[property="og:image"]') || {}).content || null,
          imgs: [...document.images].map(i => [i.currentSrc, i.naturalWidth + 'x' + i.naturalHeight, (i.alt || '').slice(0, 50)]).filter(x => x[0]) }));
      }
      console.log('ok', kind, slug); await ctx.close();
    }
  }
  fs.writeFileSync(path.join(out, 'site.json'), JSON.stringify(info, null, 1)); await b.close(); if (bad) process.exitCode = 1;
})();
