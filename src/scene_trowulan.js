// A Majapahit neighbourhood at Trowulan: a walled house yard and its neighbours. North is -Z.
import { THREE, scene, mat, roofs, walls, mesh, cuboid, bricks, roof, house, tree, water, run,
  stair, person, walker, chicken, buffalo, palm, banana, bush, lotus, scatter, boat, onFrame } from '/3d/kit.js';

mesh(new THREE.BoxGeometry(500, 1, 500), mat.grass, 0, -.5, 0).castShadow = false;
// a street with a brick channel beside it, and a canal beyond
mesh(new THREE.BoxGeometry(220, .1, 8), new THREE.MeshStandardMaterial({ color: 0xc9b48a, roughness: 1 }), 0, .05, -34).castShadow = false;
cuboid(220, .25, 1.4, new THREE.MeshStandardMaterial({ color: 0x8f4a36 }), 0, 0, -29);
water(0, -62, 260, 14);

// the main yard: brick paving inside a brick wall with a zig-zag line
const yx = 0, yz = 8, yw = 60, yd = 56;
mesh(new THREE.BoxGeometry(yw, .14, yd), mat.yard, yx, .07, yz).castShadow = false;
function zigWall(x0, z0, x1, z1, h = 2.4) {
  const n = 10, dx = (x1 - x0) / n, dz = (z1 - z0) / n;
  for (let i = 0; i < n; i++) { const o = (i % 2 ? 1 : -1) * .5, horiz = Math.abs(dx) > Math.abs(dz);
    bricks(horiz ? Math.abs(dx) : 1, h, horiz ? 1 : Math.abs(dz), x0 + dx * (i + .5) + (horiz ? 0 : o), 0, z0 + dz * (i + .5) + (horiz ? o : 0), walls); }
}
zigWall(yx - yw / 2, yz + yd / 2, yx + yw / 2, yz + yd / 2); zigWall(yx - yw / 2, yz - yd / 2, yx - yw / 2, yz + yd / 2); zigWall(yx + yw / 2, yz - yd / 2, yx + yw / 2, yz + yd / 2);
bricks(yw / 2 - 3, 2.4, 1, yx - (3 + (yw / 2 - 3) / 2), 0, yz - yd / 2, walls); bricks(yw / 2 - 3, 2.4, 1, yx + (3 + (yw / 2 - 3) / 2), 0, yz - yd / 2, walls);
// gate posts
for (const s of [-1, 1]) bricks(1.6, 3.6, 1.6, yx + s * 3.4, 0, yz - yd / 2, walls);

// the main house: brick platform, hexagonal stone pillar bases about 4.1 m apart, tiled roof with corner curls
function bigHouse(x, z) {
  const nx = 4, nz = 3, sp = 4.1, w = sp * (nx - 1) + 3, d = sp * (nz - 1) + 3, base = 1.1;
  bricks(w, base, d, x, 0, z); bricks(3, base * .6, 2, x, 0, z - d / 2 - 1);
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    const px = x - sp * (nx - 1) / 2 + i * sp, pz = z - sp * (nz - 1) / 2 + j * sp;
    mesh(new THREE.CylinderGeometry(.55, .6, .45, 6), mat.stone, px, base + .22, pz);
    mesh(new THREE.CylinderGeometry(.2, .22, 3.2, 8), mat.wood, px, base + .45 + 1.6, pz);
  }
  // a wooden back wall and one closed room
  cuboid(w - 2, 3.2, .3, mat.wood, x, base + .45, z + d / 2 - 1.2); cuboid(sp, 3.2, sp, mat.bamboo, x + sp, base + .45, z + .8);
  const ry = base + .45 + 3.2; roof(x, ry, z, w, d, 4.6);   // the roof adds the ukel curls on its corners
}
bigHouse(yx - 6, yz + 6);
// a small brick pool with a well in the middle
bricks(4, .5, 4, yx + 18, 0, yz - 12); mesh(new THREE.BoxGeometry(3.2, .1, 3.2), mat.water, yx + 18, .48, yz - 12).castShadow = false;
for (let i = 0; i < 2; i++) mesh(new THREE.CylinderGeometry(.5, .5, .4, 14, 1, true), new THREE.MeshStandardMaterial({ color: 0xb8653f, side: THREE.DoubleSide }), yx + 18, .5 + i * .42, yz - 12);
// a jobong well: stacked clay rings
for (let i = 0; i < 3; i++) mesh(new THREE.CylinderGeometry(1, 1, .45, 18, 1, true), new THREE.MeshStandardMaterial({ color: 0xb8653f, side: THREE.DoubleSide }), yx + 20, .22 + i * .46, yz + 16);
mesh(new THREE.CircleGeometry(.95, 18).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x24343a }), yx + 20, .2, yz + 16);
// pottery: big water jars, a kendi spout jug, a piggy bank
const clay = new THREE.MeshStandardMaterial({ color: 0xb8653f, roughness: .9 });
for (const [x, z, r] of [[yx + 13, yz + 20, 1], [yx + 15.4, yz + 20.6, .85], [yx + 14, yz + 22.6, .9]]) { const j = mesh(new THREE.SphereGeometry(r, 14, 10), clay, x, r * .9, z); j.scale.y = 1.1; }
mesh(new THREE.SphereGeometry(.45, 12, 8), clay, yx + 17, .45, yz + 22); mesh(new THREE.CylinderGeometry(.08, .12, .7, 8), clay, yx + 17.5, .75, yz + 22).rotation.z = -.8;
const pig = mesh(new THREE.SphereGeometry(.5, 12, 8), new THREE.MeshStandardMaterial({ color: 0xc07a4e }), yx + 11.5, .5, yz + 23); pig.scale.set(1.4, 1, 1);
// a channel taking water from the yard to the street drain
cuboid(1, .2, 36, new THREE.MeshStandardMaterial({ color: 0x8f4a36 }), yx + 26, 0, yz - 10);
// a rice barn on posts
(() => { const x = yx - 20, z = yz - 14; for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) mesh(new THREE.CylinderGeometry(.2, .2, 2.4, 8), mat.wood, x + a * 1.6, 1.2, z + b * 1.4);
  cuboid(4.4, 2.2, 3.8, mat.bamboo, x, 2.4, z); roof(x, 4.6, z, 4.4, 3.8, 3.4); })();
