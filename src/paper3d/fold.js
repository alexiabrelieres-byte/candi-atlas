// The Candi Atlas: paper model kits in 3D. Each part's net lies flat, folds up, then is glued onto the stack.
// Sizes are the real ones in millimetres, taken from the printable PDF.
import * as THREE from '/vendor/three/three.module.min.js';
import { OrbitControls } from '/vendor/three/OrbitControls.js';

const box = document.getElementById('stage'), cv = document.getElementById('cv'), L = document.documentElement.lang === 'id' ? 'id' : 'en';
const DIR = cv.dataset.dir;
let R;
try { R = new THREE.WebGLRenderer({ canvas: cv, antialias: true }); } catch (e) { box.classList.add('nogl'); throw e; }
R.setPixelRatio(Math.min(devicePixelRatio, 2)); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eee3);
const cam = new THREE.PerspectiveCamera(36, 1, 5, 4000), ctl = new OrbitControls(cam, cv);
ctl.enableDamping = true; ctl.maxPolarAngle = Math.PI * .48; ctl.minDistance = 120; ctl.maxDistance = 1400; ctl.enablePan = false;
scene.add(new THREE.HemisphereLight(0xffffff, 0xb8b2a2, 1.5));
const sun = new THREE.DirectionalLight(0xfff3df, 2.2); sun.position.set(-260, 420, 300); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -360, right: 360, top: 360, bottom: -360, near: 50, far: 1200 }); sun.shadow.bias = -.0005; scene.add(sun);
// the table and a cutting mat
const table = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshStandardMaterial({ color: 0xcdb48d, roughness: .9 })); table.rotation.x = -Math.PI / 2; table.position.y = -.6; table.receiveShadow = true; scene.add(table);
const matC = document.createElement('canvas'); matC.width = matC.height = 512; { const g = matC.getContext('2d'); g.fillStyle = '#3f6b63'; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = 'rgba(255,255,255,.22)'; g.lineWidth = 1; for (let i = 0; i <= 512; i += 16) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 512); g.moveTo(0, i); g.lineTo(512, i); g.stroke(); }
  g.strokeStyle = 'rgba(255,255,255,.45)'; g.lineWidth = 2; for (let i = 0; i <= 512; i += 128) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 512); g.moveTo(0, i); g.lineTo(512, i); g.stroke(); } }
const mt = new THREE.CanvasTexture(matC); mt.wrapS = mt.wrapT = THREE.RepeatWrapping; mt.repeat.set(6, 4); mt.colorSpace = THREE.SRGBColorSpace;
const cutMat = new THREE.Mesh(new THREE.PlaneGeometry(600, 400), new THREE.MeshStandardMaterial({ map: mt, roughness: .8 })); cutMat.rotation.x = -Math.PI / 2; cutMat.position.y = -.3; cutMat.receiveShadow = true; scene.add(cutMat);

const loader = new THREE.TextureLoader(), white = new THREE.MeshStandardMaterial({ color: 0xfbfaf4, roughness: .9, side: THREE.BackSide });
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, clamp = x => Math.max(0, Math.min(1, x));
const circ = n => '①②③④⑤⑥⑦⑧⑨⑩'[n - 1];
function texMat(src) { const t = loader.load(DIR + src); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return new THREE.MeshStandardMaterial({ map: t, roughness: .85, side: THREE.FrontSide }); }
function canvasMat(w, h, draw) { const c = document.createElement('canvas'); const s = Math.min(8, 1024 / Math.max(w, h)); c.width = Math.max(8, w * s); c.height = Math.max(8, h * s);
  const g = c.getContext('2d'); g.scale(s, s); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return new THREE.MeshStandardMaterial({ map: t, roughness: .85, side: THREE.FrontSide }); }
function labelMat(w, d, p) { return canvasMat(w, d, (g) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, d); g.fillStyle = '#2B2833'; g.textAlign = 'center';
  const fs = Math.max(2.4, Math.min(5, w / 7)); g.font = `${fs * 1.6}px Georgia, serif`; g.fillText(circ(p.n), w / 2, d / 2 + fs * .2);
  if (w >= 24) { g.font = `700 ${fs * .62}px Inter, system-ui, sans-serif`; g.fillStyle = '#5D576B'; g.fillText(p[L], w / 2, d / 2 + fs * 1.3); } }); }
