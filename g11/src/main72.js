// The Living Word Films, Episode 72 - Exodus 22. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world72.js';
import { makeReflect, RT } from './reflect72.js';
import { makeEnding, endingReady, drawEnding } from './end72.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs72.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 8.0, b1 16.6, b2 24.0, c1 33.0, c2 41.4, d1 47.1, d2 55.1, h1 63.3, h2 69.6, h3 73.5, h4 81.6, i 85.3
// phases of the world: 0-4.4 the LORD gives Moses more laws for his people (22:1) | 4.4-15.8 the thief pays back, the animals that graze and the fire that burns a neighbor's grain, the loss made good (22:1-6) | 15.8-23.4 goods left in care go missing, the oath before God (22:7-11) | 23.4-38.0 the foreigner, the widow and the orphan: the laws turn to those no one protects, the cry that the LORD hears (22:21-23) | 38.0-54.9 the loan without interest, the cloak taken as a pledge and returned before sunset (22:25-27) | 54.9-62.9 the cry of the poor man, the compassion of the LORD (22:27): the same light on all of them
const S1 = [K(0.0, 0.0, P3(8.0, 6.3, 0.55), 276, 12, 5.0, { dy: 60 }), K(0.0, 4.5, P3(8.3, 6.3, 0.55), 262, 9, 3.6, { dy: 60 })];
const S2 = [K(4.4, 4.4, P3(-3.0, 4.2, 0.5), 8, 5, 3.0, { dy: 60 }), K(4.4, 7.7, P3(-3.9, 4.15, 0.5), 0, 5, 2.4, { dy: 60 })];
const S3 = [K(7.6, 7.6, P3(-5.5, 9.6, 0.25), 30, 46, 3.3, { dy: 60 }), K(7.6, 11.0, P3(-5.5, 9.6, 0.25), 42, 40, 2.9, { dy: 60 })];
const S4 = [K(10.9, 10.9, P3(-5.2, 9.5, 0.35), 62, 28, 4.6, { dy: 60 }), K(10.9, 13.1, P3(-5.2, 9.5, 0.35), 48, 24, 4.0, { dy: 60 })];
const S5 = [K(13.0, 13.0, P3(-4.3, 9.3, 0.35), 85, 17, 2.7, { dy: 60 }), K(13.0, 15.9, P3(-4.3, 9.3, 0.35), 97, 15, 2.3, { dy: 60 })];
const S6 = [K(15.8, 15.8, P3(-4.0, 3.85, 0.4), 345, 4, 2.0, { dy: 60 }), K(15.8, 19.1, P3(-4.0, 3.85, 0.4), 352, 4, 1.7, { dy: 60 })];
const S7 = [K(19.0, 19.0, P3(-4.4, 3.82, 0.5), 10, 2, 1.5, { dy: 60 }), K(19.0, 23.5, P3(-4.4, 3.82, 0.5), 4, 2, 1.2, { dy: 60 })];
const S8 = [K(23.4, 23.4, P3(5.5, 9.0, 0.3), 200, 22, 7.5, { dy: 60 }), K(23.4, 27.0, P3(5.5, 9.0, 0.3), 190, 17, 6.5, { dy: 60 })];
const S9 = [K(26.9, 26.9, P3(8.7, 9.6, 0.4), 125, 8, 2.5, { dy: 60 }), K(26.9, 29.1, P3(8.7, 9.6, 0.4), 140, 8, 2.2, { dy: 60 })];
const S10 = [K(29.0, 29.0, P3(8.6, 9.8, 0.45), 150, 8, 2.4, { dy: 60 }), K(29.0, 32.5, P3(8.6, 9.8, 0.45), 165, 8, 2.0, { dy: 60 })];
const S11 = [K(32.4, 32.4, P3(4.7, 10.3, 0.3), 195, 12, 2.0, { dy: 60 }), K(32.4, 35.7, P3(4.7, 10.3, 0.3), 188, 12, 1.6, { dy: 60 })];
const S12 = [K(35.6, 35.6, P3(4.8, 10.4, 0.5), 190, 3, 1.4, { dy: 60 }), K(35.6, 38.1, P3(4.8, 10.4, 0.5), 185, 3, 1.2, { dy: 60 })];
const S13 = [K(38.0, 38.0, P3(4.8, 10.4, 0.7), 185, 3, 1.5, { dy: 60 }), K(38.0, 41.0, P3(4.8, 10.4, 0.6), 182, 11, 3.3, { dy: 60 })];
const S14 = [K(40.9, 40.9, P3(-3.4, 4.2, 0.45), 335, 5, 2.0, { dy: 60 }), K(40.9, 45.4, P3(-3.4, 4.2, 0.45), 350, 5, 1.7, { dy: 60 })];
const S15 = [K(45.3, 45.3, P3(-3.3, 4.25, 0.5), 15, 5, 1.5, { dy: 60 }), K(45.3, 49.0, P3(-3.3, 4.25, 0.5), 5, 5, 1.2, { dy: 60 })];
const S16 = [K(48.9, 48.9, P3(-3.3, 4.3, 0.45), 78, 5, 1.8, { dy: 60 }), K(48.9, 50.9, P3(-3.6, 4.25, 0.45), 90, 5, 1.5, { dy: 60 })];
const S17 = [K(50.8, 50.8, P3(-4.35, 3.85, 0.35), 345, 6, 1.4, { dy: 60 }), K(50.8, 55.0, P3(-4.35, 3.85, 0.35), 355, 6, 1.2, { dy: 60 })];
const S18 = [K(54.9, 54.9, P3(-4.4, 3.85, 0.55), 10, 2, 1.2, { dy: 60 }), K(54.9, 58.1, P3(-4.4, 3.85, 0.55), 3, 2, 1.0, { dy: 60 })];
const S19 = [K(58.0, 58.0, P3(5.8, 9.3, 0.5), 195, 12, 6.0, { dy: 60 }), K(58.0, 62.9, P3(5.8, 9.3, 0.5), 207, 17, 7.6, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hall', S1, { xin: 0 }), landShot('thief', S2, { xin: 0 }), landShot('graze', S3, { xin: 0 }), landShot('fire', S4, { xin: 0 }), landShot('good', S5, { xin: 0 }), landShot('care', S6, { xin: 0 }), landShot('swear', S7, { xin: 0 }), landShot('turn', S8, { xin: 0 }), landShot('stranger', S9, { xin: 0 }), landShot('egypt', S10, { xin: 0 }), landShot('widow', S11, { xin: 0 }), landShot('cry', S12, { xin: 0 }), landShot('listen', S13, { xin: 0 }), landShot('lend', S14, { xin: 0 }), landShot('pledge', S15, { xin: 0 }), landShot('sunset', S16, { xin: 0 }), landShot('sleep', S17, { xin: 0 }), landShot('cry2', S18, { xin: 0 }), landShot('equal', S19, { xin: 0 }),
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
  { l: ['AT SINAI'], a: 0.9, b: 2.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MORE LAWS', 'FOR HIS PEOPLE'], a: 2.05, b: 3.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A THIEF', 'MUST PAY BACK'], a: 4.5, b: 6.55, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ANIMALS', 'GRAZE'], a: 8.05, b: 9.25, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ["A NEIGHBOR'S", 'FIELD'], a: 9.3, b: 10.45, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A FIRE', 'SPREADS'], a: 10.95, b: 12.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE GRAIN', 'BURNS'], a: 12.15, b: 13.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MAKE IT', 'GOOD'], a: 13.75, b: 15.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['GOODS LEFT', 'IN CARE'], a: 16.65, b: 18.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GO MISSING'], a: 18.35, b: 19.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE SWEARS', 'BEFORE GOD'], a: 19.4, b: 20.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HE DID NOT', 'TAKE THEM'], a: 21.0, b: 22.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE LAWS', 'TURN'], a: 24.1, b: 25.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TO THOSE NO', 'ONE PROTECTS'], a: 25.25, b: 26.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['DO NOT', 'OPPRESS'], a: 27.4, b: 28.25, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A FOREIGNER'], a: 28.3, b: 29.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['YOU WERE', 'FOREIGNERS'], a: 29.15, b: 30.25, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN EGYPT'], a: 30.3, b: 31.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['DO NOT', 'WRONG'], a: 33.05, b: 33.95, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE WIDOW'], a: 34.05, b: 34.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE ORPHAN'], a: 34.75, b: 35.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IF THEY', 'CRY OUT'], a: 35.85, b: 36.95, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SAYS', 'THE LORD'], a: 37.05, b: 37.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I WILL', 'SURELY LISTEN'], a: 38.3, b: 40.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['LEND MONEY', 'TO THE POOR'], a: 41.45, b: 43.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NO', 'INTEREST'], a: 43.55, b: 45.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A CLOAK', 'AS A PLEDGE'], a: 47.15, b: 48.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['RETURN IT', 'BEFORE SUNSET'], a: 49.3, b: 50.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['HIS ONLY', 'COVERING'], a: 51.3, b: 52.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOR SLEEPING'], a: 52.65, b: 54.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IF HE', 'CRIES OUT'], a: 55.15, b: 56.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I WILL', 'LISTEN'], a: 56.7, b: 57.9, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['FOR I AM', 'COMPASSIONATE'], a: 58.35, b: 60.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN THE MIDDLE', 'OF THESE LAWS'], a: 63.45, b: 64.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD STOPS'], a: 64.45, b: 65.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A CLOAK'], a: 65.4, b: 65.95, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A WIDOW'], a: 66.3, b: 66.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A FOREIGNER'], a: 66.9, b: 68.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE LISTENS'], a: 69.7, b: 70.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHEN THE POWERLESS', 'CRY OUT'], a: 70.35, b: 72.4, y: 330, size: 80, glow: 1, maxW: 980 },
  { l: ['SOMEONE NEAR YOU', 'IS UNSEEN'], a: 73.55, b: 75.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE NEW STUDENT'], a: 76.0, b: 76.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE LONELY', 'NEIGHBOR'], a: 76.8, b: 77.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE WORKER', 'NOBODY GREETS'], a: 78.05, b: 79.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['BE THE ONE', 'WHO NOTICES'], a: 81.65, b: 82.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD', 'ALREADY HAS'], a: 83.0, b: 84.6, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 72', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 22', 1.1, 2.0], ['EXODUS 22', 2.25, 3.9], ['EXODUS 22', 4.7, 6.55], ['EXODUS 22', 8.25, 9.25], ['EXODUS 22', 9.5, 10.45], ['EXODUS 22', 11.15, 12.1], ['EXODUS 22', 12.35, 13.4], ['EXODUS 22', 13.95, 15.4], ['EXODUS 22', 16.85, 18.3], ['EXODUS 22', 18.55, 19.3], ['EXODUS 22', 19.6, 20.95], ['EXODUS 22', 21.2, 22.9], ['EXODUS 22', 24.3, 25.2], ['EXODUS 22', 25.45, 26.85], ['EXODUS 22', 27.6, 28.25], ['EXODUS 22', 28.5, 29.0], ['EXODUS 22', 29.35, 30.25], ['EXODUS 22', 30.5, 31.6], ['EXODUS 22', 33.25, 33.95], ['EXODUS 22', 34.25, 34.7], ['EXODUS 22', 34.95, 35.55], ['EXODUS 22', 36.05, 36.95], ['EXODUS 22', 37.25, 37.95], ['EXODUS 22', 38.5, 40.0], ['EXODUS 22', 41.65, 43.15], ['EXODUS 22', 43.75, 45.15], ['EXODUS 22', 47.35, 48.85], ['EXODUS 22', 49.5, 50.75], ['EXODUS 22', 51.5, 52.6], ['EXODUS 22', 52.85, 54.0], ['EXODUS 22', 55.35, 56.3], ['EXODUS 22', 56.9, 57.9], ['EXODUS 22', 58.55, 60.6]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 22', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


