// The Living Word Films, Episode 104 - Leviticus 14. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world104.js';
import { makeReflect, RT } from './reflect104.js';
import { makeEnding, endingReady, drawEnding } from './end104.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs104.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 8.9, b1 16.1, b2 27.0, c1 32.9, c2 40.8, d1 49.8, d2 55.9, h1 62.0, h2 67.5, h3 72.0, h4 78.4, i 85.4
// phases of the world: 0-2.45 the LORD gives the law (14:1) | 2.45-8.9 the healed man waits outside the camp and the priest goes out to him (14:1-3) | 8.9-16.1 the priest orders two live clean birds, cedar, scarlet yarn and hyssop (14:4) | 16.1-27.0 one bird is killed over fresh water, the living bird is dipped in the blood, the priest sprinkles him seven times (14:5-7) | 27.0-32.9 he is declared clean and the living bird flies into the open country (14:7) | 32.9-36.85 he washes, shaves and bathes and may enter the camp (14:8-9) | 36.85-40.8 he stays outside his tent seven days (14:8-9) | 40.8-49.8 on the eighth day he brings lambs, flour and oil and the priest puts blood and oil on his right ear, thumb and toe (14:10-18) | 49.8-55.9 a poor man brings one lamb and two birds (14:21-22) | 55.9-62.9 the priest makes atonement and he is clean (14:20, 14:31)
const S1 = [K(0.0, 0.0, P3(4.0, 9.6, 0.7), 0, 20, 3.4, { dy: 100 }), K(0.0, 1.4, P3(3.9, 10.0, 0.6), 0, 18, 2.7, { dy: 100 })];
const S2 = [K(1.3, 1.3, P3(3.75, 11.05, 0.45), -8, 8, 1.1, { dy: 165 }), K(1.3, 2.55, P3(3.75, 11.05, 0.45), -4, 8, 0.95, { dy: 165 })];
const S3 = [K(2.45, 2.45, P3(7.95, 10.85, 0.3), -50, 8, 0.85, { dy: 160 }), K(2.45, 4.65, P3(7.95, 10.85, 0.3), -44, 8, 0.72, { dy: 160 })];
const S4 = [K(4.55, 4.55, P3(4.3, 11.2, 0.35), 10, 8, 2.0, { dy: 140 }), K(4.55, 6.85, P3(6.0, 11.4, 0.35), 14, 8, 1.8, { dy: 140 })];
const S5 = [K(6.75, 6.75, P3(7.4, 11.0, 0.4), -28, 14, 1.9, { dy: 135 }), K(6.75, 9.0, P3(7.5, 11.0, 0.4), -22, 14, 1.7, { dy: 135 })];
const S6 = [K(8.9, 8.9, P3(7.55, 11.05, 0.35), -10, 8, 1.5, { dy: 145 }), K(8.9, 9.85, P3(7.55, 11.05, 0.35), -6, 8, 1.3, { dy: 145 })];
const S7 = [K(9.75, 9.75, P3(7.2, 11.12, 0.45), 50, 6, 0.75, { dy: 165 }), K(9.75, 10.65, P3(7.2, 11.12, 0.45), 45, 6, 0.65, { dy: 165 })];
const S8 = [K(10.55, 10.55, P3(7.0, 11.38, 0.17), 5, 12, 0.5, { dy: 150 }), K(10.55, 12.6, P3(7.0, 11.38, 0.17), 8, 12, 0.45, { dy: 150 })];
const S9 = [K(12.5, 12.5, P3(7.26, 11.51, 0.12), 0, 25, 0.42, { dy: 150 }), K(12.5, 13.5, P3(7.26, 11.51, 0.12), 4, 25, 0.36, { dy: 150 })];
const S10 = [K(13.4, 13.4, P3(7.4, 11.48, 0.1), 0, 28, 0.34, { dy: 150 }), K(13.4, 14.45, P3(7.4, 11.48, 0.1), -4, 28, 0.3, { dy: 150 })];
const S11 = [K(14.35, 14.35, P3(7.14, 11.51, 0.12), 0, 25, 0.36, { dy: 150 }), K(14.35, 16.2, P3(7.2, 11.5, 0.1), 0, 28, 0.6, { dy: 150 })];
const S12 = [K(16.1, 16.1, P3(7.1, 11.3, 0.3), 15, 10, 0.62, { dy: 150 }), K(16.1, 17.3, P3(7.1, 11.3, 0.3), 20, 10, 0.55, { dy: 150 })];
const S13 = [K(17.2, 17.2, P3(7.2, 11.36, 0.17), 10, 18, 0.5, { dy: 150 }), K(17.2, 18.9, P3(7.2, 11.36, 0.17), 14, 18, 0.44, { dy: 150 })];
const S14 = [K(18.8, 18.8, P3(7.2, 11.3, 0.3), 20, 10, 0.8, { dy: 150 }), K(18.8, 20.7, P3(7.2, 11.3, 0.3), 16, 10, 0.7, { dy: 150 })];
const S15 = [K(20.6, 20.6, P3(7.2, 11.3, 0.33), 20, 8, 0.46, { dy: 155 }), K(20.6, 23.0, P3(7.2, 11.3, 0.33), 15, 8, 0.4, { dy: 155 })];
const S16 = [K(22.9, 22.9, P3(7.2, 11.34, 0.2), 8, 16, 0.5, { dy: 150 }), K(22.9, 24.25, P3(7.2, 11.34, 0.2), 12, 16, 0.44, { dy: 150 })];
const S17 = [K(24.15, 24.15, P3(7.6, 11.05, 0.38), -60, 8, 1.0, { dy: 150 }), K(24.15, 25.4, P3(7.6, 11.05, 0.38), -55, 8, 0.9, { dy: 150 })];
const S18 = [K(25.3, 25.3, P3(7.5, 11.05, 0.4), 0, 10, 1.7, { dy: 140 }), K(25.3, 27.1, P3(7.5, 11.05, 0.4), 4, 10, 1.5, { dy: 140 })];
const S19 = [K(27.0, 27.0, P3(7.5, 11.05, 0.4), -20, 6, 1.2, { dy: 155 }), K(27.0, 28.8, P3(7.5, 11.05, 0.4), -14, 6, 1.0, { dy: 155 })];
const S20 = [K(28.7, 28.7, P3(7.4, 11.1, 0.3), 80, 8, 0.55, { dy: 155 }), K(28.7, 29.75, P3(7.4, 11.1, 0.3), 74, 8, 0.5, { dy: 155 })];
const S21 = [K(29.65, 29.65, P3(7.3, 11.0, 0.45), 60, 5, 0.9, { dy: 150 }), K(29.65, 30.7, P3(7.0, 10.8, 0.8), 58, 8, 1.3, { dy: 150 })];
const S22 = [K(30.6, 30.6, P3(6.3, 10.4, 1.2), 85, 8, 1.4, { dy: 130 }), K(30.6, 31.6, P3(4.7, 9.3, 1.9), 88, 10, 1.7, { dy: 130 }), K(30.6, 32.4, P3(2.4, 7.8, 2.6), 90, 12, 2.0, { dy: 130 }), K(30.6, 33.0, P3(-0.2, 6.2, 3.2), 92, 14, 2.4, { dy: 130 })];
const S23 = [K(32.9, 32.9, P3(7.8, 8.85, 0.2), 75, 16, 1.3, { dy: 150 }), K(32.9, 33.95, P3(7.8, 8.85, 0.2), 80, 16, 1.1, { dy: 150 })];
const S24 = [K(33.85, 33.85, P3(7.75, 8.9, 0.45), 70, 5, 0.5, { dy: 165 }), K(33.85, 34.65, P3(7.75, 8.9, 0.45), 76, 5, 0.45, { dy: 165 })];
const S25 = [K(34.55, 34.55, P3(8.0, 8.7, 0.3), 65, 12, 1.1, { dy: 150 }), K(34.55, 35.8, P3(8.0, 8.7, 0.3), 70, 12, 0.9, { dy: 150 })];
const S26 = [K(35.7, 35.7, P3(7.6, 9.3, 0.3), 20, 8, 1.8, { dy: 140 }), K(35.7, 36.95, P3(7.1, 10.1, 0.3), 20, 8, 1.6, { dy: 140 })];
const S27 = [K(36.85, 36.85, P3(7.0, 10.3, 0.25), 5, 8, 1.1, { dy: 150 }), K(36.85, 38.3, P3(7.0, 10.3, 0.25), 9, 8, 0.95, { dy: 150 })];
const S28 = [K(38.2, 38.2, P3(7.0, 10.6, 0.25), 0, 10, 1.6, { dy: 140 }), K(38.2, 40.9, P3(6.9, 10.6, 0.25), 4, 12, 2.2, { dy: 140 })];
const S29 = [K(40.8, 40.8, P3(5.5, 10.3, 0.5), 10, 14, 4.5, { dy: 120 }), K(40.8, 41.75, P3(5.4, 10.4, 0.5), 8, 12, 3.8, { dy: 120 })];
const S30 = [K(41.65, 41.65, P3(6.6, 11.0, 0.3), 5, 8, 1.8, { dy: 140 }), K(41.65, 42.75, P3(5.9, 11.25, 0.3), 8, 8, 1.6, { dy: 140 })];
const S31 = [K(42.65, 42.65, P3(5.8, 11.27, 0.3), -75, 10, 0.5, { dy: 150 }), K(42.65, 43.6, P3(5.0, 11.26, 0.3), -72, 10, 0.46, { dy: 150 })];
const S32 = [K(43.5, 43.5, P3(5.0, 11.25, 0.3), -75, 10, 0.46, { dy: 150 }), K(43.5, 44.45, P3(4.4, 11.17, 0.3), -70, 10, 0.42, { dy: 150 })];
const S33 = [K(44.35, 44.35, P3(3.95, 11.1, 0.38), 0, 8, 1.1, { dy: 150 }), K(44.35, 45.35, P3(3.95, 11.1, 0.38), 4, 8, 0.9, { dy: 150 })];
const S34 = [K(45.25, 45.25, P3(3.95, 11.05, 0.32), 20, 12, 0.46, { dy: 155 }), K(45.25, 46.4, P3(3.95, 11.05, 0.32), 14, 12, 0.4, { dy: 155 })];
const S35 = [K(46.3, 46.3, P3(4.1, 11.12, 0.49), -62, 4, 0.5, { dy: 165 }), K(46.3, 47.5, P3(4.1, 11.12, 0.49), -56, 4, 0.44, { dy: 165 })];
const S36 = [K(47.4, 47.4, P3(4.0, 11.15, 0.28), -50, 12, 0.42, { dy: 155 }), K(47.4, 48.1, P3(4.0, 11.15, 0.28), -44, 12, 0.38, { dy: 155 })];
const S37 = [K(48.0, 48.0, P3(4.07, 11.24, 0.03), -40, 20, 0.46, { dy: 150 }), K(48.0, 49.9, P3(4.07, 11.24, 0.03), -34, 20, 0.4, { dy: 150 })];
const S38 = [K(49.8, 49.8, P3(6.0, 11.9, 0.3), 0, 13, 1.4, { dy: 145 }), K(49.8, 51.1, P3(5.6, 11.75, 0.3), 4, 13, 1.25, { dy: 145 })];
const S39 = [K(51.0, 51.0, P3(5.5, 11.7, 0.3), 15, 13, 1.25, { dy: 145 }), K(51.0, 52.5, P3(5.0, 11.5, 0.3), 12, 13, 1.1, { dy: 145 })];
const S40 = [K(52.4, 52.4, P3(4.6, 11.35, 0.32), -55, 8, 0.5, { dy: 150 }), K(52.4, 54.4, P3(4.55, 11.32, 0.32), -50, 8, 0.46, { dy: 150 })];
const S41 = [K(54.3, 54.3, P3(4.3, 11.2, 0.35), -45, 8, 1.3, { dy: 150 }), K(54.3, 56.0, P3(4.3, 11.2, 0.35), -40, 8, 1.1, { dy: 150 })];
const S42 = [K(55.9, 55.9, P3(4.2, 11.2, 0.38), -45, 3, 1.1, { dy: 160 }), K(55.9, 58.6, P3(4.2, 11.2, 0.38), -40, 3, 0.9, { dy: 160 })];
const S43 = [K(58.5, 58.5, P3(4.5, 11.3, 0.4), -30, 6, 1.0, { dy: 160 }), K(58.5, 59.8, P3(4.5, 11.3, 0.4), -26, 6, 0.8, { dy: 160 })];
const S44 = [K(59.7, 59.7, P3(4.6, 11.2, 0.4), -92, 20, 3.0, { dy: 130 }), K(59.7, 62.9, P3(4.7, 11.0, 0.5), -100, 24, 4.8, { dy: 130 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('lord', S1, { xin: 0 }), landShot('law', S2, { xin: 0 }), landShot('healed', S3, { xin: 0 }), landShot('priest', S4, { xin: 0 }), landShot('outside', S5, { xin: 0 }), landShot('ifhealed', S6, { xin: 0 }), landShot('orders', S7, { xin: 0 }), landShot('birds', S8, { xin: 0 }), landShot('cedar', S9, { xin: 0 }), landShot('yarn', S10, { xin: 0 }), landShot('hyssop', S11, { xin: 0 }), landShot('onebird', S12, { xin: 0 }), landShot('killed', S13, { xin: 0 }), landShot('dips', S14, { xin: 0 }), landShot('bundle', S15, { xin: 0 }), landShot('blood', S16, { xin: 0 }), landShot('sprinkles', S17, { xin: 0 }), landShot('seven', S18, { xin: 0 }), landShot('declares', S19, { xin: 0 }), landShot('lets', S20, { xin: 0 }), landShot('fly', S21, { xin: 0 }), landShot('open', S22, { xin: 0 }), landShot('washes', S23, { xin: 0 }), landShot('shaves', S24, { xin: 0 }), landShot('bathes', S25, { xin: 0 }), landShot('enters', S26, { xin: 0 }), landShot('stay', S27, { xin: 0 }), landShot('sevendays', S28, { xin: 0 }), landShot('eighth', S29, { xin: 0 }), landShot('lambs', S30, { xin: 0 }), landShot('flour', S31, { xin: 0 }), landShot('oil', S32, { xin: 0 }), landShot('puts', S33, { xin: 0 }), landShot('bloodoil', S34, { xin: 0 }), landShot('ear', S35, { xin: 0 }), landShot('thumb', S36, { xin: 0 }), landShot('toe', S37, { xin: 0 }), landShot('poor', S38, { xin: 0 }), landShot('lamb1', S39, { xin: 0 }), landShot('doves', S40, { xin: 0 }), landShot('instead', S41, { xin: 0 }), landShot('atone', S42, { xin: 0 }), landShot('clean', S43, { xin: 0 }), landShot('end', S44, { xin: 0 }),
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
  { l: ['THE LAW'], a: 1.45, b: 2.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A SKIN', 'DISEASE'], a: 2.55, b: 3.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['IS HEALED'], a: 3.6, b: 4.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIEST', 'GOES OUT'], a: 4.8, b: 6.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OUTSIDE', 'THE CAMP'], a: 6.9, b: 8.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['IF HE IS', 'HEALED'], a: 8.95, b: 9.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWO LIVE', 'CLEAN BIRDS'], a: 10.6, b: 12.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['CEDAR'], a: 12.7, b: 13.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SCARLET', 'YARN'], a: 13.5, b: 14.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HYSSOP'], a: 14.65, b: 15.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ONE BIRD', 'IS KILLED'], a: 16.15, b: 17.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FRESH WATER'], a: 17.5, b: 18.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DIPS THE', 'LIVE BIRD'], a: 19.3, b: 20.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CEDAR, YARN', 'AND HYSSOP'], a: 20.9, b: 22.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN THE BLOOD'], a: 23.3, b: 24.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SPRINKLES', 'HIM'], a: 24.2, b: 24.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SEVEN TIMES'], a: 24.9, b: 26.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DECLARED', 'CLEAN'], a: 27.15, b: 28.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LIVING', 'BIRD'], a: 29.3, b: 30.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['INTO THE', 'OPEN COUNTRY'], a: 30.55, b: 32.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['HE WASHES'], a: 33.05, b: 33.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SHAVES'], a: 33.9, b: 34.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BATHES'], a: 34.68, b: 35.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ENTERS', 'THE CAMP'], a: 35.9, b: 36.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OUTSIDE', 'HIS TENT'], a: 37.6, b: 38.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SEVEN DAYS'], a: 38.8, b: 40.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE EIGHTH', 'DAY'], a: 41.0, b: 41.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LAMBS'], a: 42.1, b: 42.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FLOUR'], a: 42.78, b: 43.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OIL'], a: 43.6, b: 44.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BLOOD', 'AND OIL'], a: 45.3, b: 46.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['RIGHT EAR'], a: 46.55, b: 47.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THUMB'], a: 47.55, b: 48.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TOE'], a: 48.15, b: 49.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['IF HE IS', 'POOR'], a: 49.85, b: 50.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ONE LAMB'], a: 51.65, b: 52.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWO TURTLEDOVES', 'OR PIGEONS'], a: 52.5, b: 54.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ATONEMENT'], a: 56.8, b: 58.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE IS', 'CLEAN'], a: 58.2, b: 59.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WHEN A PERSON', 'WAS HEALED'], a: 62.1, b: 63.9, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['A CEREMONY'], a: 64.55, b: 65.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WELCOME', 'THEM BACK'], a: 65.4, b: 66.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE PRIEST', 'WENT OUT'], a: 67.7, b: 69.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OUTSIDE', 'THE CAMP'], a: 69.6, b: 70.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FAR FROM', 'FAMILY'], a: 74.0, b: 75.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FRIENDS', 'OR CHURCH'], a: 75.6, b: 77.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GO OUT', 'TO MEET THEM'], a: 78.45, b: 79.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WELCOME', 'THEM HOME'], a: 80.0, b: 81.9, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 104', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 14', 1.65, 2.2], ['LEVITICUS 14', 2.75, 3.5], ['LEVITICUS 14', 3.8, 4.5], ['LEVITICUS 14', 5.0, 6.4], ['LEVITICUS 14', 7.1, 8.4], ['LEVITICUS 14', 9.15, 9.75], ['LEVITICUS 14', 10.8, 12.2], ['LEVITICUS 14', 12.9, 13.3], ['LEVITICUS 14', 13.7, 14.4], ['LEVITICUS 14', 14.85, 15.7], ['LEVITICUS 14', 16.35, 17.4], ['LEVITICUS 14', 17.7, 18.6], ['LEVITICUS 14', 19.5, 20.6], ['LEVITICUS 14', 21.1, 22.95], ['LEVITICUS 14', 23.5, 24.1], ['LEVITICUS 14', 24.4, 24.85], ['LEVITICUS 14', 25.1, 26.6], ['LEVITICUS 14', 27.35, 28.4], ['LEVITICUS 14', 29.5, 30.2], ['LEVITICUS 14', 30.75, 32.5], ['LEVITICUS 14', 33.25, 33.8], ['LEVITICUS 14', 34.1, 34.5], ['LEVITICUS 14', 34.88, 35.4], ['LEVITICUS 14', 36.1, 36.8], ['LEVITICUS 14', 37.8, 38.7], ['LEVITICUS 14', 39.0, 40.4], ['LEVITICUS 14', 41.2, 41.65], ['LEVITICUS 14', 42.3, 42.7], ['LEVITICUS 14', 42.98, 43.4], ['LEVITICUS 14', 43.8, 44.3], ['LEVITICUS 14', 45.5, 46.3], ['LEVITICUS 14', 46.75, 47.35], ['LEVITICUS 14', 47.75, 48.0], ['LEVITICUS 14', 48.35, 49.2], ['LEVITICUS 14', 50.05, 50.9], ['LEVITICUS 14', 51.85, 52.35], ['LEVITICUS 14', 52.7, 54.2], ['LEVITICUS 14', 57.0, 58.0], ['LEVITICUS 14', 58.4, 59.5]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 14', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


