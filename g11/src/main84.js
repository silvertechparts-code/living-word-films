// The Living Word Films, Episode 84 - Exodus 34. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world84.js';
import { makeReflect, RT } from './reflect84.js';
import { makeEnding, endingReady, drawEnding } from './end84.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs84.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 8.1, b1 13.9, b2 23.0, c1 29.8, c2 38.4, d1 45.6, d2 53.1, h1 62.4, h2 67.4, h3 73.0, h4 78.0, i 85.4
// phases of the world: 0-2.1 the LORD tells Moses (34:1) | 2.1-4.9 Moses cuts two stone tablets like the first ones (34:1-4) | 4.9-8.0 he climbs Mount Sinai alone with them (34:2-4) | 8.0-13.8 the LORD comes down in a cloud, stands with him and passes before him (34:5-6) | 13.8-23.0 he proclaims his name: merciful and gracious, slow to anger, abounding in love and fidelity (34:6-7) | 23.0-29.7 forgiving wickedness, rebellion and sin, yet not declaring the guilty guiltless (34:7) | 29.7-38.3 Moses bows to the ground: go with us, forgive us, take us as your own (34:8-9) | 38.3-45.5 the LORD: I will make a covenant, wonders in all the earth (34:10) | 45.5-53.0 forty days and forty nights; the words of the covenant on the tablets (34:28) | 53.0-62.9 Moses comes down, his face radiant, he does not know it, the people are afraid to come near (34:29-30)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 2.2, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.1, 2.1, P3(5.1, 4.7, 0.25), 0, 8, 1.6, { dy: 60 }), K(2.1, 5.0, P3(5.1, 4.7, 0.25), 10, 8, 1.4, { dy: 60 })];
const S3 = [K(4.9, 4.9, P3(5.1, 3.6, 0.5), 335, 12, 3.2, { dy: 60 }), K(4.9, 6.4, P3(5.3, 2.1, 0.5), 345, 12, 2.9, { dy: 60 }), K(4.9, 8.0, P3(5.45, 0.9, 0.5), 0, 12, 2.6, { dy: 60 })];
const S4 = [K(8.0, 8.0, P3(6.0, 0.55, 1.0), 20, 4, 2.8, { dy: 60 }), K(8.0, 10.3, P3(6.0, 0.55, 1.0), 28, 4, 2.5, { dy: 60 })];
const S5 = [K(10.2, 10.2, P3(6.0, 0.4, 0.55), 345, 6, 1.9, { dy: 60 }), K(10.2, 11.8, P3(5.75, 0.4, 0.55), 342, 6, 1.8, { dy: 60 }), K(10.2, 13.9, P3(5.5, 0.4, 0.55), 338, 6, 1.7, { dy: 60 })];
const S6 = [K(13.8, 13.8, P3(5.2, 0.5, 0.45), 15, 5, 1.3, { dy: 60 }), K(13.8, 16.9, P3(5.2, 0.5, 0.45), 10, 5, 1.1, { dy: 60 })];
const S7 = [K(16.8, 16.8, P3(4.2, 8.6, 0.4), 8, 14, 3.4, { dy: 60 }), K(16.8, 18.4, P3(4.2, 8.6, 0.4), 20, 14, 3.2, { dy: 60 })];
const S8 = [K(18.3, 18.3, P3(7.2, -0.6, 1.4), 8, 4, 6.0, { dy: 60 }), K(18.3, 20.6, P3(5.4, 4.5, 1.6), 5, 10, 6.5, { dy: 60 }), K(18.3, 23.1, P3(4.0, 8.4, 1.4), 0, 16, 5.0, { dy: 60 })];
const S9 = [K(23.0, 23.0, P3(5.4, 0.5, 0.45), 330, 6, 1.1, { dy: 60 }), K(23.0, 26.0, P3(5.4, 0.5, 0.45), 340, 6, 0.95, { dy: 60 })];
const S10 = [K(25.9, 25.9, P3(7.0, 0.0, 1.0), 18, -4, 5.0, { dy: 60 }), K(25.9, 29.8, P3(7.0, 0.0, 1.0), 8, -8, 4.6, { dy: 60 })];
const S11 = [K(29.7, 29.7, P3(5.5, 0.5, 0.3), 20, 6, 1.4, { dy: 60 }), K(29.7, 31.7, P3(5.5, 0.5, 0.3), 30, 6, 1.2, { dy: 60 })];
const S12 = [K(31.6, 31.6, P3(5.5, 0.5, 0.3), 300, 8, 1.1, { dy: 60 }), K(31.6, 35.0, P3(5.5, 0.5, 0.3), 290, 8, 0.95, { dy: 60 })];
const S13 = [K(34.9, 34.9, P3(5.0, 4.5, 1.8), 5, 10, 7.4, { dy: 60 }), K(34.9, 38.4, P3(5.0, 4.5, 1.8), 5, 10, 6.8, { dy: 60 })];
const S14 = [K(38.3, 38.3, P3(5.0, 0.55, 0.9), 20, 5, 2.0, { dy: 60 }), K(38.3, 41.1, P3(5.0, 0.55, 0.9), 35, 5, 1.8, { dy: 60 })];
const S15 = [K(41.0, 41.0, P3(4.6, 6.5, 1.6), 10, 8, 5.0, { dy: 60 }), K(41.0, 43.2, P3(4.4, 8.0, 1.7), 5, 14, 5.5, { dy: 60 }), K(41.0, 45.6, P3(4.0, 8.7, 1.7), 0, 18, 5.2, { dy: 60 })];
const S16 = [K(45.5, 45.5, P3(5.5, 0.5, 0.6), 340, 6, 2.0, { dy: 60 }), K(45.5, 46.7, P3(5.5, 0.5, 0.6), 345, 6, 1.9, { dy: 60 })];
const S17 = [K(46.6, 46.6, P3(5.5, 0.5, 0.6), 20, 6, 2.2, { dy: 60 }), K(46.6, 47.7, P3(5.5, 0.5, 0.6), 15, 6, 2.1, { dy: 60 })];
const S18 = [K(47.6, 47.6, P3(6.0, 0.2, 1.8), 20, 5, 3.5, { dy: 60 }), K(47.6, 49.0, P3(6.0, 0.2, 1.8), 10, 5, 3.2, { dy: 60 })];
const S19 = [K(48.9, 48.9, P3(5.16, 0.74, 0.1), 0, 14, 0.5, { dy: 60 }), K(48.9, 53.1, P3(5.16, 0.74, 0.1), 10, 14, 0.42, { dy: 60 })];
const S20 = [K(53.0, 53.0, P3(5.45, 1.6, 0.5), 0, 16, 1.8, { dy: 60 }), K(53.0, 54.4, P3(5.3, 2.9, 0.5), 0, 18, 1.6, { dy: 60 })];
const S21 = [K(54.3, 54.3, P3(5.3, 3.0, 0.45), 350, 6, 0.9, { dy: 60 }), K(54.3, 55.7, P3(5.35, 4.3, 0.45), 345, 6, 0.9, { dy: 60 }), K(54.3, 57.2, P3(5.4, 5.7, 0.45), 340, 6, 1.0, { dy: 60 })];
const S22 = [K(57.1, 57.1, P3(5.4, 6.9, 0.3), 20, 10, 2.4, { dy: 60 }), K(57.1, 60.0, P3(5.4, 6.9, 0.3), 20, 10, 2.3, { dy: 60 }), K(57.1, 62.9, P3(5.3, 6.9, 0.3), 22, 10, 2.1, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('hew', S2, { xin: 0 }), landShot('climb', S3, { xin: 0 }), landShot('cloud', S4, { xin: 0 }), landShot('stood', S5, { xin: 0 }), landShot('proclaim', S6, { xin: 0 }), landShot('gracious', S7, { xin: 0 }), landShot('love', S8, { xin: 0 }), landShot('forgive', S9, { xin: 0 }), landShot('justice', S10, { xin: 0 }), landShot('bowed', S11, { xin: 0 }), landShot('prayer', S12, { xin: 0 }), landShot('takeus', S13, { xin: 0 }), landShot('said', S14, { xin: 0 }), landShot('wonders', S15, { xin: 0 }), landShot('stayed', S16, { xin: 0 }), landShot('days', S17, { xin: 0 }), landShot('nights', S18, { xin: 0 }), landShot('words', S19, { xin: 0 }), landShot('down', S20, { xin: 0 }), landShot('radiant', S21, { xin: 0 }), landShot('afraid', S22, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.5, b: 2.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['CUT TWO', 'STONE TABLETS'], a: 2.4, b: 4.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['LIKE THE', 'FIRST ONES'], a: 4.0, b: 4.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COME UP', 'MOUNT SINAI'], a: 5.15, b: 6.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ALONE'], a: 6.45, b: 7.0, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE LORD CAME', 'DOWN IN A CLOUD'], a: 8.15, b: 9.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE STOOD', 'WITH MOSES'], a: 10.3, b: 11.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AND PASSED', 'BEFORE HIM'], a: 11.6, b: 12.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE PROCLAIMED'], a: 14.0, b: 14.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD,', 'THE LORD'], a: 15.2, b: 16.35, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['GRACIOUS', 'AND MERCIFUL'], a: 16.85, b: 18.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SLOW TO ANGER'], a: 18.4, b: 19.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ABOUNDING IN LOVE', 'AND FIDELITY'], a: 19.9, b: 21.95, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE FORGIVES', 'WICKEDNESS'], a: 23.1, b: 24.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['REBELLION', 'AND SIN'], a: 24.6, b: 25.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DOES NOT DECLARE', 'THE GUILTY', 'GUILTLESS'], a: 26.3, b: 28.65, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['MOSES BOWED', 'TO THE GROUND'], a: 29.85, b: 31.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['GO WITH US'], a: 31.85, b: 32.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A STIFF-NECKED', 'PEOPLE'], a: 33.1, b: 34.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FORGIVE US'], a: 35.15, b: 35.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TAKE US', 'AS YOURS'], a: 36.05, b: 37.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I WILL MAKE', 'A COVENANT'], a: 39.75, b: 41.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WONDERS', 'IN ALL THE EARTH'], a: 41.4, b: 44.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['FORTY DAYS'], a: 46.65, b: 47.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FORTY NIGHTS'], a: 47.65, b: 48.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE WORDS OF', 'THE COVENANT'], a: 49.15, b: 50.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WRITTEN ON', 'THE TABLETS'], a: 50.45, b: 52.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HIS FACE', 'WAS RADIANT'], a: 54.1, b: 55.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE DID NOT', 'KNOW IT'], a: 55.85, b: 57.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PEOPLE', 'WERE AFRAID'], a: 57.65, b: 58.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TO COME NEAR'], a: 58.75, b: 59.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AFTER THE', 'GOLDEN CALF'], a: 62.45, b: 64.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHEN GOD', 'SPOKE HIS NAME'], a: 64.3, b: 65.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['IT WAS', 'NOT ANGER'], a: 65.85, b: 67.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GRACIOUS', 'AND MERCIFUL'], a: 67.85, b: 69.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SLOW TO ANGER'], a: 69.75, b: 70.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ABOUNDING', 'IN LOVE'], a: 70.9, b: 72.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU CARRY', 'A FAILURE'], a: 73.1, b: 74.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU THINK GOD', 'IS ANGRY'], a: 74.8, b: 76.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['COME BACK', 'TO THE GOD'], a: 78.05, b: 79.6, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHO DESCRIBES', 'HIMSELF THIS WAY'], a: 79.7, b: 81.2, y: 330, size: 88, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 84', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 34', 0.7, 2.0], ['EXODUS 34', 2.6, 4.0], ['EXODUS 34', 4.2, 4.85], ['EXODUS 34', 5.35, 6.4], ['EXODUS 34', 6.65, 7.0], ['EXODUS 34', 8.35, 9.95], ['EXODUS 34', 10.5, 11.5], ['EXODUS 34', 11.8, 12.8], ['EXODUS 34', 14.2, 14.75], ['EXODUS 34', 15.4, 16.35], ['EXODUS 34', 17.05, 18.2], ['EXODUS 34', 18.6, 19.5], ['EXODUS 34', 20.1, 21.95], ['EXODUS 34', 23.3, 24.3], ['EXODUS 34', 24.8, 25.8], ['EXODUS 34', 26.5, 28.65], ['EXODUS 34', 30.05, 31.4], ['EXODUS 34', 32.05, 32.9], ['EXODUS 34', 33.3, 34.7], ['EXODUS 34', 35.35, 35.9], ['EXODUS 34', 36.25, 37.3], ['EXODUS 34', 39.95, 41.0], ['EXODUS 34', 41.6, 44.4], ['EXODUS 34', 46.85, 47.55], ['EXODUS 34', 47.85, 48.55], ['EXODUS 34', 49.35, 50.4], ['EXODUS 34', 50.65, 52.0], ['EXODUS 34', 54.3, 55.6], ['EXODUS 34', 56.05, 57.1], ['EXODUS 34', 57.85, 58.7], ['EXODUS 34', 58.95, 59.5]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 34', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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


