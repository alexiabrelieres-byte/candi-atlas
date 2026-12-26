// Shared kit for The Candi Atlas 3D reconstructions: simple models built from boxes, cones and cylinders,
// with drawn textures, carved ornaments, people, animals and plants. Units are roughly metres; north is -Z.
// Hotspot texts come from window.PAL (written by src/palace.py).
import * as THREE from '/vendor/three/three.module.min.js';
import { OrbitControls } from '/vendor/three/OrbitControls.js';
export { THREE };

export const P = window.PAL, box = document.getElementById('stage'), cv = document.getElementById('cv');
const SMALL = Math.min(screen.width, screen.height) < 700;
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true }); }
catch (e) { box.classList.add('nogl'); throw e; }
renderer.setPixelRatio(Math.min(devicePixelRatio, SMALL ? 1.5 : 2));
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
const SKY = 0xe6dcc6;
export const scene = new THREE.Scene(); scene.background = new THREE.Color(SKY); scene.fog = new THREE.Fog(SKY, 280, 560);
const cam = new THREE.PerspectiveCamera(40, 1, 1, 1200);
const ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.maxPolarAngle = Math.PI * 0.47; ctl.minDistance = 12; ctl.maxDistance = 480;
ctl.target.set(0, 0, 8); cam.position.set(120, 120, 150);

// warm late-afternoon light
scene.add(new THREE.HemisphereLight(0xfff0d6, 0x6b6a45, 1.25));
const sun = new THREE.DirectionalLight(0xffd7a3, 2.6); sun.position.set(-100, 110, -55); sun.castShadow = true;
sun.shadow.mapSize.set(SMALL ? 1024 : 2048, SMALL ? 1024 : 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = .4;
Object.assign(sun.shadow.camera, { left: -140, right: 140, top: 140, bottom: -140, near: 10, far: 420 });
scene.add(sun);

// ---------- small helpers ----------
let seed = 7; export const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const frameFns = []; export const onFrame = f => frameFns.push(f);
export const style = { ukel: true, roof: 'tile' };     // a scene can change these before it builds
function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; }
function tex(c, rx = 1, ry = 1, color = true) { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry);
  if (color) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }
function shade(hex, k) { const n = parseInt(hex.slice(1), 16); let r = n >> 16, gg = n >> 8 & 255, b = n & 255;
  r = Math.max(0, Math.min(255, r * (1 + k))); gg = Math.max(0, Math.min(255, gg * (1 + k))); b = Math.max(0, Math.min(255, b * (1 + k)));
  return `rgb(${r | 0},${gg | 0},${b | 0})`; }
function noise(g, w, h, n, a, dark = '#000', light = '#fff') { for (let i = 0; i < n; i++) { g.globalAlpha = a * Math.random(); g.fillStyle = Math.random() < .5 ? dark : light;
  const s = 1 + Math.random() * 3; g.fillRect(Math.random() * w, Math.random() * h, s, s); } g.globalAlpha = 1; }

// ---------- drawn textures ----------
const brickC = canvas(256, 128, (g, w, h) => { g.fillStyle = '#7d4433'; g.fillRect(0, 0, w, h); const bw = 32, bh = 12;
  for (let y = 0, r = 0; y < h; y += bh, r++) for (let x = -(r % 2) * bw / 2; x < w; x += bw) {
    const v = (Math.sin(x * 12.9 + y * 78.2) * 43758.5) % 1; g.fillStyle = shade('#b5553b', (v - .5) * .2); g.fillRect(x + 1, y + 1, bw - 2, bh - 2); }
  noise(g, w, h, 1500, .18); });
const tileC = canvas(256, 256, (g, w, h) => { g.fillStyle = '#7a3a24'; g.fillRect(0, 0, w, h); const rows = 8, rh = h / rows, tw = 21.33;
  for (let r = 0; r < rows; r++) for (let i = -1; i < 13; i++) { const x = i * tw + (r % 2) * tw / 2, y = r * rh, v = Math.random();
    g.fillStyle = shade('#c0613c', (v - .5) * .28); g.beginPath(); g.moveTo(x + 1, y); g.lineTo(x + tw - 1, y); g.lineTo(x + tw - 1, y + rh - 5);
    g.quadraticCurveTo(x + tw / 2, y + rh + 2, x + 1, y + rh - 5); g.fill();
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(x + 1, y + rh - 4, tw - 2, 3); }
  noise(g, w, h, 1800, .15); });
const thatchC = canvas(256, 256, (g, w, h) => { g.fillStyle = '#3e3326'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 2600; i++) { const x = Math.random() * w, y = Math.random() * h; g.strokeStyle = shade('#6a5a40', (Math.random() - .5) * .6); g.lineWidth = 1 + Math.random();
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + (Math.random() - .5) * 3, y + 10 + Math.random() * 14); g.stroke(); }
  for (let r = 0; r < 6; r++) { g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(0, r * h / 6 + h / 6 - 4, w, 4); } });
const woodC = canvas(64, 256, (g, w, h) => { g.fillStyle = '#7a4f30'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 40; i++) { const x = Math.random() * w; g.strokeStyle = shade('#7a4f30', (Math.random() - .6) * .5); g.lineWidth = .6 + Math.random() * 1.6;
    g.beginPath(); g.moveTo(x, 0); for (let y = 0; y <= h; y += 16) g.lineTo(x + Math.sin(y * .05 + i) * 2, y); g.stroke(); } });
