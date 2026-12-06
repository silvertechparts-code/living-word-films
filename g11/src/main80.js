// The Living Word Films, Episode 80 - Exodus 30. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world80.js';
import { makeReflect, RT } from './reflect80.js';
import { makeEnding, endingReady, drawEnding } from './end80.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs80.js';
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 9.3, b1 17.4, b2 23.3, c1 31.3, c2 37.9, d1 45.0, d2 53.6, h1 62.4, h2 67.6, h3 71.2, h4 78.0, i 85.4
// phases of the world: 0-2.3 the LORD speaks to Moses (30:1) | 2.3-5.5 a small altar of acacia wood overlaid with gold, for incense (30:1-3) | 5.5-9.1 Aaron burns fragrant incense on it every morning and every evening (30:7-8) | 9.1-12.0 a law for counting the people: each one twenty or older gives a half-shekel (30:11-14) | 12.0-17.3 the coins are laid in the bowl, a ransom for his life (30:12,15) | 17.3-20.3 the rich give no more and the poor no less (30:15) | 20.3-23.2 the money is for the service of the tent of meeting (30:16) | 23.2-31.2 a bronze basin filled with water; Aaron and his sons wash their hands and feet before they serve (30:18-21) | 31.2-37.8 holy anointing oil: myrrh, cinnamon, fragrant cane, cassia, with olive oil (30:23-25) | 37.8-44.9 with it the tent, the ark, the altars and the priests are anointed; whatever touches them becomes holy (30:26-30,29) | 44.9-55.7 the recipe for incense: storax, onycha, galbanum, frankincense in equal parts, ground fine (30:34-36) | 55.7-62.9 put before the covenant in the tent of meeting; the night over the tent (30:36)
const S1 = [K(0.0, 0.0, P3(7.2, -0.6, 1.9), 12, 3, 10.5, { dy: 60 }), K(0.0, 2.4, P3(7.2, -0.6, 1.9), 6, 3, 9.2, { dy: 60 })];
const S2 = [K(2.3, 2.3, P3(7.98, 4.95, 0.16), 85, 46, 0.62, { dy: 40 }), K(2.3, 5.6, P3(7.98, 4.95, 0.16), 70, 42, 0.52, { dy: 40 })];
const S3 = [K(5.5, 5.5, P3(7.98, 4.95, 0.32), 80, 34, 1.1, { dy: 40 }), K(5.5, 9.2, P3(7.98, 4.95, 0.32), 70, 32, 0.95, { dy: 40 })];
const S4 = [K(9.1, 9.1, P3(4.5, 6.3, 0.3), 20, 20, 3.2, { dy: 60 }), K(9.1, 12.1, P3(4.3, 6.3, 0.3), 14, 20, 3.0, { dy: 60 })];
const S5 = [K(12.0, 12.0, P3(5.4, 6.25, 0.3), 350, 18, 1.25, { dy: 40 }), K(12.0, 15.2, P3(5.4, 6.25, 0.3), 342, 18, 1.05, { dy: 40 })];
const S6 = [K(15.1, 15.1, P3(5.35, 6.25, 0.28), 350, 22, 1.1, { dy: 40 }), K(15.1, 17.4, P3(5.35, 6.25, 0.28), 338, 22, 0.95, { dy: 40 })];
const S7 = [K(17.3, 17.3, P3(5.0, 6.25, 0.3), 30, 14, 0.9, { dy: 40 }), K(17.3, 20.4, P3(5.0, 6.25, 0.3), 22, 14, 0.8, { dy: 40 })];
const S8 = [K(20.3, 20.3, P3(5.4, 6.25, 0.3), 275, 12, 1.2, { dy: 60 }), K(20.3, 23.3, P3(5.4, 6.25, 0.3), 268, 12, 1.0, { dy: 60 })];
const S9 = [K(23.2, 23.2, P3(9.72, 4.95, 0.17), 145, 28, 0.68, { dy: 40 }), K(23.2, 26.6, P3(9.72, 4.95, 0.17), 138, 28, 0.6, { dy: 40 })];
const S10 = [K(26.5, 26.5, P3(9.72, 4.95, 0.2), 355, 24, 0.75, { dy: 40 }), K(26.5, 31.3, P3(9.72, 4.95, 0.2), 5, 22, 0.65, { dy: 40 })];
const S11 = [K(31.2, 31.2, P3(10.55, 6.0, 0.25), 0, 42, 1.0, { dy: 40 }), K(31.2, 33.9, P3(10.55, 6.0, 0.25), 8, 42, 0.9, { dy: 40 })];
const S12 = [K(33.8, 33.8, P3(10.6, 6.1, 0.25), 8, 42, 0.9, { dy: 40 }), K(33.8, 37.9, P3(10.6, 6.1, 0.25), 0, 42, 0.8, { dy: 40 })];
const S13 = [K(37.8, 37.8, P3(9.1, 4.95, 0.3), 80, 14, 1.6, { dy: 60 }), K(37.8, 39.6, P3(9.1, 4.95, 0.3), 72, 14, 1.4, { dy: 60 })];
const S14 = [K(39.5, 39.5, P3(7.3, 4.95, 0.1), 85, 68, 0.8, { dy: 40 }), K(39.5, 41.3, P3(7.75, 4.95, 0.1), 90, 62, 1.1, { dy: 40 })];
const S15 = [K(41.2, 41.2, P3(10.6, 3.95, 0.22), 12, 22, 1.6, { dy: 40 }), K(41.2, 45.0, P3(10.6, 3.95, 0.22), 20, 22, 1.45, { dy: 40 })];
const S16 = [K(44.9, 44.9, P3(10.6, 5.85, 0.35), 0, 36, 0.7, { dy: 40 }), K(44.9, 48.1, P3(10.6, 5.85, 0.35), 8, 36, 0.6, { dy: 40 })];
const S17 = [K(48.0, 48.0, P3(10.5, 6.1, 0.22), 8, 40, 0.75, { dy: 40 }), K(48.0, 51.9, P3(10.5, 6.1, 0.22), 0, 40, 0.7, { dy: 40 })];
const S18 = [K(51.8, 51.8, P3(10.72, 6.1, 0.2), 350, 38, 0.5, { dy: 40 }), K(51.8, 55.8, P3(10.72, 6.1, 0.2), 358, 36, 0.45, { dy: 40 })];
const S19 = [K(55.7, 55.7, P3(7.6, 4.95, 0.2), 78, 36, 1.0, { dy: 40 }), K(55.7, 58.6, P3(7.6, 4.95, 0.2), 70, 34, 0.9, { dy: 40 })];
const S20 = [K(58.5, 58.5, P3(8.0, 4.95, 0.4), 335, 12, 3.2, { dy: 150 }), K(58.5, 62.9, P3(8.0, 4.95, 0.4), 345, 12, 3.6, { dy: 150 })];
const LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('mount', S1, { xin: 0 }), landShot('altar', S2, { xin: 0 }), landShot('incense', S3, { xin: 0 }), landShot('count', S4, { xin: 0 }), landShot('coin', S5, { xin: 0 }), landShot('ransom', S6, { xin: 0 }), landShot('rich', S7, { xin: 0 }), landShot('service', S8, { xin: 0 }), landShot('basin', S9, { xin: 0 }), landShot('wash', S10, { xin: 0 }), landShot('oil', S11, { xin: 0 }), landShot('spices', S12, { xin: 0 }), landShot('tent', S13, { xin: 0 }), landShot('ark', S14, { xin: 0 }), landShot('priests', S15, { xin: 0 }), landShot('recipe', S16, { xin: 0 }), landShot('four', S17, { xin: 0 }), landShot('grind', S18, { xin: 0 }), landShot('covenant', S19, { xin: 0 }), landShot('night', S20, { xin: 0 }),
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
  { l: ['THE LORD TOLD', 'MOSES'], a: 0.5, b: 2.1, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A SMALL ALTAR'], a: 2.6, b: 3.85, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['OF ACACIA', 'AND GOLD'], a: 3.9, b: 5.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BURN INCENSE'], a: 5.95, b: 7.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MORNING', 'AND EVENING'], a: 7.6, b: 8.75, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['COUNTING', 'THE PEOPLE'], a: 9.4, b: 11.9, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['TWENTY', 'OR OLDER'], a: 12.7, b: 13.95, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['A HALF-SHEKEL'], a: 14.05, b: 15.2, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['A RANSOM', 'FOR HIS LIFE'], a: 15.35, b: 16.9, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['THE RICH', 'NO MORE'], a: 17.45, b: 19.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE POOR', 'NO LESS'], a: 19.05, b: 20.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['SERVICE OF THE', 'TENT OF MEETING'], a: 20.6, b: 22.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['A BRONZE', 'BASIN'], a: 23.35, b: 24.6, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FILLED', 'WITH WATER'], a: 24.85, b: 26.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['AARON AND', 'HIS SONS'], a: 26.7, b: 28.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['WASH THEIR HANDS'], a: 28.1, b: 29.1, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['AND FEET'], a: 29.15, b: 29.85, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['BEFORE THEY', 'SERVE'], a: 29.9, b: 30.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['HOLY', 'ANOINTING OIL'], a: 31.35, b: 32.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MYRRH'], a: 32.95, b: 33.7, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['CINNAMON'], a: 33.8, b: 34.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FRAGRANT', 'CANE'], a: 34.45, b: 35.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['CASSIA'], a: 35.55, b: 36.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['OLIVE OIL'], a: 36.4, b: 37.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['ANOINT THE', 'TENT'], a: 38.0, b: 39.45, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE ARK'], a: 39.6, b: 40.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['THE ALTARS'], a: 40.35, b: 41.15, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['THE PRIESTS'], a: 41.25, b: 42.0, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['WHATEVER TOUCHES', 'THEM IS HOLY'], a: 42.4, b: 44.45, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['THE LORD', 'ALSO GAVE'], a: 45.05, b: 46.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE RECIPE', 'FOR INCENSE'], a: 46.3, b: 47.95, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['STORAX'], a: 48.2, b: 49.1, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['ONYCHA'], a: 49.2, b: 49.85, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['GALBANUM'], a: 49.88, b: 50.55, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['FRANKINCENSE'], a: 50.65, b: 51.65, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['IN EQUAL', 'PARTS'], a: 51.9, b: 53.2, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['GROUND FINE'], a: 53.7, b: 55.5, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['BEFORE THE', 'COVENANT'], a: 56.2, b: 57.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN THE TENT', 'OF MEETING'], a: 57.75, b: 58.55, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ["IN GOD'S COUNT"], a: 62.45, b: 63.35, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE RICH:', 'NO MORE'], a: 63.4, b: 64.9, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE POOR:', 'NO LESS'], a: 64.95, b: 66.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['RICH AND POOR'], a: 67.65, b: 68.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['AT THE SAME', 'LINE'], a: 68.75, b: 69.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LESS TO GIVE?'], a: 72.4, b: 73.8, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LESS MONEY'], a: 73.9, b: 74.65, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LESS TALENT'], a: 74.7, b: 75.4, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['LESS TIME'], a: 75.45, b: 76.3, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['NEVER WEIGHED', 'AGAINST ANYONE'], a: 78.05, b: 80.5, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['YOU COUNT'], a: 80.6, b: 81.5, y: 330, size: 96, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 80', .5, 1.55, 252, { size: 28, track: 7 });
  [['EXODUS 30', 0.7, 2.1], ['EXODUS 30', 2.8, 3.85], ['EXODUS 30', 4.1, 5.3], ['EXODUS 30', 6.15, 7.2], ['EXODUS 30', 7.8, 8.75], ['EXODUS 30', 9.6, 11.9], ['EXODUS 30', 12.9, 13.95], ['EXODUS 30', 14.25, 15.2], ['EXODUS 30', 15.55, 16.9], ['EXODUS 30', 17.65, 19.0], ['EXODUS 30', 19.25, 20.4], ['EXODUS 30', 20.8, 22.9], ['EXODUS 30', 23.55, 24.6], ['EXODUS 30', 25.05, 26.2], ['EXODUS 30', 26.9, 28.0], ['EXODUS 30', 28.3, 29.1], ['EXODUS 30', 29.35, 29.85], ['EXODUS 30', 30.1, 30.7], ['EXODUS 30', 31.55, 32.8], ['EXODUS 30', 33.15, 33.7], ['EXODUS 30', 34.0, 34.4], ['EXODUS 30', 34.65, 35.4], ['EXODUS 30', 35.75, 36.2], ['EXODUS 30', 36.6, 37.5], ['EXODUS 30', 38.2, 39.45], ['EXODUS 30', 39.8, 40.3], ['EXODUS 30', 40.55, 41.15], ['EXODUS 30', 41.45, 42.0], ['EXODUS 30', 42.6, 44.45], ['EXODUS 30', 45.25, 46.2], ['EXODUS 30', 46.5, 47.95], ['EXODUS 30', 48.4, 49.1], ['EXODUS 30', 49.4, 49.85], ['EXODUS 30', 50.08, 50.55], ['EXODUS 30', 50.85, 51.65], ['EXODUS 30', 52.1, 53.2], ['EXODUS 30', 53.9, 55.5], ['EXODUS 30', 56.4, 57.7], ['EXODUS 30', 57.95, 58.55]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 30', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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


