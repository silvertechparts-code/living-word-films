// The Living Word Films, Episode 99 - Leviticus 9. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world99.js';
import { makeReflect, RT } from './reflect99.js';
import { makeEnding, endingReady, drawEnding } from './end99.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs99.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 6.5, b1 15.0, b2 21.3, c1 30.0, c2 36.4, d1 46.5, d2 56.6, h1 62.5, h2 69.6, h3 74.2, h4 81.4, i 85.4
// phases of the world: 0-5.3 the eighth day, dawn: Moses calls Aaron, his sons and the elders of Israel (9:1) | 5.3-13.6 Aaron is to take a bull calf for a sin offering and a ram for a burnt offering, both without blemish (9:2) | 13.6-21.3 the Israelites are to bring their offerings, for today the LORD will appear (9:3-4) | 21.3-30.0 the community stands before the LORD; Moses: do as he commanded and his glory will appear (9:5-6) | 30.0-36.4 Aaron makes the offerings, first for himself, then for the people (9:7-21) | 36.4-46.5 Aaron raises his hands and blesses the people; Moses and Aaron go into the tent of meeting, come out and bless the people (9:22-23) | 46.5-56.2 the glory of the LORD appears to all the people, fire comes out from before the LORD and consumes the offering and the fat on the altar (9:23-24) | 56.2-62.9 the people shout for joy and fall on their faces (9:24)
const S1 = [K(0.0, 0.0, P3(4.0, 10.15, 0.25), 20, 8, 0.7, { dy: 170 }), K(0.0, 1.4, P3(4.0, 10.0, 0.4), 10, 20, 1.2, { dy: 170 })];
const S2 = [K(1.3, 1.3, P3(3.9, 9.9, 0.3), 10, 10, 1.9, { dy: 150 }), K(1.3, 3.1, P3(3.85, 9.9, 0.3), 0, 10, 1.6, { dy: 150 })];
const S3 = [K(3.0, 3.0, P3(1.9, 10.8, 0.3), 25, 10, 1.5, { dy: 150 }), K(3.0, 4.2, P3(2.7, 10.6, 0.3), 15, 10, 1.4, { dy: 150 })];
const S4 = [K(4.1, 4.1, P3(5.6, 10.4, 0.3), -12, 10, 1.5, { dy: 150 }), K(4.1, 5.4, P3(5.0, 10.5, 0.3), -5, 10, 1.4, { dy: 150 })];
const S5 = [K(5.3, 5.3, P3(3.2, 11.8, 0.2), -62, 20, 3.0, { dy: 115 }), K(5.3, 6.7, P3(3.6, 11.7, 0.2), -52, 18, 2.6, { dy: 115 })];
const S6 = [K(6.6, 6.6, P3(3.4, 9.98, 0.38), 8, 8, 1.1, { dy: 160 }), K(6.6, 8.1, P3(3.4, 9.98, 0.38), -4, 8, 0.9, { dy: 160 })];
const S7 = [K(8.0, 8.0, P3(1.0, 10.0, 0.2), 15, 8, 1.5, { dy: 150 }), K(8.0, 10.1, P3(2.2, 10.0, 0.25), 5, 8, 1.2, { dy: 150 })];
const S8 = [K(10.0, 10.0, P3(1.8, 10.55, 0.2), 12, 8, 1.0, { dy: 160 }), K(10.0, 11.0, P3(2.05, 10.55, 0.22), 6, 8, 0.9, { dy: 160 })];
const S9 = [K(10.9, 10.9, P3(4.0, 10.15, 0.22), -20, 12, 1.0, { dy: 160 }), K(10.9, 12.2, P3(4.0, 10.15, 0.25), -10, 12, 0.8, { dy: 160 })];
const S10 = [K(12.1, 12.1, P3(2.1, 10.3, 0.25), 20, 7, 1.3, { dy: 160 }), K(12.1, 13.7, P3(2.1, 10.3, 0.25), 10, 7, 1.05, { dy: 160 })];
const S11 = [K(13.6, 13.6, P3(3.4, 10.0, 0.4), 30, 6, 1.1, { dy: 150 }), K(13.6, 15.1, P3(3.4, 10.0, 0.4), 15, 6, 1.3, { dy: 150 })];
const S12 = [K(15.0, 15.0, P3(3.3, 9.95, 0.4), -8, 7, 0.9, { dy: 170 }), K(15.0, 16.4, P3(3.3, 9.95, 0.4), -2, 7, 0.8, { dy: 170 })];
const S13 = [K(16.3, 16.3, P3(2.2, 11.5, 0.2), -55, 14, 2.2, { dy: 135 }), K(16.3, 17.9, P3(2.9, 11.3, 0.2), -45, 13, 1.9, { dy: 135 })];
const S14 = [K(17.8, 17.8, P3(4.0, 9.6, 0.5), -35, 8, 3.0, { dy: 110 }), K(17.8, 21.4, P3(4.0, 9.3, 0.6), -20, 12, 2.3, { dy: 110 })];
const S15 = [K(21.3, 21.3, P3(3.4, 12.3, 0.3), -75, 12, 2.6, { dy: 125 }), K(21.3, 23.7, P3(3.6, 12.2, 0.3), -62, 12, 2.8, { dy: 125 })];
const S16 = [K(23.6, 23.6, P3(3.3, 10.0, 0.4), -10, 7, 0.9, { dy: 170 }), K(23.6, 25.1, P3(3.3, 10.0, 0.42), -2, 7, 0.8, { dy: 170 })];
const S17 = [K(25.0, 25.0, P3(3.5, 10.2, 0.35), 35, 8, 1.3, { dy: 160 }), K(25.0, 26.4, P3(3.4, 10.2, 0.35), 25, 8, 1.1, { dy: 160 })];
const S18 = [K(26.3, 26.3, P3(4.0, 9.2, 0.5), -5, 16, 2.8, { dy: 100 }), K(26.3, 28.3, P3(4.0, 8.9, 0.7), 5, 22, 2.2, { dy: 100 })];
const S19 = [K(28.2, 28.2, P3(3.3, 12.0, 0.35), 80, 6, 1.3, { dy: 150 }), K(28.2, 30.1, P3(4.2, 12.0, 0.35), 75, 6, 1.2, { dy: 150 })];
const S20 = [K(30.0, 30.0, P3(3.75, 10.1, 0.38), 55, 8, 1.2, { dy: 160 }), K(30.0, 31.5, P3(3.8, 10.12, 0.4), 45, 8, 1.0, { dy: 160 })];
const S21 = [K(31.4, 31.4, P3(3.85, 10.15, 0.3), 30, 12, 0.8, { dy: 170 }), K(31.4, 33.1, P3(3.9, 10.15, 0.3), 20, 12, 0.65, { dy: 170 })];
const S22 = [K(33.0, 33.0, P3(3.5, 10.9, 0.3), 20, 10, 1.7, { dy: 150 }), K(33.0, 34.1, P3(3.5, 10.8, 0.3), 10, 10, 1.5, { dy: 150 })];
const S23 = [K(34.0, 34.0, P3(4.0, 10.2, 0.5), -35, 16, 2.6, { dy: 120 }), K(34.0, 36.5, P3(4.0, 10.2, 0.7), -25, 20, 2.9, { dy: 120 })];
const S24 = [K(36.4, 36.4, P3(3.62, 10.05, 0.5), 8, 2, 0.85, { dy: 190 }), K(36.4, 38.1, P3(3.62, 10.05, 0.55), 0, 5, 0.95, { dy: 190 })];
const S25 = [K(38.0, 38.0, P3(3.2, 11.0, 0.4), 94, 8, 2.2, { dy: 140 }), K(38.0, 39.5, P3(3.6, 11.5, 0.4), 89, 8, 2.4, { dy: 140 })];
const S26 = [K(39.4, 39.4, P3(3.4, 9.98, 0.42), -20, 8, 1.1, { dy: 160 }), K(39.4, 40.8, P3(3.4, 9.98, 0.42), -8, 8, 0.95, { dy: 160 })];
const S27 = [K(40.7, 40.7, P3(3.4, 9.85, 0.4), -25, 8, 1.6, { dy: 150 }), K(40.7, 42.1, P3(3.85, 9.2, 0.4), -8, 8, 1.3, { dy: 150 })];
const S28 = [K(42.0, 42.0, P3(4.0, 8.85, 0.3), 32, 8, 1.0, { dy: 165 }), K(42.0, 43.0, P3(4.0, 8.85, 0.3), 24, 8, 0.85, { dy: 165 })];
const S29 = [K(42.9, 42.9, P3(3.95, 9.1, 0.4), -12, 8, 1.5, { dy: 150 }), K(42.9, 43.7, P3(4.0, 9.5, 0.4), -6, 8, 1.3, { dy: 150 })];
const S30 = [K(43.6, 43.6, P3(3.9, 10.4, 0.4), 20, 10, 1.9, { dy: 140 }), K(43.6, 46.6, P3(3.9, 10.4, 0.45), 10, 12, 1.7, { dy: 140 })];
const S31 = [K(46.5, 46.5, P3(4.0, 8.8, 0.55), 0, 8, 2.6, { dy: 110 }), K(46.5, 48.4, P3(4.0, 8.6, 0.7), 0, 14, 2.2, { dy: 110 })];
const S32 = [K(48.3, 48.3, P3(3.0, 12.2, 0.35), 90, 6, 1.6, { dy: 150 }), K(48.3, 49.8, P3(4.3, 12.0, 0.35), 78, 6, 1.5, { dy: 150 })];
const S33 = [K(49.7, 49.7, P3(4.0, 9.7, 0.3), 61, 8, 1.9, { dy: 150 }), K(49.7, 51.5, P3(4.0, 9.9, 0.3), 51, 8, 1.5, { dy: 150 })];
const S34 = [K(51.4, 51.4, P3(4.0, 10.15, 0.35), 30, 10, 0.95, { dy: 170 }), K(51.4, 53.1, P3(4.0, 10.15, 0.4), 20, 12, 0.8, { dy: 170 })];
const S35 = [K(53.0, 53.0, P3(4.0, 10.15, 0.3), -25, 16, 0.6, { dy: 180 }), K(53.0, 54.5, P3(4.0, 10.15, 0.35), -12, 18, 0.5, { dy: 180 })];
const S36 = [K(54.4, 54.4, P3(4.0, 9.7, 0.5), -25, 4, 2.4, { dy: 110 }), K(54.4, 56.3, P3(4.0, 9.6, 0.9), -12, 10, 2.2, { dy: 110 })];
const S37 = [K(56.2, 56.2, P3(3.6, 12.1, 0.4), -75, 5, 1.2, { dy: 160 }), K(56.2, 57.9, P3(3.8, 12.1, 0.4), -70, 5, 1.1, { dy: 160 })];
const S38 = [K(57.8, 57.8, P3(3.5, 12.2, 0.45), -62, 6, 2.0, { dy: 150 }), K(57.8, 59.5, P3(3.7, 12.2, 0.45), -52, 6, 1.8, { dy: 150 })];
const S39 = [K(59.4, 59.4, P3(3.6, 12.4, 0.1), -60, 36, 2.8, { dy: 100 }), K(59.4, 61.0, P3(3.8, 12.4, 0.1), -50, 44, 2.8, { dy: 100 })];
const S40 = [K(60.9, 60.9, P3(3.9, 10.6, 0.45), -50, 10, 2.9, { dy: 110 }), K(60.9, 62.9, P3(3.9, 10.5, 0.55), -35, 14, 3.4, { dy: 110 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('called', S2, { xin: 0 }), landShot('sons', S3, { xin: 0 }), landShot('elders', S4, { xin: 0 }), landShot('assemble', S5, { xin: 0 }), landShot('told', S6, { xin: 0 }), landShot('calf', S7, { xin: 0 }), landShot('ram', S8, { xin: 0 }), landShot('burnt', S9, { xin: 0 }), landShot('without', S10, { xin: 0 }), landShot('turns', S11, { xin: 0 }), landShot('tell', S12, { xin: 0 }), landShot('bring', S13, { xin: 0 }), landShot('today', S14, { xin: 0 }), landShot('stood', S15, { xin: 0 }), landShot('moses', S16, { xin: 0 }), landShot('doas', S17, { xin: 0 }), landShot('gloryfore', S18, { xin: 0 }), landShot('wait', S19, { xin: 0 }), landShot('made', S20, { xin: 0 }), landShot('first', S21, { xin: 0 }), landShot('then', S22, { xin: 0 }), landShot('commanded', S23, { xin: 0 }), landShot('raised', S24, { xin: 0 }), landShot('blessed', S25, { xin: 0 }), landShot('moses2', S26, { xin: 0 }), landShot('went', S27, { xin: 0 }), landShot('inside', S28, { xin: 0 }), landShot('came', S29, { xin: 0 }), landShot('blessed2', S30, { xin: 0 }), landShot('glory', S31, { xin: 0 }), landShot('allpeople', S32, { xin: 0 }), landShot('fire', S33, { xin: 0 }), landShot('consumed', S34, { xin: 0 }), landShot('fat', S35, { xin: 0 }), landShot('altar', S36, { xin: 0 }), landShot('saw', S37, { xin: 0 }), landShot('shouted', S38, { xin: 0 }), landShot('fell', S39, { xin: 0 }), landShot('reach', S40, { xin: 0 }),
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
  { l: ['ON THE', 'EIGHTH DAY'], a: 0.55, b: 1.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MOSES CALLED', 'AARON'], a: 1.85, b: 3.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['HIS SONS'], a: 3.2, b: 4.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE ELDERS', 'OF ISRAEL'], a: 4.15, b: 5.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE TOLD', 'AARON'], a: 6.6, b: 7.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A BULL CALF'], a: 7.9, b: 9.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A SIN', 'OFFERING'], a: 9.15, b: 10.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A RAM'], a: 10.2, b: 10.85, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A BURNT', 'OFFERING'], a: 10.9, b: 12.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WITHOUT', 'BLEMISH'], a: 12.25, b: 13.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TELL THE', 'ISRAELITES'], a: 15.05, b: 16.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BRING YOUR', 'OFFERINGS'], a: 16.3, b: 17.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TODAY THE LORD', 'WILL APPEAR'], a: 18.05, b: 20.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE COMMUNITY', 'BEFORE THE LORD'], a: 21.4, b: 23.5, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MOSES SAID'], a: 23.7, b: 24.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DO AS HE', 'COMMANDED'], a: 25.05, b: 26.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HIS GLORY', 'WILL APPEAR'], a: 26.45, b: 28.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON MADE', 'THE OFFERINGS'], a: 30.05, b: 31.4, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['FIRST FOR', 'HIMSELF'], a: 31.5, b: 32.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEN FOR', 'THE PEOPLE'], a: 33.0, b: 34.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AS COMMANDED'], a: 34.1, b: 34.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AARON RAISED', 'HIS HANDS'], a: 36.45, b: 37.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND BLESSED', 'THE PEOPLE'], a: 38.0, b: 39.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MOSES AND', 'AARON'], a: 39.6, b: 40.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['INTO THE TENT', 'OF MEETING'], a: 40.8, b: 42.4, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THEY CAME OUT'], a: 42.7, b: 43.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['AND BLESSED', 'THE PEOPLE'], a: 43.55, b: 44.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE GLORY', 'OF THE LORD'], a: 46.55, b: 47.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['APPEARED TO', 'ALL THE PEOPLE'], a: 47.85, b: 49.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['FIRE CAME OUT', 'FROM THE LORD'], a: 49.85, b: 52.0, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['AND CONSUMED'], a: 52.1, b: 53.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE OFFERING', 'AND THE FAT'], a: 53.1, b: 54.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ON THE ALTAR'], a: 54.7, b: 56.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ALL THE PEOPLE', 'SAW IT'], a: 56.65, b: 58.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THEY SHOUTED', 'FOR JOY'], a: 58.45, b: 59.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND FELL ON', 'THEIR FACES'], a: 59.8, b: 61.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GOD DID NOT', 'STAY FAR AWAY'], a: 62.55, b: 64.9, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['ON THAT DAY'], a: 65.1, b: 66.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HIS GLORY', 'APPEARED'], a: 66.05, b: 68.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AS HE', 'COMMANDED'], a: 70.0, b: 71.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND HE CAME'], a: 71.4, b: 72.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SMALL STEPS', 'OF FAITH'], a: 76.0, b: 77.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['QUIET', 'PRAYERS'], a: 77.8, b: 79.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['KEEP', 'SHOWING UP'], a: 81.45, b: 82.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE STILL', 'COMES NEAR'], a: 82.65, b: 84.6, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 99', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 9', 0.75, 1.8], ['LEVITICUS 9', 2.05, 3.1], ['LEVITICUS 9', 3.4, 4.1], ['LEVITICUS 9', 4.35, 5.5], ['LEVITICUS 9', 6.8, 7.8], ['LEVITICUS 9', 8.1, 9.1], ['LEVITICUS 9', 9.35, 10.15], ['LEVITICUS 9', 10.4, 10.85], ['LEVITICUS 9', 11.1, 12.15], ['LEVITICUS 9', 12.45, 13.5], ['LEVITICUS 9', 15.25, 16.2], ['LEVITICUS 9', 16.5, 17.8], ['LEVITICUS 9', 18.25, 20.0], ['LEVITICUS 9', 21.6, 23.5], ['LEVITICUS 9', 23.9, 24.9], ['LEVITICUS 9', 25.25, 26.3], ['LEVITICUS 9', 26.65, 28.3], ['LEVITICUS 9', 30.25, 31.4], ['LEVITICUS 9', 31.7, 32.9], ['LEVITICUS 9', 33.2, 34.0], ['LEVITICUS 9', 34.3, 34.85], ['LEVITICUS 9', 36.65, 37.9], ['LEVITICUS 9', 38.2, 39.4], ['LEVITICUS 9', 39.8, 40.6], ['LEVITICUS 9', 41.0, 42.4], ['LEVITICUS 9', 42.9, 43.5], ['LEVITICUS 9', 43.75, 44.6], ['LEVITICUS 9', 46.75, 47.8], ['LEVITICUS 9', 48.05, 49.7], ['LEVITICUS 9', 50.05, 52.0], ['LEVITICUS 9', 52.3, 53.0], ['LEVITICUS 9', 53.3, 54.65], ['LEVITICUS 9', 54.9, 56.0], ['LEVITICUS 9', 56.85, 58.2], ['LEVITICUS 9', 58.65, 59.7], ['LEVITICUS 9', 60.0, 61.4]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 9', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


