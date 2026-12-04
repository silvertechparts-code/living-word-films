// The Living Word Films, Episode 71 - Exodus 21. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world71.js';
import { makeReflect, RT } from './reflect71.js';
import { makeEnding, endingReady, drawEnding } from './end71.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs71.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 5.65, b1 11.05, b2 20.1, c1 27.4, c2 33.35, d1 44.75, d2 57.55, h1 63.3, h2 67.8, h3 74.6, h4 80.4, i 85.3
// phases of the world: 0-4.6 the LORD gives Moses laws to set before the people (21:1) | 4.6-20.05 the lane of Goshen: the slave goes free in the seventh year, the daughter sold as a slave, the master who withholds food, clothing or marriage rights (21:2-11) | 20.05-29.4 killing on purpose and by accident, the place of refuge, a quarrel and the healing (21:12-19) | 29.4-44.7 the slave and the rod (21:20-21), the pay for the loss of time | 44.7-56.7 the pregnant woman, life for life, eye for eye (21:22-25) | 56.7-62.9 the eye of the slave: he goes free (21:26-27)
const S1 = [K(0.0, 0.0, P3(8.0, 6.3, 0.55), 276, 12, 5.0, { dy: 60 }), K(0.0, 4.7, P3(8.3, 6.3, 0.55), 262, 9, 3.6, { dy: 60 })];
const S2 = [K(4.6, 4.6, P3(-3.0, 4.2, 0.5), 8, 5, 3.0, { dy: 60 }), K(4.6, 8.1, P3(-3.9, 4.15, 0.5), 0, 5, 2.4, { dy: 60 })];
const S3 = [K(8.0, 8.0, P3(-4.0, 4.2, 0.5), 335, 5, 2.4, { dy: 60 }), K(8.0, 11.0, P3(-3.4, 4.3, 0.5), 352, 5, 2.6, { dy: 60 })];
const S4 = [K(10.9, 10.9, P3(-4.1, 3.7, 0.45), 345, 4, 1.7, { dy: 60 }), K(10.9, 14.1, P3(-4.05, 3.7, 0.45), 352, 4, 1.4, { dy: 60 })];
const S5 = [K(14.0, 14.0, P3(-4.0, 3.8, 0.4), 20, 6, 1.5, { dy: 60 }), K(14.0, 18.3, P3(-4.0, 3.8, 0.4), 12, 6, 1.3, { dy: 60 })];
const S6 = [K(18.2, 18.2, P3(-5.0, 4.4, 0.5), 82, 5, 3.0, { dy: 60 }), K(18.2, 20.15, P3(-5.6, 4.4, 0.5), 76, 5, 2.8, { dy: 60 })];
const S7 = [K(20.05, 20.05, P3(8.5, 6.25, 0.5), 236, 7, 1.25, { dy: 60 }), K(20.05, 22.6, P3(8.5, 6.25, 0.5), 228, 7, 1.0, { dy: 60 })];
const S8 = [K(22.5, 22.5, P3(3.3, 0.85, 0.45), -10, 4, 2.4, { dy: 60 }), K(22.5, 27.3, P3(5.5, 0.35, 0.45), 4, 4, 2.4, { dy: 60 })];
const S9 = [K(27.2, 27.2, P3(4.6, 10.3, 0.3), 195, 12, 2.0, { dy: 60 }), K(27.2, 29.5, P3(4.6, 10.3, 0.3), 188, 12, 1.6, { dy: 60 })];
const S10 = [K(29.4, 29.4, P3(3.9, 10.2, 0.15), 60, 3, 1.6, { dy: 60 }), K(29.4, 33.3, P3(4.4, 10.3, 0.25), 72, 14, 2.0, { dy: 60 })];
const S11 = [K(33.2, 33.2, P3(-4.0, 3.8, 0.25), 15, 12, 1.0, { dy: 60 }), K(33.2, 36.3, P3(-3.95, 3.82, 0.25), 8, 10, 0.8, { dy: 60 })];
const S12 = [K(36.2, 36.2, P3(8.5, 6.3, 0.5), 272, 4, 1.5, { dy: 60 }), K(36.2, 38.3, P3(8.5, 6.3, 0.5), 282, 4, 1.4, { dy: 60 })];
const S13 = [K(38.2, 38.2, P3(-4.4, 3.8, 0.45), 10, 3, 2.2, { dy: 60 }), K(38.2, 42.4, P3(-4.4, 3.8, 0.45), 4, 3, 1.5, { dy: 60 })];
const S14 = [K(42.3, 42.3, P3(-4.7, 3.9, 0.4), 335, 4, 1.5, { dy: 60 }), K(42.3, 44.8, P3(-4.7, 3.9, 0.4), 342, 4, 1.3, { dy: 60 })];
const S15 = [K(44.7, 44.7, P3(2.9, 7.55, 0.35), 168, 10, 1.8, { dy: 60 }), K(44.7, 48.3, P3(2.9, 7.55, 0.35), 176, 10, 1.5, { dy: 60 })];
const S16 = [K(48.2, 48.2, P3(2.9, 7.6, 0.4), 110, 5, 1.6, { dy: 60 }), K(48.2, 52.9, P3(2.9, 7.6, 0.4), 100, 5, 1.3, { dy: 60 })];
const S17 = [K(52.8, 52.8, P3(8.1, 6.3, 0.4), 268, 5, 0.95, { dy: 60 }), K(52.8, 56.8, P3(8.1, 6.3, 0.4), 272, 5, 0.7, { dy: 60 })];
const S18 = [K(56.7, 56.7, P3(-4.4, 4.0, 0.5), 85, 4, 1.35, { dy: 60 }), K(56.7, 60.5, P3(-4.4, 4.0, 0.5), 78, 4, 1.15, { dy: 60 })];
const S19 = [K(60.4, 60.4, P3(-3.4, 4.4, 0.5), 100, 5, 2.6, { dy: 60 }), K(60.4, 62.9, P3(-3.2, 4.4, 0.5), 94, 5, 2.2, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hall', S1, { xin: 0 }), landShot('work', S2, { xin: 0 }), landShot('free', S3, { xin: 0 }), landShot('daughter', S4, { xin: 0 }), landShot('denied', S5, { xin: 0 }), landShot('leave', S6, { xin: 0 }), landShot('kill', S7, { xin: 0 }), landShot('refuge', S8, { xin: 0 }), landShot('hurt', S9, { xin: 0 }), landShot('pay', S10, { xin: 0 }), landShot('rod', S11, { xin: 0 }), landShot('avenge', S12, { xin: 0 }), landShot('day', S13, { xin: 0 }), landShot('property', S14, { xin: 0 }), landShot('miscarry', S15, { xin: 0 }), landShot('husband', S16, { xin: 0 }), landShot('scale', S17, { xin: 0 }), landShot('eye', S18, { xin: 0 }), landShot('out', S19, { xin: 0 }),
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
  { l: ['AFTER THE', 'COMMANDMENTS'], a: 0.9, b: 2.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD GAVE', 'MOSES LAWS'], a: 2.05, b: 3.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['LAWS FOR', 'THE PEOPLE'], a: 3.65, b: 4.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A HEBREW', 'SLAVE'], a: 5.7, b: 6.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SIX YEARS', 'OF SERVICE'], a: 6.55, b: 7.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THEN FREE', 'IN THE SEVENTH'], a: 8.0, b: 9.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OWING', 'NOTHING'], a: 9.35, b: 10.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A DAUGHTER', 'SOLD AS A SLAVE'], a: 11.1, b: 12.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOT FREE', 'LIKE THE MEN'], a: 12.6, b: 14.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IF HER MASTER', 'WITHHELD'], a: 14.45, b: 15.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOOD'], a: 15.75, b: 16.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['CLOTHING'], a: 16.5, b: 17.1, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MARRIAGE', 'RIGHTS'], a: 17.15, b: 18.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SHE COULD', 'LEAVE'], a: 18.4, b: 19.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['KILLED ON', 'PURPOSE'], a: 20.15, b: 21.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE WAS', 'TO DIE'], a: 21.35, b: 22.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['KILLED BY', 'ACCIDENT'], a: 22.95, b: 24.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FLEE TO A', 'PLACE OF REFUGE'], a: 24.7, b: 26.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A QUARREL', 'A MAN HURT'], a: 27.45, b: 29.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE ATTACKER', 'PAYS'], a: 29.55, b: 30.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['FOR HIS', 'LOST TIME'], a: 30.55, b: 31.65, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AND FULL', 'HEALING'], a: 31.7, b: 32.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A SLAVE DIES', 'UNDER THE ROD'], a: 33.4, b: 36.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE ACT IS', 'AVENGED'], a: 36.25, b: 37.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ONE DAY', 'OR TWO'], a: 38.3, b: 40.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE MASTER', 'NOT PUNISHED'], a: 40.35, b: 42.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE SLAVE WAS', 'HIS PROPERTY'], a: 42.4, b: 44.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MEN FIGHTING'], a: 44.8, b: 46.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A PREGNANT', 'WOMAN'], a: 46.25, b: 47.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['SHE', 'MISCARRIED'], a: 47.25, b: 48.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NO FURTHER', 'INJURY'], a: 48.25, b: 50.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE OFFENDER PAYS', 'WHAT HER HUSBAND', 'DEMANDS'], a: 50.45, b: 52.8, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['IF INJURY', 'FOLLOWED'], a: 53.1, b: 54.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['LIFE FOR', 'LIFE'], a: 54.65, b: 55.8, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['EYE FOR', 'EYE'], a: 55.85, b: 56.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A MASTER', 'KNOCKS OUT'], a: 57.6, b: 59.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EYE OR', 'TOOTH'], a: 59.25, b: 60.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE SLAVE', 'WENT FREE'], a: 60.45, b: 62.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THESE LAWS', 'SET LIMITS'], a: 63.45, b: 64.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHERE PEOPLE', 'WERE OWNED'], a: 64.95, b: 66.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['JESUS CALLED FOR', 'DEEPER JUSTICE'], a: 67.85, b: 69.9, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['NO PERSON MAY BE', 'BOUGHT OR SOLD'], a: 70.3, b: 73.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['SOMEONE NEAR YOU', 'HAS LITTLE POWER'], a: 74.65, b: 76.5, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['A WORKER'], a: 76.85, b: 77.55, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A STRANGER'], a: 77.65, b: 78.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A CHILD'], a: 78.45, b: 79.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NOTICE THEM'], a: 80.45, b: 81.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TREAT THEM', 'WITH JUSTICE'], a: 81.35, b: 82.8, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 71', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 21', 1.1, 2.0], ['EXODUS 21', 2.25, 3.6], ['EXODUS 21', 3.85, 4.8], ['EXODUS 21', 5.9, 6.5], ['EXODUS 21', 6.75, 7.95], ['EXODUS 21', 8.2, 9.3], ['EXODUS 21', 9.55, 10.4], ['EXODUS 21', 11.3, 12.55], ['EXODUS 21', 12.8, 14.1], ['EXODUS 21', 14.65, 15.7], ['EXODUS 21', 15.95, 16.45], ['EXODUS 21', 16.7, 17.1], ['EXODUS 21', 17.35, 18.3], ['EXODUS 21', 18.6, 19.4], ['EXODUS 21', 20.35, 21.3], ['EXODUS 21', 21.55, 22.6], ['EXODUS 21', 23.15, 24.6], ['EXODUS 21', 24.9, 26.65], ['EXODUS 21', 27.65, 29.2], ['EXODUS 21', 29.75, 30.5], ['EXODUS 21', 30.75, 31.65], ['EXODUS 21', 31.9, 32.6], ['EXODUS 21', 33.6, 36.1], ['EXODUS 21', 36.45, 37.95], ['EXODUS 21', 38.5, 40.3], ['EXODUS 21', 40.55, 42.0], ['EXODUS 21', 42.6, 44.0], ['EXODUS 21', 45.0, 46.2], ['EXODUS 21', 46.45, 47.2], ['EXODUS 21', 47.45, 48.2], ['EXODUS 21', 48.45, 50.2], ['EXODUS 21', 50.65, 52.8], ['EXODUS 21', 53.3, 54.5], ['EXODUS 21', 54.85, 55.8], ['EXODUS 21', 56.05, 56.75], ['EXODUS 21', 57.8, 59.2], ['EXODUS 21', 59.45, 60.4], ['EXODUS 21', 60.65, 62.0]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 21', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


