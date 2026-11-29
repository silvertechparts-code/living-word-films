// The Living Word Films, Episode 55 - Exodus 5. 90 seconds: 0:00-1:00 story, 1:00-1:25 reflection, 1:25-1:30 question.
import * as THREE from 'three';
import { clamp, lerp, seg, ease, rng, keyed, rgbOf, mx, css, P, smooth } from './util.js';
import { W, H, CINZEL, SANS2, ITAL, bloom, halo, grain, cineTitle, capLine, flare } from './fx2d.js';
import { makeCountry, stage } from './world55.js';
import { makeReflect, RT } from './reflect55.js';
import { makeEnding, endingReady, drawEnding } from './end55.js';
import { makeCubeField, makeMotes } from './props.js';
import { LK } from './lights.js';
import { drawSubs } from './subs55.js';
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
function setCamera(keys, lt, smoothCam, nearO) {
  const c = smoothCam ? camSmooth(keys, lt) : camAt(keys, lt); camera.fov = c.fov; const D = c.w / (2 * Math.tan(c.fov * D2R / 2) * (W / H));
  const az = c.az * D2R, el = c.el * D2R; camera.position.set(c.T[0] + D * Math.sin(az) * Math.cos(el), c.T[1] + D * Math.sin(el), c.T[2] + D * Math.cos(az) * Math.cos(el));
  camera.near = nearO || Math.max(.3, D * .08); camera.far = D * 2.6 + 260; camera.userData.T = c.T; camera.userData.W = c.w; camera.lookAt(c.T[0], c.T[1], c.T[2]); camera.setViewOffset(W, H, c.dx, -c.dy, W, H); camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); c.D = D; c.az = c.az; return c;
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

// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 8.2, b1 14.4, b2 20.9, c1 28.0, c2 35.0, d1 43.6, d2 51.2, h1 61.8
// phases of the world: 0-8.1 Moses and Aaron before Pharaoh, let my people go | 8.1-14.4 who is the LORD, I will not let Israel go | 14.4-20.2 a three days' journey, get back to your work | 20.2-28 no more straw, the same bricks | 28-35 they are lazy, heavier work | 35-43.5 stubble for straw, the foremen are beaten | 43.5-51.2 the foremen cry out to Pharaoh, lazy | 51.2-60.6 the foremen blame Moses and Aaron, Moses asks the LORD at dusk
const S1 = [K(0.0, 0.0, P3(-5.3, -0.6, 0.45), 90, 8, 2.3, { dy: 60 }), K(0.0, 3.7, P3(-5.3, -0.6, 0.45), 88, 6, 1.7, { dy: 60 })];
const S2 = [K(3.6, 3.6, P3(-4.7, -0.62, 0.5), 205, 4, 1.3, { dy: 60 }), K(3.6, 8.2, P3(-4.7, -0.62, 0.5), 215, 4, 1.15, { dy: 60 })];
const S3 = [K(8.1, 8.1, P3(-5.95, -0.6, 0.5), 30, 3, 1.0, { dy: 60 }), K(8.1, 11.7, P3(-5.95, -0.6, 0.5), 36, 3, 0.85, { dy: 60 })];
const S4 = [K(11.6, 11.6, P3(-5.5, -0.6, 0.45), 345, 5, 1.8, { dy: 60 }), K(11.6, 14.5, P3(-5.5, -0.6, 0.45), 350, 5, 1.6, { dy: 60 })];
const S5 = [K(14.4, 14.4, P3(-4.7, -0.62, 0.55), 15, 6, 1.3, { dy: 60 }), K(14.4, 17.3, P3(-4.7, -0.62, 0.55), 20, 6, 1.15, { dy: 60 })];
const S6 = [K(17.2, 17.2, P3(-5.95, -0.6, 0.5), 12, 2, 0.9, { dy: 60 }), K(17.2, 20.3, P3(-5.95, -0.6, 0.5), 16, 2, 0.8, { dy: 60 })];
const S7 = [K(20.2, 20.2, P3(-5.2, -0.1, 0.45), 60, 6, 1.7, { dy: 60 }), K(20.2, 23.4, P3(-5.2, -0.1, 0.45), 60, 6, 1.45, { dy: 60 })];
const S8 = [K(23.3, 23.3, P3(6.5, 3.1, 0.3), 115, 14, 2.2, { dy: 60 }), K(23.3, 28.1, P3(6.5, 3.1, 0.3), 120, 14, 1.7, { dy: 60 })];
const S9 = [K(28.0, 28.0, P3(-6.0, -0.6, 0.52), 60, 5, 1.1, { dy: 60 }), K(28.0, 30.7, P3(-6.0, -0.6, 0.52), 60, 5, 0.95, { dy: 60 })];
const S10 = [K(30.6, 30.6, P3(6.2, 2.8, 0.28), 60, 8, 1.6, { dy: 60 }), K(30.6, 35.1, P3(6.2, 2.8, 0.28), 75, 8, 1.3, { dy: 60 })];
const S11 = [K(35.0, 35.0, P3(4.0, -2.2, 0.2), 140, 14, 2.8, { dy: 60 }), K(35.0, 38.7, P3(4.0, -2.2, 0.2), 140, 14, 2.4, { dy: 60 })];
const S12 = [K(38.6, 38.6, P3(6.3, 2.2, 0.3), 160, 8, 1.5, { dy: 60 }), K(38.6, 43.6, P3(6.3, 2.2, 0.3), 150, 7, 1.25, { dy: 60 })];
const S13 = [K(43.5, 43.5, P3(-5.3, -0.5, 0.5), 75, 6, 1.7, { dy: 60 }), K(43.5, 47.3, P3(-5.3, -0.5, 0.5), 75, 6, 1.45, { dy: 60 })];
const S14 = [K(47.2, 47.2, P3(-5.95, -0.6, 0.5), 25, 3, 0.95, { dy: 60 }), K(47.2, 51.3, P3(-5.95, -0.6, 0.5), 25, 3, 0.8, { dy: 60 })];
const S15 = [K(51.2, 51.2, P3(-3.0, 1.5, 0.4), 100, 6, 1.6, { dy: 60 }), K(51.2, 55.1, P3(-3.0, 1.5, 0.4), 100, 6, 1.3, { dy: 60 })];
const S16 = [K(55.0, 55.0, P3(-2.3, 2.0, 0.5), 125, 4, 1.25, { dy: 60 }), K(55.0, 57.2, P3(-2.3, 2.0, 0.5), 120, 4, 1.0, { dy: 60 }), K(55.0, 60.6, P3(-2.3, 2.0, 1.7), 112, 2, 3.0, { dy: 60 })];
const LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];
const landShot = (id, S, extra = {}) => ({ id, t0: S[0].t0, xin: .25, abs: true, follow: true, smoothCam: true, groups: [land.group], light: land.light, bg: land.bg, bloom: LBL, scrim: LSC, vig: LVG, grain: .1, bb: .58, bc: 2.7, cam: S, water: { light() { } },
  update: (lt, t, cam) => { refl.pl.forEach(l => l.intensity = 0); land.update(t, camera, id); }, ...extra });