const stoneC = canvas(128, 128, (g, w, h) => { g.fillStyle = '#8d8a83'; g.fillRect(0, 0, w, h); noise(g, w, h, 3000, .35, '#55524c', '#bdb9ae'); });
const bambooC = canvas(128, 128, (g, w, h) => { g.fillStyle = '#9c7b4c'; g.fillRect(0, 0, w, h); const s = 16;   // woven bamboo (gedhek)
  for (let y = 0; y < h; y += s) for (let x = 0; x < w; x += s) { const a = ((x + y) / s) % 2; g.fillStyle = a ? '#d2b07a' : '#c19f6a';
    g.fillRect(x + 1, y + 1, s - 2, s - 2); g.strokeStyle = 'rgba(80,55,25,.5)'; g.beginPath();
    if (a) { g.moveTo(x + 2, y + s / 2); g.lineTo(x + s - 2, y + s / 2); } else { g.moveTo(x + s / 2, y + 2); g.lineTo(x + s / 2, y + s - 2); } g.stroke(); } });
const grassC = canvas(256, 256, (g, w, h) => { g.fillStyle = '#86a058'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 60; i++) { g.fillStyle = shade('#86a058', (Math.random() - .5) * .22); g.globalAlpha = .5; g.beginPath(); g.arc(Math.random() * w, Math.random() * h, 8 + Math.random() * 30, 0, 7); g.fill(); }
  g.globalAlpha = 1; noise(g, w, h, 5000, .2, '#4d6a2e', '#c2d184'); });
const yardC = canvas(256, 256, (g, w, h) => { g.fillStyle = '#d4bd92'; g.fillRect(0, 0, w, h); noise(g, w, h, 5000, .25, '#9c855a', '#efe1bf'); });
const waterN = canvas(256, 256, (g, w, h) => { const d = g.createImageData(w, h);   // ripple normal map
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const a = 2 * Math.PI / w, nx = Math.cos(x * a * 3 + Math.sin(y * a * 2) * 2) * .5 + Math.cos((x + y) * a * 5) * .3,
    ny = Math.cos(y * a * 4 + Math.sin(x * a * 3) * 2) * .5 + Math.sin((x - y) * a * 6) * .3, i = (y * w + x) * 4;
    d.data[i] = 128 + nx * 60; d.data[i + 1] = 128 + ny * 60; d.data[i + 2] = 255; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); });
const TEX = { tile: tex(tileC), thatch: tex(thatchC), wood: tex(woodC), stone: tex(stoneC), bamboo: tex(bambooC), grass: tex(grassC), yard: tex(yardC), waterN: tex(waterN, 1, 1, false) };

export const mat = {
  brick: (rx, ry) => { const t = tex(brickC, rx, ry); return new THREE.MeshStandardMaterial({ map: t, roughness: .95 }); },
  roof: new THREE.MeshStandardMaterial({ map: TEX.tile, roughness: .85, side: THREE.DoubleSide }),
  thatch: new THREE.MeshStandardMaterial({ map: TEX.thatch, roughness: 1, side: THREE.DoubleSide }),
  ridge: new THREE.MeshStandardMaterial({ color: 0xa9512f, roughness: .8 }),
  wood: new THREE.MeshStandardMaterial({ map: TEX.wood, roughness: .8 }),
  stone: new THREE.MeshStandardMaterial({ map: TEX.stone, roughness: .9 }),
  iron: new THREE.MeshStandardMaterial({ color: 0x3a3a40, roughness: .5, metalness: .6 }),
  water: new THREE.MeshStandardMaterial({ color: 0x5c98a3, roughness: .5, metalness: 0, transparent: true, opacity: .9, normalMap: TEX.waterN, normalScale: new THREE.Vector2(.22, .22) }),
  grass: new THREE.MeshStandardMaterial({ map: TEX.grass, roughness: 1 }),
  yard: new THREE.MeshStandardMaterial({ map: TEX.yard, roughness: 1 }),
  leaf: new THREE.MeshStandardMaterial({ color: 0x4f7a3a, roughness: 1, flatShading: true }),
  bamboo: new THREE.MeshStandardMaterial({ map: TEX.bamboo, roughness: .9 }),
  white: new THREE.MeshStandardMaterial({ color: 0xece4d2, roughness: .9 }),
};
const M = c => new THREE.MeshStandardMaterial({ color: c, roughness: .9 });
const leafM = [0x4f7a3a, 0x3f6a32, 0x5d8a3e, 0x46733a].map(c => new THREE.MeshStandardMaterial({ color: c, roughness: 1, flatShading: true }));
const palmM = new THREE.MeshStandardMaterial({ color: 0x5a8a3c, roughness: 1, side: THREE.DoubleSide, flatShading: true });
const skinM = [0x8a5a3b, 0x9b6a45, 0x7a4c30].map(M), hairM = M(0x1d1712);
const clothM = [0x3c3f6b, 0x6b3b2a, 0xa8833f, 0x2f4d45, 0x7d2f2f, 0xd8cfb8, 0x5a4632].map(M), robeM = M(0xa8642c);

