// The Living Word Films, Episode 81 - Exodus 31. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world81.js';
import { makeReflect, RT } from './reflect81.js';
import { makeEnding, endingReady, drawEnding } from './end81.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs81.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 8.3, b1 15.6, b2 22.0, c1 29.6, c2 37.8, d1 45.2, d2 51.4, h1 62.4, h2 67.0, h3 71.5, h4 79.0, i 85.4
// phases of the world: 0-2.3 the LORD speaks to Moses (31:1) | 2.3-8.2 Bezalel is singled out: son of Uri, grandson of Hur, tribe of Judah (31:2) | 8.2-11.3 filled with a divine spirit of skill, understanding and knowledge (31:3) | 11.3-15.4 every kind of craft (31:3-5) | 15.4-18.4 gold, silver, bronze (31:4) | 18.4-19.9 cutting and setting stones (31:5) | 19.9-21.9 carving wood (31:5) | 21.9-25.5 Oholiab of the tribe of Dan is appointed with him (31:6) | 25.5-29.4 skill is given to all the other craftsmen (31:6) | 29.4-34.0 the tent of meeting, the ark, the table, the lampstand (31:7-8) | 34.0-37.7 the altars and the garments of the priests (31:8-10) | 37.7-44.9 the sabbath, a sign between the LORD and Israel for all generations (31:13-17) | 44.9-51.3 in six days the LORD made heaven and earth, and on the seventh he rested (31:17) | 51.3-58.7 on Sinai the LORD gives Moses the two tablets, written with the finger of God (31:18) | 58.7-62.9 the night over the workshop
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 2.4, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.3, 2.3, P3(9.4, 7.9, 0.28), 20, 20, 3.0, { dy: 60 }), K(2.3, 8.3, P3(9.35, 7.55, 0.4), 8, 12, 1.4, { dy: 60 })];
const S3 = [K(8.2, 8.2, P3(9.3, 7.55, 0.42), 4, 8, 1.05, { dy: 60 }), K(8.2, 11.4, P3(9.3, 7.55, 0.45), 0, 10, 0.88, { dy: 60 })];
const S4 = [K(11.3, 11.3, P3(8.75, 8.0, 0.2), 10, 34, 1.0, { dy: 40 }), K(11.3, 13.6, P3(9.5, 8.0, 0.2), 4, 32, 1.1, { dy: 40 }), K(11.3, 15.5, P3(10.15, 8.0, 0.22), 354, 30, 1.2, { dy: 40 })];
const S5 = [K(15.4, 15.4, P3(8.95, 8.0, 0.22), 8, 40, 0.78, { dy: 40 }), K(15.4, 16.7, P3(9.1, 8.0, 0.22), 6, 40, 0.72, { dy: 40 }), K(15.4, 17.4, P3(9.45, 8.0, 0.22), 4, 40, 0.72, { dy: 40 }), K(15.4, 18.0, P3(9.78, 8.0, 0.22), 2, 40, 0.72, { dy: 40 }), K(15.4, 18.5, P3(9.85, 8.0, 0.22), 2, 40, 0.74, { dy: 40 })];
const S6 = [K(18.4, 18.4, P3(8.76, 8.0, 0.22), 12, 42, 0.5, { dy: 40 }), K(18.4, 20.0, P3(8.8, 8.0, 0.22), 6, 40, 0.42, { dy: 40 })];
const S7 = [K(19.9, 19.9, P3(10.04, 7.98, 0.2), 6, 44, 0.62, { dy: 40 }), K(19.9, 22.0, P3(10.04, 7.98, 0.2), 0, 42, 0.5, { dy: 40 })];
const S8 = [K(21.9, 21.9, P3(9.55, 7.55, 0.4), 14, 12, 1.5, { dy: 60 }), K(21.9, 25.6, P3(9.7, 7.55, 0.42), 4, 10, 1.15, { dy: 60 })];
const S9 = [K(25.5, 25.5, P3(9.6, 8.2, 0.36), 0, 9, 3.0, { dy: 60 }), K(25.5, 29.5, P3(9.6, 8.2, 0.38), 0, 9, 3.5, { dy: 60 })];
const S10 = [K(29.4, 29.4, P3(8.6, 4.95, 0.45), 68, 22, 3.6, { dy: 60 }), K(29.4, 31.45, P3(8.6, 4.95, 0.5), 62, 20, 3.2, { dy: 60 })];
const S11 = [K(31.35, 31.35, P3(7.3, 4.95, 0.12), 88, 64, 0.8, { dy: 40 }), K(31.35, 32.1, P3(7.38, 4.95, 0.12), 88, 64, 0.8, { dy: 40 }), K(31.35, 32.5, P3(8.35, 4.74, 0.1), 92, 62, 0.85, { dy: 40 }), K(31.35, 33.1, P3(8.4, 4.74, 0.1), 92, 62, 0.85, { dy: 40 }), K(31.35, 33.35, P3(8.4, 5.15, 0.1), 94, 62, 0.85, { dy: 40 }), K(31.35, 34.1, P3(8.45, 5.17, 0.1), 94, 60, 0.9, { dy: 40 })];
const S12 = [K(34.0, 34.0, P3(10.4, 4.95, 0.2), 14, 24, 1.0, { dy: 40 }), K(34.0, 34.9, P3(10.42, 4.9, 0.2), 14, 24, 1.0, { dy: 40 }), K(34.0, 35.4, P3(10.6, 3.95, 0.22), 12, 22, 1.6, { dy: 40 }), K(34.0, 37.8, P3(10.6, 3.95, 0.22), 20, 22, 1.45, { dy: 40 })];
const S13 = [K(37.7, 37.7, P3(9.6, 8.2, 0.36), 0, 9, 2.5, { dy: 60 }), K(37.7, 40.4, P3(9.6, 8.2, 0.38), 0, 9, 2.0, { dy: 60 })];
const S14 = [K(40.3, 40.3, P3(4.5, 8.9, 0.3), 255, 16, 3.8, { dy: 60 }), K(40.3, 45.0, P3(4.4, 8.9, 0.3), 240, 14, 3.4, { dy: 60 })];
const S15 = [K(44.9, 44.9, P3(8.0, 4.95, 1.3), 72, 5, 3.4, { dy: 100 }), K(44.9, 48.4, P3(8.0, 4.95, 1.35), 66, 5, 3.0, { dy: 100 })];
const S16 = [K(48.3, 48.3, P3(8.0, 4.95, 1.4), 66, 4, 2.6, { dy: 100 }), K(48.3, 51.4, P3(8.0, 4.95, 1.5), 62, 4, 2.0, { dy: 100 })];
const S17 = [K(51.3, 51.3, P3(7.2, -0.6, 1.9), 355, 3, 9.6, { dy: 60 }), K(51.3, 54.4, P3(7.2, -0.6, 1.9), 3, 3, 8.8, { dy: 60 })];
const S18 = [K(54.3, 54.3, P3(5.45, 5.3, 0.55), 0, 6, 1.1, { dy: 60 }), K(54.3, 58.8, P3(5.45, 5.3, 0.58), 0, 5, 0.82, { dy: 60 })];
const S19 = [K(58.7, 58.7, P3(9.4, 7.6, 0.4), 325, 11, 2.5, { dy: 60 }), K(58.7, 62.9, P3(9.4, 7.6, 0.44), 330, 10, 2.0, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('singled', S2, { xin: 0 }), landShot('filled', S3, { xin: 0 }), landShot('craft', S4, { xin: 0 }), landShot('metals', S5, { xin: 0 }), landShot('stones', S6, { xin: 0 }), landShot('wood', S7, { xin: 0 }), landShot('pair', S8, { xin: 0 }), landShot('others', S9, { xin: 0 }), landShot('tent', S10, { xin: 0 }), landShot('inside', S11, { xin: 0 }), landShot('garments', S12, { xin: 0 }), landShot('sabbath', S13, { xin: 0 }), landShot('sign', S14, { xin: 0 }), landShot('six', S15, { xin: 0 }), landShot('seventh', S16, { xin: 0 }), landShot('sinai', S17, { xin: 0 }), landShot('tablets', S18, { xin: 0 }), landShot('night', S19, { xin: 0 }),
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
  { l: ['THE LORD TOLD', 'MOSES'], a: 0.5, b: 2.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEZALEL'], a: 3.45, b: 4.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['GRANDSON OF HUR'], a: 4.55, b: 5.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TRIBE OF JUDAH'], a: 6.05, b: 7.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FILLED WITH', "GOD'S SPIRIT"], a: 8.45, b: 10.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SKILL'], a: 10.45, b: 11.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['UNDERSTANDING'], a: 11.45, b: 12.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['KNOWLEDGE'], a: 12.55, b: 13.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['EVERY CRAFT'], a: 13.85, b: 15.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GOLD'], a: 16.4, b: 17.15, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SILVER'], a: 17.2, b: 17.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BRONZE'], a: 17.78, b: 18.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['CUT AND SET', 'STONES'], a: 18.5, b: 19.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['CARVE WOOD'], a: 19.92, b: 21.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OHOLIAB'], a: 22.0, b: 23.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['TRIBE OF DAN'], a: 23.8, b: 25.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ALL THE OTHER', 'CRAFTSMEN'], a: 26.6, b: 28.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE TENT'], a: 30.15, b: 31.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE ARK'], a: 31.55, b: 32.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE TABLE'], a: 32.4, b: 33.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LAMPSTAND'], a: 33.1, b: 33.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE ALTARS'], a: 34.0, b: 34.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GARMENTS'], a: 35.05, b: 35.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR THE PRIESTS'], a: 35.8, b: 37.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE SABBATH'], a: 38.5, b: 39.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['KEEP IT'], a: 39.5, b: 40.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A SIGN'], a: 40.85, b: 41.9, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FOR ALL', 'GENERATIONS'], a: 42.9, b: 44.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SIX DAYS'], a: 45.25, b: 46.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HEAVEN', 'AND EARTH'], a: 46.8, b: 48.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE SEVENTH', 'DAY'], a: 48.7, b: 49.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE RESTED'], a: 49.35, b: 50.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ON SINAI'], a: 53.3, b: 54.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWO STONE', 'TABLETS'], a: 55.7, b: 57.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE FINGER', 'OF GOD'], a: 57.4, b: 58.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GOD CALLED'], a: 62.45, b: 63.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A CRAFTSMAN'], a: 63.15, b: 63.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BY NAME'], a: 63.95, b: 64.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FILLED WITH', 'SKILL'], a: 64.85, b: 66.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT A PROPHET'], a: 67.05, b: 68.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OR A PRIEST'], a: 68.05, b: 69.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A MAKER', 'OF THINGS'], a: 69.15, b: 70.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOUR GIFT MAY', 'LOOK ORDINARY'], a: 71.55, b: 73.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['COOKING'], a: 73.45, b: 74.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FIXING'], a: 74.1, b: 74.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TEACHING'], a: 74.8, b: 75.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['DRAWING'], a: 75.55, b: 76.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CODING'], a: 76.2, b: 76.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CARING FOR', 'SOMEONE'], a: 76.8, b: 78.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['USE IT WELL'], a: 79.0, b: 80.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND REST TOO'], a: 80.1, b: 81.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE SAME GOD', 'GAVE BOTH'], a: 81.15, b: 83.2, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 81', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 31', 0.7, 2.1], ['EXODUS 31', 3.65, 4.5], ['EXODUS 31', 4.75, 5.95], ['EXODUS 31', 6.25, 7.9], ['EXODUS 31', 8.65, 10.4], ['EXODUS 31', 10.65, 11.4], ['EXODUS 31', 11.65, 12.5], ['EXODUS 31', 12.75, 13.7], ['EXODUS 31', 14.05, 15.2], ['EXODUS 31', 16.6, 17.15], ['EXODUS 31', 17.4, 17.75], ['EXODUS 31', 17.98, 18.4], ['EXODUS 31', 18.7, 19.85], ['EXODUS 31', 20.12, 21.0], ['EXODUS 31', 22.2, 23.5], ['EXODUS 31', 24.0, 25.0], ['EXODUS 31', 26.8, 28.9], ['EXODUS 31', 30.35, 31.3], ['EXODUS 31', 31.75, 32.2], ['EXODUS 31', 32.6, 33.0], ['EXODUS 31', 33.3, 33.95], ['EXODUS 31', 34.2, 34.75], ['EXODUS 31', 35.25, 35.7], ['EXODUS 31', 36.0, 37.0], ['EXODUS 31', 38.7, 39.45], ['EXODUS 31', 39.7, 40.3], ['EXODUS 31', 41.05, 41.9], ['EXODUS 31', 43.1, 44.6], ['EXODUS 31', 45.45, 46.4], ['EXODUS 31', 47.0, 48.1], ['EXODUS 31', 48.9, 49.3], ['EXODUS 31', 49.55, 50.4], ['EXODUS 31', 53.5, 54.3], ['EXODUS 31', 55.9, 57.0], ['EXODUS 31', 57.6, 58.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 31', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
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


