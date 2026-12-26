// The Majapahit palace reconstruction: a simple 3D model built from boxes, cones and cylinders.
// North is -Z. Units are roughly metres. Hotspot texts come from window.PAL (written by src/palace.py).
import * as THREE from '/vendor/three/three.module.min.js';
import { OrbitControls } from '/vendor/three/OrbitControls.js';

const P = window.PAL, box = document.getElementById('stage'), cv = document.getElementById('cv');
const T = P.t;
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true }); }
catch (e) { box.classList.add('nogl'); throw e; }
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xcfe3e2); scene.fog = new THREE.Fog(0xcfe3e2, 260, 520);
const cam = new THREE.PerspectiveCamera(40, 1, 1, 1200);
const ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.maxPolarAngle = Math.PI * 0.47; ctl.minDistance = 25; ctl.maxDistance = 330;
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
const mat = {
  brick: (rx, ry) => { const t = BT.clone(); t.needsUpdate = true; t.repeat.set(rx, ry); return new THREE.MeshStandardMaterial({ map: t, roughness: .95 }); },
  roof: new THREE.MeshStandardMaterial({ color: 0xc2643f, roughness: .8, flatShading: true }),
  wood: new THREE.MeshStandardMaterial({ color: 0x7a4f30, roughness: .8 }),
  stone: new THREE.MeshStandardMaterial({ color: 0x8d8a83, roughness: .9 }),
  iron: new THREE.MeshStandardMaterial({ color: 0x3a3a40, roughness: .5, metalness: .6 }),
  water: new THREE.MeshStandardMaterial({ color: 0x5f9fae, roughness: .15, metalness: .1, transparent: true, opacity: .9 }),
  grass: new THREE.MeshStandardMaterial({ color: 0x8aa35c, roughness: 1 }),
  yard: new THREE.MeshStandardMaterial({ color: 0xd9c49a, roughness: 1 }),
  leaf: new THREE.MeshStandardMaterial({ color: 0x4f7a3a, roughness: 1, flatShading: true }),
  bamboo: new THREE.MeshStandardMaterial({ color: 0xcaa774, roughness: .9 }),
  white: new THREE.MeshStandardMaterial({ color: 0xece4d2, roughness: .9 }),
};
const roofs = new THREE.Group(), walls = new THREE.Group(); scene.add(roofs, walls);
function mesh(geo, m, x, y, z, parent = scene) { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; parent.add(o); return o; }
function cuboid(w, h, d, m, x, y, z, parent) { return mesh(new THREE.BoxGeometry(w, h, d), m, x, y + h / 2, z, parent); }
function bricks(w, h, d, x, y, z, parent) { return cuboid(w, h, d, mat.brick(Math.max(w, d) / 6, h / 3), x, y, z, parent); }