export const roofs = new THREE.Group(), walls = new THREE.Group(), detail = new THREE.Group(), roofDetail = new THREE.Group();
scene.add(roofs, walls, detail); roofs.add(roofDetail);
const live = new THREE.Group(); detail.add(live);   // things that move are kept apart from the static details
export function mesh(geo, m, x, y, z, parent = scene) { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; parent.add(o); return o; }
export function cuboid(w, h, d, m, x, y, z, parent) { return mesh(new THREE.BoxGeometry(w, h, d), m, x, y + h / 2, z, parent); }
export function bricks(w, h, d, x, y, z, parent) { return cuboid(w, h, d, mat.brick(Math.max(w, d) / 6, h / 3), x, y, z, parent); }
// a brick base with a plinth below and a cornice band on top, the way temple feet are moulded
export function podium(w, h, d, x, y, z, parent) {
  bricks(w + .5, h * .22, d + .5, x, y, z, parent); bricks(w, h * .58, d, x, y + h * .22, z, parent); bricks(w + .35, h * .2, d + .35, x, y + h * .8, z, parent);
}
// steps up to a base, on the side facing `dir` (+1 = south, -1 = north)
export function stair(x, z, wide, h, dir = -1, y = 0, n = 0) { n = n || Math.max(2, Math.round(h / .28)); const run = .32;
  for (let i = 0; i < n; i++) bricks(wide, h * (i + 1) / n, run, x, y, z + dir * (n - i - .5) * run); }

