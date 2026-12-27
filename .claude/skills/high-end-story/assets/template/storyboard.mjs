// one still per beat from the real composition -> numbered, labelled sheets + STORYBOARD.md
import { createRequire } from 'module'; import { readFileSync, writeFileSync, mkdirSync } from 'fs'; import { resolve } from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');
const F = JSON.parse(readFileSync('storyboard/storyboard.json', 'utf8'));
const slug = (JSON.parse(readFileSync('src/beats.json','utf8')).title || 'animation').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/(^-|-$)/g,'');
const b = await chromium.launch(), p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.goto(`file://${resolve(`build/${slug}.html`)}?render=1`); await p.waitForFunction(() => window.__ready === true, null, { timeout: 120000 });
mkdirSync('storyboard/frames', { recursive: true });
for (const f of F.frames) { const d = await p.evaluate(t => { renderAt(t); return document.getElementById('c').toDataURL('image/jpeg', .92); }, f.t); f.src = d; writeFileSync(`storyboard/frames/${String(f.n).padStart(2,'0')}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;'), mmss = t => `0:${String(Math.floor(t)).padStart(2,'0')}`;
const per = 8, pages = Math.ceil(F.frames.length / per);
const s = await b.newPage({ viewport: { width: 1600, height: 1400 } });
for (let i = 0; i < pages; i++) {
  await s.setContent(`<style>body{margin:0;background:#15111c;color:#f3ead8;font:20px/1.35 -apple-system,sans-serif;padding:22px}h1{font-size:28px;margin:0 0 16px;color:#ffd25e}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}img{width:100%;display:block;border-radius:8px}b{color:#ffd25e}.v{color:#b9adc9;font-size:17px;margin-top:4px}</style>
  <h1>${esc(F.title)} · storyboard v${F.version} · ${i+1}/${pages}</h1><div class="g">${F.frames.slice(i*per,(i+1)*per).map(f => `<div><img src="${f.src}" style="${f.changed ? 'outline:6px solid #ffd25e' : ''}"><div><b>${f.changed ? 'DIUBAH · ' : ''}${f.n} · ${mmss(f.t)}</b> ${esc(f.line)}</div><div class="v">${esc(f.visual)}</div></div>`).join('')}</div>`);
  await s.screenshot({ path: `storyboard/storyboard_v${F.version}_p${i+1}.jpg`, fullPage: true, type: 'jpeg', quality: 88 });
}
await b.close();
writeFileSync('STORYBOARD.md', `# ${F.title} (storyboard v${F.version})\n\n| # | Masa | VO | Visual |\n|---|---|---|---|\n` + F.frames.map(f => `| ${f.n} | ${mmss(f.t)} | ${f.line} | ${f.visual} |`).join('\n') + '\n');
console.log(pages, 'sheets', errs.length ? 'ERRORS ' + errs.join(' | ') : 'no page errors');
