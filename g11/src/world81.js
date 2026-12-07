// Derives g11/src/world81.js from world70.js (Mount Sinai in the terrain, the cloud, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 31 acts (verse numbers after the NRSV-CE; the film follows the chapter):
// the LORD tells Moses that he has singled out Bezalel son of Uri, son of Hur, of the tribe of Judah, and filled him with a divine spirit of skill, understanding and knowledge in every kind of craft (31:1-3): to design in gold, silver and bronze, to cut and set stones, to carve wood (31:4-5);
// Oholiab son of Ahisamach, of the tribe of Dan, is appointed with him and all the skilled workers are given skill (31:6); they make the tent of meeting, the ark, the table, the lampstand, the altars, the garments for the priests and the rest (31:7-11); the sabbath is a sign between the LORD and Israel for all generations (31:12-17): in six days he made heaven and earth, and on the seventh he rested (31:17);
// when he finished speaking with Moses on Mount Sinai he gave him the two tablets of the covenant, tablets of stone, written with the finger of God (31:18).
// Cinematic interpretation (Scripture names the craftsmen and the crafts, not the pictures): the workshop and the work on its table, the lights that gather on the chosen craftsmen, the lamps of the camp, the six sparks and the seventh, the tablets and the light that writes on them (no letters, no hand and no body of God are shown). The tent, the court and the altar of Exodus 26-27 and the garments of Exodus 28 are finished.
// (the terrain, the sky, the people and the helpers are those of Episodes 60-80)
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
const TC0 = [8.0, 4.95], TPX = 1.5, TPZ = 1.25;   // the terrace of pale stone (Exodus 25): centre, half length, half width
const CX0 = 6.3, CX1 = 12.5, CZ0 = 3.2, CZ1 = 6.7;   // the court of the tent (Exodus 27): west, east, north and south posts
const TFY = (() => { let m = -9; for (let i = 0; i <= 16; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(CX0 - .04 + (CX1 + .9 - CX0 + .04) * i / 16, CZ0 + (CZ1 - CZ0) * j / 8)); return m; })() + .06;
const WKP = [9.4, 8.0];   // the workshop (Exodus 28:3): a floor of beaten earth south of the court
const WKY = (() => { let m = -9; for (let i = 0; i <= 12; i++) for (let j = 0; j <= 8; j++) m = Math.max(m, hC(WKP[0] - 1.3 + 2.6 * i / 12, WKP[1] - .95 + 1.9 * j / 8)); return m; })() + .05;
const gAt = (x, z) => (Math.abs(x - TC0[0]) < TPX && Math.abs(z - TC0[1]) < TPZ) ? TFY : (x > CX0 - .35 && x < CX1 + .9 && z > CZ0 - .35 && z < CZ1 + .35) ? TFY - .02 : (Math.abs(x - WKP[0]) < 1.3 && Math.abs(z - WKP[1]) < .95) ? WKY : hC(x, z);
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
  [[-5.4, -6.6, .9], [3.8, -4.6, .9], [2.4, 6.0, .8], [-4.2, 6.8, .9]].forEach(([x, z, s]) => tree(x, z, s, 'olive'));
  [[13.2, 1.0, 1.0], [13.4, -1.6, 1.1]].forEach(([x, z, s]) => tree(x, z, s, 'round', ['#8a9a5a', '#7a8c4e', '#98a866']));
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
  const CLOUD = [[0.0, '#d0b4b8'], [2.2, '#d0b4b8'], [2.3, '#f0d0a8'], [11.2, '#f0d0a8'], [11.3, '#e8d0ac'], [29.3, '#e8d0ac'], [29.4, '#e8c8a4'], [37.6, '#e8c8a4'], [37.7, '#4a3a5a'], [44.8, '#4a3a5a'], [44.9, '#26305a'], [51.2, '#26305a'], [51.3, '#e6d8c0'], [58.6, '#e6d8c0'], [58.7, '#26305a'], [62.8, '#26305a'], [90, '#4a3a5a'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0.0, '#5a4a5c'], [2.2, '#5a4a5c'], [2.3, '#6a5848'], [11.2, '#6a5848'], [11.3, '#6a5a48'], [29.3, '#6a5a48'], [29.4, '#6a5648'], [37.6, '#6a5648'], [37.7, '#2a2238'], [44.8, '#2a2238'], [44.9, '#161c36'], [51.2, '#161c36'], [51.3, '#7a6a58'], [58.6, '#7a6a58'], [58.7, '#161c36'], [62.8, '#161c36'], [90, '#2a2238'], [110, '#7a5668'], [130, '#6a5c4a']];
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
  const nightF = t => .8 * Math.max(smooth(43.5, 46.0, t) * (1 - smooth(50.9, 51.3, t)), smooth(58.3, 59.5, t));   // the stars: the dusk of the sabbath and the night at the end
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

  // ---- Exodus 31 (31:1-18)
  const HIDEQ = [];   // the shots in which the people standing between the camera and the subject are not drawn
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
  const DECK = Array.from({ length: 12 }, (_, i) => { const r = rng(6950 + i); return { m: mkBl(['#34384e', '#40445a', '#2c3046'][i % 3], .9), a: i * 2.1 + r(), rr: 1.6 + 3.4 * r(), y: 1.5 + .9 * r(), s: 1.5 + 1.0 * r(), ph: r() * 6 }; });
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

  // ---- Exodus 26 (26:1-37): the tent. Ten sheets of fine linen with violet, purple and scarlet yarn and cherubim woven in (26:1-6); eleven sheets of goat hair over it (26:7-13); coverings of red-dyed rams' skins (26:14);
  // upright frames of acacia wood overlaid with gold on silver bases, joined by bars (26:15-29); set it up as it was shown you on the mountain (26:30); the veil on four gold-covered columns that divides the holy place from the holy of holies (26:31-33);
  // the ark of the covenant behind it with its cover; the table on the north side and the lampstand on the south (26:34-35); the screen of the entrance on five gold-covered columns (26:36-37).
  // Cinematic interpretation (Scripture gives measures, not pictures): the proportions and the colors of the tent, the pixel-woven cherubim, the lifting of the roof so that the inside can be seen (a cutaway), the workers, the terrace of pale stone (laid in Exodus 25), and the light.
  const SHW = {mount: [0.0, 2.3], singled: [2.3, 8.2], filled: [8.2, 11.3], craft: [11.3, 15.4], metals: [15.4, 18.4], stones: [18.4, 19.9], wood: [19.9, 21.9], pair: [21.9, 25.5], others: [25.5, 29.4], tent: [29.4, 31.35], inside: [31.35, 34.0], garments: [34.0, 37.7], sabbath: [37.7, 40.3], sign: [40.3, 44.9], six: [44.9, 48.3], seventh: [48.3, 51.3], sinai: [51.3, 54.3], tablets: [54.3, 58.7], night: [58.7, 62.9]};   // the shot windows (data81.py)
  const INTER = ['inside'];   // the shots with the roof lifted away (cutaway: the inside of the tent)
  const MP = [6.2, 5.45];                                              // where Moses stands, at the foot of the mountain
  const TC = [8.0, 4.95], HL = 1.2, THW = .475, WH = .8;                // the tent: centre, half length (east-west), half width (north-south), height of the walls; the entrance faces east
  const XW = TC[0] - HL, XE = TC[0] + HL, ZN = TC[1] - THW, ZS = TC[1] + THW, VX = XW + .9;   // west and east end, north and south side, the place of the veil
  const FY = TFY;                                  // the terrace of pale stone: half length, half width, and its level (the stage's gAt gives the same level to the people and the camera)
  const SANY = FY;
  const AK = [XW + .45, TC[1]], TB = [TC[0] + .45, ZN + .25], LS = [TC[0] + .45, ZS - .25];   // the ark (behind the veil), the table (north side), the lampstand (south side)
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };   // a mesh that goes into a group of its own
  const goldM = c => new THREE.MeshLambertMaterial({ color: c });
  // ---------------- the terrace of pale stone (Exodus 25)
  const slab = mkM(7600, b => { b.box('#8c8068', [0, -.29, 0], [2 * TPX, .54, 2 * TPZ], [0, 0, 0], .012);
    for (let ix = 0; ix < 10; ix++) for (let iz = 0; iz < 8; iz++) b.box(['#b4a584', '#ab9c7c', '#bcad8c'][(ix * 3 + iz * 2) % 3], [(ix - 4.5) * (2 * TPX / 10), -.015, (iz - 3.5) * (2 * TPZ / 8)], [2 * TPX / 10 - .014, .03, 2 * TPZ / 8 - .014], [0, 0, 0], .01); }, false);
  slab.position.set(TC[0], FY, TC[1]);
  // pixel-woven cherubim (a flat figure with a body, a head and two stepped wings), drawn in the plane of the cloth: m maps (across, up, thickness) to x y z, ms does the same for sizes
  const cherubPix = (b, m, ms, s, th, w0) => {
    const bx = (col, cu, cv, su, sv) => b.box(col, m(cu * s, cv * s, w0), ms(su * s, sv * s, th), [0, 0, 0], .012);
    bx('#e8bc44', 0, 0, .026, .09); bx('#f4d060', 0, .062, .034, .034);
    [[.03, .1], [.012, .085], [-.006, .065], [-.024, .045]].forEach(([cv, len], k) => [-1, 1].forEach(sg => bx(k % 2 ? '#dcae3c' : '#f0c850', sg * (.013 + len / 2), cv, len, .016)));
  };
  const mTop = (u, v, w) => [u, w, v], msTop = (su, sv, sw) => [su, sw, sv];          // on a sheet that lies flat: across = x, up = z, thickness = y
  const mVeil = (u, v, w) => [w, v, u], msVeil = (su, sv, sw) => [sw, sv, su];        // on the veil: across = z, up = y, thickness = x
  // ---------------- the sheets (26:1-14): linen, goat hair, red rams' skins. Each sheet is a top and two sides that hang down; it lies flat on the terrace while it is made, and it is lowered onto the frames at the setup
  const STR = [];
  const mkStrip = (layer, i, wd, x, cols, side, drop, wt, fy, roofOff, hov, tApp, l0, l1) => {
    const grp = new THREE.Group(), sd = 8000 + layer * 100 + i * 5;
    const top = mkG(sd, b => { b.box(cols[i % 2], [0, 0, 0], [wd - .006, .008, wt], [0, 0, 0], .02); }); grp.add(top);
    const mkSide = (s, k) => { const piv = new THREE.Group(); piv.position.set(0, 0, s * wt / 2); const m = mkG(sd + 1 + k, b => { b.box(side, [0, 0, s * drop / 2], [wd - .006, .008, drop], [0, 0, 0], .02); }); piv.add(m); grp.add(piv); return piv; };
    const pivN = mkSide(-1, 0), pivS = mkSide(1, 1);
    const o = { layer, i, grp, pivN, pivS, x, fy, roofOff, hov, tApp, l0, l1, bands: [], figs: [] };
    grp.visible = false; g.add(grp); STR.push(o); return o;
  };
  const LIN = [], GOA = [], SKN = [];
  for (let i = 0; i < 10; i++) { const o = mkStrip(0, i, .24, XW + .12 + .24 * i, ['#efe6d2', '#e9dfc8'], '#e2d8c0', .5, 2 * THW + .18, .014, .012, .35, 3.1 + .13 * i, 26.2 + .06 * i, 27.0 + .06 * i); LIN.push(o);
    // the yarns: violet, purple and scarlet run along the sheet and weave in as the words are spoken (5.13, 6.03, 6.63); the cherubim are woven in at 8.02
    [['#4a3fa6', -.05, 5.13 + .03 * i], ['#8a3a96', 0, 6.03 + .03 * i], ['#c0322c', .05, 6.63 + .03 * i]].forEach(([col, dx, ta], k) => { const m = mkG(8400 + i * 3 + k, b => { b.box(col, [dx, .006, 0], [.026, .006, 2 * THW + .1], [0, 0, 0], .02); }, false); m.userData = { ta }; o.grp.add(m); o.bands.push(m); });
    [-.27, .27].forEach((dz, k) => { const m = mkG(8500 + i * 2 + k, b => { cherubPix(b, mTop, msTop, 1, .008, .011); }, false); m.position.set(0, 0, dz); m.rotation.y = k ? Math.PI : 0; m.userData = { ta: 8.02 + .06 * i + .2 * k }; o.grp.add(m); o.figs.push(m); }); }
  for (let i = 0; i < 11; i++) GOA.push(mkStrip(1, i, .24, XW + .12 + .24 * i, ['#3a2e27', '#43362d'], '#33291f', .58, 2 * THW + .2, .034, .03, .5, 11.3 + .16 * i, 27.2 + .05 * i, 28.0 + .05 * i));
  for (let i = 0; i < 4; i++) SKN.push(mkStrip(2, i, .625, XW + .3125 + .625 * i, ['#a8321f', '#9a2a1a'], '#8c2416', .62, 2 * THW + .22, .054, .05, .65, 15.3 + .5 * i, 28.2 + .12 * i, 28.9 + .12 * i));
  // ---------------- the frames (26:15-25): acacia wood, overlaid with gold, on silver bases. 12 on each long side and 5 at the west end. They lie on the terrace, rise one after another (17.85-20.0), then the gold goes on (20.1-21.2) and the silver bases (21.6-23.2)
  const FR = [];
  const mkFrame = (wall, i, n) => {
    const fw = (wall === 'W' ? 2 * THW : 2 * HL) / n, hh = WH - .05, sd = 7900 + FR.length * 5;
    const pos = wall === 'N' ? [XW + fw * (i + .5), ZN] : wall === 'S' ? [XW + fw * (i + .5), ZS] : [XW, ZN + fw * (i + .5)];
    const root = new THREE.Group(), tilt = new THREE.Group(); root.add(tilt); tilt.position.y = .05; root.position.set(pos[0], FY, pos[1]); root.rotation.y = wall === 'N' ? 0 : wall === 'S' ? Math.PI : Math.PI / 2;
    const bdull = mkG(sd + 3, b => { b.box('#8a8272', [0, .018, 0], [fw - .02, .036, .066], [0, 0, 0], .008); }); root.add(bdull);
    const base = mkG(sd, b => { b.box('#d8dce4', [0, .014, 0], [fw + .01, .028, .08], [0, 0, 0], .01); b.box('#bcc2cc', [0, .039, 0], [fw - .012, .022, .07], [0, 0, 0], .01); }); base.scale.y = .001; root.add(base);
    const wood = mkG(sd + 1, b => { b.box(['#9a6a38', '#8c5e32', '#a6743f'][(i + FR.length) % 3], [0, hh / 2, 0], [fw - .014, hh, .04], [0, 0, 0], .02); }); tilt.add(wood);
    const gold = mkG(sd + 2, b => { b.box('#e4b63e', [0, hh / 2, 0], [fw + .002, hh, .054], [0, 0, 0], .014); for (const yy of [.15, .37, .59]) b.box('#f4d060', [0, yy, -.032], [.03, .022, .014], [0, 0, 0], .006); }); gold.scale.y = .001; tilt.add(gold);
    const o = { wall, i, root, tilt, base, bdull, wood, gold, fw, lie: wall === 'W' ? Math.PI / 2 : -Math.PI / 2 };
    o.t0 = wall === 'N' ? 17.85 + .1 * i : wall === 'S' ? 18.0 + .1 * i : 19.0 + .1 * i;          // the frame starts to rise
    o.tg = wall === 'W' ? 20.25 + .08 * i : 20.1 + .075 * (wall === 'N' ? i : 11 - i);                 // the gold goes on
    o.ts = wall === 'W' ? 22.6 + .1 * i : 21.6 + .09 * (wall === 'N' ? i : 11 - i);                    // the silver bases
    tilt.rotation.x = o.lie; root.visible = false; g.add(root); FR.push(o); return o;
  };
  for (let i = 0; i < 12; i++) mkFrame('N', i, 12);
  for (let i = 0; i < 12; i++) mkFrame('S', i, 12);
  for (let i = 0; i < 5; i++) mkFrame('W', i, 5);
  // the bars (26:26-29): three along each long side and two across the west end, through the gold rings on the outside of the frames, slid in from the end
  const BAR = [];
  [['N', .2], ['N', .42], ['N', .64], ['S', .2], ['S', .42], ['S', .64], ['W', .3], ['W', .55]].forEach(([wall, y], k) => {
    const long = wall !== 'W', m = mkM(8200 + k, b => { b.box('#e8bc44', [0, 0, 0], long ? [2 * HL + .06, .024, .024] : [.024, .024, 2 * THW + .04], [0, 0, 0], .014); });
    BAR.push({ m, wall, y: FY + .05 + y, t: 23.55 + .3 * k }); });
  // ---------------- the veil and its four columns (26:31-33), the screen of the entrance and its five columns (26:36-37)
  const clothTex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const tx = new THREE.CanvasTexture(c); tx.magFilter = THREE.NearestFilter; tx.minFilter = THREE.NearestFilter; tx.generateMipmaps = false; tx.colorSpace = THREE.SRGBColorSpace; return tx; };
  const weave = (x, w, h) => { for (let y = 0; y < h; y += 2) { x.fillStyle = 'rgba(0,0,0,.10)'; x.fillRect(0, y, w, 1); } for (let q = 0; q < w; q += 4) { x.fillStyle = 'rgba(255,255,255,.05)'; x.fillRect(q, 0, 1, h); } };
  const veilTex = clothTex(72, 96, (x, w, h) => { const C = ['#40399a', '#7a3a90', '#b3302a']; for (let q = 0; q < w; q += 8) { x.fillStyle = C[(q / 8) % 3]; x.fillRect(q, 0, 8, h); x.fillStyle = '#e8dcc0'; x.fillRect(q + 7, 0, 1, h); } weave(x, w, h); x.fillStyle = '#e4b63e'; x.fillRect(0, 0, w, 3); x.fillRect(0, h - 3, w, 3); });
  const screenTex = clothTex(120, 96, (x, w, h) => { const C = ['#40399a', '#ece2c8', '#7a3a90', '#ece2c8', '#b3302a', '#ece2c8']; for (let q = 0; q < w; q += 10) { x.fillStyle = C[(q / 10) % 6]; x.fillRect(q, 0, 10, h); } weave(x, w, h);
    x.fillStyle = '#e4b63e'; x.fillRect(0, 0, w, 3); for (const yy of [30, 62]) for (let q = 5; q < w; q += 12) { x.beginPath(); x.moveTo(q, yy - 5); x.lineTo(q + 5, yy); x.lineTo(q, yy + 5); x.lineTo(q - 5, yy); x.fill(); } });
  const cloth = (tex, wd, ht) => { const gm = new THREE.PlaneGeometry(wd, ht); gm.translate(0, -ht / 2, 0); gm.rotateY(Math.PI / 2); const m = new THREE.Mesh(gm, new THREE.MeshLambertMaterial({ map: tex, side: THREE.DoubleSide })); m.castShadow = true; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const VH = .66, VY0 = .74;                         // the veil hangs from a rail at this height above the floor, and is this tall
  const veilM = cloth(veilTex, 2 * THW - .06, VH);
  const scrM = cloth(screenTex, 2 * THW - .06, .62);
  const mkCol = (sd, x, z, h, baseCol, baseSz) => { const root = new THREE.Group(); root.position.set(x, FY, z);
    const base = mkG(sd, b => { b.box(baseCol[0], [0, .016, 0], [baseSz, .032, baseSz], [0, 0, 0], .01); b.box(baseCol[1], [0, .04, 0], [baseSz - .02, .016, baseSz - .02], [0, 0, 0], .01); }); root.add(base);
    const wood = mkG(sd + 1, b => { b.box('#8e5e32', [0, h / 2, 0], [.04, h, .04], [0, 0, 0], .02); }); wood.position.y = .048; wood.scale.y = .001; root.add(wood);
    const gold = mkG(sd + 2, b => { b.box('#e4b63e', [0, h / 2, 0], [.05, h, .05], [0, 0, 0], .014); b.box('#f4d060', [0, h - .006, 0], [.062, .02, .062], [0, 0, 0], .008); }); gold.position.y = .048; gold.scale.y = .001; root.add(gold);
    root.visible = false; g.add(root); return { root, base, wood, gold, h }; };
  const VCOL = [0, 1, 2, 3].map(k => mkCol(8600 + k * 4, VX, ZN + (2 * THW) * (k + .5) / 4, VY0 - .05, ['#d8dce4', '#bcc2cc'], .08));      // four columns on bases of silver
  const SCOL = [0, 1, 2, 3, 4].map(k => mkCol(8700 + k * 4, XE, ZN + (2 * THW) * k / 4, VY0 - .02, ['#b2743c', '#9a6030'], .085));          // five columns on bases of bronze (26:37)
  const vRail = mkM(8650, b => { b.box('#e4b63e', [0, 0, 0], [.022, .022, 2 * THW], [0, 0, 0], .01); }, false), sRail = mkM(8750, b => { b.box('#e4b63e', [0, 0, 0], [.022, .022, 2 * THW], [0, 0, 0], .01); }, false);
  const VFIG = [0, 1, 2].map(k => { const m = mkM(8660 + k, b => { cherubPix(b, mVeil, msVeil, 1.4, .012, .0); }); m.userData = { z: ZN + 2 * THW * (k + .5) / 3, ta: 35.2 + .4 * k }; return m; });
  // ---------------- the ark (25:10-16): acacia wood, gold inside and out, a molding of gold, four rings, two poles; the covenant goes inside
  const AL = .42, AW = .26, AH = .24, ATW = .02;
  const arkWood = mkM(7700, b => { b.box('#9c6a38', [0, ATW / 2, 0], [AL, ATW, AW], [0, 0, 0], .01);
    for (const s of [-1, 1]) { b.box('#9c6a38', [0, ATW + (AH - ATW) / 2, s * (AW / 2 - ATW / 2)], [AL, AH - ATW, ATW], [0, 0, 0], .01); b.box('#8e5e32', [s * (AL / 2 - ATW / 2), ATW + (AH - ATW) / 2, 0], [ATW, AH - ATW, AW - 2 * ATW], [0, 0, 0], .01); } });
  const arkOut = mkM(7701, b => { for (const s of [-1, 1]) { b.box('#e0b440', [0, AH / 2, s * (AW / 2 + .005)], [AL + .018, AH, .008], [0, 0, 0], .01); b.box('#d6a834', [s * (AL / 2 + .005), AH / 2, 0], [.008, AH, AW + .018], [0, 0, 0], .01); } b.box('#d6a834', [0, -.003, 0], [AL + .018, .008, AW + .018], [0, 0, 0], .01); });
  const arkIn = mkM(7702, b => { for (const s of [-1, 1]) { b.box('#ecc24a', [0, ATW + (AH - ATW) / 2, s * (AW / 2 - ATW - .004)], [AL - 2 * ATW, AH - ATW, .008], [0, 0, 0], .01); b.box('#e0b440', [s * (AL / 2 - ATW - .004), ATW + (AH - ATW) / 2, 0], [.008, AH - ATW, AW - 2 * ATW - .016], [0, 0, 0], .01); } b.box('#e4b83e', [0, ATW + .003, 0], [AL - 2 * ATW - .016, .006, AW - 2 * ATW - .016], [0, 0, 0], .01); });
  const arkMold = mkM(7703, b => { for (const s of [-1, 1]) { b.box('#f2cc58', [0, AH + .005, s * (AW / 2 + .002)], [AL + .03, .016, .014], [0, 0, 0], .008); b.box('#f2cc58', [s * (AL / 2 + .002), AH + .005, 0], [.014, .016, AW + .03], [0, 0, 0], .008); } });
  const ringM = [[-1, -1], [-1, 1], [1, -1], [1, 1]].map(([sx, sz], i) => { const m = mkM(7710 + i, b => { for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; b.box('#f0c850', [0, Math.cos(a) * .028, Math.sin(a) * .028], [.016, .012, .02], [a, 0, 0], .004); } }); m.userData = { x: sx * .14, z: sz * (AW / 2 + .03) }; return m; });
  const poleM = [-1, 1].map((s, i) => { const m = mkM(7720 + i, b => { b.box('#dcae3c', [0, 0, 0], [.82, .022, .022], [0, 0, 0], .008); b.box('#9c6a38', [.4, 0, 0], [.03, .018, .018], [0, 0, 0], .004); b.box('#9c6a38', [-.4, 0, 0], [.03, .018, .018], [0, 0, 0], .004); }); m.userData = { z: s * (AW / 2 + .03) }; return m; });
  const tabM = [-1, 1].map((s, i) => mkM(7730 + i, b => { b.box('#c4bcae', [0, 0, 0], [.07, .09, .016], [0, 0, 0], .006); b.add(G.ico0, '#c4bcae', [0, .045, 0], [.035, .022, .008], [0, 0, 0], .004); [.022, .005, -.012].forEach((y, k) => b.box('#7a7466', [0, y, .009], [.04 - k * .005, .004, .002], [0, 0, 0], 0)); }));
  const tabG = spriteGlow(0, 0, 0, .5, 0xfff0c8, 0); tabG.visible = false; g.add(tabG);
  const coverM = mkM(7740, b => { b.box('#ecc040', [0, .011, 0], [AL + .008, .022, AW + .008], [0, 0, 0], .008); b.box('#f4d060', [0, .023, 0], [AL - .03, .004, AW - .03], [0, 0, 0], .006); });
  const glintC = spriteGlow(0, 0, 0, .55, 0xfff0b0, 0); glintC.visible = false; g.add(glintC);
  // the two cherubim (25:18-20): golden winged figures at the two ends of the cover, their faces toward each other and toward the cover, their wings spread over it (cinematic interpretation: Scripture gives no shape)
  const cherubB = () => mkM(7750, b => { b.add(G.cyl6, '#e4b83e', [0, 0, 0], [.04, .1, .04], [0, 0, 0], .01); b.add(G.ico0, '#ecc44c', [0, .115, 0], [.04, .045, .04], [0, 0, 0], .01); b.add(G.ico0, '#f2cc58', [.014, .175, 0], [.026, .026, .026], [0, 0, 0], .01); b.box('#e4b83e', [.045, .115, 0], [.034, .016, .05], [0, 0, 0], .008); }, true);
  const CHMAT = new THREE.MeshLambertMaterial({ color: 0xe6ba40 }), CHF = Array.from({ length: 6 }, (_, i) => .1 + .2 * i);   // the feather angles of a wing (radians from upright, toward the other cherub)
  const CHER = [[-1, 7750], [1, 7751]].map(([s]) => { const grp = new THREE.Group(), body = cherubB(); g.remove(body); grp.add(body); body.visible = true; const wings = [];
    for (const z of [-1, 1]) { const w = new THREE.Group(); w.position.set(0, .13, z * .04); const fs = CHF.map((a, i) => { const L = .19 - .008 * i, gm = new THREE.BoxGeometry(.018, L, .008); gm.translate(0, L / 2, 0); const f = new THREE.Mesh(gm, i % 2 ? CHMAT : new THREE.MeshLambertMaterial({ color: 0xf0c850 })); f.castShadow = true; f.position.z = z * .004 * i; w.add(f); return f; }); grp.add(w); wings.push({ w, fs, z }); }
    grp.visible = false; grp.rotation.y = s > 0 ? Math.PI : 0; grp.userData = { s }; g.add(grp); return { grp, wings, s }; });
  // the light above the cover (25:22): a shape of light only, never a face and never a body
  const preS = shaft(1.5, .05, .15, [1, .9, .66], 1.0, .3); preS.visible = false; g.add(preS);
  const preG = spriteGlow(AK[0], SANY + .75, AK[1], 1.8, 0xfff0d0, 0); preG.visible = false; g.add(preG);
  const preG2 = spriteGlow(AK[0], SANY + .3, AK[1], .9, 0xffd890, 0); preG2.visible = false; g.add(preG2);
  // ---------------- the table (25:23-30): acacia overlaid with gold, a molding around it, and the bread before the LORD
  const TBLL = .30, TBW = .19, TBH = .17;
  const tblWood = mkM(7760, b => { b.box('#9c6a38', [0, TBH, 0], [TBLL, .024, TBW], [0, 0, 0], .01); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#8e5e32', [sx * (TBLL / 2 - .02), TBH / 2, sz * (TBW / 2 - .02)], [.022, TBH, .022], [0, 0, 0], .01); b.box('#8e5e32', [0, TBH - .03, 0], [TBLL - .06, .02, .014], [0, 0, 0], .01); });
  const tblGold = mkM(7761, b => { b.box('#e8bc44', [0, TBH + .015, 0], [TBLL + .004, .008, TBW + .004], [0, 0, 0], .008); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#dcae3c', [sx * (TBLL / 2 - .02), TBH / 2, sz * (TBW / 2 - .02)], [.028, TBH - .01, .028], [0, 0, 0], .008);
    for (const s of [-1, 1]) { b.box('#f2cc58', [0, TBH + .024, s * (TBW / 2 + .001)], [TBLL + .02, .014, .012], [0, 0, 0], .006); b.box('#f2cc58', [s * (TBLL / 2 + .001), TBH + .024, 0], [.012, .014, TBW + .02], [0, 0, 0], .006); } });
  const LOAF = Array.from({ length: 6 }, (_, k) => { const m = mkM(7770 + k, b => { b.add(G.cyl6, '#cf9a58', [0, 0, 0], [.036, .014, .036], [0, k, 0], .008); b.add(G.cyl6, '#dcaa68', [0, .013, 0], [.03, .004, .03], [0, k, 0], .006); }); m.userData = { x: (k % 2 ? .075 : -.075), z: 0, y: Math.floor(k / 2) * .018, t: 48.95 + .24 * k }; return m; });
  // ---------------- the lampstand (25:31-39): a stem and six branches of beaten gold, three on each side, seven lamps
  const LSH = .34, LST = .31;     // stem height; the height of the lamps on the branches
  const lsStem = mkM(7780, b => { b.add(G.cyl6, '#e4b83e', [0, 0, 0], [.058, .014, .058], [0, 0, 0], .008); b.add(G.cyl6, '#ecc44c', [0, .014, 0], [.034, .02, .034], [0, 0, 0], .008); b.box('#e4b83e', [0, LSH / 2, 0], [.014, LSH, .014], [0, 0, 0], .006);
    [.05, .1, .15, .2, .25].forEach((y, i) => b.add(G.ico0, '#f0c850', [0, y, 0], [.017, .012, .017], [0, i, 0], .006)); b.add(G.cyl6, '#ecc44c', [0, LSH, 0], [.02, .014, .02], [0, 0, 0], .006); });
  const LBR = [[.04, .13], [.07, .17], [.1, .21]].map(([d, ya], i) => mkM(7790 + i, b => { for (const s of [-1, 1]) { b.box('#e4b83e', [s * d / 2, ya, 0], [d, .012, .012], [0, 0, 0], .006); b.box('#e4b83e', [s * d, (ya + LST) / 2, 0], [.012, LST - ya, .012], [0, 0, 0], .006); b.add(G.ico0, '#f0c850', [s * d, ya, 0], [.014, .012, .014], [0, 0, 0], .006); b.add(G.ico0, '#f0c850', [s * d, ya + (LST - ya) * .5, 0], [.014, .011, .014], [0, 0, 0], .006); b.add(G.cyl6, '#ecc44c', [s * d, LST, 0], [.02, .014, .02], [0, 0, 0], .006); } }));
  const LAMPX = [-.1, -.07, -.04, 0, .04, .07, .1], LAMPY = [LST, LST, LST, LSH, LST, LST, LST];
  const LAMPT = [56.04, 56.2, 56.34, 55.94, 56.48, 56.62, 56.78];             // the seven lamps are lit one after the other (narration: seven lamps 55.94-56.85)
  const flameG = new THREE.ConeGeometry(.011, .036, 5); flameG.translate(0, .018, 0);
  const FLM = LAMPX.map((x, i) => { const m = new THREE.Mesh(flameG, new THREE.MeshBasicMaterial({ color: 0xffd070, toneMapped: false })); m.visible = false; g.add(m); const gl = spriteGlow(0, 0, 0, .12, 0xffa850, 0); gl.visible = false; g.add(gl); return { m, gl, x, y: LAMPY[i], t: LAMPT[i] }; });
  const lampL = new THREE.PointLight(0xffb060, 0, 2.2, 1.6); g.add(lampL); lampL.position.set(LS[0], SANY + .44, LS[1] + .14);
  // ---------------- the glow on the floor of the two rooms (26:33: the holy place and the holy of holies; cinematic interpretation: a soft warm light shows which is which)
  const holyG = pool(.62, 0xffc870, 0); holyG.visible = false; holyG.scale.set(1.25, 1, .75); holyG.position.set((VX + XE) / 2, SANY + .012, TC[1]); g.add(holyG);
  const hohG = pool(.42, 0xffd890, 0); hohG.visible = false; hohG.scale.set(1.05, 1, 1.1); hohG.position.set(XW + .45, SANY + .012, TC[1]); g.add(hohG);
  const exo26 = t => {
    const sid = SID, inter = INTER.includes(sid);
    hold(MO, 1, stMo, [.04, 1, 0], true);
    slab.visible = true;
    // ---- the sheets (26:1-14): they are laid on the terrace one after another (linen 3.1, goat hair 11.3, skins 15.3), taken away at the cut to the frames (17.7), and lowered over the standing frames at the setup (26.2-28.9)
    STR.forEach(o => {
      const flat = t >= o.tApp && t < 17.7, drape = t >= o.l0 && !inter;
      o.grp.visible = flat || drape; if (!o.grp.visible) return;
      if (flat) {
        const u = smooth(o.tApp, o.tApp + .55, t);
        o.grp.position.set(o.x, FY + o.fy + o.hov * (1 - u) * (1 - u), TC[1]); o.grp.scale.set(Math.max(.001, u), 1, 1); o.pivN.rotation.x = 0; o.pivS.rotation.x = 0;
        o.bands.forEach(m => { const k = smooth(m.userData.ta, m.userData.ta + .6, t); m.visible = k > .01; m.scale.set(1, 1, Math.max(.001, k)); });
        o.figs.forEach(m => { const k = smooth(m.userData.ta, m.userData.ta + .4, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
      } else {
        const u = smooth(o.l0, o.l1, t), k = smooth(o.l0 + .3, o.l1 + .15, t);
        o.grp.position.set(o.x, FY + WH + o.roofOff + .5 * (1 - u) * (1 - u), TC[1]); o.grp.scale.set(1, 1, 1); o.pivN.rotation.x = -k * Math.PI / 2; o.pivS.rotation.x = k * Math.PI / 2;
        o.bands.forEach(m => { m.visible = true; m.scale.set(1, 1, 1); }); o.figs.forEach(m => { m.visible = true; m.scale.setScalar(1); });
      } });
    // ---- the frames (26:15-25): each lies on the terrace, rises, takes its gold and its silver base
    FR.forEach(o => {
      const vis = t >= o.t0 - .4; o.root.visible = vis; if (!vis) return;
      const gs = smooth(o.t0 - .4, o.t0 - .05, t), e = smooth(o.t0, o.t0 + .8, t);
      o.root.scale.setScalar(Math.max(.001, gs)); o.tilt.rotation.x = o.lie * (1 - e);
      o.gold.scale.y = Math.max(.001, smooth(o.tg, o.tg + .45, t)); o.base.scale.y = Math.max(.001, smooth(o.ts, o.ts + .3, t));
    });
    // ---- the bars (26:26-29)
    BAR.forEach(o => { const u = smooth(o.t, o.t + .75, t); o.m.visible = t >= o.t - .01 && !(sid === 'mount');
      if (o.wall === 'W') o.m.position.set(XW - .035, o.y, TC[1] + (o.y > FY + .3 ? -1 : 1) * .9 * (1 - u)); else o.m.position.set(TC[0] + 1.3 * (1 - u), o.y, o.wall === 'N' ? ZN - .035 : ZS + .035); });
    // ---- the columns, the rail and the veil (26:31-33)
    VCOL.forEach((c, k) => { const tw = 31.55 + .12 * k, tg = 36.95 + .22 * k; c.root.visible = t >= tw; c.wood.visible = c.gold.visible = true;
      c.wood.scale.y = Math.max(.001, smooth(tw, tw + .6, t)); c.gold.scale.y = Math.max(.001, smooth(tg, tg + .5, t)); });
    { const u = smooth(32.0, 33.3, t); veilM.visible = u > .01; veilM.position.set(VX, FY + VY0, TC[1]); veilM.scale.set(1, Math.max(.001, u), 1); vRail.visible = t > 31.9; vRail.position.set(VX, FY + VY0 + .011, TC[1]); }
    VFIG.forEach((m, k) => { const q = smooth(m.userData.ta, m.userData.ta + .45, t); m.visible = q > .01 && smooth(32.0, 33.3, t) > .99; m.scale.setScalar(Math.max(.001, q)); m.position.set(VX + .006, FY + VY0 - VH * .52, m.userData.z); });
    { const k1 = ON(t, 40.9, 41.6, 42.0, 42.6), k2 = ON(t, 42.1, 42.8, 44.9, 45.6); holyG.visible = k1 > .01; holyG.material.opacity = .34 * k1; hohG.visible = k2 > .01; hohG.material.opacity = .42 * k2; }
    // ---- the ark of the covenant and its cover (26:34): it is lowered into the room behind the veil
    { const vis = t >= 45.55, u = smooth(45.6, 46.8, t), d = .5 * (1 - u) * (1 - u);
      [arkWood, arkOut, arkIn, arkMold].forEach(m => { m.visible = vis; m.scale.set(1, 1, 1); m.position.set(AK[0], SANY + d, AK[1]); });
      ringM.forEach(m => { m.visible = vis; m.scale.setScalar(1); m.position.set(AK[0] + m.userData.x, SANY + .06 + d, AK[1] + m.userData.z); });
      poleM.forEach(m => { m.visible = vis; m.position.set(AK[0], SANY + .06 + d, AK[1] + m.userData.z); });
      tabM.forEach((m, i) => { m.visible = vis; m.position.set(AK[0] + (i ? .05 : -.05), SANY + .076 + d, AK[1]); m.rotation.y = 0; });
      const uc = smooth(47.6, 48.5, t); coverM.visible = uc > .01; coverM.position.set(AK[0], SANY + AH + .55 * (1 - uc) * (1 - uc), AK[1]);
      { const k = ON(t, 48.3, 48.55, 48.7, 49.1); glintC.visible = k > .01; glintC.material.opacity = .8 * k; glintC.position.set(AK[0], SANY + AH + .04, AK[1]); }
      CHER.forEach((o, i) => { const uu = smooth(48.1 + .12 * i, 48.8 + .12 * i, t), wo = smooth(48.4 + .15 * i, 49.8 + .15 * i, t); o.grp.visible = uu > .01; o.grp.scale.setScalar(Math.max(.001, uu)); o.grp.position.set(AK[0] + o.s * .16, SANY + AH + .02, AK[1]);
        o.wings.forEach(({ w, fs, z }) => { w.rotation.x = z * .42 * wo; fs.forEach((f, j) => { f.rotation.z = -(CHF[j] * .93 * wo + .04 + .02 * j * (1 - wo)); f.rotation.x = 0; }); w.position.y = .13 + .003 * Math.sin(t * 1.7 + i); }); }); }
    // ---- the table on the north side (26:35): it is lowered, the bread is set on it
    { const u = smooth(49.3, 50.5, t), d = .5 * (1 - u) * (1 - u); tblWood.visible = tblGold.visible = t >= 49.25; tblWood.position.set(TB[0], SANY + d, TB[1]); tblGold.position.set(TB[0], SANY + d, TB[1]); }
    LOAF.forEach((m, k) => { const tt = 50.95 + .22 * k, uu = Math.min(1, Math.max(0, (t - tt) / .28)), d = m.userData; m.visible = t > tt; m.position.set(TB[0] + d.x, SANY + TBH + .02 + d.y + .14 * (1 - uu) * (1 - uu), TB[1] + d.z); });
    // ---- the lampstand on the south side (26:35): the stem, then the six branches
    { const u = smooth(52.2, 53.1, t); lsStem.visible = u > .01; lsStem.scale.set(1, Math.max(.001, u), 1); lsStem.position.set(LS[0], SANY, LS[1]);
      LBR.forEach((m, i) => { const ub = smooth(53.0 + .22 * i, 53.5 + .22 * i, t); m.visible = ub > .01; m.scale.set(Math.max(.001, ub), 1, 1); m.position.set(LS[0], SANY, LS[1]); }); }
    FLM.forEach(o => { o.m.visible = false; o.gl.visible = false; }); lampL.intensity = 0;
    // ---- the screen of the entrance and its five columns (26:36-37)
    SCOL.forEach((c, k) => { const tw = 54.4 + .12 * k, tg = 59.8 + .2 * k; c.root.visible = t >= tw; c.wood.scale.y = Math.max(.001, smooth(tw, tw + .6, t)); c.gold.scale.y = Math.max(.001, smooth(tg, tg + .5, t)); });
    { const u = smooth(55.4, 56.7, t); scrM.visible = u > .01; scrM.position.set(XE, FY + VY0 - .02, TC[1]); scrM.scale.set(1, Math.max(.001, u), 1); sRail.visible = t > 55.3; sRail.position.set(XE, FY + VY0 - .009, TC[1]); }
    preS.visible = preG.visible = preG2.visible = false; tabG.visible = false;
  };
  // ================================ Exodus 27 (27:1-21): the altar of burnt offering, the court of the tent, the oil for the lamp
  // The tent of Exodus 26 stands finished (exo26 at its last moment); the court, the altar and the lamp are new. Cinematic interpretation (Scripture gives measures, not pictures): the proportions,
  // the sand of the court, the place of the altar between the gate and the tent, the way the pieces rise, the people who bring the oil, the little priests of the cutaway.
  const CHT = .5, FC = FY - .02;                       // the hangings: five cubits, half the walls of the tent; the floor of the court (a little below the terrace of pale stone)
  const CCX = (CX0 + CX1) / 2, CCZ = (CZ0 + CZ1) / 2;
  const AX = 10.35, AZ = TC[1], QW = .62, QH = .38, QT = .04;       // the altar: centre, side (five cubits), height (three cubits), thickness of the planks
  const BRZ = ['#b8763a', '#c4823e', '#aa6a32'], BRH = '#d8924a', SLV = ['#d8dce4', '#c2c8d2'];
  const nsm = x => Math.max(.001, x);
  const rodB = (b, col, p0, p1, th) => { const dx = p1[0] - p0[0], dy = p1[1] - p0[1], dz = p1[2] - p0[2], L = Math.hypot(dx, dy, dz); b.box(col, [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2], [th, th, L], [-Math.asin(dy / L), Math.atan2(dx, dz), 0], .006); };
  // ---------------- the floor of the court: beaten earth, level with the terrace; a deep skirt hides the ground under it
  let CMIN = 9; for (let i = 0; i <= 14; i++) for (let j = 0; j <= 8; j++) CMIN = Math.min(CMIN, hC(CX0 - .35 + (CX1 + .9 - CX0 + .35) * i / 14, CZ0 - .35 + (CZ1 - CZ0 + .7) * j / 8));
  const cfloor = mkM(9101, b => { const dp = Math.max(.3, FC - CMIN + .16), x0 = CX0 - .35, x1 = CX1 + .9; b.box('#d0b782', [(x0 + x1) / 2, -dp / 2, CCZ], [x1 - x0, dp, CZ1 - CZ0 + .7], [0, 0, 0], .012);
    const r = rng(9102); for (let k = 0; k < 110; k++) { const x = CX0 + .1 + (CX1 + .8 - CX0 - .2) * r(), z = CZ0 + .1 + (CZ1 - CZ0 - .2) * r(); if (Math.abs(x - TC[0]) < TPX + .06 && Math.abs(z - TC[1]) < TPZ + .06) continue;
      b.box(['#c6ac76', '#d8c28e', '#bfa670', '#dac898'][k % 4], [x, .003, z], [.12 + .26 * r(), .006, .08 + .2 * r()], [0, r() * 3, 0], .02); } }, false);
  cfloor.position.y = FC; cfloor.receiveShadow = true;
  // ---------------- the posts of the court (27:9-19): twenty on each long side, ten at the west end, fifteen cubits of hangings and three posts on each side of the gate, four posts at the gate; bases of bronze, hooks and fillets of silver
  const PERI = [], GATEZ = [4.25, 4.7167, 5.1833, 5.65];
  for (let i = 0; i <= 20; i++) PERI.push([CX0 + (CX1 - CX0) * i / 20, CZ0, 'N']);
  for (const z of [3.55, 3.9, 4.25, 4.7167, 5.1833, 5.65, 6.0, 6.35]) PERI.push([CX1, z, 'E']);
  for (let i = 20; i >= 0; i--) PERI.push([CX0 + (CX1 - CX0) * i / 20, CZ1, 'S']);
  for (let i = 9; i >= 1; i--) PERI.push([CX0, CZ0 + (CZ1 - CZ0) * i / 10, 'W']);
  const NP = PERI.length;
  const POSTS = PERI.map(([x, z, side], k) => { const al = (side === 'N' || side === 'S'), sd = 9200 + k * 4;
    const shaft = mkM(sd, b => { b.add(G.cyl6, '#e2cfa4', [0, .045, 0], [.021, CHT - .045, .021], [0, 0, 0], .01); }, true);
    const base = mkM(sd + 1, b => { b.add(G.cylT, BRZ[k % 3], [0, 0, 0], [.056, .036, .056], [0, 0, 0], .01); b.add(G.cyl6, BRH, [0, .036, 0], [.036, .012, .036], [0, 0, 0], .008); }, false);
    const top = mkM(sd + 2, b => { b.add(G.cyl6, SLV[0], [0, CHT - .075, 0], [.03, .024, .03], [0, 0, 0], .008); b.add(G.ico0, SLV[1], [0, CHT + .004, 0], [.026, .026, .026], [0, 0, 0], .008);
      for (const s of [-1, 1]) b.box(SLV[0], al ? [s * .028, CHT - .03, 0] : [0, CHT - .03, s * .028], al ? [.026, .014, .014] : [.014, .014, .026], [0, 0, 0], .008); }, false);
    const o = { x, z, side, k, shaft, base, top, gate: side === 'E' && GATEZ.some(q => Math.abs(q - z) < .01) };
    o.t0 = 27.8 + 1.6 * k / (NP - 1); o.tb = 32.55 + 1.05 * k / (NP - 1); o.tt = 33.95 + 1.15 * k / (NP - 1);
    for (const m of [shaft, base, top]) m.position.set(x, FC, z); return o; });
  // ---------------- the hangings of fine linen (27:9-15), five cubits high: they unroll downward from the hooks
  const HANGS = [];
  for (let k = 0; k < NP; k++) { const a = POSTS[k], c = POSTS[(k + 1) % NP]; if (a.gate && c.gate) continue;
    const dx = c.x - a.x, dz = c.z - a.z, w = Math.hypot(dx, dz), ry = Math.abs(dx) > Math.abs(dz) ? 0 : Math.PI / 2, hh = CHT - .06;
    const m = mkM(9500 + k, b => { b.box('#f2ead8', [0, -hh / 2, 0], [w - .014, hh, .012], [0, 0, 0], .012); for (let q = -1; q <= 1; q++) b.box('#e6dcc4', [q * w * .27, -hh / 2, 0], [.022, hh - .012, .016], [0, 0, 0], .01); b.box('#e0d6bc', [0, -hh + .008, 0], [w - .014, .016, .016], [0, 0, 0], .01); }, false);
    m.position.set((a.x + c.x) / 2, FC + CHT - .03, (a.z + c.z) / 2); m.rotation.y = ry; HANGS.push({ m, t0: 29.9 + 2.0 * k / (NP - 1), k }); }
  // ---------------- the screen of the gate (27:16): twenty cubits of violet, purple and scarlet yarn and fine linen, embroidered, on four posts
  const gateM = cloth(screenTex, GATEZ[3] - GATEZ[0] - .04, CHT - .06);
  // ---------------- the tent pegs of bronze (27:19) with their cords to the posts
  const PEGS = []; { const pts = [[CX0, CZ0, -1, -1], [CX1, CZ0, 1, -1], [CX0, CZ1, -1, 1], [CX1, CZ1, 1, 1]];
    const pk2 = []; pts.forEach(([x, z, sx, sz]) => pk2.push([x + sx * .13, z + sz * .15, x, z]));
    for (const i of [5, 10, 15]) { const x = CX0 + (CX1 - CX0) * i / 20; pk2.push([x, CZ0 - .22, x, CZ0]); pk2.push([x, CZ1 + .22, x, CZ1]); }
    pk2.push([CX0 - .22, CCZ, CX0, CCZ - .035]); pk2.push([CX1 + .22, 3.55 - .12, CX1, 3.55]); pk2.push([CX1 + .22, 6.35 + .12, CX1, 6.35]);
    pk2.forEach(([px, pz, qx, qz], k) => { const dxz = Math.hypot(px - qx, pz - qz), ux = (px - qx) / dxz, uz = (pz - qz) / dxz;
      const m = mkM(9700 + k, b => { b.box(BRZ[k % 3], [0, .07, 0], [.026, .14, .026], [0, 0, 0], .01); b.box(BRH, [0, .15, 0], [.046, .02, .046], [0, 0, 0], .008); rodB(b, '#7a5a38', [0, .15, 0], [qx - px, CHT - .03 - 0, qz - pz], .01); }, false);
      m.position.set(px, FC, pz); PEGS.push({ m, t0: 41.55 + .17 * k, k }); }); }
  // ---------------- the altar of burnt offering (27:1-8): acacia planks, hollow, a horn at each corner, covered in bronze
  const mkWall = (k, side) => { const al = side === 'N' || side === 'S', L = al ? QW : QW - 2 * QT, s = (side === 'N' || side === 'W') ? -1 : 1;
    return mkM(9300 + k, b => { for (let q = 0; q < 3; q++) b.box(['#9a6a38', '#8c5e32', '#a6743f'][(q + k) % 3], [0, QH * (q + .5) / 3, 0], al ? [L, QH / 3 - .004, QT] : [QT, QH / 3 - .004, L], [0, 0, 0], .02); }, true); };
  const ALTW = ['N', 'E', 'S', 'W'].map((sd, k) => { const m = mkWall(k, sd), al = sd === 'N' || sd === 'S', s = (sd === 'N' || sd === 'W') ? -1 : 1; m.position.set(AX + (al ? 0 : s * (QW / 2 - QT / 2)), FC, AZ + (al ? s * (QW / 2 - QT / 2) : 0)); return { m, t0: 2.65 + .22 * k, sd }; });
  const altIn = mkM(9310, b => { b.box('#2e2620', [0, .045, 0], [QW - 2 * QT - .004, .02, QW - 2 * QT - .004], [0, 0, 0], .02); b.box('#4a403a', [-.08, .058, .06], [.14, .008, .1], [0, .4, 0], .02); b.box('#3a322c', [.1, .058, -.07], [.12, .008, .12], [0, -.3, 0], .02); }, false);
  altIn.position.set(AX, FC, AZ);
  const mkSheet = (k, sd) => { const al = sd === 'N' || sd === 'S', s = (sd === 'N' || sd === 'W') ? -1 : 1;
    const m = mkM(9320 + k, b => { b.box(BRZ[k % 3], [0, QH / 2, 0], al ? [QW + .032, QH, .012] : [.012, QH, QW + .032], [0, 0, 0], .02); for (const yy of [QH / 3, 2 * QH / 3]) b.box(BRH, [0, yy, 0], al ? [QW + .034, .006, .014] : [.014, .006, QW + .034], [0, 0, 0], .01);
      b.box(BRH, [0, QH - .004, 0], al ? [QW + .034, .012, .016] : [.016, .012, QW + .034], [0, 0, 0], .01); }, false);
    m.position.set(AX + (al ? 0 : s * (QW / 2 + .006)), FC, AZ + (al ? s * (QW / 2 + .006) : 0)); return { m, t0: 7.3 + .16 * k }; };
  const ALTB = ['N', 'E', 'S', 'W'].map((sd, k) => mkSheet(k, sd));
  const rimM = mkM(9330, b => { for (const s of [-1, 1]) { b.box(BRH, [0, QH + .005, s * (QW / 2 + .005)], [QW + .05, .012, .03], [0, 0, 0], .01); b.box(BRH, [s * (QW / 2 + .005), QH + .005, 0], [.03, .012, QW - .02], [0, 0, 0], .01); } }, false);
  rimM.position.set(AX, FC, AZ);
  const hornB = (b, col, sx, sz, f) => { b.box(col, [sx * .004 * f, .03 * f, sz * .004 * f], [.05 * f, .06 * f, .05 * f], [0, 0, 0], .012); b.box(col, [sx * .012 * f, .075 * f, sz * .012 * f], [.04 * f, .05 * f, .04 * f], [sz * .22, 0, -sx * .22], .012); b.box(col, [sx * .028 * f, .115 * f, sz * .028 * f], [.027 * f, .04 * f, .027 * f], [sz * .5, 0, -sx * .5], .012); };
  const HORN = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sz], k) => { const cx = AX + sx * (QW / 2 - .035), cz = AZ + sz * (QW / 2 - .035);
    const wd = mkM(9340 + k, b => hornB(b, '#9a6a38', sx, sz, 1), true), br = mkM(9350 + k, b => hornB(b, BRZ[k % 3], sx, sz, 1.16), false);
    wd.position.set(cx, FC + QH, cz); br.position.set(cx, FC + QH - .004, cz); return { wd, br, tw: 5.95 + .3 * k, tb: 7.75 + .12 * k }; });
  // the grating (27:4-5): a ledge round the altar and a net of bronze under it, reaching half way up; the four rings at its corners (27:4) and the poles (27:6-7)
  const GOFF = QW / 2 + .04, GL = .2;
  const ledgeM = mkM(9360, b => { for (const s of [-1, 1]) { b.box(BRH, [0, 0, s * (GOFF + .01)], [2 * GOFF + .08, .014, .06], [0, 0, 0], .01); b.box(BRH, [s * (GOFF + .01), 0, 0], [.06, .014, 2 * GOFF - .04], [0, 0, 0], .01); } }, false);
  const netM = mkM(9361, b => { const n = 13; for (let i = 0; i <= n; i++) { const u = -GOFF + 2 * GOFF * i / n; for (const s of [-1, 1]) { b.box(BRZ[i % 3], [u, -.06, s * GOFF], [.01, .12, .01], [0, 0, 0], .01); b.box(BRZ[i % 3], [s * GOFF, -.06, u], [.01, .12, .01], [0, 0, 0], .01); } }
    for (const yy of [-.03, -.07, -.11]) for (const s of [-1, 1]) { b.box(BRH, [0, yy, s * GOFF], [2 * GOFF, .008, .008], [0, 0, 0], .008); b.box(BRH, [s * GOFF, yy, 0], [.008, .008, 2 * GOFF], [0, 0, 0], .008); } }, false);
  ledgeM.position.set(AX, FC + GL, AZ); netM.position.set(AX, FC + GL, AZ);
  const RGY = GL - .05, RGX = QW / 2 + .075, RGZ = QW / 2 + .03;
  const RINGS27 = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sz], k) => { const m = mkM(9370 + k, b => { for (const s of [-1, 1]) { b.box(BRH, [0, s * .031, 0], [.076, .014, .02], [0, 0, 0], .008); b.box(BRH, [s * .031, 0, 0], [.014, .076, .02], [0, 0, 0], .008); } }, false); m.position.set(AX + sx * RGX, FC + RGY, AZ + sz * RGZ); return { m, t0: 18.3 + .13 * k }; });
  const POLES = [-1, 1].map((sx, k) => { const m = mkM(9380 + k, b => { b.box(BRZ[k], [0, 0, 0], [.03, .03, 1.34], [0, 0, 0], .01); for (const s of [-1, 1]) b.box('#8c5e32', [0, 0, s * .68], [.034, .034, .03], [0, 0, 0], .01); b.box(BRH, [0, .016, 0], [.012, .004, 1.3], [0, 0, 0], .006); }, true); m.position.set(AX + sx * RGX, FC + RGY, AZ); return { m, t0: 19.0 + .12 * k }; });
  // the utensils (27:3): ash pots, shovels, basins, forks and fire pans, all of bronze, laid on a mat of reeds south of the altar
  const UZ = AZ + .56;
  const matM = mkM(9400, b => { b.box('#e0d0a4', [0, .005, 0], [1.02, .01, .5], [0, 0, 0], .014); for (let i = 0; i < 12; i++) b.box(i % 2 ? '#d4c294' : '#e8d8ae', [-.47 + i * .085, .011, 0], [.04, .003, .48], [0, 0, 0], .01); }, false); matM.position.set(AX, FC, UZ + .02);
  const utB = (k, f, t0, x, z, ry) => { const m = mkM(9410 + k, f, true); m.position.set(AX + x, FC + .01, UZ + z); m.rotation.y = ry; return { m, t0, x, z }; };
  const UT = [
    utB(0, b => { b.add(G.cylT, BRZ[0], [0, 0, 0], [.044, .07, .044], [0, 0, 0], .01); b.add(G.cyl6, BRH, [0, .07, 0], [.03, .014, .03], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .082, 0], [.022, .004, .022], [0, 0, 0], .01); }, 9.85, -.4, -.08, 0),
    utB(1, b => { b.add(G.cylT, BRZ[1], [0, 0, 0], [.044, .07, .044], [0, 0, 0], .01); b.add(G.cyl6, BRH, [0, .07, 0], [.03, .014, .03], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .082, 0], [.022, .004, .022], [0, 0, 0], .01); }, 10.45, -.26, -.08, 0),
    utB(2, b => { b.box(BRZ[2], [0, .004, .03], [.012, .008, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.08], [.07, .01, .08], [0, 0, 0], .01); }, 11.6, -.12, .06, .35),
    utB(3, b => { b.box(BRZ[0], [0, .004, .03], [.012, .008, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.08], [.07, .01, .08], [0, 0, 0], .01); }, 11.8, -.02, .06, -.2),
    utB(4, b => { b.add(G.cylT, BRZ[1], [0, 0, 0], [.062, .034, .062], [0, 0, 0], .01); b.add(G.cyl6, '#7a4a28', [0, .034, 0], [.048, .004, .048], [0, 0, 0], .01); }, 12.25, .12, -.08, 0),
    utB(5, b => { b.add(G.cylT, BRZ[2], [0, 0, 0], [.062, .034, .062], [0, 0, 0], .01); b.add(G.cyl6, '#7a4a28', [0, .034, 0], [.048, .004, .048], [0, 0, 0], .01); }, 12.5, .27, -.08, 0),
    utB(6, b => { b.box(BRZ[0], [0, .006, .05], [.012, .012, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.06], [.07, .012, .014], [0, 0, 0], .01); for (const s of [-1, 1, 0]) b.box(BRH, [s * .03, .006, -.1], [.008, .01, .07], [0, 0, 0], .01); }, 13.0, .4, .08, .25),
    utB(7, b => { b.box(BRZ[1], [0, .006, .05], [.012, .012, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.06], [.07, .012, .014], [0, 0, 0], .01); for (const s of [-1, 1, 0]) b.box(BRH, [s * .03, .006, -.1], [.008, .01, .07], [0, 0, 0], .01); }, 13.2, .3, .1, -.3),
    utB(8, b => { b.add(G.cylT, BRZ[2], [0, 0, 0], [.05, .02, .05], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .02, 0], [.04, .003, .04], [0, 0, 0], .01); b.box(BRZ[1], [0, .012, .1], [.014, .014, .12], [0, 0, 0], .01); }, 13.7, -.34, .12, 0),
    utB(9, b => { b.add(G.cylT, BRZ[0], [0, 0, 0], [.05, .02, .05], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .02, 0], [.04, .003, .04], [0, 0, 0], .01); b.box(BRZ[1], [0, .012, .1], [.014, .014, .12], [0, 0, 0], .01); }, 13.95, -.2, .12, .2)];
  const glintU = spriteGlow(0, 0, 0, .34, 0xffc070, 0); glintU.visible = false; g.add(glintU);
  const glintA = spriteGlow(0, 0, 0, .5, 0xffc070, 0); glintA.visible = false; g.add(glintA);
  // ---------------- the oil (27:20): olives crushed in a stone mortar, the clear oil in a jar of glass; the jars the Israelites bring
  const OX = 11.35, OZ = 5.82;
  const mortar = mkM(9450, b => { b.add(G.cylT, '#a29a8c', [0, 0, 0], [.1, .1, .1], [0, 0, 0], .012); b.add(G.cyl6, '#3a342c', [0, .1, 0], [.074, .004, .074], [0, 0, 0], .01); const r = rng(9451); for (let i = 0; i < 9; i++) b.add(G.ico0, ['#4a3a5a', '#5a6a3a', '#3a2a40'][i % 3], [(r() - .5) * .1, .108, (r() - .5) * .1], [.014, .012, .014], [0, 0, 0], .01); }, true); mortar.position.set(OX, FC, OZ);
  const pestle = mkM(9452, b => { b.add(G.cyl6, '#9a9284', [0, 0, 0], [.02, .17, .02], [0, 0, 0], .01); b.add(G.ico0, '#a8a090', [0, .175, 0], [.03, .026, .03], [0, 0, 0], .01); }, true);
  const bowlOl = mkM(9453, b => { b.add(G.cylT, '#b88a54', [0, 0, 0], [.07, .05, .07], [0, 0, 0], .01); const r = rng(9454); for (let i = 0; i < 12; i++) b.add(G.ico0, ['#4a3a5a', '#5a6a3a', '#3a2a40', '#6a7a40'][i % 4], [(r() - .5) * .08, .052 + .01 * r(), (r() - .5) * .08], [.014, .012, .014], [0, 0, 0], .01); }, true); bowlOl.position.set(OX - .22, FC, OZ + .05);
  const glassM = new THREE.Mesh(new THREE.CylinderGeometry(.052, .046, .17, 8, 1, true), new THREE.MeshLambertMaterial({ color: 0xf0ead0, transparent: true, opacity: .32, depthWrite: false, side: THREE.DoubleSide })); glassM.visible = false; g.add(glassM);
  const glassB = mkM(9455, b => { b.add(G.cyl6, '#e8e0c4', [0, 0, 0], [.05, .006, .05], [0, 0, 0], .01); b.add(G.cyl6, '#e8e0c4', [0, .17, 0], [.054, .01, .054], [0, 0, 0], .01); }, false);
  const oilBasic = new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false });
  const oilCol = new THREE.Mesh(new THREE.CylinderGeometry(.044, .042, .15, 8), oilBasic); oilCol.visible = false; g.add(oilCol);
  const oilStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), oilBasic); oilStr.visible = false; g.add(oilStr);
  const oilGl = spriteGlow(0, 0, 0, .3, 0xffd070, 0); oilGl.visible = false; g.add(oilGl);
  const JARS27 = [0, 1, 2].map(k => mkM(9460 + k, b => { b.add(G.cylT, ['#b87a4a', '#a8683c', '#c08650'][k], [0, 0, 0], [.07, .17, .07], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [0, .17, 0], [.036, .04, .036], [0, 0, 0], .01); b.add(G.cyl6, '#e8c864', [0, .207, 0], [.028, .003, .028], [0, 0, 0], .01); }, true));
  // ---------------- the lamp (27:20-21): the seven lamps of the lampstand burn through the night; the little priests of the cutaway
  const LIT27 = [49.25, 49.45, 49.65, 49.05, 49.85, 50.05, 50.25];
  const gateLt = new THREE.PointLight(0xffb060, 0, 5, 1.4); g.add(gateLt); gateLt.position.set(XE + .4, SANY + .5, TC[1]);
  const exo27 = t => {
    const sid = SID;
    exo26(62.5);                                  // the tent stands finished
    cfloor.visible = true;
    // ---- the posts, the hangings, the gate (27:9-19)
    POSTS.forEach(o => { const u = smooth(o.t0, o.t0 + .5, t), ub = smooth(o.tb, o.tb + .35, t), ut = smooth(o.tt, o.tt + .3, t);
      o.shaft.visible = u > .01; o.shaft.scale.set(1, nsm(u), 1); o.base.visible = ub > .01; o.base.scale.set(.6 + .4 * ub, nsm(ub), .6 + .4 * ub); o.top.visible = ut > .01 && u > .99; o.top.scale.setScalar(nsm(ut)); o.top.position.y = FC + CHT * (1 - nsm(ut)); });
    HANGS.forEach(o => { const u = smooth(o.t0, o.t0 + .55, t), ps = POSTS[o.k]; o.m.visible = u > .01 && ps.shaft.visible; o.m.scale.set(1, nsm(u), 1); });
    { const u = smooth(37.7, 38.9, t); gateM.visible = u > .01; const gz = 1 - .7 * smooth(43.6, 44.5, t); gateM.position.set(CX1, FC + CHT - .03, CCZ + (1 - gz) * (GATEZ[3] - GATEZ[0] - .04) / 2); gateM.scale.set(1, nsm(u), gz); }   // the curtain is drawn aside to the south post when the oil is brought in
    PEGS.forEach(o => { const u = smooth(o.t0, o.t0 + .35, t); o.m.visible = u > .01; o.m.position.y = FC + .26 * (1 - u) * (1 - u); o.m.scale.setScalar(nsm(.4 + .6 * u)); });
    // ---- the altar (27:1-8)
    ALTW.forEach(o => { const u = smooth(o.t0, o.t0 + .9, t); o.m.visible = u > .01; o.m.scale.set(1, nsm(u), 1); });
    altIn.visible = t > 2.9;
    ALTB.forEach(o => { const u = smooth(o.t0, o.t0 + .7, t); o.m.visible = u > .01; o.m.scale.set(1, nsm(u), 1); });
    { const u = smooth(8.0, 8.45, t); rimM.visible = u > .01; rimM.scale.set(nsm(.9 + .1 * u), nsm(u), nsm(.9 + .1 * u)); }
    HORN.forEach(o => { const u = smooth(o.tw, o.tw + .7, t), ub = smooth(o.tb, o.tb + .5, t); o.wd.visible = u > .01 && ub < .99; o.wd.scale.set(1, nsm(u), 1); o.br.visible = ub > .01; o.br.scale.set(nsm(ub), nsm(ub), nsm(ub)); });
    { const u = smooth(8.1, 8.35, t) * (1 - smooth(8.4, 8.9, t)); glintA.visible = u > .01; glintA.material.opacity = .8 * u; glintA.position.set(AX + .2, FC + QH + .1, AZ + .2); }
    // ---- the grating, the rings, the poles (27:4-7)
    { const u = smooth(17.05, 17.45, t), un = smooth(17.4, 18.1, t); ledgeM.visible = u > .01; ledgeM.scale.set(nsm(1.2 - .2 * u), nsm(u), nsm(1.2 - .2 * u)); netM.visible = un > .01; netM.scale.set(1, nsm(un), 1); }
    RINGS27.forEach(o => { const u = smooth(o.t0, o.t0 + .3, t); o.m.visible = u > .01; o.m.scale.setScalar(nsm(u)); });
    POLES.forEach(o => { const u = smooth(o.t0, o.t0 + .9, t); o.m.visible = u > .01; o.m.position.z = AZ + 1.25 * (1 - u) * (1 - u); });
    // ---- the utensils (27:3)
    { const u = smooth(9.6, 10.0, t); matM.visible = u > .01; matM.scale.set(nsm(u), 1, nsm(u)); }
    UT.forEach(o => { const u = Math.min(1, Math.max(0, (t - o.t0) / .42)); o.m.visible = u > 0; o.m.position.y = FC + .01 + .3 * (1 - u) * (1 - u) + (u >= 1 ? 0 : 0); o.m.scale.setScalar(nsm(.5 + .5 * smooth(0, .3, u))); });
    { const u = ON(t, 14.45, 14.9, 15.3, 15.9), f = smooth(14.45, 15.7, t); glintU.visible = u > .01; glintU.material.opacity = .75 * u; glintU.position.set(AX - .45 + .9 * f, FC + .12, UZ); }
    // ---- the oil (27:20)
    { const sh = sid === 'olives'; const on = t >= 46.2 && t < 49.0; mortar.visible = on; pestle.visible = on; bowlOl.visible = on;
      const pp = Math.sin((t - 46.8) * 7.5), ph = .09 + .06 * Math.max(0, pp) * smooth(46.6, 47.0, t); pestle.position.set(OX + .006 * Math.sin(t * 7.5), FC + (.095 + ph * .9) , OZ); pestle.rotation.z = .05 * Math.sin(t * 7.5); pestle.rotation.x = .04 * Math.cos(t * 7.5);
      const kj = smooth(47.0, 47.4, t), fill = smooth(47.2, 48.6, t);
      glassM.visible = on; glassB.visible = on; oilCol.visible = on && fill > .02; oilGl.visible = on && fill > .02; oilStr.visible = false;
      glassM.position.set(OX + .22, FC + .085, OZ - .03); glassB.position.set(OX + .22, FC, OZ - .03);
      oilCol.scale.set(1, nsm(fill), 1); oilCol.position.set(OX + .22, FC + .004 + .075 * fill, OZ - .03);
      oilStr.scale.set(.007, .2, .007); oilStr.position.set(OX + .22, FC + .17 + .1 - .0, OZ - .03); oilStr.scale.set(.007, .2 + .0, .007);
      oilGl.material.opacity = (.35 + .5 * fill) * (.9 + .1 * Math.sin(t * 9)); oilGl.position.set(OX + .22, FC + .06 + .12 * fill, OZ - .03); }
    // ---- the lamps (27:20-21): the flames, lit one after the other
    { let lit = 0; FLM.forEach((o, i) => { const k = smooth(LIT27[i], LIT27[i] + .25, t), fl = .86 + .08 * Math.sin(t * 11 + i * 2.1) + .06 * Math.sin(t * 19 + i); lit += k;
      o.m.visible = k > .01; o.m.position.set(LS[0] + o.x, SANY + o.y + .012, LS[1]); o.m.scale.set(k, k * fl, k); o.gl.visible = k > .01; o.gl.position.set(LS[0] + o.x, SANY + o.y + .045, LS[1]); o.gl.material.opacity = .85 * k * fl; });
      lampL.intensity = (.2 + .4 * lit) * (.92 + .08 * Math.sin(t * 13.3)); }
    { const k = smooth(55.0, 58.5, t); gateLt.intensity = 1.1 * k * (.94 + .06 * Math.sin(t * 12.1)); }
  };
  // ================================ Exodus 28 (28:1-43): the garments of the priests
  // Scripture: Aaron and his sons Nadab, Abihu, Eleazar and Ithamar are brought near to serve as priests (28:1); holy garments for glory and for beauty, made by skilled workers (28:2-5): gold, violet, purple, scarlet yarn and fine twisted linen;
  // the ephod with two onyx stones on its shoulder pieces, six names of the sons of Israel on each (28:6-14); the breastplate of judgment with twelve stones in four rows, one for each tribe, each engraved with its name (28:15-21), worn over the heart (28:29-30);
  // the robe of the ephod with golden bells and pomegranates of violet, purple and scarlet yarn on its hem, whose sound is heard when he enters and leaves (28:31-35); the turban with a plate of pure gold engraved "Sacred to the LORD" (28:36-38);
  // tunics, sashes and caps for his sons, for glory and beauty, and the anointing and ordaining of them (28:39-43).
  // Cinematic interpretation (Scripture gives the pieces, not the pictures): the workshop and the workers, the loom, the table, the spools of yarn, the way the pieces are laid out, how Aaron enters the holy place and walks, the little engraved marks (no letters are shown),
  // the colors of the twelve stones (the identification of the stones is uncertain), the oil poured at the anointing, the court at night. The tent and the court of Exodus 26 and 27 stand finished.
  const COLS8 = ['#40399a', '#e8dcc0', '#7a3a90', '#e8dcc0', '#b3302a', '#e8dcc0'];   // violet, linen, purple, linen, scarlet, linen (the colors of the screens of Exodus 26-27)
  const GOLD8 = '#e4b63e', GOLDH8 = '#f4d060';
  const TH8 = .2, TY8 = WKY + TH8;                                                  // the table: height; its top
  // ---------------- the workshop: a floor of beaten earth south of the court, the long table, the cloth wall behind it, the loom
  let WMIN = 9; for (let i = 0; i <= 12; i++) for (let j = 0; j <= 8; j++) WMIN = Math.min(WMIN, hC(WKP[0] - 1.3 + 2.6 * i / 12, WKP[1] - .95 + 1.9 * j / 8));
  const wkMat = mkM(9801, b => { const dp = Math.max(.3, WKY - WMIN + .16); b.box('#d0b782', [0, -dp / 2, 0], [2.6, dp, 1.9], [0, 0, 0], .012);
    const r = rng(9802); for (let k = 0; k < 46; k++) b.box(['#c6ac76', '#d8c28e', '#bfa670', '#dac898'][k % 4], [(r() - .5) * 2.4, .003, (r() - .5) * 1.7], [.1 + .22 * r(), .006, .08 + .16 * r()], [0, r() * 3, 0], .02); }, false);
  const wkTable = mkM(9803, b => { b.box('#8c6a42', [0, TH8 - .01, 0], [1.7, .02, .5], [0, 0, 0], .02); for (let q = -2; q <= 2; q++) b.box('#7a5a36', [0, TH8 + .0005, q * .1], [1.69, .002, .006], [0, 0, 0], .01);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .78, TH8 / 2 - .01, sz * .2], [.03, TH8 - .02, .03], [0, 0, 0], .02);
    for (const sz of [-1, 1]) b.box('#6a4a2a', [0, .05, sz * .2], [1.56, .02, .02], [0, 0, 0], .02); }, true);
  const wkBack = mkM(9804, b => { for (const s of [-1, 1]) b.box('#7a5a38', [s * 1.12, .3, 0], [.035, .6, .035], [0, 0, 0], .02); b.box('#7a5a38', [0, .6, 0], [2.3, .03, .03], [0, 0, 0], .02);
    for (let k = 0; k < 9; k++) b.box(k % 2 ? '#d4c6a0' : '#dccfac', [-1.0 + k * .25, .42, 0], [.25, .36, .008], [0, 0, 0], .012); }, true);
  const LMX = 1.02;                                                                  // the loom, east of the table: its centre
  const wkLoom = mkM(9805, b => { for (const s of [-1, 1]) b.box('#7a5a38', [LMX + s * .2, .24, 0], [.03, .48, .03], [0, 0, 0], .02); for (const yy of [.08, .44]) b.box('#6a4a2a', [LMX, yy, 0], [.46, .03, .03], [0, 0, 0], .02);
    for (let k = 0; k < 13; k++) b.box('#efe6d0', [LMX - .18 + k * .03, .26, 0], [.004, .34, .004], [0, 0, 0], .01); b.box('#8a6a3a', [LMX, .3, .03], [.4, .012, .012], [0, 0, 0], .02); }, true);
  const wkWeave = mkM(9806, b => { const C = ['#40399a', '#e8dcc0', '#7a3a90', '#e8dcc0', '#b3302a', '#e8bc44']; for (let k = 0; k < 14; k++) b.box(C[k % 6], [LMX, .006 + .012 * k, 0], [.37, .012, .014], [0, 0, 0], .03); }, true);
  [wkMat, wkBack].forEach(m => m.position.set(WKP[0], WKY, WKP[1])); wkBack.position.z = WKP[1] - .66; wkMat.position.y = WKY - .004; wkTable.position.set(WKP[0], WKY, WKP[1]); wkLoom.position.set(WKP[0], WKY, WKP[1] - .12); wkWeave.position.set(WKP[0], WKY + .09, WKP[1] - .12);
  // the cloth on the table, the needle and the cutting knife
  const wkBits = mkM(9807, b => { b.box('#efe6d0', [-.28, .012, .16], [.2, .024, .14], [0, .2, 0], .03); b.box('#e4dcc4', [-.28, .026, .16], [.2, .006, .14], [0, .2, 0], .03); b.box('#40399a', [-.28, .03, .16], [.2, .003, .014], [0, .2, 0], .02);
    b.box('#9a9a98', [.3, .005, .19], [.1, .004, .008], [0, .5, 0], .02); b.box('#7a5a38', [.34, .005, .2], [.04, .008, .012], [0, .5, 0], .02); b.box('#d8d0b0', [.12, .004, -.16], [.12, .004, .004], [0, .1, 0], .02); }, true);
  wkBits.position.set(WKP[0], TY8 - .004, WKP[1]);
  // five spools of yarn, in the order of the narration: gold, violet, purple, scarlet, fine linen (28:5)
  const SPL8 = [['#e8bc44', 12.09], ['#40399a', 13.03], ['#7a3a90', 13.89], ['#b3302a', 14.49], ['#efe6d0', 15.22]].map(([col, tw], i) => {
    const m = mkM(9810 + i, b => { b.add(G.cyl6, '#8a6a3a', [0, 0, 0], [.05, .008, .05], [0, 0, 0], .01); b.add(G.cyl6, col, [0, .008, 0], [.038, .05, .038], [0, 0, 0], .04); b.add(G.cyl6, '#8a6a3a', [0, .058, 0], [.05, .008, .05], [0, 0, 0], .01);
      b.add(G.cyl6, col, [0, .066, 0], [.04, .012, .04], [0, 0, 0], .04); b.box(col, [.06, .008, .018], [.06, .008, .008], [0, .3, 0], .03); b.box(col, [.1, .005, .04], [.04, .006, .006], [0, .9, 0], .03); }, true);
    m.position.set(WKP[0] - .8 + .1 * i, TY8, WKP[1] + (i % 2 ? .06 : -.06));
    const gl = spriteGlow(m.position.x, TY8 + .05, m.position.z, .26, i === 4 ? '#fff0d0' : col, 0); gl.visible = false; g.add(gl);
    return { m, tw, gl }; });
  // ---------------- the ephod (28:6-12): body of gold, violet, purple, scarlet yarn and fine linen, two shoulder pieces, on each an onyx stone in a setting of gold (28:9-11)
  const E0 = [WKP[0] - .02, WKP[1] + .02];
  const ephM = mkM(9830, b => { b.box('#efe6d0', [0, -.002, .08], [.46, .006, .52], [0, 0, 0], .02);
    for (let k = 0; k < 12; k++) b.box(COLS8[k % 6], [-.165 + k * .03, .004, .12], [.03, .008, .3], [0, 0, 0], .03);
    b.box(GOLD8, [0, .0085, -.03], [.36, .006, .016], [0, 0, 0], .01); b.box(GOLD8, [0, .0085, .27], [.36, .006, .016], [0, 0, 0], .01);
    for (const s of [-1, 1]) { b.box(GOLD8, [s * .18, .0085, .12], [.012, .006, .3], [0, 0, 0], .01); b.box('#40399a', [s * .1, .004, -.15], [.07, .008, .22], [0, 0, 0], .03); b.box(GOLD8, [s * .1, .0085, -.15], [.012, .006, .22], [0, 0, 0], .01); }
    b.box('#c9a040', [0, .01, .2], [.38, .008, .05], [0, 0, 0], .03); for (let k = 0; k < 7; k++) b.box(GOLDH8, [-.15 + k * .05, .0145, .2], [.02, .004, .03], [0, 0, 0], .02); }, true);
  ephM.position.set(E0[0], TY8, E0[1]);
  const onyxB = (b, s) => { b.box(GOLD8, [0, .006 * s, 0], [.088 * s, .012 * s, .088 * s], [0, 0, 0], .015); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; b.add(G.ico0, GOLDH8, [Math.cos(a) * .046 * s, .013 * s, Math.sin(a) * .046 * s], [.008 * s, .008 * s, .008 * s], [0, 0, 0], .02); }
    b.add(G.ico0, '#2c2428', [0, .02 * s, 0], [.032 * s, .016 * s, .038 * s], [0, 0, 0], .05); b.box('#d8d0c0', [0, .0345 * s, 0], [.026 * s, .002 * s, .008 * s], [0, 0, 0], .02); };
  const ONX = [-1, 1].map((s, i) => { const m = mkM(9832 + i, b => onyxB(b, 1), true); m.position.set(E0[0] + s * .1, TY8 + .006, E0[1] - .24);
    const mk = [0, 1, 2, 3, 4, 5].map(k => { const q = mkM(9834 + i * 6 + k, b => b.box('#ffe08a', [0, 0, 0], [.014, .0025, .007], [0, .12 * (k % 3), 0], .01), false); q.position.set(m.position.x + (k % 2 ? .011 : -.011), m.position.y + .0335, m.position.z - .022 + .022 * (k >> 1)); return q; });
    return { m, mk, t0: 18.5 + .45 * i, tm: [20.25, 21.85][i], dm: [.27, .22][i] }; });
  // ---------------- the breastpiece (28:15-21): twelve stones in four rows of three, one for each tribe, each engraved with its name; gold settings (28:20); gold rings at the corners (28:23-26)
  const BPC = [['#c4402c', '#e8b43c', '#3a9a5a'], ['#3ab0a8', '#2c4aa8', '#e8e8ec'], ['#d8742c', '#8a8a9a', '#7a3a9a'], ['#6ac0b0', '#2a2428', '#7a8a3a']];   // (the identification of the stones is uncertain: the colors are a cinematic choice)
  const bpPlate = (b, s) => { b.box('#40399a', [0, .004 * s, 0], [.27 * s, .008 * s, .27 * s], [0, 0, 0], .02);
    for (const sg of [-1, 1]) { b.box(GOLD8, [0, .0095 * s, sg * .13 * s], [.27 * s, .005 * s, .012 * s], [0, 0, 0], .01); b.box(GOLD8, [sg * .13 * s, .0095 * s, 0], [.012 * s, .005 * s, .27 * s], [0, 0, 0], .01); b.box(GOLDH8, [sg * .12 * s, .012 * s, -.14 * s], [.022 * s, .008 * s, .022 * s], [0, 0, 0], .01); }
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) b.box(GOLD8, [(c - 1) * .075 * s, .0105 * s, (r - 1.5) * .062 * s], [.062 * s, .007 * s, .052 * s], [0, 0, 0], .015); };
  const bpGems = (b, s, r) => { for (let c = 0; c < 3; c++) b.add(G.ico0, BPC[r][c], [(c - 1) * .075 * s, .0185 * s, (r - 1.5) * .062 * s], [.022 * s, .0105 * s, .019 * s], [0, .3 * c, 0], .05); };
  const bpMark = (b, s) => b.box('#fff0b0', [0, 0, 0], [.016 * s, .0016 * s, .0045 * s], [0, .35, 0], .01);
  const BP0 = [WKP[0] + .55, WKP[1] + .04];
  const bpTP = mkM(9840, b => bpPlate(b, 1), true); bpTP.position.set(BP0[0], TY8, BP0[1]);
  const bpTR = [0, 1, 2, 3].map(r => { const m = mkM(9841 + r, b => bpGems(b, 1, r), true); m.position.set(BP0[0], TY8, BP0[1]); return m; });
  const bpTM = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, m = mkM(9850 + k, b => bpMark(b, 1), false); m.position.set(BP0[0] + (c - 1) * .075, TY8 + .0295, BP0[1] + (r - 1.5) * .062); return m; });
  const bpGlT = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, s = spriteGlow(BP0[0] + (c - 1) * .075, TY8 + .03, BP0[1] + (r - 1.5) * .062, .09, BPC[r][c], 0); s.visible = false; g.add(s); return s; });
  const bpTime = { plate: 23.6, rows: [25.2, 25.6, 26.0, 26.4], glow: 27.05, mark: 28.35 };   // the plate, the four rows ("twelve gems in four rows"), the stones lit one by one ("one for each tribe"), the names engraved ("each engraved with its name")
  // ---------------- what Aaron wears (28:4-5, 28:6-14, 28:15-30, 28:31-38): built on his figure f; the sons get tunic, sash and cap (28:40)
  const BPWS = .577;
  const mkBPW = parent => { const grp = new THREE.Group(); grp.position.set(0, .70, .134); grp.rotation.x = Math.PI / 2; parent.add(grp);
    const plate = mkG(9870, b => bpPlate(b, BPWS), false); grp.add(plate);
    const rows = [0, 1, 2, 3].map(r => { const m = mkG(9871 + r, b => bpGems(b, BPWS, r), false); grp.add(m); return m; });
    const marks = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, m = mkG(9880 + k, b => bpMark(b, BPWS), false); m.position.set((c - 1) * .075 * BPWS, .0295 * BPWS, (r - 1.5) * .062 * BPWS); m.visible = false; grp.add(m); return m; });
    const glows = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, s = spriteGlow((c - 1) * .075 * BPWS, .05 * BPWS, (r - 1.5) * .062 * BPWS, .075, BPC[r][c], 0); grp.add(s); return s; });
    const halo = spriteGlow(0, .09 * BPWS, 0, .5, '#ffd27a', 0); grp.add(halo);
    return { grp, plate, rows, marks, glows, halo }; };
  const dressAaron = f => { const grp = new THREE.Group(); f.group.add(grp); const R = '#34408a';
    const robe = mkG(9860, b => { b.add(G.cylT, R, [0, -.004, 0], [.222, .69, .222], [0, 0, 0], .05); b.add(G.cylT, R, [0, .496, 0], [.18, .43, .15], [0, 0, 0], .05); b.box(R, [0, .86, 0], [.4, .105, .2], [0, 0, 0], .04); b.add(G.cyl6, '#d0a844', [0, .475, 0], [.186, .075, .186], [0, 0, 0], .03); b.add(G.cyl6, '#40399a', [0, .5, 0], [.19, .02, .19], [0, 0, 0], .03); }, true);
    const eph = mkG(9861, b => { for (const [z0, a] of [[.139, -.14], [-.139, .14]]) { const zA = y => z0 + (y - .66) * Math.tan(a);
        for (let k = 0; k < 8; k++) b.box(COLS8[k % 6], [-.096 + k * .0275, .66, z0], [.0275, .3, .02], [a, 0, 0], .03);
        b.box(GOLD8, [0, .815, zA(.815)], [.22, .02, .026], [a, 0, 0], .01); b.box(GOLD8, [0, .515, zA(.515)], [.22, .02, .026], [a, 0, 0], .01); }
      for (const s of [-1, 1]) { b.box('#40399a', [s * .13, .925, 0], [.075, .02, .16], [0, 0, 0], .03); b.box(GOLD8, [s * .13, .938, 0], [.012, .005, .16], [0, 0, 0], .01); } }, true);
    const sleeves = [-1, 1].map(s => { const m = mkG(9863 + (s > 0), b => b.box(R, [0, -.19, 0], [.082, .34, .082], [0, 0, 0], .04), true); f.arms[s > 0 ? 1 : 0].add(m); return m; });
    const onyx = [-1, 1].map((s, i) => { const m = mkG(9865 + i, b => onyxB(b, 1.3), true); m.position.set(s * .15, .936, 0); return m; });
    const hem = mkG(9862, b => { b.add(G.cyl6, '#e4b63e', [0, -.002, 0], [.232, .03, .232], [0, 0, 0], .03);
      for (let k = 0; k < 14; k++) { const a = k * Math.PI * 2 / 14, x = Math.sin(a) * .236, z = Math.cos(a) * .236;
        if (k % 2 === 0) { b.add(G.ico0, '#f0c450', [x, .016, z], [.022, .022, .022], [0, 0, 0], .03); b.box('#8a5a1a', [x, .0, z], [.012, .005, .012], [0, 0, 0], .01); }
        else { b.add(G.ico0, ['#40399a', '#7a3a90', '#b3302a'][(k >> 1) % 3], [x, .02, z], [.026, .03, .026], [0, 0, 0], .05); b.box('#e8c84a', [x, .05, z], [.013, .006, .013], [0, 0, 0], .01); } } }, true);
    const bellGl = [0, 2, 4, 6, 8, 10, 12].map(k => { const a = k * Math.PI * 2 / 14, s = spriteGlow(Math.sin(a) * .25, .105, Math.cos(a) * .25, .1, '#ffd060', 0); grp.add(s); return s; });
    hem.position.y = .075;   // the figure's feet sit a little below the floor: lift the golden hem and its bells above it
    const tur = mkG(9868, b => { b.add(G.ico1, '#f2ead8', [0, 1.1, -.004], [.125, .072, .125], [0, 0, 0], .04); b.add(G.cyl6, '#e0d4b4', [0, 1.062, -.004], [.118, .022, .118], [0, 0, 0], .03); b.add(G.ico0, '#f6efdc', [0, 1.17, -.01], [.085, .045, .085], [0, .4, 0], .04);
      b.add(G.cyl6, '#40399a', [0, 1.085, -.004], [.123, .008, .123], [0, 0, 0], .02); }, true);
    const plate = mkG(9869, b => { b.box('#f4c850', [0, 1.1, .13], [.115, .034, .012], [0, 0, 0], .01); for (const yy of [1.113, 1.1, 1.087]) b.box('#6a4a12', [0, yy, .1365], [.088, .003, .002], [0, 0, 0], .01); }, true);
    const plGl = spriteGlow(0, 1.1, .15, .3, '#ffd870', 0);
    const bp = mkBPW(grp);
    [robe, eph, ...onyx, hem, tur, plate, plGl].forEach(m => grp.add(m));
    return { grp, robe, eph, sleeves, onyx, hem, bellGl, tur, plate, plGl, bp }; };
  const dressSon = (f, sash, k) => { const grp = new THREE.Group(); f.group.add(grp); const T = '#f4ecd8';
    const tunic = mkG(9890 + k * 4, b => { b.add(G.cylT, T, [0, -.004, 0], [.222, .69, .222], [0, 0, 0], .05); b.add(G.cylT, T, [0, .496, 0], [.18, .43, .15], [0, 0, 0], .05); b.box(T, [0, .86, 0], [.4, .105, .2], [0, 0, 0], .04); }, true);
    const sl = [-1, 1].map(s => { const m = mkG(9891 + k * 4 + (s > 0), b => b.box(T, [0, -.19, 0], [.082, .34, .082], [0, 0, 0], .04), true); f.arms[s > 0 ? 1 : 0].add(m); return m; });
    const sh = mkG(9893 + k * 4, b => { b.add(G.cyl6, sash, [0, .475, 0], [.186, .075, .186], [0, 0, 0], .03); b.add(G.cyl6, GOLD8, [0, .5, 0], [.19, .014, .19], [0, 0, 0], .02); b.box(sash, [.09, .34, .19], [.05, .3, .02], [0, 0, 0], .03); }, true);
    const cap = mkG(9894 + k * 4, b => { b.add(G.cone5, '#f2ead8', [0, 1.07, -.005], [.112, .1, .112], [0, .3, 0], .04); b.add(G.cyl6, '#e0d4b4', [0, 1.062, -.005], [.112, .02, .112], [0, 0, 0], .03); }, true);
    [tunic, sh, cap].forEach(m => grp.add(m)); return { grp, tunic, sl, sh, cap }; };
  // ---------------- the anointing (28:41): a small jar of oil in Moses' hand, a thin stream of gold, a glow on Aaron's head
  const anJar = mkM(9930, b => { b.add(G.cylT, '#c08650', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#f2c444', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  anJar.geometry.translate(0, -.23, 0); anJar.scale.setScalar(.65);   // a small jar whose body sits in Moses' hand (held() puts the mesh origin .12 beyond the hand)
  const anoStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false })); anoStr.visible = false; g.add(anoStr);
  const anoGl = spriteGlow(0, 0, 0, .16, '#ffd070', 0); anoGl.visible = false; g.add(anoGl);
  // ---------------- the state of the world at time t (the tent and the court of Exodus 26-27 stand finished)
  const exo28 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo27(99);
    // the lamp burns all the time; the light in the court rises at evening
    lampL.intensity *= inter ? 1 : (t > 56 ? .8 : .45);
    gateLt.intensity = 1.1 * smooth(56.0, 58.8, t) * (.94 + .06 * Math.sin(t * 12.1));
    // the screen of the entrance is drawn aside to the south while Aaron enters and leaves (30.2-46.6)
    { const gz = 1 - .74 * smooth(30.0, 30.6, t) * (1 - smooth(46.4, 47.0, t)); scrM.scale.set(1, 1, gz); scrM.position.set(XE, FY + VY0 - .02, TC[1] + (1 - gz) * (2 * THW - .06) / 2); }
    if (t >= 56.7 && t < 59.8) scrM.visible = false;   // the anointing camera stands in the court south of the door: the closed screen would hang in front of it
    // ---- the workshop (8.6-30.4)
    const wk = t >= 8.6 && t < 30.4;
    [wkMat, wkTable, wkBack, wkLoom, wkWeave, wkBits, ephM, bpTP, ...bpTR].forEach(m => { m.visible = wk; });
    SPL8.forEach(o => { o.m.visible = wk; const u = smooth(o.tw - .05, o.tw + .2, t) * (1 - smooth(o.tw + .8, o.tw + 1.2, t)); o.m.scale.setScalar(1 + .14 * u); o.gl.visible = wk && u > .01; o.gl.material.opacity = .85 * u; });
    { const u = smooth(8.9, 15.9, t); wkWeave.scale.set(1, .2 + .8 * u, 1); }
    // the ephod unfolds (16.2) and the onyx stones are set (18.5, 18.95), the names are engraved (20.25-21.6 and 21.85-22.95)
    { const u = smooth(16.2, 16.8, t); ephM.scale.set(Math.max(.001, u), 1, 1); ephM.visible = wk && u > .01; }
    ONX.forEach(o => { const u = smooth(o.t0, o.t0 + .35, t); o.m.visible = wk && u > .01; o.m.scale.setScalar(Math.max(.001, u)); o.mk.forEach((q, k) => { const w = smooth(o.tm + o.dm * k, o.tm + o.dm * k + .2, t); q.visible = wk && w > .01; q.scale.set(Math.max(.001, w), 1, Math.max(.001, w)); }); });
    // the breastpiece (23.6), its four rows (25.2-26.4), the stones lit one by one (27.05-), the engraved names (28.35-)
    { const u = smooth(bpTime.plate, bpTime.plate + .5, t); bpTP.visible = wk && u > .01; bpTP.scale.set(Math.max(.001, u), 1, Math.max(.001, u)); }
    bpTR.forEach((m, r) => { const u = smooth(bpTime.rows[r], bpTime.rows[r] + .3, t); m.visible = wk && u > .01; m.scale.setScalar(Math.max(.001, u)); });
    bpTM.forEach((m, k) => { const u = smooth(bpTime.mark + .11 * k, bpTime.mark + .11 * k + .2, t); m.visible = wk && u > .01; m.scale.set(Math.max(.001, u), 1, Math.max(.001, u)); });
    bpGlT.forEach((s, k) => { const u = ON(t, bpTime.glow + .11 * k, bpTime.glow + .11 * k + .2, 29.2, 30.2); s.visible = wk && u > .01; s.material.opacity = .8 * u * (.85 + .15 * Math.sin(t * 7 + k)); });
  };
  // ================================ Exodus 29 (29:1-46): the consecration of the priests and the daily offering
  // Scripture: the rite for making Aaron and his sons priests (29:1-37): they are brought to the entrance of the tent of meeting and washed with water (29:4); Aaron is dressed in the holy garments (29:5-6) and anointed with the oil poured on his head (29:7);
  // his sons are dressed in tunics, sashes and caps, and the priesthood is theirs by a perpetual statute (29:8-9); for seven days offerings are made to consecrate them (29:35-37). The daily offering (29:38-42): two yearling lambs a day, one in the morning and one at twilight,
  // each with a tenth of an ephah of fine flour mixed with a quarter of a hin of crushed olive oil and a quarter of a hin of wine as a drink offering, at the entrance of the tent of meeting. There the LORD will meet Israel and speak, and the place will be made holy by his glory (29:42-43);
  // he will dwell among the Israelites and be their God, and they will know that he brought them out of Egypt, to dwell among them (29:45-46).
  // Cinematic interpretation (Scripture gives the rite, not the pictures): how the washing, the dressing and the pouring of oil look, the lambs standing calmly (no killing, no blood is shown or described), the flour, the oil and the wine poured out, the seven gold sparks for the seven days,
  // the warm light of the glory gathering over the tent, the camp at dusk and at night. The tent of Exodus 26, the court and the altar of Exodus 27 and the garments of Exodus 28 are the finished pieces of the previous episodes.
  const WGOLD = 0xffe0a0;
  // ---------------- the water of the washing (29:4): a small jar in Moses' hand, a thin clear stream, a cool glint where it lands
  const waJar = mkM(9940, b => { b.add(G.cylT, '#a8845c', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#8a6a46', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#a8d8f0', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  waJar.geometry.translate(0, -.23, 0); waJar.scale.setScalar(.65);
  const waStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xb4e0f8, toneMapped: false })); waStr.visible = false; g.add(waStr);
  const waGl = spriteGlow(0, 0, 0, .15, '#c8ecff', 0); waGl.visible = false; g.add(waGl);
  // ---------------- the wine (29:40): a dark jug in Aaron's hand, a thin red stream
  const wiJar = mkM(9941, b => { b.add(G.cylT, '#5a2a2a', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#4a2222', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#a82a3a', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  wiJar.geometry.translate(0, -.23, 0); wiJar.scale.setScalar(.65);
  const wiStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xa82838, toneMapped: false })); wiStr.visible = false; g.add(wiStr);
  const wiGl = spriteGlow(0, 0, 0, .15, '#e06070', 0); wiGl.visible = false; g.add(wiGl);
  // ---------------- the flour (29:40): a low wooden stand north-west of the altar with a bowl of fine flour
  const FLP9 = [9.72, 4.2];
  const flStand = mkM(9942, b => { b.box('#8c6a42', [0, .13, 0], [.2, .018, .2], [0, 0, 0], .02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .08, .063, sz * .08], [.02, .126, .02], [0, 0, 0], .02);
    b.add(G.cylT, '#9a7a4a', [0, .139, 0], [.085, .035, .085], [0, 0, 0], .02); b.add(G.cylT, '#7a5a34', [0, .139, 0], [.088, .012, .088], [0, 0, 0], .02); }, true);
  flStand.position.set(FLP9[0], FC, FLP9[1]);
  const flFlour = mkM(9943, b => { b.add(G.ico1, '#f6efdc', [0, .172, 0], [.072, .03, .072], [0, 0, 0], .02); b.add(G.ico0, '#efe6d0', [.015, .19, -.01], [.04, .025, .04], [0, .4, 0], .03); }, false);
  flFlour.position.set(FLP9[0], FC, FLP9[1]);
  const flOil = spriteGlow(FLP9[0], FC + .2, FLP9[1], .16, '#ffd870', 0); flOil.visible = false; g.add(flOil);
  // ---------------- the fire on the altar: three small flames above the rim, a warm light, a thin column of smoke rising straight up
  const AFY = FC + QH - .05;
  const flameC = new THREE.ConeGeometry(.026, .1, 5); flameC.translate(0, .05, 0);
  const AFL = [[0, 0, 1], [.1, .07, .8], [-.09, -.06, .85], [.04, -.1, .7], [-.06, .09, .72]].map(([x, z, s], i) => {
    const m = new THREE.Mesh(flameC, new THREE.MeshBasicMaterial({ color: i % 2 ? 0xffc060 : 0xffa040, toneMapped: false })); m.visible = false; g.add(m); return { m, x, z, s, i }; });
  const altGl = spriteGlow(AX, AFY + .12, AZ, .46, '#ffa850', 0); altGl.visible = false; g.add(altGl);
  const altGl2 = spriteGlow(AX, AFY + .08, AZ, .22, '#ffe090', 0); altGl2.visible = false; g.add(altGl2);
  const altL = new THREE.PointLight(0xff9a48, 0, 2.6, 1.5); g.add(altL); altL.position.set(AX, AFY + .22, AZ);
  const smokeAlt = makeMotes({ n: 30, area: [.12, .85, .12], size: .05, v: .16, seed: 79, color: 0x8a8076 }); g.add(smokeAlt.mesh);
  const sparkAlt = makeMotes({ n: 26, area: [.26, .5, .26], size: .014, v: .22, seed: 80, color: 0xffc860 }); g.add(sparkAlt.mesh);
  // ---------------- seven days (29:35): seven gold sparks rise from the altar one after the other
  const SEVEN = [0, 1, 2, 3, 4, 5, 6].map(k => { const s = spriteGlow(AX, AFY, AZ, .1, '#ffd880', 0); s.visible = false; g.add(s); return { s, k, t0: 24.05 + .3 * k, dx: (k - 3) * .045, dz: ((k * 5) % 7 - 3) * .03 }; });
  // ---------------- the glory (29:43-45): a warm light gathers over the tent, gold motes drift down around it
  const TCX = TC[0], TCZ = TC[1];
  const gloA = spriteGlow(TCX + .4, FY + 1.0, TCZ, 2.6, '#ffe2a8', 0); gloA.visible = false; g.add(gloA);
  const gloB = spriteGlow(TCX + .6, FY + .55, TCZ, 1.5, '#ffd890', 0); gloB.visible = false; g.add(gloB);
  const gloC = spriteGlow(XE + .1, FY + .35, TCZ, .9, '#fff0cc', 0); gloC.visible = false; g.add(gloC);
  const gloL = new THREE.PointLight(0xffd890, 0, 4.2, 1.3); g.add(gloL); gloL.position.set(XE + .5, FY + .9, TCZ);
  const gloM = makeMotes({ n: 70, area: [2.4, 1.5, 1.7], size: .016, v: -.07, seed: 81, color: 0xffe0a0 }); g.add(gloM.mesh);
  // ---------------- the little pictures of the shot list: the priests wait, the lambs, the stand
  // the stage hooks of the world (one per shot; a pure function of t)
  const exo29 = t => {
    const sid = SID;
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    lampL.intensity = lampL.intensity / .45 * (.45 + .5 * smooth(35.5, 37.5, t));
    const dusk = smooth(35.5, 37.0, t), night = smooth(55.5, 57.0, t);
    gateLt.intensity = (.3 + 1.1 * dusk) * (.94 + .06 * Math.sin(t * 12.1));
    // ---- the stand with the flour, only in the shots of the flour and the wine
    const fl = sid === 'flour' || sid === 'wine' || sid === 'lambs' || sid === 'twilight' || sid === 'morning';
    flStand.visible = sid === 'flour'; flFlour.visible = sid === 'flour';
    // ---- the fire on the altar: it burns from the first offering (29:36) on, low in the morning, brighter at twilight, calm in the night
    const fk = smooth(23.5, 24.4, t) * (1 - .25 * smooth(33.0, 33.9, t)) * (1 + .3 * smooth(35.5, 36.7, t)) * (1 - .15 * night);
    AFL.forEach(o => { const f = (.8 + .12 * Math.sin(t * 11 + o.i * 2.3) + .08 * Math.sin(t * 19 + o.i)) * o.s * fk; o.m.visible = fk > .02; o.m.position.set(AX + o.x * .6, AFY + .03, AZ + o.z * .6); o.m.scale.set(.8 + .3 * fk, Math.max(.01, f * (.7 + .5 * fk)), .8 + .3 * fk); o.m.rotation.y = t * .7 + o.i; });
    altGl.visible = fk > .02; altGl.material.opacity = .55 * fk * (.92 + .08 * Math.sin(t * 9.1)); altGl2.visible = altGl.visible; altGl2.material.opacity = .7 * fk * (.9 + .1 * Math.sin(t * 13.3));
    altL.intensity = 1.5 * fk * (.92 + .08 * Math.sin(t * 12.7));
    smokeAlt.update(t, fk > .02 ? .85 * Math.min(1, fk) : 0, [AX, AFY + .08, AZ]); sparkAlt.update(t, .7 * fk * (1 - smooth(52.0, 54.0, t)), [AX, AFY + .06, AZ]);
    // ---- seven gold sparks
    SEVEN.forEach(o => { const u = (t - o.t0) / 1.4, on = u > 0 && u < 1; o.s.visible = on; if (!on) return; const e = u * u * (3 - 2 * u);
      o.s.position.set(AX + o.dx * (1 + e), AFY + .1 + .55 * e, AZ + o.dz * (1 + e)); o.s.material.opacity = .95 * Math.sin(Math.PI * Math.min(1, u * 1.15)); o.s.scale.setScalar(.1 + .05 * Math.sin(u * 3)); });
    // ---- the glory over the tent: from "I will meet you" (46.8) to the end, strongest at "my glory will make the place holy" (48.6-50.8)
    const gk = smooth(46.8, 49.2, t) * (.82 + .18 * smooth(50.8, 52.5, t));
    gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
    gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TCX + .3, FY + .1, TCZ]);
  };
  // ---------------- the dressing of the priests (a pure function of t): the garments of Exodus 28 on Aaron, tunics, sashes and caps on his sons
  const dressA9 = dressAaron, dressS9 = dressSon;
  // ================================ Exodus 30 (30:1-38): the altar of incense, the census and the half-shekel, the bronze basin, the anointing oil, the incense
  // Scripture: a small altar of acacia wood overlaid with gold, one cubit square and two cubits high, with its horns of one piece, in front of the veil that hangs before the ark; Aaron burns fragrant incense on it every morning and every evening (30:1-10).
  // The census (30:11-16): every one numbered, twenty years old or more, gives a half-shekel as a ransom for his life; the rich shall give no more and the poor no less; the money is for the service of the tent of meeting.
  // The bronze basin, between the tent of meeting and the altar, filled with water: Aaron and his sons wash their hands and their feet before they enter the tent or approach the altar (30:17-21).
  // The holy anointing oil of myrrh, cinnamon, fragrant cane and cassia with olive oil (30:22-25); with it the tent, the ark, the table, the lampstand, the altars, the basin and the priests are anointed, and whatever touches them becomes holy (30:26-33).
  // The incense of storax, onycha, galbanum and frankincense in equal parts; some of it ground fine and put before the covenant in the tent of meeting (30:34-38).
  // Cinematic interpretation (Scripture gives the recipes and the rules, not the pictures): how the altar, the table of the census, the basin and the bowls look; the queue of the men and the two coins that fall side by side; the water, the oil, the pale smoke; the warm glow of what is made holy;
  // the heaps of the four spices that become equal; the night at the end. The tent, the court and the altar of Exodus 26-27 and the garments of Exodus 28 are the finished pieces of the previous episodes.
  // ---------------- a thin soft column of smoke: a row of pale puffs that rise, widen and fade (a pure function of t)
  const mkSmoke8 = (n, col) => { const arr = []; for (let i = 0; i < n; i++) { const s = spriteGlow(0, 0, 0, .05, col, 0); s.visible = false; g.add(s); arr.push(s); }
    return { update(t, k, x, y, z, H, W0, seed = 0) { arr.forEach((s, i) => { const u = (((t * .22 + i / n + seed) % 1) + 1) % 1, on = k > .01; s.visible = on; if (!on) return;
        s.position.set(x + .022 * Math.sin(t * 1.3 + i * 2.1 + seed * 5) * u + .01 * Math.sin(u * 9 + i), y + u * H, z + .018 * Math.cos(t * 1.1 + i * 1.7) * u); const sc = W0 * (.5 + 1.6 * u); s.scale.set(sc, sc, 1); s.material.opacity = .42 * k * Math.sin(Math.PI * u) ** 1.2; }); } }; };
  // ---------------- the altar of incense (30:1-3): acacia wood, overlaid with gold, one cubit square, two cubits high, horns of one piece with it
  const INC8 = [VX + .27, TC[1]], IW8 = .12, IH8 = .25, IT8 = SANY + IH8;
  const incWood = mkM(9970, b => { b.box('#8a5a30', [0, IH8 / 2, 0], [IW8, IH8, IW8], [0, 0, 0], .012); b.box('#7a4c28', [0, .01, 0], [IW8 + .016, .02, IW8 + .016], [0, 0, 0], .012); }, true);
  incWood.position.set(INC8[0], SANY, INC8[1]);
  const incGold = mkM(9971, b => { const A = '#e8bc44', B = '#f4d060';
    for (const s of [-1, 1]) { b.box(A, [s * (IW8 / 2 + .003), IH8 / 2, 0], [.006, IH8 - .02, IW8 + .004], [0, 0, 0], .008); b.box(A, [0, IH8 / 2, s * (IW8 / 2 + .003)], [IW8 + .004, IH8 - .02, .006], [0, 0, 0], .008); }
    b.box(B, [0, IH8 + .004, 0], [IW8 + .034, .012, IW8 + .034], [0, 0, 0], .008);
    for (const s of [-1, 1]) { b.box(B, [s * (IW8 / 2 + .017), IH8 + .016, 0], [.008, .016, IW8 + .034], [0, 0, 0], .008); b.box(B, [0, IH8 + .016, s * (IW8 / 2 + .017)], [IW8 + .034, .016, .008], [0, 0, 0], .008); }
    for (const s of [-1, 1]) { b.box(B, [s * (IW8 / 2 + .007), IH8 * .78, 0], [.012, .014, IW8 + .02], [0, 0, 0], .008); b.box(B, [0, IH8 * .78, s * (IW8 / 2 + .007)], [IW8 + .02, .014, .012], [0, 0, 0], .008); }
    b.box(B, [0, .012, 0], [IW8 + .03, .024, IW8 + .03], [0, 0, 0], .008); }, true);
  incGold.position.set(INC8[0], SANY, INC8[1]);
  const incHorn = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sz], k) => { const m = mkM(9972 + k, b => { b.box('#f4d060', [0, .022, 0], [.022, .044, .022], [0, 0, 0], .008); b.box('#ffe27a', [0, .048, 0], [.014, .012, .014], [0, 0, 0], .006); }, true);
    m.position.set(INC8[0] + sx * (IW8 / 2 + .012), IT8 + .02, INC8[1] + sz * (IW8 / 2 + .012)); return m; });
  const incPan = mkM(9976, b => { b.add(G.cylT, '#c8963a', [0, 0, 0], [.036, .014, .036], [0, 0, 0], .008); b.add(G.cyl6, '#3a2a20', [0, .014, 0], [.03, .003, .03], [0, 0, 0], .006); }, true);
  incPan.position.set(INC8[0], IT8 + .03, INC8[1]);
  const incEm = spriteGlow(INC8[0], IT8 + .05, INC8[1], .12, '#ff9a48', 0); incEm.visible = false; g.add(incEm);
  const incEm2 = spriteGlow(INC8[0], IT8 + .045, INC8[1], .05, '#ffe090', 0); incEm2.visible = false; g.add(incEm2);
  const incGl = spriteGlow(INC8[0], IT8 - .04, INC8[1], .5, '#ffe2a8', 0); incGl.visible = false; g.add(incGl);       // the glow of the altar when it is made holy
  const incL = new THREE.PointLight(0xff9a48, 0, 1.6, 1.6); g.add(incL); incL.position.set(INC8[0] + .03, IT8 + .1, INC8[1]);
  const incSmoke = mkSmoke8(20, '#e6dccb'), nightSmoke = mkSmoke8(16, '#cfc6b8');
  const arkGl8 = spriteGlow(AK[0] + .02, SANY + .22, AK[1], 1.1, '#ffe2a8', 0); arkGl8.visible = false; g.add(arkGl8);    // the glow of the ark when it is anointed
  // ---------------- the census: a table west of the court where the half-shekel is received, a bowl with the silver, the coins
  const CT8 = [5.3, 6.25], CTY = hC(CT8[0], CT8[1]), CTT = CTY + .222;
  const ctTab = mkM(9980, b => { b.box('#8c6a42', [0, .21, 0], [.23, .024, .56], [0, 0, 0], .02); b.box('#9a7a4c', [0, .224, 0], [.2, .006, .52], [0, 0, 0], .015);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .095, .08, sz * .245], [.024, .27, .024], [0, 0, 0], .02); }, true);
  ctTab.position.set(CT8[0], CTY, CT8[1]);
  const ctBowl = mkM(9981, b => { b.add(G.cyl6, '#9a5a2c', [0, 0, 0], [.04, .012, .04], [0, 0, 0], .01); b.add(G.cyl6, '#b8763a', [0, .012, 0], [.056, .014, .056], [0, 0, 0], .01); b.add(G.cyl6, '#c4823e', [0, .026, 0], [.066, .012, .066], [0, 0, 0], .01); b.add(G.cyl6, '#2e2218', [0, .038, 0], [.056, .002, .056], [0, 0, 0], .006); }, true);
  ctBowl.position.set(CT8[0], CTT, CT8[1]);
  const ctPile = mkM(9982, b => { const r = rng(9983); for (let i = 0; i < 22; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * .042, y = .038 + .006 * (i % 4) + .01 * (1 - d / .042); b.add(G.cyl6, i % 3 ? '#dfe3ea' : '#c8ced8', [Math.cos(a) * d, y, Math.sin(a) * d], [.014, .0035, .014], [(r() - .5) * .7, r() * 3, (r() - .5) * .7], .004); } }, false);
  ctPile.position.set(CT8[0], CTT, CT8[1]);
  const mkCoin8 = sd => mkM(sd, b => { b.add(G.cyl6, '#e8ecf2', [0, 0, 0], [.012, .0035, .012], [0, 0, 0], .002); }, false);
  const coin8 = [mkCoin8(9984), mkCoin8(9985), mkCoin8(9986)];
  const ctGl = spriteGlow(CT8[0], CTT + .05, CT8[1], .2, '#e8f0ff', 0); ctGl.visible = false; g.add(ctGl);
  const ctGl2 = spriteGlow(CT8[0], CTT + .05, CT8[1], .13, '#ffffff', 0); ctGl2.visible = false; g.add(ctGl2);
  // ---------------- the bronze basin (30:17-18): on a stand of bronze, between the tent of meeting and the altar; water poured in; a cool glint
  const BSN = [9.72, TC[1]], BH8 = .2;
  const bsnM = mkM(9990, b => { b.add(G.cyl6, '#9a5c2e', [0, 0, 0], [.062, .012, .062], [0, 0, 0], .008); b.add(G.cyl6, '#b8763a', [0, .012, 0], [.026, .12, .026], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .13, 0], [.044, .012, .044], [0, 0, 0], .008);
    b.add(G.cyl6, '#b8763a', [0, .138, 0], [.075, .014, .075], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .152, 0], [.098, .016, .098], [0, 0, 0], .008); b.add(G.cyl6, '#d8924a', [0, .168, 0], [.112, .014, .112], [0, 0, 0], .008); b.add(G.cyl6, '#e0a058', [0, .182, 0], [.118, .008, .118], [0, 0, 0], .008);
    b.add(G.cyl6, '#2a1e14', [0, .186, 0], [.104, .003, .104], [0, 0, 0], .006); }, true);
  bsnM.position.set(BSN[0], FC, BSN[1]);
  const bsnW = new THREE.Mesh(new THREE.CylinderGeometry(.104, .104, .004, 18), new THREE.MeshBasicMaterial({ color: 0x8cc8ec, transparent: true, opacity: .88, toneMapped: false })); bsnW.visible = false; g.add(bsnW);
  const bsnGl = spriteGlow(BSN[0], FC + BH8 + .02, BSN[1], .3, '#c8ecff', 0); bsnGl.visible = false; g.add(bsnGl);
  // ---------------- the table of the perfumer (30:22-25, 30:34-36): in the court south of the altar; the bowls of the spices, the bowl for mixing, the jar of olive oil, the mortar
  const SPT8 = [10.55, 6.12], SPX = (k) => SPT8[0] + k;
  const spTab = mkM(9991, b => { b.box('#8c6a42', [0, .185, 0], [.66, .024, .24], [0, 0, 0], .02); b.box('#9a7a4c', [0, .199, 0], [.63, .006, .21], [0, 0, 0], .015);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .3, .085, sz * .095], [.026, .17, .026], [0, 0, 0], .02); }, true);
  spTab.position.set(SPT8[0], FC, SPT8[1]);
  const SPY = FC + .202;
  // a small bowl with a heap: spice kinds: myrrh (dark resin lumps), cinnamon (rolled bark), fragrant cane (green-brown reeds), cassia (red-brown bark); storax (amber lumps), onycha (cream shells), galbanum (olive gum), frankincense (pale tears)
  const bowlB = (b, col, rim) => { b.add(G.cyl6, col, [0, 0, 0], [.03, .01, .03], [0, 0, 0], .008); b.add(G.cyl6, rim, [0, .01, 0], [.042, .012, .042], [0, 0, 0], .008); b.add(G.cyl6, col, [0, .022, 0], [.05, .01, .05], [0, 0, 0], .008); b.add(G.cyl6, '#2a1e14', [0, .031, 0], [.042, .002, .042], [0, 0, 0], .006); };
  const heapB = (b, cols, sd, kind) => { const r = rng(sd); for (let i = 0; i < 14; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * .03, y = .034 + .02 * (1 - d / .03) * (.6 + .4 * r());
      if (kind === 'stick') b.box(cols[i % cols.length], [Math.cos(a) * d * .7, y + .006, Math.sin(a) * d * .7], [.05, .007, .007], [0, r() * 3, (r() - .5) * .5], .004);
      else b.add(G.ico0, cols[i % cols.length], [Math.cos(a) * d, y, Math.sin(a) * d], [.012 + .006 * r(), .01 + .005 * r(), .012 + .006 * r()], [r() * 3, r() * 3, 0], .006); } };
  const mkSpice = (sd, col, rim, cols, kind) => { const bw = mkM(sd, b => bowlB(b, col, rim), true), hp = mkM(sd + 1, b => heapB(b, cols, sd + 2, kind), false); return { bw, hp }; };
  const SPKX = [-.25, -.15, -.05, .05];       // the places of the four bowls along the table
  const SPICE1 = [mkSpice(9992, '#6a4a30', '#8a6244', ['#4a2a1a', '#5a3220', '#6a3a24'], 'lump'), mkSpice(9996, '#7a5030', '#9a6a40', ['#b8743c', '#c88448', '#a8642c'], 'stick'),
    mkSpice(10000, '#6a5a38', '#8a7648', ['#8a9a4a', '#a8a458', '#7a8a3c'], 'stick'), mkSpice(10004, '#6a4030', '#8a5640', ['#8a4a2a', '#9a5632', '#7a3a1e'], 'stick')];
  const SPICE2 = [mkSpice(10010, '#6a5030', '#8a6a40', ['#b8742a', '#c8842e', '#a8641e'], 'lump'), mkSpice(10014, '#7a6a50', '#9a8664', ['#efe6d0', '#e4d8bc', '#f4ecd8'], 'lump'),
    mkSpice(10018, '#5a5a34', '#7a7a48', ['#8a8a3c', '#9a9a4a', '#7a7a30'], 'lump'), mkSpice(10022, '#7a6a50', '#9a8664', ['#f4ecd0', '#fff6dc', '#ece2c0'], 'lump')];
  SPICE1.forEach((o, k) => { o.bw.position.set(SPX(SPKX[k]), SPY, SPT8[1]); o.hp.position.set(SPX(SPKX[k]), SPY, SPT8[1]); });
  SPICE2.forEach((o, k) => { o.bw.position.set(SPX(SPKX[k]), SPY, SPT8[1]); o.hp.position.set(SPX(SPKX[k]), SPY, SPT8[1]); });
  const spGl = [0, 1, 2, 3].map(k => { const s = spriteGlow(SPX(SPKX[k]), SPY + .05, SPT8[1], .16, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const MIXP = [SPX(.2), SPT8[1]];
  const mixBw = mkM(10030, b => { b.add(G.cyl6, '#7a5030', [0, 0, 0], [.04, .012, .04], [0, 0, 0], .008); b.add(G.cyl6, '#9a6a40', [0, .012, 0], [.062, .016, .062], [0, 0, 0], .008); b.add(G.cyl6, '#b08050', [0, .028, 0], [.075, .014, .075], [0, 0, 0], .008); b.add(G.cyl6, '#2a1e14', [0, .041, 0], [.064, .002, .064], [0, 0, 0], .006); }, true);
  mixBw.position.set(MIXP[0], SPY, MIXP[1]);
  const mixOil = new THREE.Mesh(new THREE.CylinderGeometry(.063, .06, .006, 16), new THREE.MeshBasicMaterial({ color: 0xe8b83c, toneMapped: false })); mixOil.visible = false; g.add(mixOil);
  const mixGl = spriteGlow(MIXP[0], SPY + .06, MIXP[1], .22, '#ffd070', 0); mixGl.visible = false; g.add(mixGl);
  const olJar = mkM(10031, b => { b.add(G.cylT, '#b8883a', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#a07030', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#f2c444', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  olJar.geometry.translate(0, -.23, 0); olJar.scale.setScalar(.65);
  const olStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false })); olStr.visible = false; g.add(olStr);
  const olGl = spriteGlow(0, 0, 0, .16, '#ffd070', 0); olGl.visible = false; g.add(olGl);
  const MOT = [SPX(.2), SPT8[1]];                  // the mortar of the incense stands where the bowl for the oil stood
  const fineDust = mkSmoke8(10, '#efe6d0');
  // ---------------- the little equal heaps (30:34): four heaps of different size that become the same size
  const HEAPK = [1.0, .72, 1.28, .84];            // the sizes the heaps start with
  // ---------------- the stage hook of the world (a pure function of t)
  const exo30 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    const ev = smooth(55.7, 57.5, t), night = smooth(58.5, 60.0, t);
    if (!inter) lampL.intensity = lampL.intensity / .45 * (.45 + .5 * ev);
    gateLt.intensity = (.3 + 1.1 * ev) * (.94 + .06 * Math.sin(t * 12.1));
    if (inter) { lampL.intensity *= .5; gateLt.intensity *= .45; }
    FLM.forEach(o => { if (o.gl.userData.s0 === undefined) o.gl.userData.s0 = o.gl.scale.x; o.gl.scale.setScalar(o.gl.userData.s0 * (inter ? .3 : 1)); });   // the lamp's glow is huge right next to the close cameras   // the roof is off in these shots and the camera is close to the veil: keep it from burning out
    // ---- the altar of incense: the wood (3.0), the gold (4.5-5.1), the horns (5.0-5.5)
    { const uW = smooth(2.9, 3.7, t), uG = smooth(4.5, 5.1, t); const on = t >= 2.9;
      incWood.visible = on; incWood.scale.set(1, nsm(uW), 1); incGold.visible = uG > .01; incGold.scale.set(1, nsm(uG), 1);
      incHorn.forEach((m, k) => { const u = smooth(5.0 + .12 * k, 5.35 + .12 * k, t); m.visible = u > .01; m.scale.setScalar(nsm(u)); m.position.y = IT8 + .02 + .05 * (1 - u); });
      { const u = Math.max(.55 * ON(t, 4.9, 5.2, 5.3, 5.6), .75 * ON(t, 40.25, 40.55, 40.85, 41.3)); incGl.visible = u > .01 && incWood.visible; incGl.material.opacity = u; incGl.position.set(INC8[0], IT8 - .06, INC8[1]); } }
    // ---- the incense burns on it (30:7-8): lit at 6.2; the light turns from morning to evening (7.6-8.5); once more before the covenant (56.4-)
    { const k1 = smooth(6.1, 6.6, t) * (1 - smooth(9.0, 9.1, t)), k3 = smooth(56.2, 57.0, t) * (1 - smooth(62.9, 63.0, t));
      const k = Math.max(k1, k3), fl = .86 + .08 * Math.sin(t * 11 + 1) + .06 * Math.sin(t * 19);
      const pan = t >= 5.6 && (t < 9.1 || (t >= 55.7 && t < 58.5)) && sid !== 'ark'; incPan.visible = pan && (sid === 'incense' || sid === 'covenant' || sid === 'altar');
      incEm.visible = incEm2.visible = incPan.visible && k > .01; incEm.material.opacity = .85 * k * fl; incEm2.material.opacity = .9 * k * fl; incL.intensity = .8 * k * fl;
      const sm = incPan.visible ? k : 0; incSmoke.update(t, sm, INC8[0], IT8 + .045, INC8[1], .75, .05, 0); }
    // ---- the glow of the ark (anointed, 39.6-40.4) and of the altar of incense (40.3-41.1)
    { const ua = Math.max(ON(t, 39.55, 39.85, 40.15, 40.8), .7 * ON(t, 56.9, 57.5, 58.3, 58.5));
      arkGl8.visible = ua > .01; arkGl8.material.opacity = .75 * ua * (.9 + .1 * Math.sin(t * 5)); }
    // ---- the census table (30:11-16): the bowl with the silver, the pile that grows with every coin
    { const on = t >= 9.0 && t < 23.2; ctTab.visible = on; ctBowl.visible = on; ctPile.visible = on;
      const n = 6 + (t >= 14.75 ? 1 : 0) + (t >= 18.85 ? 1 : 0) + (t >= 19.95 ? 1 : 0); ctPile.scale.set(1, .55 + .45 * n / 9, 1);
      const gl = ON(t, 14.4, 14.7, 14.95, 15.8) + ON(t, 18.5, 18.8, 19.0, 19.6) + ON(t, 19.6, 19.9, 20.1, 20.9);
      ctGl.visible = on && gl > .01; ctGl.material.opacity = .55 * Math.min(1, gl); ctGl2.visible = ctGl.visible; ctGl2.material.opacity = .8 * Math.min(1, gl) * (.8 + .2 * Math.sin(t * 17));
      const sh = ON(t, 15.4, 15.9, 16.6, 17.1); if (sh > .01) { ctGl.visible = true; ctGl.material.opacity = Math.max(ctGl.material.opacity, .4 * sh * (.85 + .15 * Math.sin(t * 9))); } }
    // ---- the bronze basin (30:17-18): it stands from the first shot of the water (23.2); the water rises while it is poured (24.9-26.1)
    { const on = t >= 23.2 && t < 31.2 || (t >= 37.8 && t < 41.2 && false); bsnM.visible = t >= 23.2; const fill = smooth(24.9, 26.1, t);
      bsnW.visible = t >= 23.2 && fill > .01; bsnW.position.set(BSN[0], FC + .176 + .01 * fill, BSN[1]); bsnW.scale.set(.2 + .8 * fill, 1, .2 + .8 * fill);
      const gl = ON(t, 25.5, 26.1, 30.8, 31.2) * .5 + ON(t, 28.6, 28.9, 29.1, 29.5) * .4 + ON(t, 29.25, 29.45, 29.6, 29.9) * .4; bsnGl.visible = bsnW.visible && gl > .01; bsnGl.material.opacity = .5 * Math.min(1, gl) * (.9 + .1 * Math.sin(t * 8)); }
    // ---- the table of the perfumer: the four spices of the oil (32.93, 33.79, 34.37, 35.52), the oil (36.28); the four of the incense (48.21, 49.23, 49.87, 50.64)
    { const on1 = t >= 31.2 && t < 37.8, on2 = t >= 44.9 && t < 55.7; spTab.visible = on1 || on2;
      const T1 = [32.93, 33.79, 34.37, 35.52], T2 = [48.21, 49.23, 49.87, 50.64];
      SPICE1.forEach((o, k) => { const u = smooth(T1[k], T1[k] + .35, t), v = on1 && u > .01; o.bw.visible = v; o.hp.visible = v; o.bw.scale.setScalar(nsm(.6 + .4 * u)); o.hp.scale.setScalar(nsm(.6 + .4 * u)); });
      const eq = smooth(51.9, 52.9, t);
      SPICE2.forEach((o, k) => { const u = smooth(T2[k], T2[k] + .35, t), v = on2 && t < 53.6 && u > .01; o.bw.visible = v; o.bw.scale.setScalar(nsm(.6 + .4 * u)); o.hp.visible = v; const hk = HEAPK[k] + (1 - HEAPK[k]) * eq; o.hp.scale.set(nsm((.6 + .4 * u) * hk), nsm((.6 + .4 * u) * hk), nsm((.6 + .4 * u) * hk)); });
      spGl.forEach((s, k) => { const a = on1 ? ON(t, T1[k] - .02, T1[k] + .15, T1[k] + .45, T1[k] + 1.0) : on2 ? ON(t, T2[k] - .02, T2[k] + .15, T2[k] + .45, T2[k] + 1.0) : 0; const e = on2 ? ON(t, 51.9, 52.3, 52.6, 53.4) : 0; const v = Math.min(1, a + e); s.visible = v > .01; s.material.opacity = .7 * v; s.position.y = SPY + .05; });
      mixBw.visible = on1; const fill = smooth(36.45, 37.3, t); mixOil.visible = on1 && fill > .01; mixOil.position.set(MIXP[0], SPY + .034 + .004 * fill, MIXP[1]); mixOil.scale.set(.3 + .7 * fill, 1, .3 + .7 * fill);
      mixGl.visible = on1 && fill > .01; mixGl.material.opacity = .6 * fill * (.9 + .1 * Math.sin(t * 9)); mixGl.position.set(MIXP[0], SPY + .06, MIXP[1]);
      // the mortar and the pestle: some of the incense ground fine (53.7-55.5)
      const gr = t >= 53.6 && t < 55.7; mortar.visible = gr; pestle.visible = gr; mortar.scale.setScalar(.62); pestle.scale.setScalar(.62); mortar.position.set(MOT[0], SPY, MOT[1]);
      const pp = Math.sin((t - 53.9) * 7.5), ph = .05 * Math.max(0, pp) * smooth(53.7, 54.1, t); pestle.position.set(MOT[0] + .004 * Math.sin(t * 7.5), SPY + .025 + ph, MOT[1]); pestle.rotation.set(.04 * Math.cos(t * 7.5), 0, .05 * Math.sin(t * 7.5));
      bowlOl.visible = false; glassM.visible = false; glassB.visible = false; oilCol.visible = false; oilGl.visible = false; oilStr.visible = false;
      fineDust.update(t, gr ? smooth(54.0, 54.6, t) * .7 : 0, MOT[0], SPY + .06, MOT[1], .22, .035, .3); }
    // ---- the anointing (30:26-29): the glow over the tent, as the oil touches it (38.5-39.9); then over the priests
    { const gk = ON(t, 38.45, 39.1, 39.3, 39.9);
      gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
      gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TC[0] + .3, FY + .1, TC[1]]); }
    // ---- the night (58.5-): a thin column of smoke rises from the tent; the lamps are lit
    nightSmoke.update(t, sid === 'night' ? .9 * smooth(58.7, 60.2, t) : 0, TC[0] + .1, FY + WH + .22, TC[1], 1.7, .07, .5);
  };
  // ================================ Exodus 31 (31:1-18): Bezalel and Oholiab, the sabbath, the two tablets
  // Scripture: the LORD told Moses: I have singled out Bezalel son of Uri, son of Hur, of the tribe of Judah (31:1-2); I have filled him with a divine spirit of skill, understanding and knowledge in every kind of craft: to design in gold, silver and bronze, to cut and set stones, to carve wood (31:3-5);
  // I have appointed with him Oholiab son of Ahisamach, of the tribe of Dan, and I have given skill to all the skilled workers (31:6): they shall make the tent of meeting, the ark of the covenant, the table, the lampstand, the altars, the garments for the priests and the rest (31:7-11).
  // Then he spoke of the sabbath: keep it, for it is a sign between me and you throughout your generations (31:12-17); for in six days the LORD made heaven and earth, and on the seventh day he rested (31:17).
  // When he finished speaking with Moses on Mount Sinai, he gave him the two tablets of the covenant, tablets of stone, written with the finger of God (31:18).
  // Cinematic interpretation (Scripture names the craftsmen and the crafts, not the pictures): the workshop table and the pieces of work on it, the light that gathers on the chosen craftsman, the way the other craftsmen are lit one after another, the lamps of the camp, the six sparks and the seventh,
  // the stone tablets and the light that writes on them (no letters are shown, no hand and no body of God is shown). The tent, the court and the altar of Exodus 26-27, the garments of Exodus 28, the altar of incense of Exodus 30 and the workshop of Exodus 28 are the finished pieces of the previous episodes.
  // ---------------- the workshop of the craftsmen: the table of Exodus 28 with the pieces of work laid out along its north edge, from west to east: the gem bench, the gold, the silver, the bronze, the board that will be carved
  const WKX = WKP[0], WKZ = WKP[1], ZT = WKZ - .1, ZB = WKZ - .42;             // the middle of the table, the line of the work along its north edge, the line where the craftsmen stand north of it
  const GEMX = WKX - .68, GLDX = WKX - .33, SLVX = WKX + .02, BRZX = WKX + .37, BRDX = WKX + .66;
  const wkOn = t => (t >= 2.3 && t < 29.4) || (t >= 37.7 && t < 40.3) || t >= 58.7;   // the shots that are in the workshop
  const gdSheet = mkM(10100, b => { for (let k = 0; k < 3; k++) b.box(k % 2 ? '#f0c850' : '#e4b63e', [0, .004 + .0075 * k, 0], [.15 - .012 * k, .007, .1 - .008 * k], [0, .12 * k, 0], .012); b.box('#f8dc70', [0, .0265, 0], [.1, .004, .07], [0, .1, 0], .008);
    b.box('#d8a830', [.1, .006, .02], [.07, .012, .026], [0, .4, 0], .01); b.box('#f4d060', [.1, .0125, .02], [.058, .003, .02], [0, .4, 0], .008); }, true);
  gdSheet.position.set(GLDX, TY8, ZT);
  const slIng = mkM(10101, b => { [[-.045, 0, -.01], [.045, 0, .005], [0, .014, 0]].forEach(([x, y, z], i) => { b.box(i % 2 ? '#c2c8d2' : '#d8dce4', [x, .007 + y, z], [.075, .014, .036], [0, i * .18, 0], .01); b.box('#eef2f8', [x, .0145 + y, z], [.06, .003, .026], [0, i * .18, 0], .008); }); }, true);
  slIng.position.set(SLVX, TY8, ZT);
  const brzSet = mkM(10102, b => { b.add(G.cyl6, '#9a5c2e', [0, 0, 0], [.04, .01, .04], [0, 0, 0], .008); b.add(G.cyl6, '#b8763a', [0, .01, 0], [.056, .016, .056], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .026, 0], [.066, .012, .066], [0, 0, 0], .008); b.add(G.cyl6, '#e0a058', [0, .038, 0], [.058, .003, .058], [0, 0, 0], .006);
    b.box('#b8763a', [.11, .008, .03], [.07, .016, .035], [0, .3, 0], .01); b.box('#d8924a', [.11, .0165, .03], [.056, .003, .026], [0, .3, 0], .008); }, true);
  brzSet.position.set(BRZX, TY8, ZT);
  // the gem bench: a setting of gold with an empty socket, a rough stone, and the cut stone that takes its place
  const gmSet = mkM(10103, b => { b.add(G.cyl6, '#e8bc44', [0, 0, 0], [.032, .006, .032], [0, 0, 0], .006); b.add(G.cyl6, '#f4d060', [0, .006, 0], [.024, .006, .024], [0, 0, 0], .006);
    for (let k = 0; k < 6; k++) { const a = k * 1.047; b.box('#f4d060', [Math.cos(a) * .022, .016, Math.sin(a) * .022], [.006, .014, .006], [0, a, 0], .004); } b.add(G.cyl6, '#2a1e14', [0, .0125, 0], [.017, .001, .017], [0, 0, 0], .004); }, true);
  gmSet.position.set(GEMX + .09, TY8, ZT);
  const gmRough = mkM(10104, b => { b.add(G.ico0, '#6e6a70', [0, .015, 0], [.03, .024, .028], [.4, .7, .2], .008); b.add(G.ico0, '#85808a', [.014, .022, .004], [.015, .012, .013], [.2, .1, .5], .006); }, true);
  gmRough.position.set(GEMX - .06, TY8, ZT + .02);
  const gmCut = mkM(10105, b => { b.add(G.ico0, '#2a62d0', [0, .016, 0], [.028, .028, .028], [0, .6, 0], .004); b.add(G.ico0, '#6a9af4', [0, .031, 0], [.015, .013, .015], [0, .3, 0], .003); }, false);
  const gmGl = spriteGlow(GEMX, TY8 + .05, ZT, .22, '#bcd4ff', 0); gmGl.visible = false; g.add(gmGl);
  const gmGl2 = spriteGlow(GEMX, TY8 + .05, ZT, .1, '#ffffff', 0); gmGl2.visible = false; g.add(gmGl2);
  // the board of acacia wood, and the carving that grows along it
  const cvBoard = mkM(10106, b => { b.box('#a8703c', [.15, .01, 0], [.32, .02, .2], [0, 0, 0], .012); b.box('#966034', [.15, .0205, 0], [.3, .002, .18], [0, 0, 0], .01);
    for (const s of [-1, 1]) b.box('#7a4c28', [.15, .022, s * .095], [.32, .006, .012], [0, 0, 0], .006); b.box('#7a4c28', [-.005, .022, 0], [.012, .006, .2], [0, 0, 0], .006); b.box('#7a4c28', [.305, .022, 0], [.012, .006, .2], [0, 0, 0], .006); }, true);
  cvBoard.position.set(BRDX - .15, TY8, ZT + .02);
  const cvCuts = mkM(10107, b => { for (let k = 0; k < 6; k++) b.box('#4a2c14', [.035 + .048 * k, .0235, 0], [.012, .003, .12 - .018 * Math.abs(k - 2.5)], [0, 0, 0], .002);
    for (const s of [-1, 1]) b.box('#4a2c14', [.155, .0235, s * .06], [.26, .003, .008], [0, 0, 0], .002); for (let k = 0; k < 5; k++) b.box('#5a3418', [.06 + .048 * k, .0238, 0], [.02, .003, .02], [0, .785, 0], .002); }, false);
  cvCuts.position.set(BRDX - .15, TY8, ZT + .02);
  // the tools: a hammer, a chisel and a mallet (the three lie on the table when they are not in a hand), a file, an awl, a saw
  const mkHam = (b, flat) => { const R = flat ? ([x, y, z]) => [y, x, z] : (p => p);   // (not used: the flat tools are built apart)
    b.box('#7a5a38', [0, -.05, 0], [.012, .14, .012], [0, 0, 0], .004); b.box('#8e8e94', [0, .03, 0], [.044, .022, .022], [0, 0, 0], .004); b.box('#a8a8ae', [.024, .03, 0], [.008, .026, .026], [0, 0, 0], .003); };
  const hamH = mkM(10110, b => mkHam(b), true);
  const chiH = mkM(10111, b => { b.box('#7a5a38', [0, -.075, 0], [.012, .09, .012], [0, 0, 0], .004); b.box('#c8c8cc', [0, 0, 0], [.009, .06, .004], [0, 0, 0], .003); b.box('#e4e4e8', [0, .032, 0], [.009, .006, .004], [0, 0, 0], .002); }, true);
  const malH = mkM(10112, b => { b.box('#7a5a38', [0, -.045, 0], [.012, .15, .012], [0, 0, 0], .004); b.box('#8a5a30', [0, .04, 0], [.05, .032, .032], [0, 0, 0], .005); }, true);
  const restHam = mkM(10113, b => { b.box('#7a5a38', [0, .006, 0], [.14, .012, .012], [0, 0, 0], .004); b.box('#8e8e94', [.075, .011, 0], [.022, .022, .044], [0, 0, 0], .004); }, true);
  const restChi = mkM(10114, b => { b.box('#7a5a38', [-.03, .005, 0], [.09, .01, .012], [0, 0, 0], .004); b.box('#c8c8cc', [.038, .004, 0], [.06, .008, .009], [0, 0, 0], .003); }, true);
  const restMal = mkM(10115, b => { b.box('#7a5a38', [0, .006, 0], [.15, .012, .012], [0, 0, 0], .004); b.box('#8a5a30', [.08, .016, 0], [.032, .03, .05], [0, 0, 0], .005); }, true);
  restHam.position.set(GLDX + .14, TY8, ZT + .09); restHam.rotation.y = .3; restChi.position.set(BRDX + .02, TY8, ZT + .15); restChi.rotation.y = -.1; restMal.position.set(BRDX - .17, TY8, ZT + .16); restMal.rotation.y = .15;
  const toolsM = mkM(10116, b => { b.box('#9a9a98', [0, .004, 0], [.11, .006, .012], [0, 0, 0], .003); b.box('#6a4a2a', [-.07, .005, 0], [.04, .01, .014], [0, 0, 0], .003);                // a file
    b.box('#9a9a98', [.04, .004, .05], [.08, .004, .004], [0, .4, 0], .003); b.box('#7a5a38', [-.01, .006, .06], [.03, .01, .012], [0, .4, 0], .003);                                                                  // an awl
    b.box('#b8b8bc', [-.02, .004, -.06], [.12, .01, .03], [0, -.2, 0], .003); for (let k = 0; k < 8; k++) b.box('#b8b8bc', [-.075 + .02 * k, .01, -.062 + .004 * k], [.006, .008, .006], [0, -.2, 0], .002); b.box('#7a5a38', [.065, .008, -.07], [.04, .014, .018], [0, -.2, 0], .003); }, true);   // a saw
  toolsM.position.set(WKX + .17, TY8, WKZ + .12);
  const wkSh = [[gdSheet, 0], [slIng, 0], [brzSet, 0], [gmSet, 0], [cvBoard, 0], [restHam, 0], [restChi, 0], [restMal, 0], [toolsM, 0]];
  // the glints of the metals, the stones and the cutting
  const metGl = [[GLDX, '#ffe27a'], [SLVX, '#e8f0ff'], [BRZX, '#ffb070']].map(([x, col]) => { const s = spriteGlow(x, TY8 + .045, ZT, .3, col, 0); s.visible = false; g.add(s); const s2 = spriteGlow(x, TY8 + .05, ZT, .13, '#ffffff', 0); s2.visible = false; g.add(s2); return [s, s2]; });
  // a little lamp on the table for the evening of the sabbath and for the night
  const wkLampM = mkM(10117, b => { b.add(G.cylT, '#b8763a', [0, 0, 0], [.03, .022, .03], [0, 0, 0], .006); b.add(G.cyl6, '#a8683c', [0, .022, 0], [.022, .008, .022], [0, 0, 0], .005); b.box('#a8683c', [.03, .02, 0], [.022, .008, .01], [0, 0, 0], .004); }, true);
  const LMP = [WKX - .12, WKZ + .17];
  wkLampM.position.set(LMP[0], TY8, LMP[1]);
  const wkLampGl = spriteGlow(LMP[0] + .03, TY8 + .04, LMP[1], .26, '#ffb060', 0); wkLampGl.visible = false; g.add(wkLampGl);
  const wkLampG2 = spriteGlow(LMP[0] + .03, TY8 + .04, LMP[1], .09, '#fff0c0', 0); wkLampG2.visible = false; g.add(wkLampG2);
  const wkLamp = new THREE.PointLight(0xffb060, 0, 2.4, 1.5); g.add(wkLamp); wkLamp.position.set(LMP[0] + .03, TY8 + .3, LMP[1] - .05);
  // ---------------- the light that gathers on Bezalel (31:3): a column of gold light, motes that fall into it
  const BZP = [WKX - .05, ZB];
  const bzBeam = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(k => { const s = spriteGlow(BZP[0], .3 + .2 * k, BZP[1], .3 + .035 * k, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const bzPool = spriteGlow(BZP[0], WKY + .03, BZP[1], .55, '#ffd890', 0); bzPool.visible = false; g.add(bzPool);
  const bzMotes = mkSmoke8(16, '#ffe29a');
  const bzL = new THREE.PointLight(0xffd890, 0, 2.2, 1.4); g.add(bzL); bzL.position.set(BZP[0], WKY + .7, BZP[1] + .25);
  // ---------------- the sparks of the days (31:17): six, and then the seventh that stands quiet over the tent
  const SPK81 = [0, 1, 2, 3, 4, 5, 6].map(k => { const z = k < 6 ? TC[1] + (k - 2.5) * .3 : TC[1], y = k < 6 ? FY + 1.28 + .06 * Math.cos((k - 2.5) * .55) : FY + 1.62;
    const s = spriteGlow(TC[0] + .1, y, z, .16, '#ffd880', 0); s.visible = false; g.add(s); const h = spriteGlow(TC[0] + .1, y, z, .5, '#ffc860', 0); h.visible = false; g.add(h);
    return { s, h, k, y, z, t0: k < 6 ? 45.45 + .46 * k : 48.7 }; });
  const spkL = new THREE.PointLight(0xffd890, 0, 4.5, 1.3); g.add(spkL); spkL.position.set(TC[0] + .4, FY + 1.3, TC[1]);
  // ---------------- the inside of the tent (31:7): the glow on the table of the bread and on the lampstand (the ark's glow is arkGl8)
  const tbGl81 = spriteGlow(TB[0], SANY + .14, TB[1], .6, '#ffe2a8', 0); tbGl81.visible = false; g.add(tbGl81);
  const lsGl81 = spriteGlow(LS[0], SANY + .3, LS[1], .7, '#ffe2a8', 0); lsGl81.visible = false; g.add(lsGl81);
  // ---------------- the two tablets of the covenant (31:18): stone, with a rounded top, in Moses' hands; the writing is light (a row for each line, lit one after another); a beam of light from above
  const tabGrp = new THREE.Group(); g.add(tabGrp); tabGrp.visible = false;
  const tabSl = mkG(10120, b => { for (const sx of [-1, 1]) { b.box('#9a9286', [sx * .082, -.01, 0], [.14, .21, .02], [0, 0, 0], .008); b.add(G.ico0, '#a39b8e', [sx * .082, .095, 0], [.07, .045, .0108], [0, 0, 0], .006); b.box('#b8b0a2', [sx * .082, -.01, .0105], [.12, .19, .002], [0, 0, 0], .004); b.add(G.ico0, '#b8b0a2', [sx * .082, .095, .0105], [.058, .036, .0016], [0, 0, 0], .003); } }, true);
  tabGrp.add(tabSl);
  const tabRows = []; for (let r = 0; r < 7; r++) for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xffd36a, toneMapped: false })); m.visible = false; m.userData = { r, sx }; tabGrp.add(m); tabRows.push(m); }
  const tabGl = spriteGlow(0, 0, 0, .6, '#ffe2a8', 0); tabGl.visible = false; g.add(tabGl);
  const tabBeam = [0, 1, 2, 3, 4, 5, 6].map(k => { const s = spriteGlow(0, 0, 0, .22 + .03 * k, '#fff0c8', 0); s.visible = false; g.add(s); return s; });
  const tabL = new THREE.PointLight(0xffe2a8, 0, 2.4, 1.4); g.add(tabL);
  // ---------------- the stage hook of the world (a pure function of t)
  const exo31 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    if (t >= 54.3) stMo.visible = false;               // (after exo28(0), which holds the staff again: the staff is put down: both hands hold the tablets)
    const wk = wkOn(t), ev = smooth(58.7, 60.0, t);
    if (!inter) lampL.intensity = lampL.intensity / .45 * (.45 + .5 * ev);
    gateLt.intensity = (.3 + 1.1 * ev) * (.94 + .06 * Math.sin(t * 12.1));
    if (inter) { lampL.intensity *= .5; gateLt.intensity *= .45; }
    FLM.forEach(o => { if (o.gl.userData.s0 === undefined) o.gl.userData.s0 = o.gl.scale.x; o.gl.scale.setScalar(o.gl.userData.s0 * (inter ? .3 : 1)); });
    // ---- the workshop with the work on its table
    [wkMat, wkTable, wkBack, wkLoom, wkWeave].forEach(m => { m.visible = wk; }); wkWeave.scale.set(1, 1, 1);
    wkSh.forEach(([m]) => { m.visible = wk; });
    restHam.visible = wk && !(t >= 15.4 && t < 18.4); restChi.visible = wk && !(t >= 19.9 && t < 21.9); restMal.visible = wk && !(t >= 19.9 && t < 21.9);
    { const uC = smooth(18.54, 18.9, t), uS = smooth(18.96, 19.3, t);                       // the stone is cut (18.54) and set (18.96); it glints on "stones" (19.21-19.82)
      gmRough.visible = wk && t < 18.95; gmRough.scale.setScalar(nsm(1 - uC)); gmCut.visible = wk && uC > .01 && t >= 18.4; gmCut.scale.setScalar(nsm(uC));
      const cx = GEMX - .06 + .15 * uS, cz = ZT + .02 - .02 * uS; gmCut.position.set(cx, TY8 + .012 * uS + .035 * Math.sin(Math.PI * uS), cz);
      const gl = ON(t, 19.2, 19.45, 19.85, 20.3), cutF = ON(t, 18.5, 18.6, 18.8, 18.95) * (.5 + .5 * Math.sin(t * 40));
      gmGl.visible = wk && (gl > .01); gmGl.material.opacity = .7 * gl * (.85 + .15 * Math.sin(t * 9)); gmGl.position.set(GEMX + .09, TY8 + .045, ZT); gmGl2.visible = wk && (gl > .01 || cutF > .02); gmGl2.material.opacity = Math.min(1, .8 * gl + .9 * cutF); gmGl2.position.set(gl > .01 ? GEMX + .09 : GEMX - .06, TY8 + .045, ZT + .02); }
    { const u = smooth(20.0, 21.5, t); cvCuts.visible = wk && u > .01; cvCuts.scale.set(nsm(u), 1, 1); }
    [16.48, 17.23, 17.81].forEach((tg, k) => { const a = ON(t, tg - .08, tg + .18, tg + .55, tg + .95), v = wk && a > .01; metGl[k][0].visible = metGl[k][1].visible = v; metGl[k][0].material.opacity = .8 * a; metGl[k][1].material.opacity = .95 * a * (.8 + .2 * Math.sin(t * 21 + k)); });
    { const a = ON(t, 38.3, 39.0, 60.0, 60.1) + ON(t, 58.7, 59.3, 70, 71), k = Math.max(0, Math.min(1, a)), fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
      wkLampGl.visible = wkLampG2.visible = wk && k > .01; wkLampGl.material.opacity = .85 * k * fl; wkLampG2.material.opacity = .9 * k * fl; wkLamp.intensity = (sid === 'night' ? 1.0 : .8) * k * fl; wkLampM.visible = wk; }
    // ---- the light on Bezalel (31:3): gathers at "filled" (8.49), falls into him with the motes, stays while the narration names the gifts, and is gone by the end of the shot
    { const a = ON(t, 8.35, 9.0, 11.0, 11.3), k = a > .01 ? 1 : 0, fl = .94 + .06 * Math.sin(t * 5.3);
      bzBeam.forEach((s, q) => { s.visible = k > 0; s.material.opacity = .26 * a * fl; s.position.set(BZP[0], .25 + .2 * q, BZP[1]); }); bzPool.visible = k > 0; bzPool.material.opacity = .6 * a * fl; bzPool.position.y = WKY + .03;
      bzL.intensity = 1.5 * a; bzMotes.update(t, a * .9, BZP[0], 1.8, BZP[1], -1.6, .035, 2); }
    // ---- the tent (31:7): the glory glows over it as the narration says "tent" (30.17)
    { const gk = ON(t, 30.1, 30.5, 31.0, 31.4);
      gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
      gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TC[0] + .3, FY + .1, TC[1]]); }
    // ---- the inside: the ark (31.57), the table (32.43), the lampstand (33.16), then the altars (34.02) and the garments (35.07)
    { const ua = ON(t, 31.5, 31.8, 32.1, 32.4); arkGl8.visible = ua > .01; arkGl8.material.opacity = .75 * ua * (.9 + .1 * Math.sin(t * 5));
      const ub = ON(t, 32.4, 32.7, 33.0, 33.3); tbGl81.visible = ub > .01; tbGl81.material.opacity = .7 * ub * (.9 + .1 * Math.sin(t * 5 + 1));
      const uc = ON(t, 33.1, 33.4, 33.9, 34.2); lsGl81.visible = uc > .01; lsGl81.material.opacity = .7 * uc * (.9 + .1 * Math.sin(t * 5 + 2));
      const ud = ON(t, 33.98, 34.25, 34.7, 35.2); altGl.visible = altGl2.visible = ud > .01; altGl.material.opacity = .85 * ud * (.92 + .08 * Math.sin(t * 7)); altGl2.material.opacity = .9 * ud * (.9 + .1 * Math.sin(t * 9 + 1)); altL.intensity = 1.4 * ud; }
    // ---- the days: six sparks (45.45 ... 47.75) and the seventh (48.7), steady; after it the others settle
    { const calm = smooth(48.7, 49.6, t); let sum = 0;
      SPK81.forEach(o => { const u = smooth(o.t0, o.t0 + .55, t), on = u > .01 && t < 58.7; o.s.visible = o.h.visible = on; if (!on) return; const k7 = o.k === 6, fl = k7 ? 1 : (1 - calm) * (.82 + .1 * Math.sin(t * 7 + o.k * 1.3) + .08 * Math.sin(t * 13 + o.k)) + calm * .9;
        const pop = 1 + .8 * Math.exp(-(t - o.t0) * 3.2) * (t > o.t0 ? 1 : 0), sz = (k7 ? .42 : .28) * nsm(u) * pop; o.s.scale.set(sz, sz, 1); o.s.material.opacity = Math.min(1, u * fl * (k7 ? 1.1 : 1)); o.h.scale.set(sz * 2.8, sz * 2.8, 1); o.h.material.opacity = .45 * u * fl; o.h.position.y = o.y + (k7 ? .0 : .03 * Math.sin(t * 1.7 + o.k)); o.s.position.y = o.h.position.y; sum += u * (k7 ? 1.4 : 1); });
      spkL.intensity = .26 * sum * (sid === 'six' || sid === 'seventh' ? 1 : 0); }
    // ---- the night (58.7-): a thin column of smoke rises from the tent
    nightSmoke.update(t, sid === 'night' ? .9 * smooth(58.9, 60.4, t) : 0, TC[0] + .1, FY + WH + .22, TC[1], 1.7, .07, .5);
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
    { const VOX = [[0.3, 2.3], [51.5, 54.2]]; let k = 0; for (const [a, b] of VOX) k = Math.max(k, ON(t, a - .15, a + .3, b - .25, b + .5));
      voiceG.position.set(SINP[0], sumY + 1.5, SINP[1] + .25); voiceG.material.opacity = .34 * k * (.92 + .08 * Math.sin(t * 8.3)); voiceG.visible = k > .01; }
    // the lamps of the camp are lit for the sabbath and burn on
    { LAN.forEach((o, q) => { const kl = smooth(40.5 + .2 * q, 40.9 + .2 * q, t), fl = .9 + .08 * Math.sin(t * 11 + q) + .04 * Math.sin(t * 19 + q * 2); o.sp.visible = kl > .01; o.sp.material.opacity = .85 * kl * fl; }); }
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = [[0.0, 7.2, 3.0, 8.5, 1.0], [2.3, 9.4, 1.5, 9.4, 1.4], [8.2, 9.35, 1.0, 8.6, 1.1], [11.3, 9.4, 1.3, 9.0, 1.5], [15.4, 9.3, 1.0, 8.7, 1.3], [18.4, 8.8, 1.0, 8.6, 1.3], [19.9, 10.0, 1.0, 8.6, 1.3], [21.9, 9.6, 1.1, 8.9, 1.4], [25.5, 9.6, 1.4, 9.6, 1.5], [29.4, 9.6, 1.4, 5.5, 1.5], [31.35, 8.6, 0.9, 4.9, 0.6], [34.0, 10.8, 1.2, 5.3, 1.6], [37.7, 9.6, 1.2, 9.4, 1.3], [40.3, 4.6, 1.3, 9.8, 1.2], [44.9, 8.0, 2.0, 6.5, 0.6], [48.3, 8.0, 2.0, 6.5, 0.6], [51.3, 7.2, 3.0, 8.5, 1.0], [54.3, 5.45, 0.9, 6.3, 0.6], [58.7, 9.4, 1.3, 9.0, 1.1]];
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
    hold(MO, 1, stMo, [.04, 1, 0], true);
    hold(CROWD[0], 1, hornM, [.1, 1, .25], false);   // (no horn in this episode)
    // the pool, the stakes and the rope of the limit (19:12)
    STK.forEach((gr, i) => { gr.visible = false; });   // (no limit in this episode)
    ROP.forEach((m, i) => { m.visible = false; });
    // the cloud over the mountain, thick on the third morning (19:16), and the dark sky above it
    { const kc = 1, kd = 0, kfire = .72, fl = .8 + .12 * Math.sin(t * 9.1) + .08 * Math.sin(t * 15.7 + 1);
      CAPB.forEach(o => { const a = o.a + t * .07, gr = kc * (.92 + .08 * Math.sin(t * .8 + o.ph)), rr = o.rr * (.6 + .5 * kc); o.m.visible = kc > .02; o.m.position.set(SINP[0] + Math.cos(a) * rr, sumY + .25 + o.y * kc, SINP[1] + Math.sin(a) * rr); o.m.scale.set(o.s * 1.3 * gr, o.s * .85 * gr, o.s * 1.3 * gr); o.m.material.emissive.setRGB(.5 * kfire * fl, .2 * kfire * fl, .04 * kfire * fl); });
      DECK.forEach(o => { const a = o.a + t * .03; o.m.visible = kd > .02; o.m.position.set(SINP[0] + Math.cos(a) * o.rr, sumY + o.y, SINP[1] + Math.sin(a) * o.rr * .8); o.m.scale.set(o.s * 1.6 * kd, o.s * .38 * kd, o.s * 1.3 * kd); o.m.material.emissive.setRGB(.12 * kfire * fl, .05 * kfire * fl, 0); });
      const ks = .5, kw = .7;
      SMK.forEach(o => { const u = ((t * o.sp + o.ph) % 1 + 1) % 1, e = Math.sin(Math.PI * u); o.m.visible = ks > .02; o.m.position.set(SINP[0] + o.ox * (.4 + 1.5 * u) + .6 * u * u, sumY + .1 + u * 4.0, SINP[1] + o.oz * (.4 + 1.5 * u)); o.m.scale.setScalar(o.s * (.5 + 1.7 * u)); o.m.material.opacity = .62 * ks * Math.pow(e, .8); o.m.material.emissive.setRGB(.5 * kfire * fl * (1 - u), .2 * kfire * fl * (1 - u), .03 * kfire * fl * (1 - u)); });
      WRAP.forEach(o => { const a = o.a + .05 * Math.sin(t * .4 + o.ph), x = SINP[0] + Math.cos(a) * o.rad / .9, z = SINP[1] + Math.sin(a) * o.rad; o.m.visible = kw > .02; o.m.position.set(x, hC(x, z) + .25 + .1 * Math.sin(t * .7 + o.ph), z); o.m.scale.set(o.s * (.7 + .5 * kw), o.s * (.5 + .4 * kw), o.s * (.7 + .5 * kw)); o.m.material.opacity = .5 * kw; o.m.material.emissive.setRGB(.35 * kfire * fl, .13 * kfire * fl, .02 * kfire * fl); });
      fireG.forEach((o, q) => { const k = kfire * (.8 + .2 * Math.sin(t * (7 + q * 2.3) + q)); o.sp.visible = k > .02; o.sp.material.opacity = (q ? .6 : .5) * k; o.sp.position.set(SINP[0] + o.dx, sumY + o.dy + .1 * Math.sin(t * 3 + q), SINP[1] + o.dz); o.sp.scale.setScalar(o.s * (.92 + .08 * Math.sin(t * 5.3 + q))); });
      fireL.position.set(SINP[0], sumY + .6, SINP[1] + 1.2); fireL.intensity = 3.2 * kfire * fl; }
    bolts.forEach(o => { o.grp.visible = t > o.tf - .03 && t < o.tf + .13; });
    // the horn: rings of shock over the foot of the mountain, and the stones that roll down
    SHR.forEach((pr, k) => pr.forEach((m, j) => { const u = (t - RINGS[k] - .18 * j) / 1.5, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; const e = 1 - Math.pow(1 - u, 2.2); m.position.set(SINP[0], .4, SINP[1] + 4.0); m.scale.set(.5 + 7.5 * e, 1, .5 + 7.5 * e); m.material.opacity = .5 * Math.pow(1 - u, 1.6); }));
    FALL.forEach(o => { const u = (t - o.t0) / 2.6, ok = u > 0 && u < 1; o.m.visible = ok; if (!ok) return; const rr = lerp(o.r0, o.r0 + 2.2, u), x = SINP[0] + Math.cos(o.a) * rr / .9, z = SINP[1] + Math.sin(o.a) * rr; o.m.position.set(x, hC(x, z) + o.s * .6 + .06 * Math.abs(Math.sin(u * 17)), z); o.m.scale.setScalar(o.s); o.m.rotation.set(u * 14, u * 9, 0); });
    exo31(t);
  };
  const exoDust = t => { const k2 = ON(t, 0.0, 1.0, 62.0, 64.0);
    dust.update(t, .2 * k2, [7.0, .3, 6.6]); dustR.update(t, 0, [6.0, .15, 6.6]); };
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

  // ================================ the acts (Exodus 31)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only a few of it are in this episode)
  const DE8 = faceTo([0, 0], [1, 0]), DW8 = faceTo([0, 0], [-1, 0]), DS8 = faceTo([0, 0], [0, 1]), DN8 = faceTo([0, 0], [0, -1]);   // east, west, south, north
  const aWork = (tt, ph, k = 1) => k > .001 ? { a0x: k * (-.85 + .12 * Math.sin(tt * 4.6 + ph)), a1x: k * (-.85 + .12 * Math.sin(tt * 4.6 + ph + 2.1)), a0z: .18 * k, a1z: -.18 * k } : {};   // both hands working at the table
  const aTab = k => k > .001 ? { a0x: -1.05 * k, a1x: -1.05 * k, a0z: .2 * k, a1z: -.2 * k } : {};                     // both arms forward: Moses holds the tablets
  // ---- the people: Moses (the figure of the earlier episodes), Aaron and his four sons (Episodes 78-80), Bezalel and Oholiab, five craftsmen of the workshop of Exodus 28
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const AAR = PROPT(5801, { pants: '#9a8664', top: '#8a7a5a', hair: '#6a665e', beard: '#7a766c', cloth: null }, .3);
  const SONP = [PROPT(5811, { pants: '#9a8664', top: '#8a7a5a', hair: '#241610', beard: '#2a1a10', cloth: null }, .27), PROPT(5812, { pants: '#9a8664', top: '#867456', hair: '#241610', skin: '#b88a60', cloth: null }, .27),
    PROPT(5813, { pants: '#9a8664', top: '#8a7a5a', hair: '#2a1a10', beard: '#2a1a10', skin: '#a8754c', cloth: null }, .27), PROPT(5814, { pants: '#9a8664', top: '#867456', hair: '#2a1a10', skin: '#b08058', cloth: null }, .27)];
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel: a tan tunic, a blue sash, bare head, dark curls and beard
  const OHO = PROPT(5832, { pants: '#e0d4b8', top: '#5a7a5a', skin: '#a8714a', hair: '#241610', beard: '#2a1a10', cloth: '#efe6d0', sash: '#7a3a90' }, .43);       // Oholiab: a green tunic, a purple sash, a pale head cloth
  const CR = [HB[3], HB[4], HB[5], HB[6], HB[7]];                                // the craftsmen C1 ... C5
  // ---- the places
  const MP2 = [5.45, 5.3];                                       // Moses at the foot of the mountain
  const ROW8 = [[10.2, 3.95], [10.5, 3.95], [10.8, 3.95], [11.1, 3.95], [11.4, 3.95]];   // the five priests in a row: Aaron, Nadab, Abihu, Eleazar, Ithamar
  const NZ = ZB;                                                 // the north line of the workshop table: the craftsmen stand here and face south
  // a place for every time window: [t0, t1, [x, z], [x2, z2]?]: a window with a second place is a walk from the first to the second; the jump to the next window falls in the millisecond before the cut
  const plc8 = segs => { const ks = []; segs.forEach(([t0, t1, p, q], i) => { const nx = segs[i + 1];
      ks.push([i === 0 ? t0 : t0 - .001, p[0], p[1], 'L']); const e = q || p; ks.push([nx ? Math.min(t1, nx[0] - .002) : t1, e[0], e[1], 'L']); }); return ks; };
  const within8 = segs => t => segs.some(([a, b]) => t >= a && t < b);
  // ---- Moses: at the foot of the mountain when the LORD speaks (31:1), and again when the LORD has finished speaking and gives him the tablets (31:18)
  const MOSEG = [[0, 2.3, MP2], [51.3, 58.7, MP2]];
  act(MO, plc8(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.3) return toP([p.x, p.z], [7.2, -.6]); if (tt < 54.3) return DN8 + .02 * Math.sin(tt * .5); return DS8 + .015 * Math.sin(tt * .6); },
    ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, .6, 1.0, 1.9, 2.3)),
      aO(.28 * ON(tt, 52.0, 52.5, 53.9, 54.3)), aTab(ON(tt, 54.45, 55.1, 58.2, 58.7))) });
  // ---- Aaron and his sons: the priests in a row at the altar (the garments of the priests are among the things the craftsmen make, 31:10)
  const AASEG = [[34.0, 37.7, ROW8[0]]];
  act(AAR, plc8(AASEG), { show: within8(AASEG), sp: 6, face: () => DS8 + .02, ex: tt => mixA({ lx: .01 * Math.sin(tt * 1.1) }, aF(.3 * ON(tt, 34.6, 35.0, 37.3, 37.65))) });
  SONP.forEach((f, k) => { const sg = [[34.0, 37.7, ROW8[k + 1]]];
    act(f, plc8(sg), { show: within8(sg), sp: 6, ph: k * 1.9, face: () => DS8 + .05 * Math.sin(k), ex: tt => mixA({ lx: .01 }, aF(.28 * ON(tt, 34.7, 35.1, 37.3, 37.65))) }); });
  // ---- Bezalel: at the north line of the table. 2.3-8.2 at work, then still; 15.4-18.4 he goes from the gold to the silver to the bronze with the hammer; 18.4-19.9 at the bench of the stones; 19.9-21.9 with the mallet and the chisel at the board; then with Oholiab; in the row for the sabbath
  const MGX = GLDX, MSX = SLVX, MRX = BRZX;
  const BEZSEG = [[2.3, 11.3, [9.35, NZ]], [11.3, 15.4, [9.3, NZ]], [15.4, 16.85, [MGX, NZ]], [16.85, 17.25, [MGX, NZ], [MSX, NZ]], [17.25, 17.55, [MSX, NZ]], [17.55, 17.95, [MSX, NZ], [MRX, NZ]], [17.95, 18.4, [MRX, NZ]],
    [18.4, 19.9, [GEMX + .06, NZ]], [19.9, 21.9, [BRDX - .02, NZ]], [21.9, 29.4, [9.2, NZ]], [37.7, 40.3, [9.41, 8.62]]];
  const bezMoves = tt => (tt >= 16.85 && tt < 17.25) || (tt >= 17.55 && tt < 17.95);
  act(BEZ, plc8(BEZSEG), { show: within8(BEZSEG), sp: 6, ph: 0.3,
    face: (tt, p) => { if (p.mv) return null; if (tt < 3.4) return DS8 + .02 * Math.sin(tt * .7); if (tt >= 21.9 && tt < 23.7) return DE8 + .1; return DS8 + .03 * Math.sin(tt * .5); },
    ex: tt => { const mv = bezMoves(tt), work = ON(tt, 2.3, 2.35, 3.3, 3.5) + ON(tt, 11.3, 11.6, 15.3, 15.4) + ON(tt, 18.5, 18.6, 19.8, 19.9);
      const ham = !mv ? ON(tt, 15.4, 15.5, 18.3, 18.4) : 0, wood = ON(tt, 19.9, 20.0, 21.8, 21.9);
      return mixA({ lx: ham > .5 || wood > .5 ? .12 + .04 * Math.sin(tt * 17) : -.17 * ON(tt, 8.5, 9.0, 10.8, 11.2) + .015 * Math.sin(tt * 1.3) },
        aWork(tt, .2, Math.min(1, work)),
        ham > .001 ? { a1x: -1.0 * ham + .32 * ham * Math.sin(tt * 17), a1z: -.12 * ham } : {},
        wood > .001 ? { a0x: -1.0 * wood, a1x: -1.05 * wood + .22 * wood * Math.sin(tt * 14), a0z: .14 * wood, a1z: -.12 * wood } : {},
        aO(.3 * ON(tt, 8.7, 9.2, 10.7, 11.1)), aF(.3 * ON(tt, 3.5, 3.9, 8.0, 8.2) + .3 * ON(tt, 22.0, 22.4, 25.0, 25.4) + .3 * ON(tt, 38.2, 38.6, 40.0, 40.3))); } });
  // ---- Oholiab: comes in from the east (22.0) and stands beside Bezalel; 25.5-29.4 he works at the table; in the row for the sabbath
  const OHOSEG = [[21.95, 25.5, [11.15, 7.3], [9.97, NZ]], [25.5, 29.4, [9.97, NZ]], [37.7, 40.3, [9.78, 8.62]]];
  { const rt = route(21.95, [11.15, 7.3]).go(.7, [9.97, NZ]).wait(25.5); const oh = [...rt.keys.map(k => k), [25.52, 9.97, NZ, 'L'], [29.4, 9.97, NZ, 'L'], [37.699, 9.97, NZ, 'L'], [37.7, 9.78, 8.62, 'L'], [40.3, 9.78, 8.62, 'L']];
    act(OHO, oh, { show: within8(OHOSEG), sp: 6, ph: 1.1,
      face: (tt, p) => { if (p.mv) return null; if (tt < 29.4) return tt < 25.5 ? DS8 - .1 : DS8 + .03 * Math.sin(tt * .6); return DS8 + .03 * Math.sin(tt * .6 + 1); },
      ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1 + 1) }, aWork(tt, 1.6, ON(tt, 26.9, 27.0, 29.2, 29.4)), aF(.3 * ON(tt, 24.2, 24.6, 26.7, 26.9) + .3 * ON(tt, 38.2, 38.6, 40.0, 40.3))) }); }
  // ---- the five craftsmen: C1 west of Bezalel, C2 at the loom, C3 at the west end of the table, C4 and C5 on the south side (2.3-8.2); in the row of the others (25.5-29.4); in the row for the sabbath (37.7-40.3)
  const SABX = [8.3, 8.67, 10.15, 9.04, 10.52];                   // C1 C2 C3 C4 C5 in the row of the sabbath (the order: C1 C2 C4 Bezalel Oholiab C3 C5)
  const OTHX = [8.35, 8.98, 9.62, 10.26, 10.9];
  const CSEG = [
    [[2.3, 18.4, [8.62, NZ]], [19.9, 25.5, [8.62, NZ]]],
    [[2.3, 18.4, [10.42, 7.56]], [21.9, 25.5, [10.42, 7.56]]],
    [[2.3, 15.4, [8.3, 8.05]]],
    [[2.3, 8.2, [8.95, 8.52]]],
    [[2.3, 8.2, [9.85, 8.52]]]];
  CR.forEach((f, k) => { const segs = [...CSEG[k], [25.5, 29.4, [OTHX[k], 8.75]], [37.7, 40.3, [SABX[k], 8.62]]];
    act(f, plc8(segs), { show: within8(segs), sp: 6, ph: k * 1.7,
      face: (tt, p) => { if (p.mv) return null; if (tt < 3.4) return k < 3 ? (k === 2 ? DE8 : DS8) : DN8 + .05 * Math.sin(tt + k); if (tt < 8.2) return toP([p.x, p.z], [9.35, NZ]); if (tt < 25.5) return k === 2 ? DE8 : DS8 + .05 * Math.sin(tt * .5 + k); return DS8 + .04 * Math.sin(tt * .45 + k * 1.3); },
      ex: tt => mixA({ lx: .02 + .01 * Math.sin(tt * 1.2 + k) }, aWork(tt, k * 1.3 + .5, (ON(tt, 2.3, 2.35, 3.3, 3.5) + ON(tt, 8.2, 8.25, 21.8, 21.9) * (k < 2 ? 1 : 0) + ON(tt, 21.9, 22.0, 25.4, 25.5) * (k < 2 ? 1 : 0)) * (k < 3 ? 1 : (tt < 8.2 ? 1 : 0))),
        aF(.28 * ON(tt, 3.5, 3.9, 8.0, 8.2) + .28 * ON(tt, 25.6, 26.0, 29.0, 29.4) + .28 * ON(tt, 38.2, 38.6, 40.0, 40.3))) }); });
  // ---- what is added to the figures: Aaron's garments (Exodus 28) and his sons' tunics, the lights that gather on the chosen craftsmen, the tools in the hands, the tablets
  let AD = null, SD = null, HAL = null, HB8 = null;
  const SASH = ['#40399a', '#7a3a90', '#b3302a', '#40399a'];
  const _mid = new THREE.Vector3(), _hl = new THREE.Vector3(), _hr = new THREE.Vector3();
  const post81 = t => {
    if (!AD) { AD = dressAaron(AAR); SD = SONP.map((f, k) => dressSon(f, SASH[k], k));
      HAL = [AAR, ...SONP].map(f => { const s = spriteGlow(0, 1.18, 0, .9, '#ffe2a8', 0); s.visible = false; f.group.add(s); return s; });
      HB8 = [BEZ, OHO, ...CR].map(f => { const s = spriteGlow(0, 1.22, 0, 1.15, '#ffe2a8', 0); s.visible = false; f.group.add(s); return s; }); }
    // Aaron's garments of Exodus 28 (all on) and the tunics, sashes and caps of his sons
    AD.grp.visible = true; AD.robe.visible = AD.hem.visible = true; AD.sleeves.forEach(m => { m.visible = true; }); AD.eph.visible = true; AD.onyx.forEach(m => { m.visible = true; }); AD.bp.grp.visible = true; AD.tur.visible = true; AD.plate.visible = true;
    AD.robe.scale.setScalar(1); AD.hem.scale.setScalar(1); AD.eph.scale.setScalar(1); AD.bp.grp.scale.setScalar(1); AD.tur.scale.setScalar(1);
    AD.bp.glows.forEach((s, k) => { s.material.opacity = .4 * (.85 + .15 * Math.sin(t * 6.3 + k * .9)); }); AD.bp.halo.material.opacity = .2 * (.85 + .15 * Math.sin(t * 6.3)); AD.bp.marks.forEach(m => { m.visible = true; });
    AD.bellGl.forEach(s => { s.visible = false; }); AD.plGl.visible = false;
    SD.forEach(o => { o.grp.visible = true; o.tunic.visible = true; o.sl.forEach(m => { m.visible = true; }); o.sh.visible = true; o.sh.scale.set(1, 1, 1); o.cap.visible = true; o.cap.position.y = 0; });
    // the light on the priests as the narration says "garments" (35.07) and "priests" (35.85): it gathers (35.05-35.7), stays and fades at the cut
    HAL.forEach((s, k) => { const a = ON(t, 35.05 + .08 * k, 35.75 + .04 * k, 37.2, 37.65); s.visible = a > .01 && [AAR, ...SONP][k].group.visible; s.material.opacity = .6 * a * (.9 + .1 * Math.sin(t * 5 + k)); });
    // the light on the craftsmen: on Bezalel as he is named (3.54-11.3), on Oholiab (22.0-25.4), on the others one after another (26.1 + .37 each; strongest at "craftsmen" 27.74-28.43)
    { const hb = (k, a) => { const s = HB8[k]; s.visible = a > .01 && [BEZ, OHO, ...CR][k].group.visible; s.material.opacity = .55 * a * (.9 + .1 * Math.sin(t * 5 + k * 1.7)); };
      hb(0, ON(t, 3.5, 4.1, 10.9, 11.4)); hb(1, ON(t, 22.0, 22.6, 25.0, 25.5));
      for (let k = 0; k < 5; k++) hb(2 + k, ON(t, 26.1 + .37 * k, 26.7 + .37 * k, 29.0, 29.4) * (.7 + .5 * ON(t, 27.74, 28.0, 28.4, 28.8))); }
    // the tools in the hands of Bezalel: the hammer (15.4-18.4), the mallet and the chisel (19.9-21.9)
    hamH.visible = chiH.visible = malH.visible = false;
    if (BEZ.group.visible) {
      if (t >= 15.4 && t < 18.4) { const ph = .35 + 1.0 * (.5 + .5 * Math.sin(t * 17)); hold(BEZ, 1, hamH, [0, Math.cos(ph + .6), Math.sin(ph + .6)], true); }
      if (t >= 19.9 && t < 21.9) { hold(BEZ, 1, malH, [0, .9, .5 + .3 * Math.sin(t * 14)], true); hold(BEZ, 0, chiH, [0, -1, .35], true); }
    }
    // the stone tablets (31:18): they take shape in the hands of Moses (55.3-55.8), light writes on them from the top (57.0-58.6), and a beam falls on them from above
    { const on = MO.group.visible && t >= 55.25 && t < 58.7, u = nsm(smooth(55.25, 55.85, t));
      tabGrp.visible = on; tabGl.visible = on; tabL.intensity = 0; tabBeam.forEach(s => { s.visible = false; });
      if (on) { MO.group.updateMatrixWorld(true); _hl.copy(handW(MO, 0)); _hr.copy(handW(MO, 1)); _mid.copy(_hl).add(_hr).multiplyScalar(.5);
        const ry = MO.group.rotation.y; tabGrp.rotation.set(0, ry, 0); tabGrp.scale.setScalar(Math.max(.001, u));
        tabGrp.position.set(_mid.x + Math.sin(ry) * .035, _mid.y + .085, _mid.z + Math.cos(ry) * .035);
        // the writing: a row of light for each line, lit from the top downwards, from the left to the right of the line (57.0-58.6)
        const wr = smooth(57.0, 58.55, t);
        tabRows.forEach(m => { const { r, sx } = m.userData, r0 = r / 7 * .88, g0 = smooth(r0, r0 + .2, wr), w = [.09, .07, .09, .06, .08, .09, .05][r];
          m.visible = g0 > .01; m.scale.set(Math.max(.001, w * g0), .0065, .002); m.position.set(sx * .082 - w / 2 + w * g0 / 2 + (sx > 0 ? .004 : -.004), .072 - .0265 * r, .0125); m.material.transparent = true; m.material.opacity = 1; });
        const kf = ON(t, 57.2, 57.55, 58.2, 58.65);
        tabGl.position.set(tabGrp.position.x, tabGrp.position.y + .02, tabGrp.position.z + .06 * Math.cos(ry) + .02); tabGl.scale.set(.2 + .16 * kf, .2 + .16 * kf, 1); tabGl.material.opacity = .1 + .32 * kf;
        const kb = ON(t, 55.1, 55.7, 58.2, 58.65);
        tabBeam.forEach((s, k) => { s.visible = kb > .01; s.position.set(tabGrp.position.x - Math.sin(ry) * .3, tabGrp.position.y + .12 + .2 * k, tabGrp.position.z - Math.cos(ry) * .3); s.material.opacity = .13 * kb * (.92 + .08 * Math.sin(t * 6 + k)); });
        tabL.position.set(tabGrp.position.x + Math.sin(ry) * .3, tabGrp.position.y + .15, tabGrp.position.z + Math.cos(ry) * .3); tabL.intensity = .35 * (.35 * kb + .65 * kf); } }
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
    post81(t);   // (after the hiding of the figures that block the camera, so that a hidden carrier shows no jar)
    // ---- the donkeys
    dnk.forEach(d => { d.group.visible = false; });
    DKR.forEach(w => { if (!w.show(t)) return; const d = w.d, p = kp(t, w.keys); d.group.visible = true; d.group.position.set(p.x, gAt(p.x, p.z) - .02, p.z); d.group.rotation.y = (w.face != null ? w.face : hdgAt(w.keys, t)) - Math.PI / 2; walkLegs(d.legs, t + w.keys.length, 7, p.mv ? .4 : 0); });
    // ---- the props of Genesis 45
    ropeG.visible = false; giftsA.visible = silverA1.visible = silverA2.visible = giftsB.visible = basin.visible = tableG.visible = false; silverIn.visible = false; silverSp.visible = false; sackCourt.visible = false; glint.visible = false;
    // ---- Exodus 31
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
  const FIRE = ['#6a5c70', '#3a2a28', .8, '#ffb060', 1.9, [2, 3.2, -9], .6, '#ff9040', FD, 14];   // the third morning: the fire on the mountain, the sun a dull orange from the north
  const light = [Dk(0.0, ...DAWN), Dk(2.2, ...DAWN), Dk(2.3, ...MORN), Dk(11.2, ...MORN), Dk(11.3, ...GOLD), Dk(29.3, ...GOLD), Dk(29.4, ...GOLDS), Dk(37.6, ...GOLDS), Dk(37.7, ...DUSK), Dk(44.8, ...DUSK), Dk(44.9, ...NIGHT), Dk(51.2, ...NIGHT), Dk(51.3, ...HAZE), Dk(58.6, ...HAZE), Dk(58.7, ...NIGHT), Dk(62.8, ...NIGHT), Dk(90, ...DUSK)];
  const bg = [[0.0, ['#5a68a8', '#f2b890']], [2.2, ['#5a68a8', '#f2b890']], [2.3, ['#6a8cc8', '#f8d098']], [11.2, ['#6a8cc8', '#f8d098']], [11.3, ['#6a90cc', '#fadca0']], [29.3, ['#6a90cc', '#fadca0']], [29.4, ['#6a82bc', '#f6c088']], [37.6, ['#6a82bc', '#f6c088']], [37.7, ['#2e3a68', '#d88a60']], [44.8, ['#2e3a68', '#d88a60']], [44.9, ['#10183a', '#3c4a80']], [51.2, ['#10183a', '#3c4a80']], [51.3, ['#8aa4c8', '#f2dcb4']], [58.6, ['#8aa4c8', '#f2dcb4']], [58.7, ['#10183a', '#3c4a80']], [62.8, ['#10183a', '#3c4a80']], [90, ['#2e3a68', '#d88a60']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
  // the leftovers of an earlier stage (a house with a courtyard, palms, the great oak, trees) lie in the far west of the island: not in this episode
  for (let k = occ.length - 1; k >= 0; k--) { if (occ[k].m.position.x < -1.0) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  { const bb = new THREE.Box3(); g.updateMatrixWorld(true);
    [ca, g].forEach(par => par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c); if (isFinite(bb.max.x) && bb.max.x < -1.0 && bb.max.x - bb.min.x < 6) c.visible = false; })); }
  return { group: g, update, light, bg, far, pl: [...torchL, gateL, homeL, laneL, ...hallL, fireL], state };
}
