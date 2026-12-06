// The Living Word Films, Episode 78 - Exodus 28. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world78.js';
import { makeReflect, RT } from './reflect78.js';
import { makeEnding, endingReady, drawEnding } from './end78.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs78.js';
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
const SHAKE = t => [0, 0];   // the garments are described calmly: no camera shake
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 8.92, b1 16.5, b2 23.75, c1 30.52, c2 38.3, d1 46.41, d2 51.59, h1 63.2, h2 67.9, h3 73.7, h4 80.6, i 85.3
// phases of the world: 0-2.3 the LORD told Moses (28:1) | 2.3-8.9 Aaron and his sons Nadab, Abihu, Eleazar and Ithamar are brought near (28:1) | 8.9-16.5 the workshop: skilled workers, the yarns of gold, violet, purple and scarlet and the fine linen (28:2-5) | 16.5-23.75 the ephod and the two onyx stones with six names on each (28:6-14) | 23.75-30.4 the breastpiece, twelve stones in four rows, each engraved with the name of a tribe (28:15-21) | 30.4-38.3 Aaron enters the holy place with the names over his heart (28:29-30) | 38.3-46.4 the hem of the robe, golden bells and pomegranates, the sound when he enters and leaves (28:31-35) | 46.4-51.5 the turban and the plate of pure gold: Sacred to the LORD (28:36-38) | 51.5-56.7 tunics, sashes and caps for his sons, for glory and splendor (28:39-41) | 56.7-62.9 the anointing and installing as priests (28:41-43), the court at night
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 2.4, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.3, 2.3, P3(5.6, 6.3, 0.26), 0, 16, 1.7, { dy: 40 }), K(2.3, 6.1, P3(5.62, 6.3, 0.26), 3, 15, 1.5, { dy: 40 })];
const S3 = [K(6.0, 6.0, P3(5.45, 5.9, 0.26), -6, 6, 1.35, { dy: 40 }), K(6.0, 9.0, P3(5.45, 5.9, 0.26), 4, 6, 1.15, { dy: 40 })];
const S4 = [K(8.9, 8.9, P3(9.7, 8.0, 0.2), 24, 30, 3.0, { dy: 40 }), K(8.9, 12.1, P3(9.7, 8.0, 0.2), 12, 28, 2.6, { dy: 40 })];
const S5 = [K(12.0, 12.0, P3(8.55, 8.04, 0.25), 14, 36, 0.55, { dy: 40 }), K(12.0, 16.6, P3(8.98, 8.04, 0.25), 20, 36, 0.5, { dy: 40 })];
const S6 = [K(16.5, 16.5, P3(9.38, 8.12, 0.22), 22, 55, 1.0, { dy: 40 }), K(16.5, 19.6, P3(9.38, 8.12, 0.22), 8, 55, 0.85, { dy: 40 })];
const S7 = [K(19.5, 19.5, P3(9.38, 7.8, 0.24), 12, 52, 0.4, { dy: 40 }), K(19.5, 23.85, P3(9.38, 7.8, 0.24), -6, 52, 0.3, { dy: 40 })];
const S8 = [K(23.75, 23.75, P3(9.95, 8.04, 0.23), 20, 60, 0.62, { dy: 40 }), K(23.75, 27.1, P3(9.95, 8.04, 0.23), 6, 60, 0.5, { dy: 40 })];
const S9 = [K(27.0, 27.0, P3(9.95, 8.04, 0.24), 10, 46, 0.42, { dy: 40 }), K(27.0, 30.5, P3(9.95, 8.04, 0.24), -10, 46, 0.34, { dy: 40 })];
const S10 = [K(30.4, 30.4, P3(9.4, 4.9, 0.25), 88, 40, 1.1, { dy: 40 }), K(30.4, 33.1, P3(8.9, 4.9, 0.25), 100, 40, 0.95, { dy: 40 })];
const S11 = [K(33.0, 33.0, P3(8.45, 4.95, 0.26), 80, 54, 0.55, { dy: 40 }), K(33.0, 38.4, P3(8.45, 4.95, 0.26), 66, 52, 0.45, { dy: 40 })];
const S12 = [K(38.3, 38.3, P3(9.0, 4.83, 0.13), 8, 34, 0.26, { dy: 40 }), K(38.3, 39.75, P3(9.7, 4.83, 0.06), 20, 20, 0.2, { dy: 40 }), K(38.3, 42.5, P3(9.7, 4.83, 0.03), 22, 13, 0.14, { dy: 40 })];
const S13 = [K(42.4, 42.4, P3(9.2, 4.85, 0.2), 92, 52, 1.2, { dy: 40 }), K(42.4, 46.5, P3(9.1, 4.85, 0.2), 104, 52, 1.0, { dy: 40 })];
const S14 = [K(46.4, 46.4, P3(9.6, 4.5, 0.32), 14, 8, 0.5, { dy: 40 }), K(46.4, 49.6, P3(9.85, 4.25, 0.32), 4, 6, 0.4, { dy: 40 })];
const S15 = [K(49.5, 49.5, P3(9.85, 4.29, 0.33), 0, 4, 0.2, { dy: 40 }), K(49.5, 51.6, P3(9.85, 4.29, 0.33), 0, 4, 0.17, { dy: 40 })];
const S16 = [K(51.5, 51.5, P3(11.3, 3.9, 0.17), 14, 12, 1.4, { dy: 40 }), K(51.5, 54.7, P3(11.3, 3.9, 0.17), 2, 12, 1.2, { dy: 40 })];
const S17 = [K(54.6, 54.6, P3(11.3, 3.9, 0.2), 4, 8, 0.95, { dy: 40 }), K(54.6, 55.2, P3(11.0, 3.95, 0.2), 0, 30, 1.0, { dy: 40 }), K(54.6, 55.9, P3(10.3, 4.1, 0.22), -10, 30, 0.8, { dy: 40 }), K(54.6, 56.8, P3(9.85, 4.25, 0.2), -20, 14, 0.5, { dy: 40 })];
const S18 = [K(56.7, 56.7, P3(9.68, 4.25, 0.26), 12, 24, 0.5, { dy: 40 }), K(56.7, 59.9, P3(9.68, 4.25, 0.26), 20, 24, 0.42, { dy: 40 })];
const S19 = [K(59.8, 59.8, P3(10.2, 4.95, 0.35), 75, 12, 3.2, { dy: 170 }), K(59.8, 62.9, P3(9.4, 4.95, 0.6), 55, 11, 5.6, { dy: 170 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('bring', S2, { xin: 0 }), landShot('line', S3, { xin: 0 }), landShot('workshop', S4, { xin: 0 }), landShot('yarns', S5, { xin: 0 }), landShot('ephod', S6, { xin: 0 }), landShot('onyx', S7, { xin: 0 }), landShot('breast', S8, { xin: 0 }), landShot('gems', S9, { xin: 0 }), landShot('enters', S10, { xin: 0 }), landShot('heart', S11, { xin: 0 }), landShot('hem', S12, { xin: 0 }), landShot('bells', S13, { xin: 0 }), landShot('turban', S14, { xin: 0 }), landShot('plate', S15, { xin: 0 }), landShot('sons', S16, { xin: 0 }), landShot('glory', S17, { xin: 0 }), landShot('anoint', S18, { xin: 0 }), landShot('night', S19, { xin: 0 }),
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
const MIST = [[0, 0], [58.8, 0], [60.4, .5], [61.6, 0], [90, 0]];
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
  { l: ['THE LORD TOLD', 'MOSES'], a: 0.5, b: 1.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 2.3, b: 3.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NADAB AND', 'ABIHU'], a: 3.9, b: 5.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ELEAZAR AND', 'ITHAMAR'], a: 5.25, b: 6.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO SERVE AS', 'PRIESTS'], a: 6.95, b: 8.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SKILLED', 'WORKERS'], a: 8.95, b: 10.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SACRED GARMENTS', 'FOR AARON'], a: 10.2, b: 11.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOLD AND', 'VIOLET'], a: 12.05, b: 13.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['PURPLE AND', 'SCARLET'], a: 13.9, b: 15.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FINE LINEN'], a: 15.2, b: 16.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE EPHOD'], a: 17.3, b: 18.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWO ONYX', 'STONES'], a: 18.45, b: 19.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SIX NAMES', 'ON EACH'], a: 20.1, b: 21.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE SONS', 'OF ISRAEL'], a: 22.05, b: 23.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE BREASTPIECE'], a: 23.8, b: 24.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TWELVE GEMS', 'IN FOUR ROWS'], a: 24.75, b: 26.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ONE FOR', 'EACH TRIBE'], a: 27.0, b: 28.25, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EACH NAME', 'ENGRAVED'], a: 28.3, b: 30.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AARON ENTERS', 'THE SANCTUARY'], a: 30.55, b: 32.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE NAMES OVER', 'HIS HEART'], a: 32.9, b: 35.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A CONSTANT', 'REMINDER'], a: 35.4, b: 37.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BEFORE', 'THE LORD'], a: 37.25, b: 38.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ON THE HEM', 'OF HIS ROBE'], a: 38.35, b: 39.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GOLDEN BELLS'], a: 39.75, b: 41.25, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ALTERNATE WITH', 'POMEGRANATES'], a: 41.3, b: 42.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE SOUND', 'IS HEARD'], a: 42.9, b: 44.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WHEN HE ENTERS', 'AND LEAVES'], a: 44.15, b: 46.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ON HIS TURBAN'], a: 46.45, b: 47.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A PLATE OF', 'PURE GOLD'], a: 47.35, b: 49.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SACRED TO', 'THE LORD'], a: 49.8, b: 51.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HIS SONS', 'RECEIVE'], a: 51.6, b: 52.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TUNICS'], a: 52.5, b: 53.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SASHES AND', 'CAPS'], a: 53.25, b: 54.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FOR GLORY', 'AND SPLENDOR'], a: 54.65, b: 56.15, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ANOINTED AND', 'INSTALLED'], a: 57.2, b: 58.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AS PRIESTS'], a: 58.75, b: 59.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON CARRIED', 'ISRAEL'], a: 63.25, b: 64.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ON HIS', 'SHOULDERS'], a: 64.5, b: 65.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND OVER', 'HIS HEART'], a: 65.65, b: 67.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EACH NAME', 'ENGRAVED IN STONE'], a: 67.95, b: 70.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['CARRIED INTO', "GOD'S PRESENCE"], a: 70.45, b: 72.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHO DO YOU', 'CARRY TODAY?'], a: 73.75, b: 75.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A STRUGGLING', 'FRIEND'], a: 75.25, b: 76.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A SICK', 'RELATIVE'], a: 76.4, b: 77.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FAMILY', 'FAR AWAY'], a: 77.4, b: 79.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CARRY THEM', 'TO GOD'], a: 80.65, b: 81.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BY NAME'], a: 81.7, b: 82.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['DO NOT PUT', 'THEM DOWN'], a: 82.7, b: 84.4, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 78', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 28', 0.7, 1.95], ['EXODUS 28', 2.5, 3.85], ['EXODUS 28', 4.1, 5.2], ['EXODUS 28', 5.45, 6.85], ['EXODUS 28', 7.15, 8.55], ['EXODUS 28', 9.15, 10.1], ['EXODUS 28', 10.4, 11.85], ['EXODUS 28', 12.25, 13.85], ['EXODUS 28', 14.1, 15.15], ['EXODUS 28', 15.4, 16.4], ['EXODUS 28', 17.5, 18.3], ['EXODUS 28', 18.65, 19.95], ['EXODUS 28', 20.3, 21.95], ['EXODUS 28', 22.25, 23.5], ['EXODUS 28', 24.0, 24.7], ['EXODUS 28', 24.95, 26.9], ['EXODUS 28', 27.2, 28.25], ['EXODUS 28', 28.5, 30.2], ['EXODUS 28', 30.75, 32.5], ['EXODUS 28', 33.1, 35.3], ['EXODUS 28', 35.6, 37.15], ['EXODUS 28', 37.45, 38.2], ['EXODUS 28', 38.55, 39.7], ['EXODUS 28', 39.95, 41.25], ['EXODUS 28', 41.5, 42.7], ['EXODUS 28', 43.1, 44.1], ['EXODUS 28', 44.35, 46.2], ['EXODUS 28', 46.65, 47.3], ['EXODUS 28', 47.55, 49.0], ['EXODUS 28', 50.0, 51.3], ['EXODUS 28', 51.8, 52.45], ['EXODUS 28', 52.7, 53.2], ['EXODUS 28', 53.45, 54.5], ['EXODUS 28', 54.85, 56.15], ['EXODUS 28', 57.4, 58.7], ['EXODUS 28', 58.95, 59.9]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 28', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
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


