// The Living Word Films, Episode 97 - Leviticus 7. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world97.js';
import { makeReflect, RT } from './reflect97.js';
import { makeEnding, endingReady, drawEnding } from './end97.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs97.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 8.9, b1 17.3, b2 25.1, c1 32.6, c2 37.5, d1 42.6, d2 51.0, h1 62.5, h2 67.4, h3 73.0, h4 82.0, i 85.4
// phases of the world: 0-2.6 the LORD gave Moses the law (7:1) | 2.6-8.7 the law of the guilt offering is most holy, the priests eat it in a holy place (7:1-6) | 8.7-22.9 the communion sacrifice for a thanksgiving: loaves and flat cakes mixed with oil, the meat eaten on the day it is offered, none left until morning (7:11-15) | 22.9-34.3 a vow offering or a freewill offering may be eaten that day and the next (7:16) | 34.3-37.3 what is left on the third day is burned, not eaten (7:17-18) | 37.3-42.4 the LORD forbids the fat and the blood (7:22-27) | 42.4-50.9 the breast and the right thigh are the priests' lasting due from the Israelites (7:28-36) | 50.9-62.9 these are the laws the LORD gave Moses on Mount Sinai, on the day he commanded Israel to bring their offerings (7:37-38)
const S1 = [K(0.0, 0.0, P3(3.9, 11.15, 0.28), 4, 5, 0.9, { dy: 170 }), K(0.0, 1.4, P3(3.9, 11.15, 0.3), 12, 6, 0.7, { dy: 170 })];
const S2 = [K(1.3, 1.3, P3(3.85, 9.4, 0.3), 14, 8, 1.2, { dy: 140 }), K(1.3, 2.7, P3(3.9, 9.4, 0.3), 4, 8, 1.0, { dy: 140 })];
const S3 = [K(2.6, 2.6, P3(4.0, 10.5, 0.3), -20, 7, 1.0, { dy: 160 }), K(2.6, 4.1, P3(4.0, 10.5, 0.32), -12, 7, 0.8, { dy: 160 })];
const S4 = [K(4.0, 4.0, P3(4.0, 9.0, 0.62), -8, 12, 1.5, { dy: 150 }), K(4.0, 5.5, P3(4.0, 9.0, 0.7), -4, 16, 1.0, { dy: 150 })];
const S5 = [K(5.4, 5.4, P3(3.95, 10.1, 0.32), -14, 7, 1.9, { dy: 150 }), K(5.4, 6.8, P3(4.0, 10.1, 0.32), -8, 7, 1.6, { dy: 150 })];
const S6 = [K(6.7, 6.7, P3(4.0, 9.8, 0.55), 0, 10, 2.6, { dy: 110 }), K(6.7, 8.8, P3(4.0, 9.6, 0.6), 0, 10, 2.2, { dy: 110 })];
const S7 = [K(8.7, 8.7, P3(5.0, 12.0, 0.25), -70, 8, 1.5, { dy: 150 }), K(8.7, 10.6, P3(3.9, 11.9, 0.25), -62, 8, 1.2, { dy: 150 })];
const S8 = [K(10.5, 10.5, P3(3.2, 11.7, 0.35), 24, 6, 1.1, { dy: 170 }), K(10.5, 12.6, P3(3.2, 11.7, 0.35), 16, 6, 0.9, { dy: 170 })];
const S9 = [K(12.5, 12.5, P3(3.3, 11.75, 0.34), -30, 6, 0.8, { dy: 180 }), K(12.5, 14.2, P3(3.3, 11.75, 0.34), -22, 6, 0.7, { dy: 180 })];
const S10 = [K(14.1, 14.1, P3(3.45, 11.8, 0.06), 30, 24, 0.55, { dy: 190 }), K(14.1, 15.3, P3(3.45, 11.8, 0.06), 22, 24, 0.45, { dy: 190 })];
const S11 = [K(15.2, 15.2, P3(3.5, 11.8, 0.12), -28, 12, 0.55, { dy: 190 }), K(15.2, 17.2, P3(3.5, 11.8, 0.12), -20, 12, 0.45, { dy: 190 })];
const S12 = [K(17.1, 17.1, P3(3.35, 11.75, 0.2), -15, 10, 1.15, { dy: 170 }), K(17.1, 19.3, P3(3.35, 11.75, 0.2), -8, 10, 0.95, { dy: 170 })];
const S13 = [K(19.2, 19.2, P3(3.35, 11.7, 0.25), 22, 8, 0.85, { dy: 180 }), K(19.2, 20.4, P3(3.35, 11.7, 0.25), 14, 8, 0.7, { dy: 180 })];
const S14 = [K(20.3, 20.3, P3(3.6, 11.2, 0.4), -30, 12, 2.2, { dy: 110 }), K(20.3, 21.7, P3(3.6, 11.2, 0.4), -24, 12, 1.9, { dy: 110 })];
const S15 = [K(21.6, 21.6, P3(3.35, 11.8, 0.08), 20, 18, 0.5, { dy: 190 }), K(21.6, 23.0, P3(3.35, 11.8, 0.08), 12, 18, 0.42, { dy: 190 })];
const S16 = [K(22.9, 22.9, P3(2.4, 12.0, 0.3), 20, 5, 1.4, { dy: 140 }), K(22.9, 24.8, P3(1.4, 12.1, 0.3), 24, 5, 1.3, { dy: 140 })];
const S17 = [K(24.7, 24.7, P3(4.35, 10.8, 0.3), -18, 8, 0.85, { dy: 180 }), K(24.7, 26.5, P3(4.35, 10.8, 0.3), -10, 8, 0.7, { dy: 180 })];
const S18 = [K(26.4, 26.4, P3(1.0, 11.65, 0.3), 28, 7, 0.8, { dy: 180 }), K(26.4, 27.7, P3(1.0, 11.65, 0.3), 20, 7, 0.7, { dy: 180 })];
const S19 = [K(27.6, 27.6, P3(1.2, 11.8, 0.2), 28, 9, 1.1, { dy: 170 }), K(27.6, 29.0, P3(1.2, 11.8, 0.2), 20, 9, 0.95, { dy: 170 })];
const S20 = [K(28.9, 28.9, P3(1.2, 11.8, 0.12), 30, 12, 0.65, { dy: 190 }), K(28.9, 30.6, P3(1.2, 11.8, 0.12), 22, 12, 0.55, { dy: 190 })];
const S21 = [K(30.5, 30.5, P3(1.2, 11.8, 0.18), 28, 10, 0.8, { dy: 180 }), K(30.5, 32.5, P3(1.2, 11.8, 0.18), 20, 10, 0.7, { dy: 180 })];
const S22 = [K(32.4, 32.4, P3(1.2, 11.7, 0.15), 26, 12, 0.7, { dy: 190 }), K(32.4, 34.4, P3(1.2, 11.7, 0.15), 18, 12, 0.6, { dy: 190 })];
const S23 = [K(34.3, 34.3, P3(0.5, 11.2, 0.25), 50, 6, 1.1, { dy: 150 }), K(34.3, 35.7, P3(-0.5, 10.9, 0.25), 56, 6, 0.95, { dy: 150 })];
const S24 = [K(35.6, 35.6, P3(-0.7, 10.9, 0.3), 52, 6, 0.85, { dy: 170 }), K(35.6, 37.4, P3(-0.7, 10.9, 0.3), 44, 6, 0.7, { dy: 170 })];
const S25 = [K(37.3, 37.3, P3(4.1, 10.6, 0.35), -28, 8, 0.9, { dy: 170 }), K(37.3, 38.9, P3(4.1, 10.6, 0.38), -20, 8, 0.75, { dy: 170 })];
const S26 = [K(38.8, 38.8, P3(4.0, 10.15, 0.4), 14, 16, 0.65, { dy: 180 }), K(38.8, 40.4, P3(4.0, 10.15, 0.45), 8, 16, 0.55, { dy: 180 })];
const S27 = [K(40.3, 40.3, P3(3.35, 11.55, 0.28), 22, 7, 0.85, { dy: 170 }), K(40.3, 42.5, P3(3.35, 11.55, 0.28), 14, 7, 0.7, { dy: 170 })];
const S28 = [K(42.4, 42.4, P3(3.95, 10.85, 0.32), -20, 7, 1.0, { dy: 170 }), K(42.4, 43.9, P3(3.95, 10.85, 0.32), -12, 7, 0.85, { dy: 170 })];
const S29 = [K(43.8, 43.8, P3(4.0, 10.62, 0.26), -22, 16, 0.42, { dy: 200 }), K(43.8, 45.7, P3(4.0, 10.62, 0.26), -14, 16, 0.36, { dy: 200 })];
const S30 = [K(45.6, 45.6, P3(4.0, 10.3, 0.4), 0, 9, 1.3, { dy: 150 }), K(45.6, 47.7, P3(4.0, 10.2, 0.45), 0, 10, 1.1, { dy: 150 })];
const S31 = [K(47.6, 47.6, P3(2.4, 10.85, 0.3), 66, 7, 1.6, { dy: 150 }), K(47.6, 49.1, P3(2.5, 10.85, 0.3), 58, 7, 1.5, { dy: 150 })];
const S32 = [K(49.0, 49.0, P3(3.4, 11.0, 0.4), -25, 24, 3.0, { dy: 100 }), K(49.0, 51.0, P3(3.4, 11.0, 0.4), -18, 24, 2.6, { dy: 100 })];
const S33 = [K(50.9, 50.9, P3(3.85, 9.4, 0.3), -18, 8, 1.2, { dy: 140 }), K(50.9, 52.1, P3(3.85, 9.4, 0.3), -10, 8, 1.0, { dy: 140 })];
const S34 = [K(52.0, 52.0, P3(3.85, 9.45, 0.4), 24, 6, 0.9, { dy: 160 }), K(52.0, 53.6, P3(3.85, 9.45, 0.45), 16, 6, 0.75, { dy: 160 })];
const S35 = [K(53.5, 53.5, P3(5.0, 5.5, 1.3), 0, 18, 3.6, { dy: 100 }), K(53.5, 55.3, P3(5.0, 5.5, 1.4), -6, 18, 3.2, { dy: 100 })];
const S36 = [K(55.2, 55.2, P3(3.8, 11.0, 0.4), -10, 17, 2.4, { dy: 120 }), K(55.2, 57.2, P3(3.8, 11.0, 0.4), -4, 17, 2.0, { dy: 120 })];
const S37 = [K(57.1, 57.1, P3(4.0, 10.9, 0.35), -18, 8, 1.8, { dy: 140 }), K(57.1, 59.1, P3(4.0, 10.9, 0.38), -10, 8, 1.5, { dy: 140 })];
const S38 = [K(59.0, 59.0, P3(4.0, 10.0, 0.5), 0, 10, 1.8, { dy: 90 }), K(59.0, 61.9, P3(4.0, 9.6, 0.5), 0, 12, 2.6, { dy: 90 }), K(59.0, 62.9, P3(4.0, 9.2, 1.0), 0, 12, 3.0, { dy: 90 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('told', S2, { xin: 0 }), landShot('law', S3, { xin: 0 }), landShot('holy', S4, { xin: 0 }), landShot('priests', S5, { xin: 0 }), landShot('place', S6, { xin: 0 }), landShot('communion', S7, { xin: 0 }), landShot('thanks', S8, { xin: 0 }), landShot('loaves', S9, { xin: 0 }), landShot('cakes', S10, { xin: 0 }), landShot('oil', S11, { xin: 0 }), landShot('meat', S12, { xin: 0 }), landShot('eaten', S13, { xin: 0 }), landShot('day', S14, { xin: 0 }), landShot('none', S15, { xin: 0 }), landShot('morning', S16, { xin: 0 }), landShot('vow', S17, { xin: 0 }), landShot('freewill', S18, { xin: 0 }), landShot('thatday', S19, { xin: 0 }), landShot('leftover', S20, { xin: 0 }), landShot('nextday', S21, { xin: 0 }), landShot('third', S22, { xin: 0 }), landShot('burned', S23, { xin: 0 }), landShot('noteaten', S24, { xin: 0 }), landShot('forbids', S25, { xin: 0 }), landShot('fat', S26, { xin: 0 }), landShot('neither', S27, { xin: 0 }), landShot('receive', S28, { xin: 0 }), landShot('breastthigh', S29, { xin: 0 }), landShot('sacrifices', S30, { xin: 0 }), landShot('due', S31, { xin: 0 }), landShot('israelites', S32, { xin: 0 }), landShot('laws', S33, { xin: 0 }), landShot('gave', S34, { xin: 0 }), landShot('sinai', S35, { xin: 0 }), landShot('commanded', S36, { xin: 0 }), landShot('offerings', S37, { xin: 0 }), landShot('reach', S38, { xin: 0 }),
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
  { l: ['THE LORD GAVE', 'MOSES THE LAW'], a: 0.55, b: 2.55, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THE GUILT', 'OFFERING'], a: 2.6, b: 4.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOST HOLY'], a: 4.25, b: 5.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS', 'EAT IT'], a: 5.7, b: 6.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN A', 'HOLY PLACE'], a: 6.95, b: 8.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COMMUNION', 'SACRIFICE'], a: 9.45, b: 10.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A THANKSGIVING'], a: 11.55, b: 12.45, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['LOAVES'], a: 13.25, b: 14.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FLAT CAKES'], a: 14.05, b: 15.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MIXED WITH OIL'], a: 15.25, b: 16.6, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE MEAT'], a: 17.4, b: 17.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THANKSGIVING', 'OFFERING'], a: 18.0, b: 19.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MUST BE', 'EATEN'], a: 19.25, b: 20.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ON THE DAY', 'IT IS OFFERED'], a: 20.35, b: 21.75, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['NONE LEFT', 'UNTIL MORNING'], a: 22.1, b: 24.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['A VOW', 'OFFERING'], a: 25.15, b: 26.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A FREEWILL', 'OFFERING'], a: 26.45, b: 27.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EATEN', 'THAT DAY'], a: 27.9, b: 28.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WHAT IS', 'LEFT OVER'], a: 29.3, b: 30.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE NEXT DAY'], a: 30.7, b: 31.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ON THE', 'THIRD DAY'], a: 33.5, b: 34.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MUST BE', 'BURNED'], a: 34.35, b: 35.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NOT EATEN'], a: 35.7, b: 36.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'FORBIDS'], a: 37.95, b: 38.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE FAT'], a: 38.9, b: 39.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND THE BLOOD'], a: 39.5, b: 40.35, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['YOU SHALL EAT', 'NEITHER'], a: 40.4, b: 41.8, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS', 'RECEIVE'], a: 42.65, b: 43.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE BREAST'], a: 43.7, b: 44.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE RIGHT THIGH'], a: 44.65, b: 45.45, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['OF THE COMMUNION', 'SACRIFICES'], a: 45.5, b: 47.1, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['A LASTING', 'DUE'], a: 47.7, b: 48.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FROM THE', 'ISRAELITES'], a: 48.75, b: 50.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THESE ARE', 'THE LAWS'], a: 51.0, b: 52.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LORD GAVE', 'MOSES'], a: 52.1, b: 53.55, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['ON MOUNT', 'SINAI'], a: 53.6, b: 54.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE DAY HE', 'COMMANDED ISRAEL'], a: 55.35, b: 57.15, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['TO BRING THEIR', 'OFFERINGS'], a: 57.2, b: 58.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A THANK-YOU', 'OFFERING'], a: 62.6, b: 64.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EATEN THE', 'SAME DAY'], a: 64.4, b: 65.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GRATITUDE'], a: 67.45, b: 68.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SPOKEN TODAY'], a: 68.7, b: 69.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT STORED'], a: 70.0, b: 71.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SOMEONE', 'HELPED YOU'], a: 73.45, b: 74.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU NEVER', 'TOLD THEM'], a: 75.3, b: 76.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MAYBE', 'GOD DID'], a: 77.1, b: 78.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU NEVER', 'THANKED HIM'], a: 78.75, b: 80.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SAY IT', 'TODAY'], a: 82.0, b: 83.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHILE IT', 'IS FRESH'], a: 83.2, b: 84.6, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 97', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 7', 0.75, 2.55], ['LEVITICUS 7', 2.8, 4.0], ['LEVITICUS 7', 4.45, 5.3], ['LEVITICUS 7', 5.9, 6.9], ['LEVITICUS 7', 7.15, 8.2], ['LEVITICUS 7', 9.65, 10.9], ['LEVITICUS 7', 11.75, 12.45], ['LEVITICUS 7', 13.45, 14.0], ['LEVITICUS 7', 14.25, 15.2], ['LEVITICUS 7', 15.45, 16.6], ['LEVITICUS 7', 17.6, 17.95], ['LEVITICUS 7', 18.2, 19.2], ['LEVITICUS 7', 19.45, 20.3], ['LEVITICUS 7', 20.55, 21.75], ['LEVITICUS 7', 22.3, 24.1], ['LEVITICUS 7', 25.35, 26.3], ['LEVITICUS 7', 26.65, 27.8], ['LEVITICUS 7', 28.1, 28.85], ['LEVITICUS 7', 29.5, 30.5], ['LEVITICUS 7', 30.9, 31.7], ['LEVITICUS 7', 33.7, 34.3], ['LEVITICUS 7', 34.55, 35.6], ['LEVITICUS 7', 35.9, 36.9], ['LEVITICUS 7', 38.15, 38.85], ['LEVITICUS 7', 39.1, 39.45], ['LEVITICUS 7', 39.7, 40.35], ['LEVITICUS 7', 40.6, 41.8], ['LEVITICUS 7', 42.85, 43.65], ['LEVITICUS 7', 43.9, 44.6], ['LEVITICUS 7', 44.85, 45.45], ['LEVITICUS 7', 45.7, 47.1], ['LEVITICUS 7', 47.9, 48.75], ['LEVITICUS 7', 48.95, 50.2], ['LEVITICUS 7', 51.2, 52.05], ['LEVITICUS 7', 52.3, 53.55], ['LEVITICUS 7', 53.8, 54.9], ['LEVITICUS 7', 55.55, 57.15], ['LEVITICUS 7', 57.4, 58.7]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 7', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


