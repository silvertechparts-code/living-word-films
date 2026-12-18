// The Living Word Films, Episode 93 - Leviticus 3. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world93.js';
import { makeReflect, RT } from './reflect93.js';
import { makeEnding, endingReady, drawEnding } from './end93.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs93.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 11.7, b1 18.6, b2 25.4, c1 34.2, c2 42.6, d1 48.6, d2 56.2, h1 62.5, h2 71.65, h3 76.1, h4 81.65, i 85.4
// phases of the world: 0-11.5 the LORD tells Moses about the communion sacrifice: an animal from the herd, male or female, without blemish (3:1) | 11.5-17.9 the giver lays his hand on its head and slaughters it at the entrance of the tent of meeting (3:2) | 17.9-24.7 Aaron's sons splash the blood against the altar on every side (3:2) | 24.7-32.9 the fat and the kidneys are burned on the altar as an offering by fire (3:3-5) | 32.9-42.4 the same for a sheep or a lamb (3:6-11) | 42.4-48.3 and for a goat (3:12-16) | 48.3-62.9 all fat belongs to the LORD, a lasting law; no fat and no blood is eaten (3:16-17)
const S1 = [K(0.0, 0.0, P3(4.0, 10.15, 0.35), 0, 6, 1.1, { dy: 60 }), K(0.0, 1.4, P3(4.0, 9.2, 1.0), 3, 12, 2.6, { dy: 60 })];
const S2 = [K(1.3, 1.3, P3(3.85, 9.4, 0.3), 14, 8, 1.2, { dy: 140 }), K(1.3, 2.9, P3(3.9, 9.4, 0.3), 4, 8, 1.0, { dy: 140 })];
const S3 = [K(2.8, 2.8, P3(4.0, 10.0, 0.35), -12, 8, 1.6, { dy: 110 }), K(2.8, 4.3, P3(4.0, 10.0, 0.4), 4, 8, 1.35, { dy: 110 })];
const S4 = [K(4.2, 4.2, P3(2.2, 11.3, 0.22), 20, 6, 0.85, { dy: 150 }), K(4.2, 6.3, P3(2.2, 11.3, 0.22), 12, 6, 0.72, { dy: 150 })];
const S5 = [K(6.2, 6.2, P3(2.45, 11.4, 0.25), -25, 8, 1.1, { dy: 140 }), K(6.2, 8.6, P3(2.45, 11.4, 0.25), -15, 8, 0.95, { dy: 140 })];
const S6 = [K(8.5, 8.5, P3(2.45, 11.25, 0.3), 20, 8, 1.25, { dy: 150 }), K(8.5, 11.65, P3(3.2, 10.75, 0.28), 34, 8, 0.85, { dy: 150 })];
const S7 = [K(11.55, 11.55, P3(3.55, 10.5, 0.3), 45, 6, 0.9, { dy: 190 }), K(11.55, 12.7, P3(3.6, 10.45, 0.3), 52, 6, 0.75, { dy: 190 })];
const S8 = [K(12.6, 12.6, P3(3.7, 10.36, 0.27), 40, 6, 0.62, { dy: 220 }), K(12.6, 14.2, P3(3.7, 10.36, 0.27), 52, 6, 0.46, { dy: 220 })];
const S9 = [K(14.1, 14.1, P3(3.6, 10.5, 0.25), -12, 8, 1.0, { dy: 130 }), K(14.1, 15.4, P3(4.3, 10.7, 0.25), 10, 8, 1.1, { dy: 130 })];
const S10 = [K(15.3, 15.3, P3(3.9, 9.9, 0.4), 8, 8, 1.8, { dy: 100 }), K(15.3, 18.0, P3(3.9, 9.9, 0.4), 2, 8, 1.5, { dy: 100 })];
const S11 = [K(17.9, 17.9, P3(4.0, 9.7, 0.35), 0, 8, 1.5, { dy: 110 }), K(17.9, 20.7, P3(4.0, 10.1, 0.35), 2, 8, 1.2, { dy: 110 })];
const S12 = [K(20.6, 20.6, P3(3.85, 10.2, 0.25), -60, 6, 0.8, { dy: 210 }), K(20.6, 22.3, P3(3.85, 10.2, 0.25), -50, 6, 0.65, { dy: 210 })];
const S13 = [K(22.2, 22.2, P3(4.0, 10.15, 0.25), -75, 10, 0.95, { dy: 200 }), K(22.2, 23.4, P3(4.0, 10.15, 0.25), 0, 10, 0.95, { dy: 200 }), K(22.2, 24.8, P3(4.0, 10.15, 0.25), 75, 10, 0.95, { dy: 200 })];
const S14 = [K(24.7, 24.7, P3(3.62, 10.3, 0.35), 30, 6, 0.7, { dy: 220 }), K(24.7, 27.65, P3(3.62, 10.3, 0.35), 20, 6, 0.55, { dy: 220 })];
const S15 = [K(27.55, 27.55, P3(3.62, 10.3, 0.35), 10, 6, 0.5, { dy: 230 }), K(27.55, 28.9, P3(3.62, 10.3, 0.35), 0, 6, 0.45, { dy: 230 })];
const S16 = [K(28.8, 28.8, P3(3.85, 10.2, 0.35), -20, 10, 0.8, { dy: 220 }), K(28.8, 30.5, P3(4.0, 10.15, 0.4), -8, 10, 0.62, { dy: 220 })];
const S17 = [K(30.4, 30.4, P3(4.0, 10.15, 0.4), 0, 8, 0.9, { dy: 110 }), K(30.4, 33.0, P3(4.0, 9.6, 1.1), 0, 10, 1.9, { dy: 110 })];
const S18 = [K(32.9, 32.9, P3(5.3, 10.75, 0.22), 20, 8, 1.15, { dy: 140 }), K(32.9, 35.6, P3(5.0, 10.6, 0.22), 28, 8, 0.92, { dy: 140 })];
const S19 = [K(35.5, 35.5, P3(4.85, 10.75, 0.25), 25, 6, 0.95, { dy: 170 }), K(35.5, 37.1, P3(4.75, 10.65, 0.25), 32, 6, 0.8, { dy: 170 })];
const S20 = [K(37.0, 37.0, P3(4.78, 10.45, 0.22), 42, 6, 0.62, { dy: 200 }), K(37.0, 38.6, P3(4.7, 10.45, 0.22), 34, 6, 0.5, { dy: 200 })];
const S21 = [K(38.5, 38.5, P3(4.25, 10.25, 0.25), 48, 6, 0.8, { dy: 210 }), K(38.5, 40.0, P3(4.2, 10.2, 0.25), 38, 6, 0.65, { dy: 210 })];
const S22 = [K(39.9, 39.9, P3(4.0, 10.15, 0.3), 0, 10, 0.9, { dy: 220 }), K(39.9, 42.5, P3(4.0, 10.15, 0.4), 4, 10, 0.75, { dy: 220 })];
const S23 = [K(42.4, 42.4, P3(4.7, 10.75, 0.3), 12, 6, 0.95, { dy: 160 }), K(42.4, 44.1, P3(4.65, 10.72, 0.3), 20, 6, 0.8, { dy: 160 })];
const S24 = [K(44.0, 44.0, P3(4.72, 10.58, 0.28), -42, 6, 0.72, { dy: 200 }), K(44.0, 45.7, P3(4.72, 10.56, 0.28), -50, 6, 0.56, { dy: 200 })];
const S25 = [K(45.6, 45.6, P3(4.0, 10.15, 0.35), 0, 12, 0.8, { dy: 210 }), K(45.6, 48.4, P3(4.0, 10.2, 0.5), 0, 12, 1.0, { dy: 210 })];
const S26 = [K(48.3, 48.3, P3(4.0, 10.15, 0.4), -8, 10, 1.1, { dy: 110 }), K(48.3, 51.0, P3(4.0, 9.5, 1.0), 0, 10, 2.0, { dy: 110 })];
const S27 = [K(50.9, 50.9, P3(3.1, 11.8, 0.3), -14, 4, 1.4, { dy: 120 }), K(50.9, 53.9, P3(3.15, 11.8, 0.3), -6, 4, 1.15, { dy: 120 })];
const S28 = [K(53.8, 53.8, P3(4.0, 9.6, 0.5), 0, 16, 3.8, { dy: 60 }), K(53.8, 56.1, P3(4.0, 9.6, 0.5), 4, 18, 3.2, { dy: 60 })];
const S29 = [K(56.0, 56.0, P3(4.0, 10.15, 0.4), -24, 10, 0.85, { dy: 210 }), K(56.0, 58.0, P3(4.0, 10.15, 0.4), -14, 10, 0.7, { dy: 210 })];
const S30 = [K(57.9, 57.9, P3(4.0, 10.0, 0.25), 10, 8, 0.9, { dy: 90 }), K(57.9, 60.2, P3(4.0, 9.9, 0.5), 4, 10, 1.5, { dy: 90 }), K(57.9, 62.9, P3(4.0, 9.2, 1.0), 0, 12, 2.8, { dy: 90 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('told', S2, { xin: 0 }), landShot('comm', S3, { xin: 0 }), landShot('herd', S4, { xin: 0 }), landShot('mf', S5, { xin: 0 }), landShot('blem', S6, { xin: 0 }), landShot('giver', S7, { xin: 0 }), landShot('hand', S8, { xin: 0 }), landShot('slay', S9, { xin: 0 }), landShot('entr', S10, { xin: 0 }), landShot('sons', S11, { xin: 0 }), landShot('splash', S12, { xin: 0 }), landShot('every', S13, { xin: 0 }), landShot('fat', S14, { xin: 0 }), landShot('kid', S15, { xin: 0 }), landShot('burn', S16, { xin: 0 }), landShot('byfire', S17, { xin: 0 }), landShot('law', S18, { xin: 0 }), landShot('lamb', S19, { xin: 0 }), landShot('lhand', S20, { xin: 0 }), landShot('lblood', S21, { xin: 0 }), landShot('lfat', S22, { xin: 0 }), landShot('goat', S23, { xin: 0 }), landShot('rites', S24, { xin: 0 }), landShot('gfat', S25, { xin: 0 }), landShot('allfat', S26, { xin: 0 }), landShot('lasting', S27, { xin: 0 }), landShot('wherever', S28, { xin: 0 }), landShot('nofat', S29, { xin: 0 }), landShot('noblood', S30, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.6, b: 1.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE COMMUNION', 'SACRIFICE'], a: 2.25, b: 3.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FROM THE HERD'], a: 5.3, b: 6.45, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MALE OR FEMALE'], a: 6.6, b: 8.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WITHOUT', 'BLEMISH'], a: 9.0, b: 10.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE GIVER'], a: 11.85, b: 12.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A HAND ON', 'ITS HEAD'], a: 12.7, b: 14.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AT THE ENTRANCE'], a: 15.3, b: 16.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OF THE TENT', 'OF MEETING'], a: 16.4, b: 17.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["AARON'S SONS"], a: 18.65, b: 19.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS'], a: 19.8, b: 20.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SPLASH THE BLOOD'], a: 20.75, b: 21.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AGAINST', 'THE ALTAR'], a: 21.85, b: 22.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ON EVERY SIDE'], a: 22.95, b: 24.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE FAT'], a: 25.55, b: 26.25, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE INNER', 'PARTS'], a: 26.3, b: 27.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND THE', 'KIDNEYS'], a: 27.6, b: 28.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BURNED ON', 'THE ALTAR'], a: 28.95, b: 30.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AN OFFERING', 'BY FIRE'], a: 30.5, b: 31.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO THE LORD'], a: 31.95, b: 32.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE SAME LAW'], a: 34.3, b: 35.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SHEEP', 'OR LAMB'], a: 35.65, b: 36.95, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A HAND ON', 'ITS HEAD'], a: 37.2, b: 38.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BLOOD ON', 'THE ALTAR'], a: 38.7, b: 39.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE FAT', 'BURNED'], a: 40.05, b: 41.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A GOAT'], a: 42.7, b: 43.35, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OFFERED TOO'], a: 43.4, b: 44.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE SAME', 'RITES'], a: 44.35, b: 45.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE FAT IS', "THE LORD'S"], a: 45.85, b: 47.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ALL FAT', 'BELONGS'], a: 48.65, b: 49.9, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TO THE LORD'], a: 49.95, b: 50.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A LASTING', 'LAW'], a: 51.5, b: 52.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['EVERY', 'GENERATION'], a: 52.8, b: 54.05, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WHEREVER', 'YOU LIVE'], a: 54.1, b: 55.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NEVER EAT', 'ANY FAT'], a: 56.6, b: 57.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NEVER EAT', 'ANY BLOOD'], a: 58.5, b: 60.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['IN THIS', 'OFFERING'], a: 62.55, b: 63.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ORDINARY', 'FAMILIES'], a: 64.0, b: 65.15, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CAME CLOSE', 'TO GOD'], a: 65.2, b: 66.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EACH WITH THEIR', 'OWN ANIMAL'], a: 67.05, b: 68.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A HAND ON', 'ITS HEAD'], a: 68.8, b: 70.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOBODY NEEDED'], a: 71.7, b: 72.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AN INVITATION', 'FROM A KING'], a: 73.05, b: 74.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU FEEL', 'TOO SMALL'], a: 76.45, b: 77.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TOO BUSY'], a: 78.2, b: 79.05, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TOO FAR', 'FROM HIM'], a: 79.1, b: 80.25, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['COME NEAR', 'ANYWAY'], a: 81.7, b: 83.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE MADE', 'A WAY'], a: 83.05, b: 84.15, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 93', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 3', 0.8, 1.95], ['LEVITICUS 3', 2.45, 3.7], ['LEVITICUS 3', 5.5, 6.45], ['LEVITICUS 3', 6.8, 8.1], ['LEVITICUS 3', 9.2, 10.4], ['LEVITICUS 3', 12.05, 12.65], ['LEVITICUS 3', 12.9, 14.05], ['LEVITICUS 3', 15.5, 16.35], ['LEVITICUS 3', 16.6, 17.6], ['LEVITICUS 3', 18.85, 19.7], ['LEVITICUS 3', 20.0, 20.55], ['LEVITICUS 3', 20.95, 21.8], ['LEVITICUS 3', 22.05, 22.85], ['LEVITICUS 3', 23.15, 24.0], ['LEVITICUS 3', 25.75, 26.25], ['LEVITICUS 3', 26.5, 27.4], ['LEVITICUS 3', 27.8, 28.7], ['LEVITICUS 3', 29.15, 30.4], ['LEVITICUS 3', 30.7, 31.9], ['LEVITICUS 3', 32.15, 32.9], ['LEVITICUS 3', 34.5, 35.55], ['LEVITICUS 3', 35.85, 36.95], ['LEVITICUS 3', 37.4, 38.45], ['LEVITICUS 3', 38.9, 39.95], ['LEVITICUS 3', 40.25, 41.3], ['LEVITICUS 3', 42.9, 43.35], ['LEVITICUS 3', 43.6, 44.3], ['LEVITICUS 3', 44.55, 45.5], ['LEVITICUS 3', 46.05, 47.2], ['LEVITICUS 3', 48.85, 49.9], ['LEVITICUS 3', 50.15, 50.9], ['LEVITICUS 3', 51.7, 52.75], ['LEVITICUS 3', 53.0, 54.05], ['LEVITICUS 3', 54.3, 55.5], ['LEVITICUS 3', 56.8, 57.75], ['LEVITICUS 3', 58.7, 60.0]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 3', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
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