// hip roof: a 4-sided pyramid stretched to the building, optional second tier
function roof(x, y, z, w, d, h, tiers = 1) {
  for (let i = 0; i < tiers; i++) {
    const s = 1 - i * .42, g = new THREE.ConeGeometry(Math.SQRT1_2, 1, 4, 1); g.rotateY(Math.PI / 4);
    const o = mesh(g, mat.roof, x, y + h / 2 + i * h * .62, z, roofs); o.scale.set(w * s * 1.18, h * (i ? .8 : 1), d * s * 1.18);
  }
  mesh(new THREE.SphereGeometry(.6, 8, 6), mat.roof, x, y + h * (tiers > 1 ? 1.45 : 1) + .3, z, roofs);
}
// an open pavilion (bale / pendopo): brick base, stone pillar bases, wooden pillars, tiled roof
function pavilion(x, z, w, d, base = 1.2, col = 3.4, rh = 4, tiers = 1, nx = 3, nz = 2) {
  bricks(w, base, d, x, 0, z);
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    const px = x - w / 2 + 1 + i * (w - 2) / (nx - 1), pz = z - d / 2 + 1 + j * (d - 2) / (nz - 1);
    cuboid(.8, .4, .8, mat.stone, px, base, pz); mesh(new THREE.CylinderGeometry(.22, .25, col, 8), mat.wood, px, base + .4 + col / 2, pz);
  }
  roof(x, base + .4 + col, z, w, d, rh, tiers);
}
// a small house with walls of woven bamboo
function house(x, z, w = 5, d = 4, y = 0) {
  bricks(w + .6, .6, d + .6, x, y, z); cuboid(w, 2.4, d, mat.bamboo, x, y + .6, z); roof(x, y + 3, z, w, d, 2.6);
}
// a stepped brick shrine
function shrine(x, z, s = 5, h = 9) {
  let y = 0; const steps = [[1, .22], [.82, .34], [.66, .16], [.52, .12], [.38, .1], [.24, .06]];
  for (const [k, f] of steps) { bricks(s * k, h * f, s * k, x, y, z); y += h * f; }
  cuboid(.5, 1, .5, mat.stone, x, y, z);
}
// a split gate (candi bentar)
function bentar(x, z, rot = 0, gap = 3, s = 3.4, h = 8) {
  const g = new THREE.Group(); scene.add(g); g.position.set(x, 0, z); g.rotation.y = rot;
  for (const side of [-1, 1]) { let y = 0; for (const [k, f] of [[1, .4], [.85, .2], [.7, .16], [.52, .14], [.32, .1]]) { bricks(s * k, h * f, s, side * (gap / 2 + s / 2), y, 0, g); y += h * f; } }
}
function tree(x, z, s = 1) {
  mesh(new THREE.CylinderGeometry(.5 * s, .8 * s, 6 * s, 7), mat.wood, x, 3 * s, z);
  for (const [dx, dy, dz, r] of [[0, 8, 0, 3.6], [2, 7, 1, 2.6], [-2, 7.4, -1, 2.8], [1, 9.4, -1.4, 2.3]]) mesh(new THREE.IcosahedronGeometry(r * s, 0), mat.leaf, x + dx * s, dy * s, z + dz * s);
}
function water(x, z, w, d) { const o = mesh(new THREE.BoxGeometry(w, .3, d), mat.water, x, .05, z); o.castShadow = false; return o; }

// ---------- ground ----------
mesh(new THREE.BoxGeometry(700, 1, 700), mat.grass, 0, -.5, 0).castShadow = false;
const W = 110, D = 120, TH = 2, WH = 5.5; // compound: x -55..55, z -60..60
mesh(new THREE.BoxGeometry(W, .12, D), mat.yard, 0, .06, 0).castShadow = false;
// wanguntur (field) outside the north wall, with waringin trees round it
mesh(new THREE.BoxGeometry(80, .1, 46), new THREE.MeshStandardMaterial({ color: 0xa8b96f, roughness: 1 }), 0, .05, -88).castShadow = false;
for (let i = 0; i < 8; i++) { tree(-40 + i * 11.4, -112, 1); }
for (let i = 0; i < 3; i++) { tree(-44, -100 + i * 12, .9); tree(44, -100 + i * 12, .9); }
pavilion(-28, -80, 14, 7, .8, 3, 3.6, 1, 4, 2);            // guard hall
pavilion(28, -80, 14, 7, .8, 3, 3.6, 1, 4, 2);
// a well lined with terracotta rings (jobong)
for (let i = 0; i < 3; i++) mesh(new THREE.CylinderGeometry(1.3, 1.3, .5, 18, 1, true), new THREE.MeshStandardMaterial({ color: 0xb8653f, side: THREE.DoubleSide }), 14, .25 + i * .52, -66);
mesh(new THREE.CircleGeometry(1.2, 18).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x24343a }), 14, .2, -66);

