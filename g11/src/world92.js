// Derives g11/src/world92.js from world91.js (the terrain, the camp, the sky, the people and the helpers are those of Episodes 60-91) and replaces the objects and acts of the previous chapter with those of Leviticus 2 (2:1-16).
// Leviticus 2, the grain offering: when anyone brings a grain offering to the LORD, the offering is of fine flour; the giver pours oil on it and puts frankincense on it (2:1) and brings it to Aaron's sons the priests; one takes a handful of the flour and oil with all the frankincense and burns it on the altar as its token portion (2:2);
// what is left belongs to Aaron and his sons, a most holy part of the LORD's offerings by fire (2:3); the grain offering baked in an oven (2:4), on a griddle (2:5) or in a pan (2:7), always of fine flour without leaven, mixed with oil, broken in pieces and oil poured on it (2:6); no leaven and no honey (2:11); the salt of the covenant of your God (2:13);
// the grain offering of firstfruits: new grain, roasted, crushed, with oil and frankincense, and the priest burns the token portion (2:14-16). Cinematic interpretation (Scripture gives none of the pictures): the offering board, the bowl, the jug, the oven, the griddle, the pan, the loaves, the mortar, the salt and the sheaf; who does what and where they stand.
// (the terrain, the sky, the people and the helpers are those of Episodes 60-91)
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
  const CLOUD = [[0.0, '#e6d8c0'], [2.45, '#e6d8c0'], [2.55, '#f0d0a8'], [12.55, '#f0d0a8'], [12.65, '#e8d0ac'], [31.7, '#e8d0ac'], [31.8, '#e8c8a4'], [50.4, '#e8c8a4'], [50.5, '#4a3a5a'], [62.8, '#4a3a5a'], [90, '#4a3a5a'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0.0, '#7a6a58'], [2.45, '#7a6a58'], [2.55, '#6a5848'], [12.55, '#6a5848'], [12.65, '#6a5a48'], [31.7, '#6a5a48'], [31.8, '#6a5648'], [50.4, '#6a5648'], [50.5, '#2a2238'], [62.8, '#2a2238'], [90, '#2a2238'], [110, '#7a5668'], [130, '#6a5c4a']];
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

  // ---- Leviticus 2 (2:1-16)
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
  { const b = new GB(rng(6740)); for (const [x, z, sc] of [[1.4, 8.1, 1], [6.9, 8.2, .9]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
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

  // ---- Leviticus 2 (2:1-16). The grain offering: the offering of fine flour with oil and frankincense (2:1), the token portion that the priest burns on the altar (2:2), what is left for Aaron and his sons (2:3), the baking in an oven, on a griddle and in a pan (2:4-7),
  // no leaven and no honey (2:11), the salt of the covenant (2:13) and the grain offering of the firstfruits, roasted, crushed, with oil and frankincense (2:14-16).
  // Cinematic interpretation (Scripture gives none of the pictures): the finished dwelling with the cloud at rest on it, the altar and its fire, the offering board, the bowl, the jug, the oven, the griddle, the pan, the loaves, the mortar, the salt, the sheaf, and who stands where.
  const D92 = {"ST": {"ARK": [4.0, 7.98], "TAB": [3.64, 8.95], "LAM": [4.36, 8.95], "INC": [4.0, 8.52], "BAS": [4.0, 9.62], "ALT": [4.0, 10.15], "VEIL": [4.0, 8.3]}, "DW": {"x": 4.0, "back": 7.7, "front": 9.2, "w": 1.0, "h": 0.62, "veil": 8.3}, "T": {"told": 1.0, "flour": 3.69, "oil": 5.45, "frank": 6.57, "brings": 9.54, "sons": 10.3, "handful": 13.38, "frank2": 16.0, "altar": 17.5, "rest": 20.34, "holy": 23.4, "fire": 24.8, "oven": 28.15, "griddle": 30.2, "pan": 31.05, "unleav": 31.87, "noleav": 34.2, "leaven": 37.4, "salt": 40.9, "covenant": 43.0, "first": 46.5, "roasted": 49.0, "crushed": 50.58, "priest": 54.2, "frank3": 56.8, "lord": 59.0}, "BP": [2.35, 10.75], "OVEN": [5.15, 11.05], "GRID": [5.8, 11.05], "PAN": [6.4, 11.05], "SHEAF": [4.75, 10.7]};
  const qn = x => Math.max(.001, x);
  const qmk = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; return m; };
  const qP = (par, sd, f, cast = true) => { const m = qmk(sd, f, cast); m.visible = false; par.add(m); return m; };
  const qG = (par, x = 0, y = 0, z = 0) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const VW = [];
  const KF = t => 0, KFL = t => 0, KD = t => 0;
  const qST = D92.ST, qDW = D92.DW, qT = D92.T;
  const qB = hC(4.0, 8.85) - .01;                                                         // the floor level of the dwelling
  const qWD = ['#8a6a3a', '#7e5e30', '#94743e'], qGD = '#e2b444', qGH = '#f0c850', qGM = '#d9a62e', qGB = '#e8bc4c', qBR = '#b8743a', qBRH = '#d98f48', qBRD = '#8a5428', qLIN = '#efe6d0', qLIND = '#d8cdb0';
  const qBL = '#3a5a9a', qPU = '#6a3a8a', qSC = '#b8362e', qVI = '#5a3a9a', qSV = '#b8bcc4';
  const qGlow = (x, y, z, s, col = '#ffe08a') => { const sp = spriteGlow(x, y, z, s, col, 0); sp.visible = false; g.add(sp); return sp; };
  const qSet = (sp, a) => { sp.visible = a > .012; sp.material.opacity = Math.max(0, a); };
  const qPop = (t, t0, d = .3) => 1 + .2 * Math.sin(Math.PI * clamp((t - t0) / d));
  const qFl = t => .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
  const qShow = (o, t, t0, t1, d = .35, s = 1) => { const u = smooth(t0, t0 + d, t) * (t < t1 ? 1 : 0); o.visible = u > .01; if (o.visible) o.scale.setScalar(qn(u * qPop(t, t0 + .08, d)) * s); return u; };
  const qGrow = (o, t, a, b) => { const u = smooth(a, b, t); o.visible = u > .01; o.scale.y = qn(u); return u; };
  const qI = nm => qST[nm];
  // ---------------- the dwelling: floor of linen, walls of gold boards on silver bases (the back, the west and the east wall), the roof of cloths (the front is open)
  const qDWc = [qDW.x, (qDW.back + qDW.front) / 2], qLEN = qDW.front - qDW.back, qHT = qDW.h;
  const qFloor = qmk(9002, b => { b.box(qLIN, [0, .004, 0], [qDW.w, .008, qLEN], [0, 0, 0], .008); b.box('#8a4a3a', [0, .0085, 0], [.34, .003, qLEN * .96], [0, 0, 0], .004); b.box('#3a5a6a', [0, .0095, 0], [.24, .002, qLEN * .96], [0, 0, 0], .003); }, false);
  qFloor.position.set(qDWc[0], qB, qDWc[1]); qFloor.visible = false; g.add(qFloor);
  const qBoards = (sd, n, alongX) => qmk(sd, b => { const L = alongX ? qDW.w : qLEN, w = L / n; for (let i = 0; i < n; i++) { const o = -L / 2 + w * (i + .5);
      b.box(i % 2 ? qGD : qGM, alongX ? [o, qHT / 2, 0] : [0, qHT / 2, o], alongX ? [w * .94, qHT, .024] : [.024, qHT, w * .94], [0, 0, 0], .018);
      b.box(qSV, alongX ? [o, .014, 0] : [0, .014, o], alongX ? [w, .03, .034] : [.034, .03, w], [0, 0, 0], .01); }
    b.box(qGH, alongX ? [0, qHT - .006, 0] : [0, qHT - .006, 0], alongX ? [qDW.w, .012, .03] : [.03, .012, qLEN], [0, 0, 0], .01); });
  const qWallB = qG(g, qDWc[0], qB - .02, qDW.back), qWallW = qG(g, qDW.x - qDW.w / 2, qB - .02, qDWc[1]), qWallE = qG(g, qDW.x + qDW.w / 2, qB - .02, qDWc[1]);
  qWallB.add(qBoards(9003, 10, true)); qWallW.add(qBoards(9004, 15, false)); qWallE.add(qBoards(9005, 15, false));
  [qWallB, qWallW, qWallE].forEach(o => { o.visible = false; });
  const qRf = qG(g, qDW.x, qB + qHT, qDW.back); qRf.visible = false;                       // the roof spreads from the back to the front (the origin is the back edge)
  qRf.add(qmk(9006, b => { b.box('#3e322a', [0, .012, qLEN / 2 + .06], [qDW.w + .14, .014, qLEN + .12], [0, 0, 0], .012); b.box('#4a3a7a', [0, -.004, qLEN / 2 + .02], [qDW.w + .02, .012, qLEN + .03], [0, 0, 0], .01);
    b.box('#8a3a2a', [0, .022, qLEN / 2 + .06], [qDW.w + .14, .006, .24], [0, 0, 0], .01); for (const sx of [-1, 1]) b.box('#5a3e22', [sx * (qDW.w / 2 + .05), .002, qLEN / 2 + .06], [.012, .024, qLEN + .12], [0, 0, 0], .01); b.box('#5a4a38', [0, -.018, qLEN + .1], [qDW.w + .1, .02, .014], [0, 0, 0], .01); }));
  // ---------------- the four posts of the veil (40:3), the veil that is hung on them later (40:21)
  const qVZ = qI('VEIL')[1], qPX = [-.42, -.14, .14, .42];
  const qVP = qG(g, qDW.x, qB, qVZ); qVP.visible = false;
  qVP.add(qmk(9007, b => { for (const x of qPX) { b.box(qGD, [x, qHT * .46, 0], [.026, qHT * .92, .026], [0, 0, 0], .015); b.add(G.cyl6, qSV, [x, .014, 0], [.03, .028, .03], [0, 0, 0], .01); b.add(G.ico0, qGH, [x, qHT * .93, 0], [.02, .02, .02], [0, 0, 0], .01); }
    b.box(qGM, [0, qHT * .93, 0], [.9, .012, .012], [0, 0, 0], .01); }));
  const qVl = qG(g, qDW.x, qB + qHT * .93, qVZ + .02); qVl.visible = false;
  qVl.add(qmk(9008, b => { const H = qHT * .88; [qBL, qPU, qSC].forEach((c, k) => b.box(c, [-.31 + .31 * k, -H / 2, 0], [.3, H, .008], [0, 0, 0], .012));
    for (const x of [-.31, 0, .31]) { b.add(G.ico0, qGD, [x, -H * .45, .006], [.05, .035, .008], [0, 0, 0], .01); b.add(G.ico0, qGH, [x, -H * .72, .006], [.036, .026, .008], [0, 0, 0], .01); }
    b.box(qGD, [0, -H + .004, .004], [.93, .008, .01], [0, 0, 0], .01); }));
  // ---------------- the ark of the covenant (40:3, 40:20-21): a body and a lid with its two cherubim; at 26.9 the lid slides aside, the tablets go in, the lid returns
  const qAK = qI('ARK'), qAS = 1.6;
  const qArk = qG(g, qAK[0], qB + .012, qAK[1]); qArk.visible = false;
  qArk.add(qmk(9010, b => { b.box(qGD, [0, .052, 0], [.15, .09, .092], [0, 0, 0], .02); b.box(qGH, [0, .056, .0465], [.138, .05, .002], [0, 0, 0], .01);
    for (const sz of [-1, 1]) b.box(qGD, [0, .06, sz * .062], [.3, .008, .008], [0, 0, 0], .02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cyl6, qGH, [sx * .06, .056, sz * .052], [.011, .006, .011], [Math.PI / 2, 0, 0], .01); }));
  const qLid = qG(qArk, 0, 0, 0);
  qLid.add(qmk(9011, b => { b.box(qGM, [0, .098, 0], [.162, .012, .104], [0, 0, 0], .02); b.box(qGB, [0, .105, 0], [.15, .006, .092], [0, 0, 0], .015);
    for (const sx of [-1, 1]) { b.add(G.cylT, qGB, [sx * .056, .108, 0], [.018, .046, .018], [0, 0, 0], .02); b.add(G.ico0, qGH, [sx * .056, .158, 0], [.017, .017, .017], [0, 0, 0], .01); b.box(qGD, [sx * .056, .146, -.03], [.034, .005, .03], [-.5, 0, sx * .3], .02); b.box(qGD, [sx * .056, .146, .03], [.034, .005, .03], [.5, 0, sx * -.3], .02); } }));
  const qTab = qG(qArk, 0, .34, 0); qTab.visible = false;
  qTab.add(qmk(9012, b => { for (const sx of [-1, 1]) { b.box('#d4cab6', [sx * .034, 0, 0], [.056, .074, .011], [0, 0, 0], .015); b.add(G.ico0, '#d4cab6', [sx * .034, .037, 0], [.028, .018, .0055], [0, 0, 0], .01);
      for (let i = 0; i < 4; i++) b.box('#8a8272', [sx * .034, .024 - .014 * i, .0062], [.036, .003, .001], [0, 0, 0], .002); } }));
  const qAkGl = qGlow(qAK[0], qB + .16, qAK[1] + .06, .5, '#ffe08a');
  // ---------------- the table (40:4, 40:22-23), the lampstand (40:4, 40:24-25), the altar of incense (40:5, 40:26-27)
  const qTBp = qI('TAB'), qLPp = qI('LAM'), qINp = qI('INC');
  const qTb = qG(g, qTBp[0], qB + .012, qTBp[1]); qTb.visible = false;
  qTb.add(qmk(9020, b => { b.box(qGB, [0, .125, 0], [.2, .012, .11], [0, 0, 0], .02); b.box(qGH, [0, .1325, 0], [.18, .004, .09], [0, 0, 0], .01); b.box(qGM, [0, .119, .058], [.206, .014, .006], [0, 0, 0], .02);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box(qGD, [sx * .088, .0625, sz * .045], [.014, .125, .014], [0, 0, 0], .02);
    for (const [x, z] of [[-.06, .03], [.06, .03]]) b.add(G.cylT, qGD, [x, .14, z], [.01, .022, .01], [0, 0, 0], .01); }));
  const qBrd = [];                                                                    // the bread: two piles of six loaves
  for (const [pi, px] of [[0, -.05], [1, .05]]) for (let k = 0; k < 6; k++) qBrd.push({ m: qP(qTb, 9021 + pi * 6 + k, b => { b.add(G.cyl6, k % 2 ? '#d8b878' : '#e4c484', [px, .141 + .0072 * k, -.01], [.036, .0066, .028], [0, .3 * k, 0], .012); }), t: 31.95 + .055 * (pi * 6 + k) });
  const qLp = qG(g, qLPp[0], qB + .012, qLPp[1]); qLp.visible = false;
  qLp.add(qmk(9040, b => { b.add(G.cyl6, qGD, [0, 0, 0], [.04, .01, .04], [0, 0, 0], .01); b.add(G.cylT, qGH, [0, .01, 0], [.03, .02, .03], [0, 0, 0], .01); b.add(G.cyl6, qGD, [0, .03, 0], [.0085, .17, .0085], [0, 0, 0], .01);
    for (const [y, w] of [[.085, .07], [.1, .14], [.115, .21]]) { b.box(qGD, [0, y, 0], [w, .008, .008], [0, 0, 0], .01); for (const s of [-1, 1]) b.box(qGD, [s * w / 2, (y + .2) / 2, 0], [.007, .2 - y, .007], [0, 0, 0], .01); }
    for (const x of [-.105, -.07, -.035, 0, .035, .07, .105]) { b.add(G.cyl6, qGB, [x, .2, 0], [.011, .008, .011], [0, 0, 0], .01); b.add(G.ico0, '#f6dcdc', [x, .192, 0], [.008, .006, .008], [0, 0, 0], .02); } }));
  const qLS = 1.4, qLX = [-.105, -.07, -.035, 0, .035, .07, .105];
  const qFlm = qLX.map((x, k) => ({ m: qP(qLp, 9041 + k, b => b.add(G.ico0, '#fff0b8', [x, .212, 0], [.0052, .013, .0052], [0, 0, 0], .01), false), gl: qGlow(qLPp[0] + x * qLS, qB + .012 + .222 * qLS, qLPp[1] + .02, .075, '#ffd890'), t: 33.33 + .055 * k, x }));
  const qLmGl = qGlow(qLPp[0], qB + .012 + .17 * qLS, qLPp[1] + .03, .5, '#ffd890');
  const qIn = qG(g, qINp[0], qB + .012, qINp[1]); qIn.visible = false;
  qIn.add(qmk(9050, b => { b.box(qGD, [0, .07, 0], [.07, .14, .07], [0, 0, 0], .02); b.box(qGH, [0, .1, .0355], [.064, .028, .001], [0, 0, 0], .01); b.box(qGM, [0, .146, 0], [.086, .012, .086], [0, 0, 0], .02); b.box(qGB, [0, .154, 0], [.062, .006, .062], [0, 0, 0], .01);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cone5, qGB, [sx * .036, .152, sz * .036], [.012, .042, .012], [0, 0, 0], .02); for (const sx of [-1, 1]) b.add(G.cyl6, qGH, [sx * .037, .1, 0], [.012, .005, .012], [0, 0, Math.PI / 2], .01); }));
  const qInS = 1.6, qSmk = Array.from({ length: 7 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e6ddd0', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 7, dx: .008 * Math.sin(k * 2.3) }; });
  const qInGl = qGlow(qINp[0], qB + .012 + .16 * qInS, qINp[1] + .03, .34, '#ffd890');
  // ---------------- the altar of burnt offering before the entrance (40:6) and the basin with water between the tent and the altar (40:7)
  const qALp = qI('ALT'), qBSp = qI('BAS'), qALS = 2.4, qBSS = 1.5, qALy = hC(qALp[0], qALp[1]), qBSy = hC(qBSp[0], qBSp[1]);
  const qAl = qG(g, qALp[0], qALy, qALp[1]); qAl.visible = false;
  qAl.add(qmk(9060, b => { b.box(qWD[0], [0, .045, 0], [.14, .09, .14], [0, 0, 0], .03); for (const [x, z, sx, sz] of [[0, .0725, .146, .005], [0, -.0725, .146, .005], [.0725, 0, .005, .146], [-.0725, 0, .005, .146]]) b.box(qBRH, [x, .045, z], [sx, .06, sz], [0, 0, 0], .02);
    b.box(qBR, [0, .092, 0], [.15, .01, .15], [0, 0, 0], .02); b.box('#3a2a1c', [0, .098, 0], [.12, .004, .12], [0, 0, 0], .01); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cone5, qBRH, [sx * .072, .092, sz * .072], [.014, .04, .014], [sz * .12, 0, -sx * .12], .02); }));
  const qBs = qG(g, qBSp[0], qBSy, qBSp[1]); qBs.visible = false;
  qBs.add(qmk(9061, b => { b.add(G.cylT, qBR, [0, 0, 0], [.056, .014, .056], [0, .2, 0], .02); b.add(G.cyl6, qBRD, [0, .012, 0], [.03, .07, .03], [0, 0, 0], .015); b.add(G.cylT, qBRH, [0, .078, 0], [.1, .042, .1], [0, 0, 0], .02); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; b.box(qBR, [.094 * Math.cos(a), .105, .094 * Math.sin(a)], [.03, .014, .016], [0, -a, 0], .01); } }));
  const qWt = qP(qBs, 9062, b => b.add(G.cyl6, '#7fb4c4', [0, 0, 0], [.092, .004, .092], [0, 0, 0], .006), false);
  const qAlGl = qGlow(qALp[0], qALy + .12 * qALS, qALp[1] + .05, .6, '#ffc080'), qBsGl = qGlow(qBSp[0], qBSy + .12 * qBSS, qBSp[1] + .03, .4, '#ffc890');
  const qDwGl = qGlow(qDW.x, qB + .3, qDW.front - .05, 1.1, '#ffd890');
  // ---------------- the cloud (40:34-38): a low cluster of puffs; it comes down on the dwelling, rests, lifts, and stands over it; the glory of the LORD: light that fills the dwelling and rises through the cloud
  const qCm = lam.clone(); qCm.emissive = new THREE.Color('#5a544c'); qCm.transparent = true;
  const qCl = new THREE.Group(); qCl.visible = false; g.add(qCl);
  { const b = new GB(rng(9100)); const r = rng(9101); for (let i = 0; i < 17; i++) { const a = i * 2.4 + r() * .6, rr = Math.sqrt((i + .5) / 17) * .74, x = Math.cos(a) * rr * .9, z = Math.sin(a) * rr * 1.1, hgt = (1 - rr / .74) * .22 + r() * .05, s = .17 + .12 * (1 - rr / .74) + .05 * r();
      b.add(G.ico1, i % 3 ? '#d8ccb8' : '#c9bda9', [x, hgt, z], [s * 1.2, s * .8, s * 1.2], [r() * 3, r() * 3, 0], .03); }
    const m = new THREE.Mesh(b.build(), qCm); m.castShadow = false; m.receiveShadow = false; qCl.add(m); }
  const qSh = shaft(1.0, .28, .46, [1, .86, .5], 1, .35); qSh.position.set(qDW.x, qB + qHT - .1, qDWc[1]); qSh.visible = false; g.add(qSh);
  const qGl = [qGlow(qDW.x, qB + .32, qDWc[1], 1.5, '#ffd890'), qGlow(qDW.x, qB + .3, qDW.front, .9, '#ffe4b0'), qGlow(qDW.x, qB + qHT + .1, qDWc[1], 1.3, '#ffdc9c'), qGlow(qDW.x, qB + .35, qDW.back + .3, .7, '#ffe8c0')];
  // ---------------- Leviticus 2 (2:1-16): the grain offering: the offering board with the bowl of fine flour, the oil and the frankincense; the handful taken as a token portion and laid on the altar; the oven, the griddle and the pan; the flat loaves; the leaven and the honey that are set aside;
  // the salt; the sheaf of the new grain, the roasted ears and the mortar (the firstfruits, 2:14-16). The dwelling stands finished with the cloud resting on it, as in Episode 91; nothing of this block is in the verses as a picture: the board, the bowl, the jug, the loaves, the oven,
  // the griddle, the pan, the mortar, the salt and the sheaf are cinematic interpretation (the verses give the flour, the oil, the frankincense, the forms of baking, the salt, the new grain and the token portion).
  const qAX = qALp[0], qAZ = qALp[1], qALtop = qALy + .1 * qALS + .004;                                // the top of the altar of burnt offering
  const qBPp = D92.BP, qOVp = D92.OVEN, qGRp = D92.GRID, qPNp = D92.PAN, qSHp = D92.SHEAF;
  const qBY = hC(qBPp[0], qBPp[1]), qBT = qBY + .205;                                                 // the board and its top
  const qBdM = qmk(9301, b => { b.box('#8a8272', [0, .185, 0], [.64, .04, .36], [0, 0, 0], .006); b.box('#efe6d0', [0, .209, 0], [.58, .008, .3], [0, 0, 0], .002);
    for (const x of [-.27, .27]) for (const z of [-.13, .13]) b.box('#7a7262', [x, .083, z], [.06, .166, .06], [0, 0, 0], .004); });
  qBdM.position.set(qBPp[0], qBY, qBPp[1]); qBdM.visible = false; g.add(qBdM);
  // the bowl of flour (2:1): a wooden bowl, the mound of fine flour, the oil on it, the frankincense on top
  const qBw = qG(g, 0, 0, 0); qBw.visible = false;
  qBw.add(qmk(9302, b => { b.add(G.cylT, '#8a6a3a', [0, .055, 0], [.085, .055, .085], [Math.PI, 0, 0], .004); b.add(G.cyl6, '#6a4a28', [0, .05, 0], [.078, .006, .078], [0, 0, 0], .002); }));
  const qMound = qP(qBw, 9303, b => b.add(G.ico1, '#f4ecd6', [0, 0, 0], [.07, .036, .07], [0, 0, 0], .004), false); qMound.position.y = .052;
  const qOilF = qP(qBw, 9304, b => { b.add(G.cyl6, '#e2b434', [0, 0, 0], [.05, .004, .05], [0, 0, 0], .002); b.add(G.ico0, '#e8c04c', [.02, .004, -.012], [.016, .008, .016], [0, 0, 0], .002); }, false); qOilF.position.y = .084;
  const qFrk = qP(qBw, 9305, b => { [[0, 0, 0, .018, '#efe2a8'], [.02, 0, .008, .014, '#e0cf8c'], [-.016, .002, .012, .013, '#f5ebbc'], [.004, .012, -.012, .014, '#e8d89a'], [-.012, .014, -.004, .012, '#efe2a8'], [.012, .016, .01, .011, '#f2e6b0']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .004)); }, false); qFrk.position.y = .09;
  // the dish of frankincense (2:1) on the board; the jug of oil; the sieve
  const qFrD = qG(g, 0, 0, 0); qFrD.visible = false;
  qFrD.add(qmk(9306, b => { b.add(G.cyl6, '#a8a090', [0, 0, 0], [.05, .014, .05], [0, 0, 0], .003); b.add(G.cyl6, '#8a8478', [0, .014, 0], [.04, .004, .04], [0, 0, 0], .002); }));
  const qFrDh = qP(qFrD, 9307, b => { [[0, 0, 0, .026, '#efe2a8'], [.022, 0, .01, .02, '#e0cf8c'], [-.018, 0, .012, .018, '#f5ebbc'], [.004, .016, -.012, .02, '#e8d89a'], [-.012, .018, 0, .016, '#efe2a8']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .004)); }, false); qFrDh.position.y = .028;
  const qJug = mkJarP(); qJug.scale.setScalar(.65);
  const qOilS = qmk(9308, b => b.box('#e8bc3c', [0, .5, 0], [.007, 1, .007], [0, 0, 0], .001), false); qOilS.visible = false; g.add(qOilS);
  const qFlS = qmk(9309, b => b.box('#f6f0e0', [0, .5, 0], [.006, 1, .006], [0, 0, 0], .001), false); qFlS.visible = false; g.add(qFlS);
  const qSv = qmk(9310, b => { b.add(G.cylT, '#8a6a3a', [0, .02, 0], [.07, .02, .07], [Math.PI, 0, 0], .003); b.add(G.cyl6, '#c8b890', [0, .01, 0], [.058, .004, .058], [0, 0, 0], .002); }, false); qSv.visible = false; g.add(qSv);
  // the token portion (2:2): a handful of the flour and the oil, the frankincense on it (carried in the hand of the priest, laid on the altar, burned)
  const qTk = qG(g, 0, 0, 0); qTk.visible = false;
  qTk.add(qmk(9311, b => { b.add(G.ico1, '#f0e6cc', [0, 0, 0], [.034, .02, .034], [0, 0, 0], .004); b.add(G.cyl6, '#e2b434', [0, .016, 0], [.022, .003, .022], [0, 0, 0], .001); }, false));
  const qTkF = qP(qTk, 9312, b => { [[0, 0, 0, .014, '#efe2a8'], [.014, 0, .006, .011, '#e0cf8c'], [-.012, .002, .008, .011, '#f5ebbc'], [.003, .01, -.008, .011, '#e8d89a']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .003)); }, false); qTkF.position.y = .022;
  const qTkG = qGlow(0, 0, 0, .16, '#ffe8b0');
  const qTkA = qmk(9313, b => { b.add(G.ico1, '#d8c8a0', [0, 0, 0], [.036, .02, .036], [0, 0, 0], .004); b.add(G.ico0, '#e8d890', [0, .016, 0], [.018, .012, .018], [0, 0, 0], .003); }, false); qTkA.position.set(qAX, qALtop + .014, qAZ); qTkA.visible = false; g.add(qTkA);
  const qTkE = qmk(9314, b => { b.add(G.ico1, '#4a3a2c', [0, 0, 0], [.03, .014, .03], [0, 0, 0], .004); }, false); qTkE.position.set(qAX, qALtop + .008, qAZ); qTkE.visible = false; g.add(qTkE);
  const qFSp = [0, 1, 2, 3, 4, 5, 6, 7].map(k => { const m = qmk(9330 + k, b => b.add(G.ico0, k % 2 ? '#f6e6a0' : '#ffd878', [0, 0, 0], [.009, .009, .009], [0, 0, 0], .001), false); m.visible = false; g.add(m); return m; });
  // the oven, the griddle and the pan (2:4-7) in a row east of the altar: the clay oven with its mouth to the camera, the iron griddle on stones, the shallow pan on stones; embers under each
  const qOvY = hC(qOVp[0], qOVp[1]), qGrY = hC(qGRp[0], qGRp[1]), qPnY = hC(qPNp[0], qPNp[1]);
  const qOvM = qmk(9315, b => { b.add(G.ico1, '#b8784a', [0, .06, 0], [.17, .15, .16], [0, 0, 0], .012); b.add(G.ico0, '#a8683c', [.08, .03, .09], [.07, .05, .06], [0, 0, 0], .01); b.add(G.ico0, '#a8683c', [-.09, .03, .08], [.07, .05, .06], [0, 0, 0], .01);
    b.box('#2a1a10', [0, .07, .14], [.1, .085, .05], [0, 0, 0], .003); b.box('#8a5a34', [0, .12, .15], [.13, .018, .06], [0, 0, 0], .003); b.box('#7a5028', [0, .026, .15], [.12, .014, .06], [0, 0, 0], .003); });
  qOvM.position.set(qOVp[0], qOvY, qOVp[1]); qOvM.visible = false; g.add(qOvM);
  const qGrM = qmk(9316, b => { for (const [x, z] of [[-.07, -.05], [.07, -.05], [0, .08]]) b.add(G.ico0, '#8a8478', [x, .03, z], [.045, .035, .045], [x * 30, 1, 0], .01);
    b.add(G.cyl6, '#4a4a50', [0, .06, 0], [.115, .01, .115], [0, 0, 0], .004); b.add(G.cyl6, '#5a5a62', [0, .07, 0], [.1, .004, .1], [0, 0, 0], .002); b.box('#3a3028', [.15, .075, .02], [.1, .014, .014], [0, 0, 0], .002); });
  qGrM.position.set(qGRp[0], qGrY, qGRp[1]); qGrM.visible = false; g.add(qGrM);
  const qPnM = qmk(9317, b => { for (const [x, z] of [[-.07, -.04], [.07, -.04], [0, .075]]) b.add(G.ico0, '#8a8478', [x, .028, z], [.04, .032, .04], [x * 30, 1, 0], .01);
    b.add(G.cylT, '#5a4a40', [0, .092, 0], [.1, .036, .1], [Math.PI, 0, 0], .004); b.add(G.cyl6, '#d8a830', [0, .086, 0], [.082, .004, .082], [0, 0, 0], .002); b.box('#4a3a30', [.15, .075, 0], [.1, .014, .016], [0, 0, 0], .002); });
  qPnM.position.set(qPNp[0], qPnY, qPNp[1]); qPnM.visible = false; g.add(qPnM);
  const qMoM = qmk(9318, b => { b.add(G.cylT, '#a8a090', [0, .1, 0], [.085, .1, .085], [Math.PI, 0, 0], .004); b.add(G.cyl6, '#6a645a', [0, .092, 0], [.07, .01, .07], [0, 0, 0], .002); b.add(G.cyl6, '#8a8478', [0, 0, 0], [.05, .02, .05], [0, 0, 0], .003); });
  qMoM.position.set(qPNp[0], qPnY, qPNp[1]); qMoM.visible = false; g.add(qMoM);
  const qMoG = qP(qMoM, 9319, b => { b.add(G.ico1, '#e0c070', [0, 0, 0], [.05, .016, .05], [0, 0, 0], .006); b.add(G.ico0, '#d8b45c', [.02, .008, .01], [.02, .01, .02], [0, 0, 0], .004); }, false); qMoG.position.y = .098;
  const qMoFr = qP(qMoM, 9320, b => { [[0, 0, 0, .014, '#efe2a8'], [.016, 0, .008, .011, '#e0cf8c'], [-.014, 0, .01, .011, '#f5ebbc'], [.004, .01, -.008, .012, '#e8d89a']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .003)); }, false); qMoFr.position.y = .112;
  const qPst = qmk(9321, b => { b.add(G.cyl6, '#8a6a3a', [0, 0, 0], [.014, .2, .014], [0, 0, 0], .003); b.add(G.ico0, '#7a5a30', [0, .005, 0], [.026, .026, .026], [0, 0, 0], .002); }, false); qPst.visible = false; g.add(qPst);
  const qOvGl = qGlow(qOVp[0], qOvY + .075, qOVp[1] + .15, .34, '#ff8a40'), qGrGl = qGlow(qGRp[0], qGrY + .035, qGRp[1], .3, '#ff9a50'), qPnGl = qGlow(qPNp[0], qPnY + .03, qPNp[1], .28, '#ff9a50');
  // the flat loaves (2:4-5): seven discs: the oven, the griddle, the pan, and four on the board
  const qLf = [0, 1, 2, 3, 4, 5, 6].map(k => { const m = qmk(9340 + k, b => { b.add(G.cyl6, k % 2 ? '#d9b878' : '#d2ac6c', [0, 0, 0], [.056, .008, .056], [0, k, 0], .008); b.add(G.cyl6, '#c08c48', [0, .008, 0], [.044, .003, .044], [0, k * 2, 0], .005);
    b.add(G.ico0, '#b27c3a', [.018, .01, .01], [.01, .004, .01], [0, 0, 0], .002); b.add(G.ico0, '#b27c3a', [-.016, .01, -.012], [.009, .004, .009], [0, 0, 0], .002); }, false); m.visible = false; g.add(m); return m; });
  // the leaven (2:11): a bowl of risen dough; the honey: a jar with a golden drip; set aside at the east end of the board
  const qLev = qG(g, 0, 0, 0); qLev.visible = false;
  qLev.add(qmk(9322, b => { b.add(G.cylT, '#c9a878', [0, .06, 0], [.075, .06, .075], [Math.PI, 0, 0], .004); b.add(G.ico1, '#efe6d0', [0, .066, 0], [.074, .056, .074], [0, 0, 0], .006); b.add(G.ico0, '#e8dcc0', [.03, .1, .01], [.02, .016, .02], [0, 0, 0], .003); b.add(G.ico0, '#e8dcc0', [-.026, .098, -.018], [.018, .014, .018], [0, 0, 0], .003); }));
  const qHny = qG(g, 0, 0, 0); qHny.visible = false;
  qHny.add(qmk(9323, b => { b.add(G.cylT, '#b8702e', [0, 0, 0], [.05, .1, .05], [0, 0, 0], .008); b.add(G.cyl6, '#c8903a', [0, .1, 0], [.03, .022, .03], [0, 0, 0], .004); b.add(G.ico0, '#e0a020', [.026, .06, .03], [.012, .02, .008], [0, 0, 0], .002); b.add(G.cyl6, '#e0a020', [0, .124, 0], [.026, .004, .026], [0, 0, 0], .001); }));
  // the salt (2:13): a small stone dish with a white heap, the grains that fall
  const qSa = qG(g, 0, 0, 0); qSa.visible = false;
  qSa.add(qmk(9324, b => { b.add(G.cyl6, '#a8a090', [0, 0, 0], [.05, .014, .05], [0, 0, 0], .003); [[0, 0, 0, .03], [.02, 0, .01, .02], [-.016, 0, .012, .018], [.002, .014, -.01, .02]].forEach(([x, y, z, s]) => b.add(G.ico0, '#f6f7fb', [x, .02 + y, z], [s, s * .75, s], [x * 30, 0, 0], .004)); }));
  const qSG = [0, 1, 2, 3, 4, 5, 6, 7].map(k => { const m = qmk(9350 + k, b => b.add(G.ico0, '#ffffff', [0, 0, 0], [.006, .006, .006], [0, 0, 0], .001), false); m.visible = false; g.add(m); return m; });
  // the new grain (2:14): the sheaf standing east of the altar, the sheaf in the arms of the man, the ears on the griddle (fresh, then roasted), the smoke of the roasting
  const mkSheaf = sd => { const gr = new THREE.Group(), r = rng(sd), b = new GB(r);
    for (let k = 0; k < 15; k++) { const a = k * 2.4 + r() * .5, rr = .018 + .02 * r(), lean = .12 + .1 * r(), x = Math.cos(a) * rr, z = Math.sin(a) * rr, h = .3 + .08 * r();
      b.box(k % 2 ? '#d8b050' : '#c9a040', [x * 1.3, h / 2, z * 1.3], [.007, h, .007], [Math.sin(a) * lean, 0, -Math.cos(a) * lean], .004);
      b.add(G.ico0, k % 3 ? '#e0c068' : '#d4a850', [x * 2 + Math.cos(a) * lean * h * .8, h + .006, z * 2 + Math.sin(a) * lean * h * .8], [.011, .03, .011], [0, 0, 0], .005); }
    b.box('#8a6a3a', [0, .13, 0], [.06, .018, .06], [0, 0, 0], .002); b.add(G.ico0, '#c9a040', [0, .02, 0], [.04, .03, .04], [0, 0, 0], .004);
    gr.add(new THREE.Mesh(b.build(), lam)); gr.visible = false; g.add(gr); return gr; };
  const qSheaf = mkSheaf(9360); qSheaf.position.set(qSHp[0], hC(qSHp[0], qSHp[1]), qSHp[1]); qSheaf.rotation.z = .1;
  const qSheaf2 = mkSheaf(9361);
  const mkEars = (sd, c1, c2) => { const gr = new THREE.Group(), r = rng(sd), b = new GB(r); for (let k = 0; k < 6; k++) { const x = -.07 + .028 * k + .004 * r(), z = -.03 + .02 * (k % 3), a = .3 * (r() - .5);
      b.box('#c9a040', [x, 0, z], [.006, .006, .09], [0, a, 0], .003); b.add(G.ico0, k % 2 ? c1 : c2, [x, .004, z - .03], [.011, .008, .032], [0, a, 0], .004); }
    gr.add(new THREE.Mesh(b.build(), lam)); gr.visible = false; g.add(gr); return gr; };
  const qEaF = mkEars(9362, '#e0c068', '#d4b050'), qEaR = mkEars(9363, '#a8742a', '#98642a');
  qEaF.position.set(qGRp[0], qGrY + .082, qGRp[1]); qEaR.position.copy(qEaF.position);
  const qGS = Array.from({ length: 9 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#d8d0c4', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 9, a: k * 2.39 }; });
  const qHoly = qGlow(0, 0, 0, .5, '#fff0c8');
  // the flames of the altar (the fire is kept: 6:9-13 is told later): seven tongues, the glow, the pool of light, the smoke
  const qWood = qmk(9201, b => { const cols = ['#7a5a38', '#6a4a2c', '#8a6a42', '#5e4228'];
    for (let i = 0; i < 4; i++) b.box(cols[i], [0, .018, -.105 + .07 * i], [.3, .034, .04], [0, 0, 0], .01);
    for (let i = 0; i < 3; i++) b.box(cols[(i + 1) % 4], [-.085 + .085 * i, .05, 0], [.04, .034, .27], [0, 0, 0], .01);
    for (let i = 0; i < 3; i++) b.box(cols[(i + 2) % 4], [0, .082, -.07 + .07 * i], [.26, .032, .038], [0, 0, 0], .01);
    b.box(cols[0], [.03, .112, 0], [.04, .03, .22], [0, .2, 0], .01); });
  qWood.position.set(qAX, qALtop, qAZ); qWood.visible = false; g.add(qWood);
  const qFA = new THREE.Group(); qFA.visible = false; qFA.position.set(qAX, qALtop + .1, qAZ); g.add(qFA);
  const qFT = [[-.09, 0, .05, '#ff8a30'], [.08, 0, .05, '#ff9a40'], [0, .02, .068, '#ffa848'], [-.04, .06, .05, '#ffc060'], [.05, .07, .045, '#ffc868'], [0, .13, .04, '#ffe090'], [0, .03, .036, '#fff0b0']].map(([x, y, s, c], k) => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.userData = { x, y, s, k }; qFA.add(m); return m; });
  const qAFg = [qGlow(qAX, qALtop + .2, qAZ, .8, '#ff9a50'), qGlow(qAX, qALtop + .3, qAZ, .52, '#ffd890'), qGlow(qAX, qALtop + .1, qAZ + .02, 1.5, '#ff8a40')];
  const qAPool = pool(1.5, '#ff9a50', 0); qAPool.position.set(qAX, hC(qAX, qAZ) + .01, qAZ); qAPool.visible = false; g.add(qAPool);
  const qSmP = Array.from({ length: 22 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e0d2c0', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 22, a: k * 2.39 }; });
  const qAcc = qGlow(0, 0, 0, .5, '#ffe090');
  // the fire (the altar) and the glory (the tent) share one light: gold at the door of the tent before the token is burned, orange at the altar after it
  const qK1 = t => ON(t, 17.6, 18.5, 21.0, 25.0), qK2 = t => smooth(54.6, 55.8, t);                  // the first token portion on the altar (2:2) and the token portion of the new grain (2:16)
  const qFire = t => Math.min(1, .3 + .22 * qK1(t) + .36 * qK2(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo92 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets of the earlier episodes)
    const fl = qFl(t), fk = qFire(t), bf = .3 * qK1(t) + .6 * ON(t, 54.7, 55.6, 58.5, 62.0);
    // ---- the dwelling stands finished (Exodus 40:33) with its furnishings
    qFloor.visible = true; qFloor.scale.set(1, 1, 1); [qWallB, qWallW, qWallE].forEach(o => { o.visible = true; o.scale.y = 1; }); qRf.visible = true; qRf.scale.z = 1; qVP.visible = true; qVP.scale.y = 1; qVl.visible = true; qVl.scale.y = 1;
    qArk.visible = true; qArk.scale.setScalar(qAS); qLid.position.set(0, 0, 0); qTab.visible = false; qSet(qAkGl, .2 * fl);
    qTb.visible = true; qTb.scale.setScalar(1.5); qBrd.forEach(o => { o.m.visible = true; });
    qLp.visible = true; qLp.scale.setScalar(qLS); qFlm.forEach((o, k) => { o.m.visible = true; o.m.scale.set(1 + .12 * Math.sin(t * 17 + k * 2), 1 + .25 * Math.sin(t * 13 + k), 1); qSet(o.gl, .5 + .2 * Math.sin(t * 15 + k * 1.7)); }); qSet(qLmGl, .5 * fl);
    qIn.visible = true; qIn.scale.setScalar(qInS);
    qSmk.forEach((o, k) => { const q = ((t * .45 + o.ph) % 1 + 1) % 1, y = qB + .012 + (.17 + .3 * q) * qInS * .9; o.m.visible = true; o.m.position.set(qINp[0] + o.dx + .04 * q * Math.sin(k * 1.9 + t), y, qINp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .034 * q); o.m.material.opacity = .5 * Math.sin(Math.PI * q); });
    qSet(qInGl, .32 * fl);
    qAl.visible = true; qAl.scale.setScalar(qALS); qBs.visible = true; qBs.scale.setScalar(qBSS); qWt.visible = true; qWt.position.y = .107; qWt.scale.set(1, 1, 1);
    qSet(qBsGl, .12 * fl); qSet(qDwGl, (.3 + .5 * ON(t, .6, 1.2, 4.4, 5.6)) * fl);
    // ---- the wood and the fire of the altar (kept burning from the earlier offerings), the flames, the glow and the light of the fire
    { qWood.visible = true; qWood.scale.set(1, 1, 1); qFA.visible = fk > .01; const h = (.35 + .65 * fk) * (1 + .45 * bf);
      qFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * h * f2 * (d.y > .1 ? .8 : 1);
        m.scale.set(d.s * f1 * qn(fk), qn(sy * fk), d.s * f1 * qn(fk)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * fk * .8, k % 2 ? .04 : -.03); });
      qAFg.forEach((sp, k) => qSet(sp, fk * (.32 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .45 : 1) * (1 + .3 * bf)));
      qAPool.visible = fk > .01; qAPool.material.opacity = .3 * fk * fl * (1 + .3 * bf);
      qSet(qAlGl, (.1 + .35 * fk) * fl); }
    // ---- the smoke: a thin thread from the altar all through, thicker after each token portion; it rises to the cloud over the tent
    { const ks = .3 + .3 * qK1(t) + .45 * qK2(t), y0 = qALtop + .1, y1 = qB + qHT + .09, z0 = qAZ - .02, z1 = qDW.front - .1;
      qSmP.forEach((o, k) => { const q = qSmkP(t, k), e = .65 * q + .35 * q * q * (3 - 2 * q), sw = .05 * Math.sin(o.a + t * .7 + q * 4) * (.3 + q); o.m.visible = ks > .02;
        o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e)); o.m.scale.setScalar(.03 + .05 * q * (1 + ks)); o.m.material.opacity = .62 * ks * Math.sin(Math.PI * q); }); }
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at "the LORD told Moses" (2:1), at the token portion (2:2) and in the last picture (2:16)
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 17.4, 18.6, 21.0, 23.0) + .6 * ON(t, 54.8, 56.5, 63, 64) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) at first, the fire (orange at the altar) after the token portions
      const kf = Math.max(qK1(t), qK2(t)); fireL.color.setRGB(1, .55 + .3 * (1 - kf), .22 + .33 * (1 - kf)); fireL.position.set(qAX, qALtop + .5, qAZ + .1);
      fireL.intensity = (.55 * fk + 1.2 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * (1 - kf) * .5; }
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
    { const LF = [[0.0, 4.0, 1.0, 10.6, 1.2], [1.3, 3.9, 0.8, 10.4, 1.3], [2.55, 4.7, 0.9, 11.5, 1.4], [3.65, 2.6, 0.7, 11.3, 1.5], [5.0, 2.6, 0.7, 11.3, 1.5], [6.5, 2.6, 0.7, 11.3, 1.5], [9.1, 2.9, 0.9, 11.4, 1.5], [10.25, 4.0, 1.0, 11.0, 1.5], [12.65, 3.55, 0.8, 10.9, 1.5], [15.85, 3.55, 0.8, 10.9, 1.5], [17.4, 4.0, 0.9, 10.9, 1.2], [20.1, 3.8, 0.9, 11.0, 1.4], [23.05, 4.4, 0.9, 11.0, 1.5], [24.4, 4.0, 0.8, 10.8, 0.8], [27.55, 5.15, 0.6, 11.5, 1.5], [29.5, 5.8, 0.6, 11.5, 1.5], [30.75, 6.4, 0.6, 11.5, 1.5], [31.8, 2.6, 0.7, 11.3, 1.5], [33.9, 2.6, 0.7, 11.3, 1.5], [36.45, 2.6, 0.7, 11.3, 1.5], [39.4, 2.6, 0.7, 11.3, 1.5], [42.15, 3.3, 0.8, 11.2, 1.4], [45.9, 5.5, 0.9, 12.2, 1.5], [47.9, 5.8, 0.6, 11.6, 1.5], [50.5, 6.4, 0.6, 11.6, 1.5], [53.9, 3.7, 0.8, 10.9, 1.5], [56.55, 4.0, 0.9, 10.9, 1.2], [58.3, 4.0, 1.3, 11.8, 1.2]];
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
    exo92(t);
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

  // ================================ the acts (Leviticus 2): the people of the camp. Moses, to whom the LORD speaks (2:1); the giver who prepares the grain offering and brings it (2:1-2); Aaron's sons the priests (2:2-3, 2:16), one of whom takes the handful and burns it as the token portion;
  // the baker at the oven, the griddle and the pan (2:4-7); the man with the first of the new grain (2:14-16). (Cinematic interpretation: who does what, the board, the sieve, the jug, the tray and the way they move are not in the verses.)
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
  const q9ex = (tt, i, ...extra) => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, ...extra);
  const holdO = (f, i, m, d, off, on) => { if (on && f.group.visible) { const hd = handW(f, i); dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * off, hd.y + dirV.y * off, hd.z + dirV.z * off); m.visible = true; } else m.visible = false; };
  const SN = [5838, 5839, 5840].map((sd, k) => PROPT(sd, { pants: '#efe6d0', top: '#f4ecd8', skin: ['#b08058', '#a8714a', '#b8855a'][k], hair: '#2a1a10', beard: '#3a2a1c', cloth: null, sash: '#6a4a2a' }, .42 + .005 * k));   // the three sons of Aaron of Episodes 90 and 91
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17);
  const GV = WOM[0], BK = WOM[1], MAN = MEN[0];
  const BPx = qBPp[0], BPz = qBPp[1];
  const ropeTo = (m, a, b, on) => { m.visible = !!on; if (!on) return; dirV.set(b.x - a.x, b.y - a.y, b.z - a.z); const L = dirV.length(); dirV.normalize(); m.position.set(a.x, a.y, a.z); m.quaternion.setFromUnitVectors(UPV, dirV); m.scale.set(1, qn(L), 1); };
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const midH = (f, dy = -.43) => { const a = handW(f, 0, dy), b = handW(f, 1, dy); return a.add(b).multiplyScalar(.5); };
  // ---- Moses: at the door of the tent while the LORD tells him (0-3.9)
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t < 3.9, sp: 8, ph: 9.2, face: (tt, p) => toP([p.x, p.z], [4.0, 8.7]), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.4, 2.4, 3.0))) }); }
  // ---- the giver (WOM[0]): prepares the gift at the board (sifts the flour 3.6-5.0, pours the oil 5.0-6.5, adds the frankincense 6.5-9.0), brings the bowl to the priests (9.1-10.3), holds it for the priest (-20.4), hands what is left to the second son (-21.4) and goes (-23);
  // she is back at the board at 31.4: oil on the flat loaves (31.9-33.9), she takes away the tray with the leaven and the honey (36.5-39.1)
  { const b = [BPx - .3, BPz], h = [3.5, 10.7], s = [4.3, 10.62], wn = [BPx - .3, BPz];
    const wins = [[0, 9.1, [b]], [9.1, 10.3, [b, h]], [10.3, 20.4, [h]], [20.4, 21.4, [h, s]], [21.4, 31.3, [s]], [31.3, 38.5, [wn]], [38.5, 39.4, [wn, [BPx - .95, BPz + .2]]], [39.4, 100, [[BPx - .95, BPz + .2]]]]; CHK('gv', wins);
    actU(GV, pth(wins), { show: t => t < 23.0 || (t >= 31.4 && t < 39.5), sp: 8, ph: 14.3, face: (tt, p) => p.mv ? null : tt < 10.3 ? toP([p.x, p.z], [BPx, BPz]) : tt < 20.4 ? toP([p.x, p.z], [3.52, 10.3]) : tt < 31 ? toP([p.x, p.z], [4.52, 10.3]) : toP([p.x, p.z], [BPx, BPz]),
      ex: tt => q9ex(tt, 14, aF(.85 * ON(tt, 3.3, 3.65, 4.95, 5.2)), aOne(1.0 * ON(tt, 4.85, 5.2, 6.4, 6.7)), aOne(.8 * ON(tt, 6.6, 6.9, 8.0, 8.4)), aF(.85 * ON(tt, 8.95, 9.3, 21.3, 21.7)), aOne(.95 * ON(tt, 31.6, 31.95, 33.7, 34.1)), aF(.8 * ON(tt, 38.2, 38.6, 39.2, 39.45))) }); }
  // ---- the baker (WOM[1]) at the oven (27.55-29.5), the griddle (-30.75) and the pan (-31.8); she walks in at 27.0
  { const o = [4.85, 11.5], gr = [5.5, 11.5], p = [6.1, 11.5];
    const wins = [[0, 27.0, [[4.3, 12.5]]], [27.0, 27.5, [[4.3, 12.5], o]], [27.5, 29.4, [o]], [29.4, 29.9, [o, gr]], [29.9, 30.55, [gr]], [30.55, 31.0, [gr, p]], [31.0, 100, [p]]]; CHK('bk', wins);
    actU(BK, pth(wins), { show: t => t >= 26.9 && t < 31.85, sp: 8, ph: 15.2, face: (tt, q) => q.mv ? null : toP([q.x, q.z], tt < 29.6 ? D92.OVEN : tt < 30.8 ? D92.GRID : D92.PAN),
      ex: tt => q9ex(tt, 15, aOne(.95 * ON(tt, 27.6, 27.95, 28.8, 29.2)), aOne(.9 * ON(tt, 29.55, 29.85, 30.7, 30.95)), aF(.65 * ON(tt, 30.85, 31.1, 31.7, 31.9))) }); }
  // ---- Aaron's sons: all three at the altar from 8.0; the first takes the handful (12.7-14.0), carries it (-17.4) and lays it on the altar (17.5-18.1); he burns the token portion of the new grain (54.0-55.5) and gives the frankincense (56.7-57.6);
  // the second receives what is left (21.4), walks away with it to the door (24-26.8) and comes back with the salt (37.9-39.3, 39.9-42.3); the third stands at the altar
  { const st = [[3.52, 10.3], [4.52, 10.3], [4.0, 9.9]];
    const w0 = [[0, 16.9, [st[0]]], [16.9, 17.4, [st[0], [3.72, 10.33]]], [17.4, 100, [[3.72, 10.33]]]]; CHK('sn0', w0);
    actU(SN[0], pth(w0), { show: t => t >= 8.0, sp: 8, ph: 12.1, face: (tt, p) => p.mv ? null : tt < 10.3 ? toP([p.x, p.z], [4.0, 10.15]) : tt < 16.9 ? toP([p.x, p.z], [3.5, 10.7]) : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 12, aOne(.95 * ON(tt, 12.7, 13.1, 14.0, 14.4)), aOne(.5 * ON(tt, 14.3, 14.7, 17.3, 17.6)), aOne(.9 * ON(tt, 17.45, 17.8, 18.1, 18.6)), aF(.35 * ON(tt, 8.2, 8.8, 12.4, 12.8)), aF(.35 * ON(tt, 19.0, 19.5, 53.3, 53.7)),
        aOne(.55 * ON(tt, 53.6, 53.95, 54.9, 55.2)), aOne(.9 * ON(tt, 54.85, 55.15, 55.5, 55.9)), aOne(.7 * ON(tt, 56.6, 56.9, 57.5, 57.9)), aF(.35 * ON(tt, 57.8, 58.3, 62.4, 62.9))) });
    const ps = [BPx + .45, BPz + .15], w1 = [[0, 24.0, [st[1]]], [24.0, 26.7, [st[1], [4.15, 9.3]]], [26.7, 37.8, [[3.7, 11.8]]], [37.8, 39.3, [[3.7, 11.8], ps]], [39.3, 100, [ps]]]; CHK('sn1', w1);
    actU(SN[1], pth(w1), { show: t => (t >= 8.0 && t < 26.8) || (t >= 37.9 && t < 45.9), sp: 8, ph: 13.0, face: (tt, p) => p.mv ? null : tt < 24 ? toP([p.x, p.z], tt < 21.0 ? [4.0, 10.15] : [4.3, 10.62]) : toP([p.x, p.z], [BPx, BPz]),
      ex: tt => q9ex(tt, 13, aF(.35 * ON(tt, 8.2, 8.8, 20.5, 20.9)), aF(.85 * ON(tt, 20.9, 21.5, 26.5, 26.8)), aOne(.9 * ON(tt, 40.0, 40.4, 41.9, 42.3)), aF(.35 * ON(tt, 42.2, 42.8, 45.4, 45.9))) });
    const w2 = [[0, 100, [st[2]]]]; CHK('sn2', w2);
    actU(SN[2], pth(w2), { show: t => t >= 8.0, sp: 8, ph: 14.1, face: (tt, p) => toP([p.x, p.z], [4.0, 10.15]), ex: tt => q9ex(tt, 14, aF(.4 * ON(tt, 8.2, 8.8, 62.4, 62.9))) }); }
  // ---- the man with the first of the new grain (2:14): he brings the sheaf (45.0-47.6), lays it down, roasts the ears on the griddle (48-50.3) and crushes them in the mortar (50.8-53.9)
  { const gr = [5.45, 11.5], p = [6.05, 11.5], w = [[0, 45.0, [[7.0, 13.2]]], [45.0, 47.5, [[7.0, 13.2], [5.6, 11.85]]], [47.5, 48.0, [[5.6, 11.85], gr]], [48.0, 50.2, [gr]], [50.2, 50.8, [gr, p]], [50.8, 100, [p]]]; CHK('man', w);
    actU(MAN, pth(w), { show: t => t >= 45.0 && t < 53.95, sp: 8, ph: 16.4, face: (tt, q) => q.mv ? null : toP([q.x, q.z], tt < 50.4 ? D92.GRID : D92.PAN),
      ex: tt => q9ex(tt, 16, aF(.9 * ON(tt, 45.0, 45.4, 47.5, 47.9)), aOne(.6 * ON(tt, 48.2, 48.5, 50.0, 50.3)), aOne(.8 * ON(tt, 50.7, 51.0, 53.6, 53.9)), { a1x: .35 * Math.sin(tt * 9.5) * ON(tt, 50.9, 51.2, 53.4, 53.8) }, aOne(.5 * ON(tt, 51.5, 51.8, 52.6, 52.9))) }); }
  // ---- what is added to the figures: the bowl and what is in it, the sieve, the jug and the oil, the token portion, the loaves, the tray, the salt, the sheaf, the ears, the mortar and the pestle; the figures and tents that this episode does not use are not drawn
  const hold92 = (v, o) => { v.position.set(o.x, o.y, o.z); };
  const falling = (ms, t, t0, t1, from, to, k0 = 0) => { ms.forEach((m, k) => { const u = (t - t0 - .09 * (k - k0)) / (t1 - t0 - .09 * ms.length), ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; m.position.set(lerp(from.x, to.x, u) + .01 * Math.sin(k * 3 + t * 5), lerp(from.y, to.y, u * u), lerp(from.z, to.z, u) + .008 * Math.cos(k * 2)); }); };
  const post92 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AA.group.visible = false;
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    // ---- the board with its things (2:1): the cloth, the dish of frankincense, the jug, the loaves, the tray with the leaven and the honey, the dish of salt
    qBdM.visible = t < 45.9; const bx = BPx, bz = BPz, top = qBT;
    // the bowl: on the board (0-9.1), in the hands of the giver (9.1-21.4), in the hands of the second son (21.4-26.7)
    { const uF = smooth(3.7, 4.9, t), uO = smooth(5.6, 6.4, t), uK = smooth(6.9, 7.8, t) * (1 - smooth(16.0, 16.9, t)), tk = 1 - .22 * smooth(13.4, 14.0, t);
      const hand = t >= 9.1 && t < 21.4 ? GV : t >= 21.4 && t < 26.7 ? SN[1] : null;
      let on = t < 26.7;
      if (hand && !hand.group.visible) on = false;
      if (!hand) qBw.position.set(bx - .04, top, bz); else { const m = midH(hand, -.46); qBw.position.set(m.x, m.y - .02, m.z); }
      qBw.visible = on; qMound.visible = on && uF > .01; qMound.scale.setScalar(qn(uF * tk)); qOilF.visible = on && uO > .01; qOilF.scale.set(qn(uO * tk), 1, qn(uO * tk)); qFrk.visible = on && uK > .01; qFrk.scale.setScalar(qn(uK)); }
    // the dish of frankincense, the jug (on the board, or in the hand of the giver), the sieve
    { qFrD.visible = t >= 3.4 && t < 9.1; qFrD.position.set(bx - .2, top, bz + .1); qFrDh.scale.setScalar(1 - .5 * smooth(6.7, 7.6, t));
      const gj = GV.group.visible && ((t >= 4.8 && t < 6.7) || (t >= 31.6 && t < 33.9));
      if (gj) { const hd = handW(GV, 1), tgt = t < 10 ? V3(bx - .04, top + .1, bz) : V3(bx + .1, top + .06, bz); dirV.set(tgt.x - hd.x, 0, tgt.z - hd.z).normalize(); holdO(GV, 1, qJug, [dirV.x * .85, .5, dirV.z * .85], .02, true);
        const mouth = V3(qJug.position.x + dirV.x * .072, qJug.position.y + .094, qJug.position.z + dirV.z * .072); const on = (t >= 5.45 && t < 6.45) || (t >= 32.3 && t < 33.6); ropeTo(qOilS, mouth, tgt, on); }
      else { qJug.visible = t >= 3.4 && t < 33.9; qJug.position.set(bx + .26, top, bz + .09); qJug.quaternion.identity(); qOilS.visible = false; }
      const sv = GV.group.visible && t >= 3.6 && t < 5.15; if (sv) { const m = midH(GV, -.47); qSv.position.set(m.x, m.y + .03, m.z); } qSv.visible = sv;
      ropeTo(qFlS, V3(bx - .04, top + .2, bz), V3(bx - .04, top + .075, bz), sv && t >= 3.8 && t < 4.95); }
    // the frankincense that the giver adds (6.9-7.8): a few specks fall from her hand onto the flour
    falling(qFSp.slice(0, 5), t, 6.8, 7.9, V3(bx - .12, top + .24, bz), V3(bx - .04, top + .1, bz));
    // ---- the token portion (2:2): the handful in the hand of the first son (13.5-17.5), then on the altar (18.1-19.6), then the embers
    { const f = SN[0], vis = f.group.visible, k1 = t >= 13.5 && t < 18.1, tp = smooth(17.5, 18.1, t);
      if (vis && k1) { const hd = handW(f, 1, -.42), a = V3(hd.x, hd.y + .02, hd.z), b = V3(qAX, qALtop + .014, qAZ); qTk.position.set(lerp(a.x, b.x, tp), lerp(a.y, b.y, tp) + .07 * Math.sin(Math.PI * tp), lerp(a.z, b.z, tp)); }
      qTk.visible = vis && k1; qTk.scale.setScalar(qn(smooth(13.4, 13.7, t))); qTkF.visible = t >= 16.2; qTkF.scale.setScalar(qn(smooth(16.0, 16.9, t)));
      qSet(qTkG, qTk.visible ? .7 * smooth(16.5, 17.2, t) : 0); if (qTk.visible) qTkG.position.set(qTk.position.x, qTk.position.y + .05, qTk.position.z);
      qTkA.visible = (t >= 18.1 && t < 19.6) || (t >= 55.4 && t < 57.2); qTkA.scale.setScalar(qn(t < 30 ? 1 - .5 * smooth(18.6, 19.5, t) : 1 - .5 * smooth(56.3, 57.1, t)) * (t < 30 ? qPop(t, 18.1, .3) : qPop(t, 55.4, .3)));
      qTkE.visible = t >= 19.5 && t < 54.9 || t >= 57.0; qTkE.scale.setScalar(qn(t < 30 ? smooth(19.2, 19.7, t) : 1 + .0)); }
    // the token portion of the new grain (54.1-55.5): in the hand of the first son, then on the altar
    { const f = SN[0], vis = f.group.visible && t >= 53.8 && t < 55.5;
      if (vis) { const hd = handW(f, 1, -.42), a = V3(hd.x, hd.y + .02, hd.z), b = V3(qAX, qALtop + .014, qAZ), tp = smooth(54.9, 55.4, t); qTk.visible = true; qTk.scale.setScalar(qn(smooth(53.8, 54.1, t))); qTk.position.set(lerp(a.x, b.x, tp), lerp(a.y, b.y, tp) + .07 * Math.sin(Math.PI * tp), lerp(a.z, b.z, tp)); qTkF.visible = true; qTkF.scale.setScalar(1); qSet(qTkG, .55); qTkG.position.set(qTk.position.x, qTk.position.y + .05, qTk.position.z); }
      else if (t >= 53.8) { /* (the first token portion handled above) */ } }
    // the frankincense on the fire (2:16): specks from the hand of the first son fall onto the flames (56.8-57.7), gold sparks rise (57.2-58.4)
    { const f = SN[0], hd = f.group.visible ? handW(f, 0, -.42) : V3(3.7, .35, 10.3);
      qFSp.slice(0, 4).forEach((m, k) => { const u = (t - 56.8 - .12 * k) / .6, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; m.position.set(lerp(hd.x, qAX, u), lerp(hd.y + .02, qALtop + .1, u * u), lerp(hd.z, qAZ, u)); });
      qFSp.slice(4, 8).forEach((m, k) => { const u = (t - 57.3 - .15 * k) / 1.0, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; m.position.set(qAX + .05 * Math.sin(k * 2.3 + u * 6), qALtop + .12 + .45 * u, qAZ + .04 * Math.cos(k * 1.7)); m.scale.setScalar(1.2 * (1 - u)); }); }
    // ---- the flat loaves (2:4-5): on the oven shelf (28.0-), on the griddle (29.9-), in the pan (31.2-), four on the board (31.9-)
    { const bk = BK.group.visible, hd = bk ? handW(BK, 1, -.42) : V3(qOVp[0], .2, qOVp[1] + .4);
      const tr = (a, b, u) => V3(lerp(a.x, b.x, u), lerp(a.y, b.y, u), lerp(a.z, b.z, u));
      const lo = V3(qOVp[0], qOvY + .045, qOVp[1] + .165), lg = V3(qGRp[0], qGrY + .083, qGRp[1]), lp = V3(qPNp[0], qPnY + .092, qPNp[1]);
      qLf[0].visible = t >= 27.7 && t < 45.9; { const u = smooth(28.2, 28.9, t); qLf[0].position.copy(t < 28.9 ? tr(V3(hd.x, hd.y + .02, hd.z), lo, u) : lo); }
      qLf[1].visible = t >= 29.55 && t < 45.9; { const u = smooth(29.9, 30.3, t); qLf[1].position.copy(t < 30.3 ? tr(V3(hd.x, hd.y + .02, hd.z), lg, u) : lg); qLf[1].rotation.z = Math.PI * smooth(30.5, 30.8, t); qLf[1].position.y += .012 * Math.sin(Math.PI * smooth(30.5, 30.8, t)); }
      qLf[2].visible = t >= 30.85 && t < 45.9; { const u = smooth(31.1, 31.5, t); qLf[2].position.copy(t < 31.5 ? tr(V3(hd.x, hd.y + .02, hd.z), lp, u) : lp); }
      for (let k = 3; k < 7; k++) { const t0 = 31.95 + .4 * (k - 3); qLf[k].visible = t >= t0 && t < 45.9; qLf[k].position.set(bx + .1 + .006 * (k - 3), top + .006 + .009 * (k - 3), bz); qLf[k].scale.setScalar(qn(qPop(t, t0, .25) * smooth(t0, t0 + .08, t))); } }
    // the tray with the leaven and the honey (2:11), carried away by the giver (37.3-39.2); the dish of salt (2:13)
    { const on = t >= 36.3 && t < 39.4; const take = GV.group.visible && t >= 38.45, m = take ? midH(GV, -.46) : V3(bx - .17, top, bz); qLev.visible = qHny.visible = on;
      qLev.position.set(take ? m.x : bx - .17, take ? m.y - .01 : top, take ? m.z : bz - .03); qHny.position.set(take ? m.x + .03 : bx - .1, take ? m.y - .01 : top, take ? m.z + .04 : bz + .09);
      qSa.visible = t >= 39.4 && t < 45.9; qSa.position.set(bx + .22, top, bz - .07);
      const sn = SN[1], hd = sn.group.visible ? handW(sn, 1, -.42) : V3(bx + .3, top + .2, bz);
      qSG.forEach((s, k) => { const u = (t - 40.3 - .1 * k) / .9, ok = u > 0 && u < 1 && t < 42.4; s.visible = ok; if (!ok) return; s.position.set(lerp(hd.x, bx + .1 + .01 * k, u), lerp(hd.y, top + .06, u * u), lerp(hd.z, bz + .01 * (k - 4), u)); }); }
    // the holy glow on the bowl (2:3, "most holy")
    { const f = SN[1], on = f.group.visible && t >= 21.4 && t < 26.7, a = .5 * ON(t, 22.9, 23.4, 24.4, 25.4); if (on) { const m = midH(f, -.46); qHoly.position.set(m.x, m.y + .06, m.z); } qSet(qHoly, on ? a : 0); }
    // ---- the oven, the griddle, the pan (2:4-7), the mortar (2:14-15): embers under each, the smoke of the roasting
    { qOvM.visible = qGrM.visible = true; qPnM.visible = t < 45.9; qMoM.visible = t >= 45.9; const fl = qFl(t);
      qSet(qOvGl, (.15 + .75 * ON(t, 26.8, 27.6, 29.6, 31.6)) * fl); qSet(qGrGl, (.1 + .7 * ON(t, 29.0, 29.6, 31.2, 32.5) + .8 * ON(t, 47.0, 47.8, 50.8, 52.0)) * fl); qSet(qPnGl, qPnM.visible ? (.1 + .7 * ON(t, 30.4, 30.9, 31.8, 33.0)) * fl : 0);
      qSheaf.visible = t < 45.9;
      const mn = MAN.group.visible, sh = mn && t >= 45.0 && t < 47.9;
      if (sh) { const m = midH(MAN, -.46); qSheaf2.position.set(m.x, m.y - .02, m.z); qSheaf2.rotation.set(0, 0, 1.2); } else if (t >= 47.9) { const u = smooth(47.6, 48.0, t); qSheaf2.position.set(lerp(5.5, 5.15, u), hC(5.15, 11.75) + .03 * (1 - u), 11.75); qSheaf2.rotation.set(0, .5, 1.45); }
      qSheaf2.visible = (sh || t >= 47.9) && t < 53.95; qSheaf2.scale.setScalar(.9);
      const eF = ON(t, 48.0, 48.3, 49.2, 49.9), eR = ON(t, 49.2, 49.9, 50.4, 50.6); qEaF.visible = eF > .01; qEaF.scale.setScalar(qn(eF)); qEaR.visible = eR > .01; qEaR.scale.setScalar(qn(eR));
      const ks = ON(t, 48.4, 49.0, 50.2, 50.9) * .8; qGS.forEach((o, k) => { const q = ((t * .5 + o.ph) % 1 + 1) % 1; o.m.visible = ks > .02; o.m.position.set(qGRp[0] + .02 * Math.sin(k * 2 + t), qGrY + .1 + .22 * q, qGRp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .03 * q); o.m.material.opacity = .45 * ks * Math.sin(Math.PI * q); });
      // the mortar: the crushed grain (50.6-), the oil (51.66-52.6), the frankincense (52.1-); the pestle in the hand of the man (50.9-53.9)
      qMoG.visible = t >= 50.5; qMoG.scale.setScalar(qn(smooth(50.5, 51.0, t) * (1 + .1 * Math.sin(t * 9.5) * ON(t, 50.9, 51.2, 53.4, 53.8)))); qMoFr.visible = t >= 52.1; qMoFr.scale.setScalar(qn(smooth(52.1, 52.7, t)));
      const pn = mn && t >= 50.8 && t < 53.95; holdO(MAN, 1, qPst, [0, 1, 0], .0 + .035 * Math.max(0, Math.sin(t * 9.5)), pn); if (pn) qPst.position.y += .04;
      const jg = mn && t >= 51.6 && t < 52.8; if (jg) { const hd = handW(MAN, 0), tgt = V3(qPNp[0], qPnY + .12, qPNp[1]); dirV.set(tgt.x - hd.x, 0, tgt.z - hd.z).normalize(); holdO(MAN, 0, qJug, [dirV.x * .85, .5, dirV.z * .85], .02, true); qJug.scale.setScalar(.65);
        const mouth = V3(qJug.position.x + dirV.x * .072, qJug.position.y + .094, qJug.position.z + dirV.z * .072); ropeTo(qOilS, mouth, tgt, t >= 51.9 && t < 52.6); }
      else if (t >= 45.9) { if (!(t < 45.9)) { qJug.visible = false; } } }
    // the glow of the acceptance is not used in this episode
    qSet(qAcc, 0);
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
    post92(t);   // (after the hiding of the figures that block the camera)
    // ---- the donkeys
    dnk.forEach(d => { d.group.visible = false; });
    DKR.forEach(w => { if (!w.show(t)) return; const d = w.d, p = kp(t, w.keys); d.group.visible = true; d.group.position.set(p.x, gAt(p.x, p.z) - .02, p.z); d.group.rotation.y = (w.face != null ? w.face : hdgAt(w.keys, t)) - Math.PI / 2; walkLegs(d.legs, t + w.keys.length, 7, p.mv ? .4 : 0); });
    // ---- the props of Genesis 45
    ropeG.visible = false; giftsA.visible = silverA1.visible = silverA2.visible = giftsB.visible = basin.visible = tableG.visible = false; silverIn.visible = false; silverSp.visible = false; sackCourt.visible = false; glint.visible = false;
    // ---- Leviticus 2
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
  const light = [Dk(0.0, ...HAZE), Dk(2.45, ...HAZE), Dk(2.55, ...MORN), Dk(12.55, ...MORN), Dk(12.65, ...GOLD), Dk(31.7, ...GOLD), Dk(31.8, ...GOLDS), Dk(50.4, ...GOLDS), Dk(50.5, ...DUSK), Dk(62.8, ...DUSK), Dk(90, ...DUSK)];
  const bg = [[0.0, ['#8aa4c8', '#f2dcb4']], [2.45, ['#8aa4c8', '#f2dcb4']], [2.55, ['#6a8cc8', '#f8d098']], [12.55, ['#6a8cc8', '#f8d098']], [12.65, ['#6a90cc', '#fadca0']], [31.7, ['#6a90cc', '#fadca0']], [31.8, ['#6a82bc', '#f6c088']], [50.4, ['#6a82bc', '#f6c088']], [50.5, ['#2e3a68', '#d88a60']], [62.8, ['#2e3a68', '#d88a60']], [90, ['#2e3a68', '#d88a60']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
  // the leftovers of an earlier stage (a house with a courtyard, palms, the great oak, trees) lie in the far west of the island: not in this episode
  for (let k = occ.length - 1; k >= 0; k--) { if (occ[k].m.position.x < -1.0) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  { const bb = new THREE.Box3(); g.updateMatrixWorld(true);
    [ca, g].forEach(par => par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c); if (isFinite(bb.max.x) && bb.max.x < -1.0 && bb.max.x - bb.min.x < 6) c.visible = false; })); }
  return { group: g, update, light, bg, far, pl: [...torchL, gateL, homeL, laneL, ...hallL, fireL], state };
}
