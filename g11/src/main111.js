// The Living Word Films, Episode 111 - Leviticus 21. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world111.js';
import { makeReflect, RT } from './reflect111.js';
import { makeEnding, endingReady, drawEnding } from './end111.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs111.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 7.5, b1 18.8, b2 25.4, c1 34.5, c2 41.4, d1 47.2, d2 53.6, h1 62.0, h2 68.0, h3 74.0, h4 80.0, i 85.2
// phases of the world: 0-7.2 the LORD tells Moses to speak to the priests, the sons of Aaron, and tell them what they must keep (21:1) | 7.2-18.6 a priest must not make himself unclean for the dead, except for his closest family: mother, father, son, daughter, brother and unmarried sister (21:1-3) | 18.6-25.0 they must not shave their heads, trim the edges of their beards or cut their bodies (21:5) | 25.0-33.9 they shall be holy to their God and not profane his name; they bring the LORD's offerings, the food of their God (21:6) | 33.9-41.0 the high priest, anointed with oil and consecrated, has stricter rules still (21:10) | 41.0-46.8 he must not go near any dead body, not even for his father or his mother (21:11) | 46.8-53.4 he must not leave the sanctuary, because the oil of his God's anointing is on him (21:12) | 53.4-62.9 I am the LORD who makes them holy; Moses told this to Aaron, his sons and all Israel (21:15, 21:24)
const S1 = [K(0.0, 0.0, P3(3.9, 10.0, 0.5), -10, 18, 3.6, { dy: 90 }), K(0.0, 2.1, P3(3.8, 10.0, 0.5), -6, 14, 2.9, { dy: 90 })];
const S2 = [K(2.0, 2.0, P3(3.0, 10.8, 0.33), 20, 9, 1.6, { dy: 80 }), K(2.0, 3.5, P3(3.0, 10.8, 0.33), 24, 9, 1.4, { dy: 80 })];
const S3 = [K(3.4, 3.4, P3(3.75, 10.75, 0.35), 8, 8, 1.55, { dy: 90 }), K(3.4, 5.1, P3(3.75, 10.75, 0.35), 12, 8, 1.3, { dy: 90 })];
const S4 = [K(5.0, 5.0, P3(3.75, 10.75, 0.38), -28, 9, 1.5, { dy: 80 }), K(5.0, 7.3, P3(3.7, 10.75, 0.38), -24, 9, 1.25, { dy: 80 })];
const S5 = [K(7.2, 7.2, P3(3.75, 10.7, 0.4), -12, 7, 1.05, { dy: 90 }), K(7.2, 9.7, P3(3.75, 10.7, 0.4), -8, 7, 0.85, { dy: 90 })];
const S6 = [K(9.6, 9.6, P3(3.75, 10.7, 0.45), 22, 5, 0.75, { dy: 100 }), K(9.6, 11.1, P3(3.75, 10.7, 0.45), 18, 5, 0.62, { dy: 100 })];
const S7 = [K(11.0, 11.0, P3(4.0, 11.3, 0.35), -55, 12, 1.8, { dy: 70 }), K(11.0, 13.2, P3(4.55, 11.4, 0.35), -48, 12, 1.6, { dy: 70 })];
const S8 = [K(13.1, 13.1, P3(5.3, 11.0, 0.22), -20, 26, 1.45, { dy: -30 }), K(13.1, 15.7, P3(5.3, 11.0, 0.22), -14, 26, 1.25, { dy: -30 })];
const S9 = [K(15.6, 15.6, P3(5.3, 11.0, 0.22), 20, 26, 1.4, { dy: -30 }), K(15.6, 18.7, P3(5.3, 11.0, 0.22), 14, 26, 1.2, { dy: -30 })];
const S10 = [K(18.6, 18.6, P3(3.75, 10.75, 0.38), 14, 3, 0.46, { dy: 100 }), K(18.6, 22.8, P3(3.75, 10.75, 0.38), 10, 3, 0.38, { dy: 100 })];
const S11 = [K(22.7, 22.7, P3(3.75, 10.75, 0.3), -18, 8, 1.05, { dy: 80 }), K(22.7, 25.1, P3(3.75, 10.75, 0.3), -14, 8, 0.9, { dy: 80 })];
const S12 = [K(25.0, 25.0, P3(4.3, 9.7, 0.35), -35, 12, 1.0, { dy: 80 }), K(25.0, 27.3, P3(4.3, 9.7, 0.35), -31, 12, 0.85, { dy: 80 })];
const S13 = [K(27.2, 27.2, P3(3.8, 9.6, 0.5), -14, 12, 2.3, { dy: 120 }), K(27.2, 29.3, P3(3.8, 9.6, 0.5), -8, 12, 1.9, { dy: 120 })];
const S14 = [K(29.2, 29.2, P3(5.7, 12.0, 0.35), -35, 12, 1.5, { dy: 80 }), K(29.2, 31.9, P3(4.5, 11.0, 0.35), -35, 12, 1.3, { dy: 80 })];
const S15 = [K(31.7, 31.7, P3(4.1, 10.3, 0.3), -25, 18, 0.95, { dy: 80 }), K(31.7, 34.0, P3(4.1, 10.3, 0.3), -20, 18, 0.78, { dy: 80 })];
const S16 = [K(33.9, 33.9, P3(4.0, 9.4, 0.45), -6, 10, 1.5, { dy: 110 }), K(33.9, 36.0, P3(4.0, 9.4, 0.45), -2, 10, 1.2, { dy: 110 })];
const S17 = [K(35.9, 35.9, P3(4.0, 9.32, 0.42), -35, 4, 0.55, { dy: 100 }), K(35.9, 39.1, P3(4.0, 9.32, 0.42), -31, 4, 0.48, { dy: 100 })];
const S18 = [K(39.0, 39.0, P3(4.0, 9.32, 0.42), -20, 6, 0.95, { dy: 100 }), K(39.0, 41.1, P3(4.0, 9.32, 0.42), -16, 6, 0.85, { dy: 100 })];
const S19 = [K(41.0, 41.0, P3(4.0, 9.32, 0.42), -38, 5, 0.72, { dy: 100 }), K(41.0, 44.0, P3(4.0, 9.32, 0.42), -34, 5, 0.62, { dy: 100 })];
const S20 = [K(43.9, 43.9, P3(4.0, 9.32, 0.42), -28, 3, 0.52, { dy: 100 }), K(43.9, 46.9, P3(4.0, 9.32, 0.42), -24, 3, 0.46, { dy: 100 })];
const S21 = [K(46.8, 46.8, P3(4.0, 9.9, 0.4), -18, 10, 2.2, { dy: 80 }), K(46.8, 49.5, P3(4.0, 9.9, 0.4), -14, 10, 1.9, { dy: 80 })];
const S22 = [K(49.4, 49.4, P3(4.0, 9.32, 0.42), -34, 6, 0.58, { dy: 100 }), K(49.4, 51.9, P3(4.0, 9.32, 0.42), -30, 6, 0.5, { dy: 100 })];
const S23 = [K(51.8, 51.8, P3(4.0, 9.32, 0.4), -18, 8, 1.2, { dy: 100 }), K(51.8, 53.5, P3(4.0, 9.32, 0.4), -14, 8, 1.0, { dy: 100 })];
const S24 = [K(53.4, 53.4, P3(3.9, 9.3, 0.5), -14, 10, 2.2, { dy: 120 }), K(53.4, 56.0, P3(3.9, 9.3, 0.5), -8, 12, 1.8, { dy: 120 })];
const S25 = [K(55.9, 55.9, P3(2.55, 10.8, 0.4), 22, 8, 1.4, { dy: 80 }), K(55.9, 57.4, P3(2.55, 10.8, 0.4), 18, 8, 1.15, { dy: 80 })];
const S26 = [K(57.3, 57.3, P3(3.8, 10.4, 0.45), -8, 8, 2.3, { dy: 80 }), K(57.3, 59.0, P3(3.8, 10.4, 0.45), -4, 8, 2.0, { dy: 80 })];
const S27 = [K(58.9, 58.9, P3(4.0, 12.0, 0.5), -22, 22, 2.6, { dy: 70 }), K(58.9, 60.5, P3(4.0, 11.9, 0.5), -16, 24, 2.3, { dy: 70 })];
const S28 = [K(60.4, 60.4, P3(4.0, 10.3, 0.4), -30, 24, 4.2, { dy: 80 }), K(60.4, 62.9, P3(4.0, 10.3, 0.4), -24, 30, 4.8, { dy: 80 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('camp', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('sons', S3, { xin: 0 }), landShot('keep', S4, { xin: 0 }), landShot('priest', S5, { xin: 0 }), landShot('dead', S6, { xin: 0 }), landShot('walk', S7, { xin: 0 }), landShot('family', S8, { xin: 0 }), landShot('siblings', S9, { xin: 0 }), landShot('hair', S10, { xin: 0 }), landShot('hands', S11, { xin: 0 }), landShot('holy', S12, { xin: 0 }), landShot('name', S13, { xin: 0 }), landShot('bring', S14, { xin: 0 }), landShot('food', S15, { xin: 0 }), landShot('high', S16, { xin: 0 }), landShot('anointed', S17, { xin: 0 }), landShot('stricter', S18, { xin: 0 }), landShot('near', S19, { xin: 0 }), landShot('parents', S20, { xin: 0 }), landShot('leave', S21, { xin: 0 }), landShot('oil', S22, { xin: 0 }), landShot('onhim', S23, { xin: 0 }), landShot('amholy', S24, { xin: 0 }), landShot('told', S25, { xin: 0 }), landShot('sons2', S26, { xin: 0 }), landShot('israel', S27, { xin: 0 }), landShot('end', S28, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.5, b: 1.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SPEAK TO', 'THE PRIESTS'], a: 2.1, b: 3.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE SONS', 'OF AARON'], a: 3.55, b: 4.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TELL THEM WHAT', 'THEY MUST KEEP'], a: 4.85, b: 6.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A PRIEST MUST', 'NOT MAKE HIMSELF', 'UNCLEAN'], a: 7.6, b: 9.95, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['FOR THE DEAD'], a: 10.0, b: 10.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['EXCEPT FOR HIS', 'CLOSEST FAMILY'], a: 10.9, b: 13.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MOTHER', 'FATHER'], a: 13.2, b: 14.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SON', 'DAUGHTER'], a: 14.45, b: 15.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BROTHER OR', 'UNMARRIED SISTER'], a: 15.7, b: 17.95, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['THEY MUST NOT', 'SHAVE THEIR', 'HEADS'], a: 18.85, b: 20.8, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['TRIM THE EDGES', 'OF THEIR BEARDS'], a: 20.9, b: 22.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['OR CUT', 'THEIR BODIES'], a: 22.85, b: 24.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THEY SHALL BE', 'HOLY TO', 'THEIR GOD'], a: 25.45, b: 27.15, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['AND MUST NOT', 'PROFANE', 'HIS NAME'], a: 27.25, b: 29.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THEY BRING', "THE LORD'S", 'OFFERINGS'], a: 29.6, b: 31.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE FOOD OF', 'THEIR GOD'], a: 31.95, b: 33.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE HIGH PRIEST'], a: 34.55, b: 35.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ANOINTED', 'WITH OIL AND', 'CONSECRATED'], a: 36.3, b: 38.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['STRICTER RULES', 'STILL'], a: 39.05, b: 40.6, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE MUST NOT', 'GO NEAR ANY', 'DEAD BODY'], a: 41.45, b: 43.85, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['NOT EVEN FOR', 'HIS FATHER', 'OR HIS MOTHER'], a: 44.1, b: 46.5, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['HE MUST NOT', 'LEAVE THE', 'SANCTUARY'], a: 47.25, b: 49.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE OIL OF', "HIS GOD'S", 'ANOINTING'], a: 49.5, b: 51.75, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['IS ON HIM'], a: 51.9, b: 53.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I AM THE LORD', 'WHO MAKES', 'THEM HOLY'], a: 53.65, b: 55.75, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['MOSES TOLD', 'THIS TO AARON'], a: 56.05, b: 57.85, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['HIS SONS', 'AND ALL ISRAEL'], a: 58.0, b: 60.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THOSE WHO', 'SERVED AT', "GOD'S ALTAR"], a: 62.1, b: 64.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['WERE HELD TO', 'A HIGHER', 'STANDARD'], a: 64.5, b: 66.4, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['NEVER', 'FOR SHOW'], a: 68.05, b: 69.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEY CARRIED', "THE PEOPLE'S", 'GIFTS TO GOD'], a: 69.85, b: 72.15, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['MAYBE YOU', 'SERVE OTHERS'], a: 74.05, b: 75.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PARENT,', 'A TEACHER,', 'A VOLUNTEER'], a: 75.65, b: 78.5, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['SERVE', 'WITH CARE'], a: 80.05, b: 81.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD HIMSELF', 'MAKES YOU HOLY', 'FOR IT'], a: 81.55, b: 83.9, y: 270, size: 80, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 111', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 21', 0.7, 1.95], ['LEVITICUS 21', 2.3, 3.4], ['LEVITICUS 21', 3.75, 4.75], ['LEVITICUS 21', 5.05, 6.7], ['LEVITICUS 21', 7.8, 9.95], ['LEVITICUS 21', 10.2, 10.8], ['LEVITICUS 21', 11.1, 13.0], ['LEVITICUS 21', 13.4, 14.4], ['LEVITICUS 21', 14.65, 15.65], ['LEVITICUS 21', 15.9, 17.95], ['LEVITICUS 21', 19.05, 20.8], ['LEVITICUS 21', 21.1, 22.7], ['LEVITICUS 21', 23.05, 24.4], ['LEVITICUS 21', 25.65, 27.15], ['LEVITICUS 21', 27.45, 29.3], ['LEVITICUS 21', 29.8, 31.7], ['LEVITICUS 21', 32.15, 33.6], ['LEVITICUS 21', 34.75, 35.8], ['LEVITICUS 21', 36.5, 38.7], ['LEVITICUS 21', 39.25, 40.6], ['LEVITICUS 21', 41.65, 43.85], ['LEVITICUS 21', 44.3, 46.5], ['LEVITICUS 21', 47.45, 49.3], ['LEVITICUS 21', 49.7, 51.75], ['LEVITICUS 21', 52.1, 53.3], ['LEVITICUS 21', 53.85, 55.75], ['LEVITICUS 21', 56.25, 57.85], ['LEVITICUS 21', 58.2, 60.3]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 21', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


