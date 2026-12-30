// Opens a page for site_shots.js and site_style.js. A page that does not load is an error; a page that never gets quiet (chat, ads) is fine.
module.exports = async (p, url) => {
  const r = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });   // wrong name, no internet, bad certificate: throws
  if (r && r.status() >= 400) throw new Error(`the site answered ${r.status()}`);
  await p.waitForLoadState('networkidle', { timeout: 30000 }).catch(() => {});
};
