// The Living Word Films, Episode 107 - Leviticus 17. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world107.js';
import { makeReflect, RT } from './reflect107.js';
import { makeEnding, endingReady, drawEnding } from './end107.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs107.js';
import { lam } from './kit.js';
const FPS = 30, BPM = 72, DURATION = 90;
Object.assign(window, { W, H, FPS, BPM, DURATION }); window.__ready = false; window.__cam = () => camera; window.__scene = () => scene;
const q = new URLSearchParams(location.search);

// ---------- canvases
const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H; canvas.id = 'c';
canvas.style.cssText = 'display:block;position:absolute;inset:0;margin:auto;' + (q.has('render') ? `width:${W}px;height:${H}px` : `width:min(100vw,calc(100vh*${W / H}));height:auto`);
document.body.appendChild(canvas); const ctx = canvas.getContext('2d');
const mk2d = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return [c, c.getContext('2d')]; };
const [cvA, cxA] = mk2d(), [cvB, cxB] = mk2d();
const glc = document.createElement('canvas'); glc.width = W; glc.height = H;
const renderer = new THREE.WebGLRenderer({ canvas: glc, antialias: true, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.setClearColor(0x000000, 0); renderer.localClippingEnabled = true;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(24, W / H, .5, 400);

// ---------- lights
const hemi = new THREE.HemisphereLight(0xffffff, 0x333333, 1), sunL = new THREE.DirectionalLight(0xffffff, 3), fill = new THREE.DirectionalLight(0xffffff, 0);
sunL.castShadow = true; sunL.shadow.mapSize.set(2048, 2048); Object.assign(sunL.shadow.camera, { left: -11.5, right: 11.5, top: 11.5, bottom: -11.5, near: 1, far: 140 }); sunL.shadow.bias = -.0006; sunL.shadow.normalBias = .03; sunL.shadow.radius = 3;
scene.add(hemi, sunL, sunL.target, fill);
const D2R = Math.PI / 180;

// ---------- worlds
const land = makeCountry(), refl = makeReflect(), ending = makeEnding();
scene.add(land.group);
[...land.pl, ...refl.pl].forEach(l => scene.add(l));
const ALL = [land.group];
const endG = new THREE.Group(), endCubes = makeCubeField({ n: 150, rmin: 3, rmax: 20, yspan: 12, smax: 1.0, seed: 44 }), endMotes = makeMotes({ n: 190, area: [14, 10, 10], size: .06, v: .38, seed: 51, color: 0xffd47a });
endG.add(endCubes.mesh, endMotes.mesh);
refl.group.visible = false; scene.add(refl.group); ALL.push(refl.group);
endG.visible = false; scene.add(endG); ALL.push(endG);

// ---------- camera helpers
function camAt(keys, lt) {
  let i = 1; while (i < keys.length - 1 && lt > keys[i].t) i++;
  const a = keys[Math.max(0, i - 1)], b = keys[i], k = ease.inOutSine(seg(lt, a.t, b.t)), L = (u, v) => lerp(u, v, k);
  return { T: a.T.map((v, j) => L(v, b.T[j])), az: L(a.az, b.az), el: L(a.el, b.el), w: L(a.w, b.w), fov: L(a.fov, b.fov), dy: L(a.dy ?? 0, b.dy ?? 0), dx: L(a.dx ?? 0, b.dx ?? 0) };
}
// continuous-velocity camera: cubic Hermite through the keys (a key with stop:true comes to rest)
function camSmooth(keys, lt) {
  let i = 1; while (i < keys.length - 1 && lt > keys[i].t) i++;
  const a = keys[i - 1], b = keys[i], h = Math.max(1e-6, b.t - a.t), u = clamp((lt - a.t) / h), p = keys[i - 2], n = keys[i + 1];
  const u2 = u * u, u3 = u2 * u, h00 = 2 * u3 - 3 * u2 + 1, h10 = u3 - 2 * u2 + u, h01 = -2 * u3 + 3 * u2, h11 = u3 - u2;
  const f = (get) => { const y0 = get(a), y1 = get(b); const m0 = a.stop ? 0 : (p ? (y1 - get(p)) / (b.t - p.t) : (y1 - y0) / h), m1 = b.stop ? 0 : (n ? (get(n) - y0) / (n.t - a.t) : (y1 - y0) / h); return h00 * y0 + h10 * h * m0 + h01 * y1 + h11 * h * m1; };
  return { T: [0, 1, 2].map(j => f(k => k.T[j])), az: f(k => k.az), el: f(k => k.el), w: f(k => k.w), fov: f(k => k.fov), dy: f(k => k.dy ?? 0), dx: f(k => k.dx ?? 0) };
}
let CURT = 0;
const SHAKE = t => [0, 0];   // the rite is described calmly: no camera shake
function setCamera(keys, lt, smoothCam, nearO) {
  const c = smoothCam ? camSmooth(keys, lt) : camAt(keys, lt); camera.fov = c.fov; const D = c.w / (2 * Math.tan(c.fov * D2R / 2) * (W / H));
  const az = c.az * D2R, el = c.el * D2R; camera.position.set(c.T[0] + D * Math.sin(az) * Math.cos(el), c.T[1] + D * Math.sin(el), c.T[2] + D * Math.cos(az) * Math.cos(el));
  camera.near = nearO || Math.max(.3, D * .08); camera.far = D * 2.6 + 260; camera.userData.T = c.T; camera.userData.W = c.w; camera.lookAt(c.T[0], c.T[1], c.T[2]); { const sk = SHAKE(CURT); camera.setViewOffset(W, H, c.dx + sk[0], -c.dy + sk[1], W, H); } camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); c.D = D; c.az = c.az; return c;
}
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const proj = (v) => { const p = (v.isVector3 ? v : V3(...v)).clone().project(camera); return [(p.x * .5 + .5) * W, (-p.y * .5 + .5) * H]; };
const projv = (x, y, z) => { const p = V3(x, y, z).project(camera); return [(p.x * .5 + .5) * W, (-p.y * .5 + .5) * H, p.z < 1 && p.z > -1]; };
function lightAt(keys, lt) {
  let i = 1; while (i < keys.length - 1 && lt > keys[i][0]) i++; const [ta, a] = keys[Math.max(0, i - 1)], [tb, b] = keys[i], k = ease.inOutSine(seg(lt, ta, tb)), o = {};
  for (const key of Object.keys(a)) o[key] = Array.isArray(a[key]) ? a[key].map((v, j) => lerp(v, b[key][j], k)) : lerp(a[key], b[key], k); return o;
}
const hx = rgbOf;
function bgAt(keys, lt) { let i = 1; while (i < keys.length - 1 && lt > keys[i][0]) i++; const [ta, a] = keys[Math.max(0, i - 1)], [tb, b] = keys[i], k = ease.inOutSine(seg(lt, ta, tb)); return { a: mx(hx(a[0]), hx(b[0]), k), b: mx(hx(a[1]), hx(b[1]), k) }; }

const DY = 330, FOV = 26;
const K = (t0, t, T, az, el, w, o = {}) => ({ t: t - t0, t0, T, az, el, w, fov: FOV, dy: DY, ...o });
// EK: camera with its eye fixed at E, yaw az, pitch (degrees, up positive), distance D to the look-at point (the target is derived)
const TWF = Math.tan(FOV * D2R / 2) * 2 * (W / H);
const EK = (t0, t, E, az, pitch, D, o = {}) => { const e = -pitch * D2R, a = az * D2R; return K(t0, t, [E[0] - D * Math.sin(a) * Math.cos(e), E[1] - D * Math.sin(e), E[2] - D * Math.cos(a) * Math.cos(e)], az, -pitch, D * TWF, o); };
const { gAt, CITY, JD, OAK, JC, SEIR, HOR, CAMPC, PATH } = stage;
const P3 = (x, z, dy = .5) => [x, gAt(x, z) + dy, z]; window.__gAt = gAt;

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 6.4, b1 14.6, b2 22.1, c1 30.1, c2 36.7, d1 44.2, d2 52.7, h1 62.0, h2 67.4, h3 73.6, h4 81.3, i 85.4
// phases of the world: 0-4.9 the LORD tells Moses to speak to Aaron, his sons and all Israel (17:1-2) | 4.9-14.5 anyone who slaughters an ox, a lamb or a goat must first bring it to the entrance of the tent of meeting as an offering (17:3-5) | 14.5-22.2 the priest splashes the blood on the altar and burns the fat as a pleasing aroma to the LORD (17:6) | 22.2-30.0 they must no longer sacrifice to the goat demons: a lasting law for all generations (17:7) | 30.0-36.6 anyone, Israelite or foreigner, who eats blood is cut off from his people (17:10) | 36.6-44.4 the life of the flesh is in the blood, given on the altar to make atonement for your lives (17:11) | 44.4-62.9 a hunter must pour out the blood of what he catches and cover it with earth; the life of every creature is its blood (17:13-14)
const S1 = [K(0.0, 0.0, P3(4.0, 9.9, 0.5), 0, 24, 3.2, { dy: 100 }), K(0.0, 1.85, P3(4.0, 9.6, 0.6), 0, 18, 2.5, { dy: 100 })];
const S2 = [K(1.75, 1.75, P3(4.0, 10.9, 0.3), 30, 12, 1.8, { dy: 130 }), K(1.75, 3.2, P3(4.0, 10.9, 0.3), 26, 12, 1.5, { dy: 130 })];
const S3 = [K(3.1, 3.1, P3(5.5, 10.9, 0.3), 14, 8, 1.4, { dy: 140 }), K(3.1, 4.1, P3(5.4, 10.9, 0.3), 8, 8, 1.15, { dy: 140 })];
const S4 = [K(4.0, 4.0, P3(3.6, 11.0, 0.5), -60, 14, 3.0, { dy: 110 }), K(4.0, 6.45, P3(4.2, 11.0, 0.5), -52, 18, 3.8, { dy: 110 })];
const S5 = [K(6.35, 6.35, P3(0.9, 11.2, 0.22), 40, 6, 1.5, { dy: 140 }), K(6.35, 8.4, P3(1.6, 11.0, 0.22), 34, 6, 1.2, { dy: 140 })];
const S6 = [K(8.3, 8.3, P3(2.4, 11.6, 0.2), -35, 6, 1.0, { dy: 150 }), K(8.3, 9.6, P3(2.5, 11.5, 0.2), -28, 6, 0.85, { dy: 150 })];
const S7 = [K(9.5, 9.5, P3(5.9, 11.7, 0.22), 30, 6, 1.0, { dy: 150 }), K(9.5, 10.6, P3(5.8, 11.6, 0.22), 22, 6, 0.85, { dy: 150 })];
const S8 = [K(10.5, 10.5, P3(2.6, 11.0, 0.3), 74, 8, 2.0, { dy: 130 }), K(10.5, 12.9, P3(3.3, 10.85, 0.3), 66, 8, 1.7, { dy: 130 })];
const S9 = [K(12.8, 12.8, P3(4.0, 10.6, 0.3), -62, 8, 2.4, { dy: 130 }), K(12.8, 14.6, P3(4.0, 10.6, 0.3), -52, 8, 2.0, { dy: 130 })];
const S10 = [K(14.5, 14.5, P3(4.0, 10.2, 0.25), -62, 6, 0.95, { dy: 210 }), K(14.5, 16.6, P3(4.0, 10.2, 0.25), -42, 6, 0.8, { dy: 210 })];
const S11 = [K(16.5, 16.5, P3(4.0, 10.15, 0.22), -32, 8, 0.5, { dy: 230 }), K(16.5, 17.5, P3(4.0, 10.15, 0.22), -22, 8, 0.42, { dy: 230 })];
const S12 = [K(17.4, 17.4, P3(3.62, 10.3, 0.35), 30, 6, 0.7, { dy: 220 }), K(17.4, 19.0, P3(3.62, 10.3, 0.35), 20, 6, 0.55, { dy: 220 })];
const S13 = [K(18.9, 18.9, P3(4.0, 10.15, 0.4), 0, 8, 0.9, { dy: 110 }), K(18.9, 22.3, P3(4.0, 9.6, 1.1), 0, 12, 2.4, { dy: 110 })];
const S14 = [K(22.2, 22.2, P3(0.0, 11.4, 0.25), 52, 10, 1.5, { dy: 130 }), K(22.2, 24.2, P3(-1.0, 11.3, 0.25), 46, 8, 1.3, { dy: 130 })];
const S15 = [K(24.1, 24.1, P3(-1.9, 11.3, 0.3), 40, 12, 1.0, { dy: 170 }), K(24.1, 25.7, P3(-1.9, 11.3, 0.33), 30, 10, 0.8, { dy: 170 })];
const S16 = [K(25.6, 25.6, P3(4.0, 10.1, 0.3), 0, 8, 1.9, { dy: 130 }), K(25.6, 27.6, P3(4.0, 10.0, 0.35), 0, 10, 1.6, { dy: 130 })];
const S17 = [K(27.5, 27.5, P3(5.3, 11.5, 0.3), -40, 8, 1.4, { dy: 130 }), K(27.5, 30.1, P3(5.3, 11.3, 0.3), -34, 8, 1.7, { dy: 130 })];
const S18 = [K(30.0, 30.0, P3(5.6, 11.8, 0.35), -30, 6, 0.8, { dy: 150 }), K(30.0, 31.9, P3(5.6, 11.8, 0.35), -22, 6, 0.7, { dy: 150 })];
const S19 = [K(31.8, 31.8, P3(6.1, 11.8, 0.35), -34, 6, 0.8, { dy: 150 }), K(31.8, 33.0, P3(6.1, 11.8, 0.35), -26, 6, 0.7, { dy: 150 })];
const S20 = [K(32.9, 32.9, P3(9.1, 10.1, 0.22), -55, 8, 1.0, { dy: 160 }), K(32.9, 34.4, P3(9.2, 10.05, 0.22), -45, 8, 0.8, { dy: 160 })];
const S21 = [K(34.3, 34.3, P3(8.5, 10.7, 0.3), -78, 10, 2.4, { dy: 120 }), K(34.3, 36.7, P3(7.0, 10.8, 0.5), -66, 22, 4.6, { dy: 120 })];
const S22 = [K(36.6, 36.6, P3(4.82, 10.45, 0.22), 42, 6, 0.62, { dy: 200 }), K(36.6, 38.5, P3(4.7, 10.45, 0.22), 34, 6, 0.5, { dy: 200 })];
const S23 = [K(38.4, 38.4, P3(4.25, 10.25, 0.25), 48, 6, 0.8, { dy: 210 }), K(38.4, 39.7, P3(4.2, 10.2, 0.25), 38, 6, 0.65, { dy: 210 })];
const S24 = [K(39.6, 39.6, P3(4.3, 10.6, 0.28), -10, 8, 1.2, { dy: 150 }), K(39.6, 41.2, P3(4.3, 10.6, 0.28), 0, 8, 1.0, { dy: 150 })];
const S25 = [K(41.1, 41.1, P3(4.25, 10.25, 0.25), 50, 6, 0.95, { dy: 200 }), K(41.1, 43.1, P3(4.1, 10.2, 0.25), 36, 6, 0.75, { dy: 200 })];
const S26 = [K(43.0, 43.0, P3(5.0, 11.6, 0.35), -50, 10, 1.6, { dy: 120 }), K(43.0, 44.5, P3(5.3, 11.7, 0.35), -44, 14, 1.9, { dy: 120 })];
const S27 = [K(44.4, 44.4, P3(-2.1, 10.6, 0.3), -6, 8, 1.8, { dy: 130 }), K(44.4, 46.7, P3(-2.5, 10.55, 0.3), -8, 8, 1.4, { dy: 130 })];
const S28 = [K(46.6, 46.6, P3(-2.55, 10.5, 0.35), -8, 6, 1.0, { dy: 170 }), K(46.6, 48.0, P3(-2.6, 10.5, 0.35), -14, 6, 0.85, { dy: 170 })];
const S29 = [K(47.9, 47.9, P3(-2.85, 10.45, 0.2), -8, 6, 1.0, { dy: 170 }), K(47.9, 49.7, P3(-2.9, 10.42, 0.2), -12, 8, 0.85, { dy: 170 })];
const S30 = [K(49.6, 49.6, P3(-2.85, 10.4, 0.15), -6, 8, 1.0, { dy: 200 }), K(49.6, 51.5, P3(-2.9, 10.4, 0.12), 0, 12, 0.8, { dy: 200 })];
const S31 = [K(51.4, 51.4, P3(0.7, 11.2, 0.3), -20, 6, 0.75, { dy: 170 }), K(51.4, 53.7, P3(0.7, 11.2, 0.3), -12, 6, 0.62, { dy: 170 })];
const S32 = [K(53.6, 53.6, P3(0.7, 11.2, 0.3), -14, 6, 0.8, { dy: 120 }), K(53.6, 55.5, P3(0.3, 10.5, 1.4), -8, 26, 2.8, { dy: 120 })];
const S33 = [K(55.5, 55.5, P3(4.0, 8.5, 0.6), 0, 12, 2.4, { dy: 100 }), K(55.5, 57.1, P3(4.0, 8.4, 0.7), 0, 14, 1.8, { dy: 100 })];
const S34 = [K(57.0, 57.0, P3(4.0, 11.4, 0.3), -50, 10, 2.2, { dy: 120 }), K(57.0, 59.6, P3(4.0, 11.2, 0.35), -44, 12, 2.6, { dy: 120 })];
const S35 = [K(59.5, 59.5, P3(4.0, 10.5, 0.6), -50, 18, 3.4, { dy: 100 }), K(59.5, 62.9, P3(2.0, 9.8, 1.0), -40, 28, 5.4, { dy: 100 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('camp', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('sons', S3, { xin: 0 }), landShot('israel', S4, { xin: 0 }), landShot('ox', S5, { xin: 0 }), landShot('lamb', S6, { xin: 0 }), landShot('goat', S7, { xin: 0 }), landShot('bring', S8, { xin: 0 }), landShot('offer', S9, { xin: 0 }), landShot('priest', S10, { xin: 0 }), landShot('altar', S11, { xin: 0 }), landShot('fat', S12, { xin: 0 }), landShot('aroma', S13, { xin: 0 }), landShot('nolonger', S14, { xin: 0 }), landShot('demons', S15, { xin: 0 }), landShot('law', S16, { xin: 0 }), landShot('generations', S17, { xin: 0 }), landShot('israelite', S18, { xin: 0 }), landShot('foreigner', S19, { xin: 0 }), landShot('eats', S20, { xin: 0 }), landShot('cutoff', S21, { xin: 0 }), landShot('life', S22, { xin: 0 }), landShot('blood', S23, { xin: 0 }), landShot('given', S24, { xin: 0 }), landShot('atone', S25, { xin: 0 }), landShot('peace', S26, { xin: 0 }), landShot('hunter', S27, { xin: 0 }), landShot('bird', S28, { xin: 0 }), landShot('pour', S29, { xin: 0 }), landShot('cover', S30, { xin: 0 }), landShot('child', S31, { xin: 0 }), landShot('release', S32, { xin: 0 }), landShot('lord', S33, { xin: 0 }), landShot('noblood', S34, { xin: 0 }), landShot('end', S35, { xin: 0 }),
  { id: 'reflect', t0: RT.t0, xin: 1.6, abs: true, follow: true, smoothCam: true, groups: [refl.group], light: refl.light, bg: refl.bg, bloom: [[0, .5]], bb: .5, bc: 3.0, scrim: [[0, .14]], vig: [[0, .5]], grain: .1, cam: refl.cam, water: { light() { } }, fog: null,
    update: (lt, t, cam) => { land.pl.forEach(l => l.intensity = 0); refl.update(lt, t, cam, camera); } },
  { id: 'end', t0: 85.0, xin: 1.0, groups: [endG], update: (lt, t) => { land.pl.forEach(l => l.intensity = 0); refl.pl.forEach(l => l.intensity = 0); endCubes.update(t); endMotes.update(t, 1, [0, -4, 0]); }, light: [[0, LK('#5a6ca8', '#1a1a2a', .55, '#ffcf90', 1.4, [-8, 8, 9], .5, '#7a8cff', [10, 6, -8], [0, 0, 0], 16)]], bg: [[0, ['#050a1e', '#10204a']]], bloom: [[0, .7]], scrim: [[0, .1]], vig: [[0, .5]], grain: .09,
    cam: [{ t: 0, T: [0, 0, 0], az: 20, el: 14, w: 16, fov: 26, dy: 0 }, { t: 5.0, T: [0, 0, 0], az: 34, el: 12, w: 14, fov: 26, dy: 0 }],
    post: (cx, lt, t) => drawEnding(cx, lt, t, proj) },
].sort((a, b) => a.t0 - b.t0);
SHOTS.forEach(s => { for (const k of ['light', 'bg']) if (s[k].length < 2) s[k] = [...s[k], [s[k][0][0] + 999, s[k][0][1]]]; });
SHOTS.forEach((s, i) => { s.end = i + 1 < SHOTS.length ? SHOTS[i + 1].t0 + (SHOTS[i + 1].wipe ?? SHOTS[i + 1].xin ?? 0) : 999; });


// ---------- render one shot into a 2D context
const bl = (keys, lt) => keyed(lt, keys, ease.inOutSine);
function renderShot(sh, t, cx) {
  CURT = t;
  const lt = t - sh.t0;
  cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.globalCompositeOperation = 'source-over'; cx.filter = 'none'; cx.letterSpacing = '0px'; cx.shadowBlur = 0;
  ALL.forEach(g => g.visible = false); sh.groups.forEach(g => g.visible = true);
  const DBG = q.get('cam') || window.__DBGCAM; const dk = DBG ? (([x, y, z, az, el, w, dy]) => ({ T: [x, y, z], az, el, w, fov: 26, dy: dy ?? 290 }))(DBG.split(',').map(Number)) : null; const cam = setCamera(DBG ? [{ t: 0, ...dk }, { t: 99, ...dk }] : sh.cam, lt, !DBG && sh.smoothCam, sh.near); sh.update && sh.update(lt, t, cam);
  const kt = sh.abs ? t : lt, L = lightAt(sh.light, kt);
  hemi.color.setRGB(...L.hs.map(v => v / 255)).convertSRGBToLinear(); hemi.groundColor.setRGB(...L.hg.map(v => v / 255)).convertSRGBToLinear(); hemi.intensity = L.hi;
  sunL.color.setRGB(...L.sc.map(v => v / 255)).convertSRGBToLinear(); sunL.intensity = L.si;
  const sd = V3(...L.sd).normalize(), stp = sh.follow ? cam.T : L.st; sunL.target.position.set(...stp); sunL.position.copy(sd.clone().multiplyScalar(42)).add(sunL.target.position);
  const s = L.ss; Object.assign(sunL.shadow.camera, { left: -s, right: s, top: s, bottom: -s }); sunL.shadow.camera.updateProjectionMatrix();
  fill.color.setRGB(...L.fc.map(v => v / 255)).convertSRGBToLinear(); fill.intensity = L.fi; fill.position.set(...L.fd);
  sunL.updateMatrixWorld(); sunL.target.updateMatrixWorld(); if (sh.water) sh.water.light(hemi, sunL);
  const fg = sh.fog && sh.fog(lt, t, cam); scene.fog = fg ? new THREE.Fog(fg[0], fg[1], fg[2]) : null;
  const bg = bgAt(sh.bg, kt);
  let gy1 = H; if (sh.water && !sh.noHorizon) { const dxv = cam.T[0] - camera.position.x, dzv = cam.T[2] - camera.position.z, dl = Math.hypot(dxv, dzv) || 1;
    const hp = V3(camera.position.x + 1000 * dxv / dl, camera.position.y, camera.position.z + 1000 * dzv / dl).project(camera); gy1 = (-hp.y * .5 + .5) * H; }
  const gA = (sh.water && !sh.noHorizon) ? cx.createLinearGradient(0, gy1 - 1150, 0, gy1) : cx.createLinearGradient(0, 0, 0, H); gA.addColorStop(0, css(bg.a)); gA.addColorStop(1, css(bg.b)); const g = gA;
  cx.fillStyle = g; cx.fillRect(0, 0, W, H);
  if (sh.back) sh.back(cx, lt, t, cam);
  renderer.render(scene, camera); cx.drawImage(glc, 0, 0);
  bloom(cx, glc, bl(sh.bloom || [[0, .3]], kt), 1.1, sh.bb ?? .72, sh.bc ?? 2.7);
  sh.halos && sh.halos(cx, lt, t, cam);
  const day = bl(sh.scrim || [[0, .3]], kt), sc = cx.createLinearGradient(0, 0, 0, 1050); sc.addColorStop(0, `rgba(3,6,18,${.14 + day})`); sc.addColorStop(.6, `rgba(3,6,18,${(.14 + day) * .8})`); sc.addColorStop(1, 'rgba(3,6,18,0)'); cx.fillStyle = sc; cx.fillRect(0, 0, W, 1050);
  const vgn = cx.createRadialGradient(W / 2, H * .55, 520, W / 2, H * .55, 1350), vs = bl(sh.vig || [[0, .4]], kt); vgn.addColorStop(0, 'rgba(2,4,12,0)'); vgn.addColorStop(1, `rgba(2,4,12,${vs})`); cx.fillStyle = vgn; cx.fillRect(0, 0, W, H);
  sh.post && sh.post(cx, lt, t, cam);
}
const grainPat = ctx.createPattern(grain, 'repeat');
const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];
function frame(t) {
  const act = SHOTS.filter(s => t >= s.t0 && t < s.end);
  if (act.length >= 2) {
    const [a, b] = act; const k = ease.inOutSine(seg(t, b.t0, b.t0 + (b.xin || .01)));
    renderShot(a, t, cxA); renderShot(b, t, cxB); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(cvA, 0, 0); ctx.globalAlpha = k; ctx.drawImage(cvB, 0, 0); ctx.globalAlpha = 1;
  } else if (act.length === 1) { renderShot(act[0], t, ctx); }
  else { ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); }
  const fl = keyed(t, MIST, ease.inOutSine); if (fl > .003) { ctx.fillStyle = `rgba(230,190,170,${fl})`; ctx.fillRect(0, 0, W, H); }
  const sh = act[act.length - 1], gr = sh && sh.grain != null ? sh.grain : .1, fi = Math.floor(t * 30);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = gr; ctx.translate((fi * 97) % 256, (fi * 53) % 256); ctx.fillStyle = grainPat; ctx.fillRect(-256, -256, W + 512, H + 512); ctx.restore();
  drawTitles(ctx, t); drawSubs(ctx, t);
  const fo = ease.inOutSine(seg(t, 88.9, 89.97)); if (fo > 0) { ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
  const fi0 = 1 - seg(t, 0, .6); if (fi0 > 0) { ctx.fillStyle = `rgba(0,0,0,${fi0})`; ctx.fillRect(0, 0, W, H); }
}
// ---------- titles (one block per beat), all inside the 1080 x 1930 mobile-safe area
const TITLES = [
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.5, b: 1.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SPEAK TO', 'AARON'], a: 1.8, b: 2.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HIS SONS,', 'ALL ISRAEL'], a: 3.1, b: 4.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ANYONE WHO', 'SLAUGHTERS'], a: 6.45, b: 7.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AN OX'], a: 7.7, b: 8.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A LAMB'], a: 8.75, b: 9.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OR A GOAT'], a: 9.45, b: 10.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MUST FIRST', 'BRING IT'], a: 10.2, b: 11.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO THE TENT', 'OF MEETING'], a: 11.15, b: 12.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AS AN', 'OFFERING'], a: 12.45, b: 13.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIEST', 'SPLASHES'], a: 14.65, b: 15.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE BLOOD', 'ON THE ALTAR'], a: 15.85, b: 17.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND BURNS', 'THE FAT'], a: 17.4, b: 18.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A PLEASING', 'AROMA'], a: 18.65, b: 19.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO THE LORD'], a: 19.9, b: 20.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THEY MUST', 'NO LONGER'], a: 22.1, b: 23.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SACRIFICE TO', 'GOAT DEMONS'], a: 23.25, b: 25.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A LASTING', 'LAW'], a: 25.6, b: 27.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR ALL', 'GENERATIONS'], a: 27.1, b: 28.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ANYONE,', 'ISRAELITE'], a: 30.15, b: 31.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OR FOREIGNER'], a: 31.7, b: 32.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WHO EATS', 'BLOOD'], a: 32.85, b: 33.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CUT OFF FROM', 'HIS PEOPLE'], a: 33.9, b: 35.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LIFE', 'OF THE FLESH'], a: 36.75, b: 38.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IS IN', 'THE BLOOD'], a: 38.35, b: 39.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I HAVE GIVEN', 'IT TO YOU'], a: 39.8, b: 41.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['TO MAKE', 'ATONEMENT'], a: 41.05, b: 41.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR YOUR', 'LIVES'], a: 41.85, b: 42.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A HUNTER', 'WHO CATCHES'], a: 44.25, b: 45.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AN ANIMAL', 'OR BIRD'], a: 45.55, b: 47.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FIT TO EAT'], a: 47.15, b: 48.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MUST POUR OUT', 'ITS BLOOD'], a: 48.15, b: 49.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['AND COVER IT', 'WITH EARTH'], a: 49.7, b: 51.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LIFE OF', 'EVERY CREATURE'], a: 52.75, b: 54.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['IS ITS BLOOD'], a: 54.35, b: 55.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SO THE', 'LORD SAID'], a: 55.5, b: 56.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['YOU SHALL NOT', 'EAT THE BLOOD'], a: 57.0, b: 58.4, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['OF ANY', 'CREATURE'], a: 58.45, b: 59.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['GOD TEACHES', 'LIFE IS HIS GIFT'], a: 62.05, b: 64.6, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['AND BLOOD', 'IS ITS SIGN'], a: 64.75, b: 66.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PEOPLE WHO', 'HANDLED BLOOD', 'WITH REVERENCE'], a: 67.45, b: 70.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['LEARNED TO RESPECT', 'LIFE ITSELF'], a: 70.45, b: 72.55, y: 330, size: 78, glow: 1, maxW: 980 },
  { l: ['MAYBE WE TREAT', 'LIFE CHEAPLY'], a: 73.65, b: 75.6, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['OUR HEALTH'], a: 76.05, b: 76.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ["A STRANGER'S", 'PAIN'], a: 77.05, b: 78.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE CREATURES', 'WE DEPEND ON'], a: 78.55, b: 80.2, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['TREAT EVERY LIFE', "AS GOD'S GIFT", 'TODAY'], a: 81.3, b: 83.9, y: 270, size: 80, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 107', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 17', 0.7, 1.75], ['LEVITICUS 17', 2.0, 2.95], ['LEVITICUS 17', 3.3, 4.95], ['LEVITICUS 17', 6.65, 7.65], ['LEVITICUS 17', 7.9, 8.5], ['LEVITICUS 17', 8.95, 9.4], ['LEVITICUS 17', 9.65, 10.15], ['LEVITICUS 17', 10.4, 11.1], ['LEVITICUS 17', 11.35, 12.4], ['LEVITICUS 17', 12.65, 13.3], ['LEVITICUS 17', 14.85, 15.8], ['LEVITICUS 17', 16.05, 17.1], ['LEVITICUS 17', 17.6, 18.6], ['LEVITICUS 17', 18.85, 19.85], ['LEVITICUS 17', 20.1, 20.8], ['LEVITICUS 17', 22.3, 23.2], ['LEVITICUS 17', 23.45, 25.0], ['LEVITICUS 17', 25.8, 27.05], ['LEVITICUS 17', 27.3, 28.6], ['LEVITICUS 17', 30.35, 31.65], ['LEVITICUS 17', 31.9, 32.5], ['LEVITICUS 17', 33.05, 33.85], ['LEVITICUS 17', 34.1, 35.3], ['LEVITICUS 17', 36.95, 38.3], ['LEVITICUS 17', 38.55, 39.5], ['LEVITICUS 17', 40.0, 41.0], ['LEVITICUS 17', 41.25, 41.8], ['LEVITICUS 17', 42.05, 42.8], ['LEVITICUS 17', 44.45, 45.5], ['LEVITICUS 17', 45.75, 47.1], ['LEVITICUS 17', 47.35, 48.1], ['LEVITICUS 17', 48.35, 49.5], ['LEVITICUS 17', 49.9, 51.2], ['LEVITICUS 17', 52.95, 54.3], ['LEVITICUS 17', 54.55, 55.1], ['LEVITICUS 17', 55.7, 56.7], ['LEVITICUS 17', 57.2, 58.4], ['LEVITICUS 17', 58.65, 59.3]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 17', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 69.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
function seek(t) { t = clamp(t, 0, DURATION - 1e-4); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.letterSpacing = '0px'; ctx.globalCompositeOperation = 'source-over'; frame(t); }
window.seek = seek; window.renderAt = seek;
// sound events for the SFX synth (kinds are defined in compose8_sfx.py)
const EV = [];
window.EVENTS = EV; window.__W = { stage, state: land.state }; window.__scene = { scene, camera, renderer, land, refl, SHOTS, hemi, sunL };
Promise.all([document.fonts ? Promise.all(['700 40px Cinzel', '800 40px Cinzel', '600 40px Cinzel', '600 30px Inter', '800 52px "Anek Malayalam"', '500 30px Inter', 'italic 500 30px "Cormorant Garamond"', 'italic 600 30px "Cormorant Garamond"'].map(f => document.fonts.load(f))) : null, endingReady]).then(() => {
  window.__ready = true;
  if (q.has('t')) seek(parseFloat(q.get('t'))); else if (!q.has('render')) { const t0 = performance.now(); (function loop() { seek(((performance.now() - t0) / 1000) % DURATION); requestAnimationFrame(loop); })(); } else seek(0);
});


window.__land = land;


