// The Living Word Films, Episode 73 - Exodus 23. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world73.js';
import { makeReflect, RT } from './reflect73.js';
import { makeEnding, endingReady, drawEnding } from './end73.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs73.js';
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
const SHAKE = t => [0, 0];   // the laws are given calmly: no camera shake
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 8.2, b1 14.6, b2 23.9, c1 31.5, c2 40.0, d1 48.2, d2 55.8, h1 63.3, h2 70.2, h3 74.4, h4 80.6, i 85.3
// phases of the world: 0-7.6 the laws go on: do not repeat a false report, do not follow the crowd in doing wrong (23:1-2) | 7.6-14.0 justice for the poor in court, no bribe (23:3,6,8) | 14.0-23.6 the enemy's ox or donkey that wanders is brought back, the one collapsed under its load is helped (23:4-5) | 23.6-31.2 the foreigner is not oppressed, for Israel was a foreigner in Egypt (23:9) | 31.2-39.8 six years sow and harvest, the seventh the land lies fallow for the poor (23:10-11) | 39.8-46.3 six days work, the seventh rest for animals, servants and foreigners (23:12) | 46.3-55.4 three pilgrim feasts a year: Unleavened Bread, the harvest, the Ingathering (23:14-16) | 55.4-62.9 the LORD sends an angel before Israel to guard them on the way; listen to him (23:20-21): the same light on all of them
const S1 = [K(0.0, 0.0, P3(8.0, 6.4, 0.5), 270, 10, 3.5, { dy: 60 }), K(0.0, 2.0, P3(8.2, 6.4, 0.5), 262, 8, 3.1, { dy: 60 })];
const S2 = [K(1.9, 1.9, P3(6.25, 7.5, 0.45), 0, 5, 2.1, { dy: 60 }), K(1.9, 3.9, P3(6.4, 7.5, 0.45), 8, 5, 1.9, { dy: 60 })];
const S3 = [K(3.8, 3.8, P3(6.3, 7.6, 0.35), 0, 6, 2.3, { dy: 60 }), K(3.8, 7.7, P3(6.3, 7.6, 0.35), 8, 6, 2.1, { dy: 60 })];
const S4 = [K(7.6, 7.6, P3(-3.85, 4.3, 0.4), 350, 5, 1.8, { dy: -60 }), K(7.6, 11.0, P3(-3.85, 4.3, 0.4), 356, 5, 1.6, { dy: -60 })];
const S5 = [K(10.9, 10.9, P3(-4.0, 4.1, 0.5), 20, 4, 1.7, { dy: 60 }), K(10.9, 14.1, P3(-4.0, 4.1, 0.5), 12, 4, 1.4, { dy: 60 })];
const S6 = [K(14.0, 14.0, P3(-3.2, 4.4, 0.3), 15, 8, 3.1, { dy: -60 }), K(14.0, 17.5, P3(-3.3, 4.4, 0.3), 25, 8, 2.7, { dy: -60 })];
const S7 = [K(17.4, 17.4, P3(-3.2, 4.3, 0.35), 350, 6, 2.4, { dy: -60 }), K(17.4, 19.4, P3(-2.9, 4.3, 0.35), 355, 6, 2.1, { dy: -60 })];
const S8 = [K(19.3, 19.3, P3(-2.55, 4.55, 0.25), 340, 9, 2.0, { dy: -60 }), K(19.3, 23.7, P3(-2.55, 4.55, 0.3), 352, 8, 2.3, { dy: -60 })];
const S9 = [K(23.6, 23.6, P3(8.7, 9.6, 0.4), 125, 8, 2.3, { dy: 60 }), K(23.6, 27.1, P3(8.7, 9.6, 0.4), 140, 8, 2.0, { dy: 60 })];
const S10 = [K(27.0, 27.0, P3(8.6, 9.8, 0.45), 150, 8, 2.2, { dy: 60 }), K(27.0, 31.3, P3(8.6, 9.8, 0.45), 165, 8, 1.9, { dy: 60 })];
const S11 = [K(31.2, 31.2, P3(-7.0, 9.1, 0.3), 25, 14, 2.1, { dy: 60 }), K(31.2, 34.0, P3(-5.5, 9.1, 0.3), 35, 12, 1.9, { dy: 60 })];
const S12 = [K(33.9, 33.9, P3(-4.5, 9.4, 0.22), 45, 14, 2.3, { dy: 60 }), K(33.9, 36.6, P3(-4.7, 9.4, 0.22), 55, 14, 2.0, { dy: 60 })];
const S13 = [K(36.5, 36.5, P3(-5.4, 9.7, 0.3), 12, 12, 2.7, { dy: 60 }), K(36.5, 39.9, P3(-5.4, 9.7, 0.3), 5, 12, 2.3, { dy: 60 })];
const S14 = [K(39.8, 39.8, P3(-4.2, 4.5, 0.4), 352, 6, 2.7, { dy: -60 }), K(39.8, 42.5, P3(-4.0, 4.5, 0.4), 358, 6, 2.4, { dy: -60 })];
const S15 = [K(42.4, 42.4, P3(-2.95, 4.5, 0.3), 352, 4, 2.4, { dy: -60 }), K(42.4, 44.0, P3(-3.9, 4.45, 0.3), 355, 4, 2.1, { dy: -60 }), K(42.4, 46.4, P3(-4.9, 4.4, 0.3), 360, 4, 1.9, { dy: -60 })];
const S16 = [K(46.3, 46.3, P3(4.7, 7.8, 0.4), 348, 7, 2.7, { dy: 60 }), K(46.3, 51.0, P3(6.9, 7.4, 0.4), 355, 7, 2.5, { dy: 60 })];
const S17 = [K(50.9, 50.9, P3(5.9, 7.55, 0.25), 0, 14, 1.9, { dy: 60 }), K(50.9, 52.1, P3(6.7, 7.55, 0.25), 0, 14, 1.9, { dy: 60 }), K(50.9, 53.1, P3(7.6, 7.55, 0.3), 3, 14, 1.9, { dy: 60 }), K(50.9, 55.5, P3(8.0, 7.55, 0.3), 5, 14, 2.1, { dy: 60 })];
const S18 = [K(55.4, 55.4, P3(7.7, 6.8, 0.95), 298, 6, 3.3, { dy: 60 }), K(55.4, 59.9, P3(7.9, 6.8, 1.0), 290, 6, 3.1, { dy: 60 })];
const S19 = [K(59.8, 59.8, P3(7.2, 7.0, 0.9), 270, 10, 4.6, { dy: 60 }), K(59.8, 62.9, P3(8.4, 6.9, 1.2), 258, 22, 5.8, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hall', S1, { xin: 0 }), landShot('report', S2, { xin: 0 }), landShot('crowd', S3, { xin: 0 }), landShot('court', S4, { xin: 0 }), landShot('bribe', S5, { xin: 0 }), landShot('stray', S6, { xin: 0 }), landShot('return', S7, { xin: 0 }), landShot('fallen', S8, { xin: 0 }), landShot('stranger', S9, { xin: 0 }), landShot('egypt', S10, { xin: 0 }), landShot('harvest', S11, { xin: 0 }), landShot('fallow', S12, { xin: 0 }), landShot('gleaning', S13, { xin: 0 }), landShot('work', S14, { xin: 0 }), landShot('rest', S15, { xin: 0 }), landShot('pilgrims', S16, { xin: 0 }), landShot('feasts', S17, { xin: 0 }), landShot('angel', S18, { xin: 0 }), landShot('follow', S19, { xin: 0 }),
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
  { l: ['THE LAWS GO ON'], a: 0.45, b: 1.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A FALSE', 'REPORT'], a: 2.35, b: 3.62, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NOT WITH', 'THE CROWD'], a: 4.1, b: 5.25, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['IN DOING', 'WRONG'], a: 5.4, b: 6.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT', 'TWIST JUSTICE'], a: 8.35, b: 9.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AGAINST', 'THE POOR'], a: 9.55, b: 10.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['IN COURT'], a: 10.45, b: 11.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NEVER TAKE', 'A BRIBE'], a: 11.4, b: 12.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["YOUR ENEMY'S", 'OX OR DONKEY'], a: 15.25, b: 16.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WANDERING'], a: 17.0, b: 17.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BRING IT', 'BACK'], a: 17.95, b: 18.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['COLLAPSED', 'UNDER ITS LOAD'], a: 19.55, b: 20.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HELP', 'LIFT IT'], a: 21.1, b: 22.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['DO NOT OPPRESS', 'A FOREIGNER'], a: 24.35, b: 25.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU KNOW', 'WHAT IT IS'], a: 25.95, b: 27.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['YOU WERE', 'FOREIGNERS'], a: 27.55, b: 28.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN EGYPT'], a: 28.7, b: 29.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SOW AND', 'HARVEST'], a: 31.55, b: 32.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SIX YEARS'], a: 32.6, b: 33.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE SEVENTH', 'YEAR'], a: 34.0, b: 34.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LET THE LAND', 'LIE FALLOW'], a: 34.9, b: 36.35, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SO THE POOR', 'MAY EAT'], a: 36.5, b: 38.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WORK', 'SIX DAYS'], a: 40.05, b: 40.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['REST ON', 'THE SEVENTH'], a: 41.15, b: 42.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ANIMALS'], a: 42.95, b: 43.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SERVANTS'], a: 43.78, b: 44.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOREIGNERS'], a: 44.45, b: 45.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['REFRESHED'], a: 45.35, b: 46.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THREE TIMES', 'A YEAR'], a: 48.25, b: 49.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A PILGRIM', 'FEAST'], a: 49.5, b: 50.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['UNLEAVENED', 'BREAD'], a: 51.0, b: 51.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE HARVEST'], a: 52.1, b: 52.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE', 'INGATHERING'], a: 53.1, b: 54.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'SAYS'], a: 55.95, b: 56.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AN ANGEL', 'BEFORE YOU'], a: 57.25, b: 58.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO GUARD YOU', 'ON THE WAY'], a: 59.0, b: 60.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['LISTEN', 'TO HIM'], a: 60.65, b: 62.35, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ["GOD'S LAW"], a: 63.35, b: 64.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HONESTY', 'WHEN IT COSTS YOU'], a: 64.55, b: 65.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AND KINDNESS'], a: 66.35, b: 67.05, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EVEN TO', 'AN ENEMY'], a: 67.1, b: 68.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['DO NOT FOLLOW', 'THE CROWD'], a: 70.3, b: 71.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['IN DOING', 'WRONG'], a: 71.6, b: 73.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE CROWD', 'TODAY'], a: 74.5, b: 75.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A GROUP CHAT'], a: 75.7, b: 76.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A TEAM'], a: 76.8, b: 77.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A WORKPLACE'], a: 77.65, b: 78.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['STAY HONEST'], a: 80.65, b: 81.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['STAY KIND'], a: 81.4, b: 82.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TAKE YOUR', 'DAY OF REST'], a: 82.55, b: 84.5, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 73', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 23', 0.65, 1.5], ['EXODUS 23', 2.55, 3.62], ['EXODUS 23', 4.3, 5.25], ['EXODUS 23', 5.6, 6.45], ['EXODUS 23', 8.55, 9.5], ['EXODUS 23', 9.75, 10.4], ['EXODUS 23', 10.65, 11.2], ['EXODUS 23', 11.6, 12.9], ['EXODUS 23', 15.45, 16.9], ['EXODUS 23', 17.2, 17.7], ['EXODUS 23', 18.15, 18.7], ['EXODUS 23', 19.75, 20.95], ['EXODUS 23', 21.3, 22.4], ['EXODUS 23', 24.55, 25.5], ['EXODUS 23', 26.15, 27.4], ['EXODUS 23', 27.75, 28.65], ['EXODUS 23', 28.9, 29.8], ['EXODUS 23', 31.75, 32.5], ['EXODUS 23', 32.8, 33.45], ['EXODUS 23', 34.2, 34.8], ['EXODUS 23', 35.1, 36.35], ['EXODUS 23', 36.7, 38.0], ['EXODUS 23', 40.25, 40.95], ['EXODUS 23', 41.35, 42.3], ['EXODUS 23', 43.15, 43.7], ['EXODUS 23', 43.98, 44.3], ['EXODUS 23', 44.65, 45.0], ['EXODUS 23', 45.55, 46.15], ['EXODUS 23', 48.45, 49.15], ['EXODUS 23', 49.7, 50.5], ['EXODUS 23', 51.2, 51.95], ['EXODUS 23', 52.3, 52.8], ['EXODUS 23', 53.3, 54.6], ['EXODUS 23', 56.15, 56.6], ['EXODUS 23', 57.45, 58.75], ['EXODUS 23', 59.2, 60.2], ['EXODUS 23', 60.85, 62.35]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 23', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


