// The Living Word Films, Episode 83 - Exodus 33. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world83.js';
import { makeReflect, RT } from './reflect83.js';
import { makeEnding, endingReady, drawEnding } from './end83.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs83.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 9.2, b1 15.5, b2 24.7, c1 30.8, c2 39.0, d1 45.2, d2 52.5, h1 62.4, h2 67.2, h3 72.4, h4 78.0, i 85.4
// phases of the world: 0-2.9 the LORD tells Moses: go on (33:1) | 2.9-5.5 to the promised land (33:1-3) | 5.5-9.1 but I will not go with you, a stiff-necked people (33:3) | 9.1-15.4 the people mourn; no one wears ornaments (33:4-6) | 15.4-18.1 Moses pitches the tent outside the camp (33:7) | 18.1-20.9 the people stand at their tent doors and watch (33:8) | 20.9-24.6 the pillar of cloud comes down at the entrance (33:9) | 24.6-30.7 the LORD speaks with Moses face to face, as to a friend (33:9-11) | 30.7-38.6 Moses prays: show me your ways; this people is yours (33:12-13) | 38.6-44.8 the LORD answers: my presence will go with you, rest (33:14) | 44.8-52.4 Moses: if your presence does not go with us, do not make us go up from here (33:15-16) | 52.4-58.0 show me your glory; you cannot see my face; the cleft of the rock and the hand (33:18-22) | 58.0-62.9 you will see my back: the light passes by (33:23)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 3.0, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.9, 2.9, P3(9.0, 4.5, 0.5), 300, 18, 8.0, { dy: 60 }), K(2.9, 5.6, P3(9.0, 4.5, 0.5), 290, 16, 7.2, { dy: 60 })];
const S3 = [K(5.5, 5.5, P3(5.5, 0.5, 0.32), 40, 7, 1.2, { dy: 60 }), K(5.5, 9.2, P3(5.5, 0.5, 0.32), 55, 7, 1.0, { dy: 60 })];
const S4 = [K(9.1, 9.1, P3(4.2, 9.3, 0.35), 20, 10, 2.8, { dy: 60 }), K(9.1, 11.4, P3(4.2, 9.3, 0.35), 35, 10, 2.4, { dy: 60 })];
const S5 = [K(11.3, 11.3, P3(4.2, 9.3, 0.3), 300, 14, 1.6, { dy: 60 }), K(11.3, 13.2, P3(4.2, 9.3, 0.3), 320, 14, 1.4, { dy: 60 })];
const S6 = [K(13.1, 13.1, P3(4.2, 9.3, 0.08), 180, 26, 0.9, { dy: 60 }), K(13.1, 15.5, P3(4.2, 9.3, 0.08), 165, 26, 0.8, { dy: 60 })];
const S7 = [K(15.4, 15.4, P3(10.6, 6.4, 0.5), 300, 9, 3.4, { dy: 60 }), K(15.4, 18.2, P3(10.6, 6.4, 0.5), 285, 9, 2.8, { dy: 60 })];
const S8 = [K(18.1, 18.1, P3(7.8, 7.4, 0.45), 300, 10, 3.4, { dy: 60 }), K(18.1, 21.0, P3(7.8, 7.4, 0.45), 292, 10, 3.0, { dy: 60 })];
const S9 = [K(20.9, 20.9, P3(9.53, 6.81, 1.1), 0, 6, 3.4, { dy: 60 }), K(20.9, 24.7, P3(9.53, 6.81, 1.1), 20, 6, 3.0, { dy: 60 })];
const S10 = [K(24.6, 24.6, P3(9.22, 6.92, 0.75), 0, 5, 1.6, { dy: 60 }), K(24.6, 27.3, P3(9.22, 6.92, 0.75), 15, 5, 1.4, { dy: 60 })];
const S11 = [K(27.2, 27.2, P3(8.92, 7.04, 0.78), 50, 7, 1.0, { dy: 60 }), K(27.2, 30.8, P3(8.92, 7.04, 0.78), 60, 7, 0.85, { dy: 60 })];
const S12 = [K(30.7, 30.7, P3(8.92, 7.04, 0.4), 300, 10, 1.4, { dy: 60 }), K(30.7, 32.4, P3(8.92, 7.04, 0.4), 290, 10, 1.3, { dy: 60 })];
const S13 = [K(32.3, 32.3, P3(8.92, 7.04, 0.5), 20, 8, 0.85, { dy: 60 }), K(32.3, 35.3, P3(8.92, 7.04, 0.5), 35, 8, 0.75, { dy: 60 })];
const S14 = [K(35.2, 35.2, P3(8.92, 7.04, 0.55), 60, 8, 1.0, { dy: 60 }), K(35.2, 38.7, P3(8.92, 7.04, 0.55), 70, 8, 0.9, { dy: 60 })];
const S15 = [K(38.6, 38.6, P3(9.53, 6.81, 1.3), 330, 4, 2.4, { dy: 60 }), K(38.6, 41.3, P3(9.53, 6.81, 1.3), 350, 4, 2.2, { dy: 60 })];
const S16 = [K(41.2, 41.2, P3(9.53, 6.81, 0.8), 280, 6, 1.9, { dy: 60 }), K(41.2, 44.9, P3(9.53, 6.81, 0.8), 290, 6, 1.7, { dy: 60 })];
const S17 = [K(44.8, 44.8, P3(8.92, 7.04, 0.7), 330, 7, 1.2, { dy: 60 }), K(44.8, 48.6, P3(8.92, 7.04, 0.7), 345, 7, 1.1, { dy: 60 })];
const S18 = [K(48.5, 48.5, P3(7.2, 7.4, 0.6), 75, 8, 1.5, { dy: 60 }), K(48.5, 52.5, P3(7.2, 7.4, 0.6), 85, 8, 1.4, { dy: 60 })];
const S19 = [K(52.4, 52.4, P3(5.5, 0.5, 0.3), 25, 8, 1.0, { dy: 60 }), K(52.4, 55.3, P3(5.5, 0.5, 0.3), 40, 8, 0.9, { dy: 60 })];
const S20 = [K(55.2, 55.2, P3(5.5, 0.5, 0.35), 25, 9, 1.2, { dy: 60 }), K(55.2, 58.1, P3(5.5, 0.5, 0.35), 45, 9, 1.1, { dy: 60 })];
const S21 = [K(58.0, 58.0, P3(6.2, 1.1, 0.8), 245, 12, 2.6, { dy: 60 }), K(58.0, 60.4, P3(7.0, 1.8, 0.9), 248, 12, 3.0, { dy: 60 }), K(58.0, 62.9, P3(7.8, 2.6, 1.0), 250, 12, 3.4, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('land', S2, { xin: 0 }), landShot('stiff', S3, { xin: 0 }), landShot('mourn', S4, { xin: 0 }), landShot('weep', S5, { xin: 0 }), landShot('bare', S6, { xin: 0 }), landShot('pitch', S7, { xin: 0 }), landShot('watch', S8, { xin: 0 }), landShot('pillar', S9, { xin: 0 }), landShot('face', S10, { xin: 0 }), landShot('friend', S11, { xin: 0 }), landShot('pray', S12, { xin: 0 }), landShot('favor', S13, { xin: 0 }), landShot('yours', S14, { xin: 0 }), landShot('answer', S15, { xin: 0 }), landShot('rest', S16, { xin: 0 }), landShot('said', S17, { xin: 0 }), landShot('goup', S18, { xin: 0 }), landShot('glory', S19, { xin: 0 }), landShot('cleft', S20, { xin: 0 }), landShot('back', S21, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.5, b: 2.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GO ON TO', 'THE PROMISED LAND'], a: 2.35, b: 3.95, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['I WILL NOT', 'GO WITH YOU'], a: 4.3, b: 5.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A STIFF-NECKED', 'PEOPLE'], a: 5.75, b: 7.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BAD NEWS'], a: 10.15, b: 11.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEY MOURNED'], a: 11.4, b: 12.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['NO ONE WORE', 'ORNAMENTS'], a: 12.5, b: 14.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A TENT', 'OUTSIDE THE CAMP'], a: 16.3, b: 18.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE TENT', 'OF MEETING'], a: 18.1, b: 19.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE CLOUD', 'CAME DOWN'], a: 20.95, b: 22.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AT ITS ENTRANCE'], a: 22.4, b: 23.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'SPOKE TO MOSES'], a: 24.75, b: 26.15, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FACE TO FACE'], a: 26.2, b: 27.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AS TO', 'A FRIEND'], a: 27.5, b: 29.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOSES PRAYED'], a: 30.85, b: 31.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IF I HAVE', 'FOUND FAVOR'], a: 32.4, b: 34.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SHOW ME', 'YOUR WAYS'], a: 34.05, b: 35.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THIS PEOPLE', 'IS YOURS'], a: 36.0, b: 37.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'ANSWERED'], a: 39.05, b: 40.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MY PRESENCE', 'WILL GO WITH YOU'], a: 40.6, b: 42.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['I WILL GIVE', 'YOU REST'], a: 42.25, b: 43.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['YOUR PRESENCE'], a: 46.75, b: 47.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['DOES NOT GO', 'WITH US'], a: 47.6, b: 48.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['DO NOT MAKE US', 'GO UP FROM HERE'], a: 48.85, b: 50.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SHOW ME', 'YOUR GLORY'], a: 53.9, b: 55.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['YOU CANNOT', 'SEE MY FACE'], a: 56.4, b: 57.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['YOU WILL', 'SEE MY BACK'], a: 57.85, b: 59.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MOSES DID NOT', 'ASK FOR THE LAND'], a: 62.45, b: 64.6, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE ASKED THAT', 'GOD GO WITH THEM'], a: 64.95, b: 67.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['WITHOUT', "GOD'S PRESENCE"], a: 67.25, b: 68.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EVEN THE', 'PROMISED LAND'], a: 69.15, b: 70.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT WORTH', 'ENTERING'], a: 70.7, b: 71.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WE PRAY FOR', 'OUTCOMES'], a: 72.45, b: 74.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOSES PRAYED', 'FOR GOD HIMSELF'], a: 74.65, b: 76.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ASK FOR HIS', 'PRESENCE FIRST'], a: 78.05, b: 79.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE HAS', 'PROMISED REST'], a: 80.0, b: 81.5, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 83', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 33', 0.7, 2.1], ['EXODUS 33', 2.55, 3.95], ['EXODUS 33', 4.5, 5.6], ['EXODUS 33', 5.95, 7.7], ['EXODUS 33', 10.35, 11.2], ['EXODUS 33', 11.6, 12.4], ['EXODUS 33', 12.7, 14.0], ['EXODUS 33', 16.5, 18.1], ['EXODUS 33', 18.3, 19.5], ['EXODUS 33', 21.15, 22.4], ['EXODUS 33', 22.6, 23.3], ['EXODUS 33', 24.95, 26.15], ['EXODUS 33', 26.4, 27.3], ['EXODUS 33', 27.7, 29.1], ['EXODUS 33', 31.05, 31.95], ['EXODUS 33', 32.6, 34.0], ['EXODUS 33', 34.25, 35.3], ['EXODUS 33', 36.2, 37.5], ['EXODUS 33', 39.25, 40.2], ['EXODUS 33', 40.8, 42.2], ['EXODUS 33', 42.45, 43.6], ['EXODUS 33', 46.95, 47.55], ['EXODUS 33', 47.8, 48.8], ['EXODUS 33', 49.05, 50.8], ['EXODUS 33', 54.1, 55.1], ['EXODUS 33', 56.6, 57.8], ['EXODUS 33', 58.05, 59.2]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 33', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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


