// The Living Word Films, Episode 105 - Leviticus 15. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world105.js';
import { makeReflect, RT } from './reflect105.js';
import { makeEnding, endingReady, drawEnding } from './end105.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs105.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 6.7, b1 17.7, b2 23.4, c1 29.8, c2 37.2, d1 42.6, d2 50.9, h1 62.0, h2 69.5, h3 74.3, h4 78.6, i 85.4
// phases of the world: 0-6.7 the LORD speaks of bodily discharges that made a person unclean for worship (15:1-2) | 6.7-17.7 a man with a discharge is unclean, and so is whatever he sits or lies on; whoever touches it must wash and is unclean until evening (15:2-12) | 17.7-23.4 when he is cleansed he waits seven days, washes and bathes in fresh water (15:13) | 23.4-29.8 on the eighth day he brings two turtledoves or pigeons to the priest, who offers them for him (15:14-15) | 29.8-42.6 a woman's monthly period makes her unclean for seven days with the same rules for bed and seat; a flow outside her period makes her unclean for as long as it lasts (15:19-27) | 42.6-50.9 when it stops she waits seven days, then brings two turtledoves or pigeons and the priest makes atonement for her (15:28-30) | 50.9-62.9 the LORD said to keep the Israelites apart from uncleanness so that they do not die through it by defiling his dwelling in their midst (15:31)
const S1 = [K(0.0, 0.0, P3(4.0, 9.5, 0.6), 0, 18, 4.8, { dy: 100 }), K(0.0, 1.6, P3(4.0, 9.7, 0.6), 0, 16, 3.8, { dy: 100 })];
const S2 = [K(1.5, 1.5, P3(4.0, 9.2, 0.1), 0, 36, 5.2, { dy: 110 }), K(1.5, 3.2, P3(4.0, 9.2, 0.1), 6, 34, 4.6, { dy: 110 })];
const S3 = [K(3.1, 3.1, P3(7.0, 10.3, 0.38), 30, 8, 1.1, { dy: 150 }), K(3.1, 5.2, P3(7.0, 10.3, 0.38), 35, 8, 0.95, { dy: 150 })];
const S4 = [K(5.1, 5.1, P3(6.9, 10.2, 0.42), 70, 6, 1.05, { dy: 145 }), K(5.1, 6.8, P3(6.7, 10.2, 0.42), 76, 6, 0.95, { dy: 145 })];
const S5 = [K(6.7, 6.7, P3(7.0, 10.3, 0.4), -20, 10, 1.0, { dy: 145 }), K(6.7, 9.6, P3(7.0, 10.3, 0.4), -15, 10, 0.85, { dy: 145 })];
const S6 = [K(9.5, 9.5, P3(7.0, 10.32, 0.18), 40, 14, 0.6, { dy: 150 }), K(9.5, 11.0, P3(7.0, 10.32, 0.18), 46, 14, 0.5, { dy: 150 })];
const S7 = [K(10.9, 10.9, P3(7.45, 10.62, 0.05), 30, 28, 0.7, { dy: 150 }), K(10.9, 12.7, P3(7.45, 10.62, 0.05), 36, 28, 0.62, { dy: 150 })];
const S8 = [K(12.6, 12.6, P3(7.4, 10.9, 0.3), 78, 8, 0.8, { dy: 150 }), K(12.6, 14.1, P3(7.4, 10.9, 0.3), 72, 8, 0.7, { dy: 150 })];
const S9 = [K(14.0, 14.0, P3(6.7, 11.27, 0.3), -35, 10, 0.8, { dy: 140 }), K(14.0, 15.0, P3(6.7, 11.27, 0.3), -30, 10, 0.7, { dy: 140 })];
const S10 = [K(14.9, 14.9, P3(6.85, 10.75, 0.35), 75, 8, 1.7, { dy: 140 }), K(14.9, 17.8, P3(6.8, 10.75, 0.35), 70, 8, 2.3, { dy: 140 })];
const S11 = [K(17.7, 17.7, P3(7.0, 10.3, 0.38), 20, 8, 1.0, { dy: 150 }), K(17.7, 19.1, P3(7.0, 10.3, 0.38), 24, 8, 0.9, { dy: 150 })];
const S12 = [K(19.0, 19.0, P3(6.4, 10.95, 0.12), 58, 24, 1.1, { dy: 100 }), K(19.0, 20.4, P3(6.4, 10.95, 0.12), 64, 24, 0.95, { dy: 100 })];
const S13 = [K(20.3, 20.3, P3(7.8, 8.85, 0.25), 75, 16, 1.2, { dy: 150 }), K(20.3, 21.1, P3(7.8, 8.85, 0.25), 80, 16, 1.0, { dy: 150 })];
const S14 = [K(21.0, 21.0, P3(8.0, 8.7, 0.3), 65, 12, 1.1, { dy: 150 }), K(21.0, 23.5, P3(8.0, 8.7, 0.3), 70, 12, 0.9, { dy: 150 })];
const S15 = [K(23.4, 23.4, P3(5.5, 10.3, 0.5), 10, 14, 4.5, { dy: 120 }), K(23.4, 24.4, P3(5.4, 10.4, 0.5), 8, 12, 3.8, { dy: 120 })];
const S16 = [K(24.3, 24.3, P3(6.6, 10.8, 0.3), 20, 8, 1.2, { dy: 145 }), K(24.3, 25.1, P3(6.2, 11.0, 0.3), 20, 8, 1.1, { dy: 145 })];
const S17 = [K(25.0, 25.0, P3(6.3, 10.95, 0.25), -58, 8, 0.5, { dy: 150 }), K(25.0, 26.6, P3(4.75, 11.2, 0.25), -58, 8, 0.48, { dy: 150 })];
const S18 = [K(26.5, 26.5, P3(3.95, 11.1, 0.38), 0, 8, 1.1, { dy: 150 }), K(26.5, 27.6, P3(3.95, 11.1, 0.38), 4, 8, 0.9, { dy: 150 })];
const S19 = [K(27.5, 27.5, P3(3.95, 11.05, 0.38), -30, 3, 1.0, { dy: 155 }), K(27.5, 29.9, P3(3.95, 11.05, 0.38), -26, 3, 0.85, { dy: 155 })];
const S20 = [K(29.8, 29.8, P3(1.85, 10.2, 0.3), 75, 10, 0.9, { dy: 150 }), K(29.8, 31.4, P3(1.85, 10.2, 0.3), 68, 10, 0.8, { dy: 150 })];
const S21 = [K(31.3, 31.3, P3(1.6, 9.95, 0.32), -10, 8, 0.95, { dy: 145 }), K(31.3, 33.8, P3(1.5, 9.85, 0.3), -6, 8, 0.8, { dy: 145 })];
const S22 = [K(33.7, 33.7, P3(1.0, 10.35, 0.05), -30, 28, 0.7, { dy: 150 }), K(33.7, 35.1, P3(1.0, 10.35, 0.05), -24, 28, 0.62, { dy: 150 })];
const S23 = [K(35.0, 35.0, P3(1.25, 10.1, 0.2), 20, 12, 1.0, { dy: 150 }), K(35.0, 37.3, P3(1.25, 10.1, 0.2), 24, 12, 0.9, { dy: 150 })];
const S24 = [K(37.2, 37.2, P3(1.5, 9.85, 0.38), 40, 8, 1.0, { dy: 150 }), K(37.2, 39.2, P3(1.5, 9.85, 0.38), 46, 8, 0.85, { dy: 150 })];
const S25 = [K(39.1, 39.1, P3(1.5, 9.85, 0.38), 35, 8, 1.0, { dy: 140 }), K(39.1, 42.6, P3(2.5, 9.6, 0.45), 55, 10, 3.2, { dy: 140 })];
const S26 = [K(42.6, 42.6, P3(1.5, 9.85, 0.45), 30, 8, 1.1, { dy: 150 }), K(42.6, 43.6, P3(1.5, 9.85, 0.45), 34, 8, 0.95, { dy: 150 })];
const S27 = [K(43.5, 43.5, P3(0.65, 10.0, 0.1), -55, 22, 1.0, { dy: 150 }), K(43.5, 45.4, P3(0.7, 10.0, 0.1), -50, 22, 0.9, { dy: 150 })];
const S28 = [K(45.3, 45.3, P3(2.2, 10.4, 0.3), 40, 8, 1.2, { dy: 145 }), K(45.3, 47.1, P3(3.4, 11.45, 0.3), 40, 8, 1.0, { dy: 145 })];
const S29 = [K(47.0, 47.0, P3(3.6, 11.6, 0.25), -45, 8, 0.6, { dy: 150 }), K(47.0, 48.1, P3(4.3, 11.45, 0.25), -45, 8, 0.55, { dy: 150 })];
const S30 = [K(48.1, 48.1, P3(4.05, 11.13, 0.38), -45, 4, 1.0, { dy: 160 }), K(48.1, 51.0, P3(4.05, 11.13, 0.38), -40, 4, 0.85, { dy: 160 })];
const S31 = [K(50.9, 50.9, P3(4.0, 9.6, 0.5), 0, 18, 4.2, { dy: 100 }), K(50.9, 52.4, P3(4.0, 9.6, 0.5), 0, 16, 3.6, { dy: 100 })];
const S32 = [K(52.3, 52.3, P3(4.0, 9.2, 0.1), 10, 38, 5.2, { dy: 110 }), K(52.3, 55.5, P3(4.0, 9.2, 0.1), 0, 34, 4.6, { dy: 110 })];
const S33 = [K(55.4, 55.4, P3(6.0, 10.0, 0.35), -64, 10, 2.4, { dy: 140 }), K(55.4, 57.6, P3(5.6, 10.0, 0.35), -72, 10, 2.2, { dy: 140 })];
const S34 = [K(57.5, 57.5, P3(4.0, 8.6, 0.5), 0, 10, 2.4, { dy: 110 }), K(57.5, 59.0, P3(4.0, 8.7, 0.5), 0, 10, 2.0, { dy: 110 })];
const S35 = [K(58.9, 58.9, P3(4.0, 9.2, 0.5), 0, 14, 3.2, { dy: 120 }), K(58.9, 62.9, P3(4.0, 9.0, 0.7), 0, 24, 5.4, { dy: 120 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('lord', S1, { xin: 0 }), landShot('spoke', S2, { xin: 0 }), landShot('unclean1', S3, { xin: 0 }), landShot('worship', S4, { xin: 0 }), landShot('man', S5, { xin: 0 }), landShot('stool', S6, { xin: 0 }), landShot('bed', S7, { xin: 0 }), landShot('touches', S8, { xin: 0 }), landShot('wash', S9, { xin: 0 }), landShot('evening', S10, { xin: 0 }), landShot('cleansed', S11, { xin: 0 }), landShot('waits', S12, { xin: 0 }), landShot('washes', S13, { xin: 0 }), landShot('bathes', S14, { xin: 0 }), landShot('eighth', S15, { xin: 0 }), landShot('brings', S16, { xin: 0 }), landShot('doves', S17, { xin: 0 }), landShot('priest', S18, { xin: 0 }), landShot('offers', S19, { xin: 0 }), landShot('woman', S20, { xin: 0 }), landShot('unclean2', S21, { xin: 0 }), landShot('same', S22, { xin: 0 }), landShot('bedseat', S23, { xin: 0 }), landShot('flow', S24, { xin: 0 }), landShot('lasts', S25, { xin: 0 }), landShot('stops', S26, { xin: 0 }), landShot('waitsw', S27, { xin: 0 }), landShot('brings2', S28, { xin: 0 }), landShot('pigeons', S29, { xin: 0 }), landShot('atone', S30, { xin: 0 }), landShot('lordsaid', S31, { xin: 0 }), landShot('keep', S32, { xin: 0 }), landShot('sothat', S33, { xin: 0 }), landShot('defiling', S34, { xin: 0 }), landShot('midst', S35, { xin: 0 }),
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
  { l: ['BODILY', 'DISCHARGES'], a: 1.65, b: 3.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['UNCLEAN', 'FOR WORSHIP'], a: 4.5, b: 6.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A MAN WITH', 'A DISCHARGE'], a: 6.8, b: 8.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['UNCLEAN'], a: 8.5, b: 9.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WHATEVER', 'HE SITS'], a: 10.2, b: 11.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OR LIES ON'], a: 11.4, b: 12.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WHOEVER', 'TOUCHES IT'], a: 12.9, b: 14.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MUST WASH'], a: 14.15, b: 14.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['UNCLEAN', 'UNTIL EVENING'], a: 15.3, b: 17.4, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['WHEN HE IS', 'CLEANSED'], a: 17.8, b: 18.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SEVEN DAYS'], a: 19.45, b: 20.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE WASHES'], a: 20.4, b: 20.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BATHES IN', 'FRESH WATER'], a: 21.15, b: 23.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE EIGHTH', 'DAY'], a: 23.45, b: 24.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWO TURTLEDOVES', 'OR PIGEONS'], a: 24.9, b: 26.5, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE PRIEST'], a: 26.65, b: 27.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OFFERS THEM', 'FOR HIM'], a: 27.95, b: 29.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["A WOMAN'S", 'PERIOD'], a: 29.95, b: 31.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['UNCLEAN', 'SEVEN DAYS'], a: 31.85, b: 33.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE SAME', 'RULES'], a: 34.05, b: 35.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BED', 'AND SEAT'], a: 35.3, b: 36.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A FLOW OUTSIDE', 'HER PERIOD'], a: 37.3, b: 39.05, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AS LONG AS', 'IT LASTS'], a: 40.5, b: 42.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WHEN IT STOPS'], a: 42.65, b: 43.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['SHE WAITS', 'SEVEN DAYS'], a: 43.65, b: 45.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWO TURTLEDOVES', 'OR PIGEONS'], a: 45.6, b: 48.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ATONEMENT'], a: 49.05, b: 50.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'SAID'], a: 50.95, b: 52.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['KEEP THE', 'ISRAELITES APART'], a: 52.4, b: 54.2, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['UNCLEANNESS'], a: 54.3, b: 55.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SO THEY', 'DO NOT DIE'], a: 55.5, b: 57.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DEFILING', 'MY DWELLING'], a: 57.55, b: 58.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN THEIR', 'MIDST'], a: 59.0, b: 60.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NOTHING HERE', 'SAYS ANYONE', 'DID WRONG'], a: 62.05, b: 64.8, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['NATURAL', 'CONDITIONS', 'OF THE BODY'], a: 65.5, b: 68.9, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE REASON', 'GIVEN'], a: 69.55, b: 70.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD LIVED IN', 'THE MIDST OF', 'HIS PEOPLE'], a: 71.0, b: 73.95, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['MAYBE YOU ARE', 'EMBARRASSED'], a: 74.35, b: 75.95, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['BY YOUR BODY', 'OR ILLNESS'], a: 76.0, b: 78.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD DID NOT', 'TURN FROM', 'HIS PEOPLE'], a: 78.65, b: 80.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['BRING HIM', 'YOUR WHOLE LIFE'], a: 80.9, b: 83.6, y: 330, size: 88, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 105', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 15', 1.85, 3.4], ['LEVITICUS 15', 4.7, 6.3], ['LEVITICUS 15', 7.0, 8.4], ['LEVITICUS 15', 8.7, 9.5], ['LEVITICUS 15', 10.4, 11.3], ['LEVITICUS 15', 11.6, 12.7], ['LEVITICUS 15', 13.1, 14.0], ['LEVITICUS 15', 14.35, 14.9], ['LEVITICUS 15', 15.5, 17.4], ['LEVITICUS 15', 18.0, 18.95], ['LEVITICUS 15', 19.65, 20.3], ['LEVITICUS 15', 20.6, 20.95], ['LEVITICUS 15', 21.35, 23.0], ['LEVITICUS 15', 23.65, 24.3], ['LEVITICUS 15', 25.1, 26.5], ['LEVITICUS 15', 26.85, 27.5], ['LEVITICUS 15', 28.15, 29.5], ['LEVITICUS 15', 30.15, 31.3], ['LEVITICUS 15', 32.05, 33.5], ['LEVITICUS 15', 34.25, 35.0], ['LEVITICUS 15', 35.5, 36.9], ['LEVITICUS 15', 37.5, 39.05], ['LEVITICUS 15', 40.7, 42.4], ['LEVITICUS 15', 42.85, 43.5], ['LEVITICUS 15', 43.85, 45.3], ['LEVITICUS 15', 45.8, 48.0], ['LEVITICUS 15', 49.25, 50.6], ['LEVITICUS 15', 51.15, 52.2], ['LEVITICUS 15', 52.6, 54.2], ['LEVITICUS 15', 54.5, 55.4], ['LEVITICUS 15', 55.7, 57.4], ['LEVITICUS 15', 57.75, 58.95], ['LEVITICUS 15', 59.2, 60.0]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 15', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