// ---------- outer wall with the north gate ----------
const gateW = 6;
bricks((W - gateW) / 2, WH, TH, -(gateW + (W - gateW) / 2) / 2, 0, -D / 2, walls);
bricks((W - gateW) / 2, WH, TH, (gateW + (W - gateW) / 2) / 2, 0, -D / 2, walls);
bricks(W, WH, TH, 0, 0, D / 2, walls);
bricks(TH, WH, D, -W / 2, 0, 0, walls); bricks(TH, WH, D, W / 2, 0, 0, walls);
// north gate: a tall paduraksa tower, like Bajang Ratu, with iron doors
(() => { const z = -D / 2, g = new THREE.Group(); scene.add(g);
  bricks(4, 10, 6, -(gateW / 2 + 2), 0, z, g); bricks(4, 10, 6, gateW / 2 + 2, 0, z, g); bricks(gateW, 3, 6, 0, 7, z, g);
  let y = 10; for (const k of [1, .84, .7, .56, .42, .3, .18]) { bricks((gateW + 8) * k, 1.6, 6 * Math.max(k, .5), 0, y, z, g); y += 1.6; }
  for (const s of [-1, 1]) { const dr = mesh(new THREE.BoxGeometry(gateW / 2 - .1, 6.8, .3), mat.iron, s * gateW / 4, 3.4, z - 2.6); dr.rotation.y = s * .35; }
})();
// inner wall between the first courtyard and the rest, with a split gate
const zi = -22;
bricks(W / 2 - 3.5, 3.6, 1.4, -(3.5 + (W / 2 - 3.5) / 2), 0, zi, walls); bricks(W / 2 - 3.5, 3.6, 1.4, (3.5 + (W / 2 - 3.5) / 2), 0, zi, walls);
bentar(0, zi, 0, 4);
// inner wall of the king's court
const kx = 22, kz = 26, kw = 52, kd = 50;
bricks(kw, 3, 1.2, kx, 0, kz - kd / 2, walls); bricks(1.2, 3, kd, kx - kw / 2, 0, kz, walls);
bentar(kx - kw / 2, kz - 6, Math.PI / 2, 3, 2.6, 6);

// ---------- first courtyard: shrines, bathing pavilions with canals ----------
shrine(-34, -42, 6, 11); shrine(-20, -44, 4.5, 8); shrine(-46, -44, 4.5, 8);
water(30, -41, 34, 3); water(30, -29, 34, 3); water(14.5, -35, 3, 15); water(45.5, -35, 3, 15); water(30, -35, 10, 4);
pavilion(23, -35, 8, 6, .8, 2.8, 3.4); pavilion(37, -35, 8, 6, .8, 2.8, 3.4);

// ---------- middle: the great hall and the crowded houses ----------
pavilion(-24, 2, 26, 16, 1.4, 4.2, 6, 2, 6, 4);
for (const [x, z] of [[-48, -12], [-40, -12], [-48, 16], [-40, 18], [-6, -12], [-4, 16]]) house(x, z, 5.5, 4.5);

// ---------- king's court ----------
pavilion(kx, kz - 8, 18, 12, 1.8, 4, 5.2, 2, 4, 3);      // main pavilion
pavilion(kx - 14, kz + 12, 10, 8, 1.4, 3.4, 4.2); pavilion(kx + 14, kz + 12, 10, 8, 1.4, 3.4, 4.2);
pavilion(kx + 18, kz - 14, 7, 6, 1, 3, 3.4);
// servants' houses on terraces at the south end
for (let r = 0; r < 3; r++) { bricks(40, 0.9 * (r + 1), 5.5, -26, 0, 54 - r * 6); for (let i = 0; i < 4; i++) house(-42 + i * 10.5, 54 - r * 6, 6, 3.6, .9 * (r + 1)); }
// brick drain along the east wall
cuboid(1.4, .25, 80, new THREE.MeshStandardMaterial({ color: 0x8f4a36 }), W / 2 - 3, 0, 10);

// ---------- hotspots ----------
const POS = { wall: [-55, 6, 20], gate: [0, 19, -60], field: [0, 4, -94], guard: [-28, 9, -80], shrines: [-34, 12, -42], bath: [30, 7, -35],
  bentar: [0, 9, -22], hall: [-24, 14, 2], king: [kx, 14, kz - 8], terraces: [-26, 8, 48], well: [14, 3, -66], drain: [W / 2 - 3, 2, 30] };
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
document.getElementById('reset').onclick = () => { fly = { t0: performance.now(), a: ctl.target.clone(), b: new THREE.Vector3(0, 0, 8), pa: cam.position.clone(), pb: HOME() }; };

const HOME = () => new THREE.Vector3(120, 120, 150).multiplyScalar(box.clientWidth / box.clientHeight < .9 ? 1.55 : 1);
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
requestAnimationFrame(loop); box.classList.add('ready'); select(0, false);
