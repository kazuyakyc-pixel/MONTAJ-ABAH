// Render montaj.html kepada MP4 (tanpa audio), bingkai demi bingkai.
// Guna: node render.js <output.mp4> [fps=30] [skala=1] [mula=0] [tamat=120] [pekerja=3]
// Pilih fail lain dengan HTML=montaj2.html (lalai: montaj.html).
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const path = require('path'), fs = require('fs');
const [out, fps = 30, skala = 1, mula = 0, tamat = 120, pekerja = 3] = process.argv.slice(2).map((v, i) => i ? Number(v) : v);
const url = 'file://' + path.resolve(__dirname, process.env.HTML || 'montaj.html');

async function segmen(browser, a, b, fail) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: skala });
  await page.goto(url); await page.evaluate(() => window.ready);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), fail]);
  const n0 = Math.round(a * fps), n1 = Math.round(b * fps);
  for (let n = n0; n < n1; n++) {
    await page.evaluate(t => window.render(t), n / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await page.close();
}

(async () => {
  const browser = await chromium.launch();
  const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'montaj-'));
  const panjang = (tamat - mula) / pekerja, fail = [];
  await Promise.all([...Array(pekerja)].map((_, i) => {
    const f = path.join(tmp, `s${i}.mp4`); fail.push(f);
    return segmen(browser, mula + i * panjang, mula + (i + 1) * panjang, f);
  }));
  await browser.close();
  fs.writeFileSync(path.join(tmp, 'senarai.txt'), fail.map(f => `file '${f}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'senarai.txt'), '-c', 'copy', out]);
  console.log('Siap:', out);
})();
