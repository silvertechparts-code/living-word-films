// The Living Word Films, Episode 85 - Exodus 35. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world85.js';
import { makeReflect, RT } from './reflect85.js';
import { makeEnding, endingReady, drawEnding } from './end85.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs85.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 8.2, b1 14.4, b2 20.1, c1 27.5, c2 33.1, d1 41.0, d2 51.3, h1 62.4, h2 67.6, h3 72.6, h4 81.0, i 85.4
// phases of the world: 0-4.4 Moses gathers the whole Israelite community (35:1) | 4.4-8.0 these are the things the LORD has commanded (35:1) | 8.0-14.2 six days you shall work, the seventh is a holy day, a sabbath of complete rest (35:2-3) | 14.2-19.8 take up a contribution for the LORD from everyone whose heart prompts them (35:4-5) | 19.8-27.2 gold, silver and bronze, yarns, linen, goat hair, skins, acacia wood, oil, spices and gems (35:5-9) | 27.2-33.0 every skilled person among you is to come and make what the LORD has commanded (35:10-19) | 33.0-41.0 the people leave Moses; everyone whose heart and spirit moved them comes and brings a contribution (35:20-22) | 41.0-50.8 brooches, earrings, rings and necklaces of gold; the skilled women spin yarn, linen and goat hair (35:22-26) | 50.8-62.9 the LORD has singled out Bezalel and Oholiab, filled them with skill and given them the gift to teach (35:30-35)
const S1 = [K(0.0, 0.0, P3(4.0, 8.6, 0.3), 16, 22, 4.6, { dy: 60 }), K(0.0, 2.2, P3(4.0, 8.6, 0.3), 4, 20, 3.9, { dy: 60 })];
const S2 = [K(2.1, 2.1, P3(4.0, 9.0, 0.3), 80, 14, 4.4, { dy: 60 }), K(2.1, 4.5, P3(4.0, 9.0, 0.3), 62, 14, 3.9, { dy: 60 })];
const S3 = [K(4.4, 4.4, P3(4.0, 7.85, 0.45), 10, 12, 1.3, { dy: 60 }), K(4.4, 8.1, P3(4.0, 7.85, 0.45), 20, 12, 1.05, { dy: 60 })];
const S4 = [K(8.0, 8.0, P3(3.7, 8.75, 0.06), 25, 40, 2.4, { dy: 60 }), K(8.0, 9.7, P3(3.7, 8.75, 0.06), 40, 40, 2.2, { dy: 60 })];
const S5 = [K(9.6, 9.6, P3(4.9, 8.75, 0.5), 320, 14, 1.7, { dy: 60 }), K(9.6, 11.8, P3(4.9, 8.75, 0.5), 330, 14, 1.5, { dy: 60 })];
const S6 = [K(11.7, 11.7, P3(4.0, 8.95, 0.25), 10, 30, 5.2, { dy: 60 }), K(11.7, 13.0, P3(4.0, 8.95, 0.25), 6, 30, 5.9, { dy: 60 }), K(11.7, 14.3, P3(4.0, 8.95, 0.25), 0, 30, 6.6, { dy: 60 })];
const S7 = [K(14.2, 14.2, P3(4.0, 8.65, 0.2), 40, 26, 2.6, { dy: 60 }), K(14.2, 16.8, P3(4.0, 8.65, 0.2), 24, 26, 2.2, { dy: 60 })];
const S8 = [K(16.7, 16.7, P3(2.64, 9.13, 0.38), 150, 12, 1.1, { dy: 60 }), K(16.7, 19.9, P3(2.64, 9.13, 0.38), 165, 12, 0.95, { dy: 60 })];
const S9 = [K(19.8, 19.8, P3(3.2, 8.61, 0.03), 20, 38, 1.1, { dy: 60 }), K(19.8, 21.8, P3(3.2, 8.61, 0.03), 10, 38, 1.0, { dy: 60 })];
const S10 = [K(21.7, 21.7, P3(3.9, 8.61, 0.03), 335, 38, 1.5, { dy: 60 }), K(21.7, 23.9, P3(3.95, 8.61, 0.03), 345, 38, 1.35, { dy: 60 })];
const S11 = [K(23.8, 23.8, P3(4.42, 8.61, 0.04), 15, 36, 0.75, { dy: 60 }), K(23.8, 25.1, P3(4.42, 8.61, 0.04), 28, 36, 0.7, { dy: 60 })];
const S12 = [K(25.0, 25.0, P3(4.85, 8.61, 0.04), 350, 36, 0.85, { dy: 60 }), K(25.0, 27.3, P3(4.85, 8.61, 0.04), 340, 36, 0.8, { dy: 60 })];
const S13 = [K(27.2, 27.2, P3(4.0, 8.6, 0.3), 25, 14, 3.0, { dy: 60 }), K(27.2, 30.3, P3(4.0, 8.6, 0.3), 40, 14, 2.6, { dy: 60 })];
const S14 = [K(30.2, 30.2, P3(4.0, 7.85, 0.45), -5, 12, 1.4, { dy: 60 }), K(30.2, 33.1, P3(4.0, 7.85, 0.45), 10, 12, 1.25, { dy: 60 })];
const S15 = [K(33.0, 33.0, P3(4.0, 8.9, 0.3), 120, 26, 6.6, { dy: 60 }), K(33.0, 35.1, P3(4.0, 8.9, 0.3), 100, 26, 6.0, { dy: 60 })];
const S16 = [K(35.0, 35.0, P3(4.0, 9.4, 0.3), 25, 18, 4.0, { dy: 60 }), K(35.0, 37.9, P3(4.0, 9.4, 0.3), 40, 18, 3.5, { dy: 60 })];
const S17 = [K(37.8, 37.8, P3(4.0, 8.95, 0.2), 40, 24, 3.8, { dy: 60 }), K(37.8, 41.1, P3(4.0, 8.95, 0.2), 62, 24, 3.4, { dy: 60 })];
const S18 = [K(41.0, 41.0, P3(3.5, 8.91, 0.04), 160, 36, 1.1, { dy: 60 }), K(41.0, 43.6, P3(3.5, 8.91, 0.04), 172, 36, 1.0, { dy: 60 })];
const S19 = [K(43.5, 43.5, P3(4.35, 8.91, 0.04), 200, 34, 1.2, { dy: 60 }), K(43.5, 45.8, P3(4.35, 8.91, 0.04), 215, 34, 1.1, { dy: 60 })];
const S20 = [K(45.7, 45.7, P3(5.3, 7.9, 0.3), 335, 16, 1.8, { dy: 60 }), K(45.7, 48.1, P3(5.3, 7.9, 0.3), 348, 16, 1.6, { dy: 60 })];
const S21 = [K(48.0, 48.0, P3(5.2, 8.0, 0.15), 320, 18, 1.0, { dy: 60 }), K(48.0, 50.9, P3(5.2, 8.0, 0.15), 335, 18, 0.9, { dy: 60 })];
const S22 = [K(50.8, 50.8, P3(4.0, 8.0, 0.45), 10, 12, 2.4, { dy: 60 }), K(50.8, 53.4, P3(4.0, 8.0, 0.45), 5, 12, 1.9, { dy: 60 }), K(50.8, 55.9, P3(4.0, 8.0, 0.45), 0, 12, 1.7, { dy: 60 })];
const S23 = [K(55.9, 55.9, P3(4.0, 8.15, 0.45), 8, 10, 1.5, { dy: 60 }), K(55.9, 58.1, P3(4.0, 8.15, 0.45), 0, 10, 1.3, { dy: 60 })];
const S24 = [K(58.0, 58.0, P3(3.4, 8.3, 0.3), 350, 18, 1.6, { dy: 60 }), K(58.0, 60.5, P3(3.4, 8.3, 0.3), 2, 18, 1.4, { dy: 60 })];
const S25 = [K(60.4, 60.4, P3(4.0, 8.6, 0.3), 20, 18, 5.0, { dy: 60 }), K(60.4, 62.9, P3(4.0, 8.6, 0.3), 8, 26, 7.5, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('gather', S1, { xin: 0 }), landShot('whole', S2, { xin: 0 }), landShot('commanded', S3, { xin: 0 }), landShot('six', S4, { xin: 0 }), landShot('seventh', S5, { xin: 0 }), landShot('rest', S6, { xin: 0 }), landShot('contrib', S7, { xin: 0 }), landShot('heart', S8, { xin: 0 }), landShot('metals', S9, { xin: 0 }), landShot('fabrics', S10, { xin: 0 }), landShot('wood', S11, { xin: 0 }), landShot('spices', S12, { xin: 0 }), landShot('skilled', S13, { xin: 0 }), landShot('make', S14, { xin: 0 }), landShot('left', S15, { xin: 0 }), landShot('moved', S16, { xin: 0 }), landShot('brought', S17, { xin: 0 }), landShot('brooches', S18, { xin: 0 }), landShot('gold', S19, { xin: 0 }), landShot('spin', S20, { xin: 0 }), landShot('goathair', S21, { xin: 0 }), landShot('singled', S22, { xin: 0 }), landShot('skill', S23, { xin: 0 }), landShot('teach', S24, { xin: 0 }), landShot('finale', S25, { xin: 0 }),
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
  { l: ['MOSES', 'GATHERED'], a: 0.55, b: 1.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE WHOLE', 'COMMUNITY'], a: 1.6, b: 3.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE THINGS', 'THE LORD HAS', 'COMMANDED'], a: 5.0, b: 7.1, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['SIX DAYS', 'YOU SHALL WORK'], a: 8.15, b: 9.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE SEVENTH', 'IS A HOLY DAY'], a: 9.75, b: 11.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A SABBATH OF', 'COMPLETE REST'], a: 11.85, b: 13.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['TAKE UP A', 'CONTRIBUTION'], a: 14.35, b: 15.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOR THE LORD'], a: 15.9, b: 16.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['EVERYONE WHOSE', 'HEART PROMPTS THEM'], a: 17.15, b: 19.4, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['GOLD, SILVER', 'AND BRONZE'], a: 20.1, b: 21.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['YARNS, LINEN,', 'GOAT HAIR, SKINS'], a: 21.85, b: 23.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['ACACIA WOOD'], a: 23.95, b: 25.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OIL, SPICES', 'AND GEMS'], a: 25.05, b: 26.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EVERY SKILLED', 'PERSON'], a: 27.6, b: 29.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['COME AND', 'MAKE WHAT THE', 'LORD COMMANDED'], a: 29.55, b: 32.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['THE PEOPLE', 'LEFT MOSES'], a: 33.15, b: 34.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EVERYONE WHOSE', 'HEART AND SPIRIT', 'MOVED THEM'], a: 35.3, b: 37.85, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['CAME AND BROUGHT', 'A CONTRIBUTION'], a: 37.9, b: 40.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MEN AND WOMEN', 'BROUGHT'], a: 41.0, b: 41.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BROOCHES,', 'EARRINGS'], a: 41.9, b: 43.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['RINGS, NECKLACES', 'OF GOLD'], a: 43.75, b: 45.75, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['SKILLED WOMEN', 'SPUN YARN'], a: 46.25, b: 47.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND LINEN', 'BY HAND'], a: 47.95, b: 49.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND SPUN', 'GOAT HAIR'], a: 49.35, b: 50.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LORD HAD', 'SINGLED OUT'], a: 52.5, b: 53.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEZALEL'], a: 53.97, b: 54.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND OHOLIAB'], a: 54.75, b: 55.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FILLED THEM', 'WITH SKILL'], a: 56.15, b: 57.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE GIFT', 'TO TEACH'], a: 58.1, b: 59.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['EVERYONE BROUGHT', 'SOMETHING'], a: 62.45, b: 63.75, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['GOLD. YARN.', 'GEMS.'], a: 64.05, b: 65.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SKILL.', 'HANDS.'], a: 66.0, b: 67.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NO ONE', 'WAS FORCED'], a: 67.65, b: 69.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEY EACH GAVE'], a: 69.3, b: 70.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AS THEIR HEARTS', 'MOVED THEM'], a: 70.4, b: 71.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU THINK YOU', 'HAVE NOTHING'], a: 72.9, b: 74.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE WORK OF GOD', 'NEEDS'], a: 74.4, b: 75.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BUT THE TENT', 'NEEDED SPINNERS'], a: 76.4, b: 78.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AS MUCH AS', 'GOLDSMITHS'], a: 78.45, b: 80.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GIVE WHAT', 'YOU HAVE'], a: 81.0, b: 81.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WILLINGLY'], a: 82.0, b: 84.2, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 85', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 35', 0.75, 1.55], ['EXODUS 35', 1.8, 3.4], ['EXODUS 35', 5.2, 7.1], ['EXODUS 35', 8.35, 9.6], ['EXODUS 35', 9.95, 11.6], ['EXODUS 35', 12.05, 13.9], ['EXODUS 35', 14.55, 15.85], ['EXODUS 35', 16.1, 16.75], ['EXODUS 35', 17.35, 19.4], ['EXODUS 35', 20.3, 21.8], ['EXODUS 35', 22.05, 23.9], ['EXODUS 35', 24.15, 25.0], ['EXODUS 35', 25.25, 26.9], ['EXODUS 35', 27.8, 29.5], ['EXODUS 35', 29.75, 32.3], ['EXODUS 35', 33.35, 34.7], ['EXODUS 35', 35.5, 37.85], ['EXODUS 35', 38.1, 40.3], ['EXODUS 35', 41.2, 41.85], ['EXODUS 35', 42.1, 43.7], ['EXODUS 35', 43.95, 45.75], ['EXODUS 35', 46.45, 47.9], ['EXODUS 35', 48.15, 49.3], ['EXODUS 35', 49.55, 50.55], ['EXODUS 35', 52.7, 53.9], ['EXODUS 35', 54.17, 54.7], ['EXODUS 35', 54.95, 55.8], ['EXODUS 35', 56.35, 57.7], ['EXODUS 35', 58.3, 59.8]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 35', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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


