// The Living Word Films, Episode 98 - Leviticus 8. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world98.js';
import { makeReflect, RT } from './reflect98.js';
import { makeEnding, endingReady, drawEnding } from './end98.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs98.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 11.4, b1 19.9, b2 24.9, c1 33.3, c2 38.0, d1 47.5, d2 54.8, h1 62.5, h2 67.4, h3 72.2, h4 80.5, i 85.4
// phases of the world: 0-2.5 the LORD tells Moses to gather the community (8:1-3) | 2.5-11.4 the community, Aaron and his sons, the garments, the oil, the bull, the two rams and the bread (8:2-3) | 11.4-24.7 Moses washes Aaron and his sons and dresses Aaron: tunic, sash, robe, ephod, breastpiece, turban, gold plate (8:6-9) | 24.7-33.2 the tabernacle and all in it are anointed, oil on Aaron's head (8:10-12) | 33.2-37.5 Aaron's sons are clothed (8:13) | 37.5-47.2 the offerings, the blood of the ram of ordination on Aaron's right ear, right thumb and right big toe (8:14-24) | 47.2-54.5 the sprinkling with oil and blood, the consecration (8:30) | 54.5-62.9 seven days at the entrance of the tent of meeting; Aaron and his sons did all the LORD had commanded (8:31-36)
const S1 = [K(0.0, 0.0, P3(3.18, 10.68, 0.04), 12, 30, 0.42, { dy: 190 }), K(0.0, 1.4, P3(3.18, 10.68, 0.04), 2, 24, 0.32, { dy: 190 })];
const S2 = [K(1.3, 1.3, P3(3.8, 9.4, 0.3), 12, 8, 1.1, { dy: 140 }), K(1.3, 2.6, P3(3.8, 9.4, 0.3), 4, 8, 0.9, { dy: 140 })];
const S3 = [K(2.5, 2.5, P3(3.5, 11.0, 0.35), -22, 22, 2.8, { dy: 110 }), K(2.5, 4.8, P3(3.5, 11.0, 0.35), -14, 22, 2.5, { dy: 110 })];
const S4 = [K(4.7, 4.7, P3(3.0, 10.35, 0.3), -6, 14, 2.3, { dy: 120 }), K(4.7, 6.4, P3(3.0, 10.3, 0.3), -4, 14, 2.0, { dy: 120 })];
const S5 = [K(6.3, 6.3, P3(3.1, 10.65, 0.04), 8, 24, 0.95, { dy: 170 }), K(6.3, 7.7, P3(3.1, 10.65, 0.04), -6, 24, 0.8, { dy: 170 })];
const S6 = [K(7.6, 7.6, P3(2.7, 10.75, 0.15), 10, 10, 1.5, { dy: 170 }), K(7.6, 9.0, P3(2.7, 10.75, 0.15), 4, 10, 1.35, { dy: 170 })];
const S7 = [K(8.9, 8.9, P3(1.95, 11.0, 0.15), 8, 9, 1.3, { dy: 170 }), K(8.9, 11.5, P3(2.75, 10.8, 0.12), 0, 12, 1.1, { dy: 170 })];
const S8 = [K(11.4, 11.4, P3(3.5, 10.0, 0.36), 8, 8, 1.1, { dy: 150 }), K(11.4, 12.4, P3(3.5, 10.0, 0.36), 4, 8, 1.2, { dy: 150 }), K(11.4, 13.7, P3(3.1, 10.0, 0.34), 0, 9, 1.7, { dy: 150 })];
const S9 = [K(13.6, 13.6, P3(3.5, 9.95, 0.4), 0, 8, 1.3, { dy: 160 }), K(13.6, 14.9, P3(3.55, 9.95, 0.42), -6, 8, 1.0, { dy: 160 })];
const S10 = [K(14.8, 14.8, P3(3.68, 9.95, 0.3), -12, 8, 1.0, { dy: 160 }), K(14.8, 16.5, P3(3.68, 9.95, 0.3), -4, 8, 0.85, { dy: 160 })];
const S11 = [K(16.4, 16.4, P3(3.68, 9.95, 0.28), -10, 6, 0.95, { dy: 160 }), K(16.4, 17.5, P3(3.68, 9.95, 0.28), -4, 6, 0.85, { dy: 160 })];
const S12 = [K(17.4, 17.4, P3(3.68, 9.95, 0.45), 6, 8, 0.6, { dy: 170 }), K(17.4, 19.1, P3(3.68, 9.95, 0.45), -6, 8, 0.48, { dy: 170 })];
const S13 = [K(19.0, 19.0, P3(3.68, 9.95, 0.52), -10, 8, 0.55, { dy: 180 }), K(19.0, 21.8, P3(3.68, 9.95, 0.52), 0, 8, 0.42, { dy: 180 })];
const S14 = [K(21.7, 21.7, P3(3.68, 9.95, 0.52), 4, 7, 0.55, { dy: 190 }), K(21.7, 23.5, P3(3.68, 9.95, 0.53), 0, 6, 0.34, { dy: 190 })];
const S15 = [K(23.4, 23.4, P3(3.68, 9.95, 0.32), -6, 5, 0.9, { dy: 150 }), K(23.4, 24.8, P3(3.68, 9.95, 0.34), -2, 6, 1.15, { dy: 150 })];
const S16 = [K(24.7, 24.7, P3(3.7, 9.45, 0.4), -22, 12, 2.2, { dy: 130 }), K(24.7, 27.0, P3(3.7, 9.35, 0.42), -14, 13, 1.8, { dy: 130 })];
const S17 = [K(26.9, 26.9, P3(4.0, 9.9, 0.25), -24, 16, 1.5, { dy: 150 }), K(26.9, 28.8, P3(4.0, 9.9, 0.25), -16, 16, 1.3, { dy: 150 })];
const S18 = [K(28.7, 28.7, P3(3.5, 9.95, 0.5), 6, 6, 0.85, { dy: 170 }), K(28.7, 30.5, P3(3.55, 9.95, 0.5), -2, 6, 0.65, { dy: 170 })];
const S19 = [K(30.4, 30.4, P3(3.66, 10.0, 0.5), 8, 9, 0.42, { dy: 190 }), K(30.4, 31.4, P3(3.66, 10.0, 0.5), 0, 9, 0.34, { dy: 190 })];
const S20 = [K(31.3, 31.3, P3(3.5, 9.95, 0.35), -6, 6, 0.8, { dy: 150 }), K(31.3, 33.3, P3(3.4, 9.8, 0.5), -6, 10, 1.6, { dy: 150 })];
const S21 = [K(33.2, 33.2, P3(2.5, 9.95, 0.32), 4, 15, 1.35, { dy: 160 }), K(33.2, 35.6, P3(2.5, 9.95, 0.34), -4, 15, 1.1, { dy: 160 })];
const S22 = [K(35.5, 35.5, P3(2.5, 9.95, 0.34), -6, 15, 1.2, { dy: 170 }), K(35.5, 37.6, P3(2.5, 9.95, 0.34), 2, 15, 1.05, { dy: 170 })];
const S23 = [K(37.5, 37.5, P3(3.75, 10.15, 0.35), -14, 10, 1.4, { dy: 150 }), K(37.5, 39.6, P3(3.8, 10.15, 0.4), -8, 11, 1.15, { dy: 150 })];
const S24 = [K(39.5, 39.5, P3(3.2, 10.3, 0.3), 8, 18, 1.7, { dy: 150 }), K(39.5, 42.0, P3(3.2, 10.2, 0.32), 0, 18, 1.35, { dy: 150 })];
const S25 = [K(41.9, 41.9, P3(3.6, 9.95, 0.5), -48, 6, 0.5, { dy: 180 }), K(41.9, 44.4, P3(3.6, 9.95, 0.5), -40, 6, 0.42, { dy: 180 })];
const S26 = [K(44.3, 44.3, P3(3.58, 10.15, 0.3), -30, 14, 0.4, { dy: 190 }), K(44.3, 45.5, P3(3.58, 10.15, 0.3), -22, 14, 0.34, { dy: 190 })];
const S27 = [K(45.4, 45.4, P3(3.64, 10.04, 0.03), -18, 22, 0.42, { dy: 190 }), K(45.4, 47.3, P3(3.64, 10.04, 0.03), -10, 22, 0.36, { dy: 190 })];
const S28 = [K(47.2, 47.2, P3(3.0, 9.95, 0.4), -8, 13, 1.95, { dy: 140 }), K(47.2, 49.5, P3(3.0, 9.95, 0.4), 0, 13, 1.7, { dy: 140 })];
const S29 = [K(49.4, 49.4, P3(3.62, 9.95, 0.45), -12, 7, 0.65, { dy: 170 }), K(49.4, 51.1, P3(3.62, 9.95, 0.45), -4, 7, 0.55, { dy: 170 })];
const S30 = [K(51.0, 51.0, P3(3.5, 9.95, 0.45), 8, 10, 0.95, { dy: 170 }), K(51.0, 52.7, P3(3.5, 9.95, 0.46), 2, 10, 0.8, { dy: 170 })];
const S31 = [K(52.6, 52.6, P3(2.9, 9.95, 0.42), -6, 7, 2.1, { dy: 150 }), K(52.6, 54.6, P3(2.9, 9.95, 0.42), -2, 8, 1.85, { dy: 150 })];
const S32 = [K(54.5, 54.5, P3(3.2, 9.6, 0.28), -18, 10, 1.9, { dy: 150 }), K(54.5, 56.8, P3(3.1, 9.55, 0.28), -10, 9, 1.6, { dy: 150 })];
const S33 = [K(56.7, 56.7, P3(3.1, 9.8, 0.22), -6, 7, 2.1, { dy: 150 }), K(56.7, 58.4, P3(3.1, 9.8, 0.22), 0, 8, 1.8, { dy: 150 })];
const S34 = [K(58.3, 58.3, P3(2.8, 9.55, 0.3), 6, 8, 1.6, { dy: 150 }), K(58.3, 59.8, P3(2.8, 9.55, 0.32), 12, 9, 1.4, { dy: 150 })];
const S35 = [K(59.7, 59.7, P3(3.0, 9.55, 0.35), -12, 8, 1.5, { dy: 140 }), K(59.7, 61.8, P3(3.3, 9.5, 0.4), -6, 10, 1.9, { dy: 140 })];
const S36 = [K(61.7, 61.7, P3(3.8, 9.0, 0.5), 0, 10, 2.2, { dy: 100 }), K(61.7, 62.0, P3(3.9, 8.6, 0.7), 0, 14, 2.8, { dy: 100 }), K(61.7, 62.9, P3(4.0, 8.2, 1.0), 0, 16, 3.2, { dy: 100 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('told', S2, { xin: 0 }), landShot('gather', S3, { xin: 0 }), landShot('aaron', S4, { xin: 0 }), landShot('garments', S5, { xin: 0 }), landShot('oilbull', S6, { xin: 0 }), landShot('ramsbread', S7, { xin: 0 }), landShot('washed', S8, { xin: 0 }), landShot('dressed', S9, { xin: 0 }), landShot('tunicsash', S10, { xin: 0 }), landShot('robe', S11, { xin: 0 }), landShot('ephodbreast', S12, { xin: 0 }), landShot('turban', S13, { xin: 0 }), landShot('plate', S14, { xin: 0 }), landShot('front', S15, { xin: 0 }), landShot('anoint', S16, { xin: 0 }), landShot('allinit', S17, { xin: 0 }), landShot('poured', S18, { xin: 0 }), landShot('onhead', S19, { xin: 0 }), landShot('consecrate', S20, { xin: 0 }), landShot('sons', S21, { xin: 0 }), landShot('sashheads', S22, { xin: 0 }), landShot('offerings', S23, { xin: 0 }), landShot('ram', S24, { xin: 0 }), landShot('ear', S25, { xin: 0 }), landShot('thumb', S26, { xin: 0 }), landShot('toe', S27, { xin: 0 }), landShot('sprinkled', S28, { xin: 0 }), landShot('garments2', S29, { xin: 0 }), landShot('oilblood', S30, { xin: 0 }), landShot('consecrated', S31, { xin: 0 }), landShot('stay', S32, { xin: 0 }), landShot('seven', S33, { xin: 0 }), landShot('aaronsons', S34, { xin: 0 }), landShot('didall', S35, { xin: 0 }), landShot('reach', S36, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.55, b: 2.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GATHER THE', 'COMMUNITY'], a: 2.4, b: 3.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AT THE TENT', 'OF MEETING'], a: 3.65, b: 4.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 4.8, b: 6.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEIR GARMENTS'], a: 6.45, b: 7.5, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE OIL', 'A BULL'], a: 7.75, b: 8.85, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TWO RAMS', 'AND BREAD'], a: 9.2, b: 10.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOSES', 'WASHED THEM'], a: 11.8, b: 13.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DRESSED', 'AARON'], a: 13.75, b: 14.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE TUNIC', 'THE SASH'], a: 14.8, b: 16.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE ROBE'], a: 16.55, b: 17.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE EPHOD', 'THE BREASTPIECE'], a: 17.4, b: 18.95, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE TURBAN'], a: 20.35, b: 21.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE GOLD PLATE'], a: 22.45, b: 23.35, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['IN FRONT'], a: 23.4, b: 24.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE TABERNACLE', 'ANOINTED'], a: 25.55, b: 27.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AND ALL', 'IN IT'], a: 27.35, b: 28.65, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OIL POURED', 'ON HIS HEAD'], a: 29.15, b: 31.25, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO CONSECRATE', 'HIM'], a: 31.35, b: 33.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ["AARON'S SONS", 'CLOTHED'], a: 33.35, b: 34.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['TUNICS'], a: 34.75, b: 35.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SASHES'], a: 35.65, b: 36.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HEADBANDS'], a: 36.35, b: 37.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OFFERINGS', 'WERE MADE'], a: 37.95, b: 39.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BLOOD OF THE', 'ORDINATION RAM'], a: 39.8, b: 41.85, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['RIGHT EAR'], a: 43.45, b: 44.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['RIGHT THUMB'], a: 44.45, b: 45.35, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['RIGHT BIG TOE'], a: 45.5, b: 47.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['SPRINKLED'], a: 47.6, b: 48.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEIR GARMENTS'], a: 50.1, b: 51.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['OIL AND BLOOD'], a: 51.2, b: 52.55, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['CONSECRATED'], a: 52.65, b: 54.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AT THE', 'ENTRANCE'], a: 55.1, b: 56.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SEVEN DAYS'], a: 56.8, b: 58.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 58.35, b: 59.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DID ALL THE', 'LORD COMMANDED'], a: 59.8, b: 61.6, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['BEFORE', 'HE SERVED'], a: 62.55, b: 63.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WASHED'], a: 64.2, b: 64.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CLOTHED'], a: 65.0, b: 65.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ANOINTED'], a: 65.75, b: 66.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD DOES NOT', 'ONLY CALL'], a: 67.45, b: 69.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE', 'PREPARES THEM'], a: 69.85, b: 71.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['UNREADY'], a: 72.95, b: 74.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A ROLE'], a: 75.35, b: 76.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A CHILD'], a: 76.4, b: 77.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A JOB'], a: 77.35, b: 78.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ASK HIM TO', 'PREPARE YOU'], a: 80.55, b: 81.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TAKE THE', 'NEXT STEP'], a: 82.4, b: 83.7, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 98', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 8', 0.75, 2.3], ['LEVITICUS 8', 2.6, 3.6], ['LEVITICUS 8', 3.85, 4.65], ['LEVITICUS 8', 5.0, 6.25], ['LEVITICUS 8', 6.65, 7.5], ['LEVITICUS 8', 7.95, 8.85], ['LEVITICUS 8', 9.4, 10.8], ['LEVITICUS 8', 12.0, 13.4], ['LEVITICUS 8', 13.95, 14.75], ['LEVITICUS 8', 15.0, 16.35], ['LEVITICUS 8', 16.75, 17.3], ['LEVITICUS 8', 17.6, 18.95], ['LEVITICUS 8', 20.55, 21.4], ['LEVITICUS 8', 22.65, 23.35], ['LEVITICUS 8', 23.6, 24.6], ['LEVITICUS 8', 25.75, 27.3], ['LEVITICUS 8', 27.55, 28.65], ['LEVITICUS 8', 29.35, 31.25], ['LEVITICUS 8', 31.55, 33.1], ['LEVITICUS 8', 33.55, 34.7], ['LEVITICUS 8', 34.95, 35.6], ['LEVITICUS 8', 35.85, 36.3], ['LEVITICUS 8', 36.55, 37.4], ['LEVITICUS 8', 38.15, 39.4], ['LEVITICUS 8', 40.0, 41.85], ['LEVITICUS 8', 43.65, 44.3], ['LEVITICUS 8', 44.65, 45.35], ['LEVITICUS 8', 45.7, 47.1], ['LEVITICUS 8', 47.8, 48.95], ['LEVITICUS 8', 50.3, 51.1], ['LEVITICUS 8', 51.4, 52.55], ['LEVITICUS 8', 52.85, 54.3], ['LEVITICUS 8', 55.3, 56.6], ['LEVITICUS 8', 57.0, 58.2], ['LEVITICUS 8', 58.55, 59.7], ['LEVITICUS 8', 60.0, 61.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 8', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


