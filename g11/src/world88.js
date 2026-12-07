// Derives g11/src/world88.js from world70.js (the terrain, the camp, the sky, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 38 acts (verse numbers after the NRSV-CE; the film follows the chapter):
// Bezalel and the makers of the camp make the altar for burnt offerings of acacia wood, overlaid with bronze, with a horn at each of its four corners (38:1-7); the bronze basin and its stand are made from the mirrors of the women who served at the entrance of the tent of meeting (38:8);
// the court of fine linen hangings on columns with bronze bases and silver hooks and fillets (38:9-20); the accounts of the tent, made at the command of Moses under Ithamar son of Aaron the priest (38:21); Bezalel of Judah made all that the Lord had commanded Moses, with Oholiab of Dan, engraver and embroiderer (38:22-23);
// the gold of the offering (38:24), the silver of the census, a half-shekel for each man of twenty or older (38:25-28), and the bronze of the offering, used for the altar, the pegs and the bases of the court (38:29-31).
// Cinematic interpretation (Scripture gives none of the pictures): the anvil and the sheet of bronze, the pieces rising where they are made, the makers' hands, the line of men at the table of the accounts, the pool of light at the end; the women are shown with hand mirrors; no face is given to God.
// (the terrain, the sky, the people and the helpers are those of Episodes 60-87)
import * as THREE from 'three';
import { GB, G, rng, lerp, clamp, smooth, lam, person, pose, spriteGlow, shaft, pool, ringMesh } from './kit.js';
import { seg, ease, rgbOf, mx, css } from './util.js';
import { pk, makeMotes as makeMotes0, roundTreeGeo, oliveGeo, makeSheep, makeOx, makeQuad, makeCamel, makeDonkey, walkLegs } from './props.js';
const makeMotes = (o) => { const r = makeMotes0(o); r.mesh.visible = false; return r; };   // (hidden until its update() runs)
import { underRock, TAU } from './terrain8.js';
import { makeBird } from './fauna6.js';
import { LK } from './lights.js';
import { makeStars } from './stars15.js';
import { mkIslet, cloudSea, farMountains10, headZ, headX, C3, rimf, meshOf, tentMesh, houseBlock } from './world10.js';

export const RIC = 15, RW = .85, WL = .2;
export const RV = z => .55 * Math.sin(z * .32 + .6);                                   // the river runs north to south; this is its centre line
export const FORD = [.45, 1.3], CAMPC = [-7.0, -.2], EAST = [4.4, 1.6];                // the ford; the camp at the west end of the road; the east bank
export const CITY = [8.3, .2], CHD = 2.6, CHW = 3.0, GX = CITY[0] - CHD, GZ = CITY[1];   // a walled town on the east bank, its gate in the west wall at (GX, GZ)
export const JD = [-4.7, .35];                                                          // where Jacob stood in Genesis 35 (kept for the shared stage object)
export const OAK = [-3.0, -2.0];                                                        // the great oak between the camps
export const JC = [-3.3, -4.8];                                                         // Jacob's camp, north of the road
export const SEIR = [11.2, 5.4];                                                        // the hill country of Seir: Esau's camp on the east hill
export const HOR = [5.4, 8.6];                                                          // the people who lived in Seir before him: a small camp in the valley to the south
// ---------------- terrain: open country, a river with a shallow ford in the middle, a ridge in the east
const HILLS = [[-10.5, -5, 1.1, 6], [-11.5, 8, .8, 5], [11.8, -5.4, 1.5, 3.8], [3.5, -10.5, 1.1, 5], [12.9, 6.6, .55, 3.0], [-2, -10.8, 1.2, 4], [.2, 10.8, 1.0, 4], [-8.5, 9.4, .8, 3.6], [10.4, 1.0, 2.5, 3.4], [4.2, -1.4, 2.1, 3.0]];
const SINP = [7.2, -.6], SIR = 5.0, SIH = 4.6;                                           // Mount Sinai: its summit, the radius of its foot (x is stretched by 1/.9) and its height
const sinH = (x, z) => { const dx = (x - SINP[0]) * .9, dz = z - SINP[1], d = Math.hypot(dx, dz) / SIR; if (d >= 1) return 0; const u = 1 - d, a = Math.atan2(dz, dx);
  return SIH * Math.pow(u, 1.3) * (1 + (.12 * Math.sin(a * 5 + d * 5) + .07 * Math.sin(a * 9 - d * 8 + 1)) * smooth(.05, .35, d)) * (.94 + .1 * Math.sin(x * 2.7 + z * 2.1)); };
const LEDP = [5.5, .5], LEDH = sinH(LEDP[0], LEDP[1]), WASH = [8.2, 8.4];                // the ledge where Moses stands before God; the washing place
const CLIMB = [[5.7, 4.7], [4.6, 3.9], [5.5, 3.2], [4.5, 2.5], [5.4, 1.9], [4.6, 1.3], LEDP];   // the zig-zag climb
export const CAN = [3.6, -6.0];                                                           // Jacob's camp in Canaan (Genesis 42): dry ground north of the road, east of the river
const FLATS = [[CAMPC[0], CAMPC[1], .31, 4.8], [HOR[0], HOR[1], .36, 2.4], [JC[0], JC[1], .31, 2.4], [-4.6, 4.3, .31, 6.4], [LEDP[0], LEDP[1], LEDH, .9], [WASH[0], WASH[1], .3, 1.7]];
const SBX = 7.6, SBHX = 3.4, SBHZ = 5.4, SBH = .07, ZC = .3, HWD = 1.15;
const ELM = [4.0, 8.9];   // (kept: the centre of the camp, Episode 66)   // the sea: centre x, half length, half width, floor (above the rock under the island, which tops out at y 0); the road across it runs along z = ZC, 2 x HWD wide
const basinD = (x, z) => Math.pow(Math.pow(Math.abs(x - SBX) / SBHX, 4) + Math.pow(Math.abs(z) / SBHZ, 4), .25);
const seaCF = x => SBH + (.3 - SBH) * Math.max(1 - smooth(4.3, 5.3, x), smooth(11.1, 12.1, x));   // the floor of the road: down from the west shore, up to the east shore
const bedAt = z => lerp(-.16, .12, smooth(1.6, .7, Math.abs(z - FORD[1])));
const hC = (x, z) => { const r = Math.hypot(x, z); let h = .3 + .05 * Math.sin(x * .5 + z * .3) + .04 * Math.sin(x * 1.4 - z * 1.1);
  for (const [px, pz, ph, pr] of HILLS) { const d = Math.hypot(x - px, z - pz) / pr; if (d < 1) h = Math.max(h, ph * Math.pow(1 - d, 1.15) * (.9 + .12 * Math.sin(x * 2.3 + z * 1.7))); }
  h = Math.max(h, sinH(x, z));
  for (const [fx, fz, fh, fr] of FLATS) h = lerp(h, fh, smooth(fr, fr * .42, Math.hypot(x - fx, z - fz)));
  h = lerp(h, bedAt(z), smooth(RW + 1.15, RW - .1, Math.abs(x - RV(z))) * smooth(11, 8.6, Math.abs(z)));
  return rimf(RIC, h, r, -.02); };
export const PATH = CLIMB;

const segD = (x, z, ax, az, bx, bz) => { const vx = bx - ax, vz = bz - az, u = clamp(((x - ax) * vx + (z - az) * vz) / (vx * vx + vz * vz)); return Math.hypot(x - (ax + u * vx), z - (az + u * vz)); };
const dPath = (x, z) => { let m = 99; for (let i = 0; i < PATH.length - 1; i++) m = Math.min(m, segD(x, z, ...PATH[i], ...PATH[i + 1])); return m; };
const SHORTR = [[5.4, .25], [7.0, -.45], [8.7, -1.4], [10.3, -2.5], [11.8, -3.6]], LONGR = [[4.4, .62], [5.3, 1.15], [6.3, 2.0], [7.2, 3.1], [8.3, 4.0], [9.6, 4.5], [11.2, 4.9]];
const dRd = (x, z, P) => { let m = 99; for (let i = 0; i < P.length - 1; i++) m = Math.min(m, segD(x, z, ...P[i], ...P[i + 1])); return m; };
const gcC = (x, y, z, s) => { const d = Math.abs(x - RV(z)), zw = smooth(11, 8.6, Math.abs(z)); let b = C3('#7e9a52').lerp(C3('#6e8c46'), .5 * smooth(-1, 1, Math.sin(x * .9 + z * .7)));
  b.lerp(C3('#86a458'), .35 * smooth(-1, 1, Math.sin(x * .5 - z * .8 + 1)));
  b.lerp(C3('#c9b88c'), .6 * smooth(RW + 1.7, RW + .15, d) * zw);
  b.lerp(C3('#a8906a'), .55 * smooth(3.6, 1.4, Math.hypot(x - CAMPC[0], z - CAMPC[1]))); b.lerp(C3('#c8b078'), .3 * smooth(3.9, 2.7, Math.hypot(x - CITY[0], z - CITY[1])));
  if (y > .95) b.lerp(C3('#a8977c'), clamp((y - .8) * .6)); if (s > .3) b.lerp(C3('#857c70'), clamp((s - .26) * 2));
  b.lerp(C3('#b0683e'), .5 * smooth(4.2, 1.6, Math.hypot(x - HOR[0], z - HOR[1])));
  b.lerp(C3('#e8d6aa'), .7 * smooth(.8, .3, dPath(x, z)));
  { const dm = Math.hypot((x - SINP[0]) * .9, z - SINP[1]); b.lerp(C3('#8e7258'), .7 * smooth(5.2, 3.0, dm)); b.lerp(C3('#6e5a4a'), .5 * smooth(2.6, 4.2, y)); }
  if (y < .17) b.lerp(C3('#8a9686'), .75);
  b.lerp(C3('#d6bd8a'), .8 * smooth(4.8, 6.4, z) * smooth(1.5, 3.5, x)); return b.getHex(); };
const gAt = hC;
export const stage = { gAt, CITY, GX, GZ, JD, CAMPC, PATH, RV, FORD, OAK, JC, SEIR, HOR, EAST };
// ---------------- walkers: keys [[t, x, z, ease?], ...], eased between keys, still between two equal keys
function kp(t, keys) { if (keys.length === 1) return { x: keys[0][1], z: keys[0][2], mv: false, vx: 1, vz: 0 }; if (t <= keys[0][0]) return { x: keys[0][1], z: keys[0][2], mv: false, vx: keys.length > 1 ? keys[1][1] - keys[0][1] : 0, vz: keys.length > 1 ? keys[1][2] - keys[0][2] : 1 };
  let i = 1; while (i < keys.length - 1 && t > keys[i][0]) i++; const a = keys[i - 1], b = keys[i]; if (t >= keys[keys.length - 1][0]) { const p = keys[keys.length - 2], q = keys[keys.length - 1]; return { x: q[1], z: q[2], mv: false, vx: q[1] - p[1], vz: q[2] - p[2] }; }
  const r = clamp((t - a[0]) / (b[0] - a[0])), u = b[3] === 'W' ? .5 * r + .5 * r * r * (3 - 2 * r) : (b[3] === 'L' ? r : ease.inOutSine(r)), d = Math.hypot(b[1] - a[1], b[2] - a[2]); return { x: lerp(a[1], b[1], u), z: lerp(a[2], b[2], u), mv: d > .01 && t > a[0] && t < b[0], vx: b[1] - a[1], vz: b[2] - a[2] }; }
const hy = (t, keys) => { if (t <= keys[0][0]) return keys[0][1]; let i = 1; while (i < keys.length - 1 && t > keys[i][0]) i++; const a = keys[i - 1], b = keys[i]; if (t >= keys[keys.length - 1][0]) return keys[keys.length - 1][1]; return lerp(a[1], b[1], ease.inOutSine(clamp((t - a[0]) / (b[0] - a[0])))); };
const face = (x, z, tx, tz) => headZ(tx - x, tz - z);

// ---------------- the people
const mkJacob = R => person(R, { pants: '#d9ccb0', top: '#c9b27c', skin: '#d9a073', hair: '#2e1d10', beard: '#3a2616', cloth: '#efe4cc', sash: '#8a5a2a', seed: 720 }, .45);   // the same Jacob, Rachel and Leah as in Genesis 33, with a beard
const mkRachel = R => person(R, { pants: '#e0d4b4', top: '#4f9a8a', skin: '#cf9468', hair: '#2a1a10', long: true, cloth: '#efe4cc', sash: '#c8884a', seed: 810 }, .43);
const mkLeah = R => person(R, { pants: '#cdbf9c', top: '#8a5a78', skin: '#c58c60', hair: '#2a1a10', long: true, cloth: '#d8c8d6', sash: '#c9a15a', seed: 820 }, .44);
const mkMaid = (R, top, skin, cloth, sash, seed) => person(R, { pants: '#d8ccb0', top, skin, hair: '#2a1a10', long: true, cloth, sash, seed }, .42);
const mkHerd = (R, top, skin, seed, pants = '#5a4a38') => person(R, { pants, top, skin, hair: '#2e1d10', sash: '#3a2a1a', seed }, .45);
const mkKid = (R, top, seed, sc, skin = '#c58c60', long = false) => person(R, { pants: '#d9ccb0', top, skin, hair: '#2a1a10', long, seed }, sc);
const mkIsaac = R => person(R, { pants: '#d8d0bc', top: '#c9b890', skin: '#c38a5c', hair: '#d6d2ca', beard: '#e2dfd8', cloth: '#efe8d6', mantle: '#9a8a6a', sash: '#8a6a3a', seed: 630 }, .46);   // Isaac, very old: white beard, a long mantle
const mkEsau = R => person(R, { pants: '#8a5a38', top: '#7a3a26', skin: '#c87a50', hair: '#a8441c', beard: '#a8441c', cloth: '#e0d0b0', mantle: '#6a4a2a', sash: '#2e2018', seed: 975 }, .5);   // ruddy and hairy (25:25), broader than Jacob
const lamC = c => new THREE.MeshLambertMaterial({ color: c });
const mkDark = sd => makeQuad({ rn: rng(sd), len: .46, h: .24, w: .2, legL: .2, legW: .04, col: '#3a2e26', col2: '#2a201a', neck: [.12, .9, .08], head: [.16, .1, .09], ears: false, legCol: '#2a201a' });
const mkGoat = sd => { const s = makeQuad({ rn: rng(sd), len: .5, h: .24, w: .2, legL: .26, legW: .04, col: '#d8cdb4', col2: '#7a5a3a', neck: [.15, .75, .08], head: [.17, .1, .09], horns: true, ears: false, legCol: '#5a4430' });
  for (const [x, z] of [[.07, .3], [-.1, -.3]]) { const sp = new THREE.Mesh(new THREE.BoxGeometry(.11, .08, .206), lamC('#4a3426')); sp.position.set(x, .42, z * .08); s.group.add(sp); } return s; };