// a flat card: a printed side facing +y and plain paper underneath; it lies along local +z from its hinge (local x axis)
function sheet(w, len, frontMat, geo) {
  if (!geo) { geo = new THREE.PlaneGeometry(w, len).rotateX(-Math.PI / 2).translate(0, 0, len / 2);
    const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, 1 - uv.getY(i)); }   // the top of the artwork lies away from the hinge
  const g = new THREE.Group(), a = new THREE.Mesh(geo, frontMat), b = new THREE.Mesh(geo, white);
  a.castShadow = b.castShadow = a.receiveShadow = true; g.add(a, b); return g;
}

// ---------- parts ----------
// Each part has: core (the group to move and flip), set(f) to fold it (0 flat, 1 folded), height, flip (whether it turns over once folded), foot (flat footprint)
function boxPart(p) {
  const { w, d, h } = p, core = new THREE.Group(), hold = new THREE.Group(); core.add(hold);
  const bottom = sheet(w, d, labelMat(w, d, p)); bottom.position.z = -d / 2; hold.add(bottom);
  const wall = (len, side, art, x, z, ry) => { const pv = new THREE.Group(); pv.position.set(x, 0, z); pv.rotation.y = ry; hold.add(pv);
    const hinge = new THREE.Group(); pv.add(hinge); hinge.add(sheet(side, len, texMat(art))); return hinge; };
  const back = wall(h, w, p.back, 0, -d / 2, Math.PI), front = wall(h, w, p.front, 0, d / 2, 0), left = wall(h, d, p.left, -w / 2, 0, -Math.PI / 2), right = wall(h, d, p.right, w / 2, 0, Math.PI / 2);
  const lidPv = new THREE.Group(); lidPv.position.z = h; back.add(lidPv); lidPv.add(sheet(w, d, texMat(p.lid)));
  return { core, hold, height: h, flip: true, foot: [-(w / 2 + h), w / 2 + h, -(d / 2 + h + d), d / 2 + h],
    set(f) { const a = f * Math.PI / 2; for (const x of [back, front, left, right]) x.rotation.x = a; lidPv.rotation.x = clamp(f * 1.25 - .25) * Math.PI / 2; hold.position.y = h * Math.sin(a); } };
}
function pyrPart(p, M) {
  const { b, H } = p, sl = Math.hypot(H, b / 2), core = new THREE.Group(), hold = new THREE.Group(); core.add(hold);
  hold.add(sheet(b, b, labelMat(b, b, p))); hold.children[0].position.z = -b / 2;
  const triM = canvasMat(b, sl, (g) => { g.fillStyle = M.fill; g.fillRect(0, 0, b, sl); g.strokeStyle = M.line; g.lineWidth = .35; g.beginPath(); g.moveTo(b / 2, 0); g.lineTo(b / 2, sl); g.stroke(); });
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute([-b / 2, 0, 0, b / 2, 0, 0, 0, 0, sl], 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 1, 0, .5, 1], 2)); geo.setIndex([0, 2, 1]); geo.computeVertexNormals();
  const tris = []; [[0, -b / 2, Math.PI], [0, b / 2, 0], [-b / 2, 0, -Math.PI / 2], [b / 2, 0, Math.PI / 2]].forEach(([x, z, ry]) => {
    const pv = new THREE.Group(); pv.position.set(x, 0, z); pv.rotation.y = ry; hold.add(pv); const hg = new THREE.Group(); pv.add(hg); hg.add(sheet(b, sl, triM, geo)); tris.push(hg); });
  const fin = Math.PI - Math.atan2(H, b / 2);
  return { core, hold, height: H, flip: true, foot: [-(b / 2 + sl), b / 2 + sl, -(b / 2 + sl), b / 2 + sl],
    set(f) { for (const t of tris) t.rotation.x = f * fin; hold.position.y = sl * Math.sin(f * fin); } };
}
function fruPart(p, M) {
  const { R: Rb, r, h } = p, s_ = Math.hypot(h, Rb - r), Lr = Rb * s_ / (Rb - r), l = Lr - s_, th = 2 * Math.PI * Rb / Lr, s0 = Rb / Lr;
  const NU = 72, NV = 6, geo = new THREE.BufferGeometry(), pos = new Float32Array((NU + 1) * (NV + 1) * 3), uv = [], idx = [];
  for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) { uv.push(i / NU, j / NV); if (i < NU && j < NV) { const a = j * (NU + 1) + i; idx.push(a, a + NU + 1, a + 1, a + 1, a + NU + 1, a + NU + 2); } }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx);
  const arcLen = Lr * th, tm = canvasMat(arcLen, s_, (g, W, Hh) => {   // u along the arc, v from the top edge (0) to the bottom edge (1)
    g.fillStyle = M.fill; g.fillRect(0, 0, W, Hh); g.strokeStyle = M.line; g.lineWidth = .3; const k = Math.max(2, Math.floor(s_ / 3.2));
    for (let i = 1; i < k; i++) { g.beginPath(); g.moveTo(0, Hh * i / k); g.lineTo(W, Hh * i / k); g.stroke(); }
    if (p.pattern === 'diamonds') { g.fillStyle = '#3E3B37'; [.3, .68].forEach((fr, row) => { const n = Math.max(6, Math.floor((l + s_ * fr) * th / 8.5)), hs = s_ * .13;
      for (let q = 0; q < n; q++) { const x = W * (q + .5 + (row ? .5 : 0)) / (n + (row ? .5 : 0)), y = Hh * (1 - fr); g.beginPath(); g.moveTo(x, y - hs); g.lineTo(x + hs * .8, y); g.lineTo(x, y + hs); g.lineTo(x - hs * .8, y); g.fill(); } }); }
    if (p.pattern === 'lotus') { g.strokeStyle = M.dark; g.lineWidth = .4; const n = Math.max(8, Math.floor(Lr * th / 7));
      for (let q = 0; q < n; q++) { const x = W * (q + .5) / n, pw = W / n * .45; g.beginPath(); g.moveTo(x - pw, Hh); g.quadraticCurveTo(x - pw, Hh * .25, x, Hh * .08); g.quadraticCurveTo(x + pw, Hh * .25, x + pw, Hh); g.stroke(); } }
  });
  tm.side = THREE.DoubleSide; const a = new THREE.Mesh(geo, tm); a.castShadow = a.receiveShadow = true;
  const core = new THREE.Group(), hold = new THREE.Group(); core.add(hold); hold.add(a);
  const sx = Math.sin(Math.min(th / 2, Math.PI / 2)) * Lr;
  return { core, hold, height: h, flip: false, foot: [-sx, sx, Math.min(l * Math.cos(th / 2), Lr * Math.cos(th / 2), 0) - 4 - (l + s_ / 2), Lr - (l + s_ / 2)],
    set(f) { const s = 1 + (s0 - 1) * f, c = Math.sqrt(Math.max(0, 1 - s * s));
      for (let j = 0; j <= NV; j++) for (let i = 0; i <= NU; i++) { const rho = l + s_ * (j / NV), phi = -th / 2 + th * i / NU, psi = phi / s, k = (j * (NU + 1) + i) * 3;
        pos[k] = rho * s * Math.sin(psi); pos[k + 1] = (Lr - rho) * c - (Lr - l - s_) * c; pos[k + 2] = rho * s * Math.cos(psi); }
      geo.attributes.position.needsUpdate = true; geo.computeVertexNormals(); hold.position.z = -(l + s_ / 2) * (1 - f); } };
}
function discPart(p, M) {
  const core = new THREE.Group(), m = new THREE.Mesh(new THREE.CircleGeometry(p.r, 48).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: M.top, roughness: .85 }));
  m.castShadow = m.receiveShadow = true; m.position.y = .25; core.add(m);
  return { core, height: 0, flip: false, foot: [-p.r, p.r, -p.r, p.r], set() {} };
}