tree(yx - 22, yz + 22, 1); tree(yx + 24, yz - 22, .8);

// neighbours: smaller houses with woven bamboo walls
for (const [x, z] of [[-60, -10], [-60, 18], [-52, 40], [62, -8], [60, 22], [52, 44], [-20, 60], [16, 62]]) { house(x, z, 7, 5); tree(x + 7, z + 6, .7); }
for (let i = 0; i < 26; i++) { const a = i * 2.399, r = 110 + (i % 4) * 10; tree(Math.cos(a) * r, Math.sin(a) * r + 10, .9); }

// ---------- people, animals and plants ----------
walker([[18, -8], [4, 2]], { carry: true }); person(21.5, 13); person(-17, -10, { ry: 1.2 });
walker([[-14, -2], [10, -16]], { s: .65 }); walker([[6, 26], [-10, 26]], { s: .6, speed: 1.4 });
for (const [x, z] of [[-9, 14], [-5, 12.5]]) person(x, z, { sit: true, y: 1.1 });
walker([[-90, -35], [90, -35]]); walker([[70, -33], [-60, -33]], { carry: true }); walker([[-30, -36], [40, -36]], { speed: .8 });
for (const [x, z] of [[-6, -4], [-4, -6], [-8, -7], [2, -2], [10, 0], [-24, 2]]) chicken(x, z);
buffalo(-44, -20, .8);
const b = boat(-100, -62, Math.PI / 2); onFrame(t => { b.position.x = (t * 1.6) % 220 - 110; });
lotus(yx + 18, yz - 12, 3, 3, 3, .55);
for (const [x, z] of [[-24, 24], [26, 6], [8, 31], [-26, 8]]) banana(x, z, .85);
for (const [x, z] of [[-26, -18], [26, 32]]) palm(x, z, .85);
for (let i = 0; i < 6; i++) bush(-24 + i * 9.5, 33, .6);
const near = [[-60, -10], [-60, 18], [-52, 40], [62, -8], [60, 22], [52, 44], [-20, 60], [16, 62]];
scatter(-110, 110, -24, 112, 46, (x, z) => (Math.abs(x) < 34 && z > -26 && z < 40) || near.some(([a, c]) => Math.hypot(x - a, z - c) < 9));

run({ wall: [-30, 4, 24], house: [-6, 12, 16], umpak: [-12.2, 2.2, 9.9], roof: [3, 9.5, 8.5], pool: [18, 3, -4], well: [20, 3, 24], jars: [14, 3, 28],
      channel: [26, 2, -2], street: [-40, 2, -32], canal: [30, 2, -62], barn: [-20, 8, -6], neighbours: [-60, 6, 18] },
    new THREE.Vector3(70, 75, 95), new THREE.Vector3(0, 0, 8));
