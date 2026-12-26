import { THREE, scene, P, mat, roofs, walls, mesh, cuboid, bricks, roof, pavilion, house, shrine, bentar, tree, water, run,
  kala, person, walker, chicken, buffalo, palm, banana, bush, frangipani, lotus, scatter } from '/3d/kit.js';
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
  kala(0, 8.4, z - 3.02, Math.PI, 3.6); kala(0, 8.4, z + 3.02, 0, 3.6);   // kala faces over the doorway, as on Bajang Ratu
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

// ---------- people, animals and plants ----------
person(-4.6, -64.5, { spear: true, ry: Math.PI }); person(4.6, -64.5, { spear: true, ry: Math.PI });
walker([[0, -108], [0, -66], [0, -50], [0, -26]]); walker([[-34, -92], [30, -98]]); walker([[22, -88], [-20, -72]], { carry: true });
walker([[-44, -30], [-12, -16]]); walker([[6, -30], [12, -48]], { top: true }); walker([[8, 8], [30, 32]]); walker([[-20, 30], [-10, 26]], { carry: true });
for (const [x, z] of [[-31, 0], [-27, 4], [-22, -1], [-18, 4], [-26, -3]]) person(x, z, { sit: true, y: 1.4 });
for (const [x, z] of [[22, 18], [19, 21], [25, 21]]) person(x, z, { sit: true, y: 1.8, ry: Math.PI });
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

run({ wall: [-55, 6, 20], gate: [0, 19, -60], field: [0, 4, -94], guard: [-28, 9, -80], shrines: [-34, 12, -42], bath: [30, 7, -35],
  bentar: [0, 9, -22], hall: [-24, 14, 2], king: [kx, 14, kz - 8], terraces: [-26, 8, 48], well: [14, 3, -66], drain: [W / 2 - 3, 2, 30] }, new THREE.Vector3(120, 120, 150), new THREE.Vector3(0, 0, 8));