// ---------- a kit: lay the parts out on the mat, then fold and stack ----------
let kit = null, DATA = null, prog = 0, target = 0, playing = false;
const slider = document.getElementById('fold'), bPlay = document.getElementById('play'), bFlat = document.getElementById('flat'), cap = document.getElementById('cap');
function build(key) {
  if (kit) scene.remove(kit.root);
  const root = new THREE.Group(); scene.add(root); const parts = [];
  for (const p of DATA.kits[key]) { const M = DATA.mat[p.mat];
    const q = p.t === 'box' ? boxPart(p) : p.t === 'pyr' ? pyrPart(p, M) : p.t === 'fru' ? fruPart(p, M) : discPart(p, M); q.p = p;
    if (q.flip) { q.spin = new THREE.Group(); q.spin.position.y = q.height / 2; q.core.remove(q.hold); q.spin.add(q.hold); q.core.add(q.spin); }
    root.add(q.core); parts.push(q); }
  // flat layout: shelf-pack the footprints, biggest first, then centre the whole lot
  const order = [...parts].sort((a, b) => (b.foot[3] - b.foot[2]) - (a.foot[3] - a.foot[2])), rowW = 420, gap = 12; let x = 0, z = 0, shelf = 0;
  for (const q of order) { const fw = q.foot[1] - q.foot[0], fd = q.foot[3] - q.foot[2]; if (x + fw > rowW) { x = 0; z += shelf + gap; shelf = 0; }
    q.flat = new THREE.Vector3(x - q.foot[0], 0, z - q.foot[2]); x += fw + gap; shelf = Math.max(shelf, fd); }
  const mx = Math.max(...order.map(q => q.flat.x + q.foot[1])), mz = Math.max(...order.map(q => q.flat.z + q.foot[3]));
  for (const q of parts) q.flat.x -= mx / 2, q.flat.z -= mz / 2;
  cutMat.scale.set((mx + 60) / 600, (mz + 60) / 400, 1);
  // stacked positions, built at the side of the mat
  let y = 0; const sx = mx / 2 + 90; for (const q of parts) { q.stack = new THREE.Vector3(sx, y, 0); y += q.height; }
  kit = { root, parts, H: y, mx, mz, sx }; prog = target = 0; slider.value = 0; frameCam(); apply(0);
}
// timeline: 0–0.45 every part folds; 0.45–1 the parts fly one by one onto the stack
function apply(t) {
  const n = kit.parts.length;
  kit.parts.forEach((q, i) => {
    const f = ease(clamp(t / .45)), g = ease(clamp((t - .45) / .55 * (n * .85 + 1) - i * .85));
    q.set(f);
    const p = new THREE.Vector3().lerpVectors(q.flat, q.stack, g); p.y += Math.sin(Math.PI * g) * (50 + kit.H * .35);
    q.core.position.copy(p);
    if (q.spin) { q.hold.position.y -= q.height / 2; q.spin.rotation.x = Math.PI * clamp(g * 1.5); }   // turn it over: printed side out, lid on top
  });
  const k = t < .02 ? 0 : t < .45 ? 1 : t < .99 ? 2 : 3; cap.textContent = cap.dataset['s' + k];
  // the view follows the work: the mat while folding, then the growing temple
  const c = ease(clamp((t - .35) / .65)), want = new THREE.Vector3(kit.sx * c, kit.H * (.18 + .3 * c), 0);
  const dist = kit.D * (1 - .45 * c), off = cam.position.clone().sub(ctl.target).setLength(dist);
  ctl.target.copy(want); cam.position.copy(want).add(off);
}
function frameCam() { const span = Math.max(kit.mx + 60, kit.mz * 1.3, kit.H * 2.4); kit.D = span * 1.15 * (cam.aspect < 1 ? 2.1 : 1); ctl.target.set(0, kit.H * .18, 0); cam.position.set(span * .12, span * .7, span * .85).setLength(kit.D); ctl.update(); }
function size() { const w = box.clientWidth, h = box.clientHeight; R.setSize(w, h, false); const was = cam.aspect < 1; cam.aspect = w / h; cam.updateProjectionMatrix(); if (kit && was !== cam.aspect < 1) { frameCam(); apply(prog); } }
new ResizeObserver(size).observe(box);
slider.oninput = () => { playing = false; target = prog = slider.value / 1000; apply(prog); };
bPlay.onclick = () => { if (prog >= .999) { prog = 0; apply(0); } target = 1; playing = true; };
bFlat.onclick = () => { target = 0; playing = true; };
document.querySelectorAll('[data-kit]').forEach(b => b.onclick = () => { document.querySelectorAll('[data-kit]').forEach(x => x.setAttribute('aria-pressed', x === b)); build(b.dataset.kit); });
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches; let last = performance.now();
function loop(now) { const dt = Math.min(.05, (now - last) / 1000); last = now;
  if (playing && kit) { const sp = reduce ? 1 : dt / 9; prog += Math.sign(target - prog) * Math.min(Math.abs(target - prog), sp); if (Math.abs(target - prog) < 1e-4) playing = false; slider.value = prog * 1000; apply(prog); }
  ctl.update(); R.render(scene, cam); requestAnimationFrame(loop); }
fetch(DIR + 'kits.json').then(r => r.json()).then(d => { DATA = d; size(); cam.aspect = box.clientWidth / box.clientHeight; build(document.querySelector('[data-kit][aria-pressed=true]').dataset.kit); box.classList.add('ready'); window.__fold = { apply, cam, ctl, get kit() { return kit; } }; requestAnimationFrame(loop); });
