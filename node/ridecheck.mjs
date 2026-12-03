// temporary: our body + two axes on the hand slots, KayKit raw clips (hips scaled), frames from front and side
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright";
const here = dirname(fileURLToPath(import.meta.url));
const [body, outDir, ...clipFiles] = process.argv.slice(2);
const items = JSON.parse(process.env.ITEMS);
const files = { "/body.glb": body };
items.forEach(([f], i) => files[`/i${i}.glb`] = f); clipFiles.forEach((f, i) => files[`/c${i}.glb`] = f);
const tag = process.env.TAG || "x";
const html = `<!doctype html><html><body style="margin:0"><script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script>
<script type="module">
console.log("start"); import * as THREE from "three"; import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
const R = new THREE.WebGLRenderer({antialias:true, preserveDrawingBuffer:true}); R.setSize(512,512); document.body.appendChild(R.domElement);
R.outputColorSpace = THREE.SRGBColorSpace;
const S = new THREE.Scene(); S.background = new THREE.Color(0xe8e8e8);
S.add(new THREE.HemisphereLight(0xffffff,0x9a9a9a,2.2)); const sun=new THREE.DirectionalLight(0xffffff,1.6); sun.position.set(2,4,3); S.add(sun);
const grid = new THREE.GridHelper(2, 20, 0x888888, 0xbbbbbb); S.add(grid);
const L = new GLTFLoader(); const load = (u) => new Promise((ok, no) => L.load(u, ok, undefined, no));
const ITEMS = ${JSON.stringify(items)}; const NC = ${clipFiles.length};
const b = await load("/body.glb"); const its = await Promise.all(ITEMS.map((x, i) => load("/i"+i+".glb")));
const cs = await Promise.all([...Array(NC).keys()].map(i => load("/c"+i+".glb")));
console.log("loaded"); S.add(b.scene);
ITEMS.forEach(([f, slot], i) => b.scene.getObjectByName(slot).add(its[i].scene));
const rider = its[0]; const rmix = new THREE.AnimationMixer(rider.scene);
const mixer = new THREE.AnimationMixer(b.scene);
const clips = cs.flatMap(x => x.animations);
function prep(name) {
  const k = clips.find(x => x.name === name).clone();
  if (${process.env.RAW ? "true" : "false"}) return k;
  k.tracks = k.tracks.filter(t => !t.name.endsWith(".scale") && (!t.name.endsWith(".position") || t.name.startsWith("hips.")));
  for (const t of k.tracks) if (t.name === "hips.position") for (let i = 0; i < t.values.length; i++) t.values[i] *= 0.7085;
  return k;
}
const cam = new THREE.OrthographicCamera(-1.3,1.3,1.3,-1.3,0.01,20);
window.shot = (name, t, view) => {
  const [hn, rn] = name.split("+");
  mixer.stopAllAction(); const act = mixer.clipAction(clips.find(x => x.name === hn)); act.play(); mixer.setTime(t);
  rmix.stopAllAction(); const ra = rmix.clipAction(rider.animations.find(x => x.name === rn)); ra.play(); rmix.setTime(t);
  b.scene.updateMatrixWorld(true);
  if (view === "front") cam.position.set(0,0.8,5); else if (view === "side") cam.position.set(5,0.8,0); else if (view === "back") cam.position.set(0,0.8,-5); else cam.position.set(3.5,1.8,3.5);
  cam.lookAt(0,0.8,0); R.render(S, cam); return 0;
};
window.ready = true;
</script></body></html>`;
const server = createServer(async (req, res) => {
  try {
    const p = new URL(req.url, "http://x").pathname;
    let body, type = "application/octet-stream";
    if (p === "/") { body = html; type = "text/html"; }
    else if (files[p]) body = await readFile(resolve(files[p]));
    else if (p.startsWith("/three/")) { body = await readFile(join(here, "node_modules", "three", p.slice(7))); type = "text/javascript"; }
    else { res.writeHead(404); return res.end(); }
    res.writeHead(200, { "content-type": type }); res.end(body);
  } catch (e) { res.writeHead(500); res.end(String(e)); }
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
const page = await browser.newPage({ viewport: { width: 512, height: 512 } });
page.on("requestfailed", (r) => console.log("RF", r.url())); page.on("response", (r) => { if (r.status() >= 400) console.log("HTTP", r.status(), r.url()); }); page.on("pageerror", (e) => console.log("ERR", String(e))); page.on("console", (m) => console.log("C", m.text()));
await page.goto(`http://127.0.0.1:${server.address().port}/`);
await page.waitForFunction(() => window.ready, null, { timeout: 30000 });
const plan = JSON.parse(process.env.PLAN);
for (const [clip, ts] of plan) for (const t of ts) for (const v of (process.env.VIEWS || "front,side,q").split(",")) {
  const d = await page.evaluate(([c, t, v]) => window.shot(c, t, v), [clip, t, v]);
  await page.screenshot({ path: `${outDir}/${tag}_${clip}_${t}_${v}.png` });
}
await browser.close(); server.close();