// ---------- roofs ----------
// a hip roof with a ridge, drawn tiles, an overhanging eave, a ridge cap and ornaments
function hipGeo(w, d, h, ridge) {
  const pos = [], uv = [], A = new THREE.Vector3(), B = new THREE.Vector3(), e1 = new THREE.Vector3(), e2 = new THREE.Vector3(), q = new THREE.Vector3();
  const face = (a, b, c, dd) => { e1.subVectors(b, a).normalize(); e2.subVectors(dd, a); e2.sub(e1.clone().multiplyScalar(e2.dot(e1))).normalize();
    const put = p => { pos.push(p.x, p.y, p.z); q.subVectors(p, a); uv.push(q.dot(e1) / 2.2, q.dot(e2) / 2.2); };
    put(a); put(b); put(c); put(a); put(c); put(dd); };
  const x = w / 2, z = d / 2, r = ridge / 2, V = (a, b, c) => new THREE.Vector3(a, b, c);
  if (w >= d) { face(V(-x, 0, z), V(x, 0, z), V(r, h, 0), V(-r, h, 0)); face(V(x, 0, -z), V(-x, 0, -z), V(-r, h, 0), V(r, h, 0));
    face(V(x, 0, z), V(x, 0, -z), V(r, h, 0), V(r, h, 0)); face(V(-x, 0, -z), V(-x, 0, z), V(-r, h, 0), V(-r, h, 0)); }
  else { face(V(x, 0, z), V(x, 0, -z), V(0, h, -r), V(0, h, r)); face(V(-x, 0, -z), V(-x, 0, z), V(0, h, r), V(0, h, -r));
    face(V(-x, 0, z), V(x, 0, z), V(0, h, r), V(0, h, r)); face(V(x, 0, -z), V(-x, 0, -z), V(0, h, -r), V(0, h, -r)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.computeVertexNormals(); return g;
}
// a flared eave: a shallow band from the roof's foot outwards
function eaveGeo(w, d, out, drop) {
  const pos = [], uv = [], x = w / 2, z = d / 2, X = x + out, Z = z + out;
  const quad = (a, b, c, dd, len) => { pos.push(...a, ...b, ...c, ...a, ...c, ...dd); uv.push(0, 1, len, 1, len, 0, 0, 1, len, 0, 0, 0); };
  quad([-X, -drop, Z], [X, -drop, Z], [x, 0, z], [-x, 0, z], w / 2.2); quad([X, -drop, -Z], [-X, -drop, -Z], [-x, 0, -z], [x, 0, -z], w / 2.2);
  quad([X, -drop, Z], [X, -drop, -Z], [x, 0, -z], [x, 0, z], d / 2.2); quad([-X, -drop, -Z], [-X, -drop, Z], [-x, 0, z], [-x, 0, -z], d / 2.2);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.computeVertexNormals(); return g;
}
export function curl(x, y, z, s, ry, m = mat.ridge, parent = roofDetail) {   // an upturned curl (ukel)
  const u = mesh(new THREE.TorusGeometry(.5 * s, .16 * s, 6, 12, Math.PI * 1.4), m, x, y, z, parent); u.rotation.set(0, ry, Math.PI * .3); return u; }
export function roof(x, y, z, w, d, h, tiers = 1, o = {}) {
  const m = (o.roof || style.roof) === 'thatch' ? mat.thatch : mat.roof, ukel = o.ukel ?? style.ukel;
  let top = y;
  for (let i = 0; i < tiers; i++) {
    const s = 1 - i * .42, W = w * s * 1.12, D = d * s * 1.12, H = h * (i ? .8 : 1), by = y + i * h * .62, ridge = Math.max(Math.abs(W - D) * .9, Math.min(W, D) * .08);
    mesh(hipGeo(W, D, H, ridge), m, x, by, z, roofs);
    const ev = Math.min(W, D) * .09 + .3; mesh(eaveGeo(W, D, ev, ev * .45), m, x, by, z, roofs);
    // ridge cap along the top
    const along = W >= D; cuboid(along ? ridge + .3 : .35, .3, along ? .35 : ridge + .3, mat.ridge, x, by + H - .12, z, roofDetail);
    if (ukel) {   // curls at the ridge ends and on the eave corners
      for (const sg of [-1, 1]) curl(along ? x + sg * ridge / 2 : x, by + H + .2, along ? z : z + sg * ridge / 2, Math.min(1.4, .3 + h * .12), along ? 0 : Math.PI / 2);
      if (i === 0) for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) curl(x + a * (W / 2 + ev * .9), by - ev * .4, z + b * (D / 2 + ev * .9), Math.min(1.1, .3 + h * .1), Math.atan2(a, b));
    }
    top = by + H;
  }
  // a finial (mustaka) on the top
  mesh(new THREE.SphereGeometry(.35 + h * .04, 10, 8), mat.ridge, x, top + .25, z, roofDetail);
  if (tiers > 1) mesh(new THREE.ConeGeometry(.25, 1.2, 8), mat.ridge, x, top + 1, z, roofDetail);
}
// an open pavilion (bale / pendopo): moulded brick base, stone pillar bases, wooden pillars, tiled roof
export function pavilion(x, z, w, d, base = 1.2, col = 3.4, rh = 4, tiers = 1, nx = 3, nz = 2, o = {}) {
  podium(w, base, d, x, 0, z); if (base > .7) stair(x, z - d / 2 - .2, Math.min(3, w * .3), base, -1);
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    const px = x - w / 2 + 1 + i * (w - 2) / (nx - 1), pz = z - d / 2 + 1 + j * (d - 2) / (nz - 1);
    cuboid(.8, .4, .8, mat.stone, px, base, pz); mesh(new THREE.CylinderGeometry(.22, .25, col, 8), mat.wood, px, base + .4 + col / 2, pz);
  }
  // beams joining the pillar tops
  for (const s of [-1, 1]) { cuboid(w - 1.6, .3, .3, mat.wood, x, base + .4 + col - .3, z + s * (d / 2 - 1)); cuboid(.3, .3, d - 1.6, mat.wood, x + s * (w / 2 - 1), base + .4 + col - .3, z); }
  roof(x, base + .4 + col, z, w, d, rh, tiers, o);
}
// a small house with walls of woven bamboo and a wooden door
export function house(x, z, w = 5, d = 4, y = 0) {
  podium(w + .6, .6, d + .6, x, y, z); cuboid(w, 2.4, d, mat.bamboo, x, y + .6, z);
  cuboid(.9, 1.8, .08, mat.wood, x, y + .6, z - d / 2 - .02);
  for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) cuboid(.22, 2.4, .22, mat.wood, x + a * w / 2, y + .6, z + b * d / 2);
  roof(x, y + 3, z, w, d, 2.6);
}
// a stepped brick shrine with mouldings and a stair
export function shrine(x, z, s = 5, h = 9) {
  let y = 0; const steps = [[1, .22], [.82, .34], [.66, .16], [.52, .12], [.38, .1], [.24, .06]];
  for (const [k, f] of steps) { bricks(s * k, h * f, s * k, x, y, z); bricks(s * k + .25, h * f * .14, s * k + .25, x, y + h * f * .86, z); y += h * f; }
  stair(x, z - s / 2 - .1, s * .26, h * .22, -1);
  cuboid(.5, 1, .5, mat.stone, x, y, z);
}
// a split gate (candi bentar)
export function bentar(x, z, rot = 0, gap = 3, s = 3.4, h = 8) {
  const g = new THREE.Group(); scene.add(g); g.position.set(x, 0, z); g.rotation.y = rot;
  for (const side of [-1, 1]) { let y = 0; for (const [k, f] of [[1, .4], [.85, .2], [.7, .16], [.52, .14], [.32, .1]]) {
    bricks(s * k, h * f, s, side * (gap / 2 + s / 2), y, 0, g); bricks(s * k + .2, h * f * .12, s + .2, side * (gap / 2 + s / 2), y + h * f * .88, 0, g); y += h * f; }
    curl(side * (gap / 2 + s / 2), h + .4, 0, 1, Math.PI / 2, mat.brick(.3, .3), g); }
}

