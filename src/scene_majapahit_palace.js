import { THREE, scene, P, mat, roofs, walls, mesh, cuboid, bricks, roof, pavilion, house, shrine, bentar, tree, water, run,
  kala, podium, stair, curl, person, walker, chicken, buffalo, palm, banana, bush, frangipani, lotus, scatter } from '/3d/kit.js';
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
// north gate: a tall paduraksa built in the shape of Bajang Ratu (about 16.5 m high), with the poem's iron doors
(() => { const z = -D / 2, g = new THREE.Group(); scene.add(g);
  const B = (w, h, d, x, y, zz) => bricks(w, h, d, x, y, z + zz, g), S = (w, h, d, x, y, zz) => cuboid(w, h, d, mat.stone, x, y, z + zz, g);
  // foot (kaki): a moulded base with stairs on both sides
  B(12.4, .5, 9, 0, 0, 0); B(11.6, 1, 8.2, 0, .5, 0); B(12, .3, 8.6, 0, 1.5, 0);
  for (const dir of [-1, 1]) { for (let i = 0; i < 6; i++) S(3, 1.8 * (i + 1) / 6, .34, 0, 0, dir * (4.3 + (5.5 - i) * .34));
    for (const sx of [-1.7, 1.7]) { S(.45, 2.1, 2.2, sx, 0, dir * 5.2); const c = mesh(new THREE.TorusGeometry(.42, .16, 6, 10, Math.PI * 1.3), mat.stone, sx, 2.2, z + dir * 6.1, g); c.rotation.y = Math.PI / 2; } }
  // body (badan): piers either side of a stone-framed doorway
  const y0 = 1.8, bh = 6.4, dw = 2.6, dh = 4.8, bw = 9, bd = 6.6;
  B((bw - dw) / 2, bh, bd, -(dw + (bw - dw) / 2) / 2, y0, 0); B((bw - dw) / 2, bh, bd, (dw + (bw - dw) / 2) / 2, y0, 0); B(dw, bh - dh, bd, 0, y0 + dh, 0);
  for (const f of [-1, 1]) { const fz = f * (bd / 2 + .06);
    S(.35, dh, .2, -dw / 2 - .17, y0, fz); S(.35, dh, .2, dw / 2 + .17, y0, fz); S(dw + 1.04, .4, .22, 0, y0 + dh, fz);           // andesite door frame
    for (const px of [-3.9, -2.2, 2.2, 3.9]) B(.5, bh - .6, .2, px, y0 + .3, f * (bd / 2 + .08));                         // pilasters
    kala(0, y0 + dh + 1.05, z + f * (bd / 2 + .2), f > 0 ? 0 : Math.PI, 2.3, g); }
  B(bw + .6, .35, bd + .6, 0, y0, 0); B(bw + .7, .4, bd + .7, 0, y0 + bh - .4, 0);                                         // base and cornice bands
  for (const s of [-1, 1]) { const dr = mesh(new THREE.BoxGeometry(dw / 2 - .05, dh - .1, .18), mat.iron, s * dw / 4, y0 + dh / 2, z - bd / 2 + .4, g); dr.rotation.y = s * .5;
    for (let i = 0; i < 4; i++) mesh(new THREE.SphereGeometry(.07, 6, 4), mat.ridge, s * (dw / 4 + .3), y0 + .8 + i * 1.1, z - bd / 2 + .2, g); }   // iron studs
  // wings (sayap): walls stepping down to the compound wall
  for (const sx of [-1, 1]) { B(1.6, 5, 2, sx * (bw / 2 + .8), 0, 0); B(1.4, 4.2, 2, sx * (bw / 2 + 2.3), 0, 0); for (const k of [0, 1]) B(1.8 - k * .2, .3, 2.3, sx * (bw / 2 + .8 + k * 1.5), 5 - k * .8, 0); }
  // roof (atap): eight stepped tiers with corner antefixes, and a crowning finial
  let y = y0 + bh; const tiers = 8;
  for (let i = 0; i < tiers; i++) { const k = 1 - i / (tiers + 1.2), w = bw * k, d = bd * k, h = 1.02;
    B(w, h * .7, d, 0, y, 0); B(w + .3, h * .3, d + .3, 0, y + h * .7, 0);
    if (i < 6) for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, -1], [0, 1]]) { const o = mesh(new THREE.ConeGeometry(.28 * k + .1, .9 * k + .2, 4), mat.brick(.2, .2), a * (w / 2), y + h + .3, z + b * (d / 2), g); o.rotation.y = Math.PI / 4; }
    y += h; }
  B(1.6, 1, 1.6, 0, y, 0); mesh(new THREE.CylinderGeometry(.35, .7, 1.2, 8), mat.stone, 0, y + 1.6, z, g); mesh(new THREE.SphereGeometry(.4, 10, 8), mat.stone, 0, y + 2.4, z, g);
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
// the king's hall: a high moulded base, stairs with stone curls, carved pillars on stone bases, a railing and a raised seat
function kingHall(x, z) {
  const w = 18, d = 12, base = 1.8, col = 4, nx = 4, nz = 3;
  podium(w + 1.2, .7, d + 1.2, x, 0, z); podium(w, base - .7, d, x, .7, z);
  stair(x, z - d / 2 - .5, 3.4, base, -1); for (const sx of [-2, 2]) { cuboid(.4, base + .3, 2.2, mat.stone, x + sx, 0, z - d / 2 - 1.4);
    const c = mesh(new THREE.TorusGeometry(.4, .15, 6, 10, Math.PI * 1.3), mat.stone, x + sx, base + .4, z - d / 2 - 2.3); c.rotation.y = Math.PI / 2; }
  cuboid(w - .6, .12, d - .6, new THREE.MeshStandardMaterial({ color: 0x8a5a34, roughness: .7 }), x, base, z);   // a polished wooden floor
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    const px = x - w / 2 + 1.2 + i * (w - 2.4) / (nx - 1), pz = z - d / 2 + 1.2 + j * (d - 2.4) / (nz - 1);
    mesh(new THREE.CylinderGeometry(.55, .65, .5, 6), mat.stone, px, base + .37, pz);                                    // hexagonal umpak
    mesh(new THREE.CylinderGeometry(.22, .26, col, 8), mat.wood, px, base + .6 + col / 2, pz);
    for (const r of [0, 1]) mesh(new THREE.CylinderGeometry(.3 - r * .04, .26, .22, 8), mat.ridge, px, base + .75 + r * (col - .6), pz);   // carved rings
    const cap = mesh(new THREE.BoxGeometry(1.2, .3, .5), mat.wood, px, base + .6 + col - .1, pz); cap.rotation.y = j % 2 ? Math.PI / 2 : 0;   // bracket
  }
  for (const s of [-1, 1]) { cuboid(w - 1.6, .35, .35, mat.wood, x, base + .5 + col, z + s * (d / 2 - 1.2)); cuboid(.35, .35, d - 1.6, mat.wood, x + s * (w / 2 - 1.2), base + .5 + col, z); }
  // a low railing with turned balusters round three sides
  for (const [ax, az, len, rot] of [[0, d / 2 - .3, w - 1, 0], [-(w / 2 - .3), 0, d - 1, 1], [w / 2 - .3, 0, d - 1, 1]]) {
    cuboid(rot ? .12 : len, .12, rot ? len : .12, mat.wood, x + ax, base + .8, z + az);
    for (let t = -len / 2; t <= len / 2; t += .6) mesh(new THREE.CylinderGeometry(.05, .07, .7, 6), mat.wood, x + ax + (rot ? 0 : t), base + .45, z + az + (rot ? t : 0)); }
  // the raised seat (dampar) with a carved back
  cuboid(3.2, .6, 2, mat.wood, x, base, z + 2.6); cuboid(3.2, 1.4, .25, mat.wood, x, base + .6, z + 3.5); cuboid(3.6, .08, 2.4, new THREE.MeshStandardMaterial({ color: 0x7d2f2f, roughness: 1 }), x, base - .02, z + 2.5);
  curl(x - 1.4, base + 2.1, z + 3.5, .7, 0, mat.wood, scene); curl(x + 1.4, base + 2.1, z + 3.5, .7, 0, mat.wood, scene);
  roof(x, base + .5 + col + .35, z, w, d, 5.2, 2);
}
kingHall(kx, kz - 8);                                   // main pavilion, built in more detail
pavilion(kx - 14, kz + 12, 10, 8, 1.4, 3.4, 4.2); pavilion(kx + 14, kz + 12, 10, 8, 1.4, 3.4, 4.2);
pavilion(kx + 18, kz - 14, 7, 6, 1, 3, 3.4);
// servants' houses on terraces at the south end
for (let r = 0; r < 3; r++) { bricks(40, 0.9 * (r + 1), 5.5, -26, 0, 54 - r * 6); for (let i = 0; i < 4; i++) house(-42 + i * 10.5, 54 - r * 6, 6, 3.6, .9 * (r + 1)); }
// brick drain along the east wall
cuboid(1.4, .25, 80, new THREE.MeshStandardMaterial({ color: 0x8f4a36 }), W / 2 - 3, 0, 10);

