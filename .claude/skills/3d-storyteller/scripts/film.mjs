// node film.mjs <folder projek> <folder output> '{"id":1,"frames":[0],...}'   (dipanggil oleh bina.py)
// Pelayan tempatan + Chrome tanpa tetingkap dengan WebGPU. Library dimuat turun sekali dari jsDelivr dan disimpan dalam cache.
import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import os from "node:os";
import { createRequire } from "node:module";
const [ROOT, OUT, OPT] = process.argv.slice(2), H = os.homedir(), root = path.resolve(ROOT); fs.mkdirSync(OUT, { recursive: true });
const gagal = (m) => { console.error("RALAT: " + m); process.exit(3); };
const npx = path.join(H, ".npm/_npx"), pdir = process.env.PUPPETEER_CORE || (fs.existsSync(npx) ? fs.readdirSync(npx).map((d) => path.join(npx, d, "node_modules/puppeteer-core")).find((d) => fs.existsSync(path.join(d, "package.json"))) : null);
if (!pdir) gagal("puppeteer-core tiada. Jalankan sekali: npx --yes hyperframes@0.10.68 --version");
const pup = createRequire(import.meta.url)(pdir), puppeteer = pup.default || pup;
function chrome() {
  if (process.env.CHROME_PATH) return process.env.CHROME_PATH;
  const c = path.join(H, ".cache/hyperframes/chrome/chrome-headless-shell"), L = [], num = (d) => d.split("-").pop().split(".").map(Number);
  if (fs.existsSync(c)) for (const d of fs.readdirSync(c).filter((d) => /-\d/.test(d)).sort((a, b) => { const x = num(a), y = num(b); for (let i = 0; i < 4; i++) if (x[i] !== y[i]) return y[i] - x[i]; return 0; })) for (const e of fs.readdirSync(path.join(c, d))) for (const n of ["chrome-headless-shell", "chrome-headless-shell.exe"]) L.push(path.join(c, d, e, n));
  L.push("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "C:/Program Files/Google/Chrome/Application/chrome.exe"); return L.find((f) => fs.existsSync(f)) || gagal("Chrome tiada. Jalankan: npx --yes hyperframes@0.10.68 browser ensure");
}
const CACHE = path.join(H, ".cache/3d-storyteller/lib"); fs.mkdirSync(CACHE, { recursive: true });
async function cdn(u) { const f = path.join(CACHE, u.replace(/[^\w.-]/g, "_")); if (fs.existsSync(f)) return fs.readFileSync(f); const r = await fetch(u, { signal: AbortSignal.timeout(60000) }); if (!r.ok) throw new Error(r.status + " " + u); const b = Buffer.from(await r.arrayBuffer()), t = f + "." + process.pid; fs.writeFileSync(t, b); fs.renameSync(t, f); return b; }
const J = "/npm/", E = J + "three@0.188.0/", map = { imports: { three: E + "build/three.webgpu.js", "three/webgpu": E + "build/three.webgpu.js", "three/tsl": E + "build/three.tsl.js", "three/addons/": E + "examples/jsm/", "three/examples/jsm/": E + "examples/jsm/", "three-mesh-bvh": J + "three-mesh-bvh@0.10.1/src/index.js", "three-mesh-bvh/webgpu": J + "three-mesh-bvh@0.10.1/src/webgpu/index.js", "three-gpu-pathtracer": J + "three-gpu-pathtracer@0.0.31/src/index.js", "three-gpu-pathtracer/webgpu": J + "three-gpu-pathtracer@0.0.31/src/webgpu/index.js", "oidn-webgpu": J + "oidn-webgpu@0.6.0/+esm" } };
// tiga tampalan kecil supaya frame demi frame laju dan bentuk boleh dikemas kini terus dalam GPU
const tampal = { "WebGPUPathTracer.js": ["COMPLETE_CHECK_INTERVAL = 250", "COMPLETE_CHECK_INTERVAL = 25"], "webgpu/BVHComputeData.js": ["this._packedObjects = packedObjects;", "this._packedObjects = packedObjects; this._subtreeInfo = subtreeInfo;"], "OIDNDenoiser.js": ["scheduling: 'animation-frame'", "scheduling: 'event-loop'"] };
const html = `<!doctype html><script type="importmap">${JSON.stringify(map)}</script><body style="margin:0"><script type="module">window.go=async(o)=>{const x=await import("/kit/film.js");return await x.default(o)};window.ready=1</script>`;
const MIME = { ".js": "text/javascript", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp" };
const srv = http.createServer(async (q, r) => {
  const u = decodeURIComponent(q.url.split("?")[0]);
  if (q.method === "POST" && u.startsWith("/save/")) { const c = []; for await (const x of q) c.push(x); const f = path.join(OUT, path.basename(u)), t = f + "." + process.pid; fs.writeFileSync(t, Buffer.concat(c)); fs.renameSync(t, f); return r.end("ok"); }
  if (u === "/") { r.setHeader("content-type", "text/html"); return r.end(html); }
  if (u.startsWith("/npm/") || u.startsWith("/w/")) { try { let b = await cdn(u.startsWith("/npm/") ? "https://cdn.jsdelivr.net" + u : "https://media.githubusercontent.com/media/pissang/oidn-weights/master/" + u.slice(3)); for (const [k, [a, z]] of Object.entries(tampal)) if (u.endsWith(k)) b = b.toString().replace(a, z); r.setHeader("content-type", u.startsWith("/w/") ? "application/octet-stream" : u.endsWith(".wasm") ? "application/wasm" : "text/javascript"); return r.end(b); } catch (e) { console.log("MUAT TURUN GAGAL", e.message); r.statusCode = 502; return r.end(); } }
  const f = path.join(root, path.normalize(u)); if (!f.startsWith(root + path.sep) || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
  r.setHeader("content-type", MIME[path.extname(f).toLowerCase()] || "application/octet-stream"); r.setHeader("cache-control", "no-store"); fs.createReadStream(f).pipe(r);
}).listen(0, "127.0.0.1");
await new Promise((r) => srv.on("listening", r));
let b, kod = 0; const kill = setTimeout(() => { console.log("HAD MASA"); b?.process()?.kill("SIGKILL"); process.exit(2); }, +(process.env.MAX || 120) * 1000);
b = await puppeteer.launch({ executablePath: chrome(), headless: "shell", protocolTimeout: 3600e3, args: ["--enable-unsafe-webgpu", "--enable-features=WebGPU", ...(process.platform === "darwin" ? ["--use-angle=metal"] : []), "--enable-gpu", "--ignore-gpu-blocklist", "--js-flags=--max-old-space-size=12000"] });
try {
  const p = await b.newPage(); let n = 0;
  p.on("console", (m) => { const t = m.text(); if (["error", "warn"].includes(m.type()) && !/powerPreference|favicon|404/.test(t) && n++ < 12) console.log(`[${m.type()}]`, t.slice(0, 400)); else if (m.type() === "log" && n++ < 40) console.log(t.slice(0, 300)); });
  p.on("pageerror", (e) => console.log("RALAT KOD", e.message.slice(0, 900))); p.on("response", (r) => { if (r.status() >= 400 && !r.url().endsWith("favicon.ico")) console.log("TIADA", r.status(), new URL(r.url()).pathname); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.waitForFunction("window.ready");
  console.log(JSON.stringify(await p.evaluate((o) => window.go(o), JSON.parse(OPT || "{}"))));
} catch (e) { const L = (e.stack || e.message).split("\n"); console.log("RALAT " + [L[0], ...L.slice(1).filter((l) => /127\.0\.0\.1/.test(l) && !/npm\//.test(l)).map((l) => l.trim().replace(/http:\/\/127\.0\.0\.1:\d+/, ""))].join("\n").slice(0, 900)); kod = 1; } finally { clearTimeout(kill); b.process()?.kill("SIGKILL"); srv.close(); setTimeout(() => process.exit(kod), 100); }