// ---------- carved ornaments ----------
// a kala face over a doorway, drawn as a relief and lit with a bump map
const kalaC = canvas(256, 256, (g, w, h) => {
  g.lineCap = g.lineJoin = 'round';
  const blob = (x, y, rx, ry, c) => { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); };
  for (const s of [-1, 1]) { for (let i = 0; i < 4; i++) { g.strokeStyle = '#b0b0b0'; g.lineWidth = 14; g.beginPath(); g.arc(128 + s * (70 + i * 10), 60 + i * 38, 22, s > 0 ? Math.PI : 0, s > 0 ? 2.4 * Math.PI : 1.4 * Math.PI, s < 0); g.stroke(); } }
  blob(128, 118, 92, 92, '#a0a0a0');                     // face
  for (const s of [-1, 1]) { g.strokeStyle = '#d8d8d8'; g.lineWidth = 12; g.beginPath(); g.arc(128 + s * 40, 82, 30, Math.PI * 1.1, Math.PI * 1.9); g.stroke();  // brows
    blob(128 + s * 40, 100, 24, 22, '#e6e6e6'); blob(128 + s * 40, 102, 11, 11, '#3a3a3a');                                      // eyes
    g.strokeStyle = '#d0d0d0'; g.lineWidth = 9; g.beginPath(); g.arc(128 + s * 86, 128, 16, 0, Math.PI * 2); g.stroke(); }      // cheek curls
  blob(128, 134, 20, 16, '#cfcfcf'); blob(122, 138, 5, 5, '#444'); blob(134, 138, 5, 5, '#444');                                 // nose
  g.fillStyle = '#2e2e2e'; g.beginPath(); g.moveTo(66, 160); g.quadraticCurveTo(128, 232, 190, 160); g.quadraticCurveTo(128, 180, 66, 160); g.fill();  // mouth
  g.fillStyle = '#ececec'; for (let i = 0; i < 8; i++) g.fillRect(78 + i * 13, 164 + Math.abs(i - 3.5) * -1.5, 9, 13);
  for (const s of [-1, 1]) { g.beginPath(); g.moveTo(128 + s * 52, 166); g.lineTo(128 + s * 44, 200); g.lineTo(128 + s * 38, 168); g.fill(); }  // fangs
  g.strokeStyle = '#c4c4c4'; g.lineWidth = 10; g.beginPath(); g.moveTo(70, 34); for (let i = 0; i <= 6; i++) g.lineTo(70 + i * 19.3, 34 - (i % 2) * 18); g.stroke(); // crown
});
const kalaBump = tex(canvas(256, 256, (g, w, h) => { g.fillStyle = '#5a5a5a'; g.fillRect(0, 0, w, h); g.drawImage(kalaC, 0, 0); }), 1, 1, false),
  kalaMap = tex(canvas(256, 256, (g, w, h) => { g.drawImage(kalaC, 0, 0); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#c9714f'; g.fillRect(0, 0, w, h);
    g.globalCompositeOperation = 'destination-in'; g.drawImage(kalaC, 0, 0); }));
export function kala(x, y, z, ry = 0, s = 3, parent = scene) {
  const m = new THREE.MeshStandardMaterial({ map: kalaMap, bumpMap: kalaBump, bumpScale: 10, roughness: .9, alphaTest: .4 });
  const o = mesh(new THREE.PlaneGeometry(s, s), m, x, y, z, parent); o.rotation.y = ry; o.castShadow = false; return o;
}
// a makara: the sea creature with an elephant's trunk that guards temple stairs
export function makara(x, y, z, ry = 0, s = 1, m = mat.stone) {
  const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; g.scale.setScalar(s); detail.add(g);
  const add = (geo, px, py, pz, rx = 0, rz = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(px, py, pz); o.rotation.set(rx, 0, rz); o.castShadow = true; g.add(o); return o; };
  add(new THREE.BoxGeometry(1, .5, 2.2), 0, .25, 0);                       // base block
  add(new THREE.BoxGeometry(.9, 1.1, 1.2), 0, 1, .4);                     // head
  add(new THREE.BoxGeometry(.8, .3, .9), 0, .65, -.45);                   // lower jaw
  add(new THREE.TorusGeometry(.5, .17, 6, 12, Math.PI * 1.3), 0, 1.7, -.3, 0, 0).rotation.y = Math.PI / 2;  // trunk curling up
  for (const sx of [-.46, .46]) add(new THREE.SphereGeometry(.14, 8, 6), sx, 1.25, 0);    // eyes
  add(new THREE.SphereGeometry(.3, 8, 6), 0, .95, -.55);                  // a small lion in its mouth
  return g;
}

