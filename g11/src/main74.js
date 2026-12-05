// The Living Word Films, Episode 74 - Exodus 24. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world74.js';
import { makeReflect, RT } from './reflect74.js';
import { makeEnding, endingReady, drawEnding } from './end74.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs74.js';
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
const SHAKE = t => [0, 0];   // the covenant is made calmly: no camera shake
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 10.1, b1 16.6, b2 23.5, c1 29.2, c2 36.2, d1 45.4, d2 53.8, h1 63.3, h2 70.4, h3 74.6, h4 80.8, i 85.3
// phases of the world: 0-10.0 the LORD summons Moses with Aaron, Nadab, Abihu and seventy elders: worship at a distance, Moses alone comes near (24:1-2) | 10.0-16.4 Moses tells the people the LORD's words; they answer: we will do everything (24:3) | 16.4-23.3 Moses writes it down; at dawn he builds an altar with twelve pillars (24:4) | 23.3-29.0 the book of the covenant is read aloud; we will hear and do (24:7) | 29.0-35.4 the blood is sprinkled: the blood of the covenant (24:8) | 35.4-45.2 Moses, Aaron, Nadab, Abihu and the elders see the God of Israel, sapphire beneath his feet; they eat and drink (24:9-11) | 45.2-53.6 the LORD calls Moses up for the tablets; he goes with Joshua, Aaron and Hur stay (24:12-14) | 53.6-62.9 the cloud covers Sinai, the glory like a consuming fire; forty days and nights (24:15-18)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.4), 12, 3, 10.0, { dy: 60 }), K(0.0, 2.1, P3(7.2, -0.6, 1.6), 6, 3, 8.8, { dy: 60 })];
const S2 = [K(2.0, 2.0, P3(7.0, 4.9, 0.55), 55, 7, 3.8, { dy: 60 }), K(2.0, 5.7, P3(7.0, 4.9, 0.55), 62, 7, 3.4, { dy: 60 })];
const S3 = [K(5.6, 5.6, P3(6.9, 4.8, 0.3), 82, 5, 3.4, { dy: 60 }), K(5.6, 7.5, P3(6.7, 4.8, 0.3), 90, 5, 3.0, { dy: 60 })];
const S4 = [K(7.4, 7.4, P3(5.3, 3.7, 0.55), 335, 10, 3.2, { dy: 60 }), K(7.4, 10.1, P3(5.2, 3.3, 0.6), 330, 11, 2.8, { dy: 60 })];
const S5 = [K(10.0, 10.0, P3(7.35, 5.8, 0.35), 100, 5, 3.6, { dy: 60 }), K(10.0, 13.5, P3(7.3, 5.8, 0.35), 108, 5, 3.2, { dy: 60 })];
const S6 = [K(13.4, 13.4, P3(7.2, 6.8, 0.45), 0, 6, 4.2, { dy: 60 }), K(13.4, 16.5, P3(7.2, 6.7, 0.45), 8, 6, 3.7, { dy: 60 })];
const S7 = [K(16.4, 16.4, P3(8.9, 5.3, 0.3), 46, 8, 1.05, { dy: 220 }), K(16.4, 18.4, P3(8.9, 5.3, 0.3), 54, 7, 0.9, { dy: 220 })];
const S8 = [K(18.3, 18.3, P3(7.2, 5.0, 0.3), 40, 13, 2.7, { dy: 60 }), K(18.3, 23.4, P3(7.2, 5.0, 0.3), 52, 14, 2.4, { dy: 60 })];
const S9 = [K(23.3, 23.3, P3(7.2, 5.55, 0.42), 72, 5, 2.0, { dy: 60 }), K(23.3, 25.7, P3(7.2, 5.55, 0.42), 80, 5, 1.8, { dy: 60 })];
const S10 = [K(25.6, 25.6, P3(7.2, 6.7, 0.45), 12, 7, 4.0, { dy: 60 }), K(25.6, 29.1, P3(7.2, 6.6, 0.45), 4, 7, 3.6, { dy: 60 })];
const S11 = [K(29.0, 29.0, P3(7.2, 5.7, 0.5), 85, 5, 2.5, { dy: 60 }), K(29.0, 31.5, P3(7.2, 5.7, 0.5), 95, 5, 2.2, { dy: 60 })];
const S12 = [K(31.4, 31.4, P3(7.2, 5.62, 0.48), 22, 4, 1.9, { dy: -60 }), K(31.4, 35.5, P3(7.2, 5.62, 0.5), 14, 4, 1.7, { dy: -60 })];
const S13 = [K(35.4, 35.4, P3(5.2, 2.7, 1.0), 340, 9, 4.8, { dy: 60 }), K(35.4, 40.5, P3(5.1, 2.4, 1.1), 345, 10, 4.4, { dy: 60 })];
const S14 = [K(40.4, 40.4, P3(5.8, 0.45, 1.15), 305, 4, 3.0, { dy: 60 }), K(40.4, 43.1, P3(5.8, 0.45, 1.2), 312, 5, 2.6, { dy: 60 })];
const S15 = [K(43.0, 43.0, P3(5.6, 0.6, 0.7), 42, 9, 2.4, { dy: 60 }), K(43.0, 45.3, P3(5.6, 0.6, 0.7), 52, 9, 2.1, { dy: 60 })];
const S16 = [K(45.2, 45.2, P3(5.7, 0.65, 0.85), 28, 8, 2.5, { dy: 60 }), K(45.2, 48.7, P3(5.8, 0.55, 0.9), 20, 9, 2.2, { dy: 60 })];
const S17 = [K(48.6, 48.6, P3(5.95, 0.1, 0.7), 335, 8, 2.2, { dy: 60 }), K(48.6, 50.5, P3(6.4, -0.3, 0.85), 328, 9, 1.9, { dy: 60 })];
const S18 = [K(50.4, 50.4, P3(6.2, -0.05, 1.0), 318, 6, 3.6, { dy: 60 }), K(50.4, 53.7, P3(6.5, -0.25, 1.05), 312, 6, 3.3, { dy: 60 })];
const S19 = [K(53.6, 53.6, P3(7.2, -0.3, 1.8), 22, 4, 9.0, { dy: 60 }), K(53.6, 58.1, P3(7.2, -0.3, 1.8), 14, 5, 7.6, { dy: 60 })];
const S20 = [K(58.0, 58.0, P3(7.2, 1.0, 1.8), 15, 5, 9.0, { dy: 60 }), K(58.0, 62.9, P3(7.0, 1.4, 1.8), 8, 5, 9.8, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('summons', S2, { xin: 0 }), landShot('distance', S3, { xin: 0 }), landShot('alone', S4, { xin: 0 }), landShot('tell', S5, { xin: 0 }), landShot('answer', S6, { xin: 0 }), landShot('write', S7, { xin: 0 }), landShot('altar', S8, { xin: 0 }), landShot('book', S9, { xin: 0 }), landShot('hear', S10, { xin: 0 }), landShot('blood', S11, { xin: 0 }), landShot('covenant', S12, { xin: 0 }), landShot('ascend', S13, { xin: 0 }), landShot('sapphire', S14, { xin: 0 }), landShot('meal', S15, { xin: 0 }), landShot('called', S16, { xin: 0 }), landShot('climb', S17, { xin: 0 }), landShot('left', S18, { xin: 0 }), landShot('cloud', S19, { xin: 0 }), landShot('forty', S20, { xin: 0 }),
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
  { l: ['THE LORD', 'TOLD MOSES'], a: 0.55, b: 1.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COME UP', 'WITH AARON'], a: 2.0, b: 3.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['NADAB'], a: 3.04, b: 3.6, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ABIHU'], a: 3.68, b: 4.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SEVENTY', 'ELDERS'], a: 4.45, b: 5.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['WORSHIP FROM', 'A DISTANCE'], a: 5.95, b: 7.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['ONLY MOSES', 'COMES NEAR'], a: 7.55, b: 9.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MOSES TELLS', 'THE PEOPLE'], a: 10.15, b: 11.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["THE LORD'S", 'WORDS'], a: 11.4, b: 12.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THEY ANSWERED'], a: 13.05, b: 13.75, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WE WILL DO', 'EVERYTHING'], a: 13.9, b: 15.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MOSES WRITES', 'IT ALL DOWN'], a: 16.7, b: 18.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AT DAWN'], a: 18.5, b: 19.05, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HE BUILDS', 'AN ALTAR'], a: 19.1, b: 19.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TWELVE', 'PILLARS'], a: 20.02, b: 20.95, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ONE FOR EACH', 'TRIBE'], a: 21.3, b: 22.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE BOOK OF', 'THE COVENANT'], a: 23.6, b: 24.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['READ ALOUD'], a: 24.95, b: 25.65, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PEOPLE', 'SAY'], a: 25.8, b: 26.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WE WILL', 'HEAR AND DO'], a: 26.9, b: 28.4, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MOSES SPRINKLES', 'THE BLOOD'], a: 29.25, b: 30.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE BLOOD OF', 'THE COVENANT'], a: 32.3, b: 34.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD MAKES', 'IT WITH YOU'], a: 34.1, b: 35.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['MOSES', 'AND AARON'], a: 36.25, b: 37.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['NADAB', 'AND ABIHU'], a: 37.3, b: 38.7, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEY SAW', 'THE GOD OF ISRAEL'], a: 39.4, b: 40.8, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['SAPPHIRE', 'BENEATH HIS FEET'], a: 40.9, b: 42.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THEY ATE', 'AND DRANK'], a: 42.9, b: 44.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE LORD CALLS', 'MOSES HIGHER'], a: 45.5, b: 47.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['STONE', 'TABLETS'], a: 47.5, b: 48.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['UP WITH', 'JOSHUA'], a: 49.3, b: 50.4, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['AARON AND HUR', 'STAY BEHIND'], a: 50.9, b: 52.5, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE CLOUD COVERS', 'MOUNT SINAI'], a: 53.9, b: 55.3, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE GLORY OF', 'THE LORD'], a: 55.65, b: 56.95, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A CONSUMING', 'FIRE'], a: 57.1, b: 58.3, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FORTY DAYS', 'AND NIGHTS'], a: 59.55, b: 61.8, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MORE THAN', 'RULES'], a: 63.4, b: 65.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A COVENANT'], a: 65.95, b: 66.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['SEALED', 'WITH BLOOD'], a: 67.1, b: 68.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND A', 'SHARED MEAL'], a: 68.2, b: 69.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ISRAEL', 'ANSWERED'], a: 70.45, b: 71.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WE WILL DO', 'EVERYTHING'], a: 71.65, b: 73.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['PROMISES ARE', 'EASY TO SAY'], a: 74.65, b: 76.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HARD TO KEEP'], a: 76.3, b: 77.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['IN FRIENDSHIPS'], a: 77.6, b: 78.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND IN FAITH'], a: 78.5, b: 79.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ["KEEP TODAY'S", 'PROMISE'], a: 80.85, b: 82.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['ASK', 'HIS HELP'], a: 82.2, b: 83.7, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 74', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 24', 0.75, 1.75], ['EXODUS 24', 2.2, 3.0], ['EXODUS 24', 3.24, 3.6], ['EXODUS 24', 3.88, 4.3], ['EXODUS 24', 4.65, 5.4], ['EXODUS 24', 6.15, 7.1], ['EXODUS 24', 7.75, 9.2], ['EXODUS 24', 10.35, 11.3], ['EXODUS 24', 11.6, 12.45], ['EXODUS 24', 13.25, 13.75], ['EXODUS 24', 14.1, 15.7], ['EXODUS 24', 16.9, 18.0], ['EXODUS 24', 18.7, 19.05], ['EXODUS 24', 19.3, 19.95], ['EXODUS 24', 20.22, 20.95], ['EXODUS 24', 21.5, 22.6], ['EXODUS 24', 23.8, 24.9], ['EXODUS 24', 25.15, 25.65], ['EXODUS 24', 26.0, 26.8], ['EXODUS 24', 27.1, 28.4], ['EXODUS 24', 29.45, 30.9], ['EXODUS 24', 32.5, 34.0], ['EXODUS 24', 34.3, 35.35], ['EXODUS 24', 36.45, 37.2], ['EXODUS 24', 37.5, 38.7], ['EXODUS 24', 39.6, 40.8], ['EXODUS 24', 41.1, 42.4], ['EXODUS 24', 43.1, 44.2], ['EXODUS 24', 45.7, 47.1], ['EXODUS 24', 47.7, 48.7], ['EXODUS 24', 49.5, 50.4], ['EXODUS 24', 51.1, 52.5], ['EXODUS 24', 54.1, 55.3], ['EXODUS 24', 55.85, 56.95], ['EXODUS 24', 57.3, 58.3], ['EXODUS 24', 59.75, 61.8]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 24', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


