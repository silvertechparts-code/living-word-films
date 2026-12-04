// The Living Word Films, Episode 69 - Exodus 19. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world69.js';
import { makeReflect, RT } from './reflect69.js';
import { makeEnding, endingReady, drawEnding } from './end69.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs69.js';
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
const SHK_R = [46.15, 46.85, 53.9, 55.3, 56.9], SHK_F = [43.05, 43.9, 45.0, 46.15, 47.4, 48.9, 49.9, 51.3, 52.55, 53.3, 54.6, 56.2, 57.5, 58.0, 59.3];
const SHAKE = t => {   // the third day: the camera shakes with the camp (in pixels of the 1080 x 1920 frame)
  if (t < 44.9 || t > 60.5) return [0, 0];
  const env = Math.min(1, (t - 44.9) / 1.2) * (1 - smooth(59.2, 60.5, t));
  let a = env * (1.3 + 1.1 * smooth(50.5, 52, t));
  for (const tr of SHK_R) if (t > tr) a += 9 * Math.exp(-(t - tr) * 5.5);
  for (const tf of SHK_F) if (t > tf) a += 3.2 * Math.exp(-(t - tf) * 10);
  return [a * (Math.sin(t * 47) + .6 * Math.sin(t * 83 + 1)), a * (Math.sin(t * 53 + 2) + .6 * Math.sin(t * 71))];
};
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 6.2, b1 13.8, b2 22.0, c1 28.8, c2 33.6, d1 41.8, d2 50.6, h1 61.8, h2 68.2, h3 72.4, h4 78.4, i 85.3
// phases of the world: 0-6.2 the camp of Israel before the mountain; Moses leaves it | 6.2-13.8 Moses climbs to the ledge; the LORD calls to him: you saw what I did to Egypt | 13.8-22.0 the covenant offered: a treasured possession, a kingdom of priests, a holy nation; Moses comes down | 22.0-28.8 he tells the elders; all the people answer: we will do | 28.8-33.6 they wash their clothes | 33.6-41.8 Moses sets the limit around the mountain; the horn | 41.8-50.6 the third morning: thunder, lightning, a thick cloud, a very loud horn; the camp trembles | 50.6-60.6 smoke and fire on Sinai, the mountain shakes; Moses speaks and God answers in thunder
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, -2.6), 15, 2, 11.0, { dy: 60 }), K(0.0, 4.2, P3(7.2, -0.6, -2.4), 8, 3, 9.2, { dy: 60 })];
const S2 = [K(4.1, 4.1, P3(5.0, 5.8, 0.9), 20, 8, 3.6, { dy: 60 }), K(4.1, 6.3, P3(5.3, 5.0, 0.9), 12, 9, 3.2, { dy: 60 })];
const S3 = [K(6.2, 6.2, P3(5.1, 3.4, 0.7), 25, 10, 3.6, { dy: 60 }), K(6.2, 9.6, P3(5.0, 1.4, 0.8), 30, 10, 3.2, { dy: 60 })];
const S4 = [K(9.5, 9.5, P3(5.5, 0.5, 0.9), 25, 6, 3.0, { dy: 60 }), K(9.5, 13.9, P3(5.5, 0.5, 0.9), 15, 5, 2.3, { dy: 60 })];
const S5 = [K(13.8, 13.8, P3(5.5, 0.5, 0.8), 340, 5, 1.5, { dy: 60 }), K(13.8, 17.6, P3(5.5, 0.5, 0.8), 330, 4, 1.3, { dy: 60 })];
const S6 = [K(17.5, 17.5, P3(6.1, 4.7, 0.9), 5, 15, 4.8, { dy: 60 }), K(17.5, 22.1, P3(6.4, 4.6, 0.9), -5, 14, 4.0, { dy: 60 })];
const S7 = [K(22.0, 22.0, P3(6.9, 5.1, 0.6), 340, 18, 2.6, { dy: 60 }), K(22.0, 24.9, P3(6.9, 5.1, 0.6), 330, 17, 2.2, { dy: 60 })];
const S8 = [K(24.8, 24.8, P3(7.2, 5.9, 0.9), 350, 16, 5.5, { dy: 60 }), K(24.8, 28.9, P3(7.2, 5.9, 0.9), 355, 15, 4.8, { dy: 60 })];
const S9 = [K(28.8, 28.8, P3(8.2, 8.4, 0.35), 250, 10, 3.0, { dy: 60 }), K(28.8, 33.7, P3(8.2, 8.3, 0.35), 235, 11, 2.6, { dy: 60 })];
const S10 = [K(33.6, 33.6, P3(7.2, 3.9, 0.3), 35, 8, 5.6, { dy: 60 }), K(33.6, 37.4, P3(7.2, 3.9, 0.3), 25, 8, 4.8, { dy: 60 })];
const S11 = [K(37.3, 37.3, P3(5.9, 5.2, 0.9), 345, 12, 2.2, { dy: 60 }), K(37.3, 41.9, P3(6.0, 5.2, 1.0), 355, 11, 1.9, { dy: 60 })];
const S12 = [K(41.8, 41.8, P3(7.2, -0.6, -2.4), 335, 4, 8.0, { dy: 60 }), K(41.8, 45.0, P3(7.2, -0.6, -2.2), 345, 4, 7.0, { dy: 60 })];
const S13 = [K(44.9, 44.9, P3(7.2, -0.6, -1.8), 25, 3, 7.0, { dy: 60 }), K(44.9, 47.2, P3(7.2, -0.6, -1.8), 15, 3, 6.4, { dy: 60 })];
const S14 = [K(47.1, 47.1, P3(7.2, 5.8, 0.7), 350, 15, 3.2, { dy: 60 }), K(47.1, 50.7, P3(7.0, 5.6, 0.7), 358, 14, 2.6, { dy: 60 })];
const S15 = [K(50.6, 50.6, P3(7.2, -0.6, -0.4), 320, 6, 6.0, { dy: 60 }), K(50.6, 54.7, P3(7.2, -0.6, -0.4), 330, 6, 5.0, { dy: 60 })];
const S16 = [K(54.6, 54.6, P3(7.2, 4.4, 1.1), 335, 13, 2.5, { dy: 60 }), K(54.6, 58.3, P3(7.2, 4.4, 1.1), 345, 12, 2.0, { dy: 60 })];
const S17 = [K(58.2, 58.2, P3(7.2, 1.2, -0.5), 0, 12, 5.5, { dy: 60 }), K(58.2, 60.6, P3(7.2, 1.2, -0.5), 0, 12, 9.0, { dy: 60 })];
const LBL = [[0, .45], [6.1, .45], [6.5, .55], [41.7, .55], [43.0, .62], [50.5, .62], [51.5, .7], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [6.1, .5], [6.5, .58], [41.7, .58], [43.0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('peak', S1, { xin: 0 }), landShot('camp', S2, { xin: 0 }), landShot('climb', S3, { xin: 0 }), landShot('ledge', S4, { xin: 0 }), landShot('hear', S5, { xin: 0 }), landShot('nation', S6, { xin: 0 }), landShot('elders', S7, { xin: 0 }), landShot('answer', S8, { xin: 0 }), landShot('wash', S9, { xin: 0 }), landShot('limits', S10, { xin: 0 }), landShot('horn', S11, { xin: 0 }), landShot('dawn', S12, { xin: 0 }), landShot('blast', S13, { xin: 0 }), landShot('tremble', S14, { xin: 0 }), landShot('smoke', S15, { xin: 0 }), landShot('answerth', S16, { xin: 0 }), landShot('end', S17, { xin: 0 }),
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
  { l: ['ISRAEL CAMPED', 'BEFORE SINAI'], a: 2.95, b: 5.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MOSES WENT UP', 'TO GOD'], a: 6.25, b: 8.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['YOU SAW WHAT', 'I DID TO EGYPT'], a: 9.3, b: 11.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['I CARRIED YOU', 'TO MYSELF'], a: 11.1, b: 13.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OBEY ME', 'KEEP MY COVENANT'], a: 13.85, b: 16.0, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MY TREASURED', 'POSSESSION'], a: 16.25, b: 18.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A KINGDOM', 'OF PRIESTS'], a: 18.3, b: 19.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['A HOLY', 'NATION'], a: 19.85, b: 21.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['MOSES TOLD', 'THE ELDERS'], a: 22.05, b: 23.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PEOPLE', 'ANSWERED'], a: 23.9, b: 25.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['EVERYTHING', 'THE LORD SAID'], a: 25.35, b: 27.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WE WILL', 'DO IT'], a: 27.1, b: 28.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WASH YOUR', 'CLOTHES'], a: 29.95, b: 31.15, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BE READY FOR', 'THE THIRD DAY'], a: 31.2, b: 33.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['LIMITS AROUND', 'THE MOUNTAIN'], a: 33.9, b: 35.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['NO ONE', 'MAY TOUCH IT'], a: 36.15, b: 37.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ONLY WHEN THE', "RAM'S HORN SOUNDS"], a: 37.8, b: 39.75, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['MAY THEY', 'GO UP'], a: 39.8, b: 41.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE THIRD', 'MORNING'], a: 41.85, b: 42.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THUNDER'], a: 42.95, b: 43.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['LIGHTNING'], a: 43.8, b: 44.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A THICK', 'CLOUD'], a: 44.5, b: 45.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A VERY LOUD', 'HORN'], a: 45.5, b: 46.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE WHOLE CAMP', 'TREMBLED'], a: 47.1, b: 48.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SMOKE COVERED', 'SINAI'], a: 50.65, b: 52.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD CAME', 'DOWN IN FIRE'], a: 52.1, b: 54.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE MOUNTAIN', 'SHOOK'], a: 54.1, b: 55.45, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MOSES', 'SPOKE'], a: 55.6, b: 56.75, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['GOD ANSWERED', 'IN THUNDER'], a: 56.9, b: 58.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEFORE ANY', 'COMMAND'], a: 61.85, b: 63.0, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['GOD REMINDED', 'ISRAEL'], a: 63.1, b: 64.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WHAT HE', 'HAD DONE'], a: 64.75, b: 65.75, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HE CARRIED THEM', 'TO HIMSELF'], a: 65.85, b: 67.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEIR YES', 'CAME AFTER', 'THE RESCUE'], a: 68.25, b: 70.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['OUR YES TO GOD', 'IS AN ANSWER'], a: 72.45, b: 74.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['TO WHAT HE HAS', 'ALREADY DONE'], a: 74.55, b: 76.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['REMEMBER WHAT', 'HE CARRIED YOU', 'THROUGH'], a: 78.45, b: 80.3, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['LET YOUR YES', 'BEGIN THERE'], a: 80.4, b: 82.5, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 69', .6, 2.8, 252, { size: 28, track: 7 });
  [['EXODUS 19', 3.15, 5.9], ['EXODUS 19', 6.45, 8.0], ['EXODUS 19', 9.5, 11.0], ['EXODUS 19', 11.3, 13.2], ['EXODUS 19', 14.05, 16.0], ['EXODUS 19', 16.45, 18.1], ['EXODUS 19', 18.5, 19.7], ['EXODUS 19', 20.05, 21.3], ['EXODUS 19', 22.25, 23.5], ['EXODUS 19', 24.1, 25.2], ['EXODUS 19', 25.55, 27.0], ['EXODUS 19', 27.3, 28.6], ['EXODUS 19', 30.15, 31.15], ['EXODUS 19', 31.4, 33.3], ['EXODUS 19', 34.1, 35.95], ['EXODUS 19', 36.35, 37.7], ['EXODUS 19', 38.0, 39.75], ['EXODUS 19', 40.0, 41.5], ['EXODUS 19', 42.05, 42.85], ['EXODUS 19', 43.15, 43.7], ['EXODUS 19', 44.0, 44.45], ['EXODUS 19', 44.7, 45.4], ['EXODUS 19', 45.7, 46.95], ['EXODUS 19', 47.3, 48.9], ['EXODUS 19', 50.85, 52.0], ['EXODUS 19', 52.3, 54.0], ['EXODUS 19', 54.3, 55.45], ['EXODUS 19', 55.8, 56.75], ['EXODUS 19', 57.1, 58.9]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 19', 61.9, 73.0, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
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