// ---------- people and animals ----------
const pick = a => a[Math.floor(rnd() * a.length)];
// a standing figure about 1.6 m tall: wrapped cloth, bare or covered top, a head with a bun or headcloth
export function person(x, z, o = {}) {
  const g = new THREE.Group(), s = o.s || 1, skin = pick(skinM), cloth = o.robe ? robeM : (o.cloth || pick(clothM)), sit = o.sit;
  const add = (geo, m, px, py, pz) => { const k = new THREE.Mesh(geo, m); k.position.set(px, py, pz); k.castShadow = true; g.add(k); return k; };
  if (sit) add(new THREE.CylinderGeometry(.34, .42, .4, 8), cloth, 0, .2, 0);
  else add(new THREE.CylinderGeometry(.2, .27, .88, 8), cloth, 0, .44, 0);
  const ty = sit ? .4 : .88;
  add(new THREE.CylinderGeometry(.17, .15, .55, 8), o.robe || o.top ? cloth : skin, 0, ty + .27, 0);
  for (const sx of [-.21, .21]) { const a = add(new THREE.CylinderGeometry(.05, .05, .5, 6), skin, sx, ty + .24, 0); a.rotation.z = sx * (o.carry ? -3 : .3); if (o.carry) a.position.y = ty + .6; }
  add(new THREE.SphereGeometry(.12, 10, 8), skin, 0, ty + .68, 0);
  if (o.robe) { /* monks shave their heads */ }
  else if (rnd() < .5) add(new THREE.SphereGeometry(.07, 8, 6), hairM, 0, ty + .76, .08);           // a bun
  else add(new THREE.CylinderGeometry(.13, .13, .08, 10), pick(clothM), 0, ty + .76, 0);             // a headcloth
  if (o.carry) add(new THREE.SphereGeometry(.2, 10, 8), mat.ridge, 0, ty + 1, 0);                    // a jar on the head
  if (o.spear) { const sp = add(new THREE.CylinderGeometry(.025, .025, 2.4, 5), mat.wood, .3, 1.2, 0); add(new THREE.ConeGeometry(.05, .25, 5), mat.iron, .3, 2.5, 0); }
  g.position.set(x, o.y || 0, z); g.rotation.y = o.ry ?? rnd() * 6.28; g.scale.setScalar(s); (o.parent || detail).add(g); return g;
}
// someone walking back and forth along a path of [x, z] points
export function walker(path, o = {}) {
  const g = person(path[0][0], path[0][1], { ...o, parent: live }), segs = []; let L = 0;
  for (let i = 1; i < path.length; i++) { const l = Math.hypot(path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]); segs.push([path[i - 1], path[i], L, l]); L += l; }
  const sp = o.speed || 1.1, t0 = rnd() * L * 2, y = o.y || 0;
  onFrame(t => { let d = (t * sp + t0) % (2 * L), back = d > L; if (back) d = 2 * L - d;
    const [a, b, l0, l] = segs.find(s => d <= s[2] + s[3]) || segs[segs.length - 1], k = (d - l0) / l;
    g.position.set(a[0] + (b[0] - a[0]) * k, y + Math.abs(Math.sin(t * 7 + t0)) * .04, a[1] + (b[1] - a[1]) * k);
    g.rotation.y = Math.atan2(b[0] - a[0], b[1] - a[1]) + (back ? Math.PI : 0); });
  return g;
}
export function chicken(x, z) {
  const g = new THREE.Group(), c = rnd() < .5 ? M(0x8a4b22) : M(0xe9e1cf);
  const b = new THREE.Mesh(new THREE.SphereGeometry(.18, 8, 6), c); b.scale.set(1, .85, 1.3); b.position.y = .22; g.add(b);
  const h = new THREE.Mesh(new THREE.SphereGeometry(.08, 8, 6), c); h.position.set(0, .38, .2); g.add(h);
  const cm = new THREE.Mesh(new THREE.BoxGeometry(.03, .07, .08), M(0xc0302a)); cm.position.set(0, .46, .2); g.add(cm);
  const tl = new THREE.Mesh(new THREE.ConeGeometry(.08, .22, 5), M(0x2b3a2a)); tl.position.set(0, .36, -.2); tl.rotation.x = -.8; g.add(tl);
  g.position.set(x, 0, z); g.rotation.y = rnd() * 6.28; live.add(g);
  const ph = rnd() * 9; onFrame(t => { const p = Math.max(0, Math.sin(t * 2.2 + ph)); g.rotation.x = p * .5; g.rotation.y += Math.sin(t * .7 + ph) * .004; });
  return g;
}
export function buffalo(x, z, ry = 0) {
  const g = new THREE.Group(), m = M(0x4a4542), add = (geo, px, py, pz) => { const o = new THREE.Mesh(geo, m); o.position.set(px, py, pz); o.castShadow = true; g.add(o); return o; };
  add(new THREE.BoxGeometry(1.1, 1, 2.3), 0, 1.15, 0); add(new THREE.BoxGeometry(.6, .6, .7), 0, 1.2, 1.4);
  for (const sx of [-.4, .4]) for (const sz of [-.85, .85]) add(new THREE.CylinderGeometry(.11, .1, .7, 6), sx, .35, sz);
  const horn = new THREE.Mesh(new THREE.TorusGeometry(.5, .07, 5, 12, Math.PI), M(0xcfc6b0)); horn.position.set(0, 1.55, 1.35); horn.rotation.x = -.3; g.add(horn);
  g.position.set(x, 0, z); g.rotation.y = ry; detail.add(g); return g;
}

