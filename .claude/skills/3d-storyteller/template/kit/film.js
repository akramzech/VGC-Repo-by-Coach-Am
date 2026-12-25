// render frame untuk satu babak. Kod babak datang dari /babak.js projek
import { THREE, makeRenderer } from "./engine.js";
import { WebGPUPathTracer, OIDNDenoiser } from "three-gpu-pathtracer/webgpu";
import { PhysicalCamera } from "three-gpu-pathtracer";
import { Live } from "./live.js";
import { setQ, tanam } from "./asas.js";
export default async function ({ id = 1, w = 1080, samples = 14, q = 0.7, frames = [0], fps = 30, dur = 2, budget = 4000000, bounces = 8, ext = "jpg" }) {
  const { BABAK } = await import("/babak.js"), B = BABAK[id]; if (!B) throw new Error("babak " + id + " tiada dalam babak.js");
  setQ(q); const t0 = performance.now(), s = new THREE.Scene(), c = await B.bina(s); if (!c?.p || !c?.t) throw new Error("bina(s) babak " + id + " mesti pulangkan cam([x,y,z], [x,y,z], fov, fokus, f)");
  const h = Math.round((w * 16) / 9), R = await makeRenderer(w, h), k = new PhysicalCamera(c.fov, w / h, 0.05, 800); k.apertureBlades = 0;
  if (s.userData.tanam) tanam(s, ...s.userData.tanam);
  const an = B.gerak?.(s, c, dur); let v = {};
  const pose = (t) => { v = an ? an(t) || {} : {}; const p = v.p || c.p, g = v.t || c.t; if (![...p, ...g].every(Number.isFinite)) throw new Error("kamera NaN pada t=" + t); k.position.set(...p); k.up.set(v.roll || 0, 1, 0); k.lookAt(...g); k.fov = v.fov || c.fov; k.fStop = v.f || c.f; k.focusDistance = v.foc || c.foc; k.updateProjectionMatrix(); k.updateMatrixWorld(); };
  const pt = new WebGPUPathTracer(R); Object.assign(pt, { maxSamples: samples, maxBounces: bounces, renderDelay: 0, fadeDuration: 0, dynamicLowRes: false, minSamples: 0, clampIndirect: 6, filterGlossyFactor: 1, adaptiveFrameBudget: false }); if (budget) pt.frameBudget = budget;
  const { initUNetFromURL } = await import("oidn-webgpu"), dn = new OIDNDenoiser({ initUNetFromURL, auxWeightsUrl: "/w/rt_hdr_alb_nrm.tza" }); let bad = 0; dn.addEventListener("error", (e) => { bad++; console.error("OIDN", e.error?.message || e.error); }); pt.setDenoiser(dn);
  pose(frames[0] / fps); await pt.setScene(s, k); const lv = new Live(pt, R), Q = R.backend.device.queue, log = [], siap = ((performance.now() - t0) / 1000).toFixed(1);
  for (const f of frames) {
    const t1 = performance.now(); pose(f / fps); if (s.userData.soft) lv.soft(s.userData.soft, f / fps); lv.move(v.em); if (v.lights) pt.updateLights(); pt.updateCamera();
    while (!pt.complete && performance.now() - t1 < 60000 && !bad) { pt.renderSample(); await Q.onSubmittedWorkDone(); await new Promise((r) => { const m = new MessageChannel(); m.port1.onmessage = r; m.port2.postMessage(0); }); }
    if (!pt.complete) throw new Error("frame tak siap " + f); pt.renderSample();
    const b = await new Promise((r) => R.domElement.toBlob(r, ext === "png" ? "image/png" : "image/jpeg", 0.97)); await fetch(`/save/s${String(id).padStart(2, "0")}_${String(f).padStart(4, "0")}.${ext}`, { method: "POST", body: b }); log.push((performance.now() - t1) / 1000);
  }
  return { babak: id, frame: log.length, bina_s: +siap, saat_per_frame: +(log.reduce((a, b) => a + b, 0) / log.length).toFixed(2) };
}
