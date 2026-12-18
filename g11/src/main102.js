// The Living Word Films, Episode 102 - Leviticus 12. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world102.js';
import { makeReflect, RT } from './reflect102.js';
import { makeEnding, endingReady, drawEnding } from './end102.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs102.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 6.1, b1 12.4, b2 16.2, c1 27.2, c2 33.6, d1 47.0, d2 51.6, h1 62.0, h2 67.4, h3 72.0, h4 78.6, i 85.4
// phases of the world: 0-3.7 the LORD tells Moses to speak to the Israelites (12:1-2) | 3.7-12.3 a woman who bears a son is unclean seven days, as in her monthly period (12:2) | 12.3-16.1 on the eighth day the boy is circumcised (12:3) | 16.1-26.9 thirty-three more days of purification, nothing holy and not the sanctuary until the days are complete (12:4) | 26.9-33.3 for a daughter the times are doubled: two weeks, then sixty-six days (12:5) | 33.3-46.9 the days are complete: a yearling lamb, a pigeon or a turtledove, to the priest at the entrance of the tent of meeting (12:6) | 46.9-51.4 the priest makes atonement for her and she is clean (12:7) | 51.4-60.0 a poorer woman brings two turtledoves or two pigeons (12:8) | 60.0-62.9 dusk at the lamp
const S1 = [K(0.0, 0.0, P3(4.0, 9.6, 0.7), 0, 20, 3.4, { dy: 100 }), K(0.0, 1.4, P3(3.9, 10.0, 0.6), 0, 18, 2.7, { dy: 100 })];
const S2 = [K(1.3, 1.3, P3(3.2, 10.95, 0.45), 30, 8, 1.2, { dy: 165 }), K(1.3, 2.6, P3(3.2, 10.95, 0.45), 20, 8, 1.0, { dy: 165 })];
const S3 = [K(2.5, 2.5, P3(3.2, 11.4, 0.4), -78, 14, 4.2, { dy: 115 }), K(2.5, 3.8, P3(3.2, 11.4, 0.4), -70, 14, 3.8, { dy: 115 })];
const S4 = [K(3.7, 3.7, P3(5.25, 11.6, 0.35), -45, 12, 1.7, { dy: 140 }), K(3.7, 6.1, P3(5.25, 11.6, 0.33), -38, 12, 1.5, { dy: 140 })];
const S5 = [K(6.0, 6.0, P3(5.2, 11.78, 0.2), 10, 14, 0.7, { dy: 150 }), K(6.0, 7.6, P3(5.2, 11.78, 0.2), 6, 14, 0.6, { dy: 150 })];
const S6 = [K(7.5, 7.5, P3(4.5, 10.9, 0.4), -80, 12, 4.6, { dy: 125 }), K(7.5, 8.7, P3(4.5, 10.9, 0.4), -74, 12, 4.2, { dy: 125 })];
const S7 = [K(8.6, 8.6, P3(4.0, 12.05, 0.12), -45, 22, 1.7, { dy: 150 }), K(8.6, 10.1, P3(4.0, 12.05, 0.12), -35, 22, 1.5, { dy: 150 })];
const S8 = [K(10.0, 10.0, P3(5.55, 11.7, 0.4), -30, 8, 1.3, { dy: 160 }), K(10.0, 12.4, P3(5.55, 11.7, 0.4), -24, 8, 1.1, { dy: 160 })];
const S9 = [K(12.3, 12.3, P3(4.6, 12.05, 0.1), -45, 14, 1.2, { dy: 150 }), K(12.3, 13.5, P3(4.7, 12.05, 0.1), -38, 14, 0.9, { dy: 150 })];
const S10 = [K(13.4, 13.4, P3(4.72, 11.72, 0.42), -25, 8, 1.1, { dy: 165 }), K(13.4, 14.5, P3(4.72, 11.72, 0.42), -18, 8, 0.9, { dy: 165 })];
const S11 = [K(14.4, 14.4, P3(4.72, 11.72, 0.4), -50, 12, 2.2, { dy: 135 }), K(14.4, 16.2, P3(4.72, 11.72, 0.4), -44, 12, 1.9, { dy: 135 })];
const S12 = [K(16.1, 16.1, P3(5.2, 11.6, 0.38), 0, 8, 1.2, { dy: 160 }), K(16.1, 17.1, P3(5.2, 11.6, 0.38), 0, 8, 1.0, { dy: 160 })];
const S13 = [K(17.0, 17.0, P3(3.3, 12.22, 0.1), -68, 24, 3.4, { dy: 140 }), K(17.0, 18.7, P3(3.3, 12.22, 0.1), -62, 24, 3.0, { dy: 140 })];
const S14 = [K(18.6, 18.6, P3(5.2, 11.6, 0.4), -35, 10, 1.4, { dy: 160 }), K(18.6, 20.3, P3(5.2, 11.6, 0.4), -28, 10, 1.2, { dy: 160 })];
const S15 = [K(20.2, 20.2, P3(4.0, 10.2, 0.25), 15, 12, 1.5, { dy: 150 }), K(20.2, 21.8, P3(4.0, 10.2, 0.25), 10, 12, 1.3, { dy: 150 })];
const S16 = [K(21.7, 21.7, P3(4.0, 9.3, 0.4), 0, 12, 1.4, { dy: 150 }), K(21.7, 22.6, P3(4.0, 9.3, 0.4), 0, 12, 1.2, { dy: 150 })];
const S17 = [K(22.5, 22.5, P3(4.8, 10.9, 0.45), -60, 10, 3.2, { dy: 135 }), K(22.5, 24.1, P3(4.8, 10.9, 0.45), -55, 10, 3.0, { dy: 135 })];
const S18 = [K(24.0, 24.0, P3(2.0, 12.22, 0.1), -50, 16, 1.3, { dy: 150 }), K(24.0, 27.0, P3(2.0, 12.22, 0.1), -44, 16, 1.1, { dy: 150 })];
const S19 = [K(26.9, 26.9, P3(1.2, 10.75, 0.4), 25, 10, 1.7, { dy: 150 }), K(26.9, 28.4, P3(1.2, 10.75, 0.4), 18, 10, 1.4, { dy: 150 })];
const S20 = [K(28.3, 28.3, P3(1.2, 11.48, 0.1), -45, 22, 1.9, { dy: 150 }), K(28.3, 29.8, P3(1.2, 11.48, 0.1), -40, 22, 1.7, { dy: 150 })];
const S21 = [K(29.7, 29.7, P3(1.2, 11.48, 0.1), -30, 18, 1.5, { dy: 150 }), K(29.7, 30.8, P3(1.2, 11.48, 0.1), -24, 18, 1.3, { dy: 150 })];
const S22 = [K(30.7, 30.7, P3(0.1, 11.97, 0.1), -72, 24, 3.4, { dy: 140 }), K(30.7, 33.4, P3(0.1, 11.97, 0.1), -66, 24, 3.0, { dy: 140 })];
const S23 = [K(33.3, 33.3, P3(5.2, 11.6, 0.5), -25, 8, 1.3, { dy: 160 }), K(33.3, 35.4, P3(5.2, 11.6, 0.5), -18, 8, 1.2, { dy: 160 })];
const S24 = [K(35.3, 35.3, P3(5.75, 11.95, 0.2), -40, 12, 1.4, { dy: 150 }), K(35.3, 37.1, P3(5.75, 11.95, 0.2), -34, 12, 1.2, { dy: 150 })];
const S25 = [K(37.0, 37.0, P3(4.0, 10.15, 0.25), -20, 12, 1.8, { dy: 150 }), K(37.0, 38.4, P3(4.0, 10.15, 0.25), -14, 12, 1.6, { dy: 150 })];
const S26 = [K(38.3, 38.3, P3(5.0, 11.5, 0.3), 24, 8, 0.9, { dy: 165 }), K(38.3, 39.55, P3(4.9, 11.45, 0.3), 18, 8, 0.8, { dy: 165 })];
const S27 = [K(39.45, 39.45, P3(4.85, 11.45, 0.3), 30, 12, 0.6, { dy: 150 }), K(39.45, 40.5, P3(4.8, 11.43, 0.3), 24, 12, 0.5, { dy: 150 })];
const S28 = [K(40.4, 40.4, P3(4.7, 11.35, 0.3), -25, 8, 1.2, { dy: 150 }), K(40.4, 42.7, P3(4.65, 11.33, 0.3), -18, 8, 1.0, { dy: 150 })];
const S29 = [K(42.6, 42.6, P3(3.75, 10.8, 0.5), 20, 6, 1.1, { dy: 160 }), K(42.6, 43.8, P3(3.75, 10.8, 0.5), 14, 6, 0.95, { dy: 160 })];
const S30 = [K(43.7, 43.7, P3(4.1, 10.9, 0.4), -50, 12, 2.6, { dy: 130 }), K(43.7, 45.3, P3(4.1, 10.9, 0.4), -44, 12, 2.3, { dy: 130 })];
const S31 = [K(45.2, 45.2, P3(4.0, 9.4, 0.6), 10, 14, 2.6, { dy: 105 }), K(45.2, 47.0, P3(4.0, 9.4, 0.6), 14, 14, 2.9, { dy: 105 })];
const S32 = [K(46.9, 46.9, P3(4.05, 11.05, 0.45), -35, 6, 1.2, { dy: 165 }), K(46.9, 49.0, P3(4.05, 11.05, 0.45), -28, 6, 1.0, { dy: 165 })];
const S33 = [K(48.9, 48.9, P3(4.4, 11.3, 0.45), 25, 6, 1.0, { dy: 170 }), K(48.9, 50.3, P3(4.4, 11.3, 0.45), 18, 6, 0.85, { dy: 170 })];
const S34 = [K(50.2, 50.2, P3(4.2, 11.1, 0.45), -40, 10, 2.2, { dy: 140 }), K(50.2, 51.5, P3(4.2, 11.1, 0.45), -34, 10, 2.0, { dy: 140 })];
const S35 = [K(51.4, 51.4, P3(4.9, 11.4, 0.4), -20, 8, 1.5, { dy: 150 }), K(51.4, 53.7, P3(4.6, 11.3, 0.4), -14, 8, 1.3, { dy: 150 })];
const S36 = [K(53.6, 53.6, P3(4.6, 11.3, 0.3), -28, 12, 0.6, { dy: 150 }), K(53.6, 55.6, P3(4.6, 11.3, 0.3), -22, 12, 0.5, { dy: 150 })];
const S37 = [K(55.5, 55.5, P3(4.55, 11.3, 0.3), -32, 12, 0.6, { dy: 150 }), K(55.5, 57.1, P3(4.55, 11.3, 0.3), -26, 12, 0.5, { dy: 150 })];
const S38 = [K(57.0, 57.0, P3(4.1, 11.0, 0.45), 30, 6, 1.2, { dy: 165 }), K(57.0, 58.7, P3(4.1, 11.0, 0.45), 24, 6, 1.0, { dy: 165 })];
const S39 = [K(58.6, 58.6, P3(4.4, 11.3, 0.45), -25, 6, 1.0, { dy: 170 }), K(58.6, 60.1, P3(4.4, 11.3, 0.45), -18, 6, 0.85, { dy: 170 })];
const S40 = [K(60.0, 60.0, P3(5.0, 11.7, 0.35), -64, 12, 2.6, { dy: 130 }), K(60.0, 62.9, P3(5.0, 11.7, 0.35), -58, 12, 3.0, { dy: 130 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('lord', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('israel', S3, { xin: 0 }), landShot('woman', S4, { xin: 0 }), landShot('son', S5, { xin: 0 }), landShot('unclean', S6, { xin: 0 }), landShot('seven', S7, { xin: 0 }), landShot('period', S8, { xin: 0 }), landShot('eighth', S9, { xin: 0 }), landShot('baby', S10, { xin: 0 }), landShot('circ', S11, { xin: 0 }), landShot('waits', S12, { xin: 0 }), landShot('thirty3', S13, { xin: 0 }), landShot('purif', S14, { xin: 0 }), landShot('touch', S15, { xin: 0 }), landShot('holy', S16, { xin: 0 }), landShot('sanct', S17, { xin: 0 }), landShot('complete', S18, { xin: 0 }), landShot('daughter', S19, { xin: 0 }), landShot('doubled', S20, { xin: 0 }), landShot('weeks', S21, { xin: 0 }), landShot('sixty6', S22, { xin: 0 }), landShot('whenc', S23, { xin: 0 }), landShot('lamb', S24, { xin: 0 }), landShot('burnt', S25, { xin: 0 }), landShot('pigeon', S26, { xin: 0 }), landShot('dove', S27, { xin: 0 }), landShot('purifoff', S28, { xin: 0 }), landShot('priest', S29, { xin: 0 }), landShot('entrance', S30, { xin: 0 }), landShot('tent', S31, { xin: 0 }), landShot('atone', S32, { xin: 0 }), landShot('clean', S33, { xin: 0 }), landShot('again', S34, { xin: 0 }), landShot('afford', S35, { xin: 0 }), landShot('twodoves', S36, { xin: 0 }), landShot('twopig', S37, { xin: 0 }), landShot('priest2', S38, { xin: 0 }), landShot('too', S39, { xin: 0 }), landShot('home', S40, { xin: 0 }),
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
  { l: ['THE LORD'], a: 0.55, b: 1.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TOLD MOSES'], a: 1.35, b: 2.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO THE', 'ISRAELITES'], a: 2.4, b: 3.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A WOMAN'], a: 3.8, b: 4.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WHO GIVES', 'BIRTH'], a: 4.5, b: 5.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['IF SHE', 'BEARS A SON'], a: 6.1, b: 7.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['UNCLEAN'], a: 7.9, b: 8.55, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SEVEN DAYS'], a: 8.7, b: 9.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HER MONTHLY', 'PERIOD'], a: 10.3, b: 11.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE EIGHTH', 'DAY'], a: 12.5, b: 13.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE BABY', 'BOY'], a: 13.5, b: 14.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CIRCUMCISED'], a: 14.4, b: 15.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SHE WAITS'], a: 16.35, b: 17.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THIRTY-THREE', 'MORE DAYS'], a: 17.0, b: 18.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['HER', 'PURIFICATION'], a: 18.6, b: 19.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['NOT TO', 'TOUCH'], a: 20.4, b: 21.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ANYTHING', 'HOLY'], a: 21.3, b: 22.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE', 'SANCTUARY'], a: 22.55, b: 23.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['UNTIL THE DAYS', 'ARE COMPLETE'], a: 24.15, b: 25.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A DAUGHTER'], a: 27.5, b: 28.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE TIMES', 'DOUBLED'], a: 28.4, b: 29.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWO WEEKS'], a: 29.9, b: 30.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SIXTY-SIX', 'DAYS'], a: 30.85, b: 32.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WHEN THE DAYS', 'ARE COMPLETE'], a: 33.6, b: 34.85, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['A YEARLING', 'LAMB'], a: 35.9, b: 37.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A BURNT', 'OFFERING'], a: 37.3, b: 38.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A PIGEON'], a: 38.4, b: 39.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A TURTLEDOVE'], a: 39.6, b: 40.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A PURIFICATION', 'OFFERING'], a: 40.6, b: 42.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['TO THE PRIEST'], a: 42.75, b: 43.55, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['AT THE ENTRANCE'], a: 43.6, b: 44.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['OF THE TENT', 'OF MEETING'], a: 44.4, b: 45.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PRIEST'], a: 47.05, b: 47.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ATONEMENT'], a: 47.8, b: 48.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CLEAN AGAIN'], a: 49.3, b: 50.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IF SHE CANNOT', 'AFFORD A LAMB'], a: 51.65, b: 53.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['TWO', 'TURTLEDOVES'], a: 54.4, b: 55.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OR TWO', 'PIGEONS'], a: 55.6, b: 56.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ATONEMENT'], a: 57.95, b: 58.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR HER TOO'], a: 58.6, b: 59.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A NEW', 'MOTHER'], a: 62.8, b: 63.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A WAY BACK', 'TO WORSHIP'], a: 64.4, b: 66.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['IF SHE', 'WAS POOR'], a: 67.5, b: 68.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TWO BIRDS', 'WERE ENOUGH'], a: 68.7, b: 70.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['RECOVERING', 'FROM A BIRTH'], a: 72.9, b: 74.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AN ILLNESS', 'OR A HARD YEAR'], a: 74.7, b: 76.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['TAKE THE TIME', 'YOU NEED'], a: 78.65, b: 80.0, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THERE IS', 'A WAY BACK'], a: 80.4, b: 82.2, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 102', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 12', 0.75, 1.3], ['LEVITICUS 12', 1.55, 2.3], ['LEVITICUS 12', 2.6, 3.5], ['LEVITICUS 12', 4.0, 4.45], ['LEVITICUS 12', 4.7, 5.7], ['LEVITICUS 12', 6.3, 7.1], ['LEVITICUS 12', 8.1, 8.55], ['LEVITICUS 12', 8.9, 9.7], ['LEVITICUS 12', 10.5, 11.7], ['LEVITICUS 12', 12.7, 13.4], ['LEVITICUS 12', 13.7, 14.3], ['LEVITICUS 12', 14.6, 15.4], ['LEVITICUS 12', 16.55, 17.0], ['LEVITICUS 12', 17.2, 18.4], ['LEVITICUS 12', 18.8, 19.6], ['LEVITICUS 12', 20.6, 21.3], ['LEVITICUS 12', 21.5, 22.3], ['LEVITICUS 12', 22.75, 23.6], ['LEVITICUS 12', 24.35, 25.9], ['LEVITICUS 12', 27.7, 28.2], ['LEVITICUS 12', 28.6, 29.35], ['LEVITICUS 12', 30.1, 30.6], ['LEVITICUS 12', 31.05, 32.4], ['LEVITICUS 12', 33.8, 34.85], ['LEVITICUS 12', 36.1, 37.0], ['LEVITICUS 12', 37.5, 38.25], ['LEVITICUS 12', 38.6, 39.4], ['LEVITICUS 12', 39.8, 40.4], ['LEVITICUS 12', 40.8, 42.1], ['LEVITICUS 12', 42.95, 43.55], ['LEVITICUS 12', 43.8, 44.3], ['LEVITICUS 12', 44.6, 45.7], ['LEVITICUS 12', 47.25, 47.75], ['LEVITICUS 12', 48.0, 48.6], ['LEVITICUS 12', 49.5, 50.6], ['LEVITICUS 12', 51.85, 53.1], ['LEVITICUS 12', 54.6, 55.5], ['LEVITICUS 12', 55.8, 56.6], ['LEVITICUS 12', 58.15, 58.55], ['LEVITICUS 12', 58.8, 59.8]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 12', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