// ---------- plants ----------
// a big shady tree; leaf colour and shape vary from tree to tree
export function tree(x, z, s = 1) {
  mesh(new THREE.CylinderGeometry(.5 * s, .8 * s, 6 * s, 7), mat.wood, x, 3 * s, z);
  const m = pick(leafM), n = 3 + Math.floor(rnd() * 3);
  for (let i = 0; i < n; i++) { const a = i / n * 6.28 + rnd(), r = i ? 2 + rnd() : 0;
    mesh(new THREE.IcosahedronGeometry((i ? 2.4 + rnd() * .8 : 3.6) * s, 0), m, x + Math.cos(a) * r * s, (i ? 6.8 + rnd() * 2.4 : 8) * s, z + Math.sin(a) * r * s); }
}
export function palm(x, z, s = 1) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); detail.add(g); const lean = (rnd() - .5) * .5, dir = rnd() * 6.28;
  let px = 0, py = 0, pz = 0; for (let i = 0; i < 5; i++) { const t = new THREE.Mesh(new THREE.CylinderGeometry(.18, .24, 2.2, 6), mat.wood);
    const k = lean * (i / 5); t.position.set(px, py + 1.1, pz); t.rotation.set(Math.sin(dir) * k, 0, Math.cos(dir) * k); t.castShadow = true; g.add(t);
    px += Math.cos(dir) * k * 2.2 * .5; pz -= Math.sin(dir) * k * 2.2 * .5; py += 2.1; }
  for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28, f = new THREE.Mesh(new THREE.PlaneGeometry(4, .9, 3, 1), palmM);
    const p = f.geometry.attributes.position; for (let j = 0; j < p.count; j++) { const u = p.getX(j) + 2; p.setY(j, p.getY(j) * (1 - u / 5)); p.setZ(j, -u * u * .09); }
    f.geometry.translate(2, 0, 0); f.position.set(px, py, pz); f.rotation.set(0, a, .25); f.castShadow = true; g.add(f); }
  return g;
}
export function banana(x, z, s = 1) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); detail.add(g);
  const t = new THREE.Mesh(new THREE.CylinderGeometry(.18, .25, 2.2, 7), M(0x7d8a4a)); t.position.y = 1.1; g.add(t);
  for (let i = 0; i < 6; i++) { const f = new THREE.Mesh(new THREE.PlaneGeometry(2.2, .7, 2, 1), palmM); f.geometry.translate(1.1, 0, 0);
    f.position.y = 2.1; f.rotation.set(rnd() * .4, i * 1.05, .5 + rnd() * .5); f.castShadow = true; g.add(f); }
  return g;
}
export function bush(x, z, s = 1) { const m = pick(leafM); for (let i = 0; i < 3; i++) mesh(new THREE.IcosahedronGeometry((.6 + rnd() * .4) * s, 0), m, x + (rnd() - .5) * s, .5 * s, z + (rnd() - .5) * s, detail); }
// a frangipani (kamboja) tree with white flowers, often planted near shrines
export function frangipani(x, z, s = 1) {
  mesh(new THREE.CylinderGeometry(.15 * s, .25 * s, 2.4 * s, 6), mat.wood, x, 1.2 * s, z, detail);
  for (let i = 0; i < 4; i++) { const a = i * 1.6, px = x + Math.cos(a) * 1.1 * s, pz = z + Math.sin(a) * 1.1 * s;
    mesh(new THREE.IcosahedronGeometry(.8 * s, 0), leafM[2], px, 2.7 * s, pz, detail);
    for (let j = 0; j < 4; j++) mesh(new THREE.SphereGeometry(.13 * s, 5, 4), mat.white, px + (rnd() - .5) * 1.2 * s, 3.2 * s, pz + (rnd() - .5) * 1.2 * s, detail); }
}
// lotus leaves and flowers floating on a pool
export function lotus(x, z, w, d, n = 8, y = .22) { const lm = M(0x4f8a3e), fm = M(0xe7a0b4);
  for (let i = 0; i < n; i++) { const px = x + (rnd() - .5) * w * .85, pz = z + (rnd() - .5) * d * .85;
    const l = mesh(new THREE.CircleGeometry(.35 + rnd() * .3, 10, .3, 5.9).rotateX(-Math.PI / 2), lm, px, y, pz, detail); l.castShadow = false;
    if (rnd() < .4) mesh(new THREE.ConeGeometry(.14, .25, 6), fm, px + .1, y + .12, pz, detail); } }
// a scatter of plants over an area, skipping anything `avoid(x, z)` says is in the way
export function scatter(x0, x1, z0, z1, n, avoid = () => false, kinds = [palm, banana, bush, bush]) {
  for (let i = 0, tries = 0; i < n && tries < n * 20; tries++) { const x = x0 + rnd() * (x1 - x0), z = z0 + rnd() * (z1 - z0); if (avoid(x, z)) continue;
    pick(kinds)(x, z, .8 + rnd() * .5); i++; }
}
// a river boat with a small roofed shelter and someone on board
export function boat(x, z, r = 0, hut = true) { const g = new THREE.Group(); scene.add(g); g.position.set(x, .3, z); g.rotation.y = r;
  const hull = new THREE.Mesh(new THREE.CylinderGeometry(1.1, .6, 9, 10, 1, false, 0, Math.PI), mat.wood); hull.rotation.z = Math.PI / 2; hull.rotation.x = Math.PI / 2; hull.position.y = .9; hull.castShadow = true; g.add(hull);
  if (hut) { const h = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.2, 1.6), mat.bamboo); h.position.set(0, 1.4, 0); h.castShadow = true; g.add(h); }
  person(3, 0, { parent: g, y: .5 }); return g; }
export function water(x, z, w, d) { const o = mesh(new THREE.BoxGeometry(w, .3, d), mat.water, x, .05, z); o.castShadow = false; return o; }

