// The Living Word Films, Episode 92 - Leviticus 2. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world92.js';
import { makeReflect, RT } from './reflect92.js';
import { makeEnding, endingReady, drawEnding } from './end92.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs92.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 9.16, b1 20.18, b2 27.67, c1 34.16, c2 39.5, d1 46.3, d2 54.05, h1 62.5, h2 69.36, h3 73.27, h4 80.53, i 85.4
// phases of the world: 0-9.1 the LORD tells Moses about the grain offering: fine flour, oil, frankincense (2:1) | 9.1-20.2 the giver brings it to Aaron's sons; one burns a handful with all the frankincense as the token portion (2:2) | 20.2-27.6 the rest belongs to Aaron and his sons, most holy (2:3) | 27.6-34.0 baked in an oven, on a griddle or in a pan, unleavened, with oil (2:4-7) | 34.0-39.4 no leaven and no honey (2:11) | 39.4-46.0 the salt of the covenant (2:13) | 46.0-54.0 the firstfruits: new grain roasted, crushed, with oil and frankincense (2:14-15) | 54.0-62.9 the priest burns the token portion; the smoke goes up (2:16)
const S1 = [K(0.0, 0.0, P3(4.0, 10.15, 0.35), 0, 6, 1.1, { dy: 60 }), K(0.0, 1.4, P3(4.0, 9.2, 1.0), 3, 12, 2.6, { dy: 60 })];
const S2 = [K(1.3, 1.3, P3(3.85, 9.4, 0.3), 14, 8, 1.2, { dy: 140 }), K(1.3, 2.65, P3(3.9, 9.4, 0.3), 4, 8, 1.0, { dy: 140 })];
const S3 = [K(2.55, 2.55, P3(4.75, 10.7, 0.25), -30, 8, 0.9, { dy: 150 }), K(2.55, 3.75, P3(4.75, 10.7, 0.25), -22, 8, 0.75, { dy: 150 })];
const S4 = [K(3.65, 3.65, P3(2.35, 10.75, 0.17), 40, 22, 0.55, { dy: 200 }), K(3.65, 5.1, P3(2.35, 10.75, 0.17), 32, 22, 0.45, { dy: 200 })];
const S5 = [K(5.0, 5.0, P3(2.35, 10.75, 0.19), 50, 18, 0.5, { dy: 200 }), K(5.0, 6.6, P3(2.35, 10.75, 0.19), 44, 18, 0.42, { dy: 200 })];
const S6 = [K(6.5, 6.5, P3(2.35, 10.75, 0.2), 20, 25, 0.42, { dy: 200 }), K(6.5, 9.2, P3(2.35, 10.75, 0.21), 12, 25, 0.32, { dy: 200 })];
const S7 = [K(9.1, 9.1, P3(2.6, 10.7, 0.3), 30, 6, 1.5, { dy: 140 }), K(9.1, 10.35, P3(3.25, 10.55, 0.3), 30, 6, 1.3, { dy: 140 })];
const S8 = [K(10.25, 10.25, P3(4.0, 10.2, 0.35), 4, 5, 1.7, { dy: 100 }), K(10.25, 12.75, P3(4.0, 10.2, 0.35), 6, 5, 1.4, { dy: 100 })];
const S9 = [K(12.65, 12.65, P3(3.55, 10.4, 0.3), 38, 6, 0.7, { dy: 200 }), K(12.65, 15.95, P3(3.55, 10.4, 0.3), 30, 6, 0.55, { dy: 200 })];
const S10 = [K(15.85, 15.85, P3(3.55, 10.4, 0.38), -20, 10, 0.5, { dy: 220 }), K(15.85, 17.5, P3(3.55, 10.4, 0.4), -12, 10, 0.42, { dy: 220 })];
const S11 = [K(17.4, 17.4, P3(3.9, 10.15, 0.35), -10, 12, 0.8, { dy: 220 }), K(17.4, 20.2, P3(4.0, 10.15, 0.4), 0, 14, 0.7, { dy: 220 })];
const S12 = [K(20.1, 20.1, P3(4.0, 10.25, 0.3), 12, 5, 1.5, { dy: 100 }), K(20.1, 23.15, P3(4.0, 10.25, 0.3), 4, 5, 1.25, { dy: 100 })];
const S13 = [K(23.05, 23.05, P3(4.4, 10.4, 0.3), -30, 10, 0.55, { dy: 200 }), K(23.05, 24.5, P3(4.4, 10.4, 0.3), -22, 10, 0.45, { dy: 200 })];
const S14 = [K(24.4, 24.4, P3(4.0, 10.15, 0.4), 0, 10, 1.1, { dy: 110 }), K(24.4, 27.65, P3(4.0, 9.5, 1.0), 0, 10, 2.2, { dy: 110 })];
const S15 = [K(27.55, 27.55, P3(5.15, 10.95, 0.2), -10, 14, 0.8, { dy: 180 }), K(27.55, 29.6, P3(5.15, 10.95, 0.2), -4, 14, 0.65, { dy: 180 })];
const S16 = [K(29.5, 29.5, P3(5.8, 10.95, 0.15), 6, 20, 0.6, { dy: 190 }), K(29.5, 30.85, P3(5.8, 10.95, 0.15), 2, 20, 0.5, { dy: 190 })];
const S17 = [K(30.75, 30.75, P3(6.4, 10.95, 0.15), 0, 22, 0.55, { dy: 190 }), K(30.75, 31.9, P3(6.4, 10.95, 0.15), -4, 22, 0.45, { dy: 190 })];
const S18 = [K(31.8, 31.8, P3(2.35, 10.75, 0.2), 40, 18, 0.6, { dy: 200 }), K(31.8, 34.0, P3(2.35, 10.75, 0.2), 30, 18, 0.5, { dy: 200 })];
const S19 = [K(33.9, 33.9, P3(2.35, 10.75, 0.28), 70, 10, 0.95, { dy: 170 }), K(33.9, 36.55, P3(2.35, 10.75, 0.28), 62, 10, 0.8, { dy: 170 })];
const S20 = [K(36.45, 36.45, P3(2.25, 10.75, 0.15), 20, 14, 0.62, { dy: 190 }), K(36.45, 39.5, P3(2.21, 10.75, 0.15), 14, 14, 0.5, { dy: 190 })];
const S21 = [K(39.4, 39.4, P3(2.55, 10.77, 0.3), 22, 20, 0.85, { dy: 200 }), K(39.4, 42.25, P3(2.55, 10.77, 0.3), 14, 20, 0.7, { dy: 200 })];
const S22 = [K(42.15, 42.15, P3(2.35, 10.75, 0.3), 25, 12, 0.8, { dy: 120 }), K(42.15, 46.0, P3(3.5, 9.8, 0.7), 8, 10, 2.4, { dy: 120 })];
const S23 = [K(45.9, 45.9, P3(5.6, 11.9, 0.3), 8, 10, 1.5, { dy: 130 }), K(45.9, 48.0, P3(5.2, 11.4, 0.3), 10, 10, 1.2, { dy: 130 })];
const S24 = [K(47.9, 47.9, P3(5.8, 10.95, 0.15), -15, 24, 0.6, { dy: 200 }), K(47.9, 50.6, P3(5.8, 10.95, 0.15), -8, 24, 0.5, { dy: 200 })];
const S25 = [K(50.5, 50.5, P3(6.4, 10.95, 0.2), -15, 22, 0.6, { dy: 200 }), K(50.5, 54.0, P3(6.4, 10.95, 0.2), -6, 22, 0.5, { dy: 200 })];
const S26 = [K(53.9, 53.9, P3(3.7, 10.3, 0.4), 30, 8, 0.75, { dy: 170 }), K(53.9, 56.65, P3(3.9, 10.2, 0.4), 20, 8, 0.6, { dy: 170 })];
const S27 = [K(56.55, 56.55, P3(4.0, 10.15, 0.4), -6, 12, 0.8, { dy: 220 }), K(56.55, 58.4, P3(4.0, 10.15, 0.45), 0, 12, 0.62, { dy: 220 })];
const S28 = [K(58.3, 58.3, P3(4.0, 10.2, 0.6), 0, 10, 2.2, { dy: 60 }), K(58.3, 62.9, P3(4.0, 10.2, 0.7), 0, 12, 2.9, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('told', S2, { xin: 0 }), landShot('grain', S3, { xin: 0 }), landShot('flour', S4, { xin: 0 }), landShot('oil', S5, { xin: 0 }), landShot('frank', S6, { xin: 0 }), landShot('brings', S7, { xin: 0 }), landShot('sons', S8, { xin: 0 }), landShot('handful', S9, { xin: 0 }), landShot('frank2', S10, { xin: 0 }), landShot('altar', S11, { xin: 0 }), landShot('rest', S12, { xin: 0 }), landShot('holy', S13, { xin: 0 }), landShot('fire', S14, { xin: 0 }), landShot('oven', S15, { xin: 0 }), landShot('griddle', S16, { xin: 0 }), landShot('pan', S17, { xin: 0 }), landShot('unleav', S18, { xin: 0 }), landShot('noleav', S19, { xin: 0 }), landShot('leaven', S20, { xin: 0 }), landShot('salt', S21, { xin: 0 }), landShot('covenant', S22, { xin: 0 }), landShot('first', S23, { xin: 0 }), landShot('roasted', S24, { xin: 0 }), landShot('crushed', S25, { xin: 0 }), landShot('priest', S26, { xin: 0 }), landShot('frank3', S27, { xin: 0 }), landShot('lord', S28, { xin: 0 }),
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
// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area
const TITLES = [
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.6, b: 1.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE GRAIN', 'OFFERING'], a: 2.1, b: 3.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FINE FLOUR'], a: 3.7, b: 4.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND OIL'], a: 5.15, b: 6.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FRANKINCENSE'], a: 6.55, b: 7.45, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE GIVER', 'BRINGS IT'], a: 9.2, b: 10.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ["AARON'S SONS"], a: 10.3, b: 11.35, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS'], a: 11.5, b: 12.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A HANDFUL'], a: 13.4, b: 14.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FLOUR', 'AND OIL'], a: 14.35, b: 15.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ALL THE', 'FRANKINCENSE'], a: 15.85, b: 17.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ON THE ALTAR'], a: 17.5, b: 18.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A TOKEN'], a: 18.55, b: 19.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE REST'], a: 20.3, b: 21.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 21.45, b: 22.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOST HOLY'], a: 23.4, b: 24.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ["THE LORD'S", 'OFFERINGS'], a: 24.8, b: 25.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BY FIRE'], a: 25.95, b: 26.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BAKED IN', 'AN OVEN'], a: 28.15, b: 29.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ON A GRIDDLE'], a: 30.2, b: 31.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN A PAN'], a: 31.05, b: 31.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['UNLEAVENED'], a: 31.85, b: 32.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WITH OIL'], a: 32.85, b: 33.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NO GRAIN', 'OFFERING'], a: 34.2, b: 35.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TO THE LORD'], a: 35.6, b: 36.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NO LEAVEN'], a: 37.35, b: 38.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NO HONEY'], a: 38.02, b: 38.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SEASON EVERY', 'OFFERING'], a: 39.55, b: 41.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WITH SALT'], a: 41.1, b: 41.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NEVER', 'LEAVE IT OUT'], a: 42.3, b: 43.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE SALT OF', 'THE COVENANT'], a: 43.15, b: 44.35, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WITH YOUR GOD'], a: 44.45, b: 45.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE FIRST OF', 'THE HARVEST'], a: 46.3, b: 47.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['NEW GRAIN'], a: 48.0, b: 49.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ROASTED', 'FROM THE EAR'], a: 49.05, b: 50.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['CRUSHED'], a: 50.55, b: 51.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OIL AND', 'FRANKINCENSE'], a: 51.6, b: 53.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE PRIEST', 'BURNS IT'], a: 54.2, b: 55.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A TOKEN', 'PORTION'], a: 55.2, b: 56.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ALL THE', 'FRANKINCENSE'], a: 56.65, b: 57.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AN OFFERING', 'TO THE LORD'], a: 58.5, b: 59.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GOD ASKED'], a: 62.55, b: 63.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BREAD AND OIL'], a: 63.6, b: 64.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ORDINARY FOOD'], a: 65.4, b: 66.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OF A WORKING', 'FAMILY'], a: 66.6, b: 67.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE RECEIVES'], a: 69.4, b: 70.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHAT OUR HANDS', 'HAVE MADE'], a: 70.4, b: 71.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOUR WORK', 'FEELS SMALL'], a: 73.55, b: 75.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE DISHES'], a: 76.2, b: 76.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE SPREADSHEET'], a: 77.2, b: 78.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE LATE SHIFT'], a: 78.05, b: 78.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OFFER IT', 'TO HIM TODAY'], a: 80.55, b: 81.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND IT BECOMES', 'A GIFT'], a: 82.3, b: 83.7, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 92', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 2', 0.8, 1.85], ['LEVITICUS 2', 2.3, 3.0], ['LEVITICUS 2', 3.9, 4.55], ['LEVITICUS 2', 5.35, 6.1], ['LEVITICUS 2', 6.75, 7.45], ['LEVITICUS 2', 9.4, 10.05], ['LEVITICUS 2', 10.5, 11.35], ['LEVITICUS 2', 11.7, 12.0], ['LEVITICUS 2', 13.6, 14.3], ['LEVITICUS 2', 14.55, 15.4], ['LEVITICUS 2', 16.05, 17.4], ['LEVITICUS 2', 17.7, 18.4], ['LEVITICUS 2', 18.75, 19.4], ['LEVITICUS 2', 20.5, 21.1], ['LEVITICUS 2', 21.65, 22.6], ['LEVITICUS 2', 23.6, 24.3], ['LEVITICUS 2', 25.0, 25.85], ['LEVITICUS 2', 26.15, 26.8], ['LEVITICUS 2', 28.35, 29.15], ['LEVITICUS 2', 30.4, 31.0], ['LEVITICUS 2', 31.25, 31.8], ['LEVITICUS 2', 32.05, 32.8], ['LEVITICUS 2', 33.05, 33.7], ['LEVITICUS 2', 34.4, 35.5], ['LEVITICUS 2', 35.8, 36.4], ['LEVITICUS 2', 37.55, 38.0], ['LEVITICUS 2', 38.22, 38.8], ['LEVITICUS 2', 39.75, 41.0], ['LEVITICUS 2', 41.3, 41.95], ['LEVITICUS 2', 42.5, 43.1], ['LEVITICUS 2', 43.35, 44.35], ['LEVITICUS 2', 44.65, 45.5], ['LEVITICUS 2', 46.5, 47.55], ['LEVITICUS 2', 48.2, 49.05], ['LEVITICUS 2', 49.25, 50.1], ['LEVITICUS 2', 50.75, 51.3], ['LEVITICUS 2', 51.8, 53.0], ['LEVITICUS 2', 54.4, 55.15], ['LEVITICUS 2', 55.4, 56.2], ['LEVITICUS 2', 56.85, 57.95], ['LEVITICUS 2', 58.7, 59.95]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 2', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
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


