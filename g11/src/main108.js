// The Living Word Films, Episode 108 - Leviticus 18. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world108.js';
import { makeReflect, RT } from './reflect108.js';
import { makeEnding, endingReady, drawEnding } from './end108.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs108.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 10.4, b1 17.0, b2 27.5, c1 32.85, c2 39.8, d1 47.2, d2 54.15, h1 62.0, h2 69.4, h3 74.3, h4 80.0, i 85.4
// phases of the world: 0-9.4 the LORD tells Moses: I am your God; do not live as they do in Egypt, where you lived, or in Canaan, where I am taking you (18:1-3) | 9.4-16.9 keep my laws and my statutes; the person who keeps them will find life through them (18:4-5) | 16.9-27.3 the LORD protects the family: no one is to have sexual relations with a close relative, a mother, a sister, a granddaughter, an aunt (18:6-18) | 27.3-32.7 nor is anyone to take a neighbor's wife; adultery is forbidden (18:20) | 32.7-38.8 do not give your children to Molech; that would profane the name of your God (18:21) | 38.8-46.9 the chapter names other sexual wrongs too, and says such practices defile a person and the land (18:22-25) | 46.9-54.1 the nations before you defiled themselves and the land cast out its inhabitants (18:24-28) | 54.1-62.9 keep my laws, so the land will not cast you out as it cast out the nations before you (18:26-28)
const S1 = [K(0.0, 0.0, P3(4.0, 9.9, 0.5), 0, 24, 3.4, { dy: 100 }), K(0.0, 1.85, P3(4.0, 9.6, 0.6), 0, 20, 2.6, { dy: 100 })];
const S2 = [K(1.75, 1.75, P3(3.3, 9.9, 0.35), -55, 8, 1.5, { dy: 110 }), K(1.75, 3.65, P3(3.3, 9.9, 0.35), -48, 8, 1.25, { dy: 110 })];
const S3 = [K(3.55, 3.55, P3(3.3, 10.8, 0.4), 0, 17, 2.6, { dy: 110 }), K(3.55, 5.3, P3(3.3, 10.6, 0.4), 8, 17, 2.3, { dy: 110 })];
const S4 = [K(5.2, 5.2, P3(-4.4, 4.2, 0.4), 8, 10, 4.6, { dy: 110 }), K(5.2, 7.0, P3(-4.4, 4.2, 0.4), 12, 10, 3.9, { dy: 110 })];
const S5 = [K(6.9, 6.9, P3(-8.2, -0.2, 0.5), 60, 16, 3.8, { dy: 20 }), K(6.9, 9.5, P3(-8.2, -0.2, 0.5), 66, 16, 3.2, { dy: 20 })];
const S6 = [K(9.4, 9.4, P3(3.1, 11.3, 0.4), 80, 8, 1.9, { dy: 140 }), K(9.4, 11.55, P3(3.1, 11.3, 0.4), 72, 8, 1.5, { dy: 140 })];
const S7 = [K(11.45, 11.45, P3(3.6, 9.2, 0.5), -35, 12, 2.3, { dy: 120 }), K(11.45, 13.15, P3(3.6, 9.2, 0.5), -28, 12, 1.9, { dy: 120 })];
const S8 = [K(13.05, 13.05, P3(4.9, 12.0, 0.35), -75, 9, 1.5, { dy: 140 }), K(13.05, 14.6, P3(5.25, 11.7, 0.35), -70, 9, 1.4, { dy: 140 })];
const S9 = [K(14.5, 14.5, P3(5.3, 11.1, 0.3), 0, 26, 1.9, { dy: -70 }), K(14.5, 17.0, P3(5.3, 11.1, 0.3), 0, 24, 1.6, { dy: -70 })];
const S10 = [K(16.9, 16.9, P3(5.3, 11.0, 0.3), -12, 26, 1.7, { dy: -50 }), K(16.9, 19.3, P3(5.3, 11.0, 0.3), -8, 22, 1.4, { dy: -50 })];
const S11 = [K(19.2, 19.2, P3(5.12, 10.95, 0.4), 14, 28, 1.0, { dy: 20 }), K(19.2, 20.4, P3(5.12, 10.95, 0.4), 10, 28, 0.9, { dy: 20 })];
const S12 = [K(20.3, 20.3, P3(5.3, 11.1, 0.3), 24, 30, 2.0, { dy: -50 }), K(20.3, 23.1, P3(5.3, 11.1, 0.3), -14, 28, 2.2, { dy: -50 })];
const S13 = [K(23.0, 23.0, P3(5.7, 11.37, 0.2), -20, 30, 0.9, { dy: 20 }), K(23.0, 24.0, P3(5.7, 11.37, 0.2), -14, 30, 0.8, { dy: 20 })];
const S14 = [K(23.9, 23.9, P3(4.88, 11.53, 0.2), 30, 34, 0.85, { dy: 30 }), K(23.9, 24.95, P3(4.88, 11.53, 0.2), 24, 34, 0.75, { dy: 30 })];
const S15 = [K(24.85, 24.85, P3(4.75, 11.2, 0.3), 40, 32, 1.0, { dy: 20 }), K(24.85, 25.9, P3(4.75, 11.2, 0.3), 34, 32, 0.85, { dy: 20 })];
const S16 = [K(25.8, 25.8, P3(5.95, 10.88, 0.3), -35, 30, 0.85, { dy: 20 }), K(25.8, 27.4, P3(5.95, 10.88, 0.3), -28, 30, 0.75, { dy: 20 })];
const S17 = [K(27.3, 27.3, P3(3.4, 11.4, 0.5), 58, 28, 3.6, { dy: 40 }), K(27.3, 29.85, P3(3.4, 11.4, 0.5), 52, 28, 3.2, { dy: 40 })];
const S18 = [K(29.75, 29.75, P3(1.55, 12.2, 0.4), -25, 22, 1.0, { dy: 100 }), K(29.75, 32.8, P3(1.55, 12.2, 0.4), -18, 22, 0.85, { dy: 100 })];
const S19 = [K(32.7, 32.7, P3(5.1, 11.2, 0.35), -25, 28, 1.3, { dy: 20 }), K(32.7, 34.3, P3(5.1, 11.2, 0.35), -18, 28, 1.15, { dy: 20 })];
const S20 = [K(34.2, 34.2, P3(4.9, 11.4, 0.3), 28, 28, 0.8, { dy: 20 }), K(34.2, 35.4, P3(4.9, 11.4, 0.3), 22, 28, 0.7, { dy: 20 })];
const S21 = [K(35.3, 35.3, P3(5.3, 10.9, 0.3), -10, 24, 1.2, { dy: -40 }), K(35.3, 36.55, P3(5.3, 10.9, 0.3), 0, 24, 0.9, { dy: -40 })];
const S22 = [K(36.45, 36.45, P3(5.3, 11.17, 0.12), 0, 36, 0.65, { dy: 60 }), K(36.45, 38.9, P3(5.3, 11.17, 0.12), 0, 36, 0.4, { dy: 60 })];
const S23 = [K(38.8, 38.8, P3(3.3, 9.9, 0.4), -50, 10, 1.9, { dy: 130 }), K(38.8, 40.9, P3(3.3, 9.9, 0.4), -44, 10, 1.55, { dy: 130 })];
const S24 = [K(40.8, 40.8, P3(4.0, 9.8, 0.8), 20, 26, 3.6, { dy: 100 }), K(40.8, 42.85, P3(4.0, 9.8, 0.8), 14, 26, 4.0, { dy: 100 })];
const S25 = [K(42.75, 42.75, P3(4.0, 11.0, 0.4), -60, 12, 3.5, { dy: 110 }), K(42.75, 44.8, P3(4.0, 11.0, 0.4), -52, 12, 3.2, { dy: 110 })];
const S26 = [K(44.7, 44.7, P3(-1.5, 9.5, 0.4), 80, 8, 4.5, { dy: 100 }), K(44.7, 47.0, P3(-1.5, 9.5, 0.4), 74, 8, 3.9, { dy: 100 })];
const S27 = [K(46.9, 46.9, P3(-8.2, -0.2, 0.5), 20, 16, 3.8, { dy: 60 }), K(46.9, 49.0, P3(-8.2, -0.2, 0.5), 26, 16, 3.2, { dy: 60 })];
const S28 = [K(48.9, 48.9, P3(-10.6, -0.2, 0.5), -60, 10, 2.0, { dy: 60 }), K(48.9, 50.7, P3(-10.6, -0.2, 0.5), -56, 10, 1.7, { dy: 60 })];
const S29 = [K(50.6, 50.6, P3(-10.6, -0.2, 0.5), -85, 10, 1.7, { dy: 60 }), K(50.6, 52.35, P3(-10.6, -0.2, 0.5), -82, 10, 1.45, { dy: 60 })];
const S30 = [K(52.25, 52.25, P3(-8.2, -0.2, 0.5), 0, 16, 3.8, { dy: 60 }), K(52.25, 54.2, P3(-8.2, -0.2, 0.5), -6, 16, 4.3, { dy: 60 })];
const S31 = [K(54.1, 54.1, P3(5.3, 10.9, 0.5), 8, 26, 1.5, { dy: -20 }), K(54.1, 55.8, P3(5.3, 10.95, 0.55), 6, 26, 1.3, { dy: -20 })];
const S32 = [K(55.7, 55.7, P3(5.3, 11.95, 0.5), -55, 8, 1.2, { dy: 140 }), K(55.7, 57.8, P3(5.3, 11.95, 0.5), -48, 8, 1.1, { dy: 140 })];
const S33 = [K(57.7, 57.7, P3(5.3, 11.95, 0.55), 76, 6, 1.6, { dy: 130 }), K(57.7, 59.9, P3(5.3, 11.95, 0.55), 70, 6, 1.4, { dy: 130 })];
const S34 = [K(59.8, 59.8, P3(5.3, 11.2, 0.6), -22, 26, 3.0, { dy: 110 }), K(59.8, 62.9, P3(4.6, 10.6, 0.8), -16, 30, 4.2, { dy: 110 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('camp', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('live', S3, { xin: 0 }), landShot('egypt', S4, { xin: 0 }), landShot('canaan', S5, { xin: 0 }), landShot('keep', S6, { xin: 0 }), landShot('statutes', S7, { xin: 0 }), landShot('person', S8, { xin: 0 }), landShot('life', S9, { xin: 0 }), landShot('protects', S10, { xin: 0 }), landShot('noone', S11, { xin: 0 }), landShot('relations', S12, { xin: 0 }), landShot('mother', S13, { xin: 0 }), landShot('sister', S14, { xin: 0 }), landShot('grand', S15, { xin: 0 }), landShot('aunt', S16, { xin: 0 }), landShot('neighbor', S17, { xin: 0 }), landShot('adultery', S18, { xin: 0 }), landShot('give', S19, { xin: 0 }), landShot('sacrificed', S20, { xin: 0 }), landShot('molech', S21, { xin: 0 }), landShot('profane', S22, { xin: 0 }), landShot('chapter', S23, { xin: 0 }), landShot('wrongs', S24, { xin: 0 }), landShot('defile', S25, { xin: 0 }), landShot('land', S26, { xin: 0 }), landShot('nations', S27, { xin: 0 }), landShot('defiled', S28, { xin: 0 }), landShot('castout', S29, { xin: 0 }), landShot('inhab', S30, { xin: 0 }), landShot('keep2', S31, { xin: 0 }), landShot('soland', S32, { xin: 0 }), landShot('asit', S33, { xin: 0 }), landShot('end', S34, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.5, b: 1.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['I AM', 'YOUR GOD'], a: 2.25, b: 3.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT LIVE', 'AS THEY LIVE'], a: 3.8, b: 5.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN EGYPT'], a: 5.4, b: 6.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OR IN', 'CANAAN'], a: 6.95, b: 8.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WHERE I AM', 'TAKING YOU'], a: 8.1, b: 9.35, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['KEEP MY', 'LAWS'], a: 10.35, b: 11.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND MY', 'STATUTES'], a: 11.5, b: 13.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PERSON', 'WHO KEEPS THEM'], a: 13.1, b: 14.45, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['WILL FIND LIFE', 'THROUGH THEM'], a: 14.55, b: 16.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'PROTECTS', 'THE FAMILY'], a: 17.15, b: 19.0, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['NO ONE', 'IS TO HAVE'], a: 19.25, b: 20.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SEXUAL RELATIONS', 'WITH A CLOSE', 'RELATIVE'], a: 20.35, b: 22.9, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['A MOTHER'], a: 23.25, b: 23.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A SISTER'], a: 24.0, b: 24.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A GRAND-', 'DAUGHTER'], a: 24.9, b: 25.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AN AUNT'], a: 25.95, b: 27.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NOR A', "NEIGHBOR'S WIFE"], a: 27.45, b: 29.7, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ADULTERY IS', 'FORBIDDEN'], a: 30.2, b: 32.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DO NOT GIVE', 'YOUR CHILDREN'], a: 32.8, b: 34.2, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['TO BE', 'SACRIFICED'], a: 34.25, b: 35.25, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO MOLECH'], a: 35.35, b: 36.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THAT WOULD', 'PROFANE'], a: 36.5, b: 37.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE NAME OF', 'YOUR GOD'], a: 37.75, b: 38.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE CHAPTER', 'NAMES OTHER'], a: 39.75, b: 41.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SEXUAL WRONGS', 'TOO'], a: 41.05, b: 42.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['SUCH PRACTICES', 'DEFILE'], a: 43.2, b: 44.85, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A PERSON', 'AND THE LAND'], a: 44.9, b: 46.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE NATIONS', 'LIVING THERE'], a: 47.2, b: 48.45, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEFORE YOU', 'DEFILED', 'THEMSELVES'], a: 48.5, b: 50.4, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE LAND', 'CAST OUT'], a: 50.75, b: 52.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ITS', 'INHABITANTS'], a: 52.2, b: 53.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['KEEP MY', 'LAWS'], a: 54.1, b: 55.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SO THE LAND', 'WILL NOT', 'CAST YOU OUT'], a: 55.7, b: 57.65, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['AS IT CAST OUT', 'THE NATIONS', 'BEFORE YOU'], a: 57.7, b: 59.85, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['GOD SET', 'BOUNDARIES AROUND', 'THE CLOSEST BONDS'], a: 62.1, b: 65.0, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['FAMILY,', 'MARRIAGE,', 'CHILDREN'], a: 65.95, b: 68.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['BOUNDARIES DO', 'NOT LIMIT LOVE'], a: 69.45, b: 72.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THEY', 'PROTECT IT'], a: 72.3, b: 73.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GUARDING', 'YOUR FAMILY'], a: 74.6, b: 76.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['IN A WORLD', 'THAT MAKES', 'IT HARD'], a: 77.05, b: 79.4, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['PROTECT THE PEOPLE', 'GOD HAS GIVEN YOU'], a: 80.1, b: 82.4, y: 330, size: 78, glow: 1, maxW: 980 },
  { l: ['WITH', 'FAITHFULNESS'], a: 82.5, b: 84.4, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 108', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 18', 0.7, 1.75], ['LEVITICUS 18', 2.45, 3.4], ['LEVITICUS 18', 4.0, 5.0], ['LEVITICUS 18', 5.6, 6.75], ['LEVITICUS 18', 7.15, 8.0], ['LEVITICUS 18', 8.3, 9.35], ['LEVITICUS 18', 10.55, 11.45], ['LEVITICUS 18', 11.7, 13.0], ['LEVITICUS 18', 13.3, 14.45], ['LEVITICUS 18', 14.75, 16.3], ['LEVITICUS 18', 17.35, 19.0], ['LEVITICUS 18', 19.45, 20.3], ['LEVITICUS 18', 20.55, 22.9], ['LEVITICUS 18', 23.45, 23.9], ['LEVITICUS 18', 24.2, 24.85], ['LEVITICUS 18', 25.1, 25.8], ['LEVITICUS 18', 26.15, 27.0], ['LEVITICUS 18', 27.65, 29.7], ['LEVITICUS 18', 30.4, 32.0], ['LEVITICUS 18', 33.0, 34.2], ['LEVITICUS 18', 34.45, 35.25], ['LEVITICUS 18', 35.55, 36.4], ['LEVITICUS 18', 36.7, 37.7], ['LEVITICUS 18', 37.95, 38.7], ['LEVITICUS 18', 39.95, 41.0], ['LEVITICUS 18', 41.25, 42.5], ['LEVITICUS 18', 43.4, 44.85], ['LEVITICUS 18', 45.1, 46.2], ['LEVITICUS 18', 47.4, 48.45], ['LEVITICUS 18', 48.7, 50.4], ['LEVITICUS 18', 50.95, 52.1], ['LEVITICUS 18', 52.4, 53.7], ['LEVITICUS 18', 54.3, 55.5], ['LEVITICUS 18', 55.9, 57.65], ['LEVITICUS 18', 57.9, 59.85]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 18', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


