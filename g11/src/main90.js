// The Living Word Films, Episode 90 - Exodus 40. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world90.js';
import { makeReflect, RT } from './reflect90.js';
import { makeEnding, endingReady, drawEnding } from './end90.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs90.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 8.1, b1 17.9, b2 23.8, c1 31.5, c2 36.7, d1 45.2, d2 50.8, h1 62.5, h2 68.2, h3 72.6, h4 77.9, i 85.4
// phases of the world: 0-7.9 first light on the camp, the LORD speaks to Moses, the plan of the dwelling is set out (40:1-2) | 7.9-17.8 the ark behind the veil, the table and the lampstand, the incense altar, the altar of burnt offering and the basin with water (40:3-8) | 17.8-26.8 the anointing, Aaron and his sons washed, dressed and anointed (40:9-15), Moses did just as the LORD had commanded (40:16) | 26.8-36.4 the tablets in the ark, the veil hung, the bread, the lamps and the incense (40:20-27) | 36.4-50.0 Moses finishes the work (40:33), the cloud covers the tent, the glory of the LORD fills the dwelling and Moses cannot enter (40:34-35) | 50.0-62.9 the cloud lifts and Israel sets out, cloud by day and fire by night in the sight of all Israel (40:36-38)
const S1 = [K(0.0, 0.0, P3(4.0, 9.4, 0.45), 6, 4, 3.0, { dy: 60 }), K(0.0, 2.2, P3(4.0, 9.4, 0.3), 2, 5, 2.3, { dy: 60 })];
const S2 = [K(2.1, 2.1, P3(4.15, 9.5, 0.2), 12, 8, 1.7, { dy: 100 }), K(2.1, 4.45, P3(4.1, 9.5, 0.2), -4, 8, 1.4, { dy: 100 })];
const S3 = [K(4.35, 4.35, P3(4.0, 8.9, 0.3), -14, 14, 1.9, { dy: 100 }), K(4.35, 6.0, P3(4.0, 8.85, 0.3), 0, 14, 1.7, { dy: 100 }), K(4.35, 8.0, P3(4.0, 8.8, 0.32), 10, 14, 1.5, { dy: 100 })];
const S4 = [K(7.9, 7.9, P3(4.0, 7.98, 0.1), -8, 14, 0.34, { dy: 200 }), K(7.9, 9.35, P3(4.0, 7.98, 0.1), 10, 14, 0.28, { dy: 200 })];
const S5 = [K(9.25, 9.25, P3(4.0, 8.3, 0.25), 10, 12, 0.85, { dy: 170 }), K(9.25, 10.3, P3(4.0, 8.3, 0.25), -6, 12, 0.72, { dy: 170 })];
const S6 = [K(10.2, 10.2, P3(3.64, 8.95, 0.12), 10, 14, 0.52, { dy: 200 }), K(10.2, 11.0, P3(3.64, 8.95, 0.12), -4, 14, 0.44, { dy: 200 })];
const S7 = [K(10.9, 10.9, P3(4.36, 8.95, 0.14), -8, 12, 0.52, { dy: 200 }), K(10.9, 12.8, P3(4.36, 8.95, 0.14), 6, 12, 0.46, { dy: 200 })];
const S8 = [K(12.7, 12.7, P3(4.0, 10.15, 0.1), 12, 14, 0.6, { dy: 200 }), K(12.7, 15.5, P3(4.0, 10.15, 0.1), -8, 14, 0.46, { dy: 200 })];
const S9 = [K(15.4, 15.4, P3(4.0, 9.62, 0.1), 22, 16, 0.52, { dy: 200 }), K(15.4, 17.9, P3(4.0, 9.62, 0.1), 8, 16, 0.42, { dy: 200 })];
const S10 = [K(17.8, 17.8, P3(4.15, 10.0, 0.22), -14, 12, 0.95, { dy: 130 }), K(17.8, 18.9, P3(4.15, 10.0, 0.22), 0, 12, 0.8, { dy: 130 })];
const S11 = [K(18.8, 18.8, P3(4.0, 9.7, 0.2), 0, 12, 0.85, { dy: 130 }), K(18.8, 19.8, P3(4.0, 9.7, 0.2), 8, 12, 0.72, { dy: 130 })];
const S12 = [K(19.7, 19.7, P3(3.7, 9.65, 0.22), -10, 8, 0.55, { dy: 140 }), K(19.7, 20.75, P3(3.7, 9.65, 0.22), 4, 8, 0.48, { dy: 140 })];
const S13 = [K(20.65, 20.65, P3(4.35, 10.75, 0.22), -6, 8, 1.15, { dy: 120 }), K(20.65, 23.7, P3(4.35, 10.75, 0.22), 8, 8, 1.0, { dy: 120 })];
const S14 = [K(23.6, 23.6, P3(4.0, 10.7, 0.2), 0, 8, 1.5, { dy: 120 }), K(23.6, 25.0, P3(4.0, 9.7, 0.22), 0, 10, 1.2, { dy: 120 }), K(23.6, 26.9, P3(3.95, 8.7, 0.2), 6, 12, 0.8, { dy: 120 })];
const S15 = [K(26.8, 26.8, P3(3.88, 8.2, 0.15), 14, 12, 0.52, { dy: 200 }), K(26.8, 29.0, P3(3.88, 8.2, 0.15), 18, 16, 0.42, { dy: 200 })];
const S16 = [K(28.9, 28.9, P3(4.0, 8.3, 0.3), 8, 10, 0.95, { dy: 150 }), K(28.9, 30.7, P3(4.0, 8.3, 0.3), -4, 10, 0.82, { dy: 150 })];
const S17 = [K(30.6, 30.6, P3(3.64, 8.95, 0.14), 6, 14, 0.52, { dy: 200 }), K(30.6, 33.05, P3(3.64, 8.95, 0.14), -6, 14, 0.44, { dy: 200 })];
const S18 = [K(32.95, 32.95, P3(4.36, 8.95, 0.16), -6, 12, 0.44, { dy: 200 }), K(32.95, 34.3, P3(4.36, 8.95, 0.16), 6, 12, 0.36, { dy: 200 })];
const S19 = [K(34.2, 34.2, P3(4.0, 8.52, 0.16), 0, 12, 0.46, { dy: 200 }), K(34.2, 36.5, P3(4.0, 8.52, 0.22), 0, 12, 0.42, { dy: 200 })];
const S20 = [K(36.4, 36.4, P3(4.0, 9.0, 0.3), -12, 10, 1.7, { dy: 90 }), K(36.4, 39.1, P3(4.0, 9.0, 0.3), 8, 10, 2.0, { dy: 90 })];
const S21 = [K(39.0, 39.0, P3(4.0, 8.6, 0.5), 4, 12, 2.0, { dy: 90 }), K(39.0, 41.7, P3(4.0, 8.6, 0.55), -6, 12, 2.2, { dy: 90 })];
const S22 = [K(41.6, 41.6, P3(4.0, 8.6, 0.35), 0, 8, 1.6, { dy: 110 }), K(41.6, 43.4, P3(4.0, 8.6, 0.35), 0, 8, 1.2, { dy: 110 })];
const S23 = [K(43.3, 43.3, P3(4.0, 8.7, 0.3), 0, 8, 0.95, { dy: 120 }), K(43.3, 44.7, P3(4.0, 8.7, 0.3), -4, 8, 0.8, { dy: 120 })];
const S24 = [K(44.6, 44.6, P3(4.3, 9.5, 0.22), -14, 8, 1.0, { dy: 120 }), K(44.6, 47.3, P3(4.3, 9.5, 0.22), -4, 8, 1.1, { dy: 120 })];
const S25 = [K(47.2, 47.2, P3(4.0, 8.6, 0.6), 12, 6, 2.2, { dy: 80 }), K(47.2, 50.1, P3(4.0, 8.6, 0.6), 0, 8, 1.8, { dy: 80 })];
const S26 = [K(50.0, 50.0, P3(4.0, 9.0, 0.9), 0, 10, 2.2, { dy: 70 }), K(50.0, 52.5, P3(4.5, 9.0, 1.3), 8, 8, 2.6, { dy: 70 })];
const S27 = [K(52.4, 52.4, P3(5.0, 11.3, 0.3), -10, 8, 1.8, { dy: 100 }), K(52.4, 54.1, P3(6.6, 11.4, 0.3), -24, 8, 1.8, { dy: 100 })];
const S28 = [K(54.0, 54.0, P3(4.5, 10.0, 0.8), 5, 14, 3.0, { dy: 60 }), K(54.0, 55.5, P3(4.5, 10.0, 0.9), 12, 14, 3.2, { dy: 60 })];
const S29 = [K(55.4, 55.4, P3(4.0, 8.45, 1.0), 0, 10, 2.0, { dy: 60 }), K(55.4, 58.9, P3(4.0, 8.45, 1.1), 6, 14, 2.6, { dy: 60 })];
const S30 = [K(58.8, 58.8, P3(4.2, 9.6, 0.9), 0, 14, 3.6, { dy: 40 }), K(58.8, 62.9, P3(4.2, 9.6, 0.9), 8, 16, 4.2, { dy: 40 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('day1', S2, { xin: 0 }), landShot('setup', S3, { xin: 0 }), landShot('ark', S4, { xin: 0 }), landShot('veil', S5, { xin: 0 }), landShot('table', S6, { xin: 0 }), landShot('lamp', S7, { xin: 0 }), landShot('altar', S8, { xin: 0 }), landShot('basin', S9, { xin: 0 }), landShot('anoint', S10, { xin: 0 }), landShot('wash', S11, { xin: 0 }), landShot('dress', S12, { xin: 0 }), landShot('priests', S13, { xin: 0 }), landShot('obey', S14, { xin: 0 }), landShot('tablets', S15, { xin: 0 }), landShot('hung', S16, { xin: 0 }), landShot('bread', S17, { xin: 0 }), landShot('lamps', S18, { xin: 0 }), landShot('incense', S19, { xin: 0 }), landShot('finished', S20, { xin: 0 }), landShot('covers', S21, { xin: 0 }), landShot('glory', S22, { xin: 0 }), landShot('filled', S23, { xin: 0 }), landShot('cannot', S24, { xin: 0 }), landShot('rested', S25, { xin: 0 }), landShot('lifts', S26, { xin: 0 }), landShot('setsout', S27, { xin: 0 }), landShot('daycloud', S28, { xin: 0 }), landShot('nightfire', S29, { xin: 0 }), landShot('sight', S30, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.6, b: 2.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE FIRST DAY', 'OF THE', 'FIRST MONTH'], a: 2.4, b: 4.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['SET UP THE', 'DWELLING'], a: 4.5, b: 5.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE TENT', 'OF MEETING'], a: 5.8, b: 7.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE ARK'], a: 8.15, b: 9.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BEHIND', 'THE VEIL'], a: 9.3, b: 10.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE TABLE'], a: 10.25, b: 10.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LAMPSTAND'], a: 10.95, b: 12.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE ALTAR OF', 'OFFERING'], a: 12.85, b: 14.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AT THE', 'ENTRANCE'], a: 14.35, b: 15.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE BASIN'], a: 15.4, b: 16.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WITH WATER'], a: 16.25, b: 17.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ANOINT IT ALL'], a: 17.95, b: 18.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WASH'], a: 18.85, b: 19.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['DRESS AND', 'ANOINT AARON'], a: 19.75, b: 21.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND HIS SONS'], a: 21.15, b: 21.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AS PRIESTS'], a: 21.9, b: 23.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['JUST AS THE LORD', 'COMMANDED HIM'], a: 23.85, b: 26.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE TABLETS', 'IN THE ARK'], a: 27.3, b: 29.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HUNG', 'THE VEIL'], a: 29.05, b: 30.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BREAD ON', 'THE TABLE'], a: 31.55, b: 33.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['LIT THE LAMPS'], a: 33.35, b: 34.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BURNED', 'INCENSE'], a: 34.35, b: 36.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['MOSES FINISHED', 'THE WORK'], a: 36.75, b: 38.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE CLOUD'], a: 39.15, b: 40.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['COVERED', 'THE TENT'], a: 40.05, b: 41.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE GLORY', 'FILLS THE TENT'], a: 42.05, b: 44.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOSES COULD', 'NOT ENTER'], a: 45.25, b: 47.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE CLOUD', 'RESTED ON IT'], a: 47.5, b: 50.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE CLOUD', 'LIFTED'], a: 50.85, b: 52.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ISRAEL', 'SET OUT'], a: 52.6, b: 54.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BY DAY', 'THE CLOUD'], a: 54.1, b: 55.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BY NIGHT', 'FIRE'], a: 55.45, b: 57.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['IN THE SIGHT', 'OF ALL ISRAEL'], a: 57.1, b: 59.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['EVERYTHING', 'IN PLACE'], a: 62.6, b: 64.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AS COMMANDED'], a: 64.5, b: 65.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEN THE', 'GLORY CAME'], a: 65.85, b: 67.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEY DID NOT', 'MAKE THE GLORY'], a: 68.25, b: 70.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEY MADE A', 'PLACE FOR IT'], a: 70.45, b: 72.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ALL YOU CAN DO', 'IS PREPARE'], a: 72.7, b: 74.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SHOW UP'], a: 74.95, b: 75.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SET THINGS', 'IN ORDER'], a: 75.85, b: 77.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WAIT FOR', 'THE CLOUD'], a: 77.95, b: 79.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOVE WHEN', 'IT MOVES'], a: 79.55, b: 81.5, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 90', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 40', 0.8, 2.3], ['EXODUS 40', 2.6, 4.3], ['EXODUS 40', 4.7, 5.75], ['EXODUS 40', 6.0, 7.5], ['EXODUS 40', 8.35, 9.2], ['EXODUS 40', 9.5, 10.2], ['EXODUS 40', 10.45, 10.9], ['EXODUS 40', 11.15, 12.7], ['EXODUS 40', 13.05, 14.3], ['EXODUS 40', 14.55, 15.25], ['EXODUS 40', 15.6, 16.2], ['EXODUS 40', 16.45, 17.7], ['EXODUS 40', 18.15, 18.8], ['EXODUS 40', 19.05, 19.7], ['EXODUS 40', 19.95, 21.1], ['EXODUS 40', 21.35, 21.85], ['EXODUS 40', 22.1, 23.4], ['EXODUS 40', 24.05, 26.8], ['EXODUS 40', 27.5, 29.0], ['EXODUS 40', 29.25, 30.6], ['EXODUS 40', 31.75, 33.0], ['EXODUS 40', 33.55, 34.3], ['EXODUS 40', 34.55, 36.0], ['EXODUS 40', 36.95, 38.7], ['EXODUS 40', 39.35, 40.0], ['EXODUS 40', 40.25, 41.6], ['EXODUS 40', 42.25, 44.6], ['EXODUS 40', 45.45, 47.2], ['EXODUS 40', 47.7, 50.0], ['EXODUS 40', 51.05, 52.4], ['EXODUS 40', 52.8, 54.0], ['EXODUS 40', 54.3, 55.35], ['EXODUS 40', 55.65, 57.0], ['EXODUS 40', 57.3, 59.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 40', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 68.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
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


