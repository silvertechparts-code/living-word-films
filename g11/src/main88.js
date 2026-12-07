// The Living Word Films, Episode 88 - Exodus 38. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world88.js';
import { makeReflect, RT } from './reflect88.js';
import { makeEnding, endingReady, drawEnding } from './end88.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs88.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 9.6, b1 17.6, b2 25.6, c1 32.6, c2 44.0, d1 47.2, d2 53.3, h1 62.5, h2 68.0, h3 72.6, h4 79.8, i 85.4
// phases of the world: 0-8.9 the altar of acacia wood is covered in bronze, a horn at each corner (38:1-7) | 8.9-16.2 the basin and its stand of bronze, made from the mirrors of the women who served at the entrance of the tent of meeting (38:8) | 16.2-25.55 the court of fine linen hangings on columns with bronze bases and silver hooks (38:9-20) | 25.55-32.3 the accounts of the tent, at Moses' command, under Ithamar (38:21) | 32.3-43.9 Bezalel of Judah made all that the Lord commanded Moses; Oholiab of Dan, engraver and embroiderer (38:22-23) | 43.9-53.2 the gold of the offering, the silver of the census, a half-shekel from each man of twenty or older (38:24-28) | 53.2-60.0 the bronze of the offering: the altar, the pegs and the bases of the court (38:29-31) | 60.0-62.9 the finished work in a pool of light
const S1 = [K(0.0, 0.0, P3(5.25, 8.28, 0.3), 18, 12, 0.72, { dy: 60 }), K(0.0, 1.5, P3(5.25, 8.28, 0.3), 10, 10, 0.55, { dy: 60 })];
const S2 = [K(1.4, 1.4, P3(4.0, 8.6, 0.1), -14, 16, 0.62, { dy: 110 }), K(1.4, 3.1, P3(4.0, 8.6, 0.1), 6, 16, 0.5, { dy: 110 })];
const S3 = [K(3.0, 3.0, P3(4.0, 8.6, 0.1), 30, 14, 0.6, { dy: 160 }), K(3.0, 4.6, P3(4.0, 8.6, 0.1), 14, 14, 0.5, { dy: 160 })];
const S4 = [K(4.5, 4.5, P3(4.0, 8.6, 0.1), -26, 16, 0.56, { dy: 160 }), K(4.5, 6.1, P3(4.0, 8.6, 0.1), -8, 18, 0.48, { dy: 160 })];
const S5 = [K(6.0, 6.0, P3(4.0, 8.6, 0.15), 26, 24, 0.54, { dy: 200 }), K(6.0, 7.4, P3(4.0, 8.6, 0.16), 6, 24, 0.48, { dy: 200 }), K(6.0, 9.0, P3(4.0, 8.6, 0.16), -14, 22, 0.44, { dy: 200 })];
const S6 = [K(8.9, 8.9, P3(3.25, 9.5, 0.1), 20, 38, 0.6, { dy: 110 }), K(8.9, 12.0, P3(3.25, 9.5, 0.1), 2, 34, 0.52, { dy: 110 })];
const S7 = [K(11.9, 11.9, P3(2.65, 9.75, 0.25), 12, 12, 1.5, { dy: 120 }), K(11.9, 14.0, P3(2.7, 9.75, 0.25), -4, 12, 1.25, { dy: 120 })];
const S8 = [K(13.9, 13.9, P3(2.4, 9.95, 0.3), -10, 8, 0.95, { dy: 130 }), K(13.9, 16.3, P3(2.4, 9.95, 0.3), 6, 8, 0.8, { dy: 130 })];
const S9 = [K(16.2, 16.2, P3(2.4, 9.2, 0.3), 20, 14, 1.5, { dy: 90 }), K(16.2, 18.6, P3(2.4, 9.2, 0.3), 6, 14, 1.25, { dy: 90 })];
const S10 = [K(18.5, 18.5, P3(4.95, 9.55, 0.12), 32, 10, 1.1, { dy: 150 }), K(18.5, 20.15, P3(4.95, 9.55, 0.12), 16, 10, 0.9, { dy: 150 })];
const S11 = [K(20.05, 20.05, P3(5.2, 9.6, 0.15), 26, 12, 1.0, { dy: 160 }), K(20.05, 21.65, P3(5.2, 9.6, 0.15), 12, 12, 0.85, { dy: 160 })];
const S12 = [K(21.55, 21.55, P3(4.9, 9.6, 0.08), -30, 10, 0.8, { dy: 200 }), K(21.55, 23.8, P3(4.9, 9.6, 0.08), -30, 10, 0.6, { dy: 200 })];
const S13 = [K(23.7, 23.7, P3(5.3, 9.6, 0.27), 20, 8, 0.5, { dy: 260 }), K(23.7, 25.65, P3(5.3, 9.6, 0.27), 8, 8, 0.42, { dy: 260 })];
const S14 = [K(25.55, 25.55, P3(4.4, 10.0, 0.17), 2, 30, 0.6, { dy: 220 }), K(25.55, 27.35, P3(4.4, 10.0, 0.17), -12, 34, 0.52, { dy: 220 })];
const S15 = [K(27.25, 27.25, P3(4.55, 9.95, 0.25), 52, 8, 1.0, { dy: 130 }), K(27.25, 29.05, P3(4.55, 9.95, 0.25), 34, 8, 0.85, { dy: 130 })];
const S16 = [K(28.95, 28.95, P3(4.25, 9.85, 0.22), -6, 8, 0.95, { dy: 130 }), K(28.95, 30.6, P3(4.25, 9.85, 0.22), -6, 8, 0.8, { dy: 130 }), K(28.95, 32.4, P3(4.25, 9.85, 0.22), -10, 8, 0.7, { dy: 130 })];
const S17 = [K(32.3, 32.3, P3(3.4, 8.6, 0.28), -12, 8, 0.7, { dy: 100 }), K(32.3, 34.9, P3(3.4, 8.6, 0.28), 4, 8, 0.55, { dy: 100 })];
const S18 = [K(34.8, 34.8, P3(3.6, 8.64, 0.27), -22, 10, 0.95, { dy: 110 }), K(34.8, 38.1, P3(3.6, 8.64, 0.27), 0, 10, 0.8, { dy: 110 })];
const S19 = [K(38.0, 38.0, P3(4.65, 9.0, 0.25), 26, 10, 0.95, { dy: 120 }), K(38.0, 40.4, P3(4.65, 9.0, 0.25), 12, 10, 0.75, { dy: 120 })];
const S20 = [K(40.3, 40.3, P3(4.67, 9.05, 0.2), 10, 22, 0.5, { dy: 260 }), K(40.3, 42.25, P3(4.67, 9.05, 0.2), -6, 22, 0.42, { dy: 260 })];
const S21 = [K(42.15, 42.15, P3(4.84, 9.05, 0.2), -14, 14, 0.48, { dy: 260 }), K(42.15, 44.0, P3(4.84, 9.05, 0.2), 4, 14, 0.4, { dy: 260 })];
const S22 = [K(43.9, 43.9, P3(3.1, 10.35, 0.18), 14, 22, 1.15, { dy: 200 }), K(43.9, 45.4, P3(3.1, 10.35, 0.18), 0, 28, 1.0, { dy: 200 }), K(43.9, 47.0, P3(3.1, 10.35, 0.18), -12, 34, 0.85, { dy: 200 })];
const S23 = [K(46.9, 46.9, P3(4.9, 9.9, 0.22), 30, 14, 1.6, { dy: 150 }), K(46.9, 48.0, P3(4.55, 9.98, 0.2), 32, 14, 1.0, { dy: 150 }), K(46.9, 49.4, P3(4.5, 10.0, 0.2), 32, 16, 0.85, { dy: 150 })];
const S24 = [K(49.3, 49.3, P3(4.52, 9.98, 0.22), -34, 12, 0.6, { dy: 300 }), K(49.3, 51.25, P3(4.52, 9.98, 0.22), -18, 12, 0.5, { dy: 300 })];
const S25 = [K(51.15, 51.15, P3(4.85, 10.1, 0.22), 24, 8, 1.1, { dy: 150 }), K(51.15, 53.3, P3(4.85, 10.1, 0.22), 40, 8, 0.95, { dy: 150 })];
const S26 = [K(53.2, 53.2, P3(3.1, 10.35, 0.18), -12, 26, 1.0, { dy: 200 }), K(53.2, 55.3, P3(3.1, 10.35, 0.18), 8, 30, 0.85, { dy: 200 })];
const S27 = [K(55.2, 55.2, P3(3.7, 9.3, 0.2), 4, 22, 1.6, { dy: 120 }), K(55.2, 56.2, P3(4.0, 8.6, 0.15), 0, 22, 0.95, { dy: 120 }), K(55.2, 57.2, P3(4.0, 8.6, 0.12), -8, 22, 0.65, { dy: 120 })];
const S28 = [K(57.1, 57.1, P3(5.3, 9.78, 0.1), 88, 14, 1.4, { dy: 130 }), K(57.1, 58.5, P3(5.3, 9.78, 0.1), 22, 14, 1.1, { dy: 130 }), K(57.1, 60.1, P3(5.3, 9.78, 0.1), 20, 14, 0.9, { dy: 130 })];
const S29 = [K(60.0, 60.0, P3(3.9, 9.4, 0.25), 8, 12, 1.5, { dy: 60 }), K(60.0, 61.4, P3(3.9, 9.3, 0.35), 0, 22, 2.2, { dy: 60 }), K(60.0, 62.9, P3(4.0, 9.0, 0.3), -8, 30, 3.4, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('beat', S1, { xin: 0 }), landShot('altar', S2, { xin: 0 }), landShot('wood', S3, { xin: 0 }), landShot('bronze', S4, { xin: 0 }), landShot('horns', S5, { xin: 0 }), landShot('basin', S6, { xin: 0 }), landShot('mirrors', S7, { xin: 0 }), landShot('women', S8, { xin: 0 }), landShot('meeting', S9, { xin: 0 }), landShot('court', S10, { xin: 0 }), landShot('linen', S11, { xin: 0 }), landShot('columns', S12, { xin: 0 }), landShot('hooks', S13, { xin: 0 }), landShot('accounts', S14, { xin: 0 }), landShot('command', S15, { xin: 0 }), landShot('ithamar', S16, { xin: 0 }), landShot('bezalel', S17, { xin: 0 }), landShot('commanded', S18, { xin: 0 }), landShot('oholiab', S19, { xin: 0 }), landShot('engraver', S20, { xin: 0 }), landShot('embroiderer', S21, { xin: 0 }), landShot('gold', S22, { xin: 0 }), landShot('silver', S23, { xin: 0 }), landShot('shekel', S24, { xin: 0 }), landShot('twenty', S25, { xin: 0 }), landShot('bronzegift', S26, { xin: 0 }), landShot('altar2', S27, { xin: 0 }), landShot('pegs', S28, { xin: 0 }), landShot('finale', S29, { xin: 0 }),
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
  { l: ['THE ALTAR OF', 'BURNT OFFERINGS'], a: 0.55, b: 2.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ACACIA WOOD'], a: 3.0, b: 4.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COVERED', 'IN BRONZE'], a: 4.45, b: 5.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A HORN AT EACH', 'OF FOUR CORNERS'], a: 6.25, b: 8.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE BRONZE', 'BASIN'], a: 9.6, b: 10.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND ITS STAND'], a: 11.0, b: 11.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MADE FROM', 'MIRRORS'], a: 12.3, b: 13.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OF THE WOMEN', 'WHO SERVED'], a: 13.55, b: 14.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AT THE ENTRANCE', 'OF THE TENT'], a: 14.9, b: 16.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A COURTYARD'], a: 18.7, b: 19.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OF FINE LINEN', 'HANGINGS'], a: 19.55, b: 21.05, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ON COLUMNS'], a: 21.6, b: 22.35, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BRONZE BASES'], a: 22.4, b: 23.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SILVER HOOKS'], a: 23.75, b: 24.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE ACCOUNTS', 'OF THE TENT'], a: 25.65, b: 27.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ["AT MOSES'", 'COMMAND'], a: 27.3, b: 28.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['UNDER ITHAMAR'], a: 29.1, b: 29.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SON OF AARON', 'THE PRIEST'], a: 30.0, b: 31.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEZALEL', 'OF JUDAH'], a: 32.55, b: 34.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MADE ALL THAT', 'THE LORD COMMANDED'], a: 34.9, b: 36.85, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['MOSES'], a: 36.9, b: 37.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OHOLIAB', 'OF DAN'], a: 38.2, b: 40.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WORKED WITH HIM'], a: 40.45, b: 41.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ENGRAVER'], a: 41.35, b: 42.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['EMBROIDERER'], a: 42.2, b: 43.05, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE GOLD'], a: 44.0, b: 44.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ["THE PEOPLE'S", 'OFFERINGS'], a: 45.05, b: 46.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE SILVER', 'FROM THE CENSUS'], a: 47.25, b: 49.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A HALF-SHEKEL'], a: 49.5, b: 50.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FROM EACH MAN', 'TWENTY OR OLDER'], a: 50.7, b: 52.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE BRONZE', 'WAS GIVEN TOO'], a: 53.35, b: 55.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IT ALL WENT', 'INTO THE ALTAR'], a: 55.4, b: 56.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE PEGS'], a: 57.15, b: 57.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE BASES', 'OF THE COURT'], a: 58.05, b: 59.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE BASIN', 'FROM MIRRORS'], a: 62.55, b: 64.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OF WOMEN WHO', 'SERVED AT THE TENT'], a: 65.05, b: 67.05, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['A PERSONAL', 'THING'], a: 68.05, b: 69.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOW PART OF WHERE', 'THE PRIESTS WASHED'], a: 69.75, b: 71.4, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['YOUR TIME'], a: 73.0, b: 73.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOUR TALENT'], a: 74.05, b: 75.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOUR FAVORITE', 'THING'], a: 75.4, b: 76.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['COULD BECOME PART', 'OF SOMETHING BIGGER'], a: 76.9, b: 78.7, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['GIVE IT'], a: 79.8, b: 80.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SEE WHAT', 'GOD MAKES'], a: 80.9, b: 82.1, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 88', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 38', 0.75, 2.9], ['EXODUS 38', 3.2, 4.3], ['EXODUS 38', 4.65, 5.95], ['EXODUS 38', 6.45, 8.85], ['EXODUS 38', 9.8, 10.95], ['EXODUS 38', 11.2, 11.85], ['EXODUS 38', 12.5, 13.5], ['EXODUS 38', 13.75, 14.85], ['EXODUS 38', 15.1, 16.7], ['EXODUS 38', 18.9, 19.5], ['EXODUS 38', 19.75, 21.05], ['EXODUS 38', 21.8, 22.35], ['EXODUS 38', 22.6, 23.7], ['EXODUS 38', 23.95, 24.7], ['EXODUS 38', 25.85, 27.2], ['EXODUS 38', 27.5, 28.55], ['EXODUS 38', 29.3, 29.85], ['EXODUS 38', 30.2, 31.65], ['EXODUS 38', 32.75, 34.6], ['EXODUS 38', 35.1, 36.85], ['EXODUS 38', 37.1, 37.75], ['EXODUS 38', 38.4, 40.1], ['EXODUS 38', 40.65, 41.3], ['EXODUS 38', 41.55, 42.15], ['EXODUS 38', 42.4, 43.05], ['EXODUS 38', 44.2, 44.95], ['EXODUS 38', 45.25, 46.3], ['EXODUS 38', 47.45, 49.1], ['EXODUS 38', 49.7, 50.4], ['EXODUS 38', 50.9, 52.3], ['EXODUS 38', 53.55, 55.0], ['EXODUS 38', 55.6, 56.95], ['EXODUS 38', 57.35, 57.95], ['EXODUS 38', 58.25, 59.4]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 38', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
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