const SHOTS = [
  landShot('hook', S1, { xin: 0 }), landShot('lord', S2, { xin: 0 }), landShot('who', S3, { xin: 0 }), landShot('notknow', S4, { xin: 0 }), landShot('three', S5, { xin: 0 }), landShot('getback', S6, { xin: 0 }), landShot('ordered', S7, { xin: 0 }), landShot('nostraw', S8, { xin: 0 }), landShot('lazy', S9, { xin: 0 }), landShot('heavier', S10, { xin: 0 }), landShot('scatter', S11, { xin: 0 }), landShot('beaten', S12, { xin: 0 }), landShot('cried', S13, { xin: 0 }), landShot('nolazy', S14, { xin: 0 }), landShot('blamed', S15, { xin: 0 }), landShot('prayer', S16, { xin: 0 }),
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
  { l: ['MOSES AND AARON', 'BEFORE PHARAOH'], a: 0.8, b: 2.5, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['THUS SAYS', 'THE LORD'], a: 2.65, b: 3.75, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['LET MY', 'PEOPLE GO'], a: 3.95, b: 5.3, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['A FEAST IN', 'THE WILDERNESS'], a: 5.4, b: 7.3, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['WHO IS', 'THE LORD?'], a: 9.15, b: 10.3, y: 330, size: 120, glow: 1, maxW: 980 },
  { l: ['I DO NOT', 'KNOW HIM'], a: 10.5, b: 11.4, y: 330, size: 116, glow: 1, maxW: 980 },
  { l: ['I WILL NOT', 'LET ISRAEL GO'], a: 11.55, b: 13.7, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ["THREE DAYS'", 'JOURNEY'], a: 14.6, b: 16.4, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['TO SACRIFICE'], a: 16.5, b: 17.35, y: 330, size: 108, glow: 1, maxW: 980 },
  { l: ['GET BACK TO', 'YOUR WORK'], a: 18.6, b: 20.4, y: 330, size: 108, glow: 1, maxW: 980 },
  { l: ['NO MORE', 'STRAW'], a: 22.6, b: 24.2, y: 330, size: 128, glow: 1, maxW: 980 },
  { l: ['THE SAME', 'NUMBER OF BRICKS'], a: 24.55, b: 26.7, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THEY ARE', 'LAZY'], a: 28.7, b: 29.8, y: 330, size: 120, glow: 1, maxW: 980 },
  { l: ['CRYING OUT', 'TO SACRIFICE'], a: 30.0, b: 32.0, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['HEAVIER', 'WORK'], a: 32.6, b: 34.2, y: 330, size: 124, glow: 1, maxW: 980 },
  { l: ['SCATTERED', 'ACROSS EGYPT'], a: 35.2, b: 36.85, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['GATHERING', 'STUBBLE'], a: 37.0, b: 38.5, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THE FOREMEN', 'WERE BEATEN'], a: 39.3, b: 41.2, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['MISSING', 'BRICKS'], a: 41.3, b: 42.6, y: 330, size: 116, glow: 1, maxW: 980 },
  { l: ['THE FOREMEN', 'CRIED OUT'], a: 43.8, b: 45.6, y: 330, size: 108, glow: 1, maxW: 980 },
  { l: ['LAZY!'], a: 46.6, b: 47.55, y: 330, size: 140, glow: 1, maxW: 980 },
  { l: ['NO STRAW,', 'SAME BRICKS'], a: 48.4, b: 50.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THEY BLAMED', 'MOSES AND AARON'], a: 51.4, b: 53.1, y: 330, size: 92, glow: 1, maxW: 980 },
  { l: ['MOSES ASKED', 'THE LORD'], a: 53.5, b: 55.1, y: 330, size: 108, glow: 1, maxW: 980 },
  { l: ['WHY HAVE YOU', 'MISTREATED', 'THIS PEOPLE?'], a: 55.5, b: 57.1, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['YOU HAVE NOT', 'RESCUED THEM'], a: 57.5, b: 59.8, y: 330, size: 100, glow: 1, maxW: 980 },
  { l: ['MOSES', 'OBEYED'], a: 61.9, b: 63.0, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['THINGS GOT', 'WORSE'], a: 63.1, b: 64.3, y: 330, size: 112, glow: 1, maxW: 980 },
  { l: ['HE TOOK IT', 'STRAIGHT TO GOD'], a: 66.0, b: 68.1, y: 330, size: 96, glow: 1, maxW: 980 },
  { l: ['THE CHAPTER', 'RECORDS HIS WORDS'], a: 68.4, b: 70.4, y: 330, size: 88, glow: 1, maxW: 980 },
  { l: ['DOING RIGHT', 'MAKES LIFE', 'HARDER'], a: 71.3, b: 73.0, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['WE MAY DOUBT'], a: 73.1, b: 74.2, y: 330, size: 108, glow: 1, maxW: 980 },
  { l: ['HONEST PRAYER', 'IS NOT A LACK', 'OF FAITH'], a: 74.4, b: 76.8, y: 270, size: 80, glow: 1, maxW: 980 },
  { l: ['BRING GOD', 'WHAT HURTS'], a: 79.1, b: 80.7, y: 330, size: 104, glow: 1, maxW: 980 },
  { l: ['IN YOUR', 'OWN WORDS'], a: 80.9, b: 83.6, y: 330, size: 108, glow: 1, maxW: 980 },
];
function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 55', .6, 4.6, 252, { size: 28, track: 7 });
  [['EXODUS 5:1', 1.0, 2.5], ['EXODUS 5:1', 2.85, 3.75], ['EXODUS 5:1', 4.15, 5.3], ['EXODUS 5:1', 5.6, 7.3], ['EXODUS 5:2', 9.35, 10.3], ['EXODUS 5:2', 10.7, 11.4], ['EXODUS 5:2', 11.75, 13.7], ['EXODUS 5:3', 14.8, 16.4], ['EXODUS 5:3', 16.7, 17.35], ['EXODUS 5:4', 18.8, 20.4], ['EXODUS 5:7', 22.8, 24.2], ['EXODUS 5:8', 24.75, 26.7], ['EXODUS 5:8', 28.9, 29.8], ['EXODUS 5:8', 30.2, 32.0], ['EXODUS 5:9', 32.8, 34.2], ['EXODUS 5:12', 35.4, 36.85], ['EXODUS 5:12', 37.2, 38.5], ['EXODUS 5:14', 39.5, 41.2], ['EXODUS 5:14', 41.5, 42.6], ['EXODUS 5:15', 44.0, 45.6], ['EXODUS 5:17', 46.8, 47.55], ['EXODUS 5:18', 48.6, 50.0], ['EXODUS 5:21', 51.6, 53.1], ['EXODUS 5:22', 53.7, 55.1], ['EXODUS 5:22', 55.7, 57.1], ['EXODUS 5:23', 57.7, 59.8]].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 5:22–23', 61.9, 71.2, 520, { size: 30, track: 12, color: P.cream });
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

