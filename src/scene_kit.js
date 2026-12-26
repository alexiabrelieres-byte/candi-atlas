// The Majapahit palace reconstruction: a simple 3D model built from boxes, cones and cylinders.
// North is -Z. Units are roughly metres. Hotspot texts come from window.PAL (written by src/palace.py).
import * as THREE from '/vendor/three/three.module.min.js';
import { OrbitControls } from '/vendor/three/OrbitControls.js';
export { THREE };

export const P = window.PAL, box = document.getElementById('stage'), cv = document.getElementById('cv');
const T = P.t;
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true }); }
catch (e) { box.classList.add('nogl'); throw e; }
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
export const scene = new THREE.Scene(); scene.background = new THREE.Color(0xcfe3e2); scene.fog = new THREE.Fog(0xcfe3e2, 260, 520);
const cam = new THREE.PerspectiveCamera(40, 1, 1, 1200);
const ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.maxPolarAngle = Math.PI * 0.47; ctl.minDistance = 25; ctl.maxDistance = 480;
ctl.target.set(0, 0, 8); cam.position.set(120, 120, 150);

scene.add(new THREE.HemisphereLight(0xfff6e5, 0x6d7a55, 1.1));
const sun = new THREE.DirectionalLight(0xffe7c4, 2.0); sun.position.set(-90, 140, -60); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -130, right: 130, top: 130, bottom: -130, near: 10, far: 400 });
scene.add(sun);

// ---------- materials ----------
function brickTex(base, mortar, w = 256, h = 128) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  g.fillStyle = mortar; g.fillRect(0, 0, w, h);
  const bw = 32, bh = 12;
  for (let y = 0, r = 0; y < h; y += bh, r++) for (let x = -(r % 2) * bw / 2; x < w; x += bw) {
    const v = (Math.sin(x * 12.9 + y * 78.2) * 43758.5) % 1; g.fillStyle = shade(base, (v - 0.5) * 0.16); g.fillRect(x + 1, y + 1, bw - 2, bh - 2);
  }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; return t;
}
function shade(hex, k) { const n = parseInt(hex.slice(1), 16); let r = n >> 16, gg = n >> 8 & 255, b = n & 255;
  r = Math.max(0, Math.min(255, r * (1 + k))); gg = Math.max(0, Math.min(255, gg * (1 + k))); b = Math.max(0, Math.min(255, b * (1 + k)));
  return `rgb(${r | 0},${gg | 0},${b | 0})`; }
const BT = brickTex('#b5553b', '#8f4a36');
export const mat = {
  brick: (rx, ry) => { const t = BT.clone(); t.needsUpdate = true; t.repeat.set(rx, ry); return new THREE.MeshStandardMaterial({ map: t, roughness: .95 }); },
  roof: new THREE.MeshStandardMaterial({ color: 0xc2643f, roughness: .8, flatShading: true }),
  wood: new THREE.MeshStandardMaterial({ color: 0x7a4f30, roughness: .8 }),
  stone: new THREE.MeshStandardMaterial({ color: 0x8d8a83, roughness: .9 }),
  iron: new THREE.MeshStandardMaterial({ color: 0x3a3a40, roughness: .5, metalness: .6 }),
  water: new THREE.MeshStandardMaterial({ color: 0x5f9fae, roughness: .45, metalness: 0, transparent: true, opacity: .9 }),
  grass: new THREE.MeshStandardMaterial({ color: 0x8aa35c, roughness: 1 }),
  yard: new THREE.MeshStandardMaterial({ color: 0xd9c49a, roughness: 1 }),
  leaf: new THREE.MeshStandardMaterial({ color: 0x4f7a3a, roughness: 1, flatShading: true }),
  bamboo: new THREE.MeshStandardMaterial({ color: 0xcaa774, roughness: .9 }),
  white: new THREE.MeshStandardMaterial({ color: 0xece4d2, roughness: .9 }),
};
export const roofs = new THREE.Group(), walls = new THREE.Group(); scene.add(roofs, walls);
export function mesh(geo, m, x, y, z, parent = scene) { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; parent.add(o); return o; }
export function cuboid(w, h, d, m, x, y, z, parent) { return mesh(new THREE.BoxGeometry(w, h, d), m, x, y + h / 2, z, parent); }
export function bricks(w, h, d, x, y, z, parent) { return cuboid(w, h, d, mat.brick(Math.max(w, d) / 6, h / 3), x, y, z, parent); }

