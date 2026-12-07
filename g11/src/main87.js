// The Living Word Films, Episode 87 - Exodus 37. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world87.js';
import { makeReflect, RT } from './reflect87.js';
import { makeEnding, endingReady, drawEnding } from './end87.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs87.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 9.0, b1 15.9, b2 23.4, c1 30.2, c2 38.3, d1 46.2, d2 54.5, h1 62.4, h2 67.4, h3 72.9, h4 78.1, i 85.4
// phases of the world: 0-8.8 Bezalel makes the ark of acacia wood and covers it with pure gold, inside and out, with a molding of gold (37:1-2) | 8.8-15.8 four gold rings are cast and poles of acacia covered in gold are made to carry it (37:3-5) | 15.8-23.2 the cover of pure gold and the two cherubim of beaten gold at its ends, of the same piece (37:6-8) | 23.2-30.1 the cherubim face each other, wings spread upward, shielding the cover, faces toward it (37:9) | 30.1-38.1 the table of acacia and pure gold with its dishes, cups, pitchers and bowls for drink offerings (37:10-16) | 38.1-46.1 the lampstand of beaten gold, one piece, six branches, almond blossoms, seven lamps (37:17-24) | 46.1-54.4 the altar of incense of acacia covered in gold, horns, rings and poles (37:25-28) | 54.4-62.9 a perfumer prepares the holy anointing oil and the pure fragrant incense (37:29); the ark in its pool of light
const S1 = [K(0.0, 0.0, P3(5.25, 8.28, 0.3), 18, 12, 0.72, { dy: 60 }), K(0.0, 1.5, P3(5.25, 8.28, 0.3), 10, 10, 0.55, { dy: 60 })];
const S2 = [K(1.4, 1.4, P3(4.0, 8.45, 0.2), 16, 18, 0.8, { dy: 90 }), K(1.4, 3.1, P3(4.0, 8.45, 0.2), -4, 18, 0.66, { dy: 90 })];
const S3 = [K(3.0, 3.0, P3(4.0, 8.45, 0.18), 38, 14, 0.62, { dy: 160 }), K(3.0, 5.0, P3(4.0, 8.45, 0.18), 22, 14, 0.5, { dy: 160 })];
const S4 = [K(4.9, 4.9, P3(4.0, 8.45, 0.17), 12, 52, 0.52, { dy: 320 }), K(4.9, 7.0, P3(4.0, 8.45, 0.17), -10, 50, 0.46, { dy: 320 })];
const S5 = [K(6.9, 6.9, P3(4.0, 8.45, 0.2), -28, 24, 0.52, { dy: 200 }), K(6.9, 8.9, P3(4.0, 8.45, 0.2), -10, 24, 0.42, { dy: 200 })];
const S6 = [K(8.8, 8.8, P3(2.83, 8.3, 0.14), -22, 18, 0.62, { dy: 300 }), K(8.8, 11.1, P3(2.85, 8.3, 0.14), 2, 18, 0.54, { dy: 300 })];
const S7 = [K(11.0, 11.0, P3(4.0, 8.45, 0.14), 32, 18, 0.78, { dy: 130 }), K(11.0, 13.1, P3(4.0, 8.45, 0.14), 14, 18, 0.66, { dy: 130 })];
const S8 = [K(13.0, 13.0, P3(4.0, 8.45, 0.22), 10, 14, 1.4, { dy: 60 }), K(13.0, 15.9, P3(4.0, 8.45, 0.24), -8, 14, 1.12, { dy: 60 })];
const S9 = [K(15.8, 15.8, P3(4.0, 8.45, 0.24), -22, 22, 0.74, { dy: 60 }), K(15.8, 18.3, P3(4.0, 8.45, 0.24), 0, 22, 0.56, { dy: 60 })];
const S10 = [K(18.2, 18.2, P3(4.0, 8.45, 0.26), 16, 10, 0.62, { dy: 60 }), K(18.2, 21.4, P3(4.0, 8.45, 0.26), 4, 12, 0.5, { dy: 60 })];
const S11 = [K(21.3, 21.3, P3(3.92, 8.45, 0.24), 22, 10, 0.42, { dy: 230 }), K(21.3, 23.3, P3(3.92, 8.45, 0.24), 8, 10, 0.36, { dy: 230 })];
const S12 = [K(23.2, 23.2, P3(4.0, 8.45, 0.27), 34, 14, 0.62, { dy: 60 }), K(23.2, 25.2, P3(4.0, 8.45, 0.27), 16, 14, 0.52, { dy: 60 })];
const S13 = [K(25.1, 25.1, P3(4.0, 8.45, 0.3), 26, 16, 0.6, { dy: 60 }), K(25.1, 27.0, P3(4.0, 8.45, 0.3), 8, 16, 0.52, { dy: 60 })];
const S14 = [K(26.9, 26.9, P3(4.0, 8.45, 0.3), -26, 30, 0.54, { dy: 60 }), K(26.9, 28.3, P3(4.0, 8.45, 0.3), -10, 34, 0.48, { dy: 60 })];
const S15 = [K(28.2, 28.2, P3(4.06, 8.45, 0.31), 54, 12, 0.34, { dy: 60 }), K(28.2, 30.2, P3(4.06, 8.45, 0.31), 40, 12, 0.28, { dy: 60 })];
const S16 = [K(30.1, 30.1, P3(3.0, 9.25, 0.14), -34, 20, 0.78, { dy: 130 }), K(30.1, 33.5, P3(3.0, 9.25, 0.14), -14, 20, 0.6, { dy: 130 })];
const S17 = [K(33.4, 33.4, P3(3.0, 9.25, 0.18), 12, 32, 0.56, { dy: 230 }), K(33.4, 35.9, P3(3.0, 9.25, 0.18), -8, 30, 0.52, { dy: 230 })];
const S18 = [K(35.8, 35.8, P3(3.04, 9.25, 0.18), -22, 26, 0.46, { dy: 300 }), K(35.8, 38.2, P3(3.04, 9.25, 0.18), -8, 26, 0.54, { dy: 300 })];
const S19 = [K(38.1, 38.1, P3(4.0, 9.3, 0.14), 6, 12, 0.62, { dy: 320 }), K(38.1, 41.5, P3(4.0, 9.3, 0.16), -10, 12, 0.56, { dy: 320 })];
const S20 = [K(41.4, 41.4, P3(4.0, 9.3, 0.2), -16, 10, 0.62, { dy: 240 }), K(41.4, 43.1, P3(4.0, 9.3, 0.2), 0, 10, 0.52, { dy: 240 })];
const S21 = [K(43.0, 43.0, P3(4.0, 9.3, 0.24), 16, 8, 0.4, { dy: 330 }), K(43.0, 44.7, P3(4.0, 9.3, 0.24), 26, 8, 0.36, { dy: 330 })];
const S22 = [K(44.6, 44.6, P3(4.0, 9.3, 0.25), 0, 6, 0.44, { dy: 200 }), K(44.6, 46.2, P3(4.0, 9.3, 0.26), 0, 8, 0.64, { dy: 200 })];
const S23 = [K(46.1, 46.1, P3(5.05, 9.25, 0.1), -30, 18, 0.6, { dy: 330 }), K(46.1, 48.9, P3(5.05, 9.25, 0.1), -20, 18, 0.56, { dy: 330 })];
const S24 = [K(48.8, 48.8, P3(5.05, 9.25, 0.12), 22, 16, 0.6, { dy: 330 }), K(48.8, 50.6, P3(5.05, 9.25, 0.12), 10, 16, 0.55, { dy: 330 })];
const S25 = [K(50.5, 50.5, P3(5.05, 9.25, 0.17), -4, 22, 0.58, { dy: 330 }), K(50.5, 54.5, P3(5.05, 9.25, 0.17), 22, 24, 0.62, { dy: 330 })];
const S26 = [K(54.4, 54.4, P3(4.1, 10.0, 0.17), 2, 14, 0.6, { dy: 300 }), K(54.4, 56.8, P3(4.1, 10.0, 0.17), -14, 14, 0.5, { dy: 300 })];
const S27 = [K(56.7, 56.7, P3(4.06, 10.0, 0.3), 4, 10, 0.6, { dy: 60 }), K(56.7, 60.1, P3(4.06, 10.0, 0.36), -6, 12, 0.74, { dy: 60 })];
const S28 = [K(60.0, 60.0, P3(4.0, 8.45, 0.2), 10, 18, 1.0, { dy: 60 }), K(60.0, 61.4, P3(4.0, 8.75, 0.22), 2, 26, 1.9, { dy: 60 }), K(60.0, 62.9, P3(4.0, 9.1, 0.25), -8, 34, 3.4, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('beat', S1, { xin: 0 }), landShot('ark', S2, { xin: 0 }), landShot('gold', S3, { xin: 0 }), landShot('inside', S4, { xin: 0 }), landShot('molding', S5, { xin: 0 }), landShot('rings', S6, { xin: 0 }), landShot('poles', S7, { xin: 0 }), landShot('carry', S8, { xin: 0 }), landShot('cover', S9, { xin: 0 }), landShot('cherubim', S10, { xin: 0 }), landShot('samepiece', S11, { xin: 0 }), landShot('face', S12, { xin: 0 }), landShot('wings', S13, { xin: 0 }), landShot('shield', S14, { xin: 0 }), landShot('faces', S15, { xin: 0 }), landShot('table', S16, { xin: 0 }), landShot('vessels', S17, { xin: 0 }), landShot('bowls', S18, { xin: 0 }), landShot('lampstand', S19, { xin: 0 }), landShot('branches', S20, { xin: 0 }), landShot('blossoms', S21, { xin: 0 }), landShot('lamps', S22, { xin: 0 }), landShot('altar', S23, { xin: 0 }), landShot('altargold', S24, { xin: 0 }), landShot('horns', S25, { xin: 0 }), landShot('perfumer', S26, { xin: 0 }), landShot('incense', S27, { xin: 0 }), landShot('finale', S28, { xin: 0 }),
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
  { l: ['BEZALEL MADE', 'THE ARK'], a: 0.55, b: 1.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OF ACACIA', 'WOOD'], a: 1.9, b: 2.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['COVERED WITH', 'PURE GOLD'], a: 3.1, b: 4.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['INSIDE', 'AND OUT'], a: 5.1, b: 6.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A MOLDING', 'OF GOLD'], a: 6.95, b: 8.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOUR GOLD RINGS', 'CAST FOR IT'], a: 9.05, b: 11.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['POLES OF', 'ACACIA WOOD'], a: 11.65, b: 12.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COVERED', 'IN GOLD'], a: 13.05, b: 14.25, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['MADE TO', 'CARRY IT'], a: 14.4, b: 15.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A COVER OF', 'PURE GOLD'], a: 15.95, b: 18.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWO CHERUBIM'], a: 18.3, b: 19.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OF BEATEN GOLD'], a: 19.5, b: 20.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AT ITS ENDS'], a: 20.45, b: 21.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FROM THE', 'SAME PIECE'], a: 21.5, b: 23.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE CHERUBIM', 'FACED EACH OTHER'], a: 23.5, b: 25.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['WINGS SPREAD', 'UPWARD'], a: 25.3, b: 26.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SHIELDING', 'THE COVER'], a: 26.85, b: 28.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEIR FACES', 'TOWARD IT'], a: 28.3, b: 29.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE TABLE'], a: 30.3, b: 31.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OF ACACIA', 'AND PURE GOLD'], a: 31.3, b: 33.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['DISHES AND', 'CUPS'], a: 33.75, b: 35.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['PITCHERS AND', 'BOWLS'], a: 35.25, b: 36.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOR DRINK', 'OFFERINGS'], a: 36.55, b: 38.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LAMPSTAND'], a: 38.4, b: 39.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FROM ONE PIECE', 'OF BEATEN GOLD'], a: 39.5, b: 41.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SIX BRANCHES'], a: 41.8, b: 43.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ALMOND', 'BLOSSOMS'], a: 43.2, b: 44.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SEVEN LAMPS'], a: 44.65, b: 46.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE ALTAR', 'OF INCENSE'], a: 46.25, b: 47.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MADE OF ACACIA'], a: 47.7, b: 49.15, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['COVERED IN GOLD'], a: 49.2, b: 50.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HORNS AT', 'ITS CORNERS'], a: 50.85, b: 52.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['RINGS FOR', 'POLES'], a: 52.6, b: 54.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A PERFUMER', 'PREPARED'], a: 54.6, b: 56.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE HOLY', 'ANOINTING OIL'], a: 56.15, b: 57.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['PURE, FRAGRANT', 'INCENSE'], a: 57.4, b: 59.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOLD. WOOD.', 'RINGS. POLES.'], a: 62.45, b: 64.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EVERY PIECE', 'MADE BY HAND'], a: 65.0, b: 67.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE ARK', 'PIECE BY PIECE'], a: 67.45, b: 69.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT IN ONE', 'FLASH OF', 'INSPIRATION'], a: 70.0, b: 72.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['MOST GOOD THINGS', 'ARE MADE THAT WAY'], a: 72.95, b: 75.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ONE CAREFUL TASK', 'AFTER ANOTHER'], a: 75.4, b: 77.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ["DO TODAY'S SMALL", 'PIECE WELL'], a: 78.15, b: 80.35, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['IT MAY BELONG', 'TO SOMETHING HOLY'], a: 80.5, b: 83.4, y: 330, size: 88, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 87', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 37', 0.75, 1.8], ['EXODUS 37', 2.1, 2.9], ['EXODUS 37', 3.3, 4.9], ['EXODUS 37', 5.3, 6.6], ['EXODUS 37', 7.15, 8.5], ['EXODUS 37', 9.25, 11.3], ['EXODUS 37', 11.85, 12.95], ['EXODUS 37', 13.25, 14.25], ['EXODUS 37', 14.6, 15.8], ['EXODUS 37', 16.15, 18.0], ['EXODUS 37', 18.5, 19.4], ['EXODUS 37', 19.7, 20.4], ['EXODUS 37', 20.65, 21.4], ['EXODUS 37', 21.7, 23.0], ['EXODUS 37', 23.7, 25.1], ['EXODUS 37', 25.5, 26.7], ['EXODUS 37', 27.05, 28.05], ['EXODUS 37', 28.5, 29.9], ['EXODUS 37', 30.5, 31.2], ['EXODUS 37', 31.5, 33.2], ['EXODUS 37', 33.95, 35.2], ['EXODUS 37', 35.45, 36.5], ['EXODUS 37', 36.75, 38.0], ['EXODUS 37', 38.6, 39.5], ['EXODUS 37', 39.7, 41.4], ['EXODUS 37', 42.0, 43.1], ['EXODUS 37', 43.4, 44.45], ['EXODUS 37', 44.85, 46.0], ['EXODUS 37', 46.45, 47.6], ['EXODUS 37', 47.9, 49.15], ['EXODUS 37', 49.4, 50.7], ['EXODUS 37', 51.05, 52.4], ['EXODUS 37', 52.8, 54.0], ['EXODUS 37', 54.8, 56.1], ['EXODUS 37', 56.35, 57.3], ['EXODUS 37', 57.6, 59.8]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 37', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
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


