// The Living Word Films, Episode 89 - Exodus 39. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world89.js';
import { makeReflect, RT } from './reflect89.js';
import { makeEnding, endingReady, drawEnding } from './end89.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs89.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.49, b1 18.37, b2 25.23, c1 31.1, c2 37.85, d1 46.16, d2 53.77, h1 62.5, h2 69.2, h3 72.6, h4 77.4, i 85.4
// phases of the world: 0-7.45 the skilled workers and Aaron, Moses (39:1) | 7.45-25.15 the ephod of gold thread, colored yarns and fine linen, the two onyx stones, the breastpiece with twelve gems (39:2-21) | 25.15-37.75 the robe with pomegranates and golden bells, the tunics, turbans and sashes, the gold plate Sacred to the LORD (39:22-31) | 37.75-53.7 the work is finished and all is brought to Moses: the tent, the ark, the table, the lampstand, the altars, the basin, the garments (39:32-41) | 53.7-62.9 Moses inspects the work and blesses them (39:42-43)
const S1 = [K(0.0, 0.0, P3(3.4, 9.3, 0.13), 14, 10, 0.5, { dy: 140 }), K(0.0, 3.3, P3(3.43, 9.3, 0.14), 2, 9, 0.38, { dy: 140 })];
const S2 = [K(3.2, 3.2, P3(4.68, 9.62, 0.22), -12, 8, 0.95, { dy: 110 }), K(3.2, 5.45, P3(4.68, 9.62, 0.22), 4, 8, 0.8, { dy: 110 })];
const S3 = [K(5.35, 5.35, P3(5.2, 9.5, 0.24), 16, 8, 1.1, { dy: 110 }), K(5.35, 7.55, P3(5.2, 9.5, 0.24), 2, 8, 0.9, { dy: 110 })];
const S4 = [K(7.45, 7.45, P3(4.2, 9.25, 0.13), -14, 12, 0.56, { dy: 150 }), K(7.45, 8.8, P3(4.2, 9.25, 0.13), 4, 12, 0.46, { dy: 150 })];
const S5 = [K(8.7, 8.7, P3(4.2, 9.25, 0.185), 10, 12, 0.34, { dy: 210 }), K(8.7, 10.1, P3(4.2, 9.25, 0.18), -6, 12, 0.28, { dy: 210 })];
const S6 = [K(10.0, 10.0, P3(4.2, 9.25, 0.16), -12, 12, 0.34, { dy: 210 }), K(10.0, 10.6, P3(4.2, 9.25, 0.15), 0, 12, 0.3, { dy: 210 }), K(10.0, 11.25, P3(4.2, 9.25, 0.14), 10, 12, 0.28, { dy: 210 })];
const S7 = [K(11.15, 11.15, P3(4.2, 9.25, 0.1), 12, 12, 0.34, { dy: 210 }), K(11.15, 12.45, P3(4.2, 9.25, 0.1), -4, 12, 0.28, { dy: 210 })];
const S8 = [K(12.35, 12.35, P3(4.2, 9.25, 0.2), -14, 14, 0.44, { dy: 200 }), K(12.35, 13.8, P3(4.2, 9.25, 0.22), 0, 14, 0.3, { dy: 200 }), K(12.35, 15.0, P3(4.2, 9.25, 0.225), 10, 14, 0.26, { dy: 200 })];
const S9 = [K(14.9, 14.9, P3(4.256, 9.25, 0.22), 8, 16, 0.2, { dy: 260 }), K(14.9, 16.4, P3(4.144, 9.25, 0.22), -6, 16, 0.2, { dy: 260 }), K(14.9, 18.4, P3(4.2, 9.25, 0.22), 0, 16, 0.3, { dy: 260 })];
const S10 = [K(18.3, 18.3, P3(4.62, 9.27, 0.125), 12, 22, 0.34, { dy: 210 }), K(18.3, 20.3, P3(4.62, 9.27, 0.125), -4, 24, 0.28, { dy: 210 })];
const S11 = [K(20.2, 20.2, P3(4.62, 9.27, 0.13), -10, 26, 0.3, { dy: 240 }), K(20.2, 23.5, P3(4.62, 9.27, 0.13), 8, 28, 0.24, { dy: 240 })];
const S12 = [K(23.4, 23.4, P3(4.6, 9.27, 0.13), 16, 24, 0.22, { dy: 260 }), K(23.4, 25.25, P3(4.65, 9.27, 0.13), 0, 24, 0.2, { dy: 260 })];
const S13 = [K(25.15, 25.15, P3(4.2, 9.25, 0.12), 12, 12, 0.42, { dy: 180 }), K(25.15, 27.65, P3(4.2, 9.25, 0.12), -6, 12, 0.36, { dy: 180 })];
const S14 = [K(27.55, 27.55, P3(4.2, 9.25, 0.05), -10, 14, 0.34, { dy: 220 }), K(27.55, 30.1, P3(4.2, 9.25, 0.05), 6, 14, 0.28, { dy: 220 })];
const S15 = [K(30.0, 30.0, P3(4.2, 9.25, 0.035), 12, 12, 0.26, { dy: 260 }), K(30.0, 31.15, P3(4.2, 9.25, 0.035), -4, 12, 0.2, { dy: 260 })];
const S16 = [K(31.05, 31.05, P3(4.2, 9.25, 0.12), -10, 12, 0.44, { dy: 180 }), K(31.05, 32.22, P3(4.2, 9.25, 0.12), 4, 12, 0.36, { dy: 180 })];
const S17 = [K(32.12, 32.12, P3(4.62, 9.27, 0.13), 14, 18, 0.34, { dy: 210 }), K(32.12, 32.88, P3(4.62, 9.27, 0.13), -2, 18, 0.28, { dy: 210 })];
const S18 = [K(32.78, 32.78, P3(4.67, 9.27, 0.12), -12, 18, 0.3, { dy: 210 }), K(32.78, 33.62, P3(4.67, 9.27, 0.12), 6, 18, 0.24, { dy: 210 })];
const S19 = [K(33.52, 33.52, P3(4.62, 9.29, 0.13), 10, 20, 0.28, { dy: 250 }), K(33.52, 35.0, P3(4.62, 9.28, 0.13), 0, 20, 0.22, { dy: 250 }), K(33.52, 35.9, P3(4.62, 9.26, 0.15), -8, 20, 0.2, { dy: 250 })];
const S20 = [K(35.8, 35.8, P3(4.62, 9.26, 0.15), -8, 14, 0.24, { dy: 270 }), K(35.8, 37.85, P3(4.62, 9.26, 0.155), 6, 14, 0.2, { dy: 270 })];
const S21 = [K(37.75, 37.75, P3(3.7, 9.3, 0.2), 10, 14, 1.7, { dy: 90 }), K(37.75, 39.6, P3(3.5, 9.3, 0.2), 0, 16, 2.0, { dy: 90 }), K(37.75, 41.5, P3(3.2, 9.2, 0.2), -10, 18, 2.2, { dy: 90 })];
const S22 = [K(41.4, 41.4, P3(3.8, 10.1, 0.22), 6, 10, 2.2, { dy: 110 }), K(41.4, 44.0, P3(4.0, 10.0, 0.22), 0, 10, 1.8, { dy: 110 }), K(41.4, 46.2, P3(4.1, 9.9, 0.22), -6, 10, 1.5, { dy: 110 })];
const S23 = [K(46.1, 46.1, P3(3.4, 9.8, 0.22), 14, 8, 1.5, { dy: 120 }), K(46.1, 48.4, P3(3.4, 9.8, 0.22), 2, 8, 1.2, { dy: 120 })];
const S24 = [K(48.3, 48.3, P3(2.75, 9.95, 0.1), 8, 12, 0.5, { dy: 200 }), K(48.3, 49.1, P3(2.75, 9.95, 0.1), -6, 12, 0.42, { dy: 200 })];
const S25 = [K(49.0, 49.0, P3(3.15, 9.95, 0.08), -10, 14, 0.4, { dy: 210 }), K(49.0, 49.6, P3(3.15, 9.95, 0.08), 6, 14, 0.34, { dy: 210 })];
const S26 = [K(49.5, 49.5, P3(3.55, 9.95, 0.08), 8, 14, 0.4, { dy: 210 }), K(49.5, 50.25, P3(3.55, 9.95, 0.08), -6, 14, 0.34, { dy: 210 })];
const S27 = [K(50.15, 50.15, P3(3.95, 9.95, 0.12), -8, 14, 0.42, { dy: 210 }), K(50.15, 51.05, P3(3.95, 9.95, 0.12), 6, 14, 0.36, { dy: 210 })];
const S28 = [K(50.95, 50.95, P3(4.35, 9.95, 0.08), 10, 14, 0.5, { dy: 210 }), K(50.95, 51.4, P3(4.55, 9.95, 0.08), 0, 14, 0.5, { dy: 210 }), K(50.95, 51.8, P3(4.75, 9.95, 0.08), -10, 14, 0.42, { dy: 210 })];
const S29 = [K(51.7, 51.7, P3(5.15, 9.95, 0.08), 8, 14, 0.4, { dy: 210 }), K(51.7, 52.45, P3(5.15, 9.95, 0.08), -6, 14, 0.34, { dy: 210 })];
const S30 = [K(52.35, 52.35, P3(5.55, 9.95, 0.1), -16, 14, 0.42, { dy: 210 }), K(52.35, 53.8, P3(5.55, 9.95, 0.1), -2, 14, 0.34, { dy: 210 })];
const S31 = [K(53.7, 53.7, P3(3.35, 9.75, 0.2), 12, 10, 1.3, { dy: 130 }), K(53.7, 54.7, P3(4.0, 9.75, 0.2), 0, 10, 1.1, { dy: 130 }), K(53.7, 55.9, P3(4.6, 9.75, 0.2), -12, 10, 1.0, { dy: 130 })];
const S32 = [K(55.8, 55.8, P3(4.6, 9.7, 0.22), 14, 8, 1.05, { dy: 120 }), K(55.8, 59.3, P3(4.65, 9.7, 0.22), 0, 8, 0.85, { dy: 120 })];
const S33 = [K(59.2, 59.2, P3(4.35, 9.6, 0.26), 6, 10, 1.4, { dy: 70 }), K(59.2, 61.0, P3(4.25, 9.5, 0.3), 0, 20, 1.9, { dy: 70 }), K(59.2, 62.9, P3(4.15, 9.4, 0.35), -6, 30, 2.8, { dy: 70 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('beat', S1, { xin: 0 }), landShot('aaron', S2, { xin: 0 }), landShot('moses', S3, { xin: 0 }), landShot('ephod', S4, { xin: 0 }), landShot('gold', S5, { xin: 0 }), landShot('yarns', S6, { xin: 0 }), landShot('linen', S7, { xin: 0 }), landShot('shoulders', S8, { xin: 0 }), landShot('engraved', S9, { xin: 0 }), landShot('breast', S10, { xin: 0 }), landShot('rows', S11, { xin: 0 }), landShot('name', S12, { xin: 0 }), landShot('robe', S13, { xin: 0 }), landShot('hemwork', S14, { xin: 0 }), landShot('hem', S15, { xin: 0 }), landShot('tunics', S16, { xin: 0 }), landShot('turbans', S17, { xin: 0 }), landShot('sashes', S18, { xin: 0 }), landShot('plate', S19, { xin: 0 }), landShot('sacred', S20, { xin: 0 }), landShot('finished', S21, { xin: 0 }), landShot('people', S22, { xin: 0 }), landShot('brought', S23, { xin: 0 }), landShot('tent', S24, { xin: 0 }), landShot('ark', S25, { xin: 0 }), landShot('table', S26, { xin: 0 }), landShot('lamp', S27, { xin: 0 }), landShot('altars', S28, { xin: 0 }), landShot('basin', S29, { xin: 0 }), landShot('garments', S30, { xin: 0 }), landShot('inspect', S31, { xin: 0 }), landShot('done', S32, { xin: 0 }), landShot('blessed', S33, { xin: 0 }),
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
// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area
const TITLES = [
  { l: ['SKILLED', 'WORKERS'], a: 0.95, b: 2.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SACRED', 'GARMENTS'], a: 2.35, b: 3.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR AARON'], a: 3.7, b: 4.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['JUST AS THE LORD', 'COMMANDED MOSES'], a: 4.6, b: 7.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE EPHOD'], a: 7.55, b: 8.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WOVEN OF', 'GOLD THREAD'], a: 8.7, b: 10.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COLORED YARNS'], a: 10.05, b: 11.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FINE LINEN'], a: 11.15, b: 12.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ON ITS SHOULDERS'], a: 12.6, b: 13.85, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ONYX STONES'], a: 13.9, b: 14.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ENGRAVED WITH', 'THE NAMES'], a: 14.95, b: 16.45, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ["OF ISRAEL'S SONS"], a: 16.5, b: 18.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE BREASTPIECE'], a: 18.45, b: 19.25, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TWELVE GEMS'], a: 19.3, b: 20.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN FOUR ROWS'], a: 20.25, b: 21.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ONE FOR EACH', 'TRIBE'], a: 21.65, b: 23.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['EACH ENGRAVED', 'WITH A NAME'], a: 23.3, b: 25.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE ROBE'], a: 25.3, b: 26.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OF VIOLET'], a: 26.5, b: 27.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['POMEGRANATES'], a: 27.55, b: 28.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['GOLDEN BELLS'], a: 28.65, b: 29.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AROUND ITS HEM'], a: 29.6, b: 30.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TUNICS'], a: 31.4, b: 32.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TURBANS'], a: 32.15, b: 32.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SASHES'], a: 32.8, b: 33.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A PURE GOLD', 'PLATE'], a: 33.55, b: 34.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ENGRAVED'], a: 34.75, b: 35.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SACRED TO', 'THE LORD'], a: 35.9, b: 37.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ALL THE WORK'], a: 38.0, b: 38.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ON THE TENT', 'OF MEETING'], a: 39.0, b: 40.35, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FINISHED'], a: 40.4, b: 41.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE ISRAELITES'], a: 41.45, b: 42.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['JUST AS THE LORD', 'COMMANDED MOSES'], a: 42.8, b: 45.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THEY BROUGHT', 'EVERYTHING'], a: 46.2, b: 47.05, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['TO MOSES'], a: 47.1, b: 48.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE TENT', 'THE ARK'], a: 48.3, b: 50.05, y: 300, size: 112, glow: 1, maxW: 980, stag: 0.72 },
  { l: ['THE TABLE', 'THE LAMPSTAND'], a: 49.5, b: 51.45, y: 540, size: 100, glow: 1, maxW: 980, stag: 0.66 },
  { l: ['THE ALTARS', 'THE BASIN'], a: 50.95, b: 52.85, y: 300, size: 104, glow: 1, maxW: 980, stag: 0.78 },
  { l: ['THE GARMENTS'], a: 52.35, b: 53.7, y: 540, size: 100, glow: 1, maxW: 980 },
  { l: ['MOSES INSPECTED', 'THE WORK'], a: 53.8, b: 55.75, y: 330, size: 96, glow: 1, maxW: 980, stag: 0.55 },
  { l: ['IT WAS DONE', 'JUST AS COMMANDED'], a: 55.9, b: 58.4, y: 330, size: 88, glow: 1, maxW: 980, stag: 0.6 },
  { l: ['AND MOSES', 'BLESSED THEM'], a: 58.55, b: 60.45, y: 330, size: 100, glow: 1, maxW: 980, stag: 0.6 },
  { l: ['AGAIN AND', 'AGAIN'], a: 62.55, b: 63.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE CHAPTER', 'SAYS IT'], a: 63.85, b: 65.25, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['JUST AS THE LORD', 'COMMANDED MOSES'], a: 65.35, b: 68.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THEY DID', 'THE WORK'], a: 69.25, b: 70.15, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AS IT WAS GIVEN'], a: 70.2, b: 71.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOSES LOOKED', 'OVER IT ALL'], a: 72.7, b: 74.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE BLESSED', 'THEM'], a: 75.0, b: 76.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FINISH WELL'], a: 77.45, b: 78.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BLESS THE', 'GOOD WORK'], a: 78.6, b: 80.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU SEE IN', 'OTHER PEOPLE'], a: 80.15, b: 82.2, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 89', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 39', 1.15, 2.3], ['EXODUS 39', 2.55, 3.65], ['EXODUS 39', 3.9, 4.55], ['EXODUS 39', 4.8, 7.4], ['EXODUS 39', 7.75, 8.65], ['EXODUS 39', 8.9, 10.0], ['EXODUS 39', 10.25, 11.1], ['EXODUS 39', 11.35, 12.4], ['EXODUS 39', 12.8, 13.85], ['EXODUS 39', 14.1, 14.9], ['EXODUS 39', 15.15, 16.45], ['EXODUS 39', 16.7, 18.2], ['EXODUS 39', 18.65, 19.25], ['EXODUS 39', 19.5, 20.2], ['EXODUS 39', 20.45, 21.55], ['EXODUS 39', 21.85, 23.1], ['EXODUS 39', 23.5, 25.0], ['EXODUS 39', 25.5, 26.45], ['EXODUS 39', 26.7, 27.35], ['EXODUS 39', 27.75, 28.55], ['EXODUS 39', 28.85, 29.55], ['EXODUS 39', 29.8, 30.9], ['EXODUS 39', 31.6, 32.1], ['EXODUS 39', 32.35, 32.75], ['EXODUS 39', 33.0, 33.45], ['EXODUS 39', 33.75, 34.7], ['EXODUS 39', 34.95, 35.8], ['EXODUS 39', 36.1, 37.7], ['EXODUS 39', 38.2, 38.95], ['EXODUS 39', 39.2, 40.35], ['EXODUS 39', 40.6, 41.35], ['EXODUS 39', 41.65, 42.75], ['EXODUS 39', 43.0, 45.3], ['EXODUS 39', 46.4, 47.05], ['EXODUS 39', 47.3, 48.2], ['EXODUS 39', 54.0, 55.75], ['EXODUS 39', 56.1, 58.4], ['EXODUS 39', 58.75, 60.45]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 39', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 68.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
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


