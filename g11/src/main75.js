// The Living Word Films, Episode 75 - Exodus 25. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world75.js';
import { makeReflect, RT } from './reflect75.js';
import { makeEnding, endingReady, drawEnding } from './end75.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs75.js';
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
const SHAKE = t => [0, 0];   // the pattern is given calmly: no camera shake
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 8.2, b1 16.6, b2 22.6, c1 32.2, c2 39.6, d1 45.6, d2 52.4, h1 63.3, h2 70.2, h3 74.4, h4 81.0, i 85.3
// phases of the world: 0-8.0 the LORD tells Moses to ask the Israelites for gifts from everyone whose heart prompts them to give (25:1-2) | 8.0-16.4 the gifts: gold, silver, bronze, colored yarns, fine linen, acacia wood, oil, spices and precious stones (25:3-7) | 16.4-22.4 a sanctuary, that I may dwell in their midst, by the pattern shown (25:8-9) | 22.4-32.0 the ark of acacia covered with gold, rings and poles, the covenant inside (25:10-16) | 32.0-38.4 the gold cover and the two cherubim, wings spread over it (25:17-20) | 38.4-45.4 there I will meet you, from above the cover I will speak (25:21-22) | 45.4-52.2 the table and the bread of the Presence always before me (25:23-30) | 52.2-62.9 the lampstand of beaten gold with six branches and seven lamps, all by the pattern shown on the mountain (25:31-40)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 2.3, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.2, 2.2, P3(6.2, 5.5, 0.4), 52, 6, 1.6, { dy: 20 }), K(2.2, 4.5, P3(6.2, 5.5, 0.4), 62, 6, 1.4, { dy: 20 })];
const S3 = [K(4.4, 4.4, P3(6.0, 6.5, 0.3), 95, 14, 4.0, { dy: 60 }), K(4.4, 8.1, P3(6.1, 6.3, 0.3), 105, 14, 3.4, { dy: 60 })];
const S4 = [K(8.0, 8.0, P3(6.2, 6.0, 0.2), 106, 18, 0.95, { dy: -90 }), K(8.0, 10.9, P3(6.2, 6.0, 0.2), 116, 18, 0.85, { dy: -90 })];
const S5 = [K(10.8, 10.8, P3(6.2, 6.0, 0.2), 92, 17, 1.0, { dy: -90 }), K(10.8, 14.1, P3(6.2, 6.0, 0.2), 82, 17, 0.9, { dy: -90 })];
const S6 = [K(14.0, 14.0, P3(6.2, 6.0, 0.16), 110, 16, 1.0, { dy: -40 }), K(14.0, 16.4, P3(6.2, 6.0, 0.22), 104, 18, 2.0, { dy: -40 })];
const S7 = [K(16.3, 16.3, P3(7.4, 5.15, 0.15), 95, 20, 3.0, { dy: 60 }), K(16.3, 19.3, P3(7.4, 5.15, 0.15), 105, 20, 2.6, { dy: 60 })];
const S8 = [K(19.2, 19.2, P3(7.6, 5.2, 0.25), 75, 22, 3.6, { dy: 60 }), K(19.2, 22.5, P3(7.6, 5.2, 0.28), 85, 18, 3.2, { dy: 60 })];
const S9 = [K(22.4, 22.4, P3(8.0, 4.55, 0.13), 20, 24, 1.15, { dy: 60 }), K(22.4, 24.9, P3(8.0, 4.55, 0.13), 28, 24, 1.05, { dy: 60 })];
const S10 = [K(24.8, 24.8, P3(8.0, 4.55, 0.13), 12, 27, 1.3, { dy: 60 }), K(24.8, 28.9, P3(8.0, 4.55, 0.1), 62, 17, 1.55, { dy: 60 })];
const S11 = [K(28.8, 28.8, P3(8.0, 4.55, 0.1), 0, 62, 1.0, { dy: 60 }), K(28.8, 32.1, P3(8.0, 4.55, 0.1), 10, 58, 0.9, { dy: 60 })];
const S12 = [K(32.0, 32.0, P3(8.0, 4.55, 0.22), 14, 24, 1.15, { dy: 60 }), K(32.0, 34.1, P3(8.0, 4.55, 0.22), 22, 22, 1.0, { dy: 60 })];
const S13 = [K(34.0, 34.0, P3(8.0, 4.55, 0.3), 0, 9, 1.15, { dy: 60 }), K(34.0, 38.5, P3(8.0, 4.55, 0.3), 14, 8, 0.95, { dy: 60 })];
const S14 = [K(38.4, 38.4, P3(8.0, 4.55, 0.34), 354, 8, 2.3, { dy: 60 }), K(38.4, 42.1, P3(8.0, 4.55, 0.38), 350, 8, 2.0, { dy: 60 })];
const S15 = [K(42.0, 42.0, P3(8.0, 4.55, 0.52), 4, 6, 2.5, { dy: 60 }), K(42.0, 45.5, P3(8.0, 4.55, 0.6), 10, 6, 2.2, { dy: 60 })];
const S16 = [K(45.4, 45.4, P3(8.5, 5.12, 0.2), 330, 18, 1.1, { dy: 60 }), K(45.4, 48.7, P3(8.5, 5.12, 0.2), 342, 17, 1.0, { dy: 60 })];
const S17 = [K(48.6, 48.6, P3(8.5, 5.12, 0.24), 20, 24, 0.8, { dy: 60 }), K(48.6, 52.3, P3(8.5, 5.12, 0.24), 12, 16, 0.72, { dy: 60 })];
const S18 = [K(52.2, 52.2, P3(7.5, 5.12, 0.3), 22, 8, 0.9, { dy: -50 }), K(52.2, 55.7, P3(7.5, 5.12, 0.3), 14, 8, 0.8, { dy: -50 })];
const S19 = [K(55.6, 55.6, P3(7.5, 5.12, 0.3), 8, 6, 0.8, { dy: 60 }), K(55.6, 58.3, P3(7.5, 5.12, 0.3), 0, 6, 0.7, { dy: 60 })];
const S20 = [K(58.2, 58.2, P3(7.6, 5.1, 0.35), 18, 6, 2.2, { dy: 60 }), K(58.2, 62.9, P3(7.4, 3.2, 1.4), 12, 8, 8.2, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('speak', S2, { xin: 0 }), landShot('hearts', S3, { xin: 0 }), landShot('metals', S4, { xin: 0 }), landShot('cloths', S5, { xin: 0 }), landShot('stones', S6, { xin: 0 }), landShot('sanct', S7, { xin: 0 }), landShot('dwell', S8, { xin: 0 }), landShot('ark', S9, { xin: 0 }), landShot('gold', S10, { xin: 0 }), landShot('covenant', S11, { xin: 0 }), landShot('cover', S12, { xin: 0 }), landShot('cherubim', S13, { xin: 0 }), landShot('meet', S14, { xin: 0 }), landShot('voice', S15, { xin: 0 }), landShot('table', S16, { xin: 0 }), landShot('bread', S17, { xin: 0 }), landShot('lampstand', S18, { xin: 0 }), landShot('lamps', S19, { xin: 0 }), landShot('pattern', S20, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.55, b: 1.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ASK FOR', 'GIFTS'], a: 2.3, b: 4.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FROM EVERYONE'], a: 4.5, b: 5.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WHOSE HEART', 'PROMPTS THEM'], a: 5.3, b: 7.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['GOLD, SILVER', 'AND BRONZE'], a: 8.25, b: 9.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['COLORED', 'YARNS'], a: 9.95, b: 10.8, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FINE LINEN'], a: 10.9, b: 11.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ACACIA WOOD'], a: 11.65, b: 12.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['LAMP OIL'], a: 12.7, b: 13.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SPICES'], a: 13.4, b: 14.05, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['PRECIOUS', 'STONES'], a: 14.2, b: 15.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['LET THEM MAKE', 'A SANCTUARY'], a: 16.7, b: 18.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD SAID'], a: 18.4, b: 19.15, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THAT I MAY DWELL', 'IN THEIR MIDST'], a: 19.3, b: 21.5, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AN ARK OF', 'ACACIA WOOD'], a: 22.7, b: 24.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COVERED', 'IN GOLD'], a: 24.55, b: 25.5, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['INSIDE', 'AND OUT'], a: 25.6, b: 26.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['RINGS AND', 'POLES'], a: 26.95, b: 28.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TO CARRY IT'], a: 28.15, b: 28.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['PLACE THE', 'COVENANT INSIDE'], a: 29.2, b: 30.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A COVER OF', 'PURE GOLD'], a: 32.35, b: 33.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWO GOLDEN', 'CHERUBIM'], a: 34.05, b: 35.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FACING EACH', 'OTHER'], a: 35.55, b: 36.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WINGS SPREAD', 'OVER IT'], a: 36.8, b: 38.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THERE I WILL', 'MEET YOU'], a: 39.65, b: 41.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FROM ABOVE', 'THE COVER'], a: 41.9, b: 43.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['I WILL SPEAK', 'TO YOU'], a: 43.1, b: 44.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A TABLE OF', 'ACACIA AND GOLD'], a: 45.7, b: 48.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BREAD ON IT', 'ALWAYS'], a: 48.85, b: 50.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BEFORE ME'], a: 50.3, b: 51.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A LAMPSTAND OF', 'BEATEN GOLD'], a: 52.45, b: 54.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SIX', 'BRANCHES'], a: 54.75, b: 55.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SEVEN', 'LAMPS'], a: 55.9, b: 57.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['BUILD IT BY', 'THE PATTERN'], a: 57.4, b: 58.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SHOWN ON', 'THE MOUNTAIN'], a: 59.1, b: 60.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEFORE GOD ASKED', 'FOR ANY GOLD'], a: 63.35, b: 65.2, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['HE SAID WHY'], a: 65.3, b: 66.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THAT I MAY DWELL', 'IN THEIR MIDST'], a: 66.45, b: 68.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['NOT FAR', 'ABOVE THEM'], a: 70.25, b: 71.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AMONG THEM'], a: 71.6, b: 72.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD MAY FEEL', 'FAR AWAY'], a: 74.45, b: 76.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE TENT'], a: 76.95, b: 77.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SO HE COULD', 'BE NEAR'], a: 77.95, b: 79.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MAKE ROOM', 'FOR HIM'], a: 81.0, b: 82.8, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 75', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 25', 0.75, 1.9], ['EXODUS 25', 2.5, 4.1], ['EXODUS 25', 4.7, 5.2], ['EXODUS 25', 5.5, 7.0], ['EXODUS 25', 8.45, 9.8], ['EXODUS 25', 10.15, 10.8], ['EXODUS 25', 11.1, 11.55], ['EXODUS 25', 11.85, 12.6], ['EXODUS 25', 12.9, 13.3], ['EXODUS 25', 13.6, 14.05], ['EXODUS 25', 14.4, 15.5], ['EXODUS 25', 16.9, 18.2], ['EXODUS 25', 18.6, 19.15], ['EXODUS 25', 19.5, 21.5], ['EXODUS 25', 22.9, 24.2], ['EXODUS 25', 24.75, 25.5], ['EXODUS 25', 25.8, 26.6], ['EXODUS 25', 27.15, 28.1], ['EXODUS 25', 28.35, 28.9], ['EXODUS 25', 29.4, 30.9], ['EXODUS 25', 32.55, 33.7], ['EXODUS 25', 34.25, 35.45], ['EXODUS 25', 35.75, 36.45], ['EXODUS 25', 37.0, 38.3], ['EXODUS 25', 39.85, 41.0], ['EXODUS 25', 42.1, 43.0], ['EXODUS 25', 43.3, 44.5], ['EXODUS 25', 45.9, 48.3], ['EXODUS 25', 49.05, 50.2], ['EXODUS 25', 50.5, 51.3], ['EXODUS 25', 52.65, 54.4], ['EXODUS 25', 54.95, 55.8], ['EXODUS 25', 56.1, 57.1], ['EXODUS 25', 57.6, 58.95], ['EXODUS 25', 59.3, 60.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 25', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


