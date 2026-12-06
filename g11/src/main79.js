// The Living Word Films, Episode 79 - Exodus 29. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world79.js';
import { makeReflect, RT } from './reflect79.js';
import { makeEnding, endingReady, drawEnding } from './end79.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs79.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 8.55, b1 15.4, b2 23.9, c1 29.75, c2 38.2, d1 45.15, d2 52.3, h1 63.2, h2 68.9, h3 72.9, h4 80.5, i 85.3
// phases of the world: 0-2.3 the LORD gave Moses the rite (29:1) | 2.3-5.0 Aaron and his sons come into the court (29:1) | 5.0-8.5 they are washed at the entrance of the tent (29:4) | 8.5-11.2 Aaron is dressed in the sacred garments (29:5-6) | 11.2-14.2 the anointing oil is poured on his head (29:7) | 14.2-19.3 his sons in tunics, sashes and caps (29:8-9) | 19.3-23.4 the priesthood is theirs by a perpetual statute (29:9) | 23.4-26.3 seven days of offerings (29:35-36) | 26.3-29.2 the priests are consecrated (29:35-37) | 29.2-38.0 two yearling lambs a day, one in the morning and one at twilight (29:38-41) | 38.0-44.9 fine flour mixed with crushed olive oil, a drink offering of wine (29:40) | 44.9-52.0 there the LORD will meet them and speak, and his glory will make the place holy (29:42-43) | 52.0-62.9 he will dwell among the Israelites and be their God; they will know that he brought them out of Egypt (29:45-46)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 2.4, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.3, 2.3, P3(10.3, 4.3, 0.2), 120, 16, 1.2, { dy: 40 }), K(2.3, 5.1, P3(10.2, 4.3, 0.2), 108, 16, 1.05, { dy: 40 })];
const S3 = [K(5.0, 5.0, P3(9.65, 4.25, 0.27), 5, 16, 0.8, { dy: 40 }), K(5.0, 8.6, P3(9.65, 4.25, 0.27), 12, 16, 0.7, { dy: 40 })];
const S4 = [K(8.5, 8.5, P3(9.85, 4.25, 0.22), 350, 14, 0.62, { dy: 40 }), K(8.5, 11.3, P3(9.85, 4.25, 0.22), 348, 14, 0.55, { dy: 40 })];
const S5 = [K(11.2, 11.2, P3(9.68, 4.25, 0.26), 8, 24, 0.5, { dy: 40 }), K(11.2, 14.3, P3(9.68, 4.25, 0.26), 14, 24, 0.45, { dy: 40 })];
const S6 = [K(14.2, 14.2, P3(11.0, 3.95, 0.17), 14, 12, 1.3, { dy: 40 }), K(14.2, 17.15, P3(11.0, 3.95, 0.17), 2, 12, 1.15, { dy: 40 })];
const S7 = [K(17.05, 17.05, P3(10.95, 3.95, 0.2), 18, 14, 1.2, { dy: 40 }), K(17.05, 19.4, P3(10.95, 3.95, 0.2), 26, 14, 1.1, { dy: 40 })];
const S8 = [K(19.3, 19.3, P3(10.8, 3.95, 0.2), 0, 20, 1.5, { dy: 40 }), K(19.3, 23.5, P3(10.8, 3.95, 0.2), 8, 20, 1.3, { dy: 40 })];
const S9 = [K(23.4, 23.4, P3(10.35, 4.95, 0.45), 335, 14, 1.3, { dy: 40 }), K(23.4, 26.4, P3(10.35, 4.95, 0.45), 345, 18, 1.1, { dy: 40 })];
const S10 = [K(26.3, 26.3, P3(10.8, 3.95, 0.22), 0, 8, 1.5, { dy: 40 }), K(26.3, 29.3, P3(10.8, 3.95, 0.22), 0, 8, 1.25, { dy: 40 })];
const S11 = [K(29.2, 29.2, P3(9.6, 4.93, 0.12), 25, 20, 0.9, { dy: 40 }), K(29.2, 34.0, P3(9.6, 4.93, 0.12), 32, 20, 0.8, { dy: 40 })];
const S12 = [K(33.9, 33.9, P3(9.78, 4.78, 0.2), 15, 22, 0.9, { dy: 40 }), K(33.9, 35.6, P3(9.78, 4.78, 0.2), 10, 22, 0.8, { dy: 40 })];
const S13 = [K(35.5, 35.5, P3(9.78, 4.78, 0.2), 5, 18, 0.9, { dy: 40 }), K(35.5, 38.1, P3(9.78, 4.78, 0.2), 10, 18, 0.8, { dy: 40 })];
const S14 = [K(38.0, 38.0, P3(9.9, 4.2, 0.2), 355, 22, 0.65, { dy: 40 }), K(38.0, 42.0, P3(9.9, 4.2, 0.2), 355, 22, 0.55, { dy: 40 })];
const S15 = [K(41.9, 41.9, P3(9.95, 4.7, 0.2), 345, 20, 0.65, { dy: 40 }), K(41.9, 45.0, P3(9.95, 4.7, 0.2), 345, 20, 0.55, { dy: 40 })];
const S16 = [K(44.9, 44.9, P3(9.5, 4.95, 0.25), 125, 20, 1.4, { dy: 40 }), K(44.9, 48.6, P3(9.5, 4.95, 0.25), 115, 20, 1.2, { dy: 40 })];
const S17 = [K(48.5, 48.5, P3(8.6, 4.95, 0.55), 90, 18, 2.6, { dy: 60 }), K(48.5, 52.1, P3(8.6, 4.95, 0.55), 75, 18, 2.2, { dy: 60 })];
const S18 = [K(52.0, 52.0, P3(8.5, 4.95, 0.5), 50, 22, 3.6, { dy: 100 }), K(52.0, 55.6, P3(8.5, 4.95, 0.5), 30, 30, 4.4, { dy: 100 })];
const S19 = [K(55.5, 55.5, P3(6.0, 6.8, 0.3), 120, 18, 5.0, { dy: 120 }), K(55.5, 58.6, P3(6.0, 6.8, 0.3), 120, 18, 5.0, { dy: 120 })];
const S20 = [K(58.5, 58.5, P3(8.0, 4.95, 0.4), 335, 14, 3.5, { dy: 150 }), K(58.5, 62.9, P3(8.0, 4.95, 0.4), 345, 14, 3.9, { dy: 150 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('come', S2, { xin: 0 }), landShot('wash', S3, { xin: 0 }), landShot('dress', S4, { xin: 0 }), landShot('oil', S5, { xin: 0 }), landShot('tunics', S6, { xin: 0 }), landShot('caps', S7, { xin: 0 }), landShot('statute', S8, { xin: 0 }), landShot('seven', S9, { xin: 0 }), landShot('consecrated', S10, { xin: 0 }), landShot('lambs', S11, { xin: 0 }), landShot('morning', S12, { xin: 0 }), landShot('twilight', S13, { xin: 0 }), landShot('flour', S14, { xin: 0 }), landShot('wine', S15, { xin: 0 }), landShot('meet', S16, { xin: 0 }), landShot('glory', S17, { xin: 0 }), landShot('dwell', S18, { xin: 0 }), landShot('out', S19, { xin: 0 }), landShot('among', S20, { xin: 0 }),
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
  { l: ['THE LORD GAVE', 'MOSES'], a: 0.5, b: 1.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE RITE'], a: 1.85, b: 2.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 2.75, b: 3.9, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['MADE', 'PRIESTS'], a: 3.95, b: 4.95, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WASHED'], a: 5.1, b: 5.95, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AT THE TENT', 'ENTRANCE'], a: 6.0, b: 7.1, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON IS', 'DRESSED'], a: 8.6, b: 9.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE SACRED', 'GARMENTS'], a: 9.7, b: 10.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE ANOINTING', 'OIL'], a: 11.3, b: 12.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['POURED ON', 'HIS HEAD'], a: 12.75, b: 13.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HIS SONS'], a: 15.45, b: 16.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TUNICS'], a: 16.7, b: 17.45, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SASHES'], a: 17.6, b: 18.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AND CAPS'], a: 18.25, b: 18.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIESTHOOD', 'WOULD BE THEIRS'], a: 19.5, b: 21.05, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A PERPETUAL', 'STATUTE'], a: 21.15, b: 22.6, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FOR SEVEN', 'DAYS'], a: 24.0, b: 24.98, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OFFERINGS', 'WERE MADE'], a: 25.0, b: 26.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS', 'CONSECRATED'], a: 26.55, b: 28.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EVERY DAY'], a: 29.8, b: 30.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWO YEARLING', 'LAMBS'], a: 30.45, b: 31.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OFFERED AT', 'THE ENTRANCE'], a: 31.7, b: 33.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ONE IN', 'THE MORNING'], a: 34.2, b: 35.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['ONE AT', 'TWILIGHT'], a: 35.75, b: 36.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WITH EACH', 'LAMB'], a: 38.25, b: 39.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FINE FLOUR'], a: 39.1, b: 40.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['CRUSHED', 'OLIVE OIL'], a: 40.4, b: 41.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A DRINK OFFERING', 'OF WINE'], a: 42.2, b: 43.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THERE THE', 'LORD SAID'], a: 45.2, b: 46.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['I WILL MEET', 'YOU AND SPEAK'], a: 46.85, b: 48.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MY GLORY WILL', 'MAKE THE', 'PLACE HOLY'], a: 48.65, b: 50.9, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['I WILL DWELL', 'AMONG THE', 'ISRAELITES'], a: 52.35, b: 54.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['AND BE', 'THEIR GOD'], a: 54.35, b: 55.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEY SHALL', 'KNOW'], a: 55.9, b: 56.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['I BROUGHT THEM', 'OUT OF EGYPT'], a: 56.9, b: 58.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TO DWELL', 'AMONG THEM'], a: 58.65, b: 59.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWICE A DAY'], a: 63.25, b: 64.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['EVERY DAY'], a: 64.15, b: 64.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ISRAEL WAS', 'TOLD'], a: 65.2, b: 66.25, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TO COME TO', 'THE ALTAR'], a: 66.3, b: 67.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD PROMISED'], a: 68.95, b: 70.05, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THERE I WILL', 'MEET YOU'], a: 70.25, b: 71.45, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['PRAYER FEELS', 'SMALL'], a: 73.2, b: 74.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND REPETITIVE'], a: 74.8, b: 75.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A STEADY', 'RHYTHM'], a: 76.1, b: 77.15, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HOW A HEART', 'LEARNS TO LISTEN'], a: 77.25, b: 78.95, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['START SMALL'], a: 80.55, b: 81.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ONE MORNING'], a: 81.7, b: 82.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ONE EVENING'], a: 82.55, b: 83.35, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 79', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 29', 0.7, 1.75], ['EXODUS 29', 2.05, 2.7], ['EXODUS 29', 2.95, 3.9], ['EXODUS 29', 4.15, 4.95], ['EXODUS 29', 5.3, 5.95], ['EXODUS 29', 6.2, 7.1], ['EXODUS 29', 8.8, 9.6], ['EXODUS 29', 9.9, 10.95], ['EXODUS 29', 11.5, 12.65], ['EXODUS 29', 12.95, 13.95], ['EXODUS 29', 15.65, 16.3], ['EXODUS 29', 16.9, 17.45], ['EXODUS 29', 17.8, 18.2], ['EXODUS 29', 18.45, 18.95], ['EXODUS 29', 19.7, 21.05], ['EXODUS 29', 21.35, 22.6], ['EXODUS 29', 24.2, 24.98], ['EXODUS 29', 25.2, 26.3], ['EXODUS 29', 26.75, 28.3], ['EXODUS 29', 30.0, 30.4], ['EXODUS 29', 30.65, 31.6], ['EXODUS 29', 31.9, 33.8], ['EXODUS 29', 34.4, 35.45], ['EXODUS 29', 35.95, 36.85], ['EXODUS 29', 38.45, 39.05], ['EXODUS 29', 39.3, 40.0], ['EXODUS 29', 40.6, 41.75], ['EXODUS 29', 42.4, 43.8], ['EXODUS 29', 45.4, 46.4], ['EXODUS 29', 47.05, 48.5], ['EXODUS 29', 48.85, 50.9], ['EXODUS 29', 52.55, 54.3], ['EXODUS 29', 54.55, 55.5], ['EXODUS 29', 56.1, 56.8], ['EXODUS 29', 57.1, 58.5], ['EXODUS 29', 58.85, 59.9]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 29', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


