// The Living Word Films, Episode 112 - Leviticus 22. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world112.js';
import { makeReflect, RT } from './reflect112.js';
import { makeEnding, endingReady, drawEnding } from './end112.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs112.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.45, a2 9.9, b1 19.2, b2 29.2, c1 36.6, c2 44.3, d1 49.6, d2 54.4, h1 62.0, h2 68.0, h3 73.4, h4 80.6, i 85.2
// phases of the world: Leviticus 22, see data112.py
const S1 = [K(0.0, 0.0, P3(3.9, 10.0, 0.5), -10, 18, 3.6, { dy: 80 }), K(0.0, 2.3, P3(3.8, 10.0, 0.5), -6, 14, 2.9, { dy: 80 })];
const S2 = [K(2.2, 2.2, P3(4.0, 10.75, 0.33), -38, 12, 1.55, { dy: 80 }), K(2.2, 3.8, P3(4.0, 10.75, 0.33), -34, 12, 1.35, { dy: 80 })];
const S3 = [K(3.7, 3.7, P3(4.1, 10.3, 0.3), -25, 18, 1.0, { dy: 80 }), K(3.7, 6.2, P3(4.1, 10.3, 0.3), -20, 18, 0.82, { dy: 80 })];
const S4 = [K(6.1, 6.1, P3(3.8, 9.6, 0.5), -14, 12, 2.3, { dy: 80 }), K(6.1, 9.9, P3(3.8, 9.6, 0.5), -8, 12, 1.9, { dy: 80 })];
const S5 = [K(9.8, 9.8, P3(2.9, 10.6, 0.35), -12, 8, 1.25, { dy: 80 }), K(9.8, 11.9, P3(2.9, 10.6, 0.35), -8, 8, 1.05, { dy: 80 })];
const S6 = [K(11.8, 11.8, P3(3.5, 10.4, 0.33), -42, 14, 1.5, { dy: 80 }), K(11.8, 13.4, P3(3.5, 10.4, 0.33), -38, 14, 1.3, { dy: 80 })];
const S7 = [K(13.3, 13.3, P3(4.22, 9.68, 0.28), -70, 18, 0.95, { dy: 80 }), K(13.3, 14.7, P3(4.22, 9.68, 0.28), -64, 18, 0.82, { dy: 80 })];
const S8 = [K(14.6, 14.6, P3(3.9, 10.1, 0.55), 32, 10, 2.8, { dy: 80 }), K(14.6, 16.3, P3(3.9, 10.1, 0.55), 26, 15, 3.1, { dy: 80 })];
const S9 = [K(16.2, 16.2, P3(5.3, 11.1, 0.25), -26, 22, 1.55, { dy: 80 }), K(16.2, 19.1, P3(5.3, 11.1, 0.25), -22, 22, 1.35, { dy: 80 })];
const S10 = [K(19.0, 19.0, P3(3.6, 12.6, 0.35), -15, 14, 1.45, { dy: 80 }), K(19.0, 21.4, P3(3.6, 12.6, 0.35), -10, 14, 1.25, { dy: 80 })];
const S11 = [K(21.3, 21.3, P3(6.4, 12.2, 0.33), -30, 14, 1.6, { dy: 80 }), K(21.3, 24.5, P3(5.75, 11.7, 0.33), -26, 14, 1.45, { dy: 80 })];
const S12 = [K(24.4, 24.4, P3(5.3, 11.05, 0.22), -20, 26, 1.45, { dy: 80 }), K(24.4, 26.5, P3(5.3, 11.05, 0.22), -14, 26, 1.25, { dy: 80 })];
const S13 = [K(26.4, 26.4, P3(5.15, 11.15, 0.25), 8, 22, 1.45, { dy: 80 }), K(26.4, 29.0, P3(5.15, 11.15, 0.25), 4, 22, 1.25, { dy: 80 })];
const S14 = [K(28.9, 28.9, P3(3.45, 12.0, 0.3), -30, 14, 1.5, { dy: 80 }), K(28.9, 32.0, P3(3.55, 11.4, 0.3), -30, 14, 1.25, { dy: 80 })];
const S15 = [K(31.9, 31.9, P3(3.55, 11.35, 0.22), -8, 16, 1.45, { dy: 80 }), K(31.9, 36.5, P3(3.55, 11.35, 0.22), -2, 16, 1.2, { dy: 80 })];
const S16 = [K(36.4, 36.4, P3(1.7, 11.1, 0.15), 15, 22, 1.25, { dy: 80 }), K(36.4, 39.4, P3(1.7, 11.1, 0.15), 10, 22, 1.05, { dy: 80 })];
const S17 = [K(39.3, 39.3, P3(1.6, 11.1, 0.12), -22, 16, 0.85, { dy: 80 }), K(39.3, 41.4, P3(1.6, 11.1, 0.12), -18, 16, 0.7, { dy: 80 })];
const S18 = [K(41.3, 41.3, P3(4.25, 10.5, 0.3), -28, 14, 1.15, { dy: 80 }), K(41.3, 44.2, P3(4.25, 10.5, 0.3), -22, 14, 0.95, { dy: 80 })];
const S19 = [K(44.1, 44.1, P3(1.7, 11.1, 0.15), -34, 20, 1.3, { dy: 80 }), K(44.1, 47.0, P3(1.7, 11.1, 0.15), -30, 20, 1.1, { dy: 80 })];
const S20 = [K(46.9, 46.9, P3(1.8, 11.25, 0.12), 34, 18, 0.95, { dy: 80 }), K(46.9, 49.5, P3(1.8, 11.25, 0.12), 30, 18, 0.8, { dy: 80 })];
const S21 = [K(49.4, 49.4, P3(2.55, 10.8, 0.4), 22, 8, 1.4, { dy: 80 }), K(49.4, 51.1, P3(2.55, 10.8, 0.4), 18, 8, 1.15, { dy: 80 })];
const S22 = [K(51.0, 51.0, P3(3.9, 9.3, 0.5), -14, 10, 2.2, { dy: 80 }), K(51.0, 54.3, P3(3.9, 9.3, 0.5), -8, 12, 1.8, { dy: 80 })];
const S23 = [K(54.2, 54.2, P3(3.8, 10.4, 0.45), -8, 8, 2.3, { dy: 80 }), K(54.2, 58.7, P3(3.8, 10.4, 0.45), -4, 8, 2.0, { dy: 80 })];
const S24 = [K(58.6, 58.6, P3(4.0, 11.9, 0.5), -16, 21, 2.6, { dy: 80 }), K(58.6, 62.9, P3(4.0, 10.4, 0.4), -22, 30, 4.6, { dy: 80 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('camp', S1, { xin: 0 }), landShot('moses', S2, { xin: 0 }), landShot('offer', S3, { xin: 0 }), landShot('name', S4, { xin: 0 }), landShot('unclean', S5, { xin: 0 }), landShot('food', S6, { xin: 0 }), landShot('bathe', S7, { xin: 0 }), landShot('sunset', S8, { xin: 0 }), landShot('eat', S9, { xin: 0 }), landShot('outsider', S10, { xin: 0 }), landShot('daughter', S11, { xin: 0 }), landShot('welcome', S12, { xin: 0 }), landShot('again', S13, { xin: 0 }), landShot('lamb', S14, { xin: 0 }), landShot('blemish', S15, { xin: 0 }), landShot('newborn', S16, { xin: 0 }), landShot('seven', S17, { xin: 0 }), landShot('eighth', S18, { xin: 0 }), landShot('ox', S19, { xin: 0 }), landShot('sheep', S20, { xin: 0 }), landShot('keep', S21, { xin: 0 }), landShot('holy', S22, { xin: 0 }), landShot('makes', S23, { xin: 0 }), landShot('end', S24, { xin: 0 }),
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
  { l: ['AARON AND', 'HIS SONS'], a: 2.4, b: 3.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TREAT THE', 'SACRED OFFERINGS', 'WITH CARE'], a: 3.8, b: 6.0, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['DO NOT PROFANE', 'MY HOLY', 'NAME'], a: 6.9, b: 9.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['AN UNCLEAN', 'PRIEST'], a: 10.0, b: 11.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MAY NOT EAT', 'THE SACRED FOOD'], a: 11.1, b: 13.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE BATHES'], a: 13.4, b: 14.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AT SUNSET', 'HE IS CLEAN'], a: 14.75, b: 16.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND MAY EAT:', 'IT IS HIS FOOD'], a: 16.4, b: 18.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['NO OUTSIDER', 'MAY EAT IT'], a: 19.25, b: 21.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["A PRIEST'S", 'DAUGHTER'], a: 21.45, b: 22.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WIDOWED OR', 'DIVORCED,', 'CHILDLESS'], a: 22.8, b: 25.4, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['BACK IN HER', "FATHER'S HOUSE"], a: 25.65, b: 27.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MAY EAT', 'AGAIN'], a: 27.6, b: 28.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['EVERY ANIMAL', 'OFFERED'], a: 29.25, b: 30.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WITHOUT', 'BLEMISH'], a: 30.85, b: 32.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['NOTHING BLIND,', 'LAME OR', 'MAIMED'], a: 32.35, b: 35.9, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['A NEWBORN', 'CALF, LAMB', 'OR KID'], a: 36.75, b: 39.2, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['SEVEN DAYS', 'WITH ITS', 'MOTHER'], a: 39.5, b: 41.25, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['FROM THE', 'EIGHTH DAY'], a: 41.45, b: 44.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NOT THE', 'SAME DAY'], a: 44.35, b: 46.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AN OX OR SHEEP', 'AND ITS YOUNG'], a: 46.95, b: 49.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['KEEP MY', 'COMMANDMENTS'], a: 49.65, b: 50.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['DO NOT PROFANE', 'MY HOLY NAME'], a: 51.15, b: 53.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['I AM THE LORD', 'WHO MAKES', 'YOU HOLY'], a: 54.45, b: 56.7, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['WHO BROUGHT YOU', 'FROM EGYPT', 'TO BE YOUR GOD'], a: 56.9, b: 60.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['WITHOUT', 'BLEMISH'], a: 62.1, b: 64.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT THE ONE', 'NOBODY WANTED'], a: 65.0, b: 66.9, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['WHAT WE GIVE', 'SHOWS WHAT', 'THEY ARE WORTH'], a: 68.05, b: 71.0, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['MAYBE GOD', 'GETS YOUR', 'LEFTOVERS'], a: 73.45, b: 75.4, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE TIRED MINUTE,', 'THE SPARE COIN'], a: 75.7, b: 79.3, y: 330, size: 84, glow: 1, maxW: 980 },
  { l: ['GIVE HIM', 'YOUR BEST'], a: 80.65, b: 81.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT WHAT', 'IS LEFT'], a: 82.0, b: 83.9, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 112', .5, 1.55, 252, { size: 28, track: 7 });
  [['LEVITICUS 22', 0.7, 1.95], ['LEVITICUS 22', 2.6, 3.6], ['LEVITICUS 22', 4.0, 6.0], ['LEVITICUS 22', 7.1, 9.7], ['LEVITICUS 22', 10.2, 11.0], ['LEVITICUS 22', 11.3, 13.0], ['LEVITICUS 22', 13.6, 14.5], ['LEVITICUS 22', 14.95, 16.15], ['LEVITICUS 22', 16.6, 18.8], ['LEVITICUS 22', 19.45, 21.1], ['LEVITICUS 22', 21.65, 22.65], ['LEVITICUS 22', 23.0, 25.4], ['LEVITICUS 22', 25.85, 27.4], ['LEVITICUS 22', 27.8, 28.8], ['LEVITICUS 22', 29.45, 30.7], ['LEVITICUS 22', 31.05, 32.2], ['LEVITICUS 22', 32.55, 35.9], ['LEVITICUS 22', 36.95, 39.2], ['LEVITICUS 22', 39.7, 41.25], ['LEVITICUS 22', 41.65, 44.0], ['LEVITICUS 22', 44.55, 46.8], ['LEVITICUS 22', 47.15, 49.2], ['LEVITICUS 22', 49.85, 50.95], ['LEVITICUS 22', 51.35, 53.9], ['LEVITICUS 22', 54.65, 56.7], ['LEVITICUS 22', 57.1, 60.3]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 22', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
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


