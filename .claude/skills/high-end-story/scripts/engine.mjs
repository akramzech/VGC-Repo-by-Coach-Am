// Copy the drawing engine from the student's own copy of Paul J Lipsky's "cinematic" skill into a project,
// and set it up for this style (9:16, sound mix left as mixed). The engine is not part of this repo: see references/enjin.md.
// usage: node engine.mjs <project-folder>
import { existsSync, readFileSync, writeFileSync, copyFileSync, mkdirSync } from 'fs';
import { join, resolve, dirname } from 'path'; import { fileURLToPath } from 'url'; import os from 'os';
const P = resolve(process.argv[2] || '.'), here = dirname(fileURLToPath(import.meta.url));
const places = [process.env.CINEMATIC_SKILL, join(here, '../../cinematic'), join(os.homedir(), '.claude/skills/cinematic'), join(os.homedir(), '.agents/skills/cinematic')].filter(Boolean);
const E = places.find(p => existsSync(join(p, 'template/src/04_kit.js')));
if (!E) {
  console.error(`ENJIN LUKISAN BELUM ADA
1. Buka https://www.youtube.com/watch?v=LnNX_ZsTzxw (Paul J Lipsky, "Claude Now Creates Cinematic Animations").
2. Dalam description, muat turun "Bonus style skill" (percuma).
3. Unzip dan letak folder "cinematic" di sini: ${places.at(-2)}
4. Jalankan semula arahan ini.`); process.exit(1);
}
const T = join(E, 'template'); mkdirSync(join(P, 'src'), { recursive: true }); mkdirSync(join(P, 'audio'), { recursive: true });
for (const f of ['src/01_ink.js', 'src/02_paint.js', 'src/03_shapes.js', 'src/04_kit.js', 'src/99_main.js', 'audio/audiolib.py']) copyFileSync(join(T, f), join(P, f));
const edit = (f, pairs) => { let s = readFileSync(join(T, f), 'utf8');
  for (const [a, b] of pairs) { if (!s.includes(a)) { console.error(`Enjin ini versi lain: "${a}" tiada dalam ${f}. Semak fail itu dan betulkan scripts/engine.mjs.`); process.exit(1); } s = s.replaceAll(a, b); }
  writeFileSync(join(P, f), s); };
const LOUD = "'loudnorm=I=-16:TP=-1.5:LRA=11'";                       // cinema.py already sets the levels
edit('src/00_core.js', [['const W = 1920, H = 1080', 'const W = 1080, H = 1920']]);
edit('build.mjs', [['width="1920" height="1080"', 'width="1080" height="1920"'], [LOUD, "'anull'"]]);
edit('render.mjs', [[LOUD, "'anull'"]]);
console.log('enjin: ' + E);