// hip roof: a 4-sided pyramid stretched to the building, optional second tier
export function roof(x, y, z, w, d, h, tiers = 1) {
  for (let i = 0; i < tiers; i++) {
    const s = 1 - i * .42, g = new THREE.ConeGeometry(Math.SQRT1_2, 1, 4, 1); g.rotateY(Math.PI / 4);
    const o = mesh(g, mat.roof, x, y + h / 2 + i * h * .62, z, roofs); o.scale.set(w * s * 1.18, h * (i ? .8 : 1), d * s * 1.18);
  }
  mesh(new THREE.SphereGeometry(.6, 8, 6), mat.roof, x, y + h * (tiers > 1 ? 1.45 : 1) + .3, z, roofs);
}
// an open pavilion (bale / pendopo): brick base, stone pillar bases, wooden pillars, tiled roof
export function pavilion(x, z, w, d, base = 1.2, col = 3.4, rh = 4, tiers = 1, nx = 3, nz = 2) {
  bricks(w, base, d, x, 0, z);
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    const px = x - w / 2 + 1 + i * (w - 2) / (nx - 1), pz = z - d / 2 + 1 + j * (d - 2) / (nz - 1);
    cuboid(.8, .4, .8, mat.stone, px, base, pz); mesh(new THREE.CylinderGeometry(.22, .25, col, 8), mat.wood, px, base + .4 + col / 2, pz);
  }
  roof(x, base + .4 + col, z, w, d, rh, tiers);
}
// a small house with walls of woven bamboo
export function house(x, z, w = 5, d = 4, y = 0) {
  bricks(w + .6, .6, d + .6, x, y, z); cuboid(w, 2.4, d, mat.bamboo, x, y + .6, z); roof(x, y + 3, z, w, d, 2.6);
}
// a stepped brick shrine
export function shrine(x, z, s = 5, h = 9) {
  let y = 0; const steps = [[1, .22], [.82, .34], [.66, .16], [.52, .12], [.38, .1], [.24, .06]];
  for (const [k, f] of steps) { bricks(s * k, h * f, s * k, x, y, z); y += h * f; }
  cuboid(.5, 1, .5, mat.stone, x, y, z);
}
// a split gate (candi bentar)
export function bentar(x, z, rot = 0, gap = 3, s = 3.4, h = 8) {
  const g = new THREE.Group(); scene.add(g); g.position.set(x, 0, z); g.rotation.y = rot;
  for (const side of [-1, 1]) { let y = 0; for (const [k, f] of [[1, .4], [.85, .2], [.7, .16], [.52, .14], [.32, .1]]) { bricks(s * k, h * f, s, side * (gap / 2 + s / 2), y, 0, g); y += h * f; } }
}
export function tree(x, z, s = 1) {
  mesh(new THREE.CylinderGeometry(.5 * s, .8 * s, 6 * s, 7), mat.wood, x, 3 * s, z);
  for (const [dx, dy, dz, r] of [[0, 8, 0, 3.6], [2, 7, 1, 2.6], [-2, 7.4, -1, 2.8], [1, 9.4, -1.4, 2.3]]) mesh(new THREE.IcosahedronGeometry(r * s, 0), mat.leaf, x + dx * s, dy * s, z + dz * s);
}
export function water(x, z, w, d) { const o = mesh(new THREE.BoxGeometry(w, .3, d), mat.water, x, .05, z); o.castShadow = false; return o; }


// ---------- hotspots ----------
export function run(POS, HOMEV, HT) {
const layer = document.getElementById('hs'), card = document.getElementById('info'), dots = [];
P.spots.forEach((s, i) => {
  const b = document.createElement('button'); b.type = 'button'; b.className = 'hs'; b.textContent = i + 1; b.setAttribute('aria-label', `${i + 1}. ${s.t}`);
  b.onclick = () => select(i, true); layer.append(b); dots.push({ b, v: new THREE.Vector3(...POS[s.k]) });
});
let cur = -1, fly = null;
function select(i, go) {
  cur = i; const s = P.spots[i]; dots.forEach((d, j) => d.b.setAttribute('aria-pressed', j === i));
  card.querySelector('h3').textContent = `${i + 1}. ${s.t}`; card.querySelector('.tx').textContent = s.x;
  card.querySelector('.ev').textContent = s.e; card.querySelector('.ev').hidden = !s.e;
  document.getElementById('cnt').textContent = `${i + 1} / ${P.spots.length}`;
  if (go) { const v = dots[i].v, dir = cam.position.clone().sub(ctl.target).normalize(); const dist = Math.min(110, Math.max(55, cam.position.distanceTo(ctl.target)));
    fly = { t0: performance.now(), a: ctl.target.clone(), b: new THREE.Vector3(v.x, 0, v.z), pa: cam.position.clone(), pb: new THREE.Vector3(v.x, 0, v.z).add(dir.multiplyScalar(dist)) }; }
}
document.getElementById('nxt').onclick = () => select((cur + 1) % P.spots.length, true);
document.getElementById('prv').onclick = () => select((cur - 1 + P.spots.length) % P.spots.length, true);
document.getElementById('tRoof').onchange = e => { roofs.visible = !e.target.checked; };
document.getElementById('tWall').onchange = e => { walls.visible = !e.target.checked; };
document.getElementById('reset').onclick = () => { fly = { t0: performance.now(), a: ctl.target.clone(), b: HT.clone(), pa: cam.position.clone(), pb: HOME() }; };

const HOME = () => HOMEV.clone().multiplyScalar(box.clientWidth / box.clientHeight < .9 ? 1.55 : 1);
let first = true;
function size() { const w = box.clientWidth, h = box.clientHeight; renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); if (first) { cam.position.copy(HOME()); first = false; } }
new ResizeObserver(size).observe(box); size();
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches, v3 = new THREE.Vector3();
function loop(now) {
  if (fly) { const k = reduce ? 1 : Math.min(1, (now - fly.t0) / 900), e = 1 - Math.pow(1 - k, 3);
    ctl.target.lerpVectors(fly.a, fly.b, e); cam.position.lerpVectors(fly.pa, fly.pb, e); if (k >= 1) fly = null; }
  ctl.update(); renderer.render(scene, cam);
  const w = box.clientWidth, h = box.clientHeight;
  for (const d of dots) { v3.copy(d.v).project(cam); const vis = v3.z < 1 && Math.abs(v3.x) < 1.05 && Math.abs(v3.y) < 1.05;
    d.b.style.display = vis ? '' : 'none'; if (vis) d.b.style.transform = `translate(${(v3.x + 1) / 2 * w - 18}px,${(1 - v3.y) / 2 * h - 18}px)`; }
  requestAnimationFrame(loop);
}
ctl.target.copy(HT); requestAnimationFrame(loop); box.classList.add('ready'); select(0, false);
}
