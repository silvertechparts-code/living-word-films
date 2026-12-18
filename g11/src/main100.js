// The Living Word Films, Episode 100 - Leviticus 10. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world100.js';
import { makeReflect, RT } from './reflect100.js';
import { makeEnding, endingReady, drawEnding } from './end100.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs100.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 10.6, b1 16.4, b2 24.0, c1 28.2, c2 37.4, d1 48.9, d2 54.1, h1 62.5, h2 70.3, h3 76.3, h4 80.4, i 85.4
// phases of the world: 0-9.75 Nadab and Abihu take censers with fire and incense and offer unholy fire before the LORD (10:1) | 9.75-16.3 fire comes out from the LORD and consumes them and they die before the LORD (10:2) | 16.3-28.2 Moses tells Aaron what the LORD meant; Aaron is silent (10:3) | 28.2-36.45 their cousins carry the bodies out of the camp; Aaron and his sons may not show mourning, but all Israel may mourn (10:4-6) | 36.45-48.9 the LORD speaks to Aaron: no wine or strong drink, to tell the holy from the common and the clean from the unclean (10:8-10) | 48.9-54.0 teach the Israelites the laws (10:11) | 54.0-62.9 Moses questions how the sin offering was handled; Aaron answers and Moses accepts it (10:16-20)
const S1 = [K(0.0, 0.0, P3(3.5, 10.6, 0.4), 30, 8, 1.6, { dy: 165 }), K(0.0, 1.35, P3(3.1, 10.95, 0.45), 18, 8, 1.0, { dy: 165 })];
const S2 = [K(1.25, 1.25, P3(2.6, 11.0, 0.45), 30, 8, 1.0, { dy: 165 }), K(1.25, 2.3, P3(2.65, 11.0, 0.45), 20, 8, 0.85, { dy: 165 })];
const S3 = [K(2.2, 2.2, P3(3.5, 11.05, 0.45), 45, 8, 1.6, { dy: 150 }), K(2.2, 3.6, P3(3.4, 11.05, 0.45), 35, 8, 1.35, { dy: 150 })];
const S4 = [K(3.5, 3.5, P3(2.8, 10.95, 0.35), 22, 8, 1.2, { dy: 160 }), K(3.5, 4.8, P3(2.85, 10.95, 0.35), 14, 8, 1.0, { dy: 160 })];
const S5 = [K(4.7, 4.7, P3(3.05, 10.95, 0.3), 15, 8, 0.65, { dy: 175 }), K(4.7, 5.5, P3(3.05, 10.95, 0.3), 8, 8, 0.55, { dy: 175 })];
const S6 = [K(5.4, 5.4, P3(2.85, 10.95, 0.55), 10, 6, 1.1, { dy: 160 }), K(5.4, 6.8, P3(2.9, 10.95, 0.6), 0, 8, 1.45, { dy: 160 })];
const S7 = [K(6.7, 6.7, P3(3.3, 10.2, 0.3), 2, 10, 2.0, { dy: 140 }), K(6.7, 7.65, P3(3.4, 9.9, 0.3), 0, 10, 1.6, { dy: 140 })];
const S8 = [K(7.55, 7.55, P3(3.4, 9.55, 0.5), 8, 12, 1.9, { dy: 130 }), K(7.55, 8.25, P3(3.4, 9.55, 0.5), 2, 12, 1.7, { dy: 130 })];
const S9 = [K(8.15, 8.15, P3(3.4, 9.55, 0.4), -15, 8, 1.3, { dy: 150 }), K(8.15, 9.85, P3(3.4, 9.55, 0.4), -8, 8, 1.1, { dy: 150 })];
const S10 = [K(9.75, 9.75, P3(3.5, 9.9, 0.5), 0, 14, 2.6, { dy: 120 }), K(9.75, 10.7, P3(3.5, 9.9, 0.5), 0, 14, 2.3, { dy: 120 })];
const S11 = [K(10.6, 10.6, P3(3.4, 9.55, 0.35), 10, 8, 1.55, { dy: 150 }), K(10.6, 12.4, P3(3.45, 9.55, 0.35), 20, 8, 1.4, { dy: 150 })];
const S12 = [K(12.3, 12.3, P3(3.4, 9.55, 0.3), 15, 12, 1.2, { dy: 150 }), K(12.3, 13.8, P3(3.4, 9.55, 0.3), 22, 14, 1.4, { dy: 150 })];
const S13 = [K(13.7, 13.7, P3(3.3, 10.0, 0.3), -30, 14, 2.4, { dy: 120 }), K(13.7, 16.4, P3(3.3, 10.0, 0.3), -22, 14, 2.0, { dy: 120 })];
const S14 = [K(16.3, 16.3, P3(3.2, 10.95, 0.45), 40, 8, 1.1, { dy: 165 }), K(16.3, 17.5, P3(3.25, 10.95, 0.45), 30, 8, 0.95, { dy: 165 })];
const S15 = [K(17.4, 17.4, P3(3.75, 11.05, 0.45), -50, 8, 0.9, { dy: 175 }), K(17.4, 18.1, P3(3.75, 11.05, 0.45), -42, 8, 0.8, { dy: 175 })];
const S16 = [K(18.0, 18.0, P3(3.5, 11.0, 0.4), 5, 8, 1.5, { dy: 155 }), K(18.0, 20.3, P3(3.5, 11.0, 0.4), -5, 8, 1.3, { dy: 155 })];
const S17 = [K(20.2, 20.2, P3(3.6, 10.4, 0.5), 20, 22, 2.8, { dy: 115 }), K(20.2, 22.3, P3(3.6, 10.4, 0.5), 14, 22, 2.5, { dy: 115 })];
const S18 = [K(22.2, 22.2, P3(4.0, 8.9, 0.7), 0, 12, 2.6, { dy: 105 }), K(22.2, 24.0, P3(4.0, 8.7, 0.8), 0, 18, 2.2, { dy: 105 })];
const S19 = [K(23.9, 23.9, P3(3.75, 11.05, 0.5), -45, 6, 1.0, { dy: 195 }), K(23.9, 26.7, P3(3.75, 11.05, 0.5), -30, 6, 0.6, { dy: 195 })];
const S20 = [K(26.6, 26.6, P3(3.6, 10.8, 0.4), 50, 26, 3.0, { dy: 115 }), K(26.6, 28.3, P3(3.6, 10.8, 0.4), 42, 26, 2.8, { dy: 115 })];
const S21 = [K(28.2, 28.2, P3(3.4, 10.0, 0.35), 40, 8, 1.4, { dy: 150 }), K(28.2, 29.4, P3(3.4, 10.0, 0.35), 34, 8, 1.2, { dy: 150 })];
const S22 = [K(29.3, 29.3, P3(3.3, 10.1, 0.35), 35, 8, 1.1, { dy: 155 }), K(29.3, 30.3, P3(3.0, 10.3, 0.35), 25, 8, 1.2, { dy: 155 })];
const S23 = [K(30.2, 30.2, P3(2.0, 10.6, 0.35), 50, 8, 2.0, { dy: 140 }), K(30.2, 31.4, P3(1.2, 10.8, 0.35), 55, 8, 2.0, { dy: 140 })];
const S24 = [K(31.3, 31.3, P3(4.0, 11.15, 0.45), 10, 8, 1.5, { dy: 150 }), K(31.3, 33.7, P3(3.95, 11.15, 0.45), 5, 8, 1.3, { dy: 150 })];
const S25 = [K(33.6, 33.6, P3(3.9, 11.1, 0.45), 6, 8, 1.1, { dy: 165 }), K(33.6, 34.7, P3(3.9, 11.1, 0.45), 0, 8, 1.0, { dy: 165 })];
const S26 = [K(34.6, 34.6, P3(3.6, 12.5, 0.35), -72, 12, 2.8, { dy: 125 }), K(34.6, 36.55, P3(3.8, 12.5, 0.35), -64, 12, 2.5, { dy: 125 })];
const S27 = [K(36.45, 36.45, P3(3.8, 9.6, 0.55), 5, 10, 2.2, { dy: 125 }), K(36.45, 38.7, P3(3.8, 9.6, 0.55), 0, 10, 1.8, { dy: 125 })];
const S28 = [K(38.6, 38.6, P3(3.62, 10.1, 0.45), -60, 6, 0.9, { dy: 175 }), K(38.6, 40.0, P3(3.62, 10.1, 0.45), -55, 6, 0.8, { dy: 175 })];
const S29 = [K(39.9, 39.9, P3(3.4, 10.2, 0.2), 30, 18, 1.1, { dy: 150 }), K(39.9, 42.6, P3(3.45, 10.2, 0.25), 20, 16, 0.95, { dy: 150 })];
const S30 = [K(42.5, 42.5, P3(3.8, 9.7, 0.5), 0, 8, 1.5, { dy: 150 }), K(42.5, 44.0, P3(3.8, 9.65, 0.5), 0, 8, 1.3, { dy: 150 })];
const S31 = [K(43.9, 43.9, P3(4.0, 8.8, 0.7), 8, 16, 2.0, { dy: 115 }), K(43.9, 45.2, P3(4.0, 8.8, 0.7), 4, 16, 1.7, { dy: 115 })];
const S32 = [K(45.1, 45.1, P3(3.0, 10.0, 0.3), 60, 24, 3.2, { dy: 115 }), K(45.1, 46.25, P3(3.0, 10.0, 0.3), 52, 24, 3.0, { dy: 115 })];
const S33 = [K(46.15, 46.15, P3(4.0, 9.62, 0.35), -30, 22, 1.0, { dy: 150 }), K(46.15, 47.2, P3(4.0, 9.62, 0.35), -22, 22, 0.9, { dy: 150 })];
const S34 = [K(47.1, 47.1, P3(-1.5, 10.8, 0.2), 60, 12, 2.5, { dy: 120 }), K(47.1, 49.0, P3(-1.5, 10.8, 0.2), 52, 12, 2.7, { dy: 120 })];
const S35 = [K(48.9, 48.9, P3(3.6, 11.6, 0.45), -50, 10, 2.2, { dy: 140 }), K(48.9, 50.8, P3(3.6, 11.6, 0.45), -42, 10, 1.9, { dy: 140 })];
const S36 = [K(50.7, 50.7, P3(3.78, 9.42, 0.5), 20, 8, 1.4, { dy: 150 }), K(50.7, 52.4, P3(3.78, 9.42, 0.5), 14, 8, 1.2, { dy: 150 })];
const S37 = [K(52.3, 52.3, P3(3.78, 9.42, 0.55), 5, 6, 0.9, { dy: 175 }), K(52.3, 54.1, P3(3.78, 9.42, 0.55), 0, 6, 0.8, { dy: 175 })];
const S38 = [K(54.0, 54.0, P3(3.6, 10.8, 0.4), 25, 34, 3.0, { dy: 110 }), K(54.0, 55.1, P3(3.6, 10.8, 0.4), 20, 34, 2.8, { dy: 110 })];
const S39 = [K(55.0, 55.0, P3(3.2, 10.95, 0.45), 50, 8, 0.95, { dy: 170 }), K(55.0, 56.0, P3(3.2, 10.95, 0.45), 44, 8, 0.85, { dy: 170 })];
const S40 = [K(55.9, 55.9, P3(4.0, 10.15, 0.4), -25, 14, 1.2, { dy: 160 }), K(55.9, 58.4, P3(4.0, 10.15, 0.4), -18, 14, 1.0, { dy: 160 })];
const S41 = [K(58.3, 58.3, P3(3.75, 11.05, 0.45), -45, 6, 0.9, { dy: 175 }), K(58.3, 59.8, P3(3.75, 11.05, 0.45), -38, 6, 0.8, { dy: 175 })];
const S42 = [K(59.7, 59.7, P3(3.2, 10.95, 0.45), 45, 8, 0.9, { dy: 175 }), K(59.7, 61.0, P3(3.2, 10.95, 0.45), 40, 8, 0.85, { dy: 175 })];
const S43 = [K(60.9, 60.9, P3(3.5, 11.0, 0.45), 0, 8, 1.5, { dy: 140 }), K(60.9, 62.9, P3(3.5, 11.0, 0.45), -4, 10, 1.9, { dy: 140 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('abihu', S2, { xin: 0 }), landShot('sons', S3, { xin: 0 }), landShot('took', S4, { xin: 0 }), landShot('fire', S5, { xin: 0 }), landShot('incense', S6, { xin: 0 }), landShot('offered', S7, { xin: 0 }), landShot('lord', S8, { xin: 0 }), landShot('strange', S9, { xin: 0 }), landShot('pause', S10, { xin: 0 }), landShot('fireL', S11, { xin: 0 }), landShot('consumed', S12, { xin: 0 }), landShot('died', S13, { xin: 0 }), landShot('moses', S14, { xin: 0 }), landShot('aaron', S15, { xin: 0 }), landShot('meant', S16, { xin: 0 }), landShot('near', S17, { xin: 0 }), landShot('holy', S18, { xin: 0 }), landShot('silent', S19, { xin: 0 }), landShot('still', S20, { xin: 0 }), landShot('cousins', S21, { xin: 0 }), landShot('carried', S22, { xin: 0 }), landShot('camp', S23, { xin: 0 }), landShot('aaron3', S24, { xin: 0 }), landShot('mourning', S25, { xin: 0 }), landShot('israel', S26, { xin: 0 }), landShot('spoke', S27, { xin: 0 }), landShot('aaron4', S28, { xin: 0 }), landShot('wine', S29, { xin: 0 }), landShot('tent', S30, { xin: 0 }), landShot('holy2', S31, { xin: 0 }), landShot('common', S32, { xin: 0 }), landShot('clean', S33, { xin: 0 }), landShot('unclean', S34, { xin: 0 }), landShot('teach', S35, { xin: 0 }), landShot('laws', S36, { xin: 0 }), landShot('moses3', S37, { xin: 0 }), landShot('later', S38, { xin: 0 }), landShot('questioned', S39, { xin: 0 }), landShot('sin', S40, { xin: 0 }), landShot('aaron5', S41, { xin: 0 }), landShot('moses4', S42, { xin: 0 }), landShot('accepted', S43, { xin: 0 }),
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
  { l: ['NADAB'], a: 0.55, b: 1.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND ABIHU'], a: 1.25, b: 2.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ["AARON'S SONS"], a: 2.2, b: 3.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['EACH TOOK', 'A CENSER'], a: 3.55, b: 4.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FIRE AND', 'INCENSE'], a: 4.75, b: 6.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND OFFERED'], a: 6.75, b: 7.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BEFORE', 'THE LORD'], a: 7.6, b: 8.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A FIRE HE HAD', 'NOT COMMANDED'], a: 8.2, b: 9.7, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['FIRE CAME OUT', 'FROM THE LORD'], a: 10.65, b: 12.3, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['AND CONSUMED', 'THEM'], a: 12.35, b: 13.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THEY DIED', 'BEFORE THE LORD'], a: 13.75, b: 15.45, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MOSES TOLD', 'AARON'], a: 16.45, b: 17.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THIS IS WHAT', 'THE LORD MEANT'], a: 18.05, b: 20.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AMONG THOSE', 'NEAR ME'], a: 20.3, b: 22.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['I WILL BE', 'SHOWN HOLY'], a: 22.2, b: 23.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND AARON', 'WAS SILENT'], a: 24.0, b: 26.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THEIR COUSINS'], a: 28.3, b: 28.95, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['CARRIED THE', 'BODIES'], a: 28.98, b: 30.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OUT OF', 'THE CAMP'], a: 30.25, b: 31.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 31.4, b: 32.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NOT TO SHOW', 'MOURNING'], a: 32.7, b: 34.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BUT ALL ISRAEL', 'COULD MOURN'], a: 34.65, b: 36.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THEN THE LORD', 'SPOKE TO AARON'], a: 37.45, b: 39.5, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['NO WINE OR', 'STRONG DRINK'], a: 39.65, b: 42.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WHEN YOU ENTER', 'THE TENT'], a: 42.1, b: 43.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE HOLY'], a: 43.95, b: 45.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE COMMON'], a: 45.1, b: 46.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE CLEAN'], a: 46.15, b: 47.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE UNCLEAN'], a: 47.15, b: 48.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TEACH THE', 'ISRAELITES'], a: 48.95, b: 50.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ALL THE LAWS'], a: 50.7, b: 52.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THROUGH MOSES'], a: 52.3, b: 53.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['LATER'], a: 54.15, b: 54.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['MOSES', 'QUESTIONED'], a: 54.65, b: 55.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE SIN', 'OFFERING'], a: 55.95, b: 57.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HOW IT WAS', 'HANDLED'], a: 57.15, b: 58.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON', 'ANSWERED'], a: 58.4, b: 59.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOSES', 'ACCEPTED IT'], a: 59.8, b: 61.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE HARDEST', 'CHAPTERS'], a: 63.3, b: 64.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD IS HOLY'], a: 65.25, b: 66.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NEARNESS IS', 'NOT CASUAL'], a: 66.95, b: 69.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A FATHER WHO', 'LOST TWO SONS'], a: 71.2, b: 73.0, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['HE IS SILENT'], a: 73.45, b: 74.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE LORD SPOKE', 'TO AARON'], a: 76.75, b: 78.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HIMSELF'], a: 78.15, b: 78.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHEN WORDS', 'FAIL'], a: 80.5, b: 81.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['STAY NEAR', 'HIM'], a: 81.45, b: 82.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE STILL', 'SPEAKS'], a: 82.55, b: 84.6, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 100', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 10', 0.75, 1.2], ['LEVITICUS 10', 1.45, 2.1], ['LEVITICUS 10', 2.4, 3.4], ['LEVITICUS 10', 3.75, 4.65], ['LEVITICUS 10', 4.95, 6.6], ['LEVITICUS 10', 6.95, 7.5], ['LEVITICUS 10', 7.8, 8.15], ['LEVITICUS 10', 8.4, 9.7], ['LEVITICUS 10', 10.85, 12.3], ['LEVITICUS 10', 12.55, 13.65], ['LEVITICUS 10', 13.95, 15.45], ['LEVITICUS 10', 16.65, 17.95], ['LEVITICUS 10', 18.25, 20.1], ['LEVITICUS 10', 20.5, 22.1], ['LEVITICUS 10', 22.4, 23.4], ['LEVITICUS 10', 24.2, 26.3], ['LEVITICUS 10', 28.5, 28.95], ['LEVITICUS 10', 29.18, 30.2], ['LEVITICUS 10', 30.45, 31.3], ['LEVITICUS 10', 31.6, 32.6], ['LEVITICUS 10', 32.9, 34.55], ['LEVITICUS 10', 34.85, 36.4], ['LEVITICUS 10', 37.65, 39.5], ['LEVITICUS 10', 39.85, 42.0], ['LEVITICUS 10', 42.3, 43.8], ['LEVITICUS 10', 44.15, 45.0], ['LEVITICUS 10', 45.3, 46.1], ['LEVITICUS 10', 46.35, 47.1], ['LEVITICUS 10', 47.35, 48.7], ['LEVITICUS 10', 49.15, 50.65], ['LEVITICUS 10', 50.9, 52.2], ['LEVITICUS 10', 52.5, 53.5], ['LEVITICUS 10', 54.35, 54.6], ['LEVITICUS 10', 54.85, 55.85], ['LEVITICUS 10', 56.15, 57.1], ['LEVITICUS 10', 57.35, 58.3], ['LEVITICUS 10', 58.6, 59.7], ['LEVITICUS 10', 60.0, 61.3]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 10', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


