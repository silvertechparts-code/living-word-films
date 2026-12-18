// The Living Word Films, Episode 95 - Leviticus 5. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world95.js';
import { makeReflect, RT } from './reflect95.js';
import { makeEnding, endingReady, drawEnding } from './end95.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs95.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 11.0, b1 19.5, b2 27.2, c1 32.3, c2 40.2, d1 46.2, d2 55.3, h1 62.5, h2 67.0, h3 73.6, h4 80.2, i 85.4
// phases of the world: 0-2.5 the LORD spoke (5:1) | 2.5-10.9 a person who hears a public charge, could testify to it and does not, bears the guilt (5:1) | 10.9-19.1 a person who touches something unclean without realizing it, and later learns of it (5:2-3) | 19.1-26.8 a person who swears a rash oath and forgets it, and later learns of it (5:4) | 26.8-31.8 in each case he must confess (5:5) | 31.8-39.0 a female lamb as a sin offering, the priest makes atonement (5:6) | 39.0-46.0 two turtledoves or two pigeons (5:7) | 46.0-53.9 a tenth of an ephah of fine flour (5:11) | 53.9-62.9 in every case the priest makes atonement and he is forgiven (5:10, 5:13)
const S1 = [K(0.0, 0.0, P3(4.0, 12.9, 0.3), -82, 5, 1.7, { dy: 120 }), K(0.0, 1.4, P3(4.0, 12.0, 0.3), -88, 5, 1.3, { dy: 120 })];
const S2 = [K(1.3, 1.3, P3(3.85, 9.4, 0.3), 14, 8, 1.2, { dy: 140 }), K(1.3, 2.6, P3(3.9, 9.4, 0.3), 4, 8, 1.0, { dy: 140 })];
const S3 = [K(2.5, 2.5, P3(3.95, 11.65, 0.3), -18, 6, 0.85, { dy: 170 }), K(2.5, 4.5, P3(3.95, 11.65, 0.3), -12, 6, 0.7, { dy: 170 })];
const S4 = [K(4.4, 4.4, P3(3.4, 11.6, 0.3), -55, 6, 1.4, { dy: 150 }), K(4.4, 6.1, P3(3.4, 11.6, 0.3), -45, 6, 1.15, { dy: 150 })];
const S5 = [K(6.0, 6.0, P3(3.95, 11.7, 0.3), -45, 6, 0.8, { dy: 170 }), K(6.0, 7.3, P3(3.95, 11.7, 0.3), -40, 6, 0.7, { dy: 170 })];
const S6 = [K(7.2, 7.2, P3(3.95, 11.7, 0.32), -30, 6, 0.6, { dy: 200 }), K(7.2, 8.7, P3(3.95, 11.7, 0.32), -22, 6, 0.5, { dy: 200 })];
const S7 = [K(8.6, 8.6, P3(3.95, 11.7, 0.3), -25, 6, 0.6, { dy: 150 }), K(8.6, 10.0, P3(3.95, 11.65, 0.3), -55, 8, 1.1, { dy: 150 }), K(8.6, 11.0, P3(3.9, 11.5, 0.4), -70, 8, 1.5, { dy: 150 })];
const S8 = [K(10.9, 10.9, P3(6.6, 11.5, 0.3), -65, 6, 1.2, { dy: 150 }), K(10.9, 13.5, P3(5.2, 11.7, 0.3), -60, 6, 1.0, { dy: 150 })];
const S9 = [K(13.4, 13.4, P3(5.0, 11.9, 0.1), -35, 14, 0.6, { dy: 200 }), K(13.4, 15.5, P3(5.0, 11.9, 0.1), -20, 14, 0.5, { dy: 200 })];
const S10 = [K(15.4, 15.4, P3(4.3, 12.1, 0.3), 75, 6, 1.0, { dy: 150 }), K(15.4, 17.1, P3(3.7, 12.3, 0.3), 80, 6, 0.9, { dy: 150 })];
const S11 = [K(17.0, 17.0, P3(3.5, 12.3, 0.3), 40, 5, 0.75, { dy: 180 }), K(17.0, 19.2, P3(3.5, 12.3, 0.3), 25, 5, 0.6, { dy: 180 })];
const S12 = [K(19.1, 19.1, P3(5.55, 11.55, 0.3), -75, 14, 0.75, { dy: 170 }), K(19.1, 21.6, P3(5.55, 11.55, 0.3), -70, 14, 0.7, { dy: 170 })];
const S13 = [K(21.5, 21.5, P3(5.35, 11.55, 0.3), 75, 6, 1.0, { dy: 150 }), K(21.5, 23.4, P3(5.35, 11.55, 0.3), 70, 6, 0.9, { dy: 150 })];
const S14 = [K(23.3, 23.3, P3(5.8, 11.7, 0.3), -80, 14, 1.1, { dy: 150 }), K(23.3, 24.7, P3(6.2, 11.95, 0.3), -78, 14, 0.95, { dy: 150 })];
const S15 = [K(24.6, 24.6, P3(6.3, 12.05, 0.3), -55, 5, 0.75, { dy: 180 }), K(24.6, 26.9, P3(6.3, 12.05, 0.3), -45, 5, 0.6, { dy: 180 })];
const S16 = [K(26.8, 26.8, P3(4.0, 11.3, 0.28), -50, 6, 1.5, { dy: 140 }), K(26.8, 28.3, P3(4.0, 11.2, 0.28), -42, 6, 1.3, { dy: 140 })];
const S17 = [K(28.2, 28.2, P3(4.0, 10.9, 0.3), 25, 7, 0.85, { dy: 150 }), K(28.2, 29.7, P3(4.0, 10.9, 0.3), 15, 7, 0.7, { dy: 150 })];
const S18 = [K(29.6, 29.6, P3(4.0, 11.0, 0.33), 50, 16, 0.6, { dy: 200 }), K(29.6, 31.9, P3(4.0, 11.0, 0.33), 58, 16, 0.55, { dy: 200 })];
const S19 = [K(31.8, 31.8, P3(5.6, 11.3, 0.28), -40, 14, 1.0, { dy: 160 }), K(31.8, 33.7, P3(5.1, 10.85, 0.28), -48, 14, 0.85, { dy: 160 })];
const S20 = [K(33.6, 33.6, P3(5.0, 10.7, 0.2), -30, 14, 0.6, { dy: 180 }), K(33.6, 35.3, P3(5.0, 10.7, 0.2), -22, 14, 0.5, { dy: 180 })];
const S21 = [K(35.2, 35.2, P3(4.75, 10.45, 0.28), -30, 12, 0.8, { dy: 170 }), K(35.2, 36.9, P3(4.75, 10.45, 0.28), -22, 12, 0.7, { dy: 170 })];
const S22 = [K(36.8, 36.8, P3(4.7, 10.4, 0.33), -15, 12, 0.75, { dy: 210 }), K(36.8, 39.1, P3(4.7, 10.4, 0.33), -5, 12, 0.6, { dy: 210 })];
const S23 = [K(39.0, 39.0, P3(2.55, 12.55, 0.3), 45, 5, 0.75, { dy: 180 }), K(39.0, 41.7, P3(2.6, 12.5, 0.3), 35, 5, 0.65, { dy: 180 })];
const S24 = [K(41.6, 41.6, P3(2.7, 12.2, 0.28), 65, 6, 1.0, { dy: 150 }), K(41.6, 43.1, P3(3.3, 11.0, 0.28), 70, 6, 0.85, { dy: 150 })];
const S25 = [K(43.0, 43.0, P3(3.66, 10.72, 0.08), 20, 18, 0.35, { dy: 150 }), K(43.0, 44.1, P3(3.66, 10.72, 0.08), 12, 18, 0.3, { dy: 150 })];
const S26 = [K(44.0, 44.0, P3(3.9, 10.5, 0.15), -8, 26, 1.0, { dy: 100 }), K(44.0, 46.1, P3(3.9, 10.5, 0.15), 0, 26, 0.9, { dy: 100 })];
const S27 = [K(46.0, 46.0, P3(4.5, 12.8, 0.2), -85, 5, 0.6, { dy: 190 }), K(46.0, 48.3, P3(4.5, 12.8, 0.2), -75, 5, 0.5, { dy: 190 })];
const S28 = [K(48.2, 48.2, P3(4.4, 12.2, 0.2), -35, 14, 0.9, { dy: 150 }), K(48.2, 50.1, P3(4.2, 11.2, 0.2), -30, 14, 0.8, { dy: 150 })];
const S29 = [K(50.0, 50.0, P3(4.2, 10.95, 0.18), -20, 8, 0.45, { dy: 200 }), K(50.0, 51.5, P3(4.2, 10.95, 0.18), -12, 8, 0.4, { dy: 200 })];
const S30 = [K(51.4, 51.4, P3(4.3, 10.8, 0.2), 20, 26, 0.6, { dy: 170 }), K(51.4, 54.0, P3(4.3, 10.8, 0.22), 5, 26, 0.7, { dy: 170 })];
const S31 = [K(53.9, 53.9, P3(4.2, 10.75, 0.25), -20, 14, 1.4, { dy: 140 }), K(53.9, 56.5, P3(4.2, 10.7, 0.3), -5, 14, 1.2, { dy: 140 })];
const S32 = [K(56.4, 56.4, P3(4.3, 10.55, 0.3), 0, 7, 1.1, { dy: 190 }), K(56.4, 59.1, P3(4.3, 10.55, 0.34), -10, 7, 0.9, { dy: 190 })];
const S33 = [K(59.0, 59.0, P3(4.0, 10.0, 0.5), 0, 10, 1.6, { dy: 90 }), K(59.0, 60.9, P3(4.0, 9.6, 0.5), 0, 12, 2.4, { dy: 90 }), K(59.0, 62.9, P3(4.0, 9.2, 1.0), 0, 12, 2.8, { dy: 90 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('told', S2, { xin: 0 }), landShot('sins', S3, { xin: 0 }), landShot('hears', S4, { xin: 0 }), landShot('witness', S5, { xin: 0 }), landShot('silent', S6, { xin: 0 }), landShot('guilt', S7, { xin: 0 }), landShot('touches', S8, { xin: 0 }), landShot('carcass', S9, { xin: 0 }), landShot('without', S10, { xin: 0 }), landShot('later', S11, { xin: 0 }), landShot('rash', S12, { xin: 0 }), landShot('harm', S13, { xin: 0 }), landShot('forgets', S14, { xin: 0 }), landShot('learns2', S15, { xin: 0 }), landShot('each', S16, { xin: 0 }), landShot('confess', S17, { xin: 0 }), landShot('sin', S18, { xin: 0 }), landShot('brings', S19, { xin: 0 }), landShot('lamb', S20, { xin: 0 }), landShot('sinoff', S21, { xin: 0 }), landShot('priest', S22, { xin: 0 }), landShot('afford', S23, { xin: 0 }), landShot('bring', S24, { xin: 0 }), landShot('doves', S25, { xin: 0 }), landShot('pigeons', S26, { xin: 0 }), landShot('beyond', S27, { xin: 0 }), landShot('tenth', S28, { xin: 0 }), landShot('flour', S29, { xin: 0 }), landShot('nooil', S30, { xin: 0 }), landShot('every', S31, { xin: 0 }), landShot('forgiven', S32, { xin: 0 }), landShot('reach', S33, { xin: 0 }),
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
  { l: ['SINS THAT BURDEN', 'THE CONSCIENCE'], a: 1.95, b: 3.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE HEARS A', 'PUBLIC CHARGE'], a: 4.5, b: 5.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['HE COULD', 'WITNESS'], a: 6.05, b: 7.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BUT STAYS', 'SILENT'], a: 7.3, b: 8.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE BEARS', 'THE GUILT'], a: 8.75, b: 10.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE TOUCHES', 'SOMETHING UNCLEAN'], a: 11.3, b: 13.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A CARCASS'], a: 13.9, b: 15.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WITHOUT', 'REALIZING'], a: 15.55, b: 16.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND LATER', 'LEARNS OF IT'], a: 17.15, b: 18.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A RASH', 'OATH'], a: 20.3, b: 21.85, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TO DO GOOD', 'OR HARM'], a: 21.95, b: 23.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND FORGETS', 'IT'], a: 23.6, b: 24.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LATER HE', 'LEARNS OF IT'], a: 24.75, b: 26.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN EACH', 'CASE'], a: 27.2, b: 28.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HE MUST', 'CONFESS'], a: 28.25, b: 29.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE SIN HE', 'HAS COMMITTED'], a: 29.7, b: 31.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A FEMALE LAMB', 'OR GOAT'], a: 33.6, b: 35.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A SIN', 'OFFERING'], a: 35.4, b: 36.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIEST MAKES', 'ATONEMENT'], a: 37.2, b: 38.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE CANNOT', 'AFFORD A LAMB'], a: 40.3, b: 41.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['TWO', 'TURTLEDOVES'], a: 42.9, b: 44.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OR TWO', 'PIGEONS'], a: 44.05, b: 45.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['EVEN THAT IS', 'BEYOND HIM'], a: 46.3, b: 47.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A TENTH OF', 'AN EPHAH'], a: 48.8, b: 50.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FINE FLOUR'], a: 50.25, b: 51.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NO OIL'], a: 51.6, b: 52.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NO', 'FRANKINCENSE'], a: 52.6, b: 54.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN EVERY CASE'], a: 55.4, b: 56.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE PRIEST MAKES', 'ATONEMENT'], a: 56.55, b: 58.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE IS', 'FORGIVEN'], a: 58.3, b: 60.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['GOD ASKED'], a: 62.55, b: 63.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SAY WHAT', 'THEY HAD DONE'], a: 63.9, b: 65.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FORGIVENESS', 'WITHIN REACH'], a: 67.3, b: 69.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A LAMB, TWO BIRDS,', 'A HANDFUL OF FLOUR'], a: 69.25, b: 72.5, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['SOMETHING', 'STILL UNSAID'], a: 73.9, b: 75.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TOO BIG', 'TOO SHAMEFUL'], a: 76.4, b: 78.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NAME IT', 'BEFORE GOD'], a: 80.3, b: 81.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE HAS MADE', 'A WAY'], a: 82.3, b: 83.9, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 95', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 5', 0.7, 1.8], ['LEVITICUS 5', 2.15, 3.9], ['LEVITICUS 5', 4.7, 5.8], ['LEVITICUS 5', 6.25, 7.2], ['LEVITICUS 5', 7.5, 8.5], ['LEVITICUS 5', 8.95, 10.0], ['LEVITICUS 5', 11.5, 13.2], ['LEVITICUS 5', 14.1, 15.0], ['LEVITICUS 5', 15.75, 16.9], ['LEVITICUS 5', 17.35, 18.5], ['LEVITICUS 5', 20.5, 21.85], ['LEVITICUS 5', 22.15, 23.5], ['LEVITICUS 5', 23.8, 24.6], ['LEVITICUS 5', 24.95, 26.1], ['LEVITICUS 5', 27.4, 28.2], ['LEVITICUS 5', 28.45, 29.6], ['LEVITICUS 5', 29.9, 31.2], ['LEVITICUS 5', 33.8, 35.2], ['LEVITICUS 5', 35.6, 36.7], ['LEVITICUS 5', 37.4, 38.9], ['LEVITICUS 5', 40.5, 41.7], ['LEVITICUS 5', 43.1, 44.0], ['LEVITICUS 5', 44.25, 45.2], ['LEVITICUS 5', 46.5, 47.9], ['LEVITICUS 5', 49.0, 50.2], ['LEVITICUS 5', 50.45, 51.4], ['LEVITICUS 5', 51.8, 52.5], ['LEVITICUS 5', 52.8, 54.0], ['LEVITICUS 5', 55.6, 56.5], ['LEVITICUS 5', 56.75, 58.1], ['LEVITICUS 5', 58.5, 60.2]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 5', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 67.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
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


