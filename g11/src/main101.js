// The Living Word Films, Episode 101 - Leviticus 11. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world101.js';
import { makeReflect, RT } from './reflect101.js';
import { makeEnding, endingReady, drawEnding } from './end101.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs101.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 6.1, b1 12.3, b2 24.5, c1 31.3, c2 38.4, d1 46.1, d2 52.9, h1 62.5, h2 70.3, h3 75.5, h4 81.5, i 85.4
// phases of the world: 0-3.0 the LORD tells Moses and Aaron (11:1) | 3.0-23.7 which living creatures may be eaten: land animals with a divided hoof that chew the cud, the camel, the hare and the pig are unclean (11:2-8) | 23.7-30.7 water creatures with fins and scales may be eaten, those without are loathsome (11:9-12) | 30.7-38.2 some birds are unclean: the vulture, the kite, the crow and the owl (11:13-19) | 38.2-45.9 winged insects with jointed legs for hopping, like locusts and crickets, may be eaten (11:20-23) | 45.9-52.5 touching the carcass of an unclean animal makes a person unclean until evening (11:24-28) | 52.5-62.9 I am the LORD your God: make yourselves holy, because I am holy; I brought you up from Egypt (11:44-45)
const S1 = [K(0.0, 0.0, P3(4.0, 9.6, 0.7), 0, 20, 3.4, { dy: 100 }), K(0.0, 1.35, P3(3.9, 10.0, 0.6), 0, 18, 2.7, { dy: 100 })];
const S2 = [K(1.25, 1.25, P3(3.2, 10.95, 0.45), 30, 8, 1.2, { dy: 165 }), K(1.25, 2.25, P3(3.2, 10.95, 0.45), 20, 8, 1.0, { dy: 165 })];
const S3 = [K(2.15, 2.15, P3(3.75, 11.05, 0.45), -35, 8, 1.2, { dy: 165 }), K(2.15, 3.1, P3(3.75, 11.05, 0.45), -28, 8, 1.0, { dy: 165 })];
const S4 = [K(3.0, 3.0, P3(2.8, 11.6, 0.3), -80, 14, 3.6, { dy: 120 }), K(3.0, 5.0, P3(2.6, 11.6, 0.3), -72, 14, 3.2, { dy: 120 })];
const S5 = [K(4.9, 4.9, P3(4.7, 11.5, 0.35), -25, 10, 1.5, { dy: 150 }), K(4.9, 6.1, P3(4.7, 11.5, 0.35), -18, 10, 1.25, { dy: 150 })];
const S6 = [K(6.0, 6.0, P3(1.8, 11.6, 0.3), 80, 12, 2.4, { dy: 130 }), K(6.0, 8.9, P3(1.9, 11.55, 0.3), 70, 12, 2.0, { dy: 130 })];
const S7 = [K(8.8, 8.8, P3(1.95, 11.55, 0.1), 20, 6, 0.9, { dy: 150 }), K(8.8, 10.0, P3(2.0, 11.55, 0.1), 12, 6, 0.7, { dy: 150 })];
const S8 = [K(9.9, 9.9, P3(2.6, 11.85, 0.2), 30, 8, 1.0, { dy: 150 }), K(9.9, 11.7, P3(2.65, 11.9, 0.2), 22, 8, 0.8, { dy: 150 })];
const S9 = [K(11.6, 11.6, P3(6.3, 11.25, 0.4), -30, 12, 2.0, { dy: 135 }), K(11.6, 13.1, P3(6.3, 11.25, 0.4), -22, 12, 1.7, { dy: 135 })];
const S10 = [K(13.0, 13.0, P3(5.5, 12.0, 0.12), 10, 8, 0.9, { dy: 160 }), K(13.0, 14.55, P3(5.5, 12.0, 0.12), 2, 8, 0.7, { dy: 160 })];
const S11 = [K(14.45, 14.45, P3(6.3, 11.25, 0.1), -15, 6, 1.0, { dy: 160 }), K(14.45, 16.2, P3(6.3, 11.25, 0.1), -8, 6, 0.8, { dy: 160 })];
const S12 = [K(16.1, 16.1, P3(5.9, 11.5, 0.3), -80, 18, 2.6, { dy: 125 }), K(16.1, 18.1, P3(5.9, 11.5, 0.3), -72, 18, 2.3, { dy: 125 })];
const S13 = [K(18.0, 18.0, P3(3.25, 12.45, 0.3), -20, 8, 1.3, { dy: 150 }), K(18.0, 19.2, P3(3.25, 12.45, 0.3), -12, 8, 1.1, { dy: 150 })];
const S14 = [K(19.1, 19.1, P3(3.25, 12.45, 0.1), 10, 6, 0.9, { dy: 160 }), K(19.1, 20.1, P3(3.25, 12.45, 0.1), 4, 6, 0.75, { dy: 160 })];
const S15 = [K(20.0, 20.0, P3(3.3, 12.4, 0.25), -45, 8, 0.9, { dy: 160 }), K(20.0, 21.8, P3(3.3, 12.4, 0.25), -36, 8, 0.8, { dy: 160 })];
const S16 = [K(21.7, 21.7, P3(4.6, 11.6, 0.3), -80, 12, 3.2, { dy: 120 }), K(21.7, 23.8, P3(4.6, 11.6, 0.3), -72, 12, 2.9, { dy: 120 })];
const S17 = [K(23.7, 23.7, P3(8.2, 8.4, 0.3), 70, 38, 2.0, { dy: 130 }), K(23.7, 26.6, P3(8.2, 8.4, 0.3), 62, 40, 1.8, { dy: 130 })];
const S18 = [K(26.5, 26.5, P3(8.2, 8.45, 0.32), 60, 52, 1.3, { dy: 140 }), K(26.5, 28.5, P3(8.2, 8.45, 0.32), 52, 54, 1.1, { dy: 140 })];
const S19 = [K(28.4, 28.4, P3(8.2, 8.4, 0.3), 55, 54, 1.5, { dy: 140 }), K(28.4, 30.8, P3(8.2, 8.4, 0.3), 62, 56, 1.3, { dy: 140 })];
const S20 = [K(30.7, 30.7, P3(3.4, 8.1, 1.4), 0, 6, 2.8, { dy: 95 }), K(30.7, 32.6, P3(3.4, 8.1, 1.5), 10, 6, 2.5, { dy: 95 })];
const S21 = [K(32.5, 32.5, P3(3.4, 8.1, 1.5), -15, 6, 2.4, { dy: 100 }), K(32.5, 34.4, P3(3.4, 8.1, 1.5), -22, 6, 2.1, { dy: 100 })];
const S22 = [K(34.3, 34.3, P3(0.25, 11.45, 0.55), 40, 6, 0.6, { dy: 165 }), K(34.3, 35.25, P3(0.25, 11.45, 0.55), 34, 6, 0.55, { dy: 165 })];
const S23 = [K(35.15, 35.15, P3(0.02, 11.49, 0.37), 25, 6, 0.55, { dy: 170 }), K(35.15, 36.05, P3(0.02, 11.49, 0.37), 20, 6, 0.5, { dy: 170 })];
const S24 = [K(35.95, 35.95, P3(0.45, 11.41, 0.27), 5, 6, 0.5, { dy: 175 }), K(35.95, 36.95, P3(0.45, 11.41, 0.27), 0, 6, 0.45, { dy: 175 })];
const S25 = [K(36.85, 36.85, P3(-0.15, 11.35, 0.09), 10, 6, 0.55, { dy: 175 }), K(36.85, 38.3, P3(-0.15, 11.35, 0.09), 5, 6, 0.5, { dy: 175 })];
const S26 = [K(38.2, 38.2, P3(2.0, 10.5, 0.25), 30, 12, 1.7, { dy: 130 }), K(38.2, 40.4, P3(2.0, 10.5, 0.25), 22, 12, 1.4, { dy: 130 })];
const S27 = [K(40.3, 40.3, P3(2.1, 10.45, 0.3), 20, 8, 0.55, { dy: 170 }), K(40.3, 42.3, P3(2.1, 10.45, 0.3), 12, 8, 0.45, { dy: 170 })];
const S28 = [K(42.2, 42.2, P3(2.0, 10.5, 0.3), 45, 10, 1.1, { dy: 150 }), K(42.2, 43.1, P3(2.0, 10.5, 0.3), 38, 10, 1.0, { dy: 150 })];
const S29 = [K(43.0, 43.0, P3(1.65, 10.95, 0.06), 30, 8, 0.55, { dy: 150 }), K(43.0, 44.4, P3(1.65, 10.95, 0.06), 24, 8, 0.45, { dy: 150 })];
const S30 = [K(44.3, 44.3, P3(4.7, 11.5, 0.35), 15, 20, 1.3, { dy: 150 }), K(44.3, 46.0, P3(4.7, 11.5, 0.35), 8, 22, 1.1, { dy: 150 })];
const S31 = [K(45.9, 45.9, P3(0.75, 10.8, 0.1), 25, 10, 1.1, { dy: 140 }), K(45.9, 47.5, P3(0.75, 10.8, 0.1), 18, 10, 0.95, { dy: 140 })];
const S32 = [K(47.4, 47.4, P3(1.5, 11.0, 0.35), 35, 8, 1.9, { dy: 125 }), K(47.4, 49.2, P3(1.3, 11.0, 0.35), 28, 8, 1.6, { dy: 125 })];
const S33 = [K(49.1, 49.1, P3(0.95, 10.9, 0.25), 50, 8, 1.4, { dy: 150 }), K(49.1, 50.9, P3(0.95, 10.9, 0.25), 42, 8, 1.2, { dy: 150 })];
const S34 = [K(50.8, 50.8, P3(-0.2, 12.1, 0.4), 55, 6, 1.4, { dy: 140 }), K(50.8, 52.6, P3(-0.2, 12.1, 0.4), 47, 6, 1.2, { dy: 140 })];
const S35 = [K(52.5, 52.5, P3(3.5, 10.4, 0.55), 5, 20, 2.8, { dy: 105 }), K(52.5, 54.7, P3(3.5, 10.4, 0.55), 0, 18, 2.5, { dy: 105 })];
const S36 = [K(54.6, 54.6, P3(3.2, 10.95, 0.5), 30, 8, 1.0, { dy: 170 }), K(54.6, 56.1, P3(3.2, 10.95, 0.5), 22, 8, 0.9, { dy: 170 })];
const S37 = [K(56.0, 56.0, P3(3.5, 11.0, 0.45), -10, 8, 1.6, { dy: 150 }), K(56.0, 57.9, P3(3.5, 11.0, 0.45), -4, 8, 1.4, { dy: 150 })];
const S38 = [K(57.8, 57.8, P3(3.5, 11.6, 0.4), -80, 14, 3.8, { dy: 115 }), K(57.8, 59.5, P3(3.5, 11.6, 0.4), -72, 14, 3.5, { dy: 115 })];
const S39 = [K(59.4, 59.4, P3(4.7, 11.5, 0.35), -20, 12, 1.4, { dy: 150 }), K(59.4, 61.0, P3(4.7, 11.5, 0.35), -12, 12, 1.2, { dy: 150 })];
const S40 = [K(60.9, 60.9, P3(4.3, 10.0, 0.55), 0, 30, 3.0, { dy: 105 }), K(60.9, 62.9, P3(4.3, 9.7, 0.6), 0, 30, 3.9, { dy: 105 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('lord', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('aaron', S3, { xin: 0 }), landShot('living', S4, { xin: 0 }), landShot('eat', S5, { xin: 0 }), landShot('land', S6, { xin: 0 }), landShot('hoof', S7, { xin: 0 }), landShot('cud', S8, { xin: 0 }), landShot('camel', S9, { xin: 0 }), landShot('hare', S10, { xin: 0 }), landShot('nohoof', S11, { xin: 0 }), landShot('uncl1', S12, { xin: 0 }), landShot('pig', S13, { xin: 0 }), landShot('pighoof', S14, { xin: 0 }), landShot('nochew', S15, { xin: 0 }), landShot('uncl2', S16, { xin: 0 }), landShot('water', S17, { xin: 0 }), landShot('fins', S18, { xin: 0 }), landShot('without', S19, { xin: 0 }), landShot('birds', S20, { xin: 0 }), landShot('unclean', S21, { xin: 0 }), landShot('vulture', S22, { xin: 0 }), landShot('kite', S23, { xin: 0 }), landShot('crow', S24, { xin: 0 }), landShot('owl', S25, { xin: 0 }), landShot('insects', S26, { xin: 0 }), landShot('legs', S27, { xin: 0 }), landShot('locusts', S28, { xin: 0 }), landShot('crickets', S29, { xin: 0 }), landShot('eaten', S30, { xin: 0 }), landShot('carcass', S31, { xin: 0 }), landShot('animal', S32, { xin: 0 }), landShot('person', S33, { xin: 0 }), landShot('evening', S34, { xin: 0 }), landShot('iamlord', S35, { xin: 0 }), landShot('make', S36, { xin: 0 }), landShot('holy', S37, { xin: 0 }), landShot('egypt', S38, { xin: 0 }), landShot('god', S39, { xin: 0 }), landShot('dusk', S40, { xin: 0 }),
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
  { l: ['THE LORD'], a: 0.55, b: 1.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TOLD MOSES'], a: 1.3, b: 2.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND AARON'], a: 2.2, b: 3.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LIVING', 'CREATURES'], a: 3.1, b: 4.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['YOU MAY EAT'], a: 4.85, b: 6.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LAND ANIMALS'], a: 6.15, b: 7.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['YOU MAY EAT'], a: 7.7, b: 8.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A DIVIDED', 'HOOF'], a: 8.9, b: 10.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND CHEW', 'THE CUD'], a: 10.2, b: 11.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE CAMEL'], a: 12.4, b: 13.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND THE HARE'], a: 13.1, b: 14.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BUT NO', 'DIVIDED HOOF'], a: 14.55, b: 16.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SO THEY', 'ARE UNCLEAN'], a: 16.2, b: 17.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PIG'], a: 18.45, b: 19.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A DIVIDED', 'HOOF'], a: 19.15, b: 20.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BUT NO', 'CUD'], a: 20.25, b: 21.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['IT IS', 'UNCLEAN'], a: 21.8, b: 23.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WATER', 'CREATURES'], a: 24.6, b: 26.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FINS AND', 'SCALES'], a: 26.8, b: 28.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THOSE WITHOUT'], a: 28.6, b: 29.55, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['LOATHSOME'], a: 29.6, b: 30.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SOME BIRDS'], a: 31.35, b: 32.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ARE UNCLEAN'], a: 32.65, b: 34.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE VULTURE'], a: 34.45, b: 35.25, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE KITE'], a: 35.3, b: 36.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE CROW'], a: 36.05, b: 36.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE OWL'], a: 36.95, b: 38.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WINGED', 'INSECTS'], a: 38.6, b: 40.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['JOINTED LEGS'], a: 40.6, b: 41.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOR HOPPING'], a: 41.7, b: 42.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LOCUSTS'], a: 42.45, b: 43.15, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['CRICKETS'], a: 43.2, b: 44.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MAY BE', 'EATEN'], a: 44.2, b: 45.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TOUCHING THE', 'CARCASS'], a: 46.15, b: 47.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OF AN UNCLEAN', 'ANIMAL'], a: 47.6, b: 49.05, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['MAKES A PERSON', 'UNCLEAN'], a: 49.15, b: 50.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['UNTIL EVENING'], a: 50.95, b: 52.4, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['I AM THE LORD', 'YOUR GOD'], a: 52.95, b: 54.6, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['MAKE YOURSELVES', 'HOLY'], a: 54.9, b: 56.15, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['BECAUSE', 'I AM HOLY'], a: 56.2, b: 57.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I BROUGHT YOU UP', 'FROM EGYPT'], a: 58.05, b: 59.4, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['TO BE', 'YOUR GOD'], a: 59.5, b: 60.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOOD LAWS'], a: 62.95, b: 63.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SET ISRAEL', 'APART'], a: 64.0, b: 65.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EVERY MEAL', 'A REMINDER'], a: 65.5, b: 67.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU BELONG', 'TO GOD'], a: 67.6, b: 69.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE DETAILS', 'ARE FAR'], a: 70.5, b: 72.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE CALL', 'IS NOT FAR'], a: 72.8, b: 74.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HOLINESS STARTS', 'AT THE TABLE'], a: 75.6, b: 77.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A THANK YOU', 'BEFORE YOU EAT'], a: 78.3, b: 80.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MAKE YOUR', 'NEXT MEAL'], a: 81.5, b: 82.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PRAYER'], a: 82.7, b: 84.6, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 101', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 11', 0.75, 1.25], ['LEVITICUS 11', 1.5, 2.15], ['LEVITICUS 11', 2.4, 3.0], ['LEVITICUS 11', 3.3, 4.8], ['LEVITICUS 11', 5.05, 6.0], ['LEVITICUS 11', 6.35, 7.65], ['LEVITICUS 11', 7.9, 8.75], ['LEVITICUS 11', 9.1, 10.05], ['LEVITICUS 11', 10.4, 11.5], ['LEVITICUS 11', 12.6, 13.05], ['LEVITICUS 11', 13.3, 14.2], ['LEVITICUS 11', 14.75, 16.0], ['LEVITICUS 11', 16.4, 17.9], ['LEVITICUS 11', 18.65, 19.1], ['LEVITICUS 11', 19.35, 20.05], ['LEVITICUS 11', 20.45, 21.6], ['LEVITICUS 11', 22.0, 23.4], ['LEVITICUS 11', 24.8, 26.2], ['LEVITICUS 11', 27.0, 28.3], ['LEVITICUS 11', 28.8, 29.55], ['LEVITICUS 11', 29.8, 30.7], ['LEVITICUS 11', 31.55, 32.55], ['LEVITICUS 11', 32.85, 34.2], ['LEVITICUS 11', 34.65, 35.25], ['LEVITICUS 11', 35.5, 36.0], ['LEVITICUS 11', 36.25, 36.9], ['LEVITICUS 11', 37.15, 38.1], ['LEVITICUS 11', 38.8, 40.0], ['LEVITICUS 11', 40.8, 41.65], ['LEVITICUS 11', 41.9, 42.4], ['LEVITICUS 11', 42.65, 43.15], ['LEVITICUS 11', 43.4, 44.1], ['LEVITICUS 11', 44.4, 45.8], ['LEVITICUS 11', 46.35, 47.55], ['LEVITICUS 11', 47.8, 49.05], ['LEVITICUS 11', 49.35, 50.9], ['LEVITICUS 11', 51.15, 52.4], ['LEVITICUS 11', 53.15, 54.6], ['LEVITICUS 11', 55.1, 56.15], ['LEVITICUS 11', 56.4, 57.9], ['LEVITICUS 11', 58.25, 59.4], ['LEVITICUS 11', 59.7, 60.9]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 11', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


