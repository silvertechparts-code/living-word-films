// The Living Word Films, Episode 109 - Leviticus 19. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world109.js';
import { makeReflect, RT } from './reflect109.js';
import { makeEnding, endingReady, drawEnding } from './end109.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs109.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 8.35, b1 14.1, b2 21.5, c1 28.2, c2 33.3, d1 43.0, d2 51.5, h1 62.0, h2 70.0, h3 74.7, h4 81.2, i 85.2
// phases of the world: 0-8.3 the LORD tells Moses to speak to all the people: be holy, for I, the LORD your God, am holy (19:1-2) | 8.3-13.2 revere your mother and father, keep my sabbaths, do not turn to idols (19:3-4) | 13.2-21.4 when you harvest, do not reap to the edge of your field; leave the gleanings for the poor and the foreigner (19:9-10) | 21.4-28.1 do not steal, lie or deceive; do not withhold a worker's wages overnight (19:11-13) | 28.1-33.2 do not curse the deaf or put a stumbling block before the blind (19:14) | 33.2-42.2 judge fairly, with no partiality to the poor or deference to the great; do not stand by when your neighbor's life is at stake (19:15-16) | 42.2-51.3 do not hate your brother in your heart, take revenge or bear a grudge; love your neighbor as yourself (19:17-18) | 51.3-62.9 stand up before the aged; do not mistreat the foreigner; love him as yourself, for you were foreigners in Egypt (19:32-34)
const S1 = [K(0.0, 0.0, P3(3.9, 10.0, 0.5), -48, 18, 3.4, { dy: 90 }), K(0.0, 2.0, P3(3.7, 9.9, 0.5), -44, 16, 2.7, { dy: 90 })];
const S2 = [K(1.9, 1.9, P3(3.25, 9.9, 0.35), -22, 9, 1.5, { dy: 100 }), K(1.9, 3.6, P3(3.25, 9.9, 0.35), -16, 9, 1.25, { dy: 100 })];
const S3 = [K(3.5, 3.5, P3(3.3, 10.8, 0.4), 0, 17, 2.6, { dy: 110 }), K(3.5, 5.1, P3(3.3, 10.6, 0.4), 8, 17, 2.3, { dy: 110 })];
const S4 = [K(5.0, 5.0, P3(3.6, 9.2, 0.5), -35, 12, 2.3, { dy: 120 }), K(5.0, 8.35, P3(3.6, 9.2, 0.5), -28, 12, 1.9, { dy: 120 })];
const S5 = [K(8.25, 8.25, P3(5.0, 11.5, 0.3), 22, 18, 1.8, { dy: 80 }), K(8.25, 10.0, P3(5.0, 11.5, 0.3), 18, 18, 1.55, { dy: 80 })];
const S6 = [K(9.9, 9.9, P3(5.3, 11.1, 0.3), 0, 26, 1.9, { dy: -70 }), K(9.9, 11.5, P3(5.3, 11.1, 0.3), 0, 24, 1.6, { dy: -70 })];
const S7 = [K(11.4, 11.4, P3(7.1, 10.1, 0.3), 75, 14, 1.9, { dy: 90 }), K(11.4, 13.3, P3(7.0, 10.1, 0.3), 80, 14, 1.65, { dy: 90 })];
const S8 = [K(13.2, 13.2, P3(-6.3, 7.3, 0.3), 70, 12, 2.6, { dy: 90 }), K(13.2, 15.3, P3(-6.4, 7.3, 0.3), 76, 12, 2.2, { dy: 90 })];
const S9 = [K(15.2, 15.2, P3(-5.0, 8.4, 0.3), 12, 8, 2.6, { dy: 90 }), K(15.2, 17.8, P3(-5.0, 8.4, 0.3), 6, 8, 2.3, { dy: 90 })];
const S10 = [K(17.7, 17.7, P3(-5.2, 10.0, 0.2), 22, 20, 1.5, { dy: 40 }), K(17.7, 19.9, P3(-5.2, 10.0, 0.2), 16, 20, 1.3, { dy: 40 })];
const S11 = [K(19.8, 19.8, P3(-4.1, 10.0, 0.2), -25, 20, 1.5, { dy: 40 }), K(19.8, 21.5, P3(-4.1, 10.0, 0.2), -20, 20, 1.3, { dy: 40 })];
const S12 = [K(21.4, 21.4, P3(-5.3, 10.6, 0.25), -15, 14, 2.0, { dy: 50 }), K(21.4, 22.8, P3(-5.2, 10.6, 0.25), -10, 14, 1.6, { dy: 50 })];
const S13 = [K(22.7, 22.7, P3(-3.05, 7.4, 0.3), 0, 12, 1.7, { dy: 60 }), K(22.7, 24.45, P3(-3.05, 7.4, 0.3), 0, 12, 1.5, { dy: 60 })];
const S14 = [K(24.35, 24.35, P3(-0.9, 12.4, 0.3), -12, 14, 1.8, { dy: 60 }), K(24.35, 26.0, P3(-0.1, 12.35, 0.3), -4, 14, 1.4, { dy: 60 })];
const S15 = [K(25.9, 25.9, P3(0.28, 12.3, 0.3), 4, 10, 1.3, { dy: 60 }), K(25.9, 28.2, P3(0.28, 12.3, 0.3), 0, 10, 1.05, { dy: 60 })];
const S16 = [K(28.1, 28.1, P3(-2.3, 11.6, 0.3), 10, 10, 1.2, { dy: 50 }), K(28.1, 29.9, P3(-2.3, 11.6, 0.3), 6, 10, 1.0, { dy: 50 })];
const S17 = [K(29.8, 29.8, P3(-1.6, 11.85, 0.25), 0, 14, 1.6, { dy: 50 }), K(29.8, 31.5, P3(-1.6, 11.85, 0.25), 0, 14, 1.35, { dy: 50 })];
const S18 = [K(31.4, 31.4, P3(-2.2, 11.75, 0.3), 0, 10, 1.6, { dy: 60 }), K(31.4, 33.3, P3(-1.3, 11.75, 0.3), 0, 10, 1.5, { dy: 60 })];
const S19 = [K(33.2, 33.2, P3(-12.0, -0.2, 0.4), -70, 12, 1.4, { dy: 60 }), K(33.2, 34.7, P3(-12.0, -0.2, 0.4), -64, 12, 1.15, { dy: 60 })];
const S20 = [K(34.6, 34.6, P3(-12.5, -1.0, 0.3), -70, 16, 1.4, { dy: 40 }), K(34.6, 36.75, P3(-12.5, -1.0, 0.3), -64, 16, 1.2, { dy: 40 })];
const S21 = [K(36.65, 36.65, P3(-12.5, 0.6, 0.3), -45, 16, 1.4, { dy: 40 }), K(36.65, 38.6, P3(-12.5, 0.6, 0.3), -40, 16, 1.2, { dy: 40 })];
const S22 = [K(38.5, 38.5, P3(-1.6, 12.2, 0.25), 25, 12, 2.4, { dy: 60 }), K(38.5, 40.2, P3(-3.0, 11.7, 0.25), 12, 12, 1.7, { dy: 60 })];
const S23 = [K(40.1, 40.1, P3(-3.35, 11.65, 0.2), 10, 12, 1.6, { dy: 40 }), K(40.1, 42.3, P3(-3.3, 11.65, 0.2), 6, 12, 1.2, { dy: 40 })];
const S24 = [K(42.2, 42.2, P3(3.4, 11.5, 0.3), 16, 14, 1.8, { dy: 60 }), K(42.2, 45.0, P3(3.4, 11.5, 0.3), 12, 14, 1.6, { dy: 60 })];
const S25 = [K(44.9, 44.9, P3(3.7, 11.5, 0.35), 20, 10, 1.2, { dy: 50 }), K(44.9, 47.7, P3(3.7, 11.5, 0.35), 14, 10, 1.0, { dy: 50 })];
const S26 = [K(47.6, 47.6, P3(3.4, 11.5, 0.3), -25, 10, 1.3, { dy: 50 }), K(47.6, 49.5, P3(3.4, 11.5, 0.3), -20, 10, 1.1, { dy: 50 })];
const S27 = [K(49.4, 49.4, P3(3.4, 11.45, 0.3), 0, 8, 1.1, { dy: 50 }), K(49.4, 51.4, P3(3.4, 11.45, 0.3), 0, 8, 0.85, { dy: 50 })];
const S28 = [K(51.3, 51.3, P3(5.5, 12.4, 0.25), 75, 16, 1.8, { dy: 60 }), K(51.3, 53.5, P3(5.5, 12.4, 0.25), 70, 16, 1.6, { dy: 60 })];
const S29 = [K(53.4, 53.4, P3(2.4, 12.7, 0.3), 60, 14, 1.9, { dy: 60 }), K(53.4, 55.7, P3(2.4, 12.7, 0.3), 55, 14, 1.65, { dy: 60 })];
const S30 = [K(55.6, 55.6, P3(1.5, 12.3, 0.2), 0, 22, 1.5, { dy: 40 }), K(55.6, 57.7, P3(1.5, 12.3, 0.2), 0, 22, 1.3, { dy: 40 })];
const S31 = [K(57.6, 57.6, P3(4.0, 12.8, 0.4), -60, 8, 1.1, { dy: 100 }), K(57.6, 59.0, P3(4.0, 12.8, 0.4), -54, 8, 0.95, { dy: 100 })];
const S32 = [K(58.9, 58.9, P3(-4.4, 4.2, 0.4), 8, 10, 4.6, { dy: 110 }), K(58.9, 60.8, P3(-4.4, 4.2, 0.4), 12, 10, 3.9, { dy: 110 })];
const S33 = [K(60.7, 60.7, P3(-4.6, 9.9, 0.3), 50, 14, 2.6, { dy: 90 }), K(60.7, 62.9, P3(-4.6, 9.6, 0.3), 28, 30, 4.4, { dy: 90 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('camp', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('holy', S3, { xin: 0 }), landShot('lordholy', S4, { xin: 0 }), landShot('parents', S5, { xin: 0 }), landShot('sabbath', S6, { xin: 0 }), landShot('idols', S7, { xin: 0 }), landShot('harvest', S8, { xin: 0 }), landShot('reap', S9, { xin: 0 }), landShot('gleanings', S10, { xin: 0 }), landShot('foreigner', S11, { xin: 0 }), landShot('steal', S12, { xin: 0 }), landShot('lie', S13, { xin: 0 }), landShot('withhold', S14, { xin: 0 }), landShot('wages', S15, { xin: 0 }), landShot('deaf', S16, { xin: 0 }), landShot('stumble', S17, { xin: 0 }), landShot('blind', S18, { xin: 0 }), landShot('judge', S19, { xin: 0 }), landShot('poor', S20, { xin: 0 }), landShot('great', S21, { xin: 0 }), landShot('standby', S22, { xin: 0 }), landShot('stake', S23, { xin: 0 }), landShot('hate', S24, { xin: 0 }), landShot('revenge', S25, { xin: 0 }), landShot('love', S26, { xin: 0 }), landShot('neighbor', S27, { xin: 0 }), landShot('aged', S28, { xin: 0 }), landShot('foreigner2', S29, { xin: 0 }), landShot('lovehim', S30, { xin: 0 }), landShot('were', S31, { xin: 0 }), landShot('egypt', S32, { xin: 0 }), landShot('end', S33, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.55, b: 1.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SPEAK TO ALL', 'THE PEOPLE'], a: 1.95, b: 3.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BE HOLY'], a: 3.7, b: 4.65, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['I, THE LORD,', 'YOUR GOD,', 'AM HOLY'], a: 4.85, b: 7.4, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['REVERE YOUR', 'MOTHER', 'AND FATHER'], a: 8.4, b: 10.0, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['KEEP MY', 'SABBATHS'], a: 10.15, b: 11.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT TURN', 'TO IDOLS'], a: 11.6, b: 13.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WHEN YOU', 'HARVEST'], a: 14.15, b: 15.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT REAP', 'TO THE EDGE', 'OF YOUR FIELD'], a: 15.35, b: 17.6, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['LEAVE THE', 'GLEANINGS'], a: 17.85, b: 19.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR THE', 'POOR'], a: 19.1, b: 19.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND THE', 'FOREIGNER'], a: 19.85, b: 21.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT', 'STEAL'], a: 21.55, b: 22.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['LIE OR', 'DECEIVE'], a: 22.8, b: 24.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['DO NOT', 'WITHHOLD'], a: 24.45, b: 25.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ["A WORKER'S", 'WAGES'], a: 25.5, b: 26.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OVERNIGHT'], a: 26.6, b: 27.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT CURSE', 'THE DEAF'], a: 28.25, b: 29.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OR PUT A', 'STUMBLING BLOCK'], a: 29.85, b: 31.15, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['BEFORE', 'THE BLIND'], a: 31.2, b: 33.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['JUDGE', 'FAIRLY'], a: 33.35, b: 34.55, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NO PARTIALITY', 'TO THE POOR'], a: 34.65, b: 36.6, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['OR DEFERENCE', 'TO THE GREAT'], a: 36.7, b: 38.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['DO NOT', 'STAND BY'], a: 38.7, b: 39.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WHEN YOUR', "NEIGHBOR'S LIFE", 'IS AT STAKE'], a: 39.85, b: 42.1, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['DO NOT HATE', 'YOUR BROTHER', 'IN YOUR HEART'], a: 43.05, b: 45.15, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['DO NOT TAKE', 'REVENGE'], a: 45.45, b: 46.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OR BEAR', 'A GRUDGE'], a: 46.75, b: 48.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['LOVE YOUR', 'NEIGHBOR', 'AS YOURSELF'], a: 48.5, b: 51.2, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['STAND UP', 'BEFORE', 'THE AGED'], a: 51.55, b: 53.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['DO NOT MISTREAT', 'THE FOREIGNER'], a: 53.6, b: 55.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['LOVE HIM', 'AS YOURSELF'], a: 56.4, b: 57.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FOR YOU WERE', 'FOREIGNERS'], a: 57.75, b: 58.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN EGYPT'], a: 58.95, b: 60.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HOLINESS HERE IS', "A FIELD'S EDGE", 'LEFT FOR THE POOR'], a: 62.1, b: 65.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['A WORKER', 'PAID ON TIME'], a: 65.75, b: 67.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE TRUTH', 'TOLD'], a: 67.7, b: 69.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND AT', 'THE CENTER'], a: 70.05, b: 71.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LOVE YOUR NEIGHBOR', 'AS YOURSELF'], a: 71.45, b: 73.6, y: 330, size: 78, glow: 1, maxW: 980 },
  { l: ['HOLY SOUNDS', 'FAR AWAY'], a: 74.75, b: 77.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['IT STARTS WITH', 'THE PERSON', 'BESIDE YOU'], a: 77.5, b: 80.5, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['BE FAIR,', 'BE HONEST,'], a: 81.25, b: 82.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BE KIND'], a: 82.5, b: 84.4, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 109', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 19', 0.75, 1.8], ['LEVITICUS 19', 2.15, 3.4], ['LEVITICUS 19', 3.9, 4.65], ['LEVITICUS 19', 5.05, 7.4], ['LEVITICUS 19', 8.6, 10.0], ['LEVITICUS 19', 10.35, 11.45], ['LEVITICUS 19', 11.8, 13.2], ['LEVITICUS 19', 14.35, 15.2], ['LEVITICUS 19', 15.55, 17.6], ['LEVITICUS 19', 18.05, 19.05], ['LEVITICUS 19', 19.3, 19.8], ['LEVITICUS 19', 20.05, 21.3], ['LEVITICUS 19', 21.75, 22.7], ['LEVITICUS 19', 23.0, 24.3], ['LEVITICUS 19', 24.65, 25.45], ['LEVITICUS 19', 25.7, 26.55], ['LEVITICUS 19', 26.8, 27.9], ['LEVITICUS 19', 28.45, 29.75], ['LEVITICUS 19', 30.05, 31.15], ['LEVITICUS 19', 31.4, 33.0], ['LEVITICUS 19', 33.55, 34.55], ['LEVITICUS 19', 34.85, 36.6], ['LEVITICUS 19', 36.9, 38.4], ['LEVITICUS 19', 38.9, 39.75], ['LEVITICUS 19', 40.05, 42.1], ['LEVITICUS 19', 43.25, 45.15], ['LEVITICUS 19', 45.65, 46.7], ['LEVITICUS 19', 46.95, 48.2], ['LEVITICUS 19', 48.7, 51.2], ['LEVITICUS 19', 51.75, 53.3], ['LEVITICUS 19', 53.8, 55.4], ['LEVITICUS 19', 56.6, 57.6], ['LEVITICUS 19', 57.95, 58.85], ['LEVITICUS 19', 59.15, 60.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 19', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


