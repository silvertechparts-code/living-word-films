// The Living Word Films, Episode 96 - Leviticus 6. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world96.js';
import { makeReflect, RT } from './reflect96.js';
import { makeEnding, endingReady, drawEnding } from './end96.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs96.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 9.2, b1 14.3, b2 20.4, c1 29.2, c2 37.0, d1 46.3, d2 53.2, h1 62.5, h2 70.3, h3 75.6, h4 82.0, i 85.4
// phases of the world: 0-2.5 the LORD spoke (6:1) | 2.5-14.2 a man cheats his neighbor: what was left in his care, theft, force, a lie under oath about something found (6:2-3) | 14.2-19.1 he gives back what he took and adds a fifth on the day he admits his guilt (6:4-5) | 19.1-28.2 a ram without blemish as a guilt offering, the priest makes atonement, he is forgiven (6:6-7) | 28.2-35.4 the burnt offering stays on the altar all night until the morning and the fire is kept burning (6:9) | 35.4-45.6 in linen garments the priest takes up the ashes, changes clothes and carries them to a clean place outside the camp (6:10-11) | 45.6-52.4 every morning he adds wood, the fire shall not go out (6:12-13) | 52.4-62.9 the grain offering is most holy, baked without leaven, and the priests eat it in a holy place (6:14-16)
const S1 = [K(0.0, 0.0, P3(6.3, 12.5, 0.3), -80, 5, 1.8, { dy: 120 }), K(0.0, 1.4, P3(5.8, 12.3, 0.3), -85, 5, 1.4, { dy: 120 })];
const S2 = [K(1.3, 1.3, P3(3.85, 9.4, 0.3), 14, 8, 1.2, { dy: 140 }), K(1.3, 2.6, P3(3.9, 9.4, 0.3), 4, 8, 1.0, { dy: 140 })];
const S3 = [K(2.5, 2.5, P3(3.95, 11.9, 0.3), 15, 11, 1.42, { dy: 150 }), K(2.5, 4.5, P3(3.95, 11.9, 0.3), 22, 11, 1.3, { dy: 150 })];
const S4 = [K(4.4, 4.4, P3(3.95, 11.9, 0.3), -28, 6, 1.5, { dy: 170 }), K(4.4, 6.1, P3(3.95, 11.9, 0.3), -22, 6, 1.3, { dy: 170 })];
const S5 = [K(6.0, 6.0, P3(5.0, 12.4, 0.2), -75, 6, 0.85, { dy: 180 }), K(6.0, 7.3, P3(5.0, 12.4, 0.2), -68, 6, 0.7, { dy: 180 })];
const S6 = [K(7.2, 7.2, P3(3.9, 12.4, 0.25), 12, 6, 1.0, { dy: 170 }), K(7.2, 9.1, P3(3.9, 12.4, 0.25), 5, 6, 0.85, { dy: 170 })];
const S7 = [K(9.0, 9.0, P3(3.8, 11.9, 0.3), 52, 6, 1.05, { dy: 170 }), K(9.0, 11.0, P3(3.8, 11.9, 0.3), 42, 6, 0.85, { dy: 170 })];
const S8 = [K(10.9, 10.9, P3(2.9, 12.5, 0.15), -30, 14, 0.6, { dy: 200 }), K(10.9, 12.5, P3(2.8, 12.5, 0.12), -22, 14, 0.5, { dy: 200 })];
const S9 = [K(12.4, 12.4, P3(2.8, 12.5, 0.32), -5, 6, 0.6, { dy: 200 }), K(12.4, 14.3, P3(2.8, 12.5, 0.32), 6, 6, 0.5, { dy: 200 })];
const S10 = [K(14.2, 14.2, P3(3.95, 11.9, 0.3), -18, 7, 0.85, { dy: 170 }), K(14.2, 16.1, P3(3.95, 11.9, 0.3), -10, 7, 0.7, { dy: 170 })];
const S11 = [K(16.0, 16.0, P3(3.82, 11.9, 0.3), 0, 10, 0.75, { dy: 180 }), K(16.0, 17.5, P3(3.82, 11.9, 0.3), -8, 10, 0.62, { dy: 180 })];
const S12 = [K(17.4, 17.4, P3(3.95, 11.9, 0.3), 30, 6, 0.85, { dy: 170 }), K(17.4, 19.2, P3(3.95, 11.9, 0.3), 20, 6, 0.7, { dy: 170 })];
const S13 = [K(19.1, 19.1, P3(6.15, 12.35, 0.25), -60, 8, 1.3, { dy: 150 }), K(19.1, 21.1, P3(5.2, 11.35, 0.25), -55, 8, 1.1, { dy: 150 })];
const S14 = [K(21.0, 21.0, P3(5.25, 11.2, 0.22), -35, 10, 0.6, { dy: 180 }), K(21.0, 22.6, P3(5.25, 11.2, 0.22), -28, 10, 0.5, { dy: 180 })];
const S15 = [K(22.5, 22.5, P3(4.6, 10.9, 0.28), 22, 8, 1.0, { dy: 170 }), K(22.5, 24.3, P3(4.6, 10.9, 0.28), 14, 8, 0.85, { dy: 170 })];
const S16 = [K(24.2, 24.2, P3(4.3, 10.8, 0.3), -18, 8, 0.8, { dy: 190 }), K(24.2, 26.1, P3(4.3, 10.8, 0.3), -8, 8, 0.65, { dy: 190 })];
const S17 = [K(26.0, 26.0, P3(4.4, 11.0, 0.3), 8, 7, 1.0, { dy: 180 }), K(26.0, 28.3, P3(4.4, 11.0, 0.3), 0, 7, 0.85, { dy: 180 })];
const S18 = [K(28.2, 28.2, P3(4.0, 10.3, 0.4), 0, 9, 2.2, { dy: 110 }), K(28.2, 30.0, P3(4.0, 10.2, 0.5), 0, 9, 1.8, { dy: 110 })];
const S19 = [K(29.9, 29.9, P3(4.0, 10.15, 0.4), 14, 16, 0.65, { dy: 180 }), K(29.9, 32.0, P3(4.0, 10.15, 0.45), 8, 16, 0.55, { dy: 180 })];
const S20 = [K(31.9, 31.9, P3(4.0, 10.0, 0.9), 0, 3, 2.0, { dy: 90 }), K(31.9, 33.9, P3(4.0, 9.9, 1.1), 0, 3, 2.3, { dy: 90 })];
const S21 = [K(33.8, 33.8, P3(4.0, 10.15, 0.5), -22, 6, 0.6, { dy: 190 }), K(33.8, 35.5, P3(4.0, 10.15, 0.55), -14, 6, 0.5, { dy: 190 })];
const S22 = [K(35.4, 35.4, P3(4.0, 10.3, 0.5), -32, 8, 2.6, { dy: 110 }), K(35.4, 36.9, P3(4.0, 10.3, 0.5), -26, 8, 2.1, { dy: 110 })];
const S23 = [K(36.8, 36.8, P3(4.55, 10.5, 0.3), 28, 6, 0.7, { dy: 190 }), K(36.8, 38.4, P3(4.55, 10.5, 0.3), 20, 6, 0.6, { dy: 190 })];
const S24 = [K(38.3, 38.3, P3(4.4, 10.35, 0.32), 38, 12, 0.5, { dy: 200 }), K(38.3, 40.3, P3(4.4, 10.35, 0.32), 30, 12, 0.42, { dy: 200 })];
const S25 = [K(40.2, 40.2, P3(5.05, 10.55, 0.1), 28, 20, 0.4, { dy: 190 }), K(40.2, 42.0, P3(5.05, 10.55, 0.1), 20, 20, 0.34, { dy: 190 })];
const S26 = [K(41.9, 41.9, P3(3.9, 11.0, 0.3), -50, 6, 0.9, { dy: 160 }), K(41.9, 43.5, P3(2.9, 11.4, 0.3), -45, 6, 0.8, { dy: 160 })];
const S27 = [K(43.4, 43.4, P3(0.3, 11.0, 0.3), -80, 5, 1.9, { dy: 130 }), K(43.4, 45.7, P3(-0.7, 10.8, 0.3), -78, 5, 1.5, { dy: 130 })];
const S28 = [K(45.6, 45.6, P3(4.2, 10.3, 0.5), 8, 9, 2.0, { dy: 110 }), K(45.6, 47.3, P3(4.2, 10.2, 0.5), 4, 9, 1.7, { dy: 110 })];
const S29 = [K(47.2, 47.2, P3(4.35, 10.3, 0.35), 32, 8, 0.75, { dy: 190 }), K(47.2, 48.6, P3(4.35, 10.3, 0.35), 24, 8, 0.6, { dy: 190 })];
const S30 = [K(48.5, 48.5, P3(4.3, 10.2, 0.4), -25, 10, 1.1, { dy: 170 }), K(48.5, 50.4, P3(4.3, 10.2, 0.4), -16, 10, 0.9, { dy: 170 })];
const S31 = [K(50.3, 50.3, P3(4.0, 10.15, 0.5), -15, 6, 0.55, { dy: 150 }), K(50.3, 51.4, P3(4.0, 10.0, 0.8), -8, 10, 0.9, { dy: 150 }), K(50.3, 52.5, P3(4.0, 9.6, 1.1), 0, 12, 1.4, { dy: 150 })];
const S32 = [K(52.4, 52.4, P3(5.0, 10.55, 0.14), 28, 20, 0.5, { dy: 190 }), K(52.4, 55.6, P3(5.0, 10.55, 0.16), 18, 20, 0.38, { dy: 190 })];
const S33 = [K(55.5, 55.5, P3(5.0, 10.55, 0.1), 22, 28, 0.3, { dy: 200 }), K(55.5, 57.4, P3(5.0, 10.55, 0.1), 14, 28, 0.26, { dy: 200 })];
const S34 = [K(57.3, 57.3, P3(4.0, 10.0, 0.32), -10, 7, 1.9, { dy: 150 }), K(57.3, 59.1, P3(4.0, 10.0, 0.32), -4, 7, 1.6, { dy: 150 })];
const S35 = [K(59.0, 59.0, P3(4.0, 9.8, 0.55), 0, 10, 2.6, { dy: 110 }), K(59.0, 61.0, P3(4.0, 9.6, 0.6), 0, 10, 2.2, { dy: 110 })];
const S36 = [K(60.9, 60.9, P3(4.0, 10.0, 0.5), 0, 10, 1.6, { dy: 90 }), K(60.9, 61.9, P3(4.0, 9.6, 0.5), 0, 12, 2.4, { dy: 90 }), K(60.9, 62.9, P3(4.0, 9.2, 1.0), 0, 12, 2.8, { dy: 90 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('told', S2, { xin: 0 }), landShot('cheats', S3, { xin: 0 }), landShot('keeping', S4, { xin: 0 }), landShot('theft', S5, { xin: 0 }), landShot('force', S6, { xin: 0 }), landShot('lying', S7, { xin: 0 }), landShot('found', S8, { xin: 0 }), landShot('guilty', S9, { xin: 0 }), landShot('give', S10, { xin: 0 }), landShot('fifth', S11, { xin: 0 }), landShot('admits', S12, { xin: 0 }), landShot('brings', S13, { xin: 0 }), landShot('ram', S14, { xin: 0 }), landShot('offering', S15, { xin: 0 }), landShot('atone', S16, { xin: 0 }), landShot('forgiven', S17, { xin: 0 }), landShot('dusk', S18, { xin: 0 }), landShot('burnt', S19, { xin: 0 }), landShot('night', S20, { xin: 0 }), landShot('fire', S21, { xin: 0 }), landShot('first', S22, { xin: 0 }), landShot('linen', S23, { xin: 0 }), landShot('ashes', S24, { xin: 0 }), landShot('changes', S25, { xin: 0 }), landShot('carries', S26, { xin: 0 }), landShot('outside', S27, { xin: 0 }), landShot('morning', S28, { xin: 0 }), landShot('wood', S29, { xin: 0 }), landShot('altarfire', S30, { xin: 0 }), landShot('notout', S31, { xin: 0 }), landShot('grain', S32, { xin: 0 }), landShot('baked', S33, { xin: 0 }), landShot('eat', S34, { xin: 0 }), landShot('place', S35, { xin: 0 }), landShot('reach', S36, { xin: 0 }),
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
  { l: ['THE LORD', 'SPOKE'], a: 0.5, b: 1.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE CHEATS', 'HIS NEIGHBOR'], a: 2.95, b: 4.35, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WHAT WAS LEFT', 'IN HIS CARE'], a: 4.6, b: 6.0, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['BY THEFT'], a: 6.45, b: 7.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OR BY FORCE'], a: 7.5, b: 8.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LYING', 'UNDER OATH'], a: 9.55, b: 11.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SOMETHING', 'HE FOUND'], a: 11.3, b: 12.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE IS', 'GUILTY'], a: 12.5, b: 14.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HE MUST', 'GIVE BACK'], a: 14.6, b: 15.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND ADD', 'A FIFTH'], a: 16.3, b: 17.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE DAY HE', 'ADMITS HIS GUILT'], a: 18.05, b: 19.3, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['A RAM WITHOUT', 'BLEMISH'], a: 21.2, b: 22.7, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['A GUILT', 'OFFERING'], a: 22.8, b: 24.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIEST MAKES', 'ATONEMENT'], a: 24.4, b: 26.1, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['HE IS', 'FORGIVEN'], a: 26.55, b: 28.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE BURNT', 'OFFERING'], a: 29.95, b: 31.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ON THE ALTAR', 'ALL NIGHT'], a: 31.55, b: 33.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['UNTIL', 'THE MORNING'], a: 33.05, b: 34.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE FIRE IS', 'KEPT BURNING'], a: 34.3, b: 35.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN LINEN', 'GARMENTS'], a: 37.1, b: 38.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIEST TAKES', 'UP THE ASHES'], a: 38.3, b: 40.4, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['THEN CHANGES', 'CLOTHES'], a: 40.5, b: 41.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND CARRIES THEM', 'TO A CLEAN PLACE'], a: 41.9, b: 43.8, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['OUTSIDE', 'THE CAMP'], a: 43.9, b: 45.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['EVERY MORNING'], a: 46.25, b: 47.2, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['HE ADDS', 'WOOD'], a: 47.25, b: 48.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE FIRE SHALL', 'BE KEPT BURNING'], a: 48.7, b: 50.6, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['IT SHALL', 'NOT GO OUT'], a: 51.0, b: 52.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE GRAIN', 'OFFERING'], a: 53.25, b: 54.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOST HOLY'], a: 54.7, b: 55.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BAKED WITHOUT', 'LEAVEN'], a: 55.55, b: 57.3, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS', 'EAT IT'], a: 57.4, b: 58.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN A', 'HOLY PLACE'], a: 58.85, b: 60.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWO PARTS'], a: 63.35, b: 64.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MAKE IT RIGHT', 'WITH YOUR NEIGHBOR'], a: 64.65, b: 66.35, y: 330, size: 78, glow: 1, maxW: 980 },
  { l: ['KEEP THE FIRE', 'LIT BEFORE GOD'], a: 66.5, b: 68.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A FIFTH', 'WAS ADDED'], a: 70.4, b: 71.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AN HONEST REPAIR', 'NOT A MINIMUM'], a: 72.0, b: 74.3, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['A DEBT NEVER', 'REPAID'], a: 76.1, b: 77.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PRAYER', 'GONE COLD'], a: 78.3, b: 80.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['REPAY IT'], a: 82.05, b: 82.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['REKINDLE IT'], a: 82.85, b: 84.2, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 96', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 6', 0.7, 1.8], ['LEVITICUS 6', 3.15, 4.35], ['LEVITICUS 6', 4.8, 6.0], ['LEVITICUS 6', 6.65, 7.2], ['LEVITICUS 6', 7.7, 8.9], ['LEVITICUS 6', 9.75, 11.1], ['LEVITICUS 6', 11.5, 12.4], ['LEVITICUS 6', 12.7, 14.0], ['LEVITICUS 6', 14.8, 15.95], ['LEVITICUS 6', 16.5, 17.6], ['LEVITICUS 6', 18.25, 19.3], ['LEVITICUS 6', 21.4, 22.7], ['LEVITICUS 6', 23.0, 24.2], ['LEVITICUS 6', 24.6, 26.1], ['LEVITICUS 6', 26.75, 28.0], ['LEVITICUS 6', 30.15, 31.4], ['LEVITICUS 6', 31.75, 33.0], ['LEVITICUS 6', 33.25, 34.2], ['LEVITICUS 6', 34.5, 35.7], ['LEVITICUS 6', 37.3, 38.2], ['LEVITICUS 6', 38.5, 40.4], ['LEVITICUS 6', 40.7, 41.8], ['LEVITICUS 6', 42.1, 43.8], ['LEVITICUS 6', 44.1, 45.0], ['LEVITICUS 6', 46.45, 47.2], ['LEVITICUS 6', 47.45, 48.6], ['LEVITICUS 6', 48.9, 50.6], ['LEVITICUS 6', 51.2, 52.3], ['LEVITICUS 6', 53.45, 54.6], ['LEVITICUS 6', 54.9, 55.5], ['LEVITICUS 6', 55.75, 57.3], ['LEVITICUS 6', 57.6, 58.8], ['LEVITICUS 6', 59.05, 60.3]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 6', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


