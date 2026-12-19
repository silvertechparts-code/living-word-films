// The Living Word Films, Episode 106 - Leviticus 16. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world106.js';
import { makeReflect, RT } from './reflect106.js';
import { makeEnding, endingReady, drawEnding } from './end106.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs106.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 9.5, b1 17.0, b2 24.0, c1 30.3, c2 35.5, d1 41.8, d2 48.8, h1 62.0, h2 69.0, h3 73.6, h4 78.4, i 85.4
// phases of the world: 0-9.4 after the death of Aaron's sons the LORD says that Aaron must not enter behind the veil whenever he pleases or he will die (16:1-2) | 9.4-16.9 he may enter once a year, bathed, in sacred linen, with a bull as a sin offering for himself (16:3-6) | 16.9-23.9 he takes two goats from the community and casts lots, one for the LORD, one for Azazel (16:5-10) | 23.9-30.2 incense and coals inside the veil, and the blood sprinkled before the cover (16:12-15) | 30.2-35.4 the LORD's goat is offered for the people and the sanctuary is purified (16:15-20) | 35.4-48.7 Aaron lays both hands on the live goat and confesses all Israel's sins over it; a man leads it into the wilderness where it carries their sins to an isolated place (16:21-22) | 48.7-62.9 a lasting law: on the tenth day of the seventh month humble yourselves and do no work; on this day you are cleansed from all your sins before the LORD (16:29-30)
const S1 = [K(0.0, 0.0, P3(4.0, 9.6, 0.6), 0, 16, 5.2, { dy: 100 }), K(0.0, 2.55, P3(4.0, 9.7, 0.6), 0, 14, 4.2, { dy: 100 })];
const S2 = [K(2.45, 2.45, P3(4.0, 8.7, 0.78), 6, 8, 2.4, { dy: 110 }), K(2.45, 3.85, P3(4.0, 8.7, 0.8), 6, 8, 2.0, { dy: 110 })];
const S3 = [K(3.75, 3.75, P3(4.6, 9.9, 0.38), 40, 8, 1.1, { dy: 150 }), K(3.75, 5.25, P3(4.6, 9.9, 0.38), 36, 8, 0.95, { dy: 150 })];
const S4 = [K(5.15, 5.15, P3(4.0, 8.5, 0.2), 24, 10, 0.75, { dy: 130 }), K(5.15, 7.7, P3(4.0, 8.5, 0.2), 22, 10, 0.62, { dy: 130 })];
const S5 = [K(7.6, 7.6, P3(4.7, 10.0, 0.36), 38, 6, 1.0, { dy: 150 }), K(7.6, 9.5, P3(4.8, 10.2, 0.34), 34, 6, 0.85, { dy: 150 })];
const S6 = [K(9.4, 9.4, P3(4.4, 9.9, 0.4), -25, 12, 3.2, { dy: 120 }), K(9.4, 11.2, P3(4.4, 9.9, 0.4), -20, 12, 2.6, { dy: 120 })];
const S7 = [K(11.1, 11.1, P3(4.4, 9.8, 0.3), 40, 10, 0.8, { dy: 150 }), K(11.1, 13.1, P3(4.4, 9.8, 0.5), 36, 12, 1.0, { dy: 150 })];
const S8 = [K(13.0, 13.0, P3(3.3, 11.4, 0.28), 28, 8, 1.9, { dy: 140 }), K(13.0, 15.35, P3(3.3, 11.4, 0.28), 24, 8, 1.6, { dy: 140 })];
const S9 = [K(15.25, 15.25, P3(3.5, 11.35, 0.36), 25, 6, 1.0, { dy: 150 }), K(15.25, 17.0, P3(3.5, 11.35, 0.36), 20, 6, 0.85, { dy: 150 })];
const S10 = [K(16.9, 16.9, P3(5.6, 11.8, 0.22), -68, 8, 2.5, { dy: 140 }), K(16.9, 19.0, P3(5.2, 11.8, 0.22), -62, 8, 2.0, { dy: 140 })];
const S11 = [K(18.9, 18.9, P3(4.6, 11.4, 0.3), 25, 8, 0.8, { dy: 150 }), K(18.9, 20.7, P3(4.6, 11.4, 0.3), 20, 8, 0.65, { dy: 150 })];
const S12 = [K(20.6, 20.6, P3(4.3, 11.75, 0.22), 30, 8, 1.0, { dy: 145 }), K(20.6, 22.05, P3(4.3, 11.75, 0.22), 26, 8, 0.85, { dy: 145 })];
const S13 = [K(21.95, 21.95, P3(5.0, 11.7, 0.22), -30, 8, 1.0, { dy: 145 }), K(21.95, 24.0, P3(5.0, 11.7, 0.22), -26, 8, 0.8, { dy: 145 })];
const S14 = [K(23.9, 23.9, P3(4.5, 10.6, 0.4), 18, 8, 1.1, { dy: 150 }), K(23.9, 26.15, P3(4.55, 10.05, 0.4), 14, 8, 0.95, { dy: 150 })];
const S15 = [K(26.05, 26.05, P3(3.9, 8.5, 0.16), 18, 10, 0.72, { dy: 130 }), K(26.05, 27.55, P3(3.9, 8.35, 0.16), 14, 10, 0.6, { dy: 130 })];
const S16 = [K(27.45, 27.45, P3(3.85, 8.1, 0.14), -12, 12, 0.55, { dy: 130 }), K(27.45, 28.7, P3(3.85, 8.1, 0.15), -8, 12, 0.45, { dy: 130 })];
const S17 = [K(28.6, 28.6, P3(3.88, 8.05, 0.17), 8, 10, 0.6, { dy: 120 }), K(28.6, 30.3, P3(3.9, 8.05, 0.18), 4, 10, 0.5, { dy: 120 })];
const S18 = [K(30.2, 30.2, P3(3.65, 11.2, 0.36), 24, 8, 1.55, { dy: 150 }), K(30.2, 31.9, P3(3.7, 11.15, 0.38), 20, 8, 1.35, { dy: 150 })];
const S19 = [K(31.8, 31.8, P3(2.0, 11.3, 0.3), 62, 6, 2.8, { dy: 140 }), K(31.8, 32.9, P3(2.0, 11.3, 0.3), 56, 6, 2.5, { dy: 140 })];
const S20 = [K(32.8, 32.8, P3(4.5, 9.95, 0.35), 42, 10, 1.5, { dy: 145 }), K(32.8, 35.5, P3(4.45, 9.95, 0.35), 36, 10, 1.3, { dy: 145 })];
const S21 = [K(35.4, 35.4, P3(4.4, 11.45, 0.3), -50, 8, 1.6, { dy: 145 }), K(35.4, 37.0, P3(4.7, 11.5, 0.3), -44, 8, 1.2, { dy: 145 })];
const S22 = [K(36.9, 36.9, P3(4.75, 11.5, 0.3), -30, 8, 0.8, { dy: 150 }), K(36.9, 38.3, P3(4.75, 11.5, 0.3), -26, 8, 0.65, { dy: 150 })];
const S23 = [K(38.2, 38.2, P3(4.5, 11.5, 0.42), -60, 6, 0.8, { dy: 155 }), K(38.2, 39.4, P3(4.5, 11.5, 0.42), -55, 6, 0.65, { dy: 155 })];
const S24 = [K(39.3, 39.3, P3(4.8, 11.5, 0.3), -78, 8, 2.0, { dy: 130 }), K(39.3, 41.8, P3(4.8, 11.5, 0.3), -74, 8, 2.2, { dy: 130 })];
const S25 = [K(41.7, 41.7, P3(4.6, 11.75, 0.3), -55, 8, 1.6, { dy: 140 }), K(41.7, 43.2, P3(4.2, 12.0, 0.3), -50, 8, 1.5, { dy: 140 })];
const S26 = [K(43.1, 43.1, P3(3.4, 12.2, 0.2), 62, 8, 2.4, { dy: 130 }), K(43.1, 44.6, P3(1.6, 12.1, 0.2), 62, 8, 3.0, { dy: 130 })];
const S27 = [K(44.5, 44.5, P3(0.6, 11.8, 0.2), 62, 10, 4.5, { dy: 120 }), K(44.5, 46.1, P3(-1.8, 10.5, 0.2), 66, 12, 5.5, { dy: 120 })];
const S28 = [K(46.0, 46.0, P3(-3.5, 9.5, 0.2), 70, 18, 8.0, { dy: 110 }), K(46.0, 47.8, P3(-3.5, 9.5, 0.2), 70, 22, 9.5, { dy: 110 })];
const S29 = [K(47.7, 47.7, P3(-5.5, 8.5, 0.1), 70, 14, 9.0, { dy: 110 }), K(47.7, 48.8, P3(-5.5, 8.5, 0.1), 70, 14, 9.6, { dy: 110 })];
const S30 = [K(48.7, 48.7, P3(4.0, 9.8, 0.4), -10, 14, 4.2, { dy: 120 }), K(48.7, 50.4, P3(4.0, 9.8, 0.4), -10, 14, 3.4, { dy: 120 })];
const S31 = [K(50.3, 50.3, P3(4.0, 10.2, 0.4), 20, 14, 5.0, { dy: 120 }), K(50.3, 52.6, P3(4.0, 10.4, 0.5), 12, 26, 6.0, { dy: 120 })];
const S32 = [K(52.5, 52.5, P3(6.4, 11.3, 0.3), -62, 6, 2.6, { dy: 140 }), K(52.5, 55.2, P3(6.4, 11.3, 0.3), -56, 6, 2.2, { dy: 140 })];
const S33 = [K(55.1, 55.1, P3(1.9, 11.4, 0.4), 52, 8, 2.0, { dy: 140 }), K(55.1, 56.7, P3(1.9, 11.4, 0.4), 46, 8, 1.7, { dy: 140 })];
const S34 = [K(56.6, 56.6, P3(1.0, 11.8, 0.5), 58, 10, 5.0, { dy: 120 }), K(56.6, 62.9, P3(-2.0, 9.5, 0.9), 80, 18, 11.0, { dy: 120 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('dawn', S1, { xin: 0 }), landShot('lord', S2, { xin: 0 }), landShot('must', S3, { xin: 0 }), landShot('veil', S4, { xin: 0 }), landShot('die', S5, { xin: 0 }), landShot('once', S6, { xin: 0 }), landShot('bathed', S7, { xin: 0 }), landShot('bull', S8, { xin: 0 }), landShot('himself', S9, { xin: 0 }), landShot('goats', S10, { xin: 0 }), landShot('lots', S11, { xin: 0 }), landShot('forlord', S12, { xin: 0 }), landShot('azazel', S13, { xin: 0 }), landShot('incense', S14, { xin: 0 }), landShot('inside', S15, { xin: 0 }), landShot('blood', S16, { xin: 0 }), landShot('cover', S17, { xin: 0 }), landShot('offers', S18, { xin: 0 }), landShot('people', S19, { xin: 0 }), landShot('purify', S20, { xin: 0 }), landShot('lays', S21, { xin: 0 }), landShot('hands', S22, { xin: 0 }), landShot('confess', S23, { xin: 0 }), landShot('sins', S24, { xin: 0 }), landShot('man', S25, { xin: 0 }), landShot('wild', S26, { xin: 0 }), landShot('carries', S27, { xin: 0 }), landShot('isolated', S28, { xin: 0 }), landShot('gone', S29, { xin: 0 }), landShot('law', S30, { xin: 0 }), landShot('tenth', S31, { xin: 0 }), landShot('humble', S32, { xin: 0 }), landShot('cleansed', S33, { xin: 0 }), landShot('before', S34, { xin: 0 }),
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
  { l: ['AFTER THE DEATH', "OF AARON'S SONS"], a: 1.0, b: 2.95, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'SAID'], a: 3.05, b: 3.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MUST NOT', 'ENTER'], a: 4.2, b: 5.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BEHIND', 'THE VEIL'], a: 5.25, b: 6.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WHENEVER HE', 'PLEASES'], a: 6.45, b: 7.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OR HE', 'WILL DIE'], a: 7.8, b: 9.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ONCE', 'A YEAR'], a: 10.15, b: 11.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BATHED'], a: 11.2, b: 12.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SACRED', 'LINEN'], a: 12.05, b: 13.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A BULL AS A', 'SIN OFFERING'], a: 13.55, b: 15.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOR HIMSELF'], a: 15.45, b: 16.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWO GOATS'], a: 17.4, b: 18.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FROM THE', 'COMMUNITY'], a: 18.3, b: 19.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CASTS LOTS'], a: 19.1, b: 20.05, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ONE FOR', 'THE LORD'], a: 20.7, b: 21.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ONE FOR', 'AZAZEL'], a: 22.05, b: 23.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['INCENSE', 'AND COALS'], a: 24.4, b: 26.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['INSIDE', 'THE VEIL'], a: 26.1, b: 27.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BLOOD BEFORE', 'THE COVER'], a: 27.65, b: 29.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ["THE LORD'S", 'GOAT'], a: 30.55, b: 31.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FOR THE', 'PEOPLE'], a: 32.0, b: 32.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['PURIFIES THE', 'SANCTUARY'], a: 33.0, b: 34.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BOTH HANDS', 'ON THE GOAT'], a: 35.85, b: 37.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['CONFESSES', "ISRAEL'S SINS"], a: 38.4, b: 40.75, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['A MAN LEADS', 'THE GOAT'], a: 41.9, b: 43.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['INTO THE', 'WILDERNESS'], a: 43.4, b: 44.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IT CARRIES', 'THEIR SINS'], a: 44.8, b: 46.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AN ISOLATED', 'PLACE'], a: 46.55, b: 47.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A LASTING', 'LAW'], a: 48.9, b: 50.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE TENTH DAY', 'OF THE SEVENTH MONTH'], a: 50.5, b: 52.4, y: 330, size: 78, glow: 1, maxW: 980 },
  { l: ['HUMBLE', 'YOURSELVES'], a: 52.55, b: 53.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DO NO WORK'], a: 54.1, b: 55.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ON THIS DAY', 'YOU ARE CLEANSED'], a: 55.2, b: 57.2, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['FROM ALL YOUR SINS', 'BEFORE THE LORD'], a: 57.35, b: 59.0, y: 330, size: 78, glow: 1, maxW: 980 },
  { l: ['ONCE A YEAR,', 'THE WHOLE', 'PEOPLE STOPPED'], a: 62.05, b: 64.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['HUMBLED', 'THEMSELVES'], a: 64.8, b: 66.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FACED THEIR', 'SINS TOGETHER'], a: 66.75, b: 68.9, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THEIR SINS', 'WERE NAMED'], a: 69.3, b: 70.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEN CARRIED', 'FAR AWAY'], a: 70.95, b: 72.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MAYBE YOU CARRY', 'OLD GUILT'], a: 73.65, b: 75.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['YOU KEEP DRAGGING', 'BACK WITH YOU'], a: 75.95, b: 78.2, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['BRING IT', 'TO GOD TODAY'], a: 78.45, b: 80.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LET IT BE', 'CARRIED AWAY'], a: 80.4, b: 82.5, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 106', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 16', 1.2, 2.95], ['LEVITICUS 16', 3.25, 3.95], ['LEVITICUS 16', 4.4, 5.2], ['LEVITICUS 16', 5.45, 6.4], ['LEVITICUS 16', 6.65, 7.5], ['LEVITICUS 16', 8.0, 9.0], ['LEVITICUS 16', 10.35, 11.0], ['LEVITICUS 16', 11.4, 12.0], ['LEVITICUS 16', 12.25, 13.0], ['LEVITICUS 16', 13.75, 15.4], ['LEVITICUS 16', 15.65, 16.2], ['LEVITICUS 16', 17.6, 18.2], ['LEVITICUS 16', 18.5, 19.05], ['LEVITICUS 16', 19.3, 20.05], ['LEVITICUS 16', 20.9, 21.75], ['LEVITICUS 16', 22.25, 23.2], ['LEVITICUS 16', 24.6, 26.05], ['LEVITICUS 16', 26.3, 27.1], ['LEVITICUS 16', 27.85, 29.5], ['LEVITICUS 16', 30.75, 31.9], ['LEVITICUS 16', 32.2, 32.8], ['LEVITICUS 16', 33.2, 34.75], ['LEVITICUS 16', 36.05, 37.95], ['LEVITICUS 16', 38.6, 40.75], ['LEVITICUS 16', 42.1, 43.3], ['LEVITICUS 16', 43.6, 44.65], ['LEVITICUS 16', 45.0, 46.3], ['LEVITICUS 16', 46.75, 47.95], ['LEVITICUS 16', 49.1, 50.0], ['LEVITICUS 16', 50.7, 52.4], ['LEVITICUS 16', 52.75, 53.95], ['LEVITICUS 16', 54.3, 55.0], ['LEVITICUS 16', 55.4, 57.2], ['LEVITICUS 16', 57.55, 59.0]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 16', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