// ---------- people, animals and plants ----------
person(-4.6, -64.5, { spear: true, ry: Math.PI }); person(4.6, -64.5, { spear: true, ry: Math.PI });
walker([[0, -108], [0, -66], [0, -50], [0, -26]]); walker([[-34, -92], [30, -98]]); walker([[22, -88], [-20, -72]], { carry: true });
walker([[-44, -30], [-12, -16]]); walker([[6, -30], [12, -48]], { top: true }); walker([[8, 8], [30, 32]]); walker([[-20, 30], [-10, 26]], { carry: true });
for (const [x, z] of [[-31, 0], [-27, 4], [-22, -1], [-18, 4], [-26, -3]]) person(x, z, { sit: true, y: 1.4 });
person(kx, kz - 5.4, { sit: true, y: 2.4, ry: Math.PI }); for (const [x, z] of [[19, 14], [25, 14], [20, 12], [24, 12]]) person(x, z, { sit: true, y: 1.8 });
for (const [x, z] of [[-34, -48.5], [-29, -48]]) person(x, z, { cloth: mat.white });
person(22, -41.5); person(39, -30.5, { carry: true });
for (let r = 0; r < 3; r++) walker([[-44, 54 - r * 6 - 2.4], [-8, 54 - r * 6 - 2.4]], { carry: r !== 1, y: .9 * (r + 1), speed: .8 });
for (const [x, z] of [[-45, -8], [-44, -7], [-43, -9], [-37, 21], [-36, 22], [-2, 20]]) chicken(x, z);
buffalo(34, -100, 1); buffalo(-36, -96, -2);
for (const [x, z] of [[-41, -36], [-27, -37], [-52, -38]]) frangipani(x, z, .9);
lotus(30, -41, 34, 3, 9); lotus(30, -29, 34, 3, 9); lotus(30, -35, 10, 4, 4);
for (const [x, z] of [[-50, 30], [-10, 32], [-50, 4], [-2, 2]]) palm(x, z, .8);
for (const [x, z] of [[-50, 50], [-2, 50], [-52, 22], [-9, 22]]) banana(x, z, .9);
for (let i = 0; i < 10; i++) bush(-50 + i * 4.6 + (i > 4 ? 10 : 0), -20.5, .7);
scatter(-140, 140, -150, 140, 46, (x, z) => (Math.abs(x) < 64 && Math.abs(z) < 68) || (Math.abs(x) < 48 && z < -60 && z > -120));

run({ wall: [-55, 6, 20], gate: [0, 18, -60], field: [0, 4, -94], guard: [-28, 9, -80], shrines: [-34, 12, -42], bath: [30, 7, -35],
  bentar: [0, 9, -22], hall: [-24, 14, 2], king: [kx, 14, kz - 8], terraces: [-26, 8, 48], well: [14, 3, -66], drain: [W / 2 - 3, 2, 30] }, new THREE.Vector3(120, 120, 150), new THREE.Vector3(0, 0, 8));