export function makeCountry() {
  const R = rng(3535), g = new THREE.Group();
  const ca = new THREE.Group(); g.add(ca); ca.add(mkIslet(rng(9871), RIC, hC, gcC, 46, 150), underRock(rng(9872), RIC - .1));
  const occ = [];
  const tree = (x, z, s, kind, cols) => { const geo = kind === 'olive' ? oliveGeo(s, R) : roundTreeGeo(s, R, cols || ['#6a8a40', '#5f8a3a', '#7a9a4a', '#557f36']); const m = new THREE.Mesh(geo, lam); m.position.set(x, hC(x, z) - .02, z); m.castShadow = true; m.rotation.y = R() * 6; ca.add(m); occ.push({ m, s }); return m; };
  [[-10.2, 3.6, 2.4], [-10.6, -3.2, 2.0], [-10.4, 6.0, 1.9]].forEach(([x, z, s]) => tree(x, z, s, 'round', ['#5f8a3a', '#6a9a44', '#557f36', '#74a24c']));
  [[-8.0, -6.4, 2.0], [-5.4, -8.4, 2.1], [6.0, -8.2, 1.8]].forEach(([x, z, s]) => tree(x, z, s, 'round'));
  [[-5.4, -6.6, .9], [3.8, -4.6, .9], [2.4, 6.0, .8], [-4.2, 6.8, .9], [10.8, 8.8, .8]].forEach(([x, z, s]) => tree(x, z, s, 'olive'));
  [[13.2, 1.0, 1.0], [13.4, -1.6, 1.1], [9.4, 9.8, .9]].forEach(([x, z, s]) => tree(x, z, s, 'round', ['#8a9a5a', '#7a8c4e', '#98a866']));
  const keepOut = (x, z) => hC(x, z) < .15 || Math.abs(x - RV(z)) < RW + 1.6 || Math.hypot(x - CAMPC[0], z - CAMPC[1]) < 4.4 || dPath(x, z) < 1.3 || (x > 4.6 && x < 11.8 && z > -3.8 && z < 4.4) || (x > -5.6 && x < -.8 && z > -4.4 && z < -.2) || Math.hypot(x - SEIR[0], z - SEIR[1]) < 3.4 || Math.hypot(x - HOR[0], z - HOR[1]) < 2.6 || Math.hypot(x - JC[0], z - JC[1]) < 2.4;
  for (let i = 0; i < 18; i++) { const a = R() * TAU, r = 5 + R() * 9.6, x = Math.cos(a) * r, z = Math.sin(a) * r; if (keepOut(x, z)) continue; tree(x, z, .45 + R() * .4, 'round', ['#a89a62', '#9a8c58', '#b4a870', '#8e8450']); }
  { const b = new GB(R); for (let k = 0; k < 44; k++) { const a = R() * TAU, r = 3 + R() * 11.4, x = Math.cos(a) * r, z = Math.sin(a) * r; if (hC(x, z) < .12 || dPath(x, z) < .6 || keepOut(x, z)) continue; if (x > 4.0 && Math.abs(z + 5.3) < 1.6) { for (let q = 0; q < 6; q++) R(); continue; } b.add(G.ico0, pk(R, ['#9a8e7c', '#a99c86', '#85796a']), [x, hC(x, z), z], [.16 + R() * .3, .11 + R() * .16, .16 + R() * .3], [R() * 3, R() * 3, 0], .06); }
    ca.add(meshOf(b)); }
  // ---- reeds along both banks, and a few stones in the ford
  { const b = new GB(rng(31)), rr = rng(32); for (let k = 0; k < 170; k++) { const z = -8.6 + rr() * 17.2; if (Math.abs(z - FORD[1]) < 1.15) continue; const side = rr() < .5 ? -1 : 1, x = RV(z) + side * (RW + .12 + rr() * .55), y = hC(x, z), h = .26 + rr() * .3;
      b.add(G.cone5, pk(rr, ['#7a8a4a', '#8a9a52', '#6e8044', '#96a05c']), [x, y + h * .5, z], [.022, h, .022], [(rr() - .5) * .25, 0, (rr() - .5) * .25], .03); }
    for (let k = 0; k < 22; k++) { const z = FORD[1] - 1.1 + rr() * 2.2, x = RV(z) + (rr() - .5) * 1.7; b.add(G.ico0, pk(rr, ['#8a8478', '#9a9486', '#7a766c']), [x, hC(x, z) + .03, z], [.09 + rr() * .08, .05, .08 + rr() * .07], [rr() * 3, rr() * 3, 0], .05); }
    ca.add(meshOf(b)); }
  // ---- the river: a strip of water that follows the bed, with ripples that drift downstream (south)
  const NWS = 84, WGEO = (() => { const geo = new THREE.BufferGeometry(), P = [], I = [];
    for (let i = 0; i <= NWS; i++) { const z = -10.4 + 20.8 * i / NWS, cx = RV(z), hw = RW + .95; P.push(cx - hw, WL, z, cx + hw, WL, z); }
    for (let i = 0; i < NWS; i++) { const a = 2 * i; I.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
    geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setIndex(I); geo.computeVertexNormals(); return geo; })();
  const water = (() => { const m = new THREE.Mesh(WGEO, new THREE.MeshLambertMaterial({ color: 0x3a6c92, emissive: 0x14304a, transparent: true, opacity: .92, side: THREE.DoubleSide })); m.receiveShadow = true; g.add(m); return m; })();
  const bloodGeo = WGEO.clone(); bloodGeo.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array((NWS + 1) * 2 * 4).fill(1), 4));
  const BLM = new THREE.MeshLambertMaterial({ color: 0x8a1410, emissive: 0x2a0402, transparent: true, vertexColors: true, side: THREE.DoubleSide, depthWrite: false });
  const bloodM = (() => { const m = new THREE.Mesh(bloodGeo, BLM); m.position.y = .004; m.renderOrder = 2; m.visible = false; g.add(m); return m; })();
  const BST = 99999, BZS = .95, BSP = 3.6;                                    // the strike at 43.3 on the water at z .95; the red front runs 3.6 units a second both ways
  const bloodCover = (z, t) => { if (t < BST) return 0; const f = (t - BST) * BSP; return 1 - smooth(f - 1.6, f, Math.abs(z - BZS)); };
  const RIP = Array.from({ length: 46 }, () => { const m = new THREE.Mesh(new THREE.BoxGeometry(.34, .008, .035), new THREE.MeshBasicMaterial({ color: 0xcfe4f0, transparent: true, opacity: .4, toneMapped: false })); m.userData = { z0: R() * 20.8, o: (R() - .5) * 2 * (RW - .2), sp: .3 + R() * .2, w: .2 + R() * .36 }; g.add(m); return m; });

  // ---- the camp: four tents, rugs, and the fire pit (lit through the night)
  const TENTS = [[-8.5, -.9, '#cdb48c', .5], [-7.3, 1.0, '#c2a67a', .2], [-6.1, -1.5, '#d4c29c', -.4], [-5.8, .5, '#b8946a', .1], [-7.8, -2.7, '#c8aa80', .7], [-7.2, 2.7, '#d4c29c', -.2]];
  const ETENTS = TENTS.map(([x, z, c, ry], i) => { const m = tentMesh(rng(500 + i), c, .85); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; ca.add(m); return m; });

  const townG = new THREE.Group(); ca.add(townG);
  // ---- a walled town on the east bank (cinematic interpretation: the halls of the kings of Edom, 36:31-39); it appears at dusk
  { const b = new GB(rng(341)), H = .86, T = .2, CX = CITY[0], CZ = CITY[1], x0 = CX - CHD, x1 = CX + CHD, z0 = CZ - CHW, z1 = CZ + CHW, gw = .42, y_ = (x, z) => hC(x, z);
    const wall = (x, z, w, d) => { b.box('#c2ae86', [x, y_(x, z) + H / 2, z], [w, H, d], [0, 0, 0], .04); const n = Math.floor(Math.max(w, d) / .34); for (let k = 0; k < n; k++) { const u = (k + .5) / n - .5; b.box('#b09c74', [x + (w > d ? u * w : 0), y_(x, z) + H + .07, z + (w > d ? 0 : u * d)], [w > d ? .16 : T * 1.2, .14, w > d ? T * 1.2 : .16], [0, 0, 0], .03); } };
    wall(CX, z0, CHD * 2, T); wall(CX, z1, CHD * 2, T); wall(x1, CZ, T, CHW * 2);
    wall(x0, (z0 + CZ - gw) / 2, T, (CZ - gw) - z0); wall(x0, (z1 + CZ + gw) / 2, T, z1 - (CZ + gw));
    for (const [x, z] of [[x0, z0], [x1, z0], [x0, z1], [x1, z1], [CX, z0], [CX, z1]]) { b.box('#cbb78e', [x, y_(x, z) + .7, z], [.5, 1.4, .5], [0, 0, 0], .04); b.box('#b09c74', [x, y_(x, z) + 1.46, z], [.58, .12, .58], [0, 0, 0], .03); }
    for (const s of [-1, 1]) { const z = CZ + s * (gw + .27); b.box('#cbb78e', [x0, y_(x0, z) + .72, z], [.54, 1.44, .5], [0, 0, 0], .04); b.box('#b09c74', [x0, y_(x0, z) + 1.5, z], [.62, .12, .58], [0, 0, 0], .03); }
    b.box('#b8a47c', [x0, y_(x0, CZ) + .76, CZ], [.3, .2, gw * 2 + .08], [0, 0, 0], .03); b.box('#9a8664', [x0, y_(x0, CZ) + .87, CZ], [.34, .05, gw * 2 + .16], [0, 0, 0], .02);
    b.box('#2a1c10', [x0 + .55, y_(x0, CZ) + .01, CZ], [1.1, .02, gw * 2], [0, 0, 0], .0);
    townG.add(meshOf(b)); }
  townG.add(meshOf(houseBlock(rng(342), CITY[0] + .5, CITY[1] - 1.9, 3, 2, .62, hC, 0)), meshOf(houseBlock(rng(343), CITY[0] + .5, CITY[1] + 1.9, 3, 2, .62, hC, 0)), meshOf(houseBlock(rng(344), CITY[0] + 1.75, CITY[1], 1, 3, .66, hC, 0)));
  { const b = new GB(rng(345)); b.box('#a08a64', [CITY[0] - .2, hC(CITY[0], CITY[1]) + .1, CITY[1] + .02], [.34, .2, .34], [0, 0, 0], .03); b.box('#3a2a1c', [CITY[0] - .2, hC(CITY[0], CITY[1]) + .21, CITY[1] + .02], [.2, .02, .2], [0, 0, 0], .01); townG.add(meshOf(b)); }
  const TX = GX - .34, torchPos = [[TX, GZ - .69], [TX, GZ + .69]];                                        // two torches on the faces of the gate towers
  { const b = new GB(rng(346)); for (const [x, z] of torchPos) b.box('#5a3a22', [x, hC(x, z) + .72, z], [.03, .3, .03], [0, 0, 0], .01); townG.add(meshOf(b)); }
  const torchG = torchPos.map(([x, z]) => { const s = spriteGlow(x, hC(x, z) + .92, z, .3, 0xffa850, 0), s2 = spriteGlow(x, hC(x, z) + .9, z, .12, 0xfff0c0, 0); g.add(s, s2); return [s, s2]; });
  const torchL = torchPos.map(([x, z]) => { const l = new THREE.PointLight(0xffa050, 0, 5.2, 1.6); l.position.set(x - .1, hC(x, z) + 1.0, z); return l; });
  const gateL = new THREE.PointLight(0xff9a48, 0, 4.8, 1.5); gateL.position.set(GX + 1.0, hC(GX, GZ) + .55, GZ);
  const gateG = spriteGlow(GX + .55, hC(GX, GZ) + .36, GZ, 1.0, 0xff9a50, 0); g.add(gateG);
  const WINS = []; { const Rr = rng(347), pts = []; for (let i = 0; i < 200 && pts.length < 24; i++) { const x = CITY[0] + .2 + (Rr() - .5) * 4.2, z = CITY[1] + (Rr() - .5) * 5.2; if (Math.abs(z - CITY[1]) < .62 && x < CITY[0] + 1.2) continue; if (Math.hypot(x - CITY[0], z - CITY[1]) < .6) continue; if (pts.some(p => Math.hypot(p[0] - x, p[1] - z) < .42)) continue; pts.push([x, z]); }
    pts.forEach(([x, z], i) => { const s = spriteGlow(x, hC(x, z) + .38 + ((i * 7) % 5) * .06, z, .3, 0xffc070, 0); g.add(s); WINS.push({ s, ph: i * 1.9, ord: Rr() }); }); }
  const campL = new THREE.PointLight(0xffa860, 0, 5.5, 1.5); campL.position.set(-3.7, hC(-3.7, .6) + 1.0, .7);

  { const b = new GB(rng(348)), x0 = GX; b.box('#6a4a2a', [x0 + .04, hC(x0, GZ) + .42, GZ], [.1, .84, .84], [0, 0, 0], .03); for (const dz of [-.28, 0, .28]) b.box('#4a3220', [x0 - .02, hC(x0, GZ) + .42, GZ + dz], [.05, .8, .04], [0, 0, 0], .01); b.box('#4a3220', [x0 - .02, hC(x0, GZ) + .36, GZ], [.05, .04, .8], [0, 0, 0], .01); townG.add(meshOf(b)); }
  // ---- the great oak between the camps (a landmark)
  { const m = new THREE.Mesh(roundTreeGeo(2.5, R, ['#5f8a3a', '#6a9a44', '#557f36', '#74a24c']), lam); m.position.set(OAK[0], hC(OAK[0], OAK[1]) - .02, OAK[1]); m.castShadow = true; m.rotation.y = 1.3; ca.add(m); occ.push({ m, s: 2.5 }); }
  // ---- Jacob's camp north of the road: three tents, who stays where he was
  [[-3.9, -4.7, '#cdb48c', .3], [-2.7, -5.5, '#c2a67a', -.2], [-2.4, -4.0, '#d4c29c', .5]].forEach(([x, z, c, ry], i) => { const m = tentMesh(rng(560 + i), c, .85); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.visible = false; ca.add(m); });
  // ---- fires: a small ring of stones, a glow and a hot core; lit by the time they are given
  const FIRES = [];
  const fire = (x, z, a, b, big = 1) => { const y = hC(x, z), bb = new GB(rng(600 + FIRES.length)); for (let k = 0; k < 6; k++) { const an = k * 1.047 + .3; bb.add(G.ico0, '#6a5e52', [Math.cos(an) * .13 * big, .02, Math.sin(an) * .13 * big], [.045 * big, .035 * big, .045 * big], [k, an, 0], .03); }
    const m = meshOf(bb); m.position.set(x, y, z); ca.add(m);
    const s = spriteGlow(x, y + .22 * big, z, .62 * big, 0xff9a48, 0), s2 = spriteGlow(x, y + .2 * big, z, .22 * big, 0xfff0c0, 0); g.add(s, s2); FIRES.push({ s, s2, a, b, ph: FIRES.length * 1.7 }); };

  // ---- the stage: Potiphar's house at the west end of the road (mudbrick, a painted frieze, a portico of four columns), its courtyard with a low wall and a gate, a well, jars, palms; the prison yard in the north (stone walls, a barred gate, torches)
  ETENTS.forEach(m => { m.visible = false; });
  const HSE = [-7.5, -1.0], FRX = HSE[0] + .95, CGATE = [-3.7, -1.0], PRIS = [-3.3, -4.8], PGATE = [-3.3, -3.7], WELL = [-4.55, -2.05];
  const wallB = (b, rr, x0, z0, x1, z1, h, th, cols) => { const l = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.ceil(l / .27)), a = -Math.atan2(z1 - z0, x1 - x0);
    for (let i = 0; i < n; i++) { const u = (i + .5) / n, x = x0 + (x1 - x0) * u, z = z0 + (z1 - z0) * u, hh = h * (.88 + .24 * rr()); b.box(pk(rr, cols), [x, hC(x, z) + hh / 2, z], [l / n * 1.04, hh, th], [0, a, 0], .02); } };
  const jarB = (b, x, z, sc, col) => { const y = hC(x, z); b.add(G.cylT, col, [x, y, z], [.068 * sc, .15 * sc, .068 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.036 * sc, .035 * sc, .036 * sc], [0, 0, 0], .005); };
  { const b = new GB(rng(391)), rr = rng(392), y0 = hC(HSE[0], HSE[1]), PZ = HSE[1];
    b.box('#d4bb8e', [HSE[0], y0 + .4, PZ], [1.9, .8, 2.4], [0, 0, 0], .02);                                   // the block
    b.box('#cdb284', [HSE[0] - .25, y0 + .95, PZ], [1.2, .3, 1.8], [0, 0, 0], .02);                         // a small upper room on the roof
    b.box('#2a1c12', [HSE[0] + .355, y0 + .97, PZ], [.02, .13, .26], [0, 0, 0], .004); b.box('#7a5a3a', [HSE[0] + .352, y0 + .97, PZ], [.015, .17, .32], [0, 0, 0], .004);
    b.box('#c4aa7a', [HSE[0] + .93, y0 + .86, PZ], [.07, .12, 2.4], [0, 0, 0], .015); b.box('#c4aa7a', [HSE[0] - .93, y0 + .86, PZ], [.07, .12, 2.4], [0, 0, 0], .015);
    b.box('#c4aa7a', [HSE[0], y0 + .86, PZ + 1.17], [1.9, .12, .07], [0, 0, 0], .015); b.box('#c4aa7a', [HSE[0], y0 + .86, PZ - 1.17], [1.9, .12, .07], [0, 0, 0], .015);
    for (let k = 0; k < 12; k++) b.box(['#b8402e', '#2e6a9a', '#d8a838', '#f0e8d0'][k % 4], [FRX + .012, y0 + .7, PZ - 1.1 + k * .2], [.02, .09, .17], [0, 0, 0], .003);   // the painted frieze
    b.box('#b79e72', [FRX + .006, y0 + .06, PZ], [.012, .12, 2.4], [0, 0, 0], .004);
    b.box('#6a4a2a', [FRX + .01, y0 + .22, PZ], [.025, .44, .32], [0, 0, 0], .004); b.box('#241810', [FRX + .02, y0 + .21, PZ], [.02, .4, .25], [0, 0, 0], .003);      // the door and its frame
    for (const dz of [-.92, .92]) { b.box('#6a4a2a', [FRX + .01, y0 + .42, PZ + dz], [.025, .17, .16], [0, 0, 0], .004); b.box('#241810', [FRX + .02, y0 + .42, PZ + dz], [.02, .13, .11], [0, 0, 0], .003); }
    b.box('#bfa87c', [FRX + .34, y0 + .03, PZ], [.68, .06, 2.3], [0, 0, 0], .01); b.box('#b39c70', [FRX + .72, y0 + .015, PZ], [.2, .03, 1.0], [0, 0, 0], .01);       // the portico floor and a step
    for (const dz of [-.9, -.3, .3, .9]) { b.box('#b8a070', [FRX + .31, y0 + .09, PZ + dz], [.13, .06, .13], [0, 0, 0], .004); b.add(G.cyl6, '#e4d2a2', [FRX + .31, y0 + .09, PZ + dz], [.052, .5, .052], [0, 0, 0], .006); b.box('#c8452e', [FRX + .31, y0 + .62, PZ + dz], [.14, .05, .14], [0, 0, 0], .004); }
    b.box('#c8b080', [FRX + .3, y0 + .675, PZ], [.62, .055, 2.3], [0, 0, 0], .01); b.box('#2e6a9a', [FRX + .605, y0 + .675, PZ], [.012, .05, 2.3], [0, 0, 0], .003);
    wallB(b, rr, -6.1, -2.6, -3.7, -2.6, .16, .1, ['#cdb48c', '#c2a67a', '#d4c29c']); wallB(b, rr, -6.1, .6, -3.7, .6, .16, .1, ['#cdb48c', '#c2a67a', '#d4c29c']);                   // the courtyard wall, low enough to see over
    wallB(b, rr, -3.7, -2.6, -3.7, -1.4, .16, .1, ['#cdb48c', '#c2a67a', '#d4c29c']); wallB(b, rr, -3.7, -.6, -3.7, .6, .16, .1, ['#cdb48c', '#c2a67a', '#d4c29c']);
    for (const z of [-1.4, -.6]) b.box('#cbb78e', [-3.7, hC(-3.7, z) + .16, z], [.15, .32, .15], [0, 0, 0], .01);
    for (let k = 0; k < 8; k++) { const an = k * TAU / 8; b.box(pk(rr, ['#9a8e7c', '#a99c86', '#85796a']), [WELL[0] + Math.cos(an) * .14, hC(WELL[0], WELL[1]) + .05, WELL[1] + Math.sin(an) * .14], [.09, .1, .08], [0, -an, 0], .02); }
    jarB(b, -4.25, -2.2, 1.0, '#b87a4a'); jarB(b, -4.4, -2.32, .8, '#a8683c'); jarB(b, FRX + .22, PZ - 1.1, 1.1, '#b87a4a'); jarB(b, FRX + .3, PZ + 1.0, .9, '#a8683c'); jarB(b, -5.3, .4, 1.0, '#b87a4a');
    b.box('#c9a15a', [-5.0, hC(-5.0, .4) + .04, .38], [.16, .08, .13], [0, .3, 0], .01); b.box('#b8914a', [-5.95, hC(-5.95, .4) + .04, .42], [.15, .08, .12], [0, -.2, 0], .01);
    ca.add(meshOf(b)); }
  // ---- palms: a trunk of boxes, ten fronds that droop, a few upright ones, a cluster of dates
  const palm = (x, z, s, sd) => { const rr = rng(sd), b = new GB(rr), n = 7; let cx = 0;
    for (let k = 0; k < n; k++) { const u = k / n; cx = .14 * s * u * u; b.box(k % 2 ? '#8a6a48' : '#7c5e3e', [cx, (k + .5) * .15 * s, 0], [.08 * s * (1 - .35 * u), .16 * s, .08 * s * (1 - .35 * u)], [0, 0, 0], .012); }
    const top = n * .15 * s;
    for (let k = 0; k < 10; k++) { const an = k * TAU / 10 + rr() * .3, len = (.5 + .12 * rr()) * s, tl = .45 + .3 * rr(); b.box(pk(rr, ['#5f8a3a', '#6a9a44', '#557f36']), [cx + Math.cos(an) * Math.cos(tl) * len / 2, top - Math.sin(tl) * len / 2, Math.sin(an) * Math.cos(tl) * len / 2], [len, .014 * s, .11 * s], [0, -an, -tl], .01); }
    for (let k = 0; k < 4; k++) { const an = k * TAU / 4 + .7, len = .32 * s; b.box('#74a24c', [cx + Math.cos(an) * Math.cos(.8) * len / 2, top + Math.sin(.8) * len / 2, Math.sin(an) * Math.cos(.8) * len / 2], [len, .014 * s, .09 * s], [0, -an, .8], .01); }
    b.add(G.ico0, '#a8602a', [cx + .04 * s, top - .05 * s, .03 * s], [.04 * s, .05 * s, .04 * s], [0, 0, 0], .01); b.add(G.ico0, '#98521e', [cx - .03 * s, top - .06 * s, -.04 * s], [.035 * s, .045 * s, .035 * s], [0, 0, 0], .01);
    const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z) - .02, z); m.castShadow = true; m.rotation.y = rr() * 6; ca.add(m); occ.push({ m, s: 1.05 * s }); return m; };
  [[-5.1, 2.4, .95, 11], [-9.7, -3.4, 1.05, 12], [-9.5, 2.0, .9, 13], [-2.1, 1.9, .85, 14], [-1.5, -3.0, 1.0, 15], [-6.4, -3.5, .85, 16], [1.5, 3.8, .95, 17], [-8.6, -4.6, .9, 18]].forEach(([x, z, s, sd]) => palm(x, z, s, sd));
  // ---- the prison yard: a compound of stone with a gate on its south side, a roof over one corner, mats, jars, two torches at the gate
  const pWalls = {}; let pBeam = null;
  { const b = new GB(rng(393)), rr = rng(394), cols = ['#9a8e7c', '#a99c86', '#85796a'], x0 = PRIS[0] - 1.2, x1 = PRIS[0] + 1.2, z0 = PRIS[1] - 1.1, z1 = PRIS[1] + 1.1, gl = PGATE[0] - .27, gr = PGATE[0] + .27;
    b.box('#7a6a52', [PRIS[0], hC(PRIS[0], PRIS[1]) + .006, PRIS[1]], [2.36, .012, 2.16], [0, 0, 0], .004);
    const WB = { N: new GB(rng(395)), E: new GB(rng(396)), W: new GB(rng(397)), S: new GB(rng(398)) };
    wallB(WB.N, rr, x0, z0, x1, z0, .72, .17, cols); wallB(WB.W, rr, x0, z0, x0, z1, .72, .17, cols); wallB(WB.E, rr, x1, z0, x1, z1, .72, .17, cols); wallB(WB.S, rr, x0, z1, gl, z1, .72, .17, cols); wallB(WB.S, rr, gr, z1, x1, z1, .72, .17, cols);
    for (const [x, z, k] of [[x0, z0, 'N'], [x1, z0, 'N'], [x0, z1, 'S'], [x1, z1, 'S']]) WB[k].box('#aa9d86', [x, hC(x, z) + .43, z], [.22, .86, .22], [0, 0, 0], .02);
    for (const k of Object.keys(WB)) { pWalls[k] = meshOf(WB[k]); ca.add(pWalls[k]); }
    for (const x of [gl, gr]) { b.box('#6a4a2a', [x, hC(x, z1) + .46, z1], [.14, .92, .14], [0, 0, 0], .01); b.box('#5a3a22', [x, hC(x, z1) + .93, z1], [.18, .05, .18], [0, 0, 0], .004); }
    { const bb = new GB(rng(399)); bb.box('#5a3a22', [PGATE[0], hC(PGATE[0], z1) + .96, z1], [.66, .07, .14], [0, 0, 0], .008); pBeam = meshOf(bb); ca.add(pBeam); }
    { const hx = gl + .07, hz = z1 + .02; b.box('#4a3220', [hx + Math.cos(1.1) * .13, hC(hx, hz) + .34, hz - Math.sin(1.1) * .13], [.26, .66, .03], [0, 1.1, 0], .006); for (let k = 0; k < 3; k++) b.box('#2e2218', [hx + Math.cos(1.1) * (.04 + k * .09), hC(hx, hz) + .34, hz - Math.sin(1.1) * (.04 + k * .09)], [.016, .6, .016], [0, 1.1, 0], .003); }   // the barred door, open
    for (const [x, z, a] of [[-3.8, -4.5, .05], [-3.0, -4.4, -.08], [-2.5, -5.4, .3]]) b.box('#8a7a5a', [x, hC(x, z) + .012, z], [.5, .016, .22], [0, a, 0], .004);
    for (const dx of [-.5, .5]) for (const dz of [-.4, .4]) b.box('#6a4a2a', [-2.62 + dx, hC(-2.62, -5.4) + .3, -5.38 + dz], [.04, .6, .04], [0, 0, 0], .006);
    b.box('#8a6a3a', [-2.62, hC(-2.62, -5.4) + .62, -5.38], [1.2, .045, .95], [0, 0, 0], .01);
    jarB(b, -4.15, -5.6, 1.0, '#a8683c'); jarB(b, -4.3, -5.45, .8, '#b87a4a'); jarB(b, -2.35, -4.6, .9, '#a8683c');
    b.box('#9a8e7c', [-4.3, hC(-4.3, -4.9) + .07, -4.9], [.14, .14, .7], [0, 0, 0], .015);
    ca.add(meshOf(b)); }
  const ptPos = [[PGATE[0] - .4, PGATE[1] - .12 + 1.1 - 1.1], [PGATE[0] + .4, PGATE[1] - .12]], PT = [[PGATE[0] - .27, PRIS[1] + 1.1 + .1], [PGATE[0] + .27, PRIS[1] + 1.1 + .1]];
  { const b = new GB(rng(395)); for (const [x, z] of PT) b.box('#5a3a22', [x, hC(x, z) + .8, z], [.03, .24, .03], [0, 0, 0], .01); ca.add(meshOf(b)); }
  const ptG = PT.map(([x, z]) => { const s = spriteGlow(x, hC(x, z) + .98, z, .3, 0xffa850, 0), s2 = spriteGlow(x, hC(x, z) + .96, z, .12, 0xfff0c0, 0); g.add(s, s2); return [s, s2]; });
  const ptL = PT.map(([x, z]) => { const l = new THREE.PointLight(0xffa050, 0, 4.6, 1.6); l.position.set(x, hC(x, z) + 1.0, z - .15); return l; });
  const prL = new THREE.PointLight(0xffb060, 0, 3.4, 1.5); prL.position.set(PRIS[0] - .1, hC(PRIS[0], PRIS[1]) + .85, PRIS[1] + .1);
  // ---- props: the cloak (39:12), a water jar carried at the start, the keys of the prison, spears for the guards
  const mkCloak = () => { const gr = new THREE.Group(), b = new GB(rng(380)); b.box('#2f6a72', [0, 0, 0], [.2, .05, .15], [0, .2, 0], .01); b.box('#d8b048', [0, .012, .07], [.2, .052, .02], [0, .2, 0], .004); b.box('#245860', [.07, -.06, .01], [.1, .12, .12], [0, 0, .2], .01); b.box('#2f6a72', [-.07, -.045, -.02], [.09, .09, .1], [0, 0, -.2], .01); gr.add(meshOf(b)); g.add(gr); gr.visible = false; return gr; };
  const mkJarP = () => { const gr = new THREE.Group(), b = new GB(rng(381)); b.add(G.cylT, '#b87a4a', [0, 0, 0], [.07, .17, .07], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [0, .17, 0], [.038, .04, .038], [0, 0, 0], .005); b.box('#8a5a2a', [.07, .12, 0], [.02, .07, .03], [0, 0, 0], .004); b.box('#8a5a2a', [-.07, .12, 0], [.02, .07, .03], [0, 0, 0], .004); gr.add(meshOf(b)); g.add(gr); gr.visible = false; return gr; };
  const mkKeys = () => { const gr = new THREE.Group(), b = new GB(rng(382)); for (let k = 0; k < 8; k++) { const a = k * TAU / 8; b.box('#d8aa48', [Math.cos(a) * .028, 0, Math.sin(a) * .028], [.014, .012, .02], [0, -a, 0], .002); } for (let k = 0; k < 3; k++) { b.box('#b89038', [-.01 + k * .014, -.04, .005 * k], [.01, .07, .012], [0, 0, 0], .002); b.box('#b89038', [-.01 + k * .014, -.072, .01 * k], [.024, .012, .012], [0, 0, 0], .002); } gr.add(meshOf(b)); g.add(gr); gr.visible = false; return gr; };
  const CLOAK = mkCloak(), JARP = mkJarP(), KEYS = mkKeys();
  const mkSpear = () => { const st = new THREE.Group(), b = new GB(rng(383)); b.box('#6b4a2c', [.2, .62, -.08], [.028, 1.3, .028], [0, 0, .04], .01); b.add(G.cone5, '#c0c4cc', [.215, 1.27, -.08], [.03, .1, .03], [0, 0, .04], .004); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; st.add(m); return st; };

  const far = farMountains10(rng(67)); g.add(far);
  const sea = cloudSea(rng(68), 150, [[0, 0, 22]]); g.add(sea.mesh);
  const sunS = spriteGlow(0, 0, 0, 18, 0xff9a70, 0), sunS2 = spriteGlow(0, 0, 0, 7, 0xffd8b8, 0); g.add(sunS, sunS2);
  const stars = makeStars({ seed: 46 }); g.add(stars.group);
  const motes = makeMotes({ n: 60, area: [18, 3, 8], size: .012, v: .06, seed: 39, color: 0xf0d9a0 }); g.add(motes.mesh);
  const dust = makeMotes({ n: 70, area: [10, 1.6, 6], size: .02, v: .2, seed: 43, color: 0xc8a878 }); g.add(dust.mesh);
  const dustR = makeMotes({ n: 46, area: [2.4, .7, 1.4], size: .035, v: .5, seed: 47, color: 0xd8b888 }); g.add(dustR.mesh);
  const CLOUD = [[0.0, '#f0d0a8'], [8.8, '#f0d0a8'], [8.9, '#e8d0ac'], [25.45, '#e8d0ac'], [25.55, '#e8c8a4'], [37.9, '#e8c8a4'], [38.0, '#e8d0ac'], [53.1, '#e8d0ac'], [53.2, '#e8c8a4'], [62.8, '#e8c8a4'], [90, '#4a3a5a'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0.0, '#6a5848'], [8.8, '#6a5848'], [8.9, '#6a5a48'], [25.45, '#6a5a48'], [25.55, '#6a5648'], [37.9, '#6a5648'], [38.0, '#6a5a48'], [53.1, '#6a5a48'], [53.2, '#6a5648'], [62.8, '#6a5648'], [90, '#2a2238'], [110, '#7a5668'], [130, '#6a5c4a']];
  const colAt = (keys, t) => { let i = 1; while (i < keys.length - 1 && t > keys[i][0]) i++; const [ta, a] = keys[i - 1], [tb, b] = keys[i], k = ease.inOutSine(seg(t, ta, tb)); return css(mx(rgbOf(a), rgbOf(b), k)); };
  const FARC = new THREE.Color('#8498c4');
  const bgAtW = t => { let i = 1; while (i < bg.length - 1 && t > bg[i][0]) i++; const [ta, A] = bg[i - 1], [tb, B] = bg[i], k = ease.inOutSine(seg(t, ta, tb)); return mx(rgbOf(A[1]), rgbOf(B[1]), k); };
  // ---- animation helpers
  const walkAnim = (t, ph = 0, sp = 9.5) => { const w = Math.sin(t * sp + ph); return { a0x: .4 * w, a1x: -.4 * w, hop: Math.abs(w) * .018 }; };
  function fig(f, x, z, ry, mv, t, ph, extra = {}, sp = 9.5, y0 = 0) { const w = walkAnim(t, ph, sp); pose(f, x, gAt(x, z) - .02 + y0 + (mv ? w.hop : 0), z, ry, { ...(mv ? { a0x: w.a0x, a1x: w.a1x } : {}), ...extra }); }
  const ON = (t, a, b, c, d) => smooth(a, b, t) * (1 - smooth(c, d, t));
  const GE = (t, list) => { const o = {}; for (const [a, b, c, d, ex] of list) { const w = ON(t, a, b, c, d); if (w > .0005) for (const k in ex) o[k] = (o[k] || 0) + ex[k] * w; } return o; };
  const v3 = new THREE.Vector3(), state = {};
  const walk = (ts, v, pts) => { const ks = [[ts, pts[0][0], pts[0][1], 'L']]; let t = ts; for (let i = 1; i < pts.length; i++) { t += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]) / v; ks.push([t, pts[i][0], pts[i][1], 'L']); } return ks; };
  // route builder: positions at times, constant speed between waypoints, still while waiting
  const route = (t0, p) => { const ks = [[t0, p[0], p[1], 'L']]; const api = { keys: ks, go(v, q) { const l = ks[ks.length - 1]; ks.push([l[0] + Math.hypot(q[0] - l[1], q[1] - l[2]) / v, q[0], q[1], 'L']); return api; }, wait(tt) { const l = ks[ks.length - 1]; if (tt > l[0]) ks.push([tt, l[1], l[2], 'L']); return api; } }; return api; };
  const sinP = (t, a, d) => { const u = clamp((t - a) / d); return Math.sin(Math.PI * u) ** 2; };   // one smooth pulse (a bow)

  const PW = [...PATH].reverse();                                   // the road, walked from the gate west to the camp
  const along = (r, v, off, from, to) => { for (const q of PW) { if (q[0] > from + .01 || q[0] < to - .01) continue; r.go(v, [q[0], q[1] + off]); } return r; };      // follow the road westward between x = from and x = to
  const alongE = (r, v, off, from, to) => { for (const q of PATH) { if (q[0] < from - .01 || q[0] > to + .01) continue; r.go(v, [q[0], q[1] + off]); } return r; };  // and eastward
  const hdgAt = (keys, t) => { let last = null, first = null; for (let i = 1; i < keys.length; i++) { const a = keys[i - 1], b = keys[i]; if (Math.hypot(b[1] - a[1], b[2] - a[2]) <= .01) continue; const d = [b[1] - a[1], b[2] - a[2]]; if (!first) first = d; if (a[0] <= t) last = d; else break; } const d = last || first; return d ? headZ(d[0], d[1]) : 0; };
  const ACT = [];
  const act = (f, keys, o = {}) => { const a = { f, keys, ph: o.ph ?? ACT.length * 1.3, sp: o.sp ?? 7, face: o.face || null, show: o.show || (() => true), ex: o.ex || null, y: o.y || null }; ACT.push(a); return a; };
  const W_ = (a, b) => t => t >= a && t < b;
  const mixA = (...o) => { const r = { a0z: -.1, a1z: .1 }; for (const x of o) for (const k in x) r[k] = (r[k] || 0) + x[k]; return r; };
  const aF = k => k > .001 ? { a0x: -.9 * k, a1x: -.9 * k, a0z: .35 * k, a1z: -.35 * k } : {};      // hands together in front
  const aO = k => k > .001 ? { a0x: -.6 * k, a1x: -.6 * k, a0z: -.95 * k, a1z: .95 * k } : {};        // hands open to the sides
  const aP = k => k > .001 ? { a0x: -1.4 * k, a1x: .2 * k, a0z: -.5 * k, a1z: .1 * k } : {};          // one arm out, pointing
  const toward = (x, z, p) => headZ(p[0] - x, p[1] - z);
  const trek = (r, v, off, dest) => { alongE(r, v, off, -3.0, 3.2); r.go(v, [4.3, 2.7 + off]).go(v, [5.3, 3.9 + off]).go(v, [8.0, 4.7 + .6 * off]).go(v, [9.8, 5.2 + .6 * off]).go(v, dest); return r; };

  // ---- the people. Joseph keeps the face and body of Genesis 37 to 41 (seed 930), now in fine linen with the gold chain (41:42). Jacob is the Jacob of Genesis 33 to 37 (seed 720). The ten brothers (seeds 1100 to 1109), Benjamin (1110) and the servant are new, unnamed on screen except Simeon, the fourth of the ten
  const jac = mkJacob(rng(720));
  const ben = person(rng(1110), { pants: '#d9ccb0', top: '#4f9a8a', skin: '#c58c60', hair: '#2a1a10', sash: '#c8884a', seed: 1110 }, .38);
  const joL = person(rng(930), { pants: '#efe6d0', top: '#f4ecd8', skin: '#c58c60', hair: '#2a1a10', sash: '#d8b048', seed: 930 }, .44);
  const BRC = [['#8a4a3a', '#d8ccb0', '#b98a62', '#2a1a10', '#efe6d0', 1100, .47], ['#4a6a8a', '#d4c8a8', '#a8714a', '#3a2a1a', null, 1101, .46], ['#6a7a4a', '#d8ccb0', '#c58c60', null, '#e0d4b8', 1102, .45], ['#7a5a2a', '#cfc2a0', '#a8714a', '#3a2a1a', null, 1103, .46],
    ['#8a6a8a', '#d8c8a8', '#b98a62', null, '#efe6d0', 1104, .44], ['#a8704a', '#d0c4a4', '#c58c60', '#2a1a10', null, 1105, .46], ['#5a6a8a', '#d8ccb0', '#9a6a44', null, '#d8ccb0', 1106, .45], ['#9a5a4a', '#e0d4b8', '#b98a62', '#3a2a1a', null, 1107, .46],
    ['#6a8a7a', '#d4c8a8', '#a8714a', null, '#efe6d0', 1108, .44], ['#8a7a4a', '#d8ccb0', '#c58c60', '#2a1a10', '#e0d4b8', 1109, .45]];
  const br = BRC.map(([top, pants, skin, beard, cloth, seed, sc]) => person(rng(seed), { pants, top, skin, hair: '#2a1a10', beard, cloth, sash: '#6a4a2a', seed }, sc));
  br[1] = person(rng(990), { pants: '#d9ccb0', top: '#3f5a7a', skin: '#b98a62', hair: '#2e1d10', beard: '#2e1d10', cloth: '#e8dcc0', mantle: '#7a4a2a', sash: '#6a3a1a', seed: 990 }, .46);   // Judah (the Judah of Genesis 38)
  const SIM = 3;
  const gu1 = person(rng(952), { pants: '#d8ccb0', top: '#7a5a3a', skin: '#a8714a', hair: '#2a1a10', cloth: '#d8c9a8', sash: '#3a2a1a', seed: 952 }, .47);
  const gu2 = person(rng(953), { pants: '#d8ccb0', top: '#6a5a4a', skin: '#9a6a44', hair: '#2a1a10', cloth: '#d8c9a8', sash: '#3a2a1a', seed: 953 }, .47);
  [gu1, gu2].forEach(o => o.group.add(mkSpear()));
  const sv = person(rng(950), { pants: '#e8dcc0', top: '#e8dcc0', skin: '#a8714a', hair: '#2a1a10', sash: '#8a6a3a', seed: 950 }, .42);
  const dnk = [0, 1, 2, 3, 4].map(i => { const s = makeDonkey(rng(810 + i)); s.group.scale.setScalar(.55);
    { const b = new GB(rng(830 + i)); for (const sz of [-1, 1]) { b.add(G.ico0, '#d8c9a0', [-.02, .76, sz * .16], [.1, .12, .08], [0, 0, 0], .004); b.box('#a8946a', [-.02, .87, sz * .16], [.05, .02, .05], [0, 0, 0], .002); } s.group.add(new THREE.Mesh(b.build(), lam)); }
    g.add(s.group); return s; });
  const ALLP = [jac, ben, joL, ...br, gu1, gu2, sv]; ALLP.forEach(o => g.add(o.group));
  // ---- Joseph's gold chain (41:42) rides on the linen figure
  { const b = new GB(rng(791)), N = 20; for (let k = 0; k < N; k++) { const a = k / N * TAU, s = Math.sin(a), fr = s > 0 ? s * s : 0; b.box(k % 2 ? '#e8c040' : '#d8aa30', [Math.cos(a) * .17, .925 - .17 * fr, s * .17], [.038, .03, .038], [0, -a, 0], .003); }
    b.box('#f2ce50', [0, .735, .175], [.05, .06, .02], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; joL.group.add(m); }
  const ropeG = new THREE.Group(); { const b = new GB(rng(793)); for (const [y, r] of [[.9, .19], [.8, .19], [.7, .18]]) for (let k = 0; k < 14; k++) { const a = k / 14 * TAU; b.box('#7a5a32', [Math.cos(a) * r, y, Math.sin(a) * r * .8], [.055, .035, .055], [0, -a, 0], .003); }
    b.box('#7a5a32', [0, .66, .2], [.2, .035, .06], [0, 0, 0], .003); b.box('#6a4a28', [0, .56, .22], [.035, .16, .035], [0, 0, 0], .003); ropeG.add(new THREE.Mesh(b.build(), lam)); ropeG.visible = false; br[SIM].group.add(ropeG); }
  // ---- props: sack stacks at the court, the silver
  const sackB = (b, x, y, z, ry = 0) => { b.add(G.ico0, '#d8c9a0', [x, y + .045, z], [.06, .05, .09], [0, ry, 0], .004); b.box('#a8946a', [x, y + .1, z], [.03, .02, .03], [0, ry, 0], .002); };
  const sackStack = (b, x, z, ry = 0) => { const y = hC(x, z); for (const [dx, dz] of [[-.07, -.1], [.07, -.1], [-.07, .1], [.07, .1], [0, 0]]) sackB(b, x + dx, y, z + dz, ry); for (const [dx, dz] of [[0, -.1], [0, .1]]) sackB(b, x + dx, y + .08, z + dz, ry); sackB(b, x, y + .16, z, ry); };
  const sackCourt = new THREE.Group(); { const b = new GB(rng(792)); sackStack(b, -4.85, -1.95); sackStack(b, -5.0, -1.75, .4); sackB(b, -4.7, hC(-4.7, -1.85), -1.85, .8); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; sackCourt.add(m); g.add(sackCourt); }
  const mkSackSilver = (spill, sd) => { const gr = new THREE.Group(), b = new GB(rng(sd)), rr = rng(sd + 1), tilt = spill ? .55 : 0;
    b.add(G.ico0, '#d8c9a0', [0, .075, 0], [.13, .1, .17], [0, 0, tilt], .004); b.box('#b89c68', [spill ? .06 : 0, .15, 0], [.11, .02, .11], [0, 0, tilt], .002);
    const n = spill ? 30 : 16;
    for (let k = 0; k < n; k++) { const a = rr() * TAU, d = spill ? .06 + rr() * .34 : rr() * .06, x = Math.cos(a) * d + (spill ? .16 : 0), z = Math.sin(a) * d, y = spill ? .012 + rr() * .02 : .15 + rr() * .035;
      b.add(G.cyl6, pk(rr, ['#eef0f6', '#d8dce6', '#f6f7fb']), [x, y, z], [.028, .007, .028], [rr() * .6, rr() * 3, rr() * .6], .002); }
    gr.add(new THREE.Mesh(b.build(), lam)); gr.visible = false; g.add(gr); return gr; };
  const silverIn = mkSackSilver(false, 840), silverSp = mkSackSilver(true, 850);
  const SACKP = [-4.5, -.7], SPILLP = [1.62, 1.1];
  const glint = spriteGlow(0, 0, 0, .3, 0xffffff, 0); g.add(glint);
  // ---- Canaan: three tents on a dry rise, dead trees, dry scrub (Genesis 42:1-5, 42:29-38)
  const CANH = [];
  const CT = [[3.6, -6.8, .95, '#cdb48c', 0], [2.1, -6.45, .8, '#c2a67a', .35], [5.1, -6.6, .8, '#d4c29c', -.3]];
  CT.forEach(([x, z, s, c, ry], i) => { const m = tentMesh(rng(1200 + i), c, s); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.castShadow = true; ca.add(m); CANH.push(m); });
  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - CAN[0], p.z - CAN[1]) < 3.4) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const deadTree = (x, z, s, sd) => { const rr = rng(sd), b = new GB(rr); let cx = 0; const n = 6;
    for (let k = 0; k < n; k++) { cx = .05 * s * Math.sin(k * 1.3); b.box(k % 2 ? '#6a5844' : '#5e4c3a', [cx, (k + .5) * .17 * s, 0], [.075 * s * (1 - .4 * k / n), .18 * s, .075 * s * (1 - .4 * k / n)], [0, 0, 0], .01); }
    const top = n * .17 * s;
    for (let k = 0; k < 6; k++) { const an = k * TAU / 6 + rr() * .5, len = (.38 + .22 * rr()) * s, tl = .5 + .5 * rr(), y0 = top * (.55 + .4 * rr());
      b.box('#54422f', [cx + Math.cos(an) * Math.cos(tl) * len / 2, y0 + Math.sin(tl) * len / 2, Math.sin(an) * Math.cos(tl) * len / 2], [len, .03 * s, .03 * s], [0, -an, tl], .006);
      b.box('#54422f', [cx + Math.cos(an) * Math.cos(tl) * len * .9, y0 + Math.sin(tl) * len * .95, Math.sin(an) * Math.cos(tl) * len * .9], [len * .45, .02 * s, .02 * s], [0, -an + .6, tl + .5], .005); }
    const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z) - .02, z); m.castShadow = true; m.rotation.y = rr() * 6; ca.add(m); CANH.push(m); occ.push({ m, s: .9 * s }); return m; };
  [[2.1, -5.0, 1.5, 1210], [5.9, -5.1, 1.7, 1211], [2.8, -8.0, 1.3, 1212], [4.6, -8.2, 1.6, 1213], [1.9, -7.6, 1.2, 1214]].forEach(([x, z, s, sd]) => deadTree(x, z, s, sd));
  { const b = new GB(rng(1220)), rr = rng(1221); for (let k = 0; k < 70; k++) { const a = rr() * TAU, d = 1.2 + rr() * 3.8, x = CAN[0] + Math.cos(a) * d, z = CAN[1] + Math.sin(a) * d * .9; if (hC(x, z) < .15) continue; const h = .07 + rr() * .11;
      b.add(G.cone5, pk(rr, ['#b8a478', '#a89466', '#c4b088', '#9a8a60']), [x, hC(x, z) + h * .5, z], [.03, h, .03], [(rr() - .5) * .3, 0, (rr() - .5) * .3], .02); }
    for (let k = 0; k < 16; k++) { const a = rr() * TAU, d = .8 + rr() * 3.4, x = CAN[0] + Math.cos(a) * d, z = CAN[1] + Math.sin(a) * d; if (hC(x, z) < .15) continue; if (x > 4.2 && Math.abs(z + 5.3) < 1.3) { for (let q = 0; q < 6; q++) rr(); continue; } b.add(G.ico0, pk(rr, ['#9a8e7c', '#a99c86', '#85796a']), [x, hC(x, z), z], [.1 + rr() * .16, .07 + rr() * .1, .1 + rr() * .16], [rr() * 3, rr() * 3, 0], .05); }
    b.add(G.cylT, '#b87a4a', [2.85, hC(2.85, -7.5), -7.5], [.07, .15, .07], [0, 0, 0], .01); b.add(G.cylT, '#a8683c', [4.3, hC(4.3, -7.5), -7.5], [.06, .13, .06], [0, 0, 0], .01);
    const m = new THREE.Mesh(b.build(), lam); m.receiveShadow = true; ca.add(m); CANH.push(m); }

  // ---- Genesis 43 props: the gifts (43:11-15), the double silver at the camp (43:12-15), the washing basin (43:31), the meal table (43:32-34)
  const mkGifts = sd => { const gr = new THREE.Group(), b = new GB(rng(sd)), rr = rng(sd + 1);
    for (const [x, z, s, c] of [[0, 0, 1.0, '#b87a4a'], [.17, .06, .8, '#a8683c'], [-.16, .08, .9, '#c89a3a'], [.06, -.18, .8, '#b8723e'], [-.12, -.17, 1.0, '#a8683c'], [.3, -.14, .75, '#c89a3a']]) { b.add(G.cylT, c, [x, 0, z], [.068 * s, .15 * s, .068 * s], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, .15 * s, z], [.036 * s, .035 * s, .036 * s], [0, 0, 0], .005); }
    b.box('#a8825a', [-.34, .04, .02], [.17, .08, .13], [0, .3, 0], .01);
    for (let k = 0; k < 9; k++) b.add(G.ico0, pk(rr, ['#c8a870', '#b89258', '#d4b680']), [-.34 + (rr() - .5) * .1, .09 + rr() * .02, .02 + (rr() - .5) * .08], [.03, .022, .03], [rr() * 3, rr() * 3, 0], .002);
    b.box('#d8c9a0', [0, .035, .3], [.2, .07, .1], [0, .2, 0], .01); b.box('#9a7a4a', [0, .075, .3], [.21, .012, .11], [0, .2, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; gr.add(m); gr.visible = false; g.add(gr); return gr; };
  const GA = [2.45, -3.55], GB1 = [-5.0, -1.85];
  const giftsA = mkGifts(870), giftsB = mkGifts(871);
  giftsA.position.set(GA[0], hC(GA[0], GA[1]), GA[1]); giftsB.position.set(GB1[0], hC(GB1[0], GB1[1]), GB1[1]); giftsB.rotation.y = .5;
  const SA1 = [2.6, -3.0], SA2 = [2.9, -2.9];
  const silverA1 = mkSackSilver(false, 860), silverA2 = mkSackSilver(false, 862);
  silverA1.position.set(SA1[0], hC(SA1[0], SA1[1]), SA1[1]); silverA2.position.set(SA2[0], hC(SA2[0], SA2[1]), SA2[1]); silverA2.rotation.y = 1.1;
  const BASN = [-6.22, -1.62];
  const basin = new THREE.Group(); { const b = new GB(rng(880)); b.add(G.cyl6, '#a8946a', [0, 0, 0], [.05, .27, .05], [0, 0, 0], .005); b.add(G.cyl6, '#b8946a', [0, .27, 0], [.12, .055, .12], [0, 0, 0], .004); b.add(G.cyl6, '#8fb4cc', [0, .322, 0], [.1, .004, .1], [0, 0, 0], .001);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; basin.add(m); basin.position.set(BASN[0], hC(BASN[0], BASN[1]), BASN[1]); basin.visible = false; g.add(basin); }
  const TBL = [-4.62, -.62];
  const tableG = new THREE.Group(), platG = new THREE.Group();
  { const b = new GB(rng(890)), y0 = hC(TBL[0], TBL[1]);
    b.box('#8a6a44', [0, .2, 0], [1.7, .035, .5], [0, 0, 0], .006);
    for (const sx of [-.78, .78]) for (const sz of [-.2, .2]) b.box('#6a4e30', [sx, .1, sz], [.04, .2, .04], [0, 0, 0], .004);
    b.box('#e8dcc0', [0, .219, 0], [1.5, .004, .32], [0, 0, 0], .002);
    tableG.add(new THREE.Mesh(b.build(), lam));
    const b2 = new GB(rng(891)), rr = rng(892), top = .224;
    const plate = (x, z, r, big) => { b2.add(G.cyl6, '#e0d2b0', [x, top, z], [r, .012, r], [0, 0, 0], .002);
      const n = big ? 9 : 2; for (let k = 0; k < n; k++) { const a = rr() * TAU, d = big ? rr() * r * .6 : rr() * r * .3, h = big ? .022 + rr() * .05 : .014 + rr() * .012;
        b2.add(G.ico0, pk(rr, ['#a8683c', '#c8883e', '#8a5a2a', '#b4742e', '#c89a3a', '#6a8a4a']), [x + Math.cos(a) * d, top + .012 + h * .5 + (big ? rr() * .02 : 0), z + Math.sin(a) * d], [r * (big ? .4 : .5), h, r * (big ? .4 : .5)], [rr() * 3, rr() * 3, 0], .002); } };
    for (const x of [-.3, -.05, .2, .45, .7]) { plate(x, -.14, .065, false); plate(x, .14, .065, false); }
    plate(-.66, 0, .17, true);                                   // Benjamin's portion (43:34): about five times the size of the others
    platG.add(new THREE.Mesh(b2.build(), lam)); tableG.add(platG);
    tableG.position.set(TBL[0], y0, TBL[1]); tableG.visible = false; g.add(tableG); }

  let SID = ''; let CAMREF = null;
  const SH = (...w) => t => w.some(([a, b]) => t >= a && t < b);
  const still = (f, p, a, b, o = {}) => act(f, [[0, p[0], p[1], 'L']], { show: Array.isArray(a) ? SH(...a) : W_(a, b), ...o });
  const roadZ = x => { for (let i = 0; i < PATH.length - 1; i++) { const a = PATH[i], b = PATH[i + 1]; if (x >= a[0] && x <= b[0]) return lerp(a[1], b[1], (x - a[0]) / (b[0] - a[0])); } return x < PATH[0][0] ? PATH[0][1] : PATH[PATH.length - 1][1]; };
  const aLerp = (a, b, k) => a + Math.atan2(Math.sin(b - a), Math.cos(b - a)) * k;
  const TH = [-6.02, -.6], JAC = [3.6, -5.6], BEN = [3.15, -5.5], DOOR = [-6.4, -1.0], BASP = [-5.98, -1.62], SVG = [-4.05, -1.0], SPT = [-3.3, -3.0];
  const bow = (t, a, b, c, d, k = 1.0) => k * ON(t, a, b, c, d);
  const DKR = [];
  const D5 = k => [2.9 + .5 * k, -3.3 - .2 * (k % 2)];
  const LOAD = j => { const d = D5(j % 5); return j < 5 ? [d[0] - .3, d[1] + .22] : [d[0] + .3, d[1] + .5]; };
  // ---- Genesis 47: Pharaoh's court, Goshen, the granary and the fields, Jacob's bed
  const HE = Math.PI / 2, HW = -Math.PI / 2, HN = Math.PI;
  const aU = k => k > .001 ? { a0x: -2.3 * k, a1x: -2.3 * k, a0z: -.35 * k, a1z: .35 * k } : {};      // both hands raised
  const aOne = k => k > .001 ? { a1x: -1.15 * k, a1z: -.35 * k } : {};                                // one arm forward
  const aE = k => k > .001 ? { a0x: -1.5 * k, a1x: -1.5 * k, a0z: -.1 * k, a1z: .1 * k } : {};        // both arms held out in front: to give
  const aD = k => k > .001 ? { a0x: -1.0 * k, a1x: -1.0 * k, a0z: -.12 * k, a1z: .12 * k } : {};      // both hands down to the ground
  const lyA = k => k > .001 ? { a0x: -.6 * k, a1x: -.6 * k, a0z: -.3 * k, a1z: .3 * k } : {};          // lying: both hands open
  const lyP = k => k > .001 ? { a1x: -1.25 * k, a1z: .45 * k } : {};                                   // lying: one hand raised
  const nightF = t => 0;   // no stars: the storm and the fire on the mountain light the whole episode
  const darkF = t => 0;

  const pha = person(rng(972), { pants: '#efe6d0', top: '#f2ead6', skin: '#b98a62', hair: '#1a1410', cloth: '#2e5a9a', mantle: '#c9a15a', sash: '#d8b048', seed: 972 }, .5);
  { const b = new GB(rng(973)); b.box('#d8aa48', [0, 1.1, 0], [.23, .05, .23], [0, 0, 0], .008); b.box('#e8c458', [0, 1.145, .115], [.03, .07, .03], [0, 0, 0], .004); b.box('#d8aa48', [0, 1.14, -.115], [.2, .04, .02], [0, 0, 0], .004); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; pha.group.add(m); }
  g.add(pha.group);
  const thr = new THREE.Group(); { const b = new GB(rng(385)), x = -6.02, z = -.6, y = hC(x, z) + .03;
    b.box('#bfa87c', [x, y + .01, z], [.44, .02, .44], [0, 0, 0], .004); b.box('#8a6a3a', [x, y + .08, z], [.27, .12, .25], [0, 0, 0], .004); b.box('#2e5a9a', [x + .005, y + .15, z], [.25, .025, .23], [0, 0, 0], .003);
    b.box('#8a6a3a', [x - .115, y + .3, z], [.03, .3, .25], [0, 0, 0], .004); b.box('#d8aa48', [x - .118, y + .46, z], [.036, .028, .27], [0, 0, 0], .003); for (const dz of [-.115, .115]) b.box('#8a6a3a', [x, y + .2, z + dz], [.24, .03, .03], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; thr.add(m); thr.visible = false; g.add(thr); }

  const WIV = [[1460, '#a8564a', '#efe6d0', '#c58c60'], [1461, '#4a7a8a', '#e8dcc0', '#b98a62'], [1462, '#8a6a9a', '#efe6d0', '#a8714a'], [1463, '#b8944a', '#e8dcc0', '#c58c60']].map(([sd, top, cloth, skin]) => person(rng(sd), { pants: '#e8dcc0', top, skin, hair: '#1e1208', long: true, cloth, sash: '#8a6a3a', seed: sd }, .41));
  const KID = [[1470, .27, '#c9553c', '#b98a62'], [1471, .29, '#4f9a8a', '#c58c60'], [1472, .25, '#d8b048', '#a8714a'], [1473, .28, '#6a7aa8', '#c58c60'], [1474, .26, '#a8704a', '#b98a62']].map(([sd, sc, top, skin]) => person(rng(sd), { pants: '#e8dcc0', top, skin, hair: '#1e1208', seed: sd }, sc));
  g.add(...WIV.map(o => o.group), ...KID.map(o => o.group));
  const ofc = person(rng(1690), { pants: '#e8dcc0', top: '#e8dcc0', skin: '#a8714a', hair: '#2a1a10', cloth: '#d8c9a8', sash: '#3a2a1a', seed: 1690 }, .44);
  const VQ = [[1700, '#8a6a4a', '#d8c9a8', '#a8714a', .42], [1701, '#6a7a5a', '#d4c8a8', '#c58c60', .43], [1702, '#a07850', '#d8ccb0', '#b98a62', .42], [1703, '#7a6a8a', '#d0c4a4', '#9a6a44', .43],
    [1704, '#8a5a4a', '#d8ccb0', '#c58c60', .42], [1705, '#5a7a8a', '#d4c8a8', '#a8714a', .43], [1706, '#9a8a5a', '#d8c9a8', '#b98a62', .42], [1707, '#7a5a3a', '#d0c4a4', '#9a6a44', .43]]
    .map(([sd, top, pants, skin, sc]) => person(rng(sd), { pants, top, skin, hair: '#2a1a10', beard: sd % 2 ? '#2a1a10' : null, sash: '#6a4a2a', seed: sd }, sc));
  g.add(ofc.group, ...VQ.map(o => o.group));
  // ---- the granary yard (east of the river), its sacks and heaps, and the field that is dry and then green
  const FLD = [[2.55, 4.7, 4.85, 6.8]];
  const mkField = lush => { const b = new GB(rng(lush ? 771 : 772)), rr = rng(lush ? 773 : 774);
    for (const [x0, z0, x1, z1] of FLD) { const nr = Math.round((x1 - x0) / .17), nz = Math.round((z1 - z0) / .15);
      for (let r = 0; r < nr; r++) for (let k = 0; k < nz; k++) { const x = x0 + (r + .5) * (x1 - x0) / nr + (rr() - .5) * .03, z = z0 + (k + .5) * (z1 - z0) / nz + (rr() - .5) * .04, y = hC(x, z);
        if (lush) { const h = .17 + rr() * .1; b.box(pk(rr, ['#6a9a3e', '#5f8f38', '#78a444', '#8aa84a']), [x, y + h / 2, z], [.07, h, .07], [(rr() - .5) * .2, rr() * 3, (rr() - .5) * .2], .01); if (rr() < .55) b.box(pk(rr, ['#d8b848', '#c9a83c']), [x, y + h + .012, z], [.05, .04, .05], [0, rr() * 3, 0], .005); }
        else { const h = .035 + rr() * .045; b.box(pk(rr, ['#b8a478', '#a89466', '#c4b088']), [x, y + h / 2, z], [.06, h, .06], [(rr() - .5) * .5, rr() * 3, (rr() - .5) * .5], .01); } } }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = lush; m.receiveShadow = true; ca.add(m); return m; };
  const fLush = mkField(true), fDry = mkField(false);
  // ---- the granary yard east of the river: three round granaries, a low wall, sacks, and two heaps of grain that grow (41:47-49)
  const SILOS = [[3.05, 3.02], [3.62, 3.12], [3.32, 3.78]], PILES = [[2.55, 3.0], [2.6, 3.6]];
  { const b = new GB(rng(780)), rr = rng(781), cols = ['#cdb48c', '#c2a67a', '#d4c29c'];
    wallB(b, rr, 2.2, 2.5, 4.3, 2.5, .13, .09, cols); wallB(b, rr, 4.3, 2.5, 4.3, 4.4, .13, .09, cols); wallB(b, rr, 4.3, 4.4, 2.2, 4.4, .13, .09, cols);
    for (const [x, z] of SILOS) { const y = hC(x, z); b.add(G.cylT, '#c8b088', [x, y, z], [.26, .52, .26], [0, 0, 0], .02); b.box('#b09a70', [x, y + .26, z], [.54, .03, .5], [0, 0, 0], .01); b.add(G.ico1, '#b8a078', [x, y + .52, z], [.27, .17, .27], [0, 0, 0], .02); b.box('#2a1c12', [x - .255, y + .1, z], [.03, .13, .1], [0, 0, 0], .004); b.box('#2a1c12', [x, y + .68, z], [.08, .03, .08], [0, 0, 0], .004); }
    sackStack(b, 3.95, 2.78); sackStack(b, 4.05, 3.9, .5); sackStack(b, 2.75, 4.15, -.4); sackB(b, 3.0, hC(3.0, 3.5), 3.5, .5); sackB(b, 3.7, hC(3.7, 3.5), 3.5, 1.1);
    const granM = meshOf(b); granM.visible = false; ca.add(granM); }
  const pileM = PILES.map(([x, z], i) => { const b = new GB(rng(783 + i)); b.add(G.ico1, '#d8aa44', [0, .09, 0], [.34, .2, .3], [0, i, 0], .012); b.add(G.ico0, '#c8982c', [.12, .06, .1], [.18, .1, .16], [0, 1, 0], .01); const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z), z); m.castShadow = true; ca.add(m); return m; });

  pileM.forEach(m => { m.scale.setScalar(1); m.visible = false; });
  // ---- the table and the balance by the granary, the sacks that change hands
  const TBL47 = [3.2, 1.72], OFP = [3.2, 2.12], TJ = [2.78, 1.72], GATE = [5.75, .35];
  const tblG = new THREE.Group(); { const b = new GB(rng(1691)), x = TBL47[0], z = TBL47[1], y = hC(x, z);
    b.box('#8a6a3a', [x, y + .2, z], [.5, .03, .3], [0, 0, 0], .004);
    for (const [dx, dz] of [[-.2, -.11], [.2, -.11], [-.2, .11], [.2, .11]]) b.box('#6a4a2a', [x + dx, y + .1, z + dz], [.03, .2, .03], [0, 0, 0], .003);
    b.box('#5a4028', [x - .1, y + .31, z], [.022, .2, .022], [0, 0, 0], .003); b.box('#7a5a38', [x - .1, y + .41, z], [.022, .022, .3], [0, 0, 0], .003);
    for (const dz of [-.13, .13]) { b.add(G.cyl6, '#c8b070', [x - .1, y + .33, z + dz], [.09, .012, .09], [0, 0, 0], .003); b.box('#7a5a38', [x - .1, y + .37, z + dz], [.01, .08, .01], [0, 0, 0], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; tblG.add(m); g.add(tblG); }
  const mkSack = (col, s, sd) => { const b = new GB(rng(sd)); b.add(G.ico0, col, [0, .05 * s, 0], [.07 * s, .06 * s, .1 * s], [0, .3, 0], .004); b.box('#a8946a', [0, .11 * s, 0], [.035 * s, .02 * s, .035 * s], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; return m; };
  const sBag = mkSack('#c9b890', 1.0, 1692); { const b = new GB(rng(1694)); for (let k = 0; k < 5; k++) b.add(G.cyl6, '#dfe3ea', [.1 + .035 * (k % 3), .015 * Math.floor(k / 3) + .004, -.03 + .05 * (k % 2)], [.022, .006, .022], [0, 0, 0], .001); sBag.add(new THREE.Mesh(b.build(), lam)); }
  sBag.position.set(TBL47[0] - .12, hC(TBL47[0], TBL47[1]) + .215, TBL47[1] + .02); sBag.visible = false; g.add(sBag);
  const grBag = mkSack('#d8c9a0', 1.2, 1695); grBag.position.set(TBL47[0] + .12, hC(TBL47[0], TBL47[1]) + .215, TBL47[1] - .04); grBag.visible = false; g.add(grBag);
  const seedBagJ = mkSack('#c8b88a', 1.0, 1696), seedBagF = mkSack('#c8b88a', 1.0, 1697);
  seedBagJ.scale.setScalar(2.3); seedBagJ.position.set(0, .5, .22); seedBagJ.visible = false; joL.group.add(seedBagJ);
  seedBagF.scale.setScalar(2.3); seedBagF.position.set(0, .5, .2); seedBagF.visible = false; VQ[2].group.add(seedBagF);
  // ---- Goshen: tents, Jacob's stool (not used in Genesis 48), the bed, the lamp
  const TENTS48 = [[-4.2, 2.7, 1.0, '#cdb48c', 0, 0], [-2.3, 2.5, .8, '#c2a67a', .3, 0], [-6.0, 3.7, .8, '#d4c29c', -.2, 0], [-1.4, 3.9, .75, '#b8946a', .2, 0],
    [-5.9, 5.2, .75, '#d9c8a4', .1, 0], [-3.2, 6.1, .75, '#cdb48c', -.25, 0], [-6.9, 2.0, .7, '#c2a67a', .4, 0]];
  const tentObjs = TENTS48.map(([x, z, s, c, ry, ap], i) => { const m = tentMesh(rng(1250 + i), c, s); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.castShadow = true; ca.add(m); return { m, ap }; });
  for (const [cx, cz, cr] of [[-3.8, 4.2, 4.4], [3.2, 3.5, 2.6], [3.7, 5.7, 2.2]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const JS = [-3.5, 3.45];
  const stoolG = new THREE.Group(); { const b = new GB(rng(1698)), y = hC(JS[0], JS[1]); b.box('#6a4a2a', [JS[0], y + .09, JS[1]], [.14, .03, .12], [0, 0, 0], .003); for (const [dx, dz] of [[-.05, -.04], [.05, -.04], [-.05, .04], [.05, .04]]) b.box('#5a3a20', [JS[0] + dx, y + .04, JS[1] + dz], [.02, .08, .02], [0, 0, 0], .002);
    b.box('#c8452e', [JS[0], y + .11, JS[1]], [.12, .012, .1], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; stoolG.add(m); stoolG.visible = false; g.add(stoolG); }
  const BED = [-4.2, 4.15];
  const bedG = new THREE.Group(); { const b = new GB(rng(1693)), x = BED[0], z = BED[1], y = hC(x, z);
    for (const [dx, dz] of [[-.36, -.15], [.36, -.15], [-.36, .15], [.36, .15]]) b.box('#6a4a2a', [x + dx, y + .045, z + dz], [.045, .09, .045], [0, 0, 0], .003);
    b.box('#7a5a38', [x, y + .1, z], [.82, .03, .36], [0, 0, 0], .004);
    b.box('#d9cdb0', [x, y + .13, z], [.78, .04, .32], [0, 0, 0], .006);
    b.box('#7a5a38', [x - .4, y + .2, z], [.03, .2, .38], [0, 0, 0], .004); b.box('#d8aa48', [x - .4, y + .3, z], [.036, .02, .4], [0, 0, 0], .002);
    b.box('#e8dcc0', [x - .3, y + .17, z], [.14, .04, .2], [0, 0, 0], .006);
    b.box('#b8452e', [x + .17, y + .2, z], [.34, .08, .35], [0, 0, 0], .006); b.box('#d8aa48', [x + .0, y + .2, z], [.015, .082, .352], [0, 0, 0], .002);
    // a low lamp stand behind the headboard
    const LX = x - .52, LZ = z - .12; b.box('#6a4a2a', [LX, y + .09, LZ], [.025, .18, .025], [0, 0, 0], .002); b.add(G.cyl6, '#8a6a3a', [LX, y + .19, LZ], [.06, .03, .06], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; bedG.add(m); g.add(bedG); }
  const LAMP = [BED[0] - .52, hC(BED[0], BED[1]) + .26, BED[1] - .12];
  const lampGl = spriteGlow(LAMP[0], LAMP[1], LAMP[2], .5, 0xffb060, 0), lampG2 = spriteGlow(LAMP[0], LAMP[1], LAMP[2], .14, 0xfff0c0, 0); g.add(lampGl, lampG2);
  const bedL = new THREE.PointLight(0xffa860, 0, 3.2, 1.5); bedL.position.set(LAMP[0] + .05, LAMP[1] + .08, LAMP[2] + .05);
  const LAMP2 = [BED[0] + .62, hC(BED[0] + .62, BED[1] + .62) + .26, BED[1] + .62];
  { const b = new GB(rng(1699)), y = hC(LAMP2[0], LAMP2[2]); b.box('#6a4a2a', [LAMP2[0], y + .09, LAMP2[2]], [.025, .18, .025], [0, 0, 0], .002); b.add(G.cyl6, '#8a6a3a', [LAMP2[0], y + .19, LAMP2[2]], [.06, .03, .06], [0, 0, 0], .003); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; g.add(m); }
  const lamp2Gl = spriteGlow(LAMP2[0], LAMP2[1], LAMP2[2], .5, 0xffb060, 0), lamp2G2 = spriteGlow(LAMP2[0], LAMP2[1], LAMP2[2], .14, 0xfff0c0, 0); g.add(lamp2Gl, lamp2G2);
  const bedL2 = new THREE.PointLight(0xffa860, 0, 2.6, 1.6); bedL2.position.set(LAMP2[0] + .03, LAMP2[1] + .1, LAMP2[2] - .03);

  // ---- Exodus 38 (38:1-31)
  const HIDEQ = ['none'];   // the shots in which the people standing between the camera and the subject are not drawn
  const faceTo = (p, c) => headZ(c[0] - p[0], c[1] - p[1]);
  const ringAt = (c, R, th) => [c[0] + R * Math.cos(th * Math.PI / 180), c[1] + R * Math.sin(th * Math.PI / 180)];
  const PRAY = [-2.3, 2.0], MC = [-4.7, -.95], ACP = [-4.7, -.3], M2 = [-2.2, 1.55], A2 = [-2.2, 2.1];
  const inCt = t => t >= 0 && t < 60.7;
  const camHide = () => false;
  tentObjs.forEach(o => { o.dead = true; o.s = o.s || .8; });   // the tents of Goshen are not at Horeb

  const SHP = [];   // no flock in this episode

  // ---- the people: Moses, an old shepherd (he is eighty when he speaks to Pharaoh, 7:7), the Hebrews of the brick yard seen in the vision
  const MO = person(rng(5601), { pants: '#d8ccb0', top: '#8a6a4a', skin: '#b8855a', hair: '#8e8a80', beard: '#a8a49a', cloth: '#d8cba8', mantle: '#7a5a3a', sash: '#4a3a24', seed: 5601 }, .47);
  g.add(MO.group);
  const mkStaff = () => { const b = new GB(rng(5410)); b.box('#6b4a2c', [0, .52, 0], [.035, 1.05, .035], [0, 0, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.position.set(.3, 0, .1); return m; };
  const stM = mkStaff(); MO.group.add(stM);
  const TOPS = ['#8a6a4a', '#6a7a5a', '#a07850', '#7a6a8a', '#8a5a4a', '#5a7a8a', '#9a8a5a', '#7a5a3a', '#a8564a', '#4a7a8a', '#8a6a9a', '#b8944a'], SK = ['#c58c60', '#b98a62', '#a8714a', '#c58c60', '#9a6a44'];
  const mkHeb = (sd, i, w) => person(rng(sd), { pants: w ? '#e8dcc0' : (i % 2 ? '#d8ccb0' : '#e0d4b8'), top: TOPS[i % TOPS.length], skin: SK[(i + 2) % SK.length], hair: '#241610', long: w, beard: !w && i % 3 === 0 ? '#2a1a10' : null, cloth: (w || i % 5 === 0) ? ['#efe6d0', '#d8c9a8', '#e8dcc0'][i % 3] : undefined, sash: '#6a4a2a', seed: sd }, w ? .4 : .41 + .015 * (i % 3));
  const HB = []; for (let i = 0; i < 14; i++) HB.push(mkHeb(5200 + i, i, i >= 11));
  g.add(...HB.map(o => o.group));
  const mkLoad = sd => { const b = new GB(rng(sd)); b.box('#c4925f', [0, 0, 0], [.3, .1, .2], [0, 0, 0], .01); b.box('#b8854f', [0, .09, 0], [.27, .08, .18], [0, .1, 0], .01); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(0, .9, .4); m.visible = false; return m; };

  // ---- the brick yard (the work of the Hebrews in Egypt, Exodus 1:11-14, 5:7-19): rows of bricks, the unfinished wall, the mud pit; the straw is a separate prop
  const yardM = {}; const PIT = [7.1, 3.3], RW1 = [6.2, 2.0], WLL = [5.1, 3.7];
  { const b = new GB(rng(5401)), rr = rng(5402), py = hC(PIT[0], PIT[1]);
    b.box('#4a3420', [PIT[0], py + .012, PIT[1]], [.8, .024, .55], [0, .2, 0], .004); b.box('#6a4a2c', [PIT[0], py + .026, PIT[1]], [.62, .012, .4], [0, .2, 0], .003);
    for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; b.box('#9a8a6a', [PIT[0] + .46 * Math.cos(a), py + .02, PIT[1] + .32 * Math.sin(a)], [.1, .04, .08], [0, a, 0], .006); }
    for (let r = 0; r < 5; r++) for (let k = 0; k < 11; k++) { const x = RW1[0] - .7 + k * .125, z = RW1[1] - .22 + r * .11, y = hC(x, z); b.box('#c9a074', [x, y + .018, z], [.1, .036, .06], [0, (rr() - .5) * .08, 0], .003); }
    for (const [x, z, n] of [[7.9, 2.0, 4], [7.9, 2.35, 3], [7.7, 1.55, 3], [5.5, 1.3, 4], [5.5, 1.65, 3]]) { const y = hC(x, z); for (let l = 0; l < n; l++) for (let k = 0; k < 3; k++) b.box(l % 2 ? '#c8985f' : '#c09058', [x + (l % 2) * .02 + (k - 1) * .105, y + .02 + l * .04, z], [.1, .036, .06], [0, 0, 0], .004); }
    for (let c = 0; c < 7; c++) { const n = 17 - 2 * c; for (let k = 0; k < n; k++) { const x = WLL[0] - .1 + k * .152 + (c % 2) * .07, z = WLL[1] + (rr() - .5) * .01, y = hC(x, z); b.box(['#c9a074', '#c09058', '#d0a87a'][(k + c) % 3], [x, y + .02 + c * .042, z], [.15, .04, .12], [0, 0, 0], .004); } }
    for (const x of [5.0, 5.9, 6.8]) { const y = hC(x, WLL[1] - .22); b.box('#8a6a3a', [x, y + .2, WLL[1] - .22], [.03, .4, .03], [0, 0, 0], .003); } b.box('#7a5a38', [5.9, hC(5.9, WLL[1] - .22) + .3, WLL[1] - .22], [1.9, .025, .03], [0, 0, 0], .003); b.box('#7a5a38', [5.9, hC(5.9, WLL[1] - .22) + .18, WLL[1] - .22], [1.9, .025, .03], [0, 0, 0], .003);
    for (const [x, z] of [[6.5, 3.75], [7.55, 2.85]]) { const y = hC(x, z); b.add(G.cyl6, '#b8825a', [x, y + .06, z], [.06, .12, .06], [0, 0, 0], .004); }
    yardM.m = meshOf(b); ca.add(yardM.m); }
  const YARD = t => false;
  const cyc = (t0, t1, pts, v, wait) => { const r = route(t0, pts[0]), carry = []; let i = 0; while (r.keys[r.keys.length - 1][0] < t1 && i < 60) { i++; const a = r.keys[r.keys.length - 1][0]; const q = pts[i % pts.length]; r.go(v, q); if (i % pts.length === 1) carry.push([a, r.keys[r.keys.length - 1][0]]); r.wait(r.keys[r.keys.length - 1][0] + wait); } return { keys: r.keys, carry }; };

  // ---- the staffs and the snakes (7:9-12): a world-size staff is a thin box with a knob; a snake is a chain of 16 boxes whose last one is the head
  const _hv = new THREE.Vector3(), _hv2 = new THREE.Vector3(), _hq = new THREE.Quaternion(), _hq2 = new THREE.Quaternion(), UPV = new THREE.Vector3(0, 1, 0), dirV = new THREE.Vector3();
  const handW = (f, i, dy = -.43) => { g.updateMatrixWorld(true); _hv.set(0, dy, 0); f.arms[i].localToWorld(_hv); return g.worldToLocal(_hv).clone(); };
  const mkStaffW = () => { const b = new GB(rng(5411)); b.box('#6b4a2c', [0, 0, 0], [.02, .5, .02], [0, 0, 0], .003); b.add(G.ico0, '#5a3a20', [0, .25, 0], [.028, .028, .028], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const held = (m, hd, d) => { dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * .12, hd.y + dirV.y * .12, hd.z + dirV.z * .12); m.visible = true; };
  const SNSEG = 16;
  const mkSnake = (sd, c1, c2, ch, ce) => { const grp = new THREE.Group(), ms = []; g.add(grp);
    const ba = new GB(rng(sd)), bb = new GB(rng(sd + 1)), bh = new GB(rng(sd + 2));
    ba.box(c1, [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bb.box(c2, [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bh.box(ch, [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bh.add(G.ico0, ce, [.35, .35, .3], [.2, .2, .2], [0, 0, 0], .001); bh.add(G.ico0, ce, [-.35, .35, .3], [.2, .2, .2], [0, 0, 0], .001);
    const ga = ba.build(), gb2 = bb.build(), gh = bh.build();
    for (let k = 0; k < SNSEG; k++) { const m = new THREE.Mesh(k === SNSEG - 1 ? gh : (k % 2 ? gb2 : ga), lam); m.castShadow = true; grp.add(m); ms.push(m); }
    grp.visible = false; return { grp, ms }; };
  const snakePts = (t, T, H, amp, rise, ph) => { const P = [], dx = H[0] - T[0], dz = H[1] - T[1], Ln = Math.hypot(dx, dz) || .001, px = -dz / Ln, pz = dx / Ln;
    for (let k = 0; k <= SNSEG; k++) { const u = k / SNSEG, env = Math.sin(Math.PI * Math.min(1, u * 1.15)) ** .7, w = amp * env * Math.sin(u * 15 - t * 9.5 + ph), x = T[0] + dx * u + px * w, z = T[1] + dz * u + pz * w;
      P.push(new THREE.Vector3(x, hC(x, z) + .014 + rise * .16 * Math.pow(u, 2.4), z)); }
    return P; };
  const setSnake = (S, P, th = 1) => { for (let k = 0; k < SNSEG; k++) { const a = P[k], b = P[k + 1], m = S.ms[k], w = (k === SNSEG - 1 ? .05 : .024 + .012 * Math.sin(Math.PI * (k + .5) / SNSEG)) * th;
    m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(_hv2.copy(b)); m.scale.set(w, w * .85, Math.max(.01, a.distanceTo(b) * 1.18)); } };
  const layOf = (T, H) => { const dx = H[0] - T[0], dz = H[1] - T[1], Ln = Math.hypot(dx, dz); return { c: [T[0] + dx / Ln * .25, T[1] + dz / Ln * .25], d: [dx / Ln, dz / Ln] }; };
  const lay = (m, t, t0, t1, hd, Ly) => { const kk = smooth(t0, t1, t), x = lerp(hd.x, Ly.c[0], kk), z = lerp(hd.z, Ly.c[1], kk), y = lerp(hd.y + .1, hC(Ly.c[0], Ly.c[1]) + .016, kk) + .16 * Math.sin(Math.PI * kk);
    _hq2.setFromUnitVectors(UPV, dirV.set(Ly.d[0], 0, Ly.d[1])); m.quaternion.set(0, 0, 0, 1).slerp(_hq2, kk); m.position.set(x, y, z); m.visible = true; };

  // ---- the places (Exodus 19)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)

  // ---- the land is still the land the locusts left bare (10:15): the green of the ground and of the trees is turned to bare earth once, at the start (the same colours as the end of Episode 60)
  const eatW = (x, xf) => smooth(xf - .7, xf + 1.1, x);
  const gM = ca.children[0], gA = gM.geometry.attributes.color, gP = gM.geometry.attributes.position, gC0 = Float32Array.from(gA.array), gWt = new Float32Array(gA.count);
  for (let i = 0; i < gA.count; i++) gWt[i] = gP.getY(i) > .17 ? clamp((gC0[3 * i + 1] / (gC0[3 * i] + 1e-3) - 1.05) / .13) : 0;
  { const a = gA.array; for (let i = 0; i < gA.count; i++) { const k = gWt[i] * eatW(gP.getX(i), -30); a[3 * i] = gC0[3 * i] * (1 + .3 * k); a[3 * i + 1] = gC0[3 * i + 1] * (1 - .5 * k); a[3 * i + 2] = gC0[3 * i + 2] * (1 - .42 * k); } gA.needsUpdate = true; }
  for (const o of occ) { const a = o.m.geometry.attributes.color, c0 = Float32Array.from(a.array), arr = a.array; for (let i = 0; i < a.count; i++) { const w = clamp((c0[3 * i + 1] / (c0[3 * i] + 1e-3) - 1.04) / .1); arr[3 * i] = c0[3 * i] * (1 + .25 * w); arr[3 * i + 1] = c0[3 * i + 1] * (1 - .48 * w); arr[3 * i + 2] = c0[3 * i + 2] * (1 - .15 * w); } a.needsUpdate = true; }
  // ---- two torches at the portico of the great house (cinematic interpretation), lit at night
  const HT = [[-5.85, -1.95], [-5.85, -.05]];
  { const b = new GB(rng(6101)); for (const [x, z] of HT) { b.box('#5a3a22', [x, hC(x, z) + .3, z], [.03, .6, .03], [0, 0, 0], .01); b.box('#3a2a1c', [x, hC(x, z) + .62, z], [.09, .05, .09], [0, 0, 0], .01); } ca.add(meshOf(b)); }
  const htG = HT.map(([x, z]) => { const s = spriteGlow(x, hC(x, z) + .72, z, .34, 0xffa850, 0), s2 = spriteGlow(x, hC(x, z) + .7, z, .13, 0xfff0c0, 0); g.add(s, s2); return [s, s2]; });
  const hallL = HT.map(([x, z]) => { const l = new THREE.PointLight(0xffa050, 0, 4.4, 1.5); l.position.set(x + .12, hC(x, z) + .85, z); return l; });
  // ---- Goshen: five small houses of mud brick on a lane (cinematic interpretation). The north row has its doors to the south, the south row has its doors to the north; the lane lies between them.
  const HS = [
    { p: [-4.4, 3.0], w: 2.0, d: 1.3, h: .78, side: 'S', wc: '#c0a070' },        // the house of the family of the table (the hero house)
    { p: [-6.5, 3.05], w: 1.5, d: 1.1, h: .7, side: 'S', wc: '#b89868' },
    { p: [-2.4, 3.15], w: 1.4, d: 1.1, h: .68, side: 'S', wc: '#c4a678' },
    { p: [-5.5, 5.6], w: 1.5, d: 1.1, h: .7, side: 'N', wc: '#b49464' },
    { p: [-3.3, 5.7], w: 1.5, d: 1.1, h: .72, side: 'N', wc: '#bc9c6c' }];
  const DW = .4, DH = .6, TW = .09;
  const markMat = new THREE.MeshLambertMaterial({ color: 0x9a2218, emissive: 0x3a0c08 });
  const HOUSES = HS.map((o, k) => {
    const [hx, hz] = o.p, y0 = hC(hx, hz), W = o.w, D = o.d, H = o.h, rn = rng(6200 + k), sg = o.side === 'N' ? -1 : 1;
    const grp = new THREE.Group(); grp.position.set(hx, y0, hz); grp.rotation.y = o.side === 'N' ? Math.PI : 0; ca.add(grp);
    const bs = new GB(rn);
    bs.box(o.wc, [0, (H - .12) / 2, -D / 2 + TW / 2], [W, H + .12, TW], [0, 0, 0], .012);
    bs.box(o.wc, [-W / 2 + TW / 2, (H - .12) / 2, 0], [TW, H + .12, D], [0, 0, 0], .012);
    bs.box(o.wc, [W / 2 - TW / 2, (H - .12) / 2, 0], [TW, H + .12, D], [0, 0, 0], .012);
    bs.box('#8a6a44', [0, -.04, 0], [W - .02, .05, D - .02], [0, 0, 0], .008);
    bs.box('#a8845a', [0, .03, -D / 2 - .01], [W + .02, .07, .03], [0, 0, 0], .004);
    grp.add(meshOf(bs));
    const bf = new GB(rn), fw = (W - DW) / 2;
    bf.box(o.wc, [-(DW / 2 + fw / 2), (H - .12) / 2, D / 2 - TW / 2], [fw, H + .12, TW], [0, 0, 0], .012);
    bf.box(o.wc, [(DW / 2 + fw / 2), (H - .12) / 2, D / 2 - TW / 2], [fw, H + .12, TW], [0, 0, 0], .012);
    bf.box(o.wc, [0, (DH + H) / 2, D / 2 - TW / 2], [DW, H - DH, TW], [0, 0, 0], .012);
    for (const q of [-1, 1]) bf.box('#5a3a22', [q * (DW / 2 - .02), DH / 2, D / 2 - TW / 2 + .004], [.05, DH, TW + .016], [0, 0, 0], .004);
    bf.box('#5a3a22', [0, DH + .03, D / 2 - TW / 2 + .004], [DW + .08, .06, TW + .016], [0, 0, 0], .004);
    bf.box('#a8946a', [0, -.02, D / 2 + .1], [DW + .16, .04, .2], [0, 0, 0], .006);
    bf.box('#a8845a', [0, .03, D / 2 + .005], [W + .02, .07, .03], [0, 0, 0], .004);
    const front = meshOf(bf); grp.add(front);
    const br = new GB(rn);
    br.box('#a07e54', [0, H + .04, 0], [W + .16, .09, D + .16], [0, 0, 0], .014);
    br.box('#b08a5c', [0, H + .1, D / 2 + .06], [W + .16, .05, .04], [0, 0, 0], .004); br.box('#b08a5c', [0, H + .1, -D / 2 - .06], [W + .16, .05, .04], [0, 0, 0], .004);
    br.box('#b08a5c', [W / 2 + .06, H + .1, 0], [.04, .05, D + .16], [0, 0, 0], .004); br.box('#b08a5c', [-W / 2 - .06, H + .1, 0], [.04, .05, D + .16], [0, 0, 0], .004);
    for (let q = 0; q < 5; q++) br.add(G.cyl6, '#5a3a22', [-W / 2 + .15 + q * (W - .3) / 4, H - .035, D / 2 + .04], [.022, .12, .022], [Math.PI / 2, 0, 0], .002);
    const roof = meshOf(br); grp.add(roof);
    const door = new THREE.Group(); door.position.set(-DW / 2 + .03, 0, D / 2 - TW / 2); grp.add(door);
    { const bd = new GB(rn); bd.box('#6a4a2c', [(DW - .06) / 2, DH / 2 - .01, 0], [DW - .06, DH - .03, .03], [0, 0, 0], .006); bd.box('#4a3220', [(DW - .06) / 2, DH * .3, .02], [DW - .06, .03, .012], [0, 0, 0], .002); bd.box('#4a3220', [(DW - .06) / 2, DH * .72, .02], [DW - .06, .03, .012], [0, 0, 0], .002); door.add(meshOf(bd)); }
    const mkPost = () => { const gm = new THREE.BoxGeometry(.06, DH - .06, .014); gm.translate(0, -(DH - .06) / 2, 0); return new THREE.Mesh(gm, markMat); };
    const mL = mkPost(), mR = mkPost(), mT = new THREE.Mesh(new THREE.BoxGeometry(DW + .1, .065, .014), markMat);
    mL.position.set(-(DW / 2 - .02), DH - .02, D / 2 + .02); mR.position.set(DW / 2 - .02, DH - .02, D / 2 + .02); mT.position.set(0, DH + .03, D / 2 + .02);
    grp.add(mL, mR, mT);
    const dgl = spriteGlow(hx, y0 + .28, hz + sg * (D / 2 + .1), k === 0 ? .8 : .6, 0xffa850, 0); g.add(dgl);
    return { grp, front, roof, door, mL, mR, mT, dgl, k, sg };
  });
  // ---- the hero house: the table, the meal, the lamp, the staffs and the bundles by the wall (12:8-11)
  const HHX = HS[0].p[0], HHZ = HS[0].p[1], HHY = hC(HHX, HHZ);
  const mealG = new THREE.Group(), roastG = new THREE.Group(), packG = new THREE.Group();
  { const b = new GB(rng(6240)), ty = HHY + .2;
    for (const [dx, dz] of [[-.32, -.12], [.32, -.12], [-.32, .12], [.32, .12]]) b.box('#5a3a22', [HHX + dx, HHY + .1, HHZ + dz], [.035, .2, .035], [0, 0, 0], .003);
    b.box('#7a5a38', [HHX, ty + .015, HHZ], [.8, .03, .36], [0, 0, 0], .004);
    b.box('#c8452e', [HHX + .02, ty + .033, HHZ + .02], [.5, .006, .2], [0, 0, 0], .002);
    for (let q = 0; q < 3; q++) b.add(G.cyl6, '#e6d2a0', [HHX - .24, ty + .045 + q * .014, HHZ + .06], [.075, .01, .075], [0, q, 0], .004);
    b.add(G.cyl6, '#e0cc9c', [HHX + .26, ty + .045, HHZ + .02], [.07, .01, .07], [0, 1, 0], .004);
    b.add(G.cyl6, '#8a6a3a', [HHX + .02, ty + .042, HHZ + .09], [.085, .012, .085], [0, 0, 0], .003);
    for (let q = 0; q < 7; q++) b.add(G.ico0, ['#5f7f3a', '#6a8a42', '#527232'][q % 3], [HHX + .02 + Math.cos(q * 1.1) * .035, ty + .06 + (q % 2) * .01, HHZ + .09 + Math.sin(q * 1.1) * .03], [.026, .016, .02], [0, q, 0], .003);
    for (const [dx, dz] of [[-.05, -.12], [.1, -.13], [.24, -.1]]) { b.add(G.cylT, '#a8683c', [HHX + dx, ty + .03, HHZ + dz], [.03, .045, .03], [0, 0, 0], .003); }
    b.add(G.cylT, '#8a5a34', [HHX - .1, ty + .03, HHZ - .1], [.026, .04, .026], [0, 0, 0], .003);
    b.add(G.cyl6, '#8a6a3a', [HHX - .02, ty + .045, HHZ - .08], [.05, .02, .05], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; mealG.add(m); mealG.visible = false; g.add(mealG); }
  { const b = new GB(rng(6241)), ty = HHY + .2 + .03;
    b.add(G.cyl6, '#8a6a3a', [HHX + .12, ty + .012, HHZ + .02], [.2, .012, .1], [0, 0, 0], .004);
    b.add(G.ico1, '#a85a28', [HHX + .12, ty + .055, HHZ + .02], [.15, .05, .065], [0, 0, 0], .01);
    b.add(G.ico0, '#bd6c34', [HHX + .09, ty + .085, HHZ + .02], [.09, .03, .05], [0, .2, 0], .008);
    for (const [dx, dz] of [[-.05, -.05], [-.05, .05], [.2, -.05], [.2, .05]]) b.add(G.cyl6, '#c8a070', [HHX + .1 + dx, ty + .085, HHZ + .02 + dz], [.011, .06, .011], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; roastG.add(m); roastG.visible = false; g.add(roastG); }
  { const b = new GB(rng(6242)), wx = HHX - HS[0].w / 2 + TW + .04;
    for (const [dz, tl] of [[-.5, .08], [-.38, -.05], [.4, .1], [.5, -.06]]) { b.box('#6b4a2c', [wx + .04 * Math.sign(tl), HHY + .26, HHZ + dz], [.02, .56, .02], [tl * 1.6, 0, tl * 2.4], .003); b.add(G.ico0, '#5a3a20', [wx + .1 * Math.sign(tl), HHY + .5, HHZ + dz], [.03, .03, .03], [0, 0, 0], .002); }
    for (const [dz, sx] of [[-.1, 1], [.15, .8], [-.3, .7]]) { b.box('#c4925f', [wx + .09, HHY + .05, HHZ + dz], [.16 * sx, .1, .12 * sx], [0, .2, 0], .008); b.box('#b8854f', [wx + .09, HHY + .125, HHZ + dz], [.14 * sx, .06, .1 * sx], [0, .3, 0], .008); b.box('#8a6a3a', [wx + .09, HHY + .165, HHZ + dz], [.03, .02, .1 * sx], [0, 0, 0], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; packG.add(m); packG.visible = false; g.add(packG); }
  const LAMPP = [HHX - .02, HHY + .2 + .03 + .09, HHZ - .08];
  const lampS = spriteGlow(LAMPP[0], LAMPP[1], LAMPP[2], .5, 0xffb060, 0), lampS2 = spriteGlow(LAMPP[0], LAMPP[1], LAMPP[2], .14, 0xfff0c0, 0); g.add(lampS, lampS2);
  const homeL = new THREE.PointLight(0xffa860, 0, 3.4, 1.4); homeL.position.set(HHX, HHY + .5, HHZ - .02);
  const laneL = new THREE.PointLight(0xffa860, 0, 4.2, 1.5); laneL.position.set(HHX + .1, HHY + .6, HHZ + 1.35);
  // ---- jars and a basket here and there on the lane, and the basin of blood at the door of the hero house (12:7)
  { const b = new GB(rng(6250)); for (const [x, z, sc] of [[-5.9, 3.78, 1], [-6.9, 3.85, .9], [-2.9, 3.8, 1], [-1.9, 3.85, .8], [-6.2, 4.95, 1], [-4.75, 4.92, .9], [-2.75, 5.0, 1], [-1.95, 5.1, .8]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
    ca.add(meshOf(b)); }
  const BAS = [-4.12, 3.93];
  const basinG = new THREE.Group(); { const b = new GB(rng(6251)), y = hC(BAS[0], BAS[1]);
    b.add(G.cylT, '#a8683c', [BAS[0], y, BAS[1]], [.1, .08, .1], [0, 0, 0], .006);
    b.add(G.cyl6, '#8a1a14', [BAS[0], y + .075, BAS[1]], [.085, .006, .085], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; basinG.add(m); basinG.visible = false; g.add(basinG); }
  // ---- the hyssop (12:22): a green bunch on a short stick, held in the father's hand
  const mkHyssop = () => { const b = new GB(rng(6252)); b.box('#7a5a38', [0, 0, 0], [.012, .2, .012], [0, 0, 0], .002); for (let q = 0; q < 7; q++) b.add(G.ico0, ['#5f7f3a', '#6a8a42', '#7a9a4c'][q % 3], [Math.cos(q * 1.3) * .025, .1 + (q % 3) * .018, Math.sin(q * 1.3) * .025], [.03, .035, .03], [0, q, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const hyss = mkHyssop();
  // ---- a bundle for the road, carried on the back (12:34, 12:39): the same box for everyone, a different colour
  const mkBundle = sd => { const rb = rng(sd), b = new GB(rb), c = ['#c4925f', '#b8854f', '#a8785a', '#c8a070', '#b09070'][Math.floor(rb() * 5)];
    b.box(c, [0, 0, 0], [.42, .34, .24], [0, 0, 0], .012); b.box('#8a6a3a', [0, .01, 0], [.44, .04, .26], [0, 0, 0], .004); b.box('#d8c9a0', [0, .17, 0], [.2, .05, .2], [0, .3, 0], .006);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(0, .78, -.2); m.visible = false; return m; };
  // ---- the moon (cinematic interpretation): the thin crescent of the first day of the month in the first shot, and the full moon of the night of the passover (the fourteenth day) in the night shots
  const moonM = new THREE.Mesh(new THREE.CircleGeometry(3.4, 40), new THREE.MeshBasicMaterial({ color: 0xf3efdc, toneMapped: false, transparent: true, opacity: 1, depthWrite: false })); moonM.renderOrder = 6; moonM.frustumCulled = false; moonM.visible = false; g.add(moonM);
  const moonG = spriteGlow(0, 0, 0, 34, 0xa8b8e8, 0); moonG.visible = false; g.add(moonG);
  const crTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#f6efd8'; x.beginPath(); x.arc(128, 128, 110, 0, TAU); x.fill(); x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.arc(166, 108, 100, 0, TAU); x.fill(); const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return tx; })();
  const crescM = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), new THREE.MeshBasicMaterial({ map: crTex, toneMapped: false, transparent: true, opacity: 1, depthWrite: false })); crescM.renderOrder = 6; crescM.frustumCulled = false; crescM.visible = false; g.add(crescM);
  const crescG = spriteGlow(0, 0, 0, 20, 0xffd8a8, 0); crescG.visible = false; g.add(crescG);
  const MOOND = {};
  const CRESD = { lord: 8, lamb: 13 };
  const hold = (f, i, m, d, on) => { if (on && f.group.visible) { held(m, handW(f, i), d); } else m.visible = false; };

  const CAMP = [4.0, 8.9];                                                                   // the centre of the camp (the tents of Episodes 66-68)
  const FLS = [], BOLT = [], RINGS = [];                                   // (no lightning in this episode)
  // ---- Exodus 19: Mount Sinai itself rises in the terrain (sinH); here are the camp before it, the climb and the ledge, the cloud, the fire and the lightning of the third day, the stakes of the limit, the washing place and the ram's horn (cinematic interpretation: Scripture gives none of the shapes)
  for (const [cx, cz, cr] of [[SINP[0], SINP[1], SIR + .8], [CAMP[0], CAMP[1], 4.4], [7.6, 5.9, 3.2], [WASH[0], WASH[1], 1.9], [0.2, 9.0, 1.5]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const MOSP = [4.0, 7.3];                                                                 // where Moses is in the camp before he climbs
  const sumY = hC(SINP[0], SINP[1]);                                                       // the summit
  const lordS = shaft(4.6, .26, .85, [1, .84, .5], .9, .22); lordS.visible = false; g.add(lordS);
  const lordG = spriteGlow(0, 0, 0, 2.2, 0xffd890, 0); lordG.visible = false; g.add(lordG);
  const voiceG = spriteGlow(SINP[0], sumY + 1.5, SINP[1] + .25, 6.0, 0xffe2a8, 0); voiceG.visible = false; g.add(voiceG);   // the voice of God is only light over the mountain (20:1)
  // ---- the tents of the camp (the same ten as in Episodes 66-68), jars and cold fire stones
  const TENTD = [10, 42, 76, 110, 144, 176, 206, 232, 324, 352];
  const CTE = TENTD.map((d, k) => [CAMP[0] + (2.85 + .18 * (k % 2)) * Math.cos(d * Math.PI / 180), CAMP[1] + (2.2 + .1 * (k % 3)) * Math.sin(d * Math.PI / 180), d]);
  const CMT = CTE.map(([x, z, d], i) => { const m = tentMesh(rng(6720 + i), ['#cdb48c', '#c2a67a', '#d4c29c', '#b8946a', '#d9c8a4', '#c2a67a', '#cdb48c', '#b8946a', '#d4c29c', '#c2a67a'][i], .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = d * Math.PI / 180 + 1.57; m.castShadow = true; ca.add(m); return m; });
  const LAN = CTE.map(([x, z]) => { const ex = x + (CAMP[0] - x) * .16, ez = z + (CAMP[1] - z) * .16, y = hC(ex, ez), sp = spriteGlow(ex, y + .2, ez, .55, 0xffc070, 0); sp.visible = false; g.add(sp);
    const b = new THREE.Mesh(new THREE.BoxGeometry(.05, .08, .05), new THREE.MeshLambertMaterial({ color: 0x5a4430, emissive: 0x6a3c10 })); b.position.set(ex, y + .05, ez); g.add(b); return { sp, b }; });   // a small lamp at each tent
  { const b = new GB(rng(6740)); for (const [x, z, sc] of [[1.4, 8.1, 1], [1.7, 10.1, .9], [6.5, 10.2, 1], [6.9, 8.2, .9], [2.7, 10.6, 1], [5.4, 10.8, .9]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
    for (const [x, z] of [[2.2, 9.6], [5.9, 9.5]]) { const y = hC(x, z); for (let k = 0; k < 7; k++) { const a = k * .9; b.add(G.ico0, '#6a5e52', [x + Math.cos(a) * .14, y + .01, z + Math.sin(a) * .14], [.045, .035, .045], [k, a, 0], .03); } }
    ca.add(meshOf(b)); }
  // ---- the ledge of the climb (19:3): a flat shelf of stone high on the south-west flank, where Moses stands before God; and the pale track that leads up to it
  const LEDY = hC(LEDP[0], LEDP[1]);
  { const b = new GB(rng(6850));
    b.add(G.cyl6, '#a89a82', [LEDP[0], LEDY + .01, LEDP[1]], [.34, .035, .3], [0, .4, 0], .01); b.add(G.cyl6, '#b8aa92', [LEDP[0] + .05, LEDY + .04, LEDP[1] - .02], [.24, .03, .21], [0, .9, 0], .01);
    for (const [dx, dz, r] of [[-.42, .1, .13], [-.3, -.28, .11], [.4, -.18, .12], [.34, .3, .1], [-.05, -.44, .14]]) { const x = LEDP[0] + dx, z = LEDP[1] + dz; b.add(G.ico0, '#9a8c76', [x, hC(x, z) + .02, z], [r, r * .8, r * .9], [dx * 4, dz * 5, 0], .02); }
    ca.add(meshOf(b)); }
  // ---- the ring of stakes that sets the limit around the mountain (19:12): a post every few steps and a rope between them, set from the middle outwards
  const STK = [], ROP = [], NST = 23;
  { const stMat = new THREE.MeshLambertMaterial({ color: 0x7a5632 }), ropMat = new THREE.MeshLambertMaterial({ color: 0xd8c9a0 }), cap = new THREE.MeshLambertMaterial({ color: 0xc8b078 }), P = [];
    for (let i = 0; i < NST; i++) { const a = (18 + i * (144 / (NST - 1))) * Math.PI / 180, x = SINP[0] + .94 * SIR * Math.cos(a) / .9, z = SINP[1] + .94 * SIR * Math.sin(a), y = hC(x, z); P.push([x, y, z]);
      const gr = new THREE.Group(), s = new THREE.Mesh(new THREE.BoxGeometry(.03, .3, .03), stMat); s.position.y = .15; const c2 = new THREE.Mesh(new THREE.BoxGeometry(.045, .03, .045), cap); c2.position.y = .31; gr.add(s, c2); gr.position.set(x, y, z); gr.rotation.y = i * 1.3; gr.visible = false; gr.traverse(o => { o.castShadow = true; }); g.add(gr); STK.push(gr); }
    for (let i = 0; i < NST - 1; i++) { const a = P[i], b2 = P[i + 1], dx = b2[0] - a[0], dz = b2[2] - a[2], L = Math.hypot(dx, dz), m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), ropMat); m.scale.set(L, .012, .012); m.position.set((a[0] + b2[0]) / 2, (a[1] + b2[1]) / 2 + .22, (a[2] + b2[2]) / 2); m.rotation.y = -Math.atan2(dz, dx); m.rotation.z = Math.atan2(b2[1] - a[1], L) * .0; m.visible = false; g.add(m); ROP.push(m); } }
  // ---- the washing place (19:10, 19:14): a shallow pool at the east end of the camp, stones round it and a line of clothes hung to dry
  const poolM = new THREE.Mesh(new THREE.CircleGeometry(.66, 28), new THREE.MeshLambertMaterial({ color: 0x6a98b8, emissive: 0x1c3446, transparent: true, opacity: .92 })); poolM.rotation.x = -Math.PI / 2; poolM.position.set(WASH[0], .31, WASH[1]); poolM.receiveShadow = true; g.add(poolM);
  { const b = new GB(rng(7200)); for (let k = 0; k < 11; k++) { const a = k * .57 + .3, rr = .7 + .05 * Math.sin(k * 2.3), x = WASH[0] + Math.cos(a) * rr, z = WASH[1] + Math.sin(a) * rr; b.add(G.ico0, ['#9a8e7c', '#a99c86', '#85796a'][k % 3], [x, hC(x, z) + .012, z], [.07 + .03 * (k % 3), .05, .07 + .02 * (k % 2)], [k, k * 1.7, 0], .02); }
    const L0 = [WASH[0] - 1.05, WASH[1] - 1.1], L1 = [WASH[0] + 1.05, WASH[1] - 1.3];
    const dx = L1[0] - L0[0], dz = L1[1] - L0[1], LL = Math.hypot(dx, dz), ya = hC(L0[0], L0[1]) + .4, yb = hC(L1[0], L1[1]) + .4;
    for (const [dx2, dz2, c] of [[.95, .55, '#efe6d0'], [-.9, .6, '#a8564a'], [1.1, -.3, '#d8c9a8'], [-1.05, -.2, '#4a7a8a']]) { const x = WASH[0] + dx2, z = WASH[1] + dz2; b.box(c, [x, hC(x, z) + .02, z], [.26, .012, .2], [0, dx2 * 2, 0], .003); }
    ca.add(meshOf(b)); }
  // ---- the ram's horn (19:13, 19:16): a curved horn made of boxes along +y, held in a hand
  const hornM = (() => { const b = new GB(rng(7100)), N = 9; for (let i = 0; i < N; i++) { const u = i / (N - 1), u2 = (i + 1) / (N - 1), cx = k => .11 * Math.pow(Math.sin(k * 1.7), 2) * 1.0, cy = k => .34 * k, x = cx(u), y = cy(u), x2 = cx(u2), y2 = cy(u2), L = Math.hypot(x2 - x, y2 - y) * 1.08, w = .04 * (1 - .62 * u);
      b.box(u > .8 ? '#5a4a30' : u < .15 ? '#e8dcc0' : '#d8c8a0', [(x + x2) / 2, (y + y2) / 2, 0], [w, L, w], [0, 0, -Math.atan2(x2 - x, y2 - y)], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  // ---- the cloud, the smoke, the fire and the lightning of the mountain (19:16-19)
  const mkBl = (col, op) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshLambertMaterial({ color: col, transparent: true, opacity: op, flatShading: true, depthWrite: false })); m.visible = false; m.renderOrder = 3; m.frustumCulled = false; g.add(m); return m; };
  const CAPB = Array.from({ length: 20 }, (_, i) => { const r = rng(6900 + i); return { m: mkBl(['#8a7466', '#7a6458', '#9a8272', '#6c5a4e'][i % 4], .86), a: i * 2.4 + r(), rr: .3 + 1.25 * r(), y: -.5 + 1.8 * r(), s: .7 + .7 * r(), ph: r() * 6 }; });
  const DECK = Array.from({ length: 12 }, (_, i) => { const r = rng(6950 + i); return { m: mkBl(['#5e463c', '#6a5044', '#54423a'][i % 3], .9), a: i * 2.1 + r(), rr: 1.6 + 3.4 * r(), y: 1.5 + .9 * r(), s: 1.5 + 1.0 * r(), ph: r() * 6 }; });
  const SMK = Array.from({ length: 34 }, (_, i) => { const r = rng(7000 + i); return { m: mkBl(['#6a5448', '#5a4a42', '#7a6458', '#645048'][i % 4], .6), ph: r(), ox: (r() - .5) * 1.5, oz: (r() - .5) * 1.5, s: .5 + .6 * r(), sp: .13 + .08 * r(), a: r() * 6 }; });
  const WRAP = Array.from({ length: 26 }, (_, i) => { const r = rng(7050 + i), a = (i / 26) * TAU + .25 * r(), hh = .9 + 2.6 * r(), d = 1 - Math.pow(hh / SIH, 1 / 1.3); return { m: mkBl(['#7a6a60', '#6a5a52', '#8a7a6e'][i % 3], .5), a, hh, rad: d * SIR + .25 + .3 * r(), s: .65 + .55 * r(), ph: r() * 6 }; });
  const fireG = [[5.4, 0xff7a30, 0, .4, 0], [3.2, 0xffc070, .35, .3, .5], [2.4, 0xff9a48, -.3, -.2, 1.2], [2.8, 0xff8a40, .15, 1.1, -.4]].map(([s, c, dx, dy, dz]) => { const sp = spriteGlow(SINP[0] + dx, sumY + dy, SINP[1] + dz, s, c, 0); sp.visible = false; g.add(sp); return { sp, s, dx, dy, dz }; });
  const fireL = new THREE.PointLight(0xff8a40, 0, 10, 1.1); fireL.position.set(SINP[0], sumY + .6, SINP[1] + 1.2);
  const boltM = new THREE.MeshBasicMaterial({ color: 0xeaf0ff, toneMapped: false }), boxU = new THREE.BoxGeometry(1, 1, 1);
  const bolts = FLS.map((tf, k) => { const grp = new THREE.Group(), R = rng(5980 + k); let P = [], x0 = BOLT[k][0], z0 = BOLT[k][1]; const gx = x0 + (R() - .5) * .6, gz = z0 + (R() - .5) * .4, gy = hC(gx, gz) + .02, N = 9, yt = sumY + 1.9;
    for (let i = 0; i <= N; i++) { const u = i / N, jit = (i > 0 && i < N) ? .42 * (1 - .5 * u) : 0; P.push(new THREE.Vector3(lerp(x0, gx, u) + (R() - .5) * jit, lerp(yt, gy, u), lerp(z0, gz, u) + (R() - .5) * jit * .6)); }
    for (let i = 0; i < N; i++) { const a = P[i], b = P[i + 1], m = new THREE.Mesh(boxU, boltM); m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(b); const w = .034 * (1 - .4 * i / N); m.scale.set(w, w, a.distanceTo(b) * 1.08); grp.add(m); }
    { const a = P[4], b = new THREE.Vector3(a.x + (R() - .5) * 1.0, a.y - 1.0, a.z + (R() - .5) * .5), m = new THREE.Mesh(boxU, boltM); m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(b); m.scale.set(.02, .02, a.distanceTo(b)); grp.add(m); }
    const gl = spriteGlow(gx, gy + .12, gz, 1.0, 0xcfe0ff, .9); grp.add(gl); grp.visible = false; g.add(grp); return { grp, tf }; });
  // ---- the horn of the third day shakes the camp: rings of shock that spread over the foot of the mountain
  const SHR = RINGS.map(() => [ringMesh(1, .12, 0xffe6b8, 0), ringMesh(1, .07, 0xffe6b8, 0)]); SHR.forEach(r => r.forEach(m => { m.visible = false; g.add(m); }));
  // ---- stones that break loose from the mountain and roll down its face while it shakes (19:18)
  const FALL = Array.from({ length: 0 }, (_, i) => { const r = rng(7300 + i), a = (35 + 110 * r()) * Math.PI / 180, b = new GB(rng(7320 + i)); b.add(G.ico0, ['#8a7a68', '#9a8a76', '#6e6258'][i % 3], [0, 0, 0], [1, .8, .9], [i, i * 2, 0], .1); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return { m, a, t0: 47.8 + i * .62 + .2 * r(), s: .05 + .06 * r(), r0: 1.3 + 1.2 * r() }; });

  const D88 = {"ST": {"ANV": [5.25, 8.3], "ALT": [4.0, 8.6], "TNT": [2.4, 9.0], "BAS": [3.25, 9.5], "OHB": [4.75, 9.05], "CRT": [5.25, 9.6], "ACC": [4.4, 10.0], "HG": [3.1, 10.35], "HBZ": [3.4, 8.6]}, "AW": 0.26, "AHT": 0.15, "CHX": 0.26, "CHZ": 0.15, "CCH": 0.2, "CHH": 0.15, "T": {"wall": 1.62, "ledge": 3.1, "plate": 4.49, "rim": 5.3, "horn": 6.31, "hornall": 7.91, "bowl": 10.0, "stand": 11.07, "mirror": 12.68, "release": 13.0, "meeting": 16.19, "col": 18.77, "hang": 20.34, "cols": 21.64, "base": 22.45, "band": 23.8, "hook": 24.2, "scroll": 25.7, "command": 27.86, "ith": 29.17, "bez": 32.6, "oho": 38.26, "eng": 41.33, "emb": 42.23, "gold": 44.08, "silver": 47.27, "coin": 49.6, "bronze": 53.37, "melt": 55.3, "altar": 56.27, "peg": 57.24, "bases": 58.09, "light": 60.0}};
  const e8n = x => Math.max(.001, x);
  const e8mk = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; return m; };   // a free mesh (not in the scene yet)
  const e8P = (par, sd, f, cast = true) => { const m = e8mk(sd, f, cast); m.visible = false; par.add(m); return m; };                                                        // a hidden mesh in a parent
  const e8G = (par, x = 0, y = 0, z = 0) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const VW = [];                                                       // (no light over the summit)
  const KF = t => .3, KFL = t => .3, KD = t => 0;
  const e8ST = D88.ST, e8AW = D88.AW, e8AHt = D88.AHT, e8CHX = D88.CHX, e8CHZ = D88.CHZ, e8CCH = D88.CCH, e8CHH = D88.CHH, e8T = D88.T;
  const e8Y = k => hC(e8ST[k][0], e8ST[k][1]);
  const e8WOOD = ['#8a6a3a', '#7e5e30', '#94743e'], e8GD = '#e2b444', e8GH = '#f0c850', e8GM = '#d9a62e', e8GB = '#e8bc4c', e8STONE = '#8a857a', e8CLAY = '#a8683c', e8BR = '#b8743a', e8BRH = '#d98f48', e8BRL = '#f0b060', e8BRD = '#8a5428', e8SV = '#dfe3ea', e8SVD = '#b8bec8', e8LIN = '#efe6d0';
  const e8Glow = (x, y, z, s, col = '#ffe08a') => { const sp = spriteGlow(x, y, z, s, col, 0); sp.visible = false; g.add(sp); return sp; };
  const e8Set = (sp, a) => { sp.visible = a > .012; sp.material.opacity = Math.max(0, a); };
  const e8Pop = (t, t0, d = .3) => 1 + .25 * Math.sin(Math.PI * clamp((t - t0) / d));
  const e8Fl = t => .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
  // a ring of eight small bars, its axis along x (radius R, thickness th)
  const e8Ring = (b, col, R, th) => { for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; b.box(col, [0, R * Math.cos(a), R * Math.sin(a)], [th * 1.4, th, 2 * R * Math.sin(Math.PI / 8) * 1.12], [a, 0, 0], .03); } };
  // ---------------- the anvil (a stump with a flat stone) and the sheet of gold that is beaten on it: it is there from the first frame (the hook)
  const e8ANp = e8ST.ANV, e8ANY = e8Y('ANV');
  const e8Anv = e8mk(8701, b => { b.add(G.cyl6, '#6a4a2a', [0, 0, 0], [.075, .19, .075], [0, .3, 0], .03); b.box(e8STONE, [0, .205, 0], [.17, .03, .13], [0, .1, 0], .04); b.box('#756f64', [.02, .225, .01], [.05, .01, .05], [0, .5, 0], .04); });
  e8Anv.position.set(e8ANp[0], e8ANY, e8ANp[1]); g.add(e8Anv);
  const e8Sheet = e8mk(8702, b => { b.box(e8BRH, [0, 0, 0], [.13, .004, .095], [0, .1, 0], .02); b.box(e8BR, [.04, .002, .03], [.05, .003, .04], [0, .5, 0], .03); });
  e8Sheet.position.set(e8ANp[0], e8ANY + .222, e8ANp[1]); g.add(e8Sheet);
  const e8AnvGl = e8Glow(e8ANp[0], e8ANY + .24, e8ANp[1], .24, '#ffb878'), e8AnvGl2 = e8Glow(e8ANp[0], e8ANY + .24, e8ANp[1], .1, '#ffe2b8');
  // the mallet (held by the worker at the anvil; the grip is at the origin's -.12)
  const e8Mal = e8mk(8703, b => { b.box('#6a4a2a', [0, -.04, 0], [.012, .16, .012], [0, 0, 0], .01); b.box('#7a5a38', [0, .05, 0], [.05, .03, .028], [0, 0, 0], .01); }); e8Mal.visible = false; g.add(e8Mal);
  const e8Gr = (m, u) => { m.visible = u > .01; m.scale.set(1, e8n(u), 1); };
  const e8Gs = (m, u) => { m.visible = u > .01; m.scale.setScalar(e8n(u)); };
  const e8Arc = (a, b, u, h) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + h * Math.sin(Math.PI * clamp(u)), lerp(a[2], b[2], u)];
  // ---------------- the tent of meeting (38:8 is the women at its entrance; the tent is the larger dark one of goat-hair cloth with a rug at its door)
  const e8TNp = e8ST.TNT, e8TNY = e8Y('TNT'), e8TS = .68, e8DR = [e8TNp[0], e8TNY + .2, e8TNp[1] + .6];
  const e8Tent = e8G(g, e8TNp[0], e8TNY - .02, e8TNp[1]);
  e8Tent.add(tentMesh(rng(8801), '#6a5442', e8TS));
  e8Tent.add(e8mk(8802, b => { b.box('#8a4a3a', [0, .014, .8], [.5, .012, .34], [0, 0, 0], .004); b.box('#d8c9a0', [0, .02, .8], [.36, .005, .2], [0, 0, 0], .002); for (const sx of [-1, 1]) b.box('#5a3a20', [sx * .26, .08, .66], [.026, .16, .026], [0, 0, 0], .004); }, false));
  e8Tent.visible = true;
  const e8TnGl = e8Glow(e8DR[0], e8DR[1] - .03, e8DR[2], .5, '#ffd890');
  // ---------------- the altar of burnt offering (38:1-7): a hollow square of acacia wood, a ledge halfway up, plates of bronze, a rim, a horn at each corner
  const e8ALp = e8ST.ALT, e8ALY = e8Y('ALT'), e8W = e8AW, e8H = e8AHt;
  const e8Al = e8G(g, e8ALp[0], e8ALY, e8ALp[1]);
  const e8AWd = e8P(e8Al, 8810, b => { b.box(e8WOOD[0], [0, e8H / 2, 0], [e8W, e8H, e8W], [0, 0, 0], .03); for (const y of [.25, .5, .75]) for (const [x, z, sx, sz] of [[0, e8W / 2 + .001, e8W * .98, .002], [0, -e8W / 2 - .001, e8W * .98, .002], [e8W / 2 + .001, 0, .002, e8W * .98], [-e8W / 2 - .001, 0, .002, e8W * .98]]) b.box('#5a3e22', [x, e8H * y, z], [sx, .004, sz], [0, 0, 0], .005); });
  const e8ALg = e8P(e8Al, 8811, b => { for (const [x, z, sx, sz] of [[0, e8W / 2 + .01, e8W + .04, .016], [0, -e8W / 2 - .01, e8W + .04, .016], [e8W / 2 + .01, 0, .016, e8W + .04], [-e8W / 2 - .01, 0, .016, e8W + .04]]) b.box(e8WOOD[2], [x, e8H * .55, z], [sx, .016, sz], [0, 0, 0], .02); });
  const e8APl = [['S', 0, 1], ['E', 1, 0], ['W', -1, 0], ['N', 0, -1]].map(([nm, dx, dz], k) => ({ m: e8P(e8Al, 8812 + k, b => { const L = dx ? e8W + .012 : e8W + .012, e = .007; b.box(k % 2 ? e8BR : e8BRH, [dx * (e8W / 2 + e / 2), e8H * .5, dz * (e8W / 2 + e / 2)], [dx ? e : L, e8H * .98, dz ? e : L], [0, 0, 0], .015); b.box(e8BRD, [dx * (e8W / 2 + e), e8H * .55, dz * (e8W / 2 + e)], [dx ? .004 : L * .9, .006, dz ? .004 : L * .9], [0, 0, 0], .005); }), t: e8T.plate + .22 * k, dx, dz }));
  const e8ATp = e8P(e8Al, 8816, b => { b.box(e8BR, [0, e8H + .003, 0], [e8W + .008, .008, e8W + .008], [0, 0, 0], .015); b.box('#3a2a1c', [0, e8H + .008, 0], [e8W - .03, .004, e8W - .03], [0, 0, 0], .01); });
  const e8ARm = e8P(e8Al, 8817, b => { for (const [x, z, sx, sz] of [[0, e8W / 2, e8W + .012, .014], [0, -e8W / 2, e8W + .012, .014], [e8W / 2, 0, .014, e8W + .012], [-e8W / 2, 0, .014, e8W + .012]]) b.box(e8BRH, [x, e8H + .012, z], [sx, .014, sz], [0, 0, 0], .01); });
  const e8AHn = [[-1, 1], [1, 1], [1, -1], [-1, -1]].map(([sx, sz], k) => ({ m: e8P(e8Al, 8818 + k, b => b.add(G.cone5, e8BRH, [0, 0, 0], [.017, .052, .017], [sz * .12, 0, -sx * .12], .02)), x: sx * (e8W / 2 - .002), z: sz * (e8W / 2 - .002), t: [6.31, 6.95, 7.59, 7.91][k] }));
  const e8AlGl = e8Glow(e8ALp[0], e8ALY + e8H * .6, e8ALp[1], .5, '#ffb878');
  // ---------------- the basin and its stand (38:8): bronze, with water in it
  const e8BSp = e8ST.BAS, e8BSY = e8Y('BAS'), e8SH = .1;
  const e8Bs = e8G(g, e8BSp[0], e8BSY, e8BSp[1]);
  const e8BsSt = e8P(e8Bs, 8820, b => { b.add(G.cylT, e8BR, [0, 0, 0], [.056, .014, .056], [0, .2, 0], .02); b.add(G.cyl6, e8BRD, [0, .012, 0], [.03, e8SH - .02, .03], [0, 0, 0], .015); b.add(G.cyl6, e8BRH, [0, e8SH - .014, 0], [.05, .014, .05], [0, .3, 0], .01); });
  const e8BsBw = e8P(e8Bs, 8821, b => { b.add(G.cylT, e8BRH, [0, 0, 0], [.1, .042, .1], [0, 0, 0], .02); b.add(G.cyl6, e8BR, [0, .038, 0], [.108, .008, .108], [0, 0, 0], .01); });
  const e8BsWt = e8P(e8Bs, 8822, b => b.add(G.cyl6, '#7fb4c4', [0, .037, 0], [.09, .004, .09], [0, 0, 0], .01), false);
  const e8BsGl = e8Glow(e8BSp[0], e8BSY + e8SH + .05, e8BSp[1], .42, '#ffc080'), e8BsGl2 = e8Glow(e8BSp[0], e8BSY + e8SH + .045, e8BSp[1], .18, '#cfe8f0');
  // the four hand mirrors of the women who served at the entrance of the tent: held up (12.68), then they go into the basin (13.0-14.2)
  const e8WX = [2.08, 2.3, 2.52, 2.74], e8WZ = [9.93, 9.99, 9.93, 9.99];
  const e8Mir = [0, 1, 2, 3].map(k => e8mk(8830 + k, b => { b.box(e8BRD, [0, -.025, 0], [.008, .07, .006], [0, 0, 0], .005); b.add(G.cyl6, e8BR, [0, .045, 0], [.042, .005, .042], [Math.PI / 2, 0, 0], .01); b.add(G.cyl6, '#ffe6c0', [0, .045, .0035], [.035, .003, .035], [Math.PI / 2, 0, 0], .005); }, false));
  e8Mir.forEach(m => { m.visible = false; g.add(m); });
  const e8MiGl = [0, 1, 2, 3].map(k => e8Glow(e8WX[k], e8Y('TNT') + .3, e8WZ[k], .12, '#fff0d0'));
  const e8MT = [13.0, 13.15, 13.3, 13.45], e8MS = k => [e8WX[k], hC(e8WX[k], e8WZ[k]) + .26, e8WZ[k] + .08], e8MD = [e8BSp[0], e8BSY + e8SH + .06, e8BSp[1]];
  // ---------------- the court (38:9-20): columns with bronze bases, silver hooks and fillets, hangings of fine linen between them (an L: the south side and the east side, seen from inside the camp)
  const e8CTp = e8ST.CRT, e8CP = [];
  for (let i = 0; i < 9; i++) e8CP.push([e8CTp[0] - .84 + .21 * i, e8CTp[1]]); for (let j = 1; j <= 3; j++) e8CP.push([e8CTp[0] + .84, e8CTp[1] - .21 * j]);
  const e8Ct = e8G(g, 0, 0, 0);
  const e8CS = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8840 + i, b => b.add(G.cyl6, '#c4ad80', [0, .028, 0], [.0135, .25, .0135], [0, .3 * i, 0], .02)); m.position.set(x, hC(x, z), z); return m; });
  const e8CB = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8860 + i, b => { b.add(G.cylT, e8BR, [0, 0, 0], [.028, .03, .028], [0, .2, 0], .015); b.add(G.cyl6, e8BRH, [0, .026, 0], [.019, .006, .019], [0, 0, 0], .01); }); m.position.set(x, hC(x, z), z); return m; });
  const e8CF = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8880 + i, b => { b.add(G.cyl6, e8SV, [0, .245, 0], [.0195, .008, .0195], [0, 0, 0], .01); b.add(G.cyl6, e8SVD, [0, .27, 0], [.017, .01, .017], [0, 0, 0], .01); }); m.position.set(x, hC(x, z), z); return m; });
  const e8CHk = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8900 + i, b => { b.box(e8SV, [0, .292, 0], [.006, .024, .006], [0, 0, 0], .008); b.box(e8SV, [.007, .303, 0], [.016, .005, .006], [0, 0, 0], .008); }); m.position.set(x, hC(x, z), z); return m; });
  const e8CLn = e8CP.slice(0, -1).map(([x, z], i) => { const [x2, z2] = e8CP[i + 1], mx = (x + x2) / 2, mz = (z + z2) / 2, L = Math.hypot(x2 - x, z2 - z) - .03, ry = Math.atan2(-(z2 - z), x2 - x), h = .21;
    const m = e8P(e8Ct, 8920 + i, b => { for (let k = 0; k < 4; k++) b.box(['#efe6d0', '#e4d8bc', '#f4ecd8', '#e8dcc4'][(k + i) % 4], [(k - 1.5) * L / 4, -h / 2, 0], [L / 4 * 1.02, h, .006], [0, 0, 0], .008); b.box('#d8c9a0', [0, -h + .004, 0], [L, .008, .008], [0, 0, 0], .004); });
    m.position.set(mx, hC(mx, mz) + .258, mz); m.rotation.y = ry; return m; });
  const e8CGl = e8CP.map(([x, z]) => e8Glow(x, hC(x, z) + .02, z, .1, '#ffc080'));
  // ---------------- the accounts table (38:21): a scroll that rolls open, a line of writing after the other; later the bowl of the census (38:25-26)
  const e8ACp = e8ST.ACC, e8ACY = e8Y('ACC'), e8TH = .15, e8TLx = .27, e8TLz = .15;
  const e8Ac = e8G(g, e8ACp[0], e8ACY, e8ACp[1]);
  const e8AcT = e8P(e8Ac, 8960, b => { b.box(e8WOOD[1], [0, e8TH - .007, 0], [e8TLx, .014, e8TLz], [0, 0, 0], .03); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * (e8TLx / 2 - .012), (e8TH - .014) / 2, sz * (e8TLz / 2 - .012)], [.016, e8TH - .014, .016], [0, 0, 0], .03); b.box('#6a4a2a', [0, .03, 0], [e8TLx - .03, .012, .012], [0, 0, 0], .03); }); e8AcT.visible = false;
  const e8ScG = e8G(e8Ac, 0, e8TH + .002, 0);
  const e8ScSh = e8P(e8ScG, 8961, b => b.box('#ead9ae', [0, .002, 0], [.19, .003, .11], [0, .06, 0], .01), false);
  const e8ScRl = [-1, 1].map((sx, k) => e8P(e8ScG, 8962 + k, b => b.add(G.cyl6, '#d8c690', [0, .006, -.06], [.008, .12, .008], [Math.PI / 2, 0, 0], .006), false));
  const e8Ink = Array.from({ length: 8 }, (_, k) => ({ m: e8P(e8ScG, 8970 + k, b => b.box('#3a2a18', [-.01 + .01 * Math.sin(k * 2), .0045, 0], [.06 + .09 * (k % 3 === 1 ? .6 : 1) * (.5 + .5 * Math.abs(Math.sin(k * 1.7))), .0015, .0045], [0, .06, 0], .004), false), z: -.04 + .0115 * k, t: [26.3, 26.7, 27.1, 29.5, 30.0, 30.5, 31.0, 31.5][k] }));
  e8Ink.forEach(o => { o.m.position.z = o.z; });
  const e8Sty = e8mk(8980, b => { b.box('#6a4a2a', [0, -.02, 0], [.006, .07, .006], [0, 0, 0], .004); b.box('#2a1c10', [0, .018, 0], [.004, .012, .004], [0, 0, 0], .002); }, false); e8Sty.visible = false; g.add(e8Sty);
  const e8CBw = e8P(e8Ac, 8981, b => { b.add(G.cylT, '#7a5a38', [.075, e8TH, 0], [.03, .032, .03], [0, 0, 0], .015); b.add(G.cyl6, '#4a3418', [.075, e8TH + .028, 0], [.025, .004, .025], [0, 0, 0], .005); });
  const e8CCn = Array.from({ length: 9 }, (_, k) => e8P(e8Ac, 8990 + k, b => b.add(G.cyl6, e8SV, [0, 0, 0], [.012, .004, .012], [k * .7, 0, k * .5], .004), false));
  e8CCn.forEach((m, k) => m.position.set(.075 + Math.cos(k * 2.4) * .012, e8TH + .03 + .0035 * Math.floor(k / 3), Math.sin(k * 2.4) * .012));
  const e8MC = Array.from({ length: 8 }, (_, k) => { const m = e8mk(9000 + k, b => { b.add(G.cyl6, e8SV, [0, 0, 0], [.014, .0045, .014], [Math.PI / 2, 0, 0], .004); b.add(G.cyl6, e8SVD, [0, 0, .003], [.008, .002, .008], [Math.PI / 2, 0, 0], .002); }, false); m.visible = false; g.add(m); return m; });
  const e8BwGl = e8Glow(e8ACp[0] + .075, e8ACY + e8TH + .05, e8ACp[1], .24, '#e8f0ff');
  // ---------------- Oholiab's bench (38:23): a plate of bronze that is engraved, a frame in which the stitches of blue, purple and scarlet go in
  const e8OHp = e8ST.OHB, e8OHY = e8Y('OHB'), e8OH = .12;
  const e8Bn = e8G(g, e8OHp[0], e8OHY, e8OHp[1]);
  const e8BnT = e8P(e8Bn, 9010, b => { b.box(e8WOOD[1], [0, e8OH - .008, 0], [.34, .016, .15], [0, 0, 0], .03); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .15, (e8OH - .016) / 2, sz * .055], [.02, e8OH - .016, .02], [0, 0, 0], .03); b.box('#6a4a2a', [0, .028, 0], [.3, .012, .012], [0, 0, 0], .03); b.box('#b8bcc4', [.0, e8OH + .004, .062], [.05, .004, .01], [0, -.2, 0], .01); });
  const e8PtX = -.08, e8FrX = .09;
  const e8Pt = e8P(e8Bn, 9011, b => { b.box(e8BRH, [e8PtX, e8OH + .004, 0], [.14, .008, .095], [0, .08, 0], .012); b.box(e8BR, [e8PtX, e8OH + .0085, 0], [.128, .002, .083], [0, .08, 0], .008); });
  const e8Eng = Array.from({ length: 12 }, (_, k) => { const ang = k * Math.PI / 6, ring = k < 8; const px = e8PtX + (ring ? .042 * Math.cos(ang * 1.5) : (k - 10) * .034), pz = ring ? .026 * Math.sin(ang * 1.5) : -.0 + (k - 10) * .0;
    return { m: e8P(e8Bn, 9020 + k, b => b.box('#4a2a12', [px, e8OH + .0105, pz], [ring ? .026 : .05, .0016, .004], [0, ang * .9, 0], .003), false), t: 40.75 + .11 * k, x: px, z: pz }; });
  const e8EnGl = e8Glow(e8OHp[0] + e8PtX, e8OHY + e8OH + .02, e8OHp[1], .17, '#ffc890');
  const e8Fr = e8P(e8Bn, 9040, b => { b.box(e8WOOD[0], [e8FrX, e8OH + .06, 0], [.13, .008, .008], [0, 0, 0], .01); b.box(e8WOOD[0], [e8FrX, e8OH + .005, 0], [.13, .008, .008], [0, 0, 0], .01); b.box(e8WOOD[2], [e8FrX - .062, e8OH + .033, 0], [.008, .062, .008], [0, 0, 0], .01); b.box(e8WOOD[2], [e8FrX + .062, e8OH + .033, 0], [.008, .062, .008], [0, 0, 0], .01); b.box(e8LIN, [e8FrX, e8OH + .033, -.001], [.116, .052, .003], [0, 0, 0], .006);
    for (const sx of [-1, 1]) b.box('#5a3a20', [e8FrX + sx * .066, e8OH + .02, .02], [.01, .04, .01], [0, 0, -sx * .3], .01); });
  const e8StCols = ['#3a5a9a', '#6a3a8a', '#b8362e', '#3a5a9a', '#6a3a8a', '#b8362e'];
  const e8St = Array.from({ length: 16 }, (_, k) => { const a = k * .85, r = .006 + .005 * (k % 4), px = e8FrX + .026 * Math.cos(a) * (k < 8 ? 1 : .55) + (k < 8 ? 0 : .002), py = e8OH + .033 + .02 * Math.sin(a) * (k < 8 ? 1 : .6);
    return { m: e8P(e8Bn, 9050 + k, b => b.box(e8StCols[k % 6], [px, py, .002], [.014 + .004 * (k % 3), .004, .003], [0, 0, a], .003), false), t: 42.3 + .09 * k, px, py }; });
  const e8StGl = e8Glow(e8OHp[0] + e8FrX, e8OHY + e8OH + .05, e8OHp[1], .17, '#e8c8ff');
  // ---------------- the heap of gold (35:22; 38:24): rings, coins and small ornaments that the givers lay on a cloth, one after another; later the heap of bronze (38:29)
  const e8HGp = e8ST.HG, e8HGY = e8Y('HG');
  const e8Cloth = e8P(g, 9070, b => { b.box('#e8dcc0', [0, .006, 0], [.36, .012, .28], [0, .3, 0], .003); b.box('#a8564a', [0, .0125, 0], [.36, .003, .04], [0, .3, 0], .001); b.box('#4a7a8a', [0, .0126, .07], [.36, .003, .028], [0, .3, 0], .001); }, false);
  e8Cloth.position.set(e8HGp[0], e8HGY - .004, e8HGp[1]);
  const e8GP = [[-.34, -.22], [.38, -.2], [-.4, .12], [.4, .12], [-.1, -.4], [.14, -.4]];    // the places of the givers around the cloth (x, z offsets)
  const e8HeapPos = k => { const r = .095 * Math.sqrt(((k * 0.618) % 1)), a = k * 2.399; return [e8HGp[0] + r * Math.cos(a), e8HGY + .02 + (1 - r / .095) * .05 + .012 * (k % 3), e8HGp[1] + r * Math.sin(a) * .8]; };
  const e8GR = Array.from({ length: 22 }, (_, k) => { const own = k % 6, m = e8P(g, 9080 + k, b => { if (k % 4 === 3) b.add(G.cyl6, k % 8 === 3 ? e8GM : e8GH, [0, 0, 0], [.018, .006, .018], [0, 0, 0], .006); else e8Ring(b, k % 2 ? e8GD : e8GH, .02 - .002 * (k % 3), .0065); }); return { m, own, t: 44.4 + .085 * k, ph: k * 1.7 }; });
  const e8GGl = e8Glow(e8HGp[0], e8HGY + .09, e8HGp[1], .45, '#ffe08a');
  const e8BI = Array.from({ length: 16 }, (_, k) => { const m = e8P(g, 9110 + k, b => { const ty = k % 4; if (ty === 0) { b.add(G.cylT, e8BRH, [0, 0, 0], [.022, .016, .022], [0, 0, 0], .008); b.add(G.cyl6, e8BRD, [0, .014, 0], [.018, .003, .018], [0, 0, 0], .003); } else if (ty === 1) e8Ring(b, e8BRH, .02, .007); else if (ty === 2) { b.add(G.cyl6, e8BR, [0, 0, 0], [.03, .005, .03], [0, 0, 0], .008); b.add(G.cyl6, e8BRL, [0, .005, 0], [.024, .002, .024], [0, 0, 0], .004); } else { b.add(G.cylT, e8BR, [0, 0, 0], [.012, .036, .012], [0, 0, 0], .008); b.box(e8BRH, [0, .036, 0], [.026, .005, .008], [0, 0, 0], .004); } }); return { m, t: 53.45 + .1 * k, own: k % 6, ph: k * 1.3 }; });
  const e8BGl = e8Glow(e8HGp[0], e8HGY + .09, e8HGp[1], .42, '#ffa860');
  // ---------------- the bronze goes into the altar (38:30) and the pegs (38:31): the pegs drop into the ground at the foot of the hangings (57.24-)
  const e8PgP = Array.from({ length: 6 }, (_, k) => [e8CTp[0] - .72 + .29 * k, e8CTp[1] + .11 + .02 * (k % 2)]);
  const e8Pg = e8PgP.map(([x, z], k) => { const m = e8P(g, 9130 + k, b => { b.add(G.cone5, e8BR, [0, .08, 0], [.012, .08, .012], [Math.PI, 0, 0], .008); b.box(e8BRH, [0, .088, 0], [.032, .012, .012], [0, 0, 0], .006); }); m.position.set(x, hC(x, z), z); return m; });
  const e8PgGl = e8PgP.map(([x, z]) => e8Glow(x, hC(x, z) + .06, z, .14, '#ffb870'));
  // ---------------- the finale (60-62.9): the finished work in a pool of light (cinematic interpretation: a light, no figure, no face)
  const e8Pool = new THREE.Mesh(new THREE.CircleGeometry(.9, 40), new THREE.MeshBasicMaterial({ color: 0xffe2a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); e8Pool.rotation.x = -Math.PI / 2; e8Pool.position.set(3.7, hC(3.7, 9.2) + .015, 9.2); e8Pool.renderOrder = 6; e8Pool.visible = false; g.add(e8Pool);
  const e8PoolGl = e8Glow(e8ALp[0], e8ALY + .3, e8ALp[1], 1.2, '#ffe2a0');
  // ---------------- the strike of the mallet: one blow every .55 s
  const e8Hit = t => (t / .55) % 1;
  const e8Strike = t => { const p = e8Hit(t); return smooth(0, .6, p) * (1 - smooth(.62, .7, p)); };       // 0 low, 1 raised
  const e8Flash = t => { const p = e8Hit(t); return ON(p, .66, .7, .74, .9); };
  const e8HAMMER = [[0, 1.4], [3.95, 8.9], [57.2, 60.0]];                                                    // at the anvil while the altar is plated; at the pegs
  const e8Hamm = t => e8HAMMER.some(([a, b]) => t >= a && t < b);
  const e8MenT = k => 47.35 + .78 * k;                                                                     // the time at which man k puts his silver in the bowl
  const e8CourtOn = t => (t >= 18.2 && t < 38.0) || t >= 57.0;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo88 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets)
    const fl = e8Fl(t);
    // ---- the anvil: the sheet of bronze that is beaten (the hook) and the blows that go on while the altar is plated
    { const hm = e8Hamm(t) && t < 9, fa = hm ? e8Flash(t) : 0; e8Set(e8AnvGl, .8 * fa); e8Set(e8AnvGl2, .9 * fa); const gw = .08 * smooth(0, 1.4, t); e8Sheet.scale.set(1 + .004 * Math.sin(t * 3) + gw, 1, 1 + gw); }
    // ---- the altar of burnt offering: the wooden body (1.62), the ledge (3.1), the plates of bronze (4.49), the rim (5.3), the horns (6.31-7.91)
    { const wd = smooth(e8T.wall, e8T.wall + 1.1, t); e8AWd.visible = wd > .01; e8AWd.scale.set(1, e8n(wd), 1); e8AWd.position.y = -.015 * (1 - wd);
      const lg = smooth(e8T.ledge, e8T.ledge + .5, t); e8ALg.visible = lg > .01; e8ALg.scale.set(e8n(lg), 1, e8n(lg));
      e8APl.forEach(o => { const u = smooth(o.t, o.t + .5, t); o.m.visible = u > .01; o.m.scale.set(1, e8n(u), 1); });
      { const u = smooth(5.1, 5.5, t); e8ATp.visible = u > .01; e8ATp.scale.set(e8n(u), e8n(u), e8n(u)); }
      { const u = smooth(e8T.rim, e8T.rim + .4, t); e8ARm.visible = u > .01; e8ARm.scale.set(e8n(u), e8n(u), e8n(u)); }
      let hg = 0; e8AHn.forEach(o => { const u = smooth(o.t, o.t + .35, t); o.m.visible = u > .01; o.m.position.set(o.x, e8H + .014, o.z); o.m.scale.setScalar(e8n(u * e8Pop(t, o.t + .12, .3))); hg += .55 * ON(t, o.t, o.t + .12, o.t + .4, o.t + .9); });
      e8Set(e8AlGl, Math.min(1, .55 * ON(t, e8T.plate, e8T.plate + .35, 5.4, 6.1) + hg + .4 * ON(t, e8T.hornall, e8T.hornall + .25, 8.6, 9.6) + (t > 55 ? .6 * ON(t, 55.8, 56.3, 56.8, 57.6) : 0))); }
    // ---- the basin (10.19) and its stand (11.07), the four mirrors that go into it (13.0-14.2)
    { const bw = smooth(9.66, 9.95, t), st = smooth(e8T.stand, e8T.stand + .55, t); e8Bs.visible = t >= 9.5;
      e8BsBw.visible = bw > .01; e8BsBw.scale.setScalar(e8n(bw * e8Pop(t, 10.1, .35))); e8BsBw.position.y = e8SH * st;
      e8BsWt.visible = bw > .5; e8BsWt.position.y = e8SH * st; e8BsWt.scale.set(e8n(bw) * (1 + .012 * Math.sin(t * 3.1)), 1, e8n(bw) * (1 + .012 * Math.cos(t * 2.7)));
      e8BsSt.visible = st > .01; e8BsSt.scale.set(1, e8n(st), 1);
      let bf = 0; e8Mir.forEach((m, k) => { const tk = e8MT[k], u = clamp((t - tk) / .8); m.visible = t >= 8.9 && t < tk; if (t >= tk && t < tk + .8) { const e = u * u * (3 - 2 * u), p = e8Arc(e8MS(k), e8MD, e, .2); m.position.set(p[0], p[1], p[2]); m.rotation.set(0, 0, 2.4 * e); m.scale.setScalar(e8n(1 - .6 * smooth(.55, 1, u))); m.visible = true; }
        bf += ON(t, tk + .7, tk + .82, tk + .92, tk + 1.45); e8Set(e8MiGl[k], .85 * ON(t, 12.62 + .1 * k, 12.74 + .1 * k, 12.9 + .1 * k, 13.12 + .1 * k)); });
      e8Set(e8BsGl, Math.min(1, .5 * bf + .38 * ON(t, 14.3, 14.9, 16.1, 17.2) + .3 * ON(t, e8T.stand, e8T.stand + .5, 11.8, 12.6))); e8Set(e8BsGl2, .35 * bw * ON(t, 13.6, 14.0, 17, 18)); }
    // ---- the tent of meeting: the glow at its door while it is named
    e8Set(e8TnGl, .5 * ON(t, 16.3, 17.0, 19.6, 20.6) * fl);
    // ---- the court: the columns rise (18.77), the hangings drop (20.34), the bronze bases pop on (22.45), the silver fillets and hooks go on (23.8-24.2); the south side and the east side
    { const on = e8CourtOn(t); e8Ct.visible = on;
      e8CS.forEach((m, i) => { const u = smooth(e8T.col + .08 * i, e8T.col + .08 * i + .5, t); m.visible = on && u > .01; m.scale.set(1, e8n(u), 1); });
      e8CLn.forEach((m, i) => { const u = smooth(e8T.hang + .08 * i, e8T.hang + .08 * i + .55, t); m.visible = on && u > .01; m.scale.set(1, e8n(u), 1); });
      e8CB.forEach((m, i) => { const u = smooth(e8T.base + .1 * i, e8T.base + .1 * i + .28, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, e8T.base + .1 * i + .1, .3))); });
      e8CF.forEach((m, i) => { const u = smooth(e8T.band + .06 * i, e8T.band + .06 * i + .25, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, e8T.band + .06 * i + .08, .3))); });
      e8CHk.forEach((m, i) => { const u = smooth(e8T.hook + .05 * i, e8T.hook + .05 * i + .25, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, e8T.hook + .05 * i + .08, .3))); });
      e8CGl.forEach((sp, i) => { const bs = ON(t, e8T.base + .5 + .1 * i, e8T.base + .6 + .1 * i, e8T.base + .75 + .1 * i, e8T.base + 1.1 + .1 * i), sv = ON(t, e8T.hook + .1 + .05 * i, e8T.hook + .2 + .05 * i, e8T.hook + .4 + .05 * i, e8T.hook + .8 + .05 * i), pg = ON(t, e8T.bases + .1 * i, e8T.bases + .1 + .1 * i, e8T.bases + .3 + .1 * i, e8T.bases + .9 + .1 * i);
        const x = e8CP[i][0], z = e8CP[i][1], y0 = hC(x, z); sp.position.set(x, y0 + (sv > bs && sv > pg ? .29 : .025), z); sp.material.color.set(sv > bs && sv > pg ? '#e8f0ff' : '#ffb878'); e8Set(sp, on ? .75 * Math.max(bs, sv, pg) : 0); }); }
    // ---- the accounts table: the scroll rolls open (25.7), the lines of the accounts are written (26.3-31.5); the bowl of the census (46.9-)
    { const on = t >= 25.4 && t < 53.2; e8Ac.visible = on; e8AcT.visible = on;
      const sc = t < 46.6; e8ScG.visible = on && sc; const un = smooth(25.7, 26.6, t); e8ScSh.visible = un > .01; e8ScSh.scale.set(e8n(un), 1, 1); e8ScRl.forEach((m, k) => { m.position.x = (k ? 1 : -1) * (.095 * un + .006); });
      e8Ink.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.m.visible = u > .01; o.m.scale.set(e8n(u), 1, 1); });
      const cs = t >= 46.8; e8CBw.visible = on && cs; let cf = 0;
      e8CCn.forEach((m, k) => { if (k >= 8) { m.visible = false; return; } const tk = e8MenT(k) + .32, u = smooth(tk, tk + .12, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, tk, .25))); cf += ON(t, tk, tk + .08, tk + .25, tk + .6); });
      e8Set(e8BwGl, on && cs ? Math.min(1, .16 * smooth(47, 50, t) + .5 * cf) : 0); }
    // ---- Oholiab's bench: the plate is engraved line by line (40.75-42.1), then the stitches go into the frame (42.3-43.7)
    { const on = t >= 37.8 && t < 44.4; e8Bn.visible = on; let la = null;
      e8Eng.forEach(o => { o.m.visible = on && t >= o.t; if (t >= o.t) la = o; });
      e8Set(e8EnGl, on && la && t < 42.4 ? .8 * ON(t, la.t - .02, la.t + .04, la.t + .08, la.t + .3) : 0); if (la) e8EnGl.position.set(e8OHp[0] + la.x, e8OHY + e8OH + .02, e8OHp[1] + la.z);
      let ls = null; e8St.forEach(o => { o.m.visible = on && t >= o.t; if (t >= o.t) ls = o; });
      e8Set(e8StGl, on && ls && t < 44 ? .75 * ON(t, ls.t - .02, ls.t + .04, ls.t + .08, ls.t + .3) : 0); if (ls) e8StGl.position.set(e8OHp[0] + ls.px, e8OHY + ls.py, e8OHp[1] + .03); }
    // ---- the heap of gold (44.1-46.9): the givers lay rings and coins on the cloth, one after another
    { const on = t >= 43.8 && t < 47.0; e8Cloth.visible = on;
      e8GR.forEach((o, k) => { const u = clamp((t - o.t) / .55), e = u * u * (3 - 2 * u), s0 = [e8HGp[0] + e8GP[o.own][0], e8HGY + .2, e8HGp[1] + e8GP[o.own][1]], d = e8HeapPos(k), p = e8Arc(s0, d, e, .12); o.m.visible = on && t >= o.t; o.m.position.set(p[0], p[1], p[2]); o.m.rotation.set(o.ph * (1 - e) + k * .9 * e, o.ph * .7, (1 - e) * 5 + o.ph * .3); o.m.scale.setScalar(e8n(.9 + .1 * e8Pop(t, o.t + .5, .3))); });
      e8Set(e8GGl, on ? .5 * smooth(44.2, 46.2, t) * (.92 + .08 * Math.sin(t * 6)) : 0); }
    // ---- the heap of bronze (53.45-55.4), then it goes into the altar (55.45-57.0): every piece flies to the top of the altar and is gone in a flash
    { const on = t >= 53.2 && t < 57.2; e8Cloth.visible = e8Cloth.visible || (t >= 53.2 && t < 55.6); let ar = 0;
      e8BI.forEach((o, k) => { const u = clamp((t - o.t) / .55), e = u * u * (3 - 2 * u), s0 = [e8HGp[0] + e8GP[o.own][0], e8HGY + .2, e8HGp[1] + e8GP[o.own][1]], d = e8HeapPos(k), tf = 55.45 + .09 * k, v = clamp((t - tf) / .7), ev = v * v * (3 - 2 * v), dst = [e8ALp[0] + .05 * Math.cos(k * 2.1), e8ALY + e8H + .03, e8ALp[1] + .05 * Math.sin(k * 2.1)];
        const p = t < tf ? e8Arc(s0, d, e, .12) : e8Arc(d, dst, ev, .34); o.m.visible = on && t >= o.t && v < 1; o.m.position.set(p[0], p[1], p[2]); o.m.rotation.set(o.ph, o.ph * .7 + 6 * v, o.ph * .3); o.m.scale.setScalar(e8n((t < tf ? .9 + .1 * e8Pop(t, o.t + .5, .3) : 1) * (1 - .8 * smooth(.7, 1, v)))); if (t >= tf + .66) ar += ON(t, tf + .66, tf + .72, tf + .8, tf + 1.15); });
      e8Set(e8BGl, on ? Math.min(1, .45 * smooth(53.6, 55.2, t) * (1 - smooth(56.3, 57.0, t))) : 0); e8Set(e8PoolGl, 0);
      if (ar > 0) e8Set(e8AlGl, Math.min(1, .35 + .12 * ar + (e8AlGl.visible ? e8AlGl.material.opacity : 0))); }
    // ---- the pegs drop at the foot of the hangings (57.24-): each lands with a flash
    e8Pg.forEach((m, k) => { const tk = e8T.peg + .13 * k, u = clamp((t - tk) / .22), y0 = hC(e8PgP[k][0], e8PgP[k][1]); m.visible = t >= tk; m.position.y = y0 + .5 * (1 - u) * (1 - u); m.scale.setScalar(e8n(1 + .18 * ON(t, tk + .22, tk + .25, tk + .3, tk + .4)));
      e8Set(e8PgGl[k], .8 * ON(t, tk + .2, tk + .26, tk + .34, tk + .8)); });
    // ---- the finale (60-62.9): the finished work in a pool of light (cinematic interpretation: a light, no figure, no face)
    { const a = smooth(e8T.light, e8T.light + 1.2, t); e8Pool.visible = a > .01; e8Pool.material.opacity = .4 * a * (.94 + .06 * Math.sin(t * 2.2)); e8Pool.scale.setScalar(1 + .06 * a); if (t >= e8T.light) e8Set(e8PoolGl, .5 * a); }
  };

  const exoProps = t => {
    const sid = SID, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    fLush.visible = false; fDry.visible = false;
    HOUSES.forEach(h => { h.grp.visible = false; h.mL.visible = h.mR.visible = h.mT.visible = false; h.dgl.visible = false; });
    homeL.intensity = 0; lampS.visible = lampS2.visible = false; mealG.visible = roastG.visible = packG.visible = basinG.visible = hyss.visible = false;
    stM.visible = false; hold(MO, 1, stMo, [.04, 1, 0], true);
    moonM.visible = moonG.visible = crescM.visible = crescG.visible = false;
    torchL.forEach(l => { l.intensity = 0; }); hallL.forEach(l => { l.intensity = 0; }); gateL.intensity = 0;
    water.visible = false; RIP.forEach(m => { m.visible = false; });   // no water in the river bed at the mountain of God
    // the voice of God (20:1-17): only light and thunder over the mountain; a soft golden glow over the summit swells with each command
    { const VOX = VW; let k = 0; for (const [a, b] of VOX) k = Math.max(k, ON(t, a - .15, a + .3, b - .25, b + .5));
      voiceG.position.set(SINP[0], sumY + 1.5, SINP[1] + .25); voiceG.material.opacity = .2 * k * (.92 + .08 * Math.sin(t * 8.3)); voiceG.visible = k > .01; }
    // the lamps of the camp are lit for the sabbath and burn on
    { LAN.forEach((o, q) => { const kl = 0, fl = .9 + .08 * Math.sin(t * 11 + q) + .04 * Math.sin(t * 19 + q * 2); o.sp.visible = kl > .01; o.sp.material.opacity = .85 * kl * fl; }); }
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = [[0.0, 5.1, 1.2, 9.4, 1.5], [1.4, 4.0, 1.3, 9.9, 1.5], [3.0, 4.0, 1.3, 9.9, 1.5], [4.5, 4.0, 1.3, 9.8, 1.5], [6.0, 4.0, 1.4, 9.8, 1.5], [8.9, 3.2, 1.3, 10.6, 1.5], [11.9, 2.4, 1.3, 11.0, 1.5], [13.9, 2.4, 1.3, 11.0, 1.5], [16.2, 2.4, 1.6, 10.8, 1.5], [18.5, 5.0, 1.5, 10.8, 1.4], [20.05, 5.0, 1.5, 10.8, 1.4], [21.55, 5.0, 1.5, 10.8, 1.4], [23.7, 5.0, 1.6, 10.8, 1.4], [25.55, 4.4, 1.4, 11.2, 1.5], [27.25, 4.5, 1.4, 11.2, 1.5], [28.95, 4.3, 1.4, 11.2, 1.5], [32.3, 3.4, 1.3, 10.0, 1.5], [34.8, 3.5, 1.3, 10.0, 1.5], [38.0, 4.7, 1.3, 10.3, 1.5], [40.3, 4.7, 1.3, 10.3, 1.5], [42.15, 4.8, 1.3, 10.3, 1.5], [43.9, 3.1, 1.4, 11.5, 1.4], [46.9, 4.6, 1.4, 11.2, 1.5], [49.3, 4.6, 1.4, 11.2, 1.5], [51.15, 4.8, 1.4, 11.3, 1.5], [53.2, 3.1, 1.4, 11.5, 1.4], [55.2, 4.0, 1.5, 10.0, 1.5], [57.1, 5.1, 1.4, 10.8, 1.5], [60.0, 3.9, 2.0, 10.9, 1.6]];
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
    hold(MO, 1, stMo, [.04, 1, 0], true);
    hold(CROWD[0], 1, hornM, [.1, 1, .25], false);   // (no horn in this episode)
    // the pool, the stakes and the rope of the limit (19:12)
    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)
    ROP.forEach((m, i) => { m.visible = false; });
    // the cloud over the mountain, thick on the third morning (19:16), and the dark sky above it
    { const kc = 1, kd = KD(t), kfire = KF(t), fl = .8 + .12 * Math.sin(t * 9.1) + .08 * Math.sin(t * 15.7 + 1);
      CAPB.forEach(o => { const a = o.a + t * .07, gr = kc * (.92 + .08 * Math.sin(t * .8 + o.ph)), rr = o.rr * (.6 + .5 * kc); o.m.visible = kc > .02; o.m.position.set(SINP[0] + Math.cos(a) * rr, sumY + .25 + o.y * kc, SINP[1] + Math.sin(a) * rr); o.m.scale.set(o.s * 1.3 * gr, o.s * .85 * gr, o.s * 1.3 * gr); o.m.material.emissive.setRGB(.5 * kfire * fl, .2 * kfire * fl, .04 * kfire * fl); });
      DECK.forEach(o => { const a = o.a + t * .03; o.m.visible = kd > .02; o.m.position.set(SINP[0] + Math.cos(a) * o.rr, sumY + o.y, SINP[1] + Math.sin(a) * o.rr * .8); o.m.scale.set(o.s * 1.6 * kd, o.s * .38 * kd, o.s * 1.3 * kd); o.m.material.emissive.setRGB(.12 * kfire * fl, .05 * kfire * fl, 0); });
      const ks = .15, kw = .2;
      SMK.forEach(o => { const u = ((t * o.sp + o.ph) % 1 + 1) % 1, e = Math.sin(Math.PI * u); o.m.visible = ks > .02; o.m.position.set(SINP[0] + o.ox * (.4 + 1.5 * u) + .6 * u * u, sumY + .1 + u * 4.0, SINP[1] + o.oz * (.4 + 1.5 * u)); o.m.scale.setScalar(o.s * (.5 + 1.7 * u)); o.m.material.opacity = .62 * ks * Math.pow(e, .8); o.m.material.emissive.setRGB(.5 * kfire * fl * (1 - u), .2 * kfire * fl * (1 - u), .03 * kfire * fl * (1 - u)); });
      WRAP.forEach(o => { const a = o.a + .05 * Math.sin(t * .4 + o.ph), x = SINP[0] + Math.cos(a) * o.rad / .9, z = SINP[1] + Math.sin(a) * o.rad; o.m.visible = kw > .02; o.m.position.set(x, hC(x, z) + .25 + .1 * Math.sin(t * .7 + o.ph), z); o.m.scale.set(o.s * (.7 + .5 * kw), o.s * (.5 + .4 * kw), o.s * (.7 + .5 * kw)); o.m.material.opacity = .5 * kw; o.m.material.emissive.setRGB(.35 * kfire * fl, .13 * kfire * fl, .02 * kfire * fl); });
      fireG.forEach((o, q) => { const k = kfire * (.8 + .2 * Math.sin(t * (7 + q * 2.3) + q)); o.sp.visible = k > .02; o.sp.material.opacity = (q ? .6 : .5) * k; o.sp.position.set(SINP[0] + o.dx, sumY + o.dy + .1 * Math.sin(t * 3 + q), SINP[1] + o.dz); o.sp.scale.setScalar(o.s * (.92 + .08 * Math.sin(t * 5.3 + q))); });
      fireL.position.set(SINP[0], sumY + .6, SINP[1] + 1.2); fireL.intensity = 3.2 * KFL(t) * fl; }
    bolts.forEach(o => { o.grp.visible = t > o.tf - .03 && t < o.tf + .13; });
    // the horn: rings of shock over the foot of the mountain, and the stones that roll down
    SHR.forEach((pr, k) => pr.forEach((m, j) => { const u = (t - RINGS[k] - .18 * j) / 1.5, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; const e = 1 - Math.pow(1 - u, 2.2); m.position.set(SINP[0], .4, SINP[1] + 4.0); m.scale.set(.5 + 7.5 * e, 1, .5 + 7.5 * e); m.material.opacity = .5 * Math.pow(1 - u, 1.6); }));
    FALL.forEach(o => { const u = (t - o.t0) / 2.6, ok = u > 0 && u < 1; o.m.visible = ok; if (!ok) return; const rr = lerp(o.r0, o.r0 + 2.2, u), x = SINP[0] + Math.cos(o.a) * rr / .9, z = SINP[1] + Math.sin(o.a) * rr; o.m.position.set(x, hC(x, z) + o.s * .6 + .06 * Math.abs(Math.sin(u * 17)), z); o.m.scale.setScalar(o.s); o.m.rotation.set(u * 14, u * 9, 0); });
    exo88(t);
  };
  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);
    dust.update(t, .2 * k2, [4.0, .3, 8.8]); dustR.update(t, 0, [4.9, .12, 4.7]); };
  // ---- the people of the court: the officials and servants of Pharaoh (12:30-31); some of them go with the mixed crowd (12:38)
  const EGT = ['#efe6d0', '#e8dcc0', '#d8c9a8', '#f2ead6', '#e0d4b8', '#d8ccb0'], EGS = ['#a8714a', '#b98a62', '#9a6a44', '#c58c60', '#a8714a', '#b98a62'];
  const TP = EGT.map((top, j) => person(rng(5810 + j), { pants: '#efe6d0', top, skin: EGS[j], hair: '#1a1410', long: j === 2 || j === 5, sash: '#8a6a3a', seed: 5810 + j }, j === 2 || j === 5 ? .42 : .45));
  g.add(...TP.map(o => o.group));
  // ---- Aaron (the same Aaron as in Episode 60: seed 5701)
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);
  // ---- the staffs: Moses carries his staff; the father and the grandfather of the table are dressed for travel, staff in hand (12:11)
  const stMo = mkStaffW(), stFa = mkStaffW(), stGr = mkStaffW();
  // ---- the lambs and the flocks
  const addAn = (s, keys, o = {}) => { g.add(s.group); SHP.push({ s, keys, i: SHP.length, sc: o.sc ?? .6, ap: 0, show: o.show || (() => true), lie: o.lie || null, hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1 }); return SHP[SHP.length - 1]; };
  const mkAn = (k, sd) => k === 'ox' ? makeOx(rng(sd)) : k === 'go' ? mkGoat(sd) : makeSheep(rng(sd));

  // ================================ the acts (Exodus 38): the people of the camp. The women with their mirrors at the entrance of the tent (38:8), the accounts with Moses, Ithamar and Aaron (38:21), Bezalel and Oholiab (38:22-23),
  // the givers of the gold (38:24), the men of the census who bring the silver (38:25-26) and the bronze (38:29); the smith at the anvil and at the pegs. Each one is shown only in the shots in which the chapter speaks of him.
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const CHK = (nm, w) => { for (let q = 1; q < w.length; q++) if (!(w[q][0] >= w[q - 1][0] - 1e-9 && w[q][0] < w[q][1])) throw new Error('window ' + nm + ' ' + q + ' ' + JSON.stringify(w[q - 1].slice(0, 2)) + JSON.stringify(w[q].slice(0, 2))); if (!(w[0][0] < w[0][1])) throw new Error('window ' + nm + ' 0'); };
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const USED = new Set(); const actU = (f, keys, o) => { USED.add(f); return act(f, keys, o); };
  const e8ex = (tt, i, ...extra) => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, ...extra);
  const e8south = (p, i, tt) => toP([p.x, p.z], [p.x + .12 * Math.sin(tt * .5 + i), p.z + 1.0]);
  const holdO = (f, i, m, d, off, on) => { if (on && f.group.visible) { const hd = handW(f, i); dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * off, hd.y + dirV.y * off, hd.z + dirV.z * off); m.visible = true; } else m.visible = false; };
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel (as in Episodes 86-87): a tan tunic, a blue sash, bare head, dark curls and beard
  const OHO = PROPT(5835, { pants: '#d8ccb0', top: '#8a4a3a', skin: '#a8714a', hair: '#1a1008', beard: '#1a1008', cloth: '#e8dcc0', sash: '#3a5a6a' }, .42);       // Oholiab of Dan: a brick-red tunic, a pale head cloth, a teal sash
  const ITH = PROPT(5836, { pants: '#efe6d0', top: '#f4ecd8', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#3a5a9a' }, .4);            // Ithamar: young, in white linen with a blue sash
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#3a5a9a' }, .44);       // Aaron the priest: white linen, a white head cloth, a grey beard
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = [CROWD[0], CROWD[1]], SM1 = CROWD[17], SM2 = CROWD[19], GVM = [CROWD[18], CROWD[20]], GV = [...WOM, ...GVM];
  const ACx = e8ACp[0], ACz = e8ACp[1], BZH = e8ST.HBZ;
  const ITP = [ACx - .03, ACz - .17], AAP = [ACx - .38, ACz - .14], MOA = [ACx + .36, ACz + .02], MOB = [BZH[0] + .38, BZH[1] + .08], BZB = [e8OHp[0] - .36, e8OHp[1] - .1];
  const OPL = [e8OHp[0] - .07, e8OHp[1] - .17], OFR = [e8OHp[0] + .09, e8OHp[1] - .17];
  // the finale (60-62.9): nine of them gather in an arc south of the altar and face it; the two smiths stay at the pegs
  const FIN = [WOM[0], WOM[1], WOM[2], WOM[3], BEZ, OHO, MEN[0], MEN[1], MEN[2]];
  const finOf = p => { const k = FIN.indexOf(p), a = (12 + 156 * k / (FIN.length - 1)) * Math.PI / 180; return [3.75 + .75 * Math.cos(a) + .02 * Math.sin(k * 3.1), 9.75 + .28 * Math.sin(a)]; };
  const toAlt = p => toP([p.x, p.z], [e8ALp[0], e8ALp[1]]);
  // ---- the smith at the anvil: he beats a sheet of bronze from the first frame (the hook; the altar is plated while he works); at the end he drives a peg into the ground
  const W1H = [e8ST.ANV[0], e8ST.ANV[1] - .15], PG2 = e8PgP[2], PG4 = e8PgP[4], W1P = [PG2[0], PG2[1] + .17], W2P = [PG4[0] + .05, PG4[1] + .17];
  const W1WINS = [[0, 56.99, [W1H]], [56.99, 100, [W1P]]]; CHK('w1', W1WINS);
  actU(SM1, pth(W1WINS), { show: t => t < 8.9 || t >= 57.1, sp: 9, ph: 2.3, face: (tt, p) => tt < 9 ? e8south(p, 2, tt) : toP([p.x, p.z], PG2),
    ex: tt => { const hm = e8Hamm(tt) ? 1 : 0, st = e8Strike(tt) * hm; return e8ex(tt, 2, { s: .008 * st }, aF(.8 * hm), hm ? { a1x: -1.1 * st } : {}); } });
  actU(SM2, pth([[0, 100, [W2P]]]), { show: t => t >= 57.1 && t < 60.0, sp: 9, ph: 3.1, face: (tt, p) => toP([p.x, p.z], PG4), ex: tt => e8ex(tt, 3, aF(.55 * ON(tt, 57.4, 57.8, 59.8, 60.2))) });
  // ---- the four women at the entrance of the tent (8.9-18.5) with their mirrors; later the givers of the gold (43.9-46.9) and of the bronze (53.2-55.2); at the end they stand before the altar
  const ringT = (arr, own) => arr.filter(o => o.own === own).map(o => o.t);
  GV.forEach((f, k) => { const tent = k < 4 ? [e8WX[k], e8WZ[k]] : null, heap = [e8HGp[0] + e8GP[k][0], e8HGp[1] + e8GP[k][1]], fin = FIN.includes(f) ? finOf(f) : heap;
    const wins = [[0, 30, [tent || heap]], [30, 59.9, [heap]], [59.9, 100, [fin]]]; CHK('gv' + k, wins);
    const gt = [...ringT(e8GR, k), ...ringT(e8BI, k)];
    actU(f, pth(wins), { show: t => (k < 4 && t >= 8.9 && t < 18.5) || (t >= 43.9 && t < 46.9) || (t >= 53.2 && t < 55.2) || (FIN.includes(f) && t >= 60.0), sp: 9, ph: 4.2 + k * 1.1,
      face: (tt, p) => tt < 30 ? e8south(p, k, tt) : tt < 59.9 ? toP([p.x, p.z], [e8HGp[0], e8HGp[1]]) : toAlt(p),
      ex: tt => e8ex(tt, k, k < 4 ? aOne(.9 * ON(tt, 12.0 + .04 * k, 12.35 + .04 * k, e8MT[k] - .02, e8MT[k] + .18)) : {}, k < 4 ? aF(.7 * ON(tt, 13.9 + .1 * k, 14.4 + .1 * k, 17.8, 18.5)) : {},
        aOne(.85 * Math.max(0, ...gt.map(a => ON(tt, a - .22, a - .06, a + .08, a + .3)))), aO(.55 * ON(tt, 60.3, 61.0, 62.4, 63.0))) }); });
  // ---- the men of the census: each waits in a line (north-east of the table), steps up when the one before him has given, puts his silver in the bowl, and goes away to the north
  const QP = s => [ACx + .22 + .18 * s, ACz - .06 - .05 * s], QX = [ACx + .6, ACz - .75];
  MEN.forEach((f, j) => { const tj = e8MenT(j), inFin = FIN.includes(f), wins = [[0, e8MenT(0) + .35, [QP(j)]]];
    for (let i = 0; i < j; i++) { wins.push([e8MenT(i) + .35, e8MenT(i) + .65, [QP(j - i), QP(j - i - 1)]]); wins.push([e8MenT(i) + .65, i + 1 < j ? e8MenT(i + 1) + .35 : tj + .4, [QP(j - i - 1)]]); }
    if (j === 0) wins[0][1] = tj + .4;
    wins.push([tj + .4, tj + 3.2, [QP(0), [QP(0)[0] + .05, ACz - .5], QX]]);
    if (inFin) { wins.push([tj + 3.2, 59.9, [QX]]); wins.push([59.9, 100, [finOf(f)]]); } else wins.push([tj + 3.2, 100, [QX]]);
    CHK('man' + j, wins);
    actU(f, pth(wins), { show: t => (t >= 46.9 && t < tj + 3.2) || (inFin && t >= 60.0), sp: 9, ph: 5.3 + j * .9,
      face: (tt, p) => tt >= 60.0 ? toAlt(p) : p.mv ? null : toP([p.x, p.z], [ACx + .075, ACz]),
      ex: tt => e8ex(tt, 5 + j, aOne(.85 * ON(tt, tj - .3, tj - .1, tj + .12, tj + .38)), aO(.5 * ON(tt, 60.4, 61.0, 62.4, 63.0))) }); });
  // ---- the children stand to one side while the men of twenty and older give (38:26)
  KIDS.forEach((f, k) => actU(f, pth([[0, 100, [[ACx + .55 + .17 * k, ACz + .3 + .05 * k]]]]), { show: t => t >= 51.15 && t < 53.2, sp: 9, ph: 8.1 + k, face: (tt, p) => toP([p.x, p.z], [ACx + .2, ACz - .1]), ex: tt => e8ex(tt, 8 + k) }));
  // ---- Moses at the table when the accounts are named (38:21) and by Bezalel when the Lord's commands are named (38:22)
  const MOW = [[0, 33.0, [MOA]], [33.0, 100, [MOB]]]; CHK('mo', MOW);
  actU(MO, pth(MOW), { show: t => (t >= 26.9 && t < 32.3) || (t >= 34.8 && t < 38.0), sp: 8, ph: 9.2, face: (tt, p) => tt < 33 ? toP([p.x, p.z], ITP) : toP([p.x, p.z], BZH),
    ex: tt => e8ex(tt, 9, aP(.55 * ON(tt, 27.5, 27.9, 28.6, 29.0)), aOne(.55 * ON(tt, 36.2, 36.5, 37.4, 37.8))) });
  // ---- Ithamar writes the accounts; Aaron the priest stands by him
  actU(ITH, pth([[0, 100, [ITP]]]), { show: t => t >= 25.55 && t < 32.3, sp: 8, ph: 10.3, face: (tt, p) => e8south(p, 10, tt),
    ex: tt => { const w = ON(tt, 25.9, 26.2, 31.8, 32.2); return e8ex(tt, 10, aOne(.8 * w), w > .01 ? { a1x: .05 * w * Math.sin(tt * 6) } : {}); } });
  actU(AAR, pth([[0, 100, [AAP]]]), { show: t => t >= 28.95 && t < 32.3, sp: 8, ph: 11.4, face: (tt, p) => toP([p.x, p.z], ITP), ex: tt => e8ex(tt, 11, aF(.5 * ON(tt, 29.2, 29.7, 31.5, 32.0))) });
  // ---- Bezalel at the middle of the camp (32.3-38.0); then beside the bench of Oholiab (38.0-40.3); at the end before the altar
  const BEZW = [[0, 37.99, [BZH]], [37.99, 59.9, [BZB]], [59.9, 100, [finOf(BEZ)]]]; CHK('bez', BEZW);
  actU(BEZ, pth(BEZW), { show: t => (t >= 32.3 && t < 40.3) || t >= 60.0, sp: 8, ph: 1.1, face: (tt, p) => tt >= 60.0 ? toAlt(p) : tt < 38 ? toP([p.x, p.z], [p.x + .25, p.z + 1.0]) : toP([p.x, p.z], [e8OHp[0] - .07, e8OHp[1]]),
    ex: tt => e8ex(tt, 1, aF(.55 * ON(tt, 32.6, 33.2, 34.6, 35.0)), aP(.45 * ON(tt, 35.1, 35.5, 36.0, 36.4)), aO(.5 * ON(tt, 60.3, 61.0, 62.4, 63.0))) });
  // ---- Oholiab engraves the plate (40.3-42.15) and sets the stitches in the frame (42.15-43.9)
  const OHW = [[0, 42.14, [OPL]], [42.14, 100, [OFR]]]; CHK('oho', OHW);
  actU(OHO, pth(OHW), { show: t => (t >= 38.0 && t < 43.9) || t >= 60.0, sp: 8, ph: 12.5, face: (tt, p) => tt >= 60.0 ? toAlt(p) : e8south(p, 12, tt),
    ex: tt => { const en = ON(tt, 40.35, 40.7, 42.0, 42.15), st = ON(tt, 42.2, 42.5, 43.8, 44.0); return e8ex(tt, 12, aOne(.8 * en), en > .01 ? { a1x: .09 * en * Math.sin(tt * 8) } : {}, aF(.85 * st), st > .01 ? { a0x: .08 * st * Math.sin(tt * 5), a1x: .08 * st * Math.sin(tt * 5 + 1.5) } : {}, aO(.5 * ON(tt, 60.3, 61.0, 62.4, 63.0))); } });
  // ---- what is added to the figures: the hand mirrors (held until they go into the basin), the mallet, the stylus and the silver in the hand of each man; the figures and tents that this episode does not use are not drawn
  const post88 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    WOM.forEach((f, k) => { if (t >= 8.9 && t < e8MT[k]) holdO(f, 1, e8Mir[k], [0, 1, .3], .055, true); });
    hold(SM1, 1, e8Mal, [0, 1, .12], e8Hamm(t));
    holdO(ITH, 1, e8Sty, [0, -.55, .8], .04, t >= 26.2 && t < 32.0);
    MEN.forEach((f, j) => holdO(f, 1, e8MC[j], [0, .15, 1], .02, t >= 46.9 && t < e8MenT(j) + .3));
  };

  // ---- the cave of Machpelah (49:29-32) drawn as a picture of the place: a hillside of stone with a dark mouth, lit warm (a cinematic interpretation; Scripture gives no description)
  const CAVEP = [9.45, -5.3];
  const caveG = new THREE.Group(); { const b = new GB(rng(1749)), x = CAVEP[0], z = CAVEP[1], y = hC(x, z);
    for (const [dx, dy, dz, sx, sy, sz, c] of [[.16, .2, 0, .34, .3, .46, '#b8a888'], [.1, .08, .34, .24, .2, .22, '#a89878'], [.1, .08, -.34, .24, .2, .22, '#a89878'], [.26, .42, .06, .24, .2, .3, '#c4b494'], [.02, .02, .55, .2, .13, .18, '#9a8a6a'], [.02, .02, -.55, .2, .13, .18, '#9a8a6a'], [.3, .16, .26, .22, .2, .2, '#b8a888'], [.3, .16, -.26, .22, .2, .2, '#b8a888']])
      b.add(G.ico0, c, [x + dx, y + dy, z + dz], [sx, sy, sz], [0, dx * 3, 0], .02);
    b.box('#1a120c', [x - .1, y + .1, z], [.06, .2, .26], [0, 0, 0], .002);
    b.box('#d8c8a0', [x - .13, y + .23, z], [.08, .05, .36], [0, 0, 0], .003);
    for (const sz of [-.17, .17]) b.box('#c8b890', [x - .13, y + .1, z + sz], [.08, .2, .06], [0, 0, 0], .003);
    b.box('#d8c490', [x - .42, y + .005, z], [.5, .016, .6], [0, 0, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; caveG.add(m); caveG.visible = false; g.add(caveG); }
  const caveL = new THREE.PointLight(0xffc880, 0, 3.0, 1.4); caveL.position.set(CAVEP[0] - .9, hC(CAVEP[0], CAVEP[1]) + .6, CAVEP[1] + .1);

  function update(t, camera, sid) {
    SID = sid; CAMREF = camera;
    const night = Math.max(nightF(t), .85 * darkF(t));
    const cam = camera && camera.position, tc = t;
    if (camera && camera.userData && camera.userData.T) { const C = camera.position, Tt = camera.userData.T, vx = Tt[0] - C.x, vy = Tt[1] - C.y, vz = Tt[2] - C.z, l2 = vx * vx + vy * vy + vz * vz, hw = (camera.userData.W || 4) / 2;
      for (const o of occ) { const p = o.m.position, px = p.x - C.x, py = p.y + o.s * .5 - C.y, pz = p.z - C.z, u = (px * vx + py * vy + pz * vz) / l2; let hide = false;
        if (u > 0 && u < .96) { const dx = px - u * vx, dy = py - u * vy, dz = pz - u * vz; hide = Math.hypot(dx, dy, dz) < .45 * o.s + .25 + .38 * hw * u; }
        const dc = Math.hypot(px, py, pz), nk = smooth(3.4 + o.s * 1.2, 5.6 + o.s * 1.8, dc); o.m.scale.setScalar(Math.max(.001, nk)); o.m.visible = !hide && nk > .02 && (!o.late || t > o.late); } }
    sea.mat.color.set(colAt(CLOUD, tc)); sea.mat.emissive.set(colAt(CEM, tc)); sea.update(t, cam, 22);
    { const bc = bgAtW(tc), hz = new THREE.Color(css(bc)).lerp(FARC, .5), M = far.userData.mat; M.color.setRGB(hz.r / .026, hz.g / .036, hz.b / .085); }
    { const k = .42 * (1 - night), cx = cam ? cam.x : 0, cy = cam ? cam.y : 0, cz = cam ? cam.z : 0;
      if (cam) { camera.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; sunS.position.set(cx + v3.x / hl * 150, cy + 7, cz + v3.z / hl * 150); }
      sunS2.position.copy(sunS.position); sunS.scale.setScalar(80); sunS2.scale.setScalar(26); sunS.material.opacity = .34 * k; sunS2.material.opacity = .5 * k; sunS.visible = sunS2.visible = k > .01; }
    motes.update(t, .5 * (1 - .7 * night), [1, .5, 2.5]);
    { water.material.color.setRGB(lerp(.36, .12, night), lerp(.48, .18, night), lerp(.62, .34, night)); water.material.emissive.setRGB(lerp(.18, .05, night), lerp(.25, .08, night), lerp(.31, .16, night));
      RIP.forEach(m => { const u = m.userData, z = ((u.z0 + t * u.sp) % 20.8) - 10.4, cv = bloodCover(z, t); m.position.set(RV(z) + u.o, WL + .006, z); m.scale.x = u.w / .34; m.material.opacity = .6 * smooth(-9.4, -8, z) * smooth(9.4, 8, z); m.material.color.setRGB(lerp(.62, .55, cv), lerp(.78, .1, cv), lerp(.87, .08, cv)); });
      bloodM.visible = t > BST - .1 && t < 60.8; if (bloodM.visible) { const ca4 = bloodGeo.attributes.color, mx0 = lerp(.72, .95, smooth(BST, 47.0, t)); for (let i = 0; i <= NWS; i++) { const a = mx0 * bloodCover(-10.4 + 20.8 * i / NWS, t); ca4.setW(2 * i, a); ca4.setW(2 * i + 1, a); } ca4.needsUpdate = true; } }
    townG.visible = TOWNSID.includes(sid);
    // the prison yard: its near walls are open to the camera in the custody shot
    pWalls.S.visible = pWalls.E.visible = pBeam.visible = false;   // (no prison yard in this episode)
    // ---- the actors: every one is a pure function of time (and of the shot)
    ALLP.forEach(o => { o.group.visible = false; }); ACT.forEach(a => { a.f.group.visible = false; });
    ACT.forEach(a => { if (!a.show(t)) return;
      const f = a.f, p = kp(t, a.keys), mv = a.rid ? false : p.mv, fo = a.face ? a.face(t, p) : null, ry = fo != null ? fo : (mv ? headZ(p.vx, p.vz) : hdgAt(a.keys, t));
      f.group.visible = true; const ex = a.ex ? a.ex(t) : {}; fig(f, p.x, p.z, ry, mv, t, a.ph, { ...ex, s: ex.s ?? (1 + .006 * Math.sin(t * 1.4 + a.ph)) }, a.sp, a.y ? a.y(t) : 0); });
    // keep the hall close-ups clear: a brother or guard standing between the camera and the subject is not drawn
    if (camera && camera.userData && camera.userData.T && HIDEQ.includes(sid)) { const C = camera.position, Tt = camera.userData.T, vx = Tt[0] - C.x, vy = Tt[1] - C.y, vz = Tt[2] - C.z, l2 = vx * vx + vy * vy + vz * vz, hw = (camera.userData.W || 4) / 2;
      [...HB, ...VQ, ...WIV, ...KID, ofc].forEach(f => { if (!f.group.visible) return; const q = f.group.position, px = q.x - C.x, py = q.y + .25 - C.y, pz = q.z - C.z, u = (px * vx + py * vy + pz * vz) / l2;
        if (u > 0 && u < .98) { const dx = px - u * vx, dy = py - u * vy, dz = pz - u * vz; if (Math.hypot(dx, dy, dz) < .15 + 1.3 * hw * u) f.group.visible = false; } }); }
    post88(t);   // (after the hiding of the figures that block the camera)
    // ---- the donkeys
    dnk.forEach(d => { d.group.visible = false; });
    DKR.forEach(w => { if (!w.show(t)) return; const d = w.d, p = kp(t, w.keys); d.group.visible = true; d.group.position.set(p.x, gAt(p.x, p.z) - .02, p.z); d.group.rotation.y = (w.face != null ? w.face : hdgAt(w.keys, t)) - Math.PI / 2; walkLegs(d.legs, t + w.keys.length, 7, p.mv ? .4 : 0); });
    // ---- the props of Genesis 45
    ropeG.visible = false; giftsA.visible = silverA1.visible = silverA2.visible = giftsB.visible = basin.visible = tableG.visible = false; silverIn.visible = false; silverSp.visible = false; sackCourt.visible = false; glint.visible = false;
    // ---- Exodus 38
    thr.visible = false; exoProps(t);
    tentObjs.forEach(o => { o.m.visible = GOSID.includes(sid); });
    CANH.forEach(m => { m.visible = false; });
    yardM.m.visible = false;
    stoolG.visible = false; bedG.visible = false; caveG.visible = false;
    sBag.visible = grBag.visible = seedBagJ.visible = seedBagF.visible = false;
    // the evening lamp by Jacob's bed
    { const lk = 0, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1); bedL.intensity = 1.3 * lk * fl; lampGl.material.opacity = .5 * lk * fl; lampG2.material.opacity = .55 * lk * fl; lampGl.visible = lampG2.visible = lk > .01; lamp2Gl.material.opacity = .5 * lk * fl; lamp2G2.material.opacity = .55 * lk * fl; lamp2Gl.visible = lamp2G2.visible = lk > .01; bedL2.intensity = 1.2 * lk * fl; }
    // the star dome comes with the dusk
    { const so = 2.2 * nightF(t); stars.group.visible = so > .004; stars.update(t, so, .38, .6 + .0035 * t, cam || new THREE.Vector3()); }
    // dust over the granary yard in the famine
    exoDust(t);
    // the flock and the livestock
    SHP.forEach(o => { const p = kp(t, o.keys), hd = o.hd != null ? o.hd : hdgAt(o.keys, t), grp = o.s.group, k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + .8, t)) : 1, on = (o.show ? o.show(t) : true) && k > .01; grp.visible = on; if (!on) return;
      const lie = o.lie ? o.lie(t) : 0; grp.rotation.order = 'YXZ'; grp.scale.setScalar(o.sc * k); grp.position.set(p.x, gAt(p.x, p.z) - .02 + lie * (o.hw ?? .1) * o.sc, p.z); grp.rotation.set(lie * 1.52 * (o.sg || 1), hd - Math.PI / 2, lie * .1 * (o.sg || 1)); walkLegs(o.s.legs, t + o.i * .7, 7, lie > .4 ? 0 : (p.mv ? .4 : 0)); });
    bedL.visible = true; bedL2.visible = true; caveL.visible = true; homeL.visible = true; laneL.visible = true; hallL.forEach(l => { l.visible = true; });
    state.t = t;
  }

  const Dk = (t, hs, hg, hi, sc, si, sd, fi, fc, fd, ss) => [t, LK(hs, hg, hi, sc, si, sd, fi, fc, fd, [0, 0, 0], ss)];
  const FD = [-8, 4, 6];
  const GOLD = ['#b8b8c8', '#6a5444', 1.0, '#ffc890', 2.6, [9, 2.8, -5], .5, '#ffcf9a', FD, 14];
  const PHAR = ['#c0b8c0', '#6a5448', .98, '#ffd8a0', 2.6, [9, 3.0, -5], .5, '#ffcf9a', FD, 14];
  const DRY = ['#c8c0b0', '#6a5848', 1.0, '#ffe0b0', 2.8, [9, 3.6, -5], .5, '#ffe0b0', FD, 14];
  const HAZE = ['#c8b8a8', '#6a5848', .98, '#ffd0a0', 2.1, [9, 3.6, -5], .5, '#e8c8a0', FD, 14];
  const SUNSET = ['#a0a0c8', '#5a4a48', .95, '#ff9a58', 2.1, [-10, 2.2, 4], .5, '#ffc890', [8, 4, 6], 14];
  const DUSK = ['#6a78b0', '#3a3448', .85, '#8a9ad8', 1.5, [-9, 5, 6], .5, '#ff9a50', [8, 3, 6], 14];
  const NIGHT = ['#5a68a4', '#2a2a44', .8, '#8a9ad8', 1.4, [-9, 6, 6], .45, '#ffc890', [-8, 4, 8], 14];
  const NIGHTE = ['#5a68a4', '#2a2a44', .8, '#8a9ad8', 1.4, [9, 6, -2], .45, '#ffc890', [-8, 4, 6], 14];
  const DAWNE = ['#5a5c94', '#2e2a40', .8, '#c8a8d0', 1.5, [9, 3, -4], .45, '#ffb078', [-8, 3, 6], 14];
  const DAWN = ['#5a5c94', '#2e2a40', .78, '#a8a4d8', 1.2, [-9, 4, 6], .45, '#ffb078', [8, 3, 6], 14];
  const MORN = ['#b8aed0', '#6a5444', 1.0, '#ffb870', 2.7, [9, 2.8, -5], .5, '#ffcf9a', FD, 14];
  const COLD = ['#a8b0c8', '#5e5058', .92, '#e8c8a8', 2.2, [9, 2.8, -5], .45, '#e8c8a0', FD, 14];
  const PRE = ['#a8a8b8', '#4a4a58', .9, '#d8c0a8', 1.8, [9, 3.4, -5], .5, '#c8b8a8', FD, 14];
  const STORM = ['#8090b0', '#4a4a58', .85, '#c8d0e0', 1.3, [9, 3.6, -5], .5, '#9aa8c0', FD, 14];
  const FLASH = ['#e0e8ff', '#8890a8', 1.45, '#ffffff', 3.4, [9, 3.6, -5], .6, '#e0e8ff', FD, 14];
  const GOLDS = ['#a0a4c0', '#5a4c44', .88, '#ffc890', 2.8, [9, 2.6, -5], .5, '#ffcf9a', FD, 14];
  const LOCU = ['#b0a090', '#5a4a3c', .92, '#ffc080', 2.4, [9, 2.6, -5], .45, '#e8b880', FD, 14];
  const DARK = ['#2a3254', '#12121c', .5, '#6a78b8', .4, [9, 3.4, -5], .22, '#4a5a98', FD, 14];
  const DARKG = ['#364066', '#181826', .55, '#8aa0e0', .42, [-6, 5, 8], .24, '#ffc880', FD, 14];
  const FIRE = ['#6a5c70', '#3a2a28', .85, '#ffb878', 1.7, [3, 3.6, 9], .6, '#ff9040', FD, 14];   // the third morning: the fire on the mountain, the sun a dull orange from the north
  const light = [Dk(0.0, ...MORN), Dk(8.8, ...MORN), Dk(8.9, ...GOLD), Dk(25.45, ...GOLD), Dk(25.55, ...GOLDS), Dk(37.9, ...GOLDS), Dk(38.0, ...GOLD), Dk(53.1, ...GOLD), Dk(53.2, ...GOLDS), Dk(62.8, ...GOLDS), Dk(90, ...DUSK)];
  const bg = [[0.0, ['#6a8cc8', '#f8d098']], [8.8, ['#6a8cc8', '#f8d098']], [8.9, ['#6a90cc', '#fadca0']], [25.45, ['#6a90cc', '#fadca0']], [25.55, ['#6a82bc', '#f6c088']], [37.9, ['#6a82bc', '#f6c088']], [38.0, ['#6a90cc', '#fadca0']], [53.1, ['#6a90cc', '#fadca0']], [53.2, ['#6a82bc', '#f6c088']], [62.8, ['#6a82bc', '#f6c088']], [90, ['#2e3a68', '#d88a60']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
  // the leftovers of an earlier stage (a house with a courtyard, palms, the great oak, trees) lie in the far west of the island: not in this episode
  for (let k = occ.length - 1; k >= 0; k--) { if (occ[k].m.position.x < -1.0) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  { const bb = new THREE.Box3(); g.updateMatrixWorld(true);
    [ca, g].forEach(par => par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c); if (isFinite(bb.max.x) && bb.max.x < -1.0 && bb.max.x - bb.min.x < 6) c.visible = false; })); }
  return { group: g, update, light, bg, far, pl: [...torchL, gateL, homeL, laneL, ...hallL, fireL], state };
}
