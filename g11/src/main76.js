// The Living Word Films, Episode 76 - Exodus 26. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world76.js';
import { makeReflect, RT } from './reflect76.js';
import { makeEnding, endingReady, drawEnding } from './end76.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs76.js';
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
const SHAKE = t => [0, 0];   // the tent is described calmly: no camera shake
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 10.4, b1 18.0, b2 26.0, c1 31.4, c2 39.8, d1 45.5, d2 54.3, h1 63.3, h2 68.3, h3 75.3, h4 81.0, i 85.3
// phases of the world: 0-2.9 the LORD described the tent itself (26:1) | 2.9-10.2 ten sheets of fine linen with violet, purple and scarlet yarn and cherubim woven in (26:1-6) | 10.2-17.7 eleven sheets of goat hair and coverings of red-dyed rams' skins (26:7-14) | 17.7-25.6 upright frames of acacia wood overlaid with gold on silver bases, held by bars (26:15-29) | 25.6-31.3 set up the tent as shown on the mountain (26:30) | 31.3-45.2 the veil on four gold-covered columns divides the holy place from the holy of holies (26:31-33) | 45.2-54.1 the ark with its cover, the table on the north side and the lampstand on the south (26:34-35) | 54.1-62.9 the screen for the entrance on five gold-covered columns (26:36-37)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 3.0, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.9, 2.9, P3(7.5, 4.95, 0), 95, 46, 1.9, { dy: 40 }), K(2.9, 5.1, P3(8.4, 4.95, 0), 85, 44, 2.1, { dy: 40 })];
const S3 = [K(5.0, 5.0, P3(7.7, 4.95, 0), 100, 40, 1.1, { dy: 40 }), K(5.0, 8.0, P3(8.3, 4.95, 0), 86, 40, 1.0, { dy: 40 })];
const S4 = [K(7.9, 7.9, P3(7.9, 4.68, 0.01), 90, 56, 0.75, { dy: 40 }), K(7.9, 10.3, P3(8.35, 4.68, 0.01), 90, 52, 0.7, { dy: 40 })];
const S5 = [K(10.2, 10.2, P3(8.0, 4.95, 0), 85, 50, 2.5, { dy: 40 }), K(10.2, 15.1, P3(8.0, 4.95, 0), 70, 46, 2.7, { dy: 40 })];
const S6 = [K(15.0, 15.0, P3(8.0, 4.95, 0), 70, 40, 2.7, { dy: 40 }), K(15.0, 17.8, P3(8.0, 4.95, 0), 58, 34, 2.9, { dy: 40 })];
const S7 = [K(17.7, 17.7, P3(8.0, 4.95, 0.2), 40, 28, 3.4, { dy: 60 }), K(17.7, 20.1, P3(8.0, 4.95, 0.2), 55, 28, 3.1, { dy: 60 })];
const S8 = [K(20.0, 20.0, P3(7.6, 5.42, 0.3), 0, 15, 1.9, { dy: 60 }), K(20.0, 21.6, P3(8.4, 5.42, 0.3), 12, 15, 1.7, { dy: 60 })];
const S9 = [K(21.5, 21.5, P3(7.4, 5.43, 0.1), 10, 14, 1.1, { dy: -40 }), K(21.5, 23.5, P3(8.4, 5.43, 0.1), 14, 14, 1.0, { dy: -40 })];
const S10 = [K(23.4, 23.4, P3(8.0, 5.45, 0.35), 20, 18, 2.2, { dy: 60 }), K(23.4, 25.7, P3(8.0, 5.45, 0.35), 28, 18, 2.0, { dy: 60 })];
const S11 = [K(25.6, 25.6, P3(8.0, 4.95, 0.3), 60, 24, 4.0, { dy: 60 }), K(25.6, 29.4, P3(8.0, 4.95, 0.3), 70, 24, 3.6, { dy: 60 })];
const S12 = [K(29.3, 29.3, P3(7.0, 1.0, 0.9), 12, 5, 6.0, { dy: 60 }), K(29.3, 31.4, P3(7.0, 1.0, 0.9), 6, 5, 5.2, { dy: 60 })];
const S13 = [K(31.3, 31.3, P3(7.7, 4.95, 0.35), 90, 22, 1.5, { dy: 40 }), K(31.3, 35.1, P3(7.7, 4.95, 0.35), 90, 24, 1.3, { dy: 40 })];
const S14 = [K(35.0, 35.0, P3(7.7, 4.7, 0.3), 80, 16, 1.0, { dy: 40 }), K(35.0, 39.4, P3(7.7, 4.78, 0.3), 70, 15, 0.9, { dy: 40 })];
const S15 = [K(39.3, 39.3, P3(8.0, 4.95, 0), 90, 62, 1.7, { dy: 40 }), K(39.3, 45.3, P3(8.0, 4.95, 0), 90, 52, 1.5, { dy: 40 })];
const S16 = [K(45.2, 45.2, P3(7.3, 4.95, 0.2), 100, 70, 1.15, { dy: 40 }), K(45.2, 48.8, P3(7.3, 4.95, 0.2), 122, 64, 1.0, { dy: 40 })];
const S17 = [K(48.7, 48.7, P3(8.45, 4.73, 0.15), 80, 28, 0.95, { dy: 40 }), K(48.7, 51.8, P3(8.45, 4.73, 0.15), 72, 26, 0.85, { dy: 40 })];
const S18 = [K(51.7, 51.7, P3(8.45, 5.17, 0.3), 100, 32, 0.62, { dy: 40 }), K(51.7, 54.2, P3(8.45, 5.17, 0.3), 92, 42, 0.85, { dy: 40 })];
const S19 = [K(54.1, 54.1, P3(9.2, 4.95, 0.35), 82, 14, 1.9, { dy: 60 }), K(54.1, 59.0, P3(9.2, 4.95, 0.35), 70, 14, 1.7, { dy: 60 })];
const S20 = [K(58.9, 58.9, P3(9.0, 4.95, 0.35), 40, 14, 3.0, { dy: 60 }), K(58.9, 62.9, P3(8.2, 4.95, 0.6), 30, 12, 4.8, { dy: 60 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('linen', S2, { xin: 0 }), landShot('yarn', S3, { xin: 0 }), landShot('woven', S4, { xin: 0 }), landShot('goat', S5, { xin: 0 }), landShot('skins', S6, { xin: 0 }), landShot('frames', S7, { xin: 0 }), landShot('gold', S8, { xin: 0 }), landShot('bases', S9, { xin: 0 }), landShot('bars', S10, { xin: 0 }), landShot('setup', S11, { xin: 0 }), landShot('mountain', S12, { xin: 0 }), landShot('veil', S13, { xin: 0 }), landShot('columns', S14, { xin: 0 }), landShot('divide', S15, { xin: 0 }), landShot('ark', S16, { xin: 0 }), landShot('table', S17, { xin: 0 }), landShot('lampstand', S18, { xin: 0 }), landShot('screen', S19, { xin: 0 }), landShot('entrance', S20, { xin: 0 }),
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
  { l: ['THE TENT', 'ITSELF'], a: 0.55, b: 2.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TEN SHEETS', 'OF FINE LINEN'], a: 3.15, b: 4.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['VIOLET, PURPLE', 'AND SCARLET'], a: 5.1, b: 7.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CHERUBIM', 'WOVEN IN'], a: 7.95, b: 9.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ELEVEN SHEETS', 'OF GOAT HAIR'], a: 10.5, b: 13.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AND OVER', 'THAT'], a: 13.45, b: 14.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['RED-DYED', "RAMS' SKINS"], a: 14.6, b: 16.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['FRAMES OF', 'ACACIA WOOD'], a: 18.1, b: 19.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['OVERLAID', 'WITH GOLD'], a: 20.15, b: 21.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SILVER', 'BASES'], a: 21.7, b: 23.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['HELD TOGETHER', 'BY BARS'], a: 23.5, b: 25.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['SET UP', 'THE TENT'], a: 26.05, b: 27.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['AS SHOWN ON', 'THE MOUNTAIN'], a: 27.6, b: 29.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LORD SAID'], a: 29.65, b: 30.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['INSIDE,', 'A VEIL'], a: 31.45, b: 32.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['VIOLET, PURPLE', 'AND SCARLET'], a: 32.8, b: 34.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CHERUBIM', 'WOVEN IN'], a: 35.05, b: 36.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FOUR GOLD', 'COLUMNS'], a: 36.8, b: 39.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE VEIL', 'WILL DIVIDE'], a: 39.85, b: 41.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE HOLY', 'PLACE'], a: 41.05, b: 41.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FROM THE', 'HOLY OF HOLIES'], a: 42.0, b: 43.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE INNERMOST', 'ROOM'], a: 43.55, b: 44.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['BEHIND IT,', 'THE ARK'], a: 45.55, b: 47.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WITH ITS', 'COVER'], a: 47.6, b: 48.45, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['OUTSIDE IT'], a: 48.95, b: 49.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE TABLE', 'ON THE NORTH'], a: 50.1, b: 51.6, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE LAMPSTAND', 'ON THE SOUTH'], a: 51.7, b: 53.4, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['AT THE', 'ENTRANCE'], a: 54.35, b: 55.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A SCREEN'], a: 55.3, b: 56.05, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['VIOLET, PURPLE,', 'SCARLET, LINEN'], a: 56.1, b: 58.85, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['FIVE GOLD', 'COLUMNS'], a: 59.1, b: 61.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE TENT HAD', 'TWO ROOMS'], a: 63.4, b: 64.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A VEIL', 'BETWEEN THEM'], a: 64.9, b: 66.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['CLOSE ENOUGH', 'TO DWELL'], a: 68.35, b: 70.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AMONG HIS', 'PEOPLE'], a: 70.25, b: 71.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['HOLY ENOUGH', 'FOR REVERENCE'], a: 71.3, b: 73.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['WE FORGET', 'HOW NEAR'], a: 75.85, b: 77.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['OR HOW', 'HOLY'], a: 77.75, b: 79.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['COME NEAR', 'WITH TRUST'], a: 81.05, b: 82.2, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AND WITH', 'WONDER'], a: 82.3, b: 83.7, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 76', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 26', 0.75, 2.55], ['EXODUS 26', 3.35, 4.7], ['EXODUS 26', 5.3, 7.3], ['EXODUS 26', 8.15, 9.5], ['EXODUS 26', 10.7, 13.0], ['EXODUS 26', 13.65, 14.2], ['EXODUS 26', 14.8, 16.7], ['EXODUS 26', 18.3, 19.9], ['EXODUS 26', 20.35, 21.3], ['EXODUS 26', 21.9, 23.1], ['EXODUS 26', 23.7, 25.0], ['EXODUS 26', 26.25, 27.5], ['EXODUS 26', 27.8, 29.2], ['EXODUS 26', 29.85, 30.6], ['EXODUS 26', 31.65, 32.7], ['EXODUS 26', 33.0, 34.9], ['EXODUS 26', 35.25, 36.5], ['EXODUS 26', 37.0, 39.0], ['EXODUS 26', 40.05, 41.0], ['EXODUS 26', 41.25, 41.95], ['EXODUS 26', 42.2, 43.4], ['EXODUS 26', 43.75, 44.9], ['EXODUS 26', 45.75, 47.0], ['EXODUS 26', 47.8, 48.45], ['EXODUS 26', 49.15, 49.75], ['EXODUS 26', 50.3, 51.6], ['EXODUS 26', 51.9, 53.4], ['EXODUS 26', 54.55, 55.2], ['EXODUS 26', 55.5, 56.05], ['EXODUS 26', 56.3, 58.85], ['EXODUS 26', 59.3, 61.3]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 26', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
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


