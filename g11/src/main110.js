// The Living Word Films, Episode 110 - Leviticus 20. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world110.js';
import { makeReflect, RT } from './reflect110.js';
import { makeEnding, endingReady, drawEnding } from './end110.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs110.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 9.14, b1 15.67, b2 21.0, c1 32.0, c2 41.05, d1 47.1, d2 52.25, h1 62.0, h2 69.0, h3 75.5, h4 80.5, i 85.2
// phases of the world: 0-7.9 the LORD tells Moses that no one is to give his children to Molech and that the community must not look away (20:1-5) | 7.9-19.9 he will turn against him and cut him off from his people, and against those who consult mediums and spirits (20:3-6) | 19.9-31.7 consecrate yourselves and be holy; keep my statutes and follow them; I am the LORD who makes you holy (20:7-8) | 31.7-40.7 the laws on family and sexual wrongs are repeated, each with its penalty (20:9-21) | 40.7-46.2 do not follow the customs of the nations that I am driving out (20:22-23) | 46.2-52.0 you shall possess their land, a land flowing with milk and honey (20:24) | 52.0-62.9 you shall be holy to me, for I am holy; I have set you apart from the other peoples to be my own (20:26)
const S1 = [K(0.0, 0.0, P3(3.9, 10.0, 0.5), -48, 18, 3.4, { dy: 90 }), K(0.0, 2.5, P3(3.7, 9.9, 0.5), -44, 16, 2.7, { dy: 90 })];
const S2 = [K(2.4, 2.4, P3(5.2, 11.1, 0.25), -30, 22, 1.85, { dy: 40 }), K(2.4, 4.5, P3(5.2, 11.1, 0.25), -24, 22, 1.55, { dy: 40 })];
const S3 = [K(4.4, 4.4, P3(7.0, 9.7, 0.35), 62, 8, 0.95, { dy: 60 }), K(4.4, 5.75, P3(7.0, 9.7, 0.35), 68, 8, 0.8, { dy: 60 })];
const S4 = [K(5.65, 5.65, P3(3.3, 11.5, 0.4), 80, 12, 3.0, { dy: 70 }), K(5.65, 8.0, P3(3.3, 11.5, 0.4), 72, 12, 2.5, { dy: 70 })];
const S5 = [K(7.9, 7.9, P3(3.25, 9.9, 0.35), -22, 9, 1.5, { dy: 100 }), K(7.9, 10.5, P3(3.25, 9.9, 0.35), -16, 9, 1.25, { dy: 100 })];
const S6 = [K(10.4, 10.4, P3(3.8, 9.0, 0.5), -14, 12, 2.3, { dy: 120 }), K(10.4, 12.7, P3(3.8, 9.0, 0.5), -8, 12, 2.0, { dy: 120 })];
const S7 = [K(12.6, 12.6, P3(8.2, 10.9, 0.5), 78, 22, 1.55, { dy: 150 }), K(12.6, 15.3, P3(8.6, 10.8, 0.5), 84, 22, 1.8, { dy: 150 })];
const S8 = [K(15.2, 15.2, P3(4.7, 12.5, 0.3), -50, 14, 1.9, { dy: 60 }), K(15.2, 18.0, P3(6.2, 11.0, 0.3), -44, 14, 1.7, { dy: 60 })];
const S9 = [K(17.9, 17.9, P3(6.5, 10.1, 0.4), 52, 12, 1.6, { dy: 60 }), K(17.9, 20.0, P3(6.5, 10.1, 0.4), 58, 12, 1.4, { dy: 60 })];
const S10 = [K(19.9, 19.9, P3(3.3, 10.8, 0.4), 0, 17, 2.6, { dy: 110 }), K(19.9, 23.0, P3(3.3, 10.6, 0.4), 8, 17, 2.3, { dy: 110 })];
const S11 = [K(22.9, 22.9, P3(3.7, 9.3, 0.5), -30, 12, 2.1, { dy: 120 }), K(22.9, 25.7, P3(3.7, 9.3, 0.5), -26, 12, 1.8, { dy: 120 })];
const S12 = [K(25.6, 25.6, P3(-2.0, 12.3, 0.3), 62, 12, 2.2, { dy: 60 }), K(25.6, 28.6, P3(-0.4, 12.3, 0.3), 56, 12, 2.0, { dy: 60 })];
const S13 = [K(28.5, 28.5, P3(3.6, 10.3, 0.5), 8, 18, 3.2, { dy: 100 }), K(28.5, 31.8, P3(3.7, 10.0, 0.6), 14, 20, 2.6, { dy: 100 })];
const S14 = [K(31.7, 31.7, P3(3.2, 11.6, 0.4), -70, 12, 2.6, { dy: 80 }), K(31.7, 34.1, P3(3.2, 11.6, 0.4), -66, 12, 2.3, { dy: 80 })];
const S15 = [K(34.0, 34.0, P3(3.25, 9.9, 0.4), 24, 15, 1.6, { dy: 100 }), K(34.0, 36.5, P3(3.25, 9.9, 0.4), 18, 15, 1.35, { dy: 100 })];
const S16 = [K(36.4, 36.4, P3(3.45, 11.8, 0.38), 75, 6, 1.15, { dy: 50 }), K(36.4, 38.7, P3(3.45, 11.8, 0.38), 70, 6, 0.95, { dy: 50 })];
const S17 = [K(38.6, 38.6, P3(3.8, 10.3, 0.5), -30, 14, 3.0, { dy: 100 }), K(38.6, 40.8, P3(3.8, 10.5, 0.5), -22, 21, 3.8, { dy: 100 })];
const S18 = [K(40.7, 40.7, P3(-2.5, 12.0, 0.4), 26, 10, 2.2, { dy: 40 }), K(40.7, 43.7, P3(-2.5, 12.0, 0.4), 28, 10, 2.2, { dy: 40 })];
const S19 = [K(43.6, 43.6, P3(-1.6, 12.3, 0.3), 68, 10, 2.3, { dy: 60 }), K(43.6, 46.3, P3(0.9, 12.35, 0.3), 62, 10, 2.1, { dy: 60 })];
const S20 = [K(46.2, 46.2, P3(0.9, 12.5, 0.4), 30, 9, 1.9, { dy: 50 }), K(46.2, 48.9, P3(1.1, 12.5, 0.4), 24, 8, 1.6, { dy: 50 })];
const S21 = [K(48.8, 48.8, P3(-6.0, 7.8, 0.3), 10, 24, 5.0, { dy: 40 }), K(48.8, 50.7, P3(-6.0, 7.8, 0.3), 4, 18, 4.2, { dy: 40 })];
const S22 = [K(50.6, 50.6, P3(1.45, 12.75, 0.1), 0, 36, 0.7, { dy: 0 }), K(50.6, 52.1, P3(1.45, 12.75, 0.1), 0, 36, 0.55, { dy: 0 })];
const S23 = [K(52.0, 52.0, P3(3.5, 10.8, 0.4), -20, 14, 2.8, { dy: 100 }), K(52.0, 54.0, P3(3.5, 10.7, 0.4), -12, 14, 2.4, { dy: 100 })];
const S24 = [K(53.9, 53.9, P3(3.9, 9.3, 0.5), -14, 10, 2.2, { dy: 120 }), K(53.9, 56.5, P3(3.9, 9.3, 0.5), -8, 12, 1.8, { dy: 120 })];
const S25 = [K(56.4, 56.4, P3(4.0, 10.0, 0.3), -30, 26, 4.0, { dy: 90 }), K(56.4, 58.8, P3(4.0, 10.0, 0.3), -22, 32, 5.0, { dy: 90 })];
const S26 = [K(58.8, 58.8, P3(5.3, 11.1, 0.3), -25, 16, 1.9, { dy: 50 }), K(58.8, 61.0, P3(5.3, 11.1, 0.3), -20, 16, 1.6, { dy: 50 })];
const S27 = [K(60.9, 60.9, P3(5.3, 11.0, 0.4), -38, 16, 2.4, { dy: 60 }), K(60.9, 62.9, P3(5.2, 10.8, 0.6), -42, 20, 3.8, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('camp', S1, { xin: 0 }), landShot('family', S2, { xin: 0 }), landShot('idol', S3, { xin: 0 }), landShot('look', S4, { xin: 0 }), landShot('moses', S5, { xin: 0 }), landShot('turn', S6, { xin: 0 }), landShot('cutoff', S7, { xin: 0 }), landShot('walk', S8, { xin: 0 }), landShot('medium', S9, { xin: 0 }), landShot('speak', S10, { xin: 0 }), landShot('lordholy', S11, { xin: 0 }), landShot('statutes', S12, { xin: 0 }), landShot('makes', S13, { xin: 0 }), landShot('listen', S14, { xin: 0 }), landShot('moses2', S15, { xin: 0 }), landShot('elder', S16, { xin: 0 }), landShot('dusk', S17, { xin: 0 }), landShot('nations', S18, { xin: 0 }), landShot('turnaway', S19, { xin: 0 }), landShot('point', S20, { xin: 0 }), landShot('land', S21, { xin: 0 }), landShot('milk', S22, { xin: 0 }), landShot('holyme', S23, { xin: 0 }), landShot('amholy', S24, { xin: 0 }), landShot('apart', S25, { xin: 0 }), landShot('own', S26, { xin: 0 }), landShot('end', S27, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.5, b: 1.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NO ONE MAY GIVE', 'HIS CHILDREN'], a: 2.55, b: 4.45, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['TO MOLECH'], a: 4.55, b: 5.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE COMMUNITY', 'MUST NOT', 'LOOK AWAY'], a: 5.75, b: 7.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE LORD WILL', 'TURN AGAINST', 'THOSE WHO DO IT'], a: 9.2, b: 12.6, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['CUT OFF', 'FROM HIS PEOPLE'], a: 12.85, b: 14.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE WOULD TURN', 'AGAINST'], a: 15.75, b: 17.4, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['ANYONE WHO', 'CONSULTS MEDIUMS', 'AND SPIRITS'], a: 17.5, b: 19.55, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['CONSECRATE', 'YOURSELVES'], a: 21.05, b: 22.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BE HOLY'], a: 22.6, b: 23.55, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['I AM THE LORD', 'YOUR GOD'], a: 23.9, b: 25.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['KEEP MY', 'STATUTES'], a: 26.0, b: 27.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND FOLLOW', 'THEM'], a: 27.4, b: 28.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['I AM THE LORD', 'WHO MAKES', 'YOU HOLY'], a: 28.7, b: 30.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE CHAPTER', 'REPEATS', 'EARLIER LAWS'], a: 32.1, b: 34.35, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['ON FAMILY AND', 'SEXUAL WRONGS'], a: 34.45, b: 36.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['EACH CARRIES', 'A PENALTY'], a: 36.8, b: 38.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SOME OF THEM', 'DEATH'], a: 38.8, b: 40.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['DO NOT FOLLOW', 'THE CUSTOMS'], a: 41.1, b: 42.85, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['OF THE NATIONS'], a: 42.9, b: 44.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['I AM DRIVING', 'OUT BEFORE YOU'], a: 44.1, b: 45.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['YOU SHALL', 'POSSESS', 'THEIR LAND'], a: 47.15, b: 48.8, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['A LAND', 'FLOWING WITH', 'MILK AND HONEY'], a: 48.9, b: 50.9, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['YOU SHALL BE', 'HOLY TO ME'], a: 52.3, b: 53.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOR I, THE LORD,', 'AM HOLY'], a: 53.8, b: 56.0, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['I HAVE SET', 'YOU APART'], a: 56.6, b: 58.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO BE', 'MY OWN'], a: 58.85, b: 60.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SET APART', 'CAN SOUND COLD'], a: 62.1, b: 64.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HERE IT MEANS', 'BELONGING'], a: 64.4, b: 65.8, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['YOU ARE', 'MY OWN'], a: 65.95, b: 68.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD DOES NOT', 'CHOOSE PEOPLE'], a: 69.05, b: 70.9, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['TO LOOK DOWN', 'ON OTHERS'], a: 70.95, b: 72.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BUT TO BELONG', 'TO HIM'], a: 72.65, b: 74.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['MAYBE YOU FEEL', 'OUT OF PLACE'], a: 75.55, b: 77.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['BECAUSE OF', 'YOUR FAITH'], a: 77.55, b: 79.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU ARE', 'NOT ALONE'], a: 80.55, b: 81.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU BELONG', 'TO HIM'], a: 81.95, b: 83.8, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 110', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 20', 0.7, 1.9], ['LEVITICUS 20', 2.75, 4.45], ['LEVITICUS 20', 4.75, 5.55], ['LEVITICUS 20', 5.95, 7.7], ['LEVITICUS 20', 9.4, 12.6], ['LEVITICUS 20', 13.05, 14.3], ['LEVITICUS 20', 15.95, 17.4], ['LEVITICUS 20', 17.7, 19.55], ['LEVITICUS 20', 21.25, 22.45], ['LEVITICUS 20', 22.8, 23.55], ['LEVITICUS 20', 24.1, 25.1], ['LEVITICUS 20', 26.2, 27.3], ['LEVITICUS 20', 27.6, 28.5], ['LEVITICUS 20', 28.9, 30.7], ['LEVITICUS 20', 32.3, 34.35], ['LEVITICUS 20', 34.65, 36.5], ['LEVITICUS 20', 37.0, 38.6], ['LEVITICUS 20', 39.0, 40.3], ['LEVITICUS 20', 41.3, 42.85], ['LEVITICUS 20', 43.1, 44.0], ['LEVITICUS 20', 44.3, 45.8], ['LEVITICUS 20', 47.35, 48.8], ['LEVITICUS 20', 49.1, 50.9], ['LEVITICUS 20', 52.5, 53.7], ['LEVITICUS 20', 54.0, 56.0], ['LEVITICUS 20', 56.8, 58.2], ['LEVITICUS 20', 59.05, 60.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 20', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


