// The Living Word Films, Episode 82 - Exodus 32. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world82.js';
import { makeReflect, RT } from './reflect82.js';
import { makeEnding, endingReady, drawEnding } from './end82.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs82.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.4, b1 15.35, b2 22.05, c1 30.8, c2 37.9, d1 44.6, d2 51.4, h1 62.4, h2 67.0, h3 71.5, h4 78.0, i 85.4
// phases of the world: 0-2.9 Moses is long on the mountain, in the cloud (32:1) | 2.9-7.3 the people gather round Aaron: make us a god (32:1) | 7.3-9.3 the gold earrings are collected (32:2-3) | 9.3-10.35 Aaron shapes a calf (32:4) | 10.35-13.15 these are your gods, Israel (32:4) | 13.15-15.3 they rise up to revel (32:6) | 15.3-26.45 on the mountain: the LORD says they have acted corruptly, let me alone (32:7-10); Moses pleads, remember Abraham, Isaac and Israel (32:11-13) | 26.45-30.7 the LORD changes his mind (32:14) | 30.7-35.4 Moses comes down with the tablets and sees the calf and the dancing (32:15-19) | 35.4-37.75 he throws the tablets down and breaks them (32:19) | 37.75-40.5 he burns the calf and grinds it to powder (32:20) | 40.5-44.45 whoever is for the LORD, come to me (32:26) | 44.45-50.55 the Levites gather to him; about three thousand died that day (32:26-28) | 50.55-58.7 the next day Moses goes back up and pleads: forgive them, or blot me out of your book; my angel will go before you (32:30-34) | 58.7-62.9 the people go on behind the light
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 3.0, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.9, 2.9, P3(8.6, 5.3, 0.3), 70, 8, 2.4, { dy: 60 }), K(2.9, 7.4, P3(8.6, 5.2, 0.32), 60, 8, 2.0, { dy: 60 })];
const S3 = [K(7.3, 7.3, P3(8.6, 5.5, 0.2), 45, 18, 1.2, { dy: 60 }), K(7.3, 9.4, P3(8.6, 5.5, 0.2), 35, 20, 1.0, { dy: 60 })];
const S4 = [K(9.3, 9.3, P3(8.6, 5.6, 0.28), 30, 12, 1.3, { dy: 60 }), K(9.3, 10.45, P3(8.6, 5.6, 0.28), 20, 10, 1.1, { dy: 60 })];
const S5 = [K(10.35, 10.35, P3(8.6, 5.6, 0.3), 80, 8, 2.0, { dy: 60 }), K(10.35, 13.25, P3(8.6, 5.6, 0.3), 70, 8, 1.8, { dy: 60 })];
const S6 = [K(13.15, 13.15, P3(8.6, 5.6, 0.3), 20, 30, 2.6, { dy: 60 }), K(13.15, 15.4, P3(8.6, 5.6, 0.3), 60, 26, 2.4, { dy: 60 })];
const S7 = [K(15.3, 15.3, P3(5.5, 0.5, 0.3), 50, 8, 1.1, { dy: 60 }), K(15.3, 18.1, P3(5.5, 0.5, 0.3), 68, 8, 0.95, { dy: 60 })];
const S8 = [K(18.0, 18.0, P3(5.5, 0.5, 0.32), 66, 6, 0.95, { dy: 60 }), K(18.0, 22.05, P3(5.5, 0.5, 0.32), 76, 6, 0.8, { dy: 60 })];
const S9 = [K(21.95, 21.95, P3(5.5, 0.5, 0.28), 42, 9, 0.85, { dy: 60 }), K(21.95, 26.55, P3(5.5, 0.5, 0.28), 60, 9, 0.72, { dy: 60 })];
const S10 = [K(26.45, 26.45, P3(5.5, 0.5, 0.3), 62, 9, 1.0, { dy: 60 }), K(26.45, 30.8, P3(5.5, 0.5, 0.3), 46, 9, 1.18, { dy: 60 })];
const S11 = [K(30.7, 30.7, P3(5.14, 0.82, 0.3), 330, 20, 1.3, { dy: 60 }), K(30.7, 31.2, P3(4.87, 1.06, 0.3), 330, 20, 1.3, { dy: 60 }), K(30.7, 31.65, P3(4.6, 1.3, 0.3), 330, 20, 1.3, { dy: 60 }), K(30.7, 32.4, P3(5.0, 1.6, 0.3), 330, 20, 1.3, { dy: 60 }), K(30.7, 33.05, P3(5.4, 1.9, 0.3), 330, 20, 1.3, { dy: 60 })];
const S12 = [K(32.95, 32.95, P3(7.5, 5.0, 0.55), 280, 5, 2.8, { dy: 60 }), K(32.95, 35.5, P3(7.5, 5.0, 0.55), 280, 5, 2.4, { dy: 60 })];
const S13 = [K(35.4, 35.4, P3(6.9, 4.9, 0.5), 100, 14, 1.5, { dy: 60 }), K(35.4, 37.85, P3(6.9, 4.9, 0.5), 100, 14, 1.35, { dy: 60 })];
const S14 = [K(37.75, 37.75, P3(8.1, 5.8, 0.35), 300, 10, 1.4, { dy: 60 }), K(37.75, 39.15, P3(8.1, 5.8, 0.35), 300, 10, 1.4, { dy: 60 })];
const S15 = [K(39.05, 39.05, P3(8.6, 5.6, 0.12), 330, 25, 0.9, { dy: 60 }), K(39.05, 40.6, P3(8.6, 5.6, 0.12), 330, 25, 0.8, { dy: 60 })];
const S16 = [K(40.5, 40.5, P3(7.7, 5.95, 0.4), 20, 6, 1.1, { dy: 60 }), K(40.5, 44.55, P3(7.7, 5.95, 0.4), 20, 6, 1.1, { dy: 60 })];
const S17 = [K(44.45, 44.45, P3(7.7, 6.0, 0.3), 40, 14, 2.0, { dy: 60 }), K(44.45, 46.65, P3(7.7, 6.0, 0.3), 40, 14, 1.7, { dy: 60 })];
const S18 = [K(46.55, 46.55, P3(7.7, 6.0, 0.3), 100, 20, 4.0, { dy: 60 }), K(46.55, 50.65, P3(7.7, 6.0, 0.3), 100, 20, 3.6, { dy: 60 })];
const S19 = [K(50.55, 50.55, P3(5.2, 3.8, 0.35), 330, 14, 1.6, { dy: 60 }), K(50.55, 53.0, P3(5.2, 3.0, 0.35), 330, 14, 1.6, { dy: 60 })];
const S20 = [K(52.9, 52.9, P3(5.5, 0.5, 0.25), 52, 8, 0.85, { dy: 60 }), K(52.9, 55.65, P3(5.5, 0.5, 0.25), 66, 8, 0.72, { dy: 60 })];
const S21 = [K(55.55, 55.55, P3(6.5, 2.5, 1.5), 0, 6, 6.5, { dy: 60 }), K(55.55, 58.8, P3(6.5, 2.5, 1.5), 0, 6, 6.5, { dy: 60 })];
const S22 = [K(58.7, 58.7, P3(5.8, 5.4, 0.6), 270, 6, 2.6, { dy: 60 }), K(58.7, 60.0, P3(7.2, 5.4, 0.6), 270, 6, 2.6, { dy: 60 }), K(58.7, 61.5, P3(8.4, 5.4, 0.6), 268, 6, 2.6, { dy: 60 }), K(58.7, 62.9, P3(9.4, 5.4, 0.6), 266, 6, 2.6, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('people', S2, { xin: 0 }), landShot('gold', S3, { xin: 0 }), landShot('calf', S4, { xin: 0 }), landShot('cry', S5, { xin: 0 }), landShot('revel', S6, { xin: 0 }), landShot('lord', S7, { xin: 0 }), landShot('anger', S8, { xin: 0 }), landShot('plead', S9, { xin: 0 }), landShot('mind', S10, { xin: 0 }), landShot('descend', S11, { xin: 0 }), landShot('sees', S12, { xin: 0 }), landShot('throw', S13, { xin: 0 }), landShot('burn', S14, { xin: 0 }), landShot('powder', S15, { xin: 0 }), landShot('call', S16, { xin: 0 }), landShot('levites', S17, { xin: 0 }), landShot('dusk', S18, { xin: 0 }), landShot('up', S19, { xin: 0 }), landShot('pleads', S20, { xin: 0 }), landShot('angel', S21, { xin: 0 }), landShot('ahead', S22, { xin: 0 }),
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
  { l: ['MOSES'], a: 0.5, b: 1.05, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SO LONG ON', 'THE MOUNTAIN'], a: 1.1, b: 2.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE PEOPLE'], a: 2.95, b: 3.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON'], a: 3.8, b: 4.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['MAKE US', 'A GOD'], a: 4.9, b: 6.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['GOLD EARRINGS'], a: 8.2, b: 9.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A CALF'], a: 9.35, b: 10.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THEY CRIED'], a: 10.35, b: 11.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THESE ARE', 'YOUR GODS'], a: 11.5, b: 13.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEY ROSE UP', 'TO REVEL'], a: 13.2, b: 15.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD'], a: 15.45, b: 16.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEY HAVE', 'ACTED CORRUPTLY'], a: 16.2, b: 17.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LET ME ALONE'], a: 18.25, b: 19.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MY ANGER', 'MAY BURN'], a: 19.45, b: 21.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MOSES', 'PLEADED'], a: 22.1, b: 23.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['REMEMBER'], a: 23.15, b: 23.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ABRAHAM'], a: 23.95, b: 24.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ISAAC'], a: 24.9, b: 25.55, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ISRAEL'], a: 25.65, b: 26.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'CHANGED HIS MIND'], a: 26.9, b: 28.55, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE THREATENED', 'PUNISHMENT'], a: 28.65, b: 29.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOSES COMES', 'DOWN'], a: 30.85, b: 32.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE TABLETS'], a: 32.15, b: 33.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE CALF', 'AND DANCING'], a: 33.4, b: 35.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE THREW', 'THEM DOWN'], a: 35.4, b: 36.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BROKE THEM'], a: 36.45, b: 37.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE BURNED', 'THE CALF'], a: 37.95, b: 38.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['GROUND TO', 'POWDER'], a: 39.0, b: 40.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE CALLED'], a: 40.7, b: 41.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WHOEVER IS', 'FOR THE LORD'], a: 41.65, b: 42.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['COME TO ME'], a: 43.0, b: 44.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE LEVITES'], a: 44.65, b: 46.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["AT MOSES'", 'COMMAND'], a: 46.65, b: 48.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ABOUT THREE', 'THOUSAND DIED'], a: 48.05, b: 50.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BACK UP', 'THE MOUNTAIN'], a: 51.45, b: 52.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FORGIVE THEM'], a: 52.95, b: 53.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OR BLOT ME OUT', 'OF YOUR BOOK'], a: 53.7, b: 55.25, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE LORD'], a: 55.65, b: 56.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MY ANGEL'], a: 56.8, b: 57.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WILL GO', 'BEFORE YOU'], a: 57.55, b: 58.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GONE', 'FORTY DAYS'], a: 62.45, b: 64.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE PEOPLE', 'COULD NOT WAIT'], a: 64.85, b: 66.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHEN GOD', 'FEELS SILENT'], a: 67.05, b: 68.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WE MAKE', 'SOMETHING'], a: 68.85, b: 69.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WE CAN SEE'], a: 69.78, b: 70.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MONEY'], a: 72.1, b: 72.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ATTENTION'], a: 72.82, b: 73.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PERSON', 'TO SAVE US'], a: 73.85, b: 75.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BRING THE', 'WAITING TO GOD'], a: 78.05, b: 79.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOSES DID'], a: 80.3, b: 81.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD LISTENED'], a: 81.55, b: 82.7, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 82', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 32', 0.7, 1.05], ['EXODUS 32', 1.3, 2.85], ['EXODUS 32', 3.15, 3.65], ['EXODUS 32', 4.0, 4.6], ['EXODUS 32', 5.1, 6.45], ['EXODUS 32', 8.4, 9.2], ['EXODUS 32', 9.55, 10.3], ['EXODUS 32', 10.55, 11.4], ['EXODUS 32', 11.7, 13.1], ['EXODUS 32', 13.4, 15.1], ['EXODUS 32', 15.65, 16.15], ['EXODUS 32', 16.4, 17.9], ['EXODUS 32', 18.45, 19.4], ['EXODUS 32', 19.65, 21.2], ['EXODUS 32', 22.3, 23.1], ['EXODUS 32', 23.35, 23.9], ['EXODUS 32', 24.15, 24.8], ['EXODUS 32', 25.1, 25.55], ['EXODUS 32', 25.85, 26.4], ['EXODUS 32', 27.1, 28.55], ['EXODUS 32', 28.85, 29.95], ['EXODUS 32', 31.05, 32.1], ['EXODUS 32', 32.35, 33.0], ['EXODUS 32', 33.6, 35.1], ['EXODUS 32', 35.6, 36.4], ['EXODUS 32', 36.65, 37.5], ['EXODUS 32', 38.15, 38.95], ['EXODUS 32', 39.2, 40.35], ['EXODUS 32', 40.9, 41.4], ['EXODUS 32', 41.85, 42.95], ['EXODUS 32', 43.2, 44.4], ['EXODUS 32', 44.85, 46.2], ['EXODUS 32', 46.85, 48.0], ['EXODUS 32', 48.25, 50.5], ['EXODUS 32', 51.65, 52.85], ['EXODUS 32', 53.15, 53.65], ['EXODUS 32', 53.9, 55.25], ['EXODUS 32', 55.85, 56.45], ['EXODUS 32', 57.0, 57.5], ['EXODUS 32', 57.75, 58.65]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 32', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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


