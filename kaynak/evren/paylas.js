// Paylaşım görselleri (1200x630): projenin gerçek ekranlarını düz marka rengi üstünde fotoğraflar.
// Kullanım: node kaynak/evren/paylas.js http://localhost:8123   (playwright-core ve bir Chromium gerekir)
const { chromium } = require('playwright-core'); const path = require('path');
(async () => {
  let a = {}; try { const c = require('@sparticuz/chromium'); const C = c.default || c; a = { executablePath: await C.executablePath(), args: C.args }; } catch (e) {}
  const b = await chromium.launch(a), s = await b.newPage({ viewport: { width: 1200, height: 630 } }), kok = process.argv[2];
  const projeler = require('./veri/projeler.json').projeler.filter(p => !p.gizli).map(p => p.slug);
  for (const p of projeler.concat('projects')) {
    await s.goto(kok + '/projects/' + (p === 'projects' ? 'roveta' : p), { waitUntil: 'networkidle' });
    await s.evaluate(() => { const t = document.querySelector('.ev-tablo.enli'); document.body.innerHTML = ''; document.body.appendChild(t); t.classList.add('paylas'); });
    await s.waitForTimeout(150);
    await s.screenshot({ path: path.join(__dirname, '../../img/evren/paylas-' + p + '.jpg'), type: 'jpeg', quality: 84 });
  }
  await s.goto(kok + '/experiments', { waitUntil: 'networkidle' });
  await s.evaluate(() => { const c = document.querySelector('.nk.acilis'), k = document.createElement('div'); k.className = 'ev-paylas-nokta'; k.innerHTML = '<b>AI Experiment Lab</b>'; k.appendChild(c); document.body.innerHTML = ''; document.body.appendChild(k); });
  await s.waitForTimeout(1700);
  await s.screenshot({ path: path.join(__dirname, '../../img/evren/paylas-experiments.jpg'), type: 'jpeg', quality: 86 });
  await b.close();
})();
