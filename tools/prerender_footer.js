// Writes the runtime-built navigation and footer (js/site-upgrade.js) into the static HTML of every inner page, so that
// crawlers that do not run JavaScript see the same links. Run with the local server up on :8195.
const { chromium } = require('playwright'); const fs = require('fs'); const { execSync } = require('child_process');
const pages = execSync("git ls-files -co --exclude-standard '*.html' | grep -v '^tools/' | grep -v 'index.html$\\|french-accountant-paris.html\\|logos.html\\|proposition-interactive'").toString().trim().split('\n').filter(f => !/^(index|blog\/index)\.html$/.test('') );
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage(); let n = 0;
  for (const f of execSync("git ls-files -co --exclude-standard '*.html'").toString().trim().split('\n')) {
    if (/^tools\/|^(index|french-accountant-paris|logos|proposition-interactive)\.html$/.test(f)) continue;
    let s = fs.readFileSync(f, 'utf8'); const m = s.match(/<footer class="footer"[^>]*>[\s\S]*?<\/footer>/); if (!m) continue;
    await p.goto('http://localhost:8195/' + f, { waitUntil: 'load' }); await p.waitForFunction(() => document.querySelector('.footer[data-footer="v6"]'), null, { timeout: 8000 }).catch(() => {});
    let html = await p.evaluate(() => { const e = document.querySelector('.footer[data-footer="v6"]'); return e ? e.outerHTML : null; });
    if (!html) { console.log('PAS DE FOOTER v5', f); continue; }
    html = html.replace(/ data-rb-[\w-]+="[^"]*"/g, '').replace(/ style=""/g, '');
    s = s.replace(m[0], () => html);
    const nm = s.match(/<nav class="nav" id="nav"[^>]*>[\s\S]*?<\/nav>/);
    if (nm) { let nv = await p.evaluate(() => { const e = document.getElementById('nav'); return e ? e.outerHTML : null; }); if (nv) { nv = nv.replace(/ data-rb-[\w-]+="[^"]*"/g, '').replace(/ style=""/g, '').replace(/ class="nav([^"]*)"/, ' class="nav$1"'); s = s.replace(nm[0], () => nv); } }
    fs.writeFileSync(f, s); n++;
  }
  console.log('footers statiques écrits:', n); await b.close();
})();
