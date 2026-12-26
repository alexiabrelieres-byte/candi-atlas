// Muaro Jambi: a few temple compounds by the Batanghari, moved closer together. North is -Z.
import { THREE, scene, mat, roofs, walls, mesh, cuboid, bricks, roof, pavilion, tree, water, run } from '/3d/kit.js';

mesh(new THREE.BoxGeometry(800, 1, 800), mat.grass, 0, -.5, 0).castShadow = false;
// the Batanghari river along the north, and canals running south from it
const riv = mesh(new THREE.BoxGeometry(800, .4, 46), mat.water, 0, .05, -118); riv.castShadow = false;
water(-92, -40, 8, 110); water(0, -12, 200, 8); water(92, -40, 8, 110);
// boats on the canals
function boat(x, z, r = 0) { const g = new THREE.Group(); scene.add(g); g.position.set(x, .3, z); g.rotation.y = r;
  const hull = new THREE.Mesh(new THREE.CylinderGeometry(1.1, .6, 9, 10, 1, false, 0, Math.PI), mat.wood); hull.rotation.z = Math.PI / 2; hull.rotation.x = Math.PI / 2; hull.position.y = .9; g.add(hull);
  const hut = new THREE.Mesh(new THREE.BoxGeometry(2.2, 1.2, 1.6), mat.bamboo); hut.position.set(0, 1.4, 0); g.add(hut); return g; }
boat(-92, -70); boat(-30, -12, Math.PI / 2); boat(40, -118, Math.PI / 2); boat(-140, -112, Math.PI / 2);

// a walled compound on raised ground, with a moat all round
function compound(cx, cz, w, d) {
  const mw = 4;
  for (const [x, z, ww, dd] of [[cx, cz - d / 2 - mw, w + mw * 4, mw], [cx, cz + d / 2 + mw, w + mw * 4, mw], [cx - w / 2 - mw, cz, mw, d + mw * 2], [cx + w / 2 + mw, cz, mw, d + mw * 2]]) water(x, z, ww, dd);
  mesh(new THREE.BoxGeometry(w, .9, d), mat.yard, cx, .45, cz);
  const h = 2.4, t = 1.2, gate = 5;
  bricks((w - gate) / 2, h, t, cx - (gate + (w - gate) / 2) / 2, .9, cz - d / 2, walls); bricks((w - gate) / 2, h, t, cx + (gate + (w - gate) / 2) / 2, .9, cz - d / 2, walls);
  bricks(w, h, t, cx, .9, cz + d / 2, walls); bricks(t, h, d, cx - w / 2, .9, cz, walls); bricks(t, h, d, cx + w / 2, .9, cz, walls);
  // little bridge over the moat to the gate
  cuboid(gate, .4, mw + 2, mat.wood, cx, .6, cz - d / 2 - mw);
}
// a stepped brick temple: square terraces, a stair in front, small stupas on top
function temple(x, z, s, h, stupas = 1, y0 = .9) {
  let y = y0; const tiers = [[1, .34], [.78, .26], [.58, .2]];
  for (const [k, f] of tiers) { bricks(s * k, h * f, s * k, x, y, z); y += h * f; }
  bricks(3, h * .55, s * .3, x, y0, z - s / 2 - s * .12);            // stair
  for (const sx of [-1.8, 1.8]) mesh(new THREE.SphereGeometry(.7, 8, 6), mat.white, x + sx, y0 + 1.2, z - s / 2 - s * .25); // makara spouts, simplified
  const top = s * .58;
  const st = (px, pz, r) => { mesh(new THREE.CylinderGeometry(r, r * 1.1, r * .6, 14), mat.white, px, y + r * .3, pz);
    mesh(new THREE.SphereGeometry(r, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), mat.white, px, y + r * .6, pz);
    mesh(new THREE.CylinderGeometry(r * .12, r * .12, r * 1.1, 6), mat.stone, px, y + r * 1.6 + r * .55, pz); };
  st(x, z, top * .22);
  if (stupas > 1) for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) st(x + a * top * .34, z + b * top * .34, top * .1);
  return y;
}
// a wooden hall where monks may have lived and studied (a guess: nothing wooden survives)
function hall(x, z, w = 16, d = 8) { pavilion(x, z, w, d, 1.6, 3.2, 4.2, 1, 5, 2); }
// an unexcavated mound of buried bricks (menapo), with a tree on top
function menapo(x, z, r = 7) {
  const m = mesh(new THREE.SphereGeometry(r, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x7f9a52, roughness: 1, flatShading: true }), x, 0, z);
  m.scale.y = .38; tree(x + 1, z, .7);
}

// Candi Tinggi: main temple 16 x 16 m, 7.6 m high, with six smaller ones
compound(-40, 30, 56, 56); temple(-40, 34, 16, 7.6, 1);
for (const [x, z] of [[-58, 14], [-22, 14], [-58, 48], [-22, 48], [-58, 31], [-22, 31]]) temple(x, z, 4, 2.2, 1);
// Candi Gumpung: main temple with small stupas
compound(42, 30, 56, 56); temple(42, 34, 14, 6.4, 5); temple(28, 18, 4, 2, 1); temple(56, 18, 4, 2, 1);
// Candi Kedaton: the widest compound, with wooden halls
compound(0, 110, 88, 64); temple(0, 112, 15, 6.6, 1); temple(-20, 96, 6, 3, 1);
hall(-30, 124); hall(28, 124); hall(28, 100, 12, 8);
bricks(10, .6, 10, 18, .9, 126); // a brick floor
// the Telago Rajo pond
mesh(new THREE.BoxGeometry(34, .3, 22), mat.water, -110, .05, 60).castShadow = false;
// menapo still waiting to be dug
for (const [x, z, r] of [[110, 40, 7], [118, 80, 6], [-120, 120, 8], [80, 150, 6], [-80, 165, 7], [140, 120, 6], [-150, 20, 6]]) menapo(x, z, r);
// forest round the site
for (let i = 0; i < 40; i++) { const a = i * 2.399, r = 175 + (i % 5) * 9; tree(Math.cos(a) * r, Math.sin(a) * r * .9 + 40, .9 + (i % 3) * .15); }
for (let i = 0; i < 12; i++) tree(-170 + i * 30, -92, .9);

run({ river: [40, 3, -118], canal: [-92, 3, -50], moat: [-40, 3, -2], wall: [-68, 5, 40], tinggi: [-40, 12, 34], gumpung: [42, 13, 34],
      kedaton: [0, 12, 112], halls: [-30, 10, 124], pond: [-110, 3, 60], menapo: [110, 6, 40], raised: [-40, 2.5, 52], bricks: [18, 3, 126] },
    new THREE.Vector3(150, 170, 230), new THREE.Vector3(0, 0, 40));
