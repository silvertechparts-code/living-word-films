// Derives g11/src/world75.js from world70.js (Mount Sinai in the terrain, the cloud, the smoke, the fire, the camp, the people and the helpers) and replaces the Exodus 20 acts with the Exodus 25 acts
// (verse numbers after the NRSV-CE; the film follows the chapter): the LORD told Moses to ask the Israelites for gifts from everyone whose heart prompts them to give (25:1-2); gold, silver and bronze, blue, purple and crimson yarns, fine linen, acacia wood, oil for the lamps, spices and precious stones (25:3-7);
// let them make me a sanctuary, that I may dwell in their midst (25:8), by the pattern shown to Moses (25:9; 25:40); an ark of acacia wood, covered with pure gold inside and out, with a molding of gold, four rings and poles to carry it, and the covenant put inside (25:10-16);
// a cover of pure gold with two cherubim of gold facing each other, their wings spread above, overshadowing the cover (25:17-20); there I will meet you, and from above the cover, from between the cherubim, I will speak with you (25:21-22);
// a table of acacia overlaid with gold, with a molding, and the bread of the Presence on it always before the LORD (25:23-30); a lampstand of pure beaten gold with six branches and seven lamps (25:31-39); see that you make them according to the pattern shown you on the mountain (25:40).
// (the cubit measures, the plates, dishes, flagons and bowls of the table, the cups and calyxes of the lampstand and the poles of the table are not in the film: the narration shortens them.)
// Cinematic interpretation (Scripture gives none of these): that the people bring the gifts to the foot of the mountain in this scene (Exodus 35-36 tells of it), the pile, the stakes and the cord and the floor of pale stone that mark the place, the shapes and sizes of the ark, the cover, the cherubim, the table, the loaves and the lampstand,
// the tent that stands over the holy place at the end (Exodus 26: the chapter itself says only sanctuary), the light above the cover (a shape of light only: God is never drawn), how the people look and what they do.
// The cloud and the glow over Sinai stay from Exodus 24:15-18, where Moses is on the mountain.
// (the terrain, the sky, the people and the helpers are those of Episodes 60-74)
import * as THREE from 'three';
import { GB, G, rng, lerp, clamp, smooth, lam, person, pose, spriteGlow, shaft, pool, ringMesh } from './kit.js';
import { seg, ease, rgbOf, mx, css } from './util.js';
import { pk, makeMotes, roundTreeGeo, oliveGeo, makeSheep, makeOx, makeQuad, makeCamel, makeDonkey, walkLegs } from './props.js';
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
  const CLOUD = [[0.0, '#d0b4b8'], [2.1, '#d0b4b8'], [2.2, '#f0d0a8'], [16.2, '#f0d0a8'], [16.3, '#e8d0ac'], [33.9, '#e8d0ac'], [34.0, '#e8c8a4'], [52.1, '#e8c8a4'], [52.2, '#4a3a5a'], [62.8, '#4a3a5a'], [90, '#4a3a5a'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0.0, '#5a4a5c'], [2.1, '#5a4a5c'], [2.2, '#6a5848'], [16.2, '#6a5848'], [16.3, '#6a5a48'], [33.9, '#6a5a48'], [34.0, '#6a5648'], [52.1, '#6a5648'], [52.2, '#2a2238'], [62.8, '#2a2238'], [90, '#2a2238'], [110, '#7a5668'], [130, '#6a5c4a']];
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
  const nightF = t => .55 * smooth(58.6, 62.4, t);   // the dusk at the end: the first stars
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

  // ---- Exodus 25 (25:1-40)
  const HIDEQ = ['hearts', 'metals', 'cloths', 'stones', 'sanct', 'dwell', 'ark', 'gold', 'covenant', 'cover', 'cherubim', 'table', 'bread', 'lampstand', 'lamps'];   // the shots in which the people standing between the camera and the subject are not drawn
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

  // ---- Exodus 25 (25:1-40): the gifts at the foot of the mountain, the place of the sanctuary, the ark with its rings and poles, the cover with the two cherubim, the table with the bread, the lampstand (cinematic interpretation: Scripture gives the instructions, not the pictures)
  const SHW = {mount: [0.0, 2.2], speak: [2.2, 4.4], hearts: [4.4, 8.0], metals: [8.0, 10.8], cloths: [10.8, 14.0], stones: [14.0, 16.3], sanct: [16.3, 19.2], dwell: [19.2, 22.4], ark: [22.4, 24.8], gold: [24.8, 28.8], covenant: [28.8, 32.0], cover: [32.0, 34.0], cherubim: [34.0, 38.4], meet: [38.4, 42.0], voice: [42.0, 45.4], table: [45.4, 48.6], bread: [48.6, 52.2], lampstand: [52.2, 55.6], lamps: [55.6, 58.2], pattern: [58.2, 62.9]};   // the shot windows (data75.py)
  const MP = [6.2, 5.45], GP = [6.2, 6.0];                          // where Moses stands at the foot of the mountain; the pile of gifts in front of him
  const SAN = [8.0, 4.95], SAW = .85, SAD = .75;                    // the place of the sanctuary: centre, half width (x), half depth (z)
  const SANY = (() => { let m = -9; for (const dx of [-1, 0, 1]) for (const dz of [-1, 0, 1]) m = Math.max(m, hC(SAN[0] + dx * SAW, SAN[1] + dz * SAD)); return m; })() + .035;   // the floor is level
  const AK = [8.0, 4.55], TB = [8.5, 5.12], LS = [7.5, 5.12];        // the ark, the table, the lampstand
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const goldM = c => new THREE.MeshLambertMaterial({ color: c });
  // ---------------- the gifts (25:3-7): gold, silver, bronze, blue, purple and crimson yarn, fine linen, acacia wood, oil for the lamps, spices, gems
  const GIFT = {
    gold: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#e4b63e', p(0, .015, 0), c(.11, .03, .055), [0, .1, 0], .01); b.box('#d6a634', p(.01, .045, .005), c(.095, .03, .05), [0, -.15, 0], .01); b.add(G.cyl6, '#ecc44c', p(-.07, 0, .05), c(.028, .05, .028), [0, 0, 0], .008); },
    silver: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#d4d8e0', p(0, .015, 0), c(.11, .03, .055), [0, -.1, 0], .01); b.box('#bcc2cc', p(-.01, .045, .005), c(.095, .03, .05), [0, .15, 0], .01); b.add(G.cyl6, '#e4e8ee', p(.07, 0, .05), c(.026, .045, .026), [0, 0, 0], .008); },
    bronze: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.add(G.cyl6, '#b2743c', p(0, 0, 0), c(.045, .06, .045), [0, 0, 0], .01); b.add(G.cyl6, '#c88a50', p(0, .058, 0), c(.052, .012, .052), [0, 0, 0], .008); b.box('#9a6030', p(.05, .035, 0), c(.02, .012, .012), [0, 0, 0], .004); b.box('#9a6030', p(-.05, .035, 0), c(.02, .012, .012), [0, 0, 0], .004); },
    yarn: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.add(G.ico0, '#3a58b0', p(-.035, .026, 0), c(.038, .026, .038), [0, 0, 0], .012); b.add(G.ico0, '#7a3a96', p(.03, .026, .01), c(.038, .026, .038), [0, 1, 0], .012); b.add(G.ico0, '#b8301e', p(0, .07, -.005), c(.036, .025, .036), [0, 2, 0], .012); },
    linen: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#f2ead6', p(0, .012, 0), c(.1, .024, .07), [0, 0, 0], .006); b.box('#e6dcc4', p(0, .036, 0), c(.095, .024, .066), [0, .06, 0], .006); b.box('#f2ead6', p(0, .06, 0), c(.09, .024, .062), [0, -.05, 0], .006); b.box('#e6dcc4', p(0, .084, 0), c(.085, .024, .058), [0, .04, 0], .006); },
    acacia: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#9a6a38', p(-.03, .01, 0), c(.22, .02, .04), [0, .08, 0], .01); b.box('#8a5c30', p(.025, .01, .012), c(.22, .02, .04), [0, -.06, 0], .01); b.box('#a87440', p(0, .03, 0), c(.2, .02, .04), [0, .04, 0], .01); b.box('#8a5c30', p(0, .1, -.05), c(.02, .2, .04), [0, 0, .3], .01); },
    oil: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.add(G.cyl6, '#a8643a', p(-.035, 0, 0), c(.035, .07, .035), [0, 0, 0], .01); b.add(G.cyl6, '#98582e', p(-.035, .07, 0), c(.02, .03, .02), [0, 0, 0], .008); b.add(G.cyl6, '#a8643a', p(.04, 0, .012), c(.03, .06, .03), [0, 0, 0], .01); b.add(G.cyl6, '#98582e', p(.04, .06, .012), c(.017, .026, .017), [0, 0, 0], .008); b.add(G.cyl6, '#3a2a1c', p(.04, .086, .012), c(.02, .008, .02), [0, 0, 0], .004); },
    spice: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; [[-.045, 0, '#b8601e'], [.045, .01, '#c8a028'], [0, .05, '#8a2a1a']].forEach(([x, z, col]) => { b.add(G.cyl6, '#6a4a32', p(x, 0, z), c(.03, .02, .03), [0, 0, 0], .006); b.add(G.ico0, col, p(x, .02, z), c(.026, .014, .026), [0, 0, 0], .008); }); },
    stones: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#d8cba8', p(0, .004, 0), c(.1, .008, .08), [0, .1, 0], .004); [['#c8203a', -.03, .01], ['#2a58d0', 0, -.015], ['#2aa860', .03, .015], ['#8a3ac8', .012, .03], ['#e8f0ff', -.012, -.03]].forEach(([col, x, z]) => b.add(G.oct, col, p(x, .022, z), c(.016, .016, .016), [0, x * 30, 0], 0)); },
  };
  // the people bring them one after another: kind, the time it is put down (the narration words: gold 8.2, silver 8.7, bronze 9.3, yarns 10.0, linen 11.3, acacia 11.6, oil 12.7, spices 13.4, stones 14.2), where it lies on the pile
  const GIFTS = [['gold', 8.35, -.10, -.06, 0], ['silver', 8.85, .02, -.10, 0], ['bronze', 9.45, .12, -.04, 0], ['yarn', 10.15, -.17, .06, 0], ['linen', 11.2, .17, .07, 0], ['acacia', 11.95, -.02, .05, 0],
    ['oil', 12.95, -.08, .16, 0], ['spice', 13.7, .07, .15, 0], ['stones', 14.6, 0, .04, .05], ['gold', 15.2, -.10, -.06, .06], ['yarn', 15.9, .17, .07, .1], ['linen', 16.6, .02, -.10, .06]];
  const GPY = hC(GP[0], GP[1]);
  const GPILE = GIFTS.map(([k, t, dx, dz, dy], i) => { const m = mkM(7500 + i, b => GIFT[k](b, 1, 0)); m.userData = { t, dx, dz, dy, ry: .5 * Math.sin(i * 2.3) }; return m; });
  const GHELD = GIFTS.map(([k], i) => mkM(7520 + i, b => GIFT[k](b, .8, -.045), false));
  // ---------------- the place of the sanctuary (25:8): stakes and a cord, then a floor of pale stone
  const STK2 = []; { const nx = 5, nz = 4, pts = []; for (let i = 0; i < nx; i++) pts.push([-SAW + 2 * SAW * i / nx, -SAD]); for (let i = 0; i < nz; i++) pts.push([SAW, -SAD + 2 * SAD * i / nz]);
    for (let i = 0; i < nx; i++) pts.push([SAW - 2 * SAW * i / nx, SAD]); for (let i = 0; i < nz; i++) pts.push([-SAW, SAD - 2 * SAD * i / nz]);
    pts.forEach(([dx, dz], i) => { const x = SAN[0] + dx, z = SAN[1] + dz, m = mkM(7600 + i, b => { b.box('#8a6a44', [0, .07, 0], [.03, .14, .03], [0, i, 0], .01); b.add(G.ico0, '#6a4a2c', [0, .15, 0], [.026, .02, .026], [0, i, 0], .01); }); m.position.set(x, hC(x, z) - .01, z); STK2.push({ m, t: 0 }); }); STK2.forEach((o, i) => { o.t = 16.55 + 2.2 * i / STK2.length; }); }
  const CORD = []; { const c0 = [[-SAW, -SAD], [SAW, -SAD], [SAW, SAD], [-SAW, SAD], [-SAW, -SAD]];
    for (let q = 0; q < 4; q++) { const [x0, z0] = c0[q], [x1, z1] = c0[q + 1], L = Math.hypot(x1 - x0, z1 - z0), m = mkM(7650 + q, b => b.box('#efe6d0', [0, 0, 0], [L, .008, .008], [0, 0, 0], .002), false);
      m.userData = { x0: SAN[0] + x0, z0: SAN[1] + z0, x1: SAN[0] + x1, z1: SAN[1] + z1, L, a: Math.atan2(-(z1 - z0), x1 - x0) }; CORD.push(m); } }
  const floorM = mkM(7670, b => { for (let ix = 0; ix < 6; ix++) for (let iz = 0; iz < 5; iz++) b.box(['#b4a584', '#ab9c7c', '#bcad8c'][(ix * 3 + iz * 2) % 3], [(ix - 2.5) * (2 * SAW / 6), -.03, (iz - 2) * (2 * SAD / 5)], [2 * SAW / 6 - .012, .06, 2 * SAD / 5 - .012], [0, 0, 0], .01); }, false);
  floorM.position.set(SAN[0], SANY, SAN[1]);
  const floorG = pool(1.25, 0xffc060, 0); floorG.visible = false; floorG.position.set(SAN[0], SANY + .012, SAN[1]); g.add(floorG);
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
  // ---------------- the tent that covers the holy place when the lamps are lit (the chapter says sanctuary; the tent is Exodus 26 and is the series' picture for the reflection: cinematic interpretation)
  const tentW = new THREE.Group(), tentR = new THREE.Group();
  { const bw = mkM(7800, b => { b.box('#4a3a30', [0, .28, -SAD], [2 * SAW + .06, .56, .035], [0, 0, 0], .008); for (const s of [-1, 1]) b.box('#4e3e34', [s * SAW, .27, 0], [.035, .54, 2 * SAD], [0, 0, 0], .008); for (const s of [-1, 1]) b.box('#5a4838', [s * SAW, .29, SAD], [.05, .58, .05], [0, 0, 0], .006); }); g.remove(bw); bw.visible = true; tentW.add(bw);
    const rf = mkM(7801, b => { for (const s of [-1, 1]) b.box('#5a4638', [s * .45, .1, 0], [.98, .03, 2 * SAD + .14], [0, 0, -s * .2186], .008); b.box('#4a3a30', [0, .2, 0], [.07, .032, 2 * SAD + .14], [0, 0, 0], .008); }); g.remove(rf); rf.visible = true; tentR.add(rf);
    tentW.visible = tentR.visible = false; g.add(tentW, tentR); }
  const exo25 = t => {
    hold(MO, 1, stMo, [.04, 1, 0], true);
    // the gifts: carried in by the people (the acts), then put down on the pile
    GIFTS.forEach(([k, td], i) => { const o = GPILE[i], u = (t - td) / .3, ok = u > 0; o.visible = ok; if (ok) { const e = Math.min(1, u); o.position.set(GP[0] + o.userData.dx, GPY + o.userData.dy + .12 * (1 - e) * (1 - e), GP[1] + o.userData.dz); o.rotation.y = o.userData.ry; }
      hold(CROWD[CARR[i]], 1, GHELD[i], [0, 1, 0], t > CT0[i] && t < td + .02); });
    // the place of the sanctuary: the stakes go up one after another, the cord is drawn, the floor of pale stone is laid and a warm light rests on it (25:8)
    STK2.forEach(o => { const u = smooth(o.t, o.t + .35, t); o.m.visible = u > .01; o.m.scale.set(1, Math.max(.001, u), 1); });
    CORD.forEach((m, q) => { const d = m.userData, u = smooth(18.4 + .35 * q, 18.9 + .35 * q, t); m.visible = u > .01; const L = d.L * Math.max(.001, u); m.scale.set(Math.max(.001, u), 1, 1);
      const cx = d.x0 + (d.x1 - d.x0) * .5 * u, cz = d.z0 + (d.z1 - d.z0) * .5 * u; m.position.set(cx, Math.max(hC(d.x0, d.z0), hC(d.x1, d.z1)) + .11, cz); m.rotation.set(0, d.a, 0); });
    { const u = smooth(19.5, 20.6, t); floorM.visible = u > .01; floorM.scale.set(1, Math.max(.001, u), 1); const k = ON(t, 19.6, 20.8, 62.0, 64.0); floorG.visible = k > .01; floorG.material.opacity = (.17 + .05 * Math.sin(t * 1.3)) * k; }
    // the ark: wood first, then the gold outside, then the gold inside, the molding, the rings and the poles
    { const set = (m, u) => { m.visible = u > .01; m.scale.set(1, Math.max(.001, u), 1); m.position.set(AK[0], SANY, AK[1]); };
      set(arkWood, smooth(22.7, 24.2, t)); set(arkOut, smooth(24.85, 25.75, t)); set(arkIn, smooth(25.7, 26.5, t)); const um = smooth(26.1, 26.6, t); arkMold.visible = um > .01; arkMold.scale.set(1, Math.max(.001, um), 1); arkMold.position.set(AK[0], SANY, AK[1]);
      ringM.forEach((m, i) => { const u = smooth(26.85 + .1 * i, 27.2 + .1 * i, t); m.visible = u > .01; m.scale.setScalar(Math.max(.001, u)); m.position.set(AK[0] + m.userData.x, SANY + .06, AK[1] + m.userData.z); });
      poleM.forEach((m, i) => { const u = smooth(27.5 + .15 * i, 28.4 + .15 * i, t); m.visible = u > .01; m.position.set(AK[0] + (1 - u) * .65 * (i ? -1 : 1), SANY + .06, AK[1] + m.userData.z); }); }
    // the covenant goes inside (25:16): two tablets of stone lowered into the ark
    tabM.forEach((m, i) => { const u = smooth(29.3 + .15 * i, 30.5 + .15 * i, t), vis = t > 29.2; m.visible = vis; m.position.set(AK[0] + (i ? .05 : -.05), SANY + .026 + .05 + .5 * (1 - u) * (1 - u), AK[1]); m.rotation.y = 0; });
    { const k = ON(t, 29.4, 30.0, 30.9, 31.8); tabG.visible = k > .01; tabG.material.opacity = .5 * k; tabG.position.set(AK[0], SANY + .2, AK[1]); }
    // the cover of pure gold (25:17): lowered onto the ark, with a gleam
    { const u = smooth(32.35, 33.55, t); coverM.visible = u > .01; coverM.position.set(AK[0], SANY + AH + .0 + .55 * (1 - u) * (1 - u), AK[1]); const k = ON(t, 33.3, 33.7, 33.9, 34.5); glintC.visible = k > .01; glintC.material.opacity = .8 * k; glintC.position.set(AK[0], SANY + AH + .04, AK[1]); }
    // the two cherubim (25:18-20): they rise at the ends of the cover and their wings open over it
    CHER.forEach((o, i) => { const u = smooth(34.1 + .5 * i, 34.9 + .5 * i, t), wo = smooth(35.7 + .2 * i, 37.5 + .2 * i, t); o.grp.visible = u > .01; o.grp.scale.setScalar(Math.max(.001, u)); o.grp.position.set(AK[0] + o.s * .16, SANY + AH + .02, AK[1]);
      o.wings.forEach(({ w, fs, z }) => { w.rotation.x = z * .42 * wo; fs.forEach((f, j) => { f.rotation.z = -(CHF[j] * .93 * wo + .04 + .02 * j * (1 - wo)); f.rotation.x = 0; }); w.position.y = .13 + .003 * Math.sin(t * 1.7 + i); }); });
    // the light above the cover (25:22): it comes while the LORD says I will meet you and grows while he says I will speak to you
    { const k = ON(t, 39.5, 40.6, 62.0, 64.0), k2 = smooth(41.8, 43.6, t), fl = .94 + .06 * Math.sin(t * 2.3);
      preS.visible = k > .01; preS.position.set(AK[0], SANY + AH + .03, AK[1]); preS.material.opacity = (.14 + .16 * k2) * k * fl;
      preG.visible = k > .01; preG.material.opacity = (.08 + .12 * k2) * k * fl; preG2.visible = k > .01; preG2.material.opacity = (.16 + .2 * k2) * k * fl; preG.position.set(AK[0], SANY + .75, AK[1]); preG2.position.set(AK[0], SANY + AH + .12, AK[1]); }
    // the table: acacia, then the gold, then the bread, one round loaf after another
    { const u = smooth(45.8, 47.0, t); tblWood.visible = u > .01; tblWood.scale.set(1, Math.max(.001, u), 1); tblWood.position.set(TB[0], SANY, TB[1]);
      const ug = smooth(47.2, 48.0, t); tblGold.visible = ug > .01; tblGold.position.set(TB[0], SANY, TB[1]); tblGold.scale.set(1 + .06 * (1 - ug), 1, 1 + .06 * (1 - ug)); }
    LOAF.forEach(m => { const d = m.userData, u = (t - d.t) / .28; m.visible = u > 0; const e = Math.min(1, u); m.position.set(TB[0] + d.x, SANY + TBH + .02 + d.y + .14 * (1 - e) * (1 - e), TB[1] + d.z); });
    // the lampstand: the stem, then the six branches, then the seven lamps
    { const u = smooth(52.5, 53.7, t); lsStem.visible = u > .01; lsStem.scale.set(1, Math.max(.001, u), 1); lsStem.position.set(LS[0], SANY, LS[1]);
      LBR.forEach((m, i) => { const ub = smooth(54.35 + .4 * i, 54.95 + .4 * i, t); m.visible = ub > .01; m.scale.set(Math.max(.001, ub), 1, 1); m.position.set(LS[0], SANY, LS[1]); }); }
    { let lit = 0; FLM.forEach((o, i) => { const k = smooth(o.t, o.t + .25, t), fl = .86 + .08 * Math.sin(t * 11 + i * 2.1) + .06 * Math.sin(t * 19 + i); lit += k;
      o.m.visible = k > .01; o.m.position.set(LS[0] + o.x, SANY + o.y + .012, LS[1]); o.m.scale.set(k, k * fl, k); o.gl.visible = k > .01; o.gl.position.set(LS[0] + o.x, SANY + o.y + .045, LS[1]); o.gl.material.opacity = .85 * k * fl; });
      lampL.intensity = (.2 + .35 * lit) * (.92 + .08 * Math.sin(t * 13.3)); }
    // the tent: the walls rise and the roof settles on them (52.3-53.9)
    { const u = smooth(52.3, 53.9, t); tentW.visible = u > .01; tentW.scale.set(1, Math.max(.001, u), 1); tentW.position.set(SAN[0], SANY, SAN[1]); tentR.visible = u > .5; tentR.scale.set(1, Math.max(.001, u), 1); tentR.position.set(SAN[0], SANY + .56 * u, SAN[1]); }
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
    { const VOX = [[0.3, 7.0], [16.5, 21.4], [22.5, 31.0], [32.1, 38.2], [39.6, 44.2], [45.5, 51.1], [52.3, 60.3]]; let k = 0; for (const [a, b] of VOX) k = Math.max(k, ON(t, a - .15, a + .3, b - .25, b + .5));
      voiceG.position.set(SINP[0], sumY + 1.5, SINP[1] + .25); voiceG.material.opacity = .34 * k * (.92 + .08 * Math.sin(t * 8.3)); voiceG.visible = k > .01; }
    // the lamps of the camp are lit for the sabbath and burn on
    { const kl = smooth(55.0, 57.5, t); LAN.forEach((o, q) => { const fl = .9 + .08 * Math.sin(t * 11 + q) + .04 * Math.sin(t * 19 + q * 2); o.sp.visible = kl > .01; o.sp.material.opacity = .85 * kl * fl; }); }
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = [[0.0, 7.2, 3.0, 8.5, 1.0], [2.2, 6.2, 1.5, 7.3, 1.7], [4.4, 5.4, 1.6, 7.8, 1.7], [8.0, 6.5, 1.0, 7.0, 1.7], [10.8, 6.5, 1.0, 7.0, 1.7], [14.0, 6.5, 1.0, 7.0, 1.7], [16.3, 7.7, 1.2, 6.6, 1.7], [19.2, 7.6, 1.8, 7.4, 1.6], [22.4, 8.0, 1.0, 5.9, 1.8], [24.8, 8.0, 1.0, 5.9, 1.8], [28.8, 8.0, 1.2, 5.3, 1.8], [32.0, 8.0, 1.0, 5.9, 1.8], [34.0, 8.0, 0.9, 5.7, 1.8], [38.4, 7.6, 1.2, 6.6, 1.7], [42.0, 7.6, 1.2, 6.6, 1.7], [45.4, 8.6, 1.0, 6.0, 1.8], [48.6, 8.6, 0.9, 5.9, 1.8], [52.2, 7.4, 0.9, 5.9, 1.3], [55.6, 7.4, 0.8, 5.8, 1.0], [58.2, 7.6, 2.2, 7.4, 1.3]];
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
    exo25(t);
  };
  const exoDust = t => { const k = ON(t, 3.2, 4.4, 15.5, 17.0), k2 = ON(t, 0.0, 1.0, 62.0, 64.0);
    dust.update(t, .2 * k2, [7.0, .3, 6.4]); dustR.update(t, .3 * k, [6.0, .15, 6.6]); };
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

  // ================================ the acts (Exodus 25)
  const toP = (a, b) => faceTo(a, b);
  const aUp = k => k > .001 ? { a0x: -2.7 * k, a1x: -2.7 * k, a0z: -.28 * k, a1z: .28 * k } : {};          // both arms raised
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length;
  const CARR = [17, 5, 18, 9, 19, 6, 20, 10, 21, 7, 22, 11];                  // the twelve people who bring the gifts, one gift each (index into CROWD)
  const CT0 = [];                                                           // when each carrier first appears (set below)
  const STAND = CROWD.map((f, i) => i).filter(i => !CARR.includes(i));      // the other nineteen stand round the pile and watch
  const slotG = (r, a) => [GP[0] + r * 1.15 * Math.cos(a * Math.PI / 180), GP[1] + r * .8 * Math.sin(a * Math.PI / 180)];
  const STAND_P = []; [[1.95, 10], [2.45, 9]].forEach(([r, n], q) => { for (let j = 0; j < n; j++) { let p = slotG(r, 62 + 114 * j / (n - 1) + (q ? 6 : 0));
    for (let it = 0; it < 8; it++) for (const [tx, tz] of CTE) { const d = Math.hypot(p[0] - tx, p[1] - tz); if (d < .8) { const k = (.8 - d) / Math.max(d, .01); p = [p[0] + (p[0] - tx) * k, p[1] + (p[1] - tz) * k]; } }
    STAND_P.push(p); } });
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const T_HOME = 52.0;                                                      // while the lampstand is made (a close shot) the people go back to their tents
  // ---- the people who watch: they face the pile and Moses, then the place of the sanctuary
  STAND.forEach((ci, j) => { const f = CROWD[ci], rt = route(0, STAND_P[j]).wait(T_HOME).go(1000, HOME[ci]), r7 = ci % 7;
    const fc = (tt, p) => p.mv ? null : tt < 19.0 ? toP([p.x, p.z], GP) + .05 * Math.sin(tt * .7 + ci) : tt < T_HOME ? toP([p.x, p.z], SAN) + .05 * Math.sin(tt * .7 + ci) : toP([p.x, p.z], CAMP) + .05 * Math.sin(tt * .7 + ci);
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + ci) }, (ci % 3 === 0) ? aF(.3 * ON(tt, 2.4 + .1 * r7, 3.2, 8.0, 9.0)) : {}, (ci % 3 === 1) ? aF(.3 * ON(tt, 19.5 + .1 * r7, 20.5, 31.0, 32.0)) : {}, (ci % 2 && tt > T_HOME) ? aF(.35 * ON(tt, 58.5, 59.3, 64.0, 65.0)) : {});
    act(f, rt.keys, { show: W_(0, 64.5), sp: KID.includes(f) ? 13.5 : 11, ph: ci * 1.7, face: fc, ex: exf }); });
  // ---- 25:2-7 the people bring the gifts: they walk in from the camp, put each down on the pile (the time is the word of the narration), and go back to their tents
  GIFTS.forEach(([kind, td], i) => { const ci = CARR[i], f = CROWD[ci], a = (36 + 108 * i / 11) * Math.PI / 180, DS = [GP[0] + .62 * Math.cos(a), GP[1] + .52 * Math.sin(a)];
    const ux = CAMP[0] - DS[0], uz = CAMP[1] - DS[1], ul = Math.hypot(ux, uz), vx = ux / ul, vz = uz / ul, lat = .18 * ((i % 3) - 1), at = (d) => [DS[0] + vx * d - vz * lat, DS[1] + vz * d + vx * lat];
    const v = .9, direct = i < 9; let rt;
    if (direct) { const tarr = td - .25, ts = tarr - 2.6 / v; CT0[i] = ts - .01; rt = route(ts, at(2.6)).go(v, DS); }
    else { const ts = 4.6 + .45 * (i - 9), qd = 1.5 + .35 * (i - 9); CT0[i] = ts - .01; rt = route(ts, at(2.8)).go(v, at(qd)).wait(td - qd / v - .15).go(v, DS); }
    rt.wait(td + .9).go(v, HOME[ci]);
    const ts0 = CT0[i];
    act(f, rt.keys, { show: W_(CT0[i], 64.5), sp: KID.includes(f) ? 13.5 : 10, ph: ci * 1.7, face: (tt, p) => p.mv ? null : tt < td + .9 ? toP([p.x, p.z], GP) : toP([p.x, p.z], CAMP),
      ex: tt => mixA({ lx: .02 }, aF(.55 * ON(tt, ts0, ts0 + .3, td - .22, td - .1)), aD(.8 * ON(tt, td - .18, td - .02, td + .35, td + .6))) }); });
  // ---- 25:1-2 Moses stands at the foot of the mountain and speaks to the people; then he looks toward the place where the sanctuary will stand (25:8) and goes to its entrance
  const ENT = [8.0, 5.95];
  const MOR = route(0, MP).wait(19.2).go(.8, ENT);
  act(MO, MOR.keys, { show: t => t < 22.4 || (t >= 38.2 && t < 45.6) || (t >= 57.9 && t < 64.5), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 16.3) return toP([p.x, p.z], [6.2, 8.6]); if (tt < 19.2) return toP([p.x, p.z], SAN); return toP([p.x, p.z], AK); },
    y: tt => -.12 * ON(tt, 39.4, 39.9, 44.4, 45.0),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 0.6, 1.0, 2.0, 2.3)), aO(.8 * ON(tt, 2.5, 2.9, 4.0, 4.4)), aF(.3 * ON(tt, 5.0, 5.4, 7.8, 8.2)), aOne(.9 * ON(tt, 16.7, 17.1, 18.8, 19.15)), aF(.3 * ON(tt, 21.8, 22.1, 22.3, 22.4)),
      aO(.6 * ON(tt, 39.8, 40.3, 41.4, 41.9)), aF(.5 * ON(tt, 42.3, 42.8, 44.8, 45.4)), aF(.4 * ON(tt, 58.5, 59.0, 64.0, 65.0))) });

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
    // ---- the donkeys
    dnk.forEach(d => { d.group.visible = false; });
    DKR.forEach(w => { if (!w.show(t)) return; const d = w.d, p = kp(t, w.keys); d.group.visible = true; d.group.position.set(p.x, gAt(p.x, p.z) - .02, p.z); d.group.rotation.y = (w.face != null ? w.face : hdgAt(w.keys, t)) - Math.PI / 2; walkLegs(d.legs, t + w.keys.length, 7, p.mv ? .4 : 0); });
    // ---- the props of Genesis 45
    ropeG.visible = false; giftsA.visible = silverA1.visible = silverA2.visible = giftsB.visible = basin.visible = tableG.visible = false; silverIn.visible = false; silverSp.visible = false; sackCourt.visible = false; glint.visible = false;
    // ---- Exodus 25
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
  const light = [Dk(0.0, ...DAWN), Dk(2.1, ...DAWN), Dk(2.2, ...MORN), Dk(16.2, ...MORN), Dk(16.3, ...GOLD), Dk(33.9, ...GOLD), Dk(34.0, ...GOLDS), Dk(52.1, ...GOLDS), Dk(52.2, ...DUSK), Dk(62.8, ...DUSK), Dk(90, ...DUSK)];
  const bg = [[0.0, ['#5a68a8', '#f2b890']], [2.1, ['#5a68a8', '#f2b890']], [2.2, ['#6a8cc8', '#f8d098']], [16.2, ['#6a8cc8', '#f8d098']], [16.3, ['#6a90cc', '#fadca0']], [33.9, ['#6a90cc', '#fadca0']], [34.0, ['#6a82bc', '#f6c088']], [52.1, ['#6a82bc', '#f6c088']], [52.2, ['#2e3a68', '#d88a60']], [62.8, ['#2e3a68', '#d88a60']], [90, ['#2e3a68', '#d88a60']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
  // the leftovers of an earlier stage (a house with a courtyard, palms, the great oak, trees) lie in the far west of the island: not in this episode
  for (let k = occ.length - 1; k >= 0; k--) { if (occ[k].m.position.x < -1.0) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  { const bb = new THREE.Box3(); g.updateMatrixWorld(true);
    [ca, g].forEach(par => par.children.forEach(c => { if (c === ca) return; bb.setFromObject(c); if (isFinite(bb.max.x) && bb.max.x < -1.0 && bb.max.x - bb.min.x < 6) c.visible = false; })); }
  return { group: g, update, light, bg, far, pl: [...torchL, gateL, homeL, laneL, ...hallL, fireL], state };
}