// ---------- finishing touches done once the scene is built ----------
// textures repeat by size, so a long river and a small pool get ripples and grass of the same scale
function fitUVs() {
  const per = new Map([[mat.water, 14], [mat.grass, 30], [mat.yard, 10]]);
  scene.traverse(o => { if (!o.isMesh || !per.has(o.material) || !o.geometry.parameters?.width) return;
    const { width: w, depth: d } = o.geometry.parameters, k = per.get(o.material), uv = o.geometry.attributes.uv;
    o.geometry = o.geometry.clone(); const u2 = o.geometry.attributes.uv; for (let i = 0; i < u2.count; i++) u2.setXY(i, uv.getX(i) * w / k, uv.getY(i) * d / k); u2.needsUpdate = true; });
}
// join the many small still parts that share a material into one mesh each, so phones draw them quickly
function mergeStatic(group) {
  group.updateMatrixWorld(true); const by = new Map(), drop = [];
  group.traverse(o => { if (!o.isMesh || o.parent === null) return; let p = o; while (p) { if (p === live) return; p = p.parent; }
    if (!by.has(o.material)) by.set(o.material, []); by.get(o.material).push(o); drop.push(o); });
  for (const o of drop) o.parent.remove(o);
  for (const [m, list] of by) {
    const pos = [], nor = [], uv = [], v = new THREE.Vector3(), nm = new THREE.Matrix3();
    for (const o of list) { const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry, p = g.attributes.position, n = g.attributes.normal, t = g.attributes.uv;
      nm.getNormalMatrix(o.matrixWorld);
      for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld); pos.push(v.x, v.y, v.z);
        v.fromBufferAttribute(n, i).applyMatrix3(nm).normalize(); nor.push(v.x, v.y, v.z); uv.push(t ? t.getX(i) : 0, t ? t.getY(i) : 0); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
    const o = new THREE.Mesh(g, m); o.castShadow = true; o.receiveShadow = true; group.add(o);
  }
}

// ---------- hotspots ----------
export function run(POS, HOMEV, HT) {
fitUVs(); mergeStatic(detail); mergeStatic(roofDetail);
const layer = document.getElementById('hs'), card = document.getElementById('info'), dots = [];
P.spots.forEach((s, i) => {
  const b = document.createElement('button'); b.type = 'button'; b.className = 'hs'; b.textContent = i + 1; b.setAttribute('aria-label', `${i + 1}. ${s.t}`);
  b.onclick = () => select(i, true); layer.append(b); dots.push({ b, v: new THREE.Vector3(...POS[s.k]), x: 0, y: 0 });
});
let cur = -1, fly = null;
function select(i, go) {
  cur = i; const s = P.spots[i]; dots.forEach((d, j) => d.b.setAttribute('aria-pressed', j === i));
  card.querySelector('h3').textContent = `${i + 1}. ${s.t}`; card.querySelector('.tx').textContent = s.x;
  card.querySelector('.ev').textContent = s.e; card.querySelector('.ev').hidden = !s.e;
  document.getElementById('cnt').textContent = `${i + 1} / ${P.spots.length}`;
  if (go) { const v = dots[i].v, dir = cam.position.clone().sub(ctl.target).normalize(); const dist = Math.min(110, Math.max(45, cam.position.distanceTo(ctl.target)));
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
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches, v3 = new THREE.Vector3(), t0 = performance.now();
function place() {   // put the numbers on screen, then push apart any that would sit on top of each other
  const w = box.clientWidth, h = box.clientHeight, gap = w < 620 ? 32 : 38, vis = [];
  for (const d of dots) { v3.copy(d.v).project(cam); d.on = v3.z < 1 && Math.abs(v3.x) < 1.05 && Math.abs(v3.y) < 1.05;
    if (d.on) { d.x = (v3.x + 1) / 2 * w; d.y = (1 - v3.y) / 2 * h; vis.push(d); } }
  for (let it = 0; it < 6; it++) for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++) {
    const a = vis[i], b = vis[j]; let dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy);
    if (l < gap) { if (l < .01) { dx = 1; dy = 0; l = 1; } const k = (gap - l) / 2 / l; a.x -= dx * k; a.y -= dy * k; b.x += dx * k; b.y += dy * k; } }
  for (const d of dots) { d.b.style.display = d.on ? '' : 'none'; if (d.on) d.b.style.transform = `translate(${d.x - 18}px,${d.y - 18}px)`; }
}
function frame(now) {
  if (fly) { const k = reduce ? 1 : Math.min(1, (now - fly.t0) / 900), e = 1 - Math.pow(1 - k, 3);
    ctl.target.lerpVectors(fly.a, fly.b, e); cam.position.lerpVectors(fly.pa, fly.pb, e); if (k >= 1) fly = null; }
  ctl.update();
  const t = reduce ? 0 : (now - t0) / 1000, dist = cam.position.distanceTo(ctl.target);
  detail.visible = roofDetail.visible = dist < 300;
  scene.fog.near = Math.max(200, dist * 1.1); scene.fog.far = scene.fog.near + 320;   // haze only far beyond what you are looking at     // the small things only when close enough to see them
  TEX.waterN.offset.set(t * .012, t * .007);
  if (detail.visible) for (const f of frameFns) f(t);
  renderer.render(scene, cam); place();
}
function loop(now) { frame(now); requestAnimationFrame(loop); }
ctl.target.copy(HT); box.classList.add('ready'); select(0, false);
window.__3d = { frame, cam, ctl };
if (!window.__noloop) requestAnimationFrame(loop);
}
