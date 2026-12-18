// The Living Word Films, Episode 103 - Leviticus 13. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world103.js';
import { makeReflect, RT } from './reflect103.js';
import { makeEnding, endingReady, drawEnding } from './end103.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs103.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 11.0, b1 17.2, b2 24.1, c1 32.6, c2 36.3, d1 43.2, d2 53.1, h1 62.0, h2 67.9, h3 72.4, h4 78.6, i 85.4
// phases of the world: 0-2.95 the LORD speaks to Moses and Aaron (13:1) | 2.95-10.9 a swelling, a rash or a spot is brought to the priest (13:2) | 10.9-17.1 the first man is examined and declared unclean (13:3) | 17.1-23.5 the second man is kept apart seven days and examined again (13:4-5) | 23.5-32.4 the mark has faded, he is clean and washes his clothes (13:6) | 32.4-36.2 the third mans mark has spread and he is declared unclean (13:7-8) | 36.2-43.1 the same examination for boils, burns, sores on the head or beard (13:18-44) | 43.1-52.6 torn clothes, loose hair, a cloth over the lip, unclean, unclean (13:45) | 52.6-62.9 he lives alone, outside the camp (13:46)
const S1 = [K(0.0, 0.0, P3(4.0, 9.6, 0.7), 0, 20, 3.4, { dy: 100 }), K(0.0, 1.4, P3(3.9, 10.0, 0.6), 0, 18, 2.7, { dy: 100 })];
const S2 = [K(1.3, 1.3, P3(3.2, 10.95, 0.45), 30, 8, 1.2, { dy: 165 }), K(1.3, 2.3, P3(3.2, 10.95, 0.45), 20, 8, 1.0, { dy: 165 })];
const S3 = [K(2.2, 2.2, P3(3.75, 11.05, 0.45), -35, 8, 1.1, { dy: 165 }), K(2.2, 3.05, P3(3.75, 11.05, 0.45), -30, 8, 0.95, { dy: 165 })];
const S4 = [K(2.95, 2.95, P3(5.3, 11.7, 0.42), -30, 8, 1.1, { dy: 165 }), K(2.95, 4.6, P3(5.3, 11.7, 0.42), -25, 8, 0.9, { dy: 165 })];
const S5 = [K(4.5, 4.5, P3(3.7, 11.8, 0.35), -62, 11, 3.0, { dy: 115 }), K(4.5, 5.5, P3(3.6, 11.8, 0.35), -70, 12, 2.6, { dy: 115 })];
const S6 = [K(5.4, 5.4, P3(5.3, 11.7, 0.3), -30, 8, 0.7, { dy: 150 }), K(5.4, 6.55, P3(5.3, 11.7, 0.3), -26, 8, 0.6, { dy: 150 })];
const S7 = [K(6.45, 6.45, P3(3.2, 12.0, 0.3), -30, 8, 0.7, { dy: 150 }), K(6.45, 7.4, P3(3.2, 12.0, 0.3), -24, 8, 0.6, { dy: 150 })];
const S8 = [K(7.3, 7.3, P3(2.3, 11.8, 0.3), -30, 8, 0.7, { dy: 150 }), K(7.3, 8.2, P3(2.3, 11.8, 0.3), -24, 8, 0.6, { dy: 150 })];
const S9 = [K(8.1, 8.1, P3(2.3, 11.8, 0.42), -30, 6, 1.0, { dy: 165 }), K(8.1, 9.3, P3(2.3, 11.8, 0.42), -25, 6, 0.85, { dy: 165 })];
const S10 = [K(9.2, 9.2, P3(4.9, 11.6, 0.35), -55, 10, 2.0, { dy: 140 }), K(9.2, 11.0, P3(4.3, 11.2, 0.35), -50, 10, 1.6, { dy: 140 })];
const S11 = [K(10.9, 10.9, P3(4.1, 11.12, 0.4), -15, 8, 1.3, { dy: 145 }), K(10.9, 12.3, P3(4.1, 11.12, 0.4), -10, 8, 1.1, { dy: 145 })];
const S12 = [K(12.2, 12.2, P3(4.15, 11.15, 0.35), 10, 8, 0.55, { dy: 150 }), K(12.2, 13.3, P3(4.15, 11.15, 0.35), 14, 8, 0.45, { dy: 150 })];
const S13 = [K(13.2, 13.2, P3(3.9, 11.08, 0.5), 45, 6, 0.7, { dy: 165 }), K(13.2, 14.9, P3(3.9, 11.08, 0.5), 40, 6, 0.6, { dy: 165 })];
const S14 = [K(14.8, 14.8, P3(4.0, 11.1, 0.45), 25, 4, 1.0, { dy: 165 }), K(14.8, 15.8, P3(4.0, 11.1, 0.45), 20, 4, 0.9, { dy: 165 })];
const S15 = [K(15.7, 15.7, P3(4.4, 11.2, 0.4), -60, 8, 1.0, { dy: 165 }), K(15.7, 17.2, P3(4.4, 11.2, 0.4), -55, 8, 0.9, { dy: 165 })];
const S16 = [K(17.1, 17.1, P3(4.1, 11.12, 0.4), -20, 8, 1.4, { dy: 145 }), K(17.1, 18.8, P3(4.1, 11.12, 0.4), -14, 8, 1.2, { dy: 145 })];
const S17 = [K(18.7, 18.7, P3(3.3, 11.5, 0.4), -45, 8, 2.0, { dy: 140 }), K(18.7, 20.1, P3(2.0, 11.3, 0.4), -38, 8, 1.8, { dy: 140 })];
const S18 = [K(20.0, 20.0, P3(1.3, 11.25, 0.35), -15, 8, 1.6, { dy: 145 }), K(20.0, 20.8, P3(1.3, 11.25, 0.35), -10, 8, 1.3, { dy: 145 })];
const S19 = [K(20.7, 20.7, P3(1.35, 12.05, 0.1), -30, 24, 1.6, { dy: 150 }), K(20.7, 22.05, P3(1.35, 12.05, 0.1), -24, 24, 1.4, { dy: 150 })];
const S20 = [K(21.95, 21.95, P3(4.1, 11.12, 0.4), 10, 8, 1.3, { dy: 145 }), K(21.95, 23.6, P3(4.1, 11.12, 0.4), 14, 8, 1.1, { dy: 145 })];
const S21 = [K(23.5, 23.5, P3(4.15, 11.15, 0.35), 10, 8, 0.55, { dy: 150 }), K(23.5, 25.0, P3(4.15, 11.15, 0.35), 14, 8, 0.5, { dy: 150 })];
const S22 = [K(24.9, 24.9, P3(4.15, 11.15, 0.33), 15, 8, 0.45, { dy: 150 }), K(24.9, 26.4, P3(4.15, 11.15, 0.33), 8, 8, 0.4, { dy: 150 })];
const S23 = [K(26.3, 26.3, P3(3.9, 11.08, 0.5), 45, 6, 0.75, { dy: 165 }), K(26.3, 28.05, P3(3.9, 11.08, 0.5), 40, 6, 0.65, { dy: 165 })];
const S24 = [K(27.95, 27.95, P3(4.4, 11.2, 0.4), -65, 6, 1.0, { dy: 165 }), K(27.95, 29.9, P3(4.4, 11.2, 0.4), -60, 6, 0.85, { dy: 165 })];
const S25 = [K(29.8, 29.8, P3(6.3, 11.8, 0.3), -70, 16, 1.5, { dy: 145 }), K(29.8, 32.5, P3(6.3, 11.8, 0.3), -64, 16, 1.3, { dy: 145 })];
const S26 = [K(32.4, 32.4, P3(4.15, 11.15, 0.35), 10, 8, 0.6, { dy: 150 }), K(32.4, 33.6, P3(4.15, 11.15, 0.35), 14, 8, 0.5, { dy: 150 })];
const S27 = [K(33.5, 33.5, P3(4.16, 11.12, 0.42), -75, 6, 1.0, { dy: 160 }), K(33.5, 34.85, P3(4.16, 11.12, 0.42), -70, 6, 0.9, { dy: 160 })];
const S28 = [K(34.75, 34.75, P3(4.4, 11.2, 0.4), -60, 8, 0.95, { dy: 165 }), K(34.75, 36.3, P3(4.4, 11.2, 0.4), -55, 8, 0.85, { dy: 165 })];
const S29 = [K(36.2, 36.2, P3(4.1, 11.1, 0.4), -45, 10, 2.2, { dy: 140 }), K(36.2, 38.2, P3(4.1, 11.1, 0.4), -40, 10, 1.9, { dy: 140 })];
const S30 = [K(38.1, 38.1, P3(4.15, 11.1, 0.3), 8, 8, 0.55, { dy: 150 }), K(38.1, 39.8, P3(4.15, 11.1, 0.3), 12, 8, 0.5, { dy: 150 })];
const S31 = [K(39.7, 39.7, P3(4.15, 11.15, 0.3), 8, 8, 0.6, { dy: 150 }), K(39.7, 40.6, P3(4.15, 11.15, 0.3), 12, 8, 0.5, { dy: 150 })];
const S32 = [K(40.5, 40.5, P3(4.16, 11.12, 0.47), -60, 6, 0.55, { dy: 160 }), K(40.5, 41.9, P3(4.16, 11.12, 0.47), -55, 6, 0.5, { dy: 160 })];
const S33 = [K(41.8, 41.8, P3(4.16, 11.12, 0.41), -60, 6, 0.5, { dy: 160 }), K(41.8, 43.2, P3(4.16, 11.12, 0.41), -55, 6, 0.45, { dy: 160 })];
const S34 = [K(43.1, 43.1, P3(4.8, 11.5, 0.35), -60, 12, 3.0, { dy: 130 }), K(43.1, 44.7, P3(4.8, 11.5, 0.35), -64, 12, 2.6, { dy: 130 })];
const S35 = [K(44.6, 44.6, P3(5.1, 11.6, 0.15), -10, 6, 0.6, { dy: 150 }), K(44.6, 46.7, P3(5.1, 11.6, 0.15), -5, 6, 0.55, { dy: 150 })];
const S36 = [K(46.6, 46.6, P3(5.1, 11.6, 0.47), -25, 6, 0.6, { dy: 160 }), K(46.6, 48.2, P3(5.1, 11.6, 0.47), -20, 6, 0.5, { dy: 160 })];
const S37 = [K(48.1, 48.1, P3(5.1, 11.6, 0.47), -30, 6, 0.5, { dy: 160 }), K(48.1, 49.4, P3(5.1, 11.6, 0.47), -25, 6, 0.45, { dy: 160 })];
const S38 = [K(49.3, 49.3, P3(5.1, 11.6, 0.5), -45, 4, 1.2, { dy: 160 }), K(49.3, 50.65, P3(5.1, 11.6, 0.5), -40, 4, 1.0, { dy: 160 })];
const S39 = [K(50.55, 50.55, P3(5.0, 11.6, 0.4), -60, 10, 2.4, { dy: 140 }), K(50.55, 52.7, P3(5.0, 11.6, 0.4), -56, 10, 2.2, { dy: 140 })];
const S40 = [K(52.6, 52.6, P3(5.6, 11.5, 0.4), -70, 10, 2.0, { dy: 140 }), K(52.6, 54.7, P3(6.6, 11.2, 0.4), -66, 10, 1.8, { dy: 140 })];
const S41 = [K(54.6, 54.6, P3(6.6, 11.2, 0.4), -65, 10, 1.8, { dy: 140 }), K(54.6, 56.3, P3(7.4, 10.8, 0.4), -60, 10, 1.6, { dy: 140 })];
const S42 = [K(56.2, 56.2, P3(7.7, 10.55, 0.45), 0, 8, 1.4, { dy: 150 }), K(56.2, 57.4, P3(7.7, 10.55, 0.45), -6, 8, 1.2, { dy: 150 })];
const S43 = [K(57.3, 57.3, P3(7.6, 10.5, 0.4), -77, 20, 3.6, { dy: 130 }), K(57.3, 59.1, P3(7.6, 10.5, 0.4), -82, 20, 3.2, { dy: 130 })];
const S44 = [K(59.0, 59.0, P3(7.9, 10.5, 0.5), -80, 14, 2.5, { dy: 120 }), K(59.0, 62.9, P3(7.9, 10.5, 0.5), -92, 24, 5.0, { dy: 120 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('lord', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('aaron', S3, { xin: 0 }), landShot('skin', S4, { xin: 0 }), landShot('anyone', S5, { xin: 0 }), landShot('swelling', S6, { xin: 0 }), landShot('rash', S7, { xin: 0 }), landShot('spot', S8, { xin: 0 }), landShot('serious', S9, { xin: 0 }), landShot('brought', S10, { xin: 0 }), landShot('examines', S11, { xin: 0 }), landShot('mark', S12, { xin: 0 }), landShot('looks', S13, { xin: 0 }), landShot('declares', S14, { xin: 0 }), landShot('unclean', S15, { xin: 0 }), landShot('unclear', S16, { xin: 0 }), landShot('keeps', S17, { xin: 0 }), landShot('apart', S18, { xin: 0 }), landShot('seven', S19, { xin: 0 }), landShot('again', S20, { xin: 0 }), landShot('mark2', S21, { xin: 0 }), landShot('faded', S22, { xin: 0 }), landShot('clean', S23, { xin: 0 }), landShot('scab', S24, { xin: 0 }), landShot('washes', S25, { xin: 0 }), landShot('spread', S26, { xin: 0 }), landShot('declares2', S27, { xin: 0 }), landShot('unclean2', S28, { xin: 0 }), landShot('same', S29, { xin: 0 }), landShot('boils', S30, { xin: 0 }), landShot('burns', S31, { xin: 0 }), landShot('sores', S32, { xin: 0 }), landShot('beard', S33, { xin: 0 }), landShot('person', S34, { xin: 0 }), landShot('torn', S35, { xin: 0 }), landShot('hair', S36, { xin: 0 }), landShot('lip', S37, { xin: 0 }), landShot('cry', S38, { xin: 0 }), landShot('unc2', S39, { xin: 0 }), landShot('aslong', S40, { xin: 0 }), landShot('isunc', S41, { xin: 0 }), landShot('alone', S42, { xin: 0 }), landShot('outside', S43, { xin: 0 }), landShot('end', S44, { xin: 0 }),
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
  { l: ['MOSES'], a: 1.45, b: 2.15, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND AARON'], a: 2.3, b: 2.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SKIN', 'DISEASES'], a: 3.0, b: 4.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ANYONE'], a: 4.75, b: 5.35, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A SWELLING'], a: 5.5, b: 6.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A RASH'], a: 6.55, b: 7.25, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A SPOT'], a: 7.4, b: 8.05, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['MAY BE', 'SERIOUS'], a: 8.2, b: 9.15, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BROUGHT TO', 'THE PRIEST'], a: 9.4, b: 10.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PRIEST', 'EXAMINES'], a: 11.2, b: 12.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE MARK'], a: 12.3, b: 13.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['LOOKS LIKE', 'THE DISEASE'], a: 13.45, b: 14.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE DECLARES'], a: 14.95, b: 15.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['UNCLEAN'], a: 15.85, b: 16.9, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NOT CLEAR'], a: 17.5, b: 18.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['KEEPS THE', 'PERSON'], a: 19.2, b: 19.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['APART'], a: 20.1, b: 20.65, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SEVEN DAYS'], a: 20.8, b: 21.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EXAMINED', 'AGAIN'], a: 22.3, b: 23.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE MARK', 'HAS FADED'], a: 24.2, b: 25.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND NOT SPREAD'], a: 25.45, b: 26.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['DECLARED', 'CLEAN'], a: 26.9, b: 28.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ONLY', 'A SCAB'], a: 28.55, b: 29.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HE WASHES', 'HIS CLOTHES'], a: 30.3, b: 32.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IT HAS', 'SPREAD'], a: 32.65, b: 33.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['DECLARES HIM'], a: 34.0, b: 34.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['UNCLEAN'], a: 34.9, b: 36.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE SAME', 'EXAMINATION'], a: 36.45, b: 38.05, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BOILS'], a: 38.8, b: 39.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BURNS'], a: 39.8, b: 40.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SORES ON', 'THE HEAD'], a: 40.65, b: 41.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OR BEARD'], a: 41.95, b: 43.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WITH THE', 'DISEASE'], a: 43.8, b: 44.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TORN', 'CLOTHES'], a: 45.15, b: 46.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HAIR', 'LOOSE'], a: 46.9, b: 48.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['COVER HIS', 'UPPER LIP'], a: 48.25, b: 49.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CRY OUT'], a: 49.4, b: 50.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['UNCLEAN,', 'UNCLEAN'], a: 50.65, b: 52.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AS LONG AS', 'THE DISEASE'], a: 53.2, b: 54.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE IS', 'UNCLEAN'], a: 54.8, b: 56.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HE LIVES', 'ALONE'], a: 56.35, b: 57.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OUTSIDE', 'THE CAMP'], a: 57.4, b: 58.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A HARD', 'CHAPTER'], a: 62.85, b: 64.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WORSHIP,', 'NOT GUILT'], a: 65.6, b: 67.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PERSON', 'LIVED ALONE'], a: 68.5, b: 70.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A WARNING'], a: 70.85, b: 71.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SOMEONE', 'NEAR YOU'], a: 72.7, b: 73.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A SICKNESS,', 'A LABEL'], a: 74.5, b: 76.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A SECRET'], a: 76.75, b: 77.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['DO NOT LEAVE', 'THEM OUTSIDE'], a: 78.65, b: 80.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GO TO THEM'], a: 80.95, b: 82.4, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 103', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 13', 1.65, 2.15], ['LEVITICUS 13', 2.5, 2.95], ['LEVITICUS 13', 3.2, 4.45], ['LEVITICUS 13', 4.95, 5.35], ['LEVITICUS 13', 5.7, 6.4], ['LEVITICUS 13', 6.75, 7.25], ['LEVITICUS 13', 7.6, 8.05], ['LEVITICUS 13', 8.4, 9.15], ['LEVITICUS 13', 9.6, 10.8], ['LEVITICUS 13', 11.4, 12.15], ['LEVITICUS 13', 12.5, 13.1], ['LEVITICUS 13', 13.65, 14.75], ['LEVITICUS 13', 15.15, 15.65], ['LEVITICUS 13', 16.05, 16.9], ['LEVITICUS 13', 17.7, 18.6], ['LEVITICUS 13', 19.4, 19.95], ['LEVITICUS 13', 20.3, 20.65], ['LEVITICUS 13', 21.0, 21.9], ['LEVITICUS 13', 22.5, 23.4], ['LEVITICUS 13', 24.4, 25.4], ['LEVITICUS 13', 25.65, 26.3], ['LEVITICUS 13', 27.1, 28.0], ['LEVITICUS 13', 28.75, 29.75], ['LEVITICUS 13', 30.5, 32.0], ['LEVITICUS 13', 32.85, 33.45], ['LEVITICUS 13', 34.2, 34.75], ['LEVITICUS 13', 35.1, 36.0], ['LEVITICUS 13', 36.65, 38.05], ['LEVITICUS 13', 39.0, 39.6], ['LEVITICUS 13', 40.0, 40.45], ['LEVITICUS 13', 40.85, 41.75], ['LEVITICUS 13', 42.15, 43.0], ['LEVITICUS 13', 44.0, 44.55], ['LEVITICUS 13', 45.35, 46.5], ['LEVITICUS 13', 47.1, 48.0], ['LEVITICUS 13', 48.45, 49.25], ['LEVITICUS 13', 49.6, 50.5], ['LEVITICUS 13', 50.85, 52.4], ['LEVITICUS 13', 53.4, 54.55], ['LEVITICUS 13', 55.0, 56.1], ['LEVITICUS 13', 56.55, 57.25], ['LEVITICUS 13', 57.6, 58.9]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 13', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


