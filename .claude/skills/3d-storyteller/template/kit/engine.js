import * as THREE from "three/webgpu";
import { WebGPUPathTracer, OIDNDenoiser } from "three-gpu-pathtracer/webgpu";
export { THREE };
const W = "/w/";
export async function makeRenderer(w, h) {
  const canvas = document.createElement("canvas"); canvas.width = w; canvas.height = h; document.body.appendChild(canvas);
  const renderer = new THREE.WebGPURenderer({ canvas, antialias: false, requiredLimits: { maxStorageBufferBindingSize: 2000000000, maxBufferSize: 2000000000 } });
  renderer.setPixelRatio(1); renderer.setSize(w, h, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  await renderer.init();
  return renderer;
}
export async function trace(renderer, scene, camera, { limit = 50, samples = 64, denoise = true, bounces = 8, sss = 64 } = {}) {
  const pt = new WebGPUPathTracer(renderer);
  pt.maxSamples = samples; pt.maxBounces = bounces; pt.maxSubsurfaceBounces = sss; pt.renderDelay = 0; pt.fadeDuration = 0; pt.dynamicLowRes = false; pt.minSamples = 0;
  pt.targetFrameTime = 120; pt.clampIndirect = 6; pt.filterGlossyFactor = 1;
  if (denoise) {
    const { initUNetFromURL } = await import("oidn-webgpu");
    const d = new OIDNDenoiser({ initUNetFromURL, auxWeightsUrl: W + "rt_hdr_alb_nrm.tza" });
    d.addEventListener("error", (e) => { console.error("OIDN", e.error?.message || e.error); pt.setDenoiser(null); });
    pt.setDenoiser(d);
  }
  const t0 = performance.now();
  await pt.setScene(scene, camera);
  console.log("scene ready", ((performance.now() - t0) / 1000).toFixed(1));
  let done = false; pt.addEventListener("complete", () => (done = true));
  let last = 0;
  pt.addEventListener("progress", (e) => { if (performance.now() - last > 8000) { last = performance.now(); console.log(e.stage, e.progress?.toFixed?.(2), e.samples?.avg?.toFixed?.(0) ?? ""); } });
  const t1 = performance.now();
  while (!done && performance.now() - t1 < limit * 1000) { pt.renderSample(); await new Promise((r) => setTimeout(r, 0)); }
  pt.renderSample();
  const url = renderer.domElement.toDataURL("image/png");
  console.log("render s", ((performance.now() - t0) / 1000).toFixed(1));
  return { url, pt };
}
