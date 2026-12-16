// Ambil tangkapan skrin pada masa tertentu untuk semakan pantas: node snap.js <folder> t1 t2 ...
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [dir, ...ts] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.resolve(__dirname, process.env.HTML || 'montaj.html')); await p.evaluate(() => window.ready);
  for (const t of ts) { await p.evaluate(t => window.render(t), Number(t)); await p.screenshot({ path: `${dir}/t${t}.jpg`, type: 'jpeg', quality: 70 }); }
  await b.close();
})();
