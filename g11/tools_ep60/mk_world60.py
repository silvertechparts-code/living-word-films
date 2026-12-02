#!/usr/bin/env python3
# Derives g11/src/world60.js from world59.js (the same floating country: Pharaoh's court in the west, the fields, the Nile, Goshen in the south-west, the sky),
# replacing the Exodus 9 acts with the Exodus 10 acts (NRSV-CE 10): the warning of locusts, the servants of Pharaoh, who may go, the east wind and the swarm, the land stripped, Pharaoh's confession,
# the west wind, the darkness over Egypt and the light in Goshen, the last talk about the children and the flocks, Pharaoh sending Moses away.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world59.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 60: Exodus 10 (NRSV-CE; the same events are 10:1-29 in the NABRE). Moses and Aaron told Pharaoh: let my people go, or tomorrow the LORD will bring locusts into your country (10:3-4); the servants of Pharaoh said: let the people go, do you not yet understand that Egypt is ruined? (10:7).",
 "// Pharaoh asked who was to go; Moses said: we will go with our young and our old, with our sons and daughters, with our flocks and herds (10:9); Pharaoh would allow only the men (10:11). The LORD brought an east wind all that day and all that night; in the morning the east wind had brought the locusts (10:13);",
 "// they covered the surface of the whole land, so that the land was black, and they ate all the plants and all the fruit of the trees that the hail had left; nothing green was left in all the land of Egypt (10:15). Pharaoh: I have sinned against the LORD your God and against you; forgive my sin just this once (10:16-17);",
 "// the LORD turned a very strong west wind that lifted the locusts and drove them into the Red Sea (10:19); but the LORD hardened Pharaoh's heart (10:20). Dense darkness covered Egypt for three days; people could not see one another, but all the Israelites had light where they lived (10:22-23).",
 "// Pharaoh: go, serve the LORD; only your flocks and herds shall remain behind, your children may go with you (10:24); Moses: not a hoof shall be left behind (10:26); the LORD hardened Pharaoh's heart (10:27); Pharaoh: never see my face again (10:28); Moses: just as you say (10:29). Cinematic interpretation (Scripture gives none of these): the court, the servants' places, the look of the swarm and of the stripped land, the darkness, the light in Goshen, the faces."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run
RUNS = [(0.0, 7.4, 'MORN'), (7.5, 20.9, 'PHAR'), (21.0, 22.8, 'NIGHT'), (23.0, 31.1, 'LOCU'), (31.2, 33.8, 'COLD'), (33.9, 36.6, 'HAZE'), (38.3, 41.4, 'DARK'), (41.5, 44.8, 'DARKG'), (44.9, 52.7, 'PHAR'), (52.8, 57.8, 'COLD'), (57.9, 60.5, 'GOLD')]
CL = {'MORN': '#f0d0a8', 'PHAR': '#e8c8a8', 'NIGHT': '#3a4468', 'LOCU': '#c8b090', 'COLD': '#c8c0b8', 'HAZE': '#d8c0a0', 'DARK': '#1a1c2c', 'DARKG': '#20243a', 'GOLD': '#f4d8a8'}
CE = {'MORN': '#6a5848', 'PHAR': '#6a5848', 'NIGHT': '#1a2040', 'LOCU': '#5a4a3c', 'COLD': '#5e5058', 'HAZE': '#6a5c4a', 'DARK': '#0a0c18', 'DARKG': '#0e1220', 'GOLD': '#6a5a48'}
BGG = {'MORN': ['#6a8cc8', '#f8d098'], 'PHAR': ['#5a86c4', '#f0c898'], 'NIGHT': ['#0a1030', '#2a3a6c'], 'LOCU': ['#8a7a68', '#e0b880'], 'COLD': ['#6a8ac0', '#e8c8a8'], 'HAZE': ['#7a88a8', '#d0b8a0'],
       'DARK': ['#04050c', '#10142a'], 'DARKG': ['#06081a', '#161c3a'], 'GOLD': ['#6a90cc', '#fadca0']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

s = rep(s, "  // ---- Exodus 9 (9:1-35)", "  // ---- Exodus 10 (10:1-29)")
s = rep(s, "  const inCt = t => t >= 10.0 && t < 60.7;", "  const inCt = t => t >= 0 && t < 60.7;")
s = rep(s, "  const nightF = t => .22 * (1 - smooth(1.5, 2.6, t));", "  const nightF = t => .85 * smooth(20.9, 21.5, t) * (1 - smooth(22.5, 23.2, t));   // the night of the east wind (10:13)\n  const darkF = t => smooth(37.0, 38.3, t) * (1 - smooth(44.6, 45.0, t));          // the darkness over Egypt (10:22)")
s = rep(s, "    const night = nightF(t);", "    const night = Math.max(nightF(t), .85 * darkF(t));")

NEW = r"""  // ---- the places (Exodus 10)
  const xMC = [-4.25, -1.1], xAC = [-4.3, -.3];                                   // Moses and Aaron before Pharaoh (10:3)
  const GC = [-3.7, 3.9];                                                          // Goshen, where the Israelites live (10:23), south-west of the court
  const _fo = new THREE.Object3D(); _fo.rotation.order = 'YXZ';
  const pwl = (t, P) => { if (t <= P[0][0]) return P[0][1]; for (let i = 1; i < P.length; i++) if (t <= P[i][0]) { const [a, va] = P[i - 1], [b, vb] = P[i]; return lerp(va, vb, smooth(a, b, t)); } return P[P.length - 1][1]; };
  const GOSID = ['young', 'goshen', 'hoof'];                                       // the shots in which Goshen is seen (the tents are drawn only in these)
  // ---- the land is eaten (10:15): a front runs west across the ground and the trees, and the vertex colours move from green to bare earth where it has passed
  const XF0 = 17, XF1 = -12.5, TF0 = 21.9, TF1 = 27.6;
  const xfront = t => lerp(XF0, XF1, seg(t, TF0, TF1));
  const eatW = (x, xf) => smooth(xf - .7, xf + 1.1, x);                            // 0 west of the front (still green), 1 east of it (stripped)
  const gM = ca.children[0], gA = gM.geometry.attributes.color, gP = gM.geometry.attributes.position, gC0 = Float32Array.from(gA.array), gWt = new Float32Array(gA.count);
  for (let i = 0; i < gA.count; i++) gWt[i] = gP.getY(i) > .17 ? clamp((gC0[3 * i + 1] / (gC0[3 * i] + 1e-3) - 1.05) / .13) : 0;
  let gQ = -9999;
  const eatGround = xf => { const q = Math.round(xf * 14); if (q === gQ) return; gQ = q; const a = gA.array;
    for (let i = 0; i < gA.count; i++) { const k = gWt[i] * eatW(gP.getX(i), xf); a[3 * i] = gC0[3 * i] * (1 + .3 * k); a[3 * i + 1] = gC0[3 * i + 1] * (1 - .5 * k); a[3 * i + 2] = gC0[3 * i + 2] * (1 - .42 * k); } gA.needsUpdate = true; };
  const TRE = occ.map(o => { const a = o.m.geometry.attributes.color, c0 = Float32Array.from(a.array), w = new Float32Array(a.count); for (let i = 0; i < a.count; i++) w[i] = clamp((c0[3 * i + 1] / (c0[3 * i] + 1e-3) - 1.04) / .1); return { o, a, c0, w, q: -1 }; });
  const eatTrees = xf => { for (const T of TRE) { const e = eatW(T.o.m.position.x, xf), q = Math.round(e * 60); if (q === T.q) continue; T.q = q; const a = T.a.array, c0 = T.c0, w = T.w;
    for (let i = 0; i < T.a.count; i++) { const k = w[i] * e; a[3 * i] = c0[3 * i] * (1 + .25 * k); a[3 * i + 1] = c0[3 * i + 1] * (1 - .48 * k); a[3 * i + 2] = c0[3 * i + 2] * (1 - .15 * k); } T.a.needsUpdate = true; } };
  // ---- the locusts (10:12-15, 10:19): a swarm that is a function of time, in a window that follows the camera's target; it flies west on the east wind and east on the west wind
  const NLO = 3200, LOC = new THREE.InstancedMesh(G.box, new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), NLO), LS = []; LOC.frustumCulled = false; LOC.visible = false; g.add(LOC);
  { const R = rng(6040), cs = ['#5a4020', '#6a4e26', '#7a6030', '#4a3418', '#8a7236', '#6a5a2a'].map(c => new THREE.Color(c));
    for (let j = 0; j < NLO; j++) { LS.push({ bx: R() * 60, bz: R() * 60, v: R(), sp: .8 + 1.8 * R(), px: 8 + 7 * R(), rk: R(), ph: R() * 6.28, ph2: R() * 6.28, wf: .9 + 1.8 * R() }); LOC.setColorAt(j, cs[Math.floor(R() * cs.length)]); } LOC.instanceColor.needsUpdate = true; }
  const locD = t => pwl(t, [[22.3, 0], [23.6, 1], [27.4, 1], [27.9, .35], [31.2, .35], [31.8, 1], [32.8, 1], [33.9, 0]]);
  const locAt = (t, cam) => { const dens = locD(t), ok = dens > .004 && cam && cam.userData && cam.userData.T; LOC.visible = !!ok; if (!ok) return;
    const T = cam.userData.T, W = cam.userData.W || 3, cp = cam.position, hx = 1.5 * W + .6, ke = SID === 'morning' ? 2.4 : 1, hz = 1.5 * W + .6, hy = .6 * W + .5, Lx = hx * (1 + ke), Lz = 2 * hz, xf = xfront(t);
    const q = t <= 31.6 ? t : 63.2 - t, dirW = Math.PI * (1 - smooth(31.3, 32.0, t));                                       // the east wind drives the swarm west (10:13); the west wind carries it east (10:19)
    for (let j = 0; j < NLO; j++) { const o = LS[j];
      const x = T[0] - hx + ((((o.bx - o.sp * q * 1.1) - (T[0] - hx)) % Lx) + Lx) % Lx, z = T[2] - hz + (((o.bz + .35 * Math.sin(o.wf * t + o.ph) - (T[2] - hz)) % Lz) + Lz) % Lz;
      const y = hC(x, z) + .03 + Math.pow(o.v, 1.7) * hy * 2 + .06 * Math.sin(o.wf * 1.3 * t + o.ph2); let sc = .0001;
      if (o.rk < dens && x > xf - 1) { const dc = Math.hypot(x - cp.x, y - cp.y, z - cp.z); sc = Math.max(.0001, Math.min(.06, Math.max(.007, o.px * .425 * dc / 1920)) * smooth(1.3, 2.8, dc)); }
      _fo.position.set(x, y, z); _fo.rotation.set(0, dirW + .7 * Math.sin(o.wf * t * 1.7 + o.ph), .3 * Math.sin(o.wf * 2.3 * t + o.ph2)); _fo.scale.set(sc * 1.7, sc * .5, sc * .55); _fo.updateMatrix(); LOC.setMatrixAt(j, _fo.matrix); }
    LOC.instanceMatrix.needsUpdate = true; };
  // ---- the east wind (10:13): pale streaks running west across the land in the night
  const NWD = 260, WND = new THREE.InstancedMesh(G.box, new THREE.MeshBasicMaterial({ color: 0xb8c8e8, transparent: true, opacity: .3, depthWrite: false, toneMapped: false }), NWD), WS = []; WND.frustumCulled = false; WND.visible = false; g.add(WND);
  { const R = rng(6050); for (let j = 0; j < NWD; j++) WS.push({ bx: R() * 80, bz: R() * 80, v: R(), sp: 5 + 5 * R(), len: .35 + .5 * R() }); }
  const windAt = (t, cam) => { const a = ON(t, 20.9, 21.4, 23.0, 23.6), ok = a > .01 && cam && cam.userData && cam.userData.T; WND.visible = !!ok; if (!ok) return; WND.material.opacity = .3 * a;
    const T = cam.userData.T, W = cam.userData.W || 3, hx = 1.5 * W + .6, hz = 1.5 * W + .6, hy = .35 * W + .3, Lx = 2 * hx, Lz = 2 * hz;
    for (let j = 0; j < NWD; j++) { const o = WS[j], x = T[0] - hx + ((((o.bx - o.sp * t) - (T[0] - hx)) % Lx) + Lx) % Lx, z = T[2] - hz + (((o.bz - (T[2] - hz)) % Lz) + Lz) % Lz, y = hC(x, z) + .08 + o.v * hy, th = .0016 * W;
      _fo.position.set(x, y, z); _fo.rotation.set(0, 0, 0); _fo.scale.set(o.len * W * .3, th, th); _fo.updateMatrix(); WND.setMatrixAt(j, _fo.matrix); }
    WND.instanceMatrix.needsUpdate = true; };
  // ---- the light in Goshen (10:23): a warm light, a column of light from the sky and a pool of it on the ground, while the rest of Egypt is dark
  const goshL = new THREE.PointLight(0xffd29a, 0, 6.5, 1.3); goshL.position.set(GC[0], hC(GC[0], GC[1]) + 1.3, GC[1] - .4); g.add(goshL);
  const goshS = shaft(5.0, .6, 1.7, [1, .85, .55], .8, .2); goshS.position.set(GC[0], hC(GC[0], GC[1]) - .02, GC[1]); goshS.visible = false; g.add(goshS);
  const goshP = pool(2.2, 0xffd890, 0); goshP.position.set(GC[0], hC(GC[0], GC[1]) + .02, GC[1]); goshP.visible = false; g.add(goshP);
  const goshG = spriteGlow(GC[0], hC(GC[0], GC[1]) + 1.0, GC[1] - .3, 3.4, 0xffc878, 0); goshG.visible = false; g.add(goshG);
  const exoProps = t => {
    const cam = CAMREF, xf = xfront(t); locAt(t, cam); windAt(t, cam); eatGround(xf); eatTrees(xf);
    { const e = eatW(3.7, xf); fLush.visible = e < .5; fLush.scale.y = 1 - .6 * smooth(0, .5, e); fDry.visible = e >= .5; }
    { const gk = ON(t, 41.5, 42.9, 44.9, 45.3), fl = .97 + .03 * Math.sin(t * 5.3); goshL.intensity = 4.2 * gk * fl; goshS.material.opacity = .4 * gk; goshS.visible = gk > .01; goshP.material.opacity = .55 * gk; goshP.visible = gk > .01; goshG.material.opacity = .16 * gk; goshG.visible = gk > .01; }
  };
  // ---- the people of the court: the servants of Pharaoh (10:7)
  const EGT = ['#efe6d0', '#e8dcc0', '#d8c9a8', '#f2ead6', '#e0d4b8', '#d8ccb0'], EGS = ['#a8714a', '#b98a62', '#9a6a44', '#c58c60', '#a8714a', '#b98a62'];
  const TP = EGT.map((top, j) => person(rng(5810 + j), { pants: '#efe6d0', top, skin: EGS[j], hair: '#1a1410', long: j === 2 || j === 5, sash: '#8a6a3a', seed: 5810 + j }, j === 2 || j === 5 ? .42 : .45));
  g.add(...TP.map(o => o.group));
  // ---- Aaron (10:3), Moses' brother, the Aaron of Exodus 4 to 9
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);
  // ---- the livestock of Goshen (10:9, 10:24-26)
  const addAn = (s, keys, o = {}) => { g.add(s.group); SHP.push({ s, keys, i: SHP.length, sc: o.sc ?? .6, ap: 0, show: o.show || (() => true), lie: o.lie || null, hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1 }); return SHP[SHP.length - 1]; };
  const mkAn = (k, sd) => k === 'ox' ? makeOx(rng(sd)) : k === 'go' ? mkGoat(sd) : makeSheep(rng(sd));
  const GW = [[16.2, 18.6], [41.3, 45.2], [49.9, 52.95]], GSH = SH(...GW);   // the windows in which Goshen is seen: 'young and old, with our flocks', 'light where they lived', 'not a hoof left behind'
  [[-5.55, 3.6, 'sh'], [-5.75, 4.45, 'sh'], [-5.35, 5.05, 'go'], [-1.95, 3.55, 'sh'], [-1.7, 4.5, 'sh'], [-2.15, 5.05, 'ox'], [-3.0, 5.35, 'sh'], [-4.25, 5.3, 'go'], [-4.1, 2.55, 'sh'], [-3.05, 2.5, 'ox'], [-5.0, 5.4, 'ox']]
    .forEach(([x, z, k], i) => addAn(mkAn(k, 6100 + i), [[0, x, z, 'L']], { sc: k === 'ox' ? .55 : .6, show: GSH, hd: (i * 1.7) % 6.28 }));

  // ================================ the acts
  // ---- Pharaoh on his throne (10:1-29), the guards with him; he turns away when he will not let them go (10:20) and at the end (10:28)
  still(pha, TH, 0, 60.7, { face: t => aLerp(aLerp(aLerp(HE, HN, ON(t, 34.2, 35.0, 36.0, 36.7)), HN, smooth(57.4, 58.4, t)), HW, smooth(58.4, 59.6, t)), ex: t => mixA({ lx: -.03 }, aO(.35 * ON(t, 12.9, 13.3, 13.9, 14.3)), aP(.4 * ON(t, 18.9, 19.3, 19.8, 20.2)), aF(.3 * ON(t, 28.6, 29.0, 31.0, 31.5)), aO(.35 * ON(t, 29.8, 30.2, 30.9, 31.2)), aP(.45 * ON(t, 45.9, 46.3, 48.2, 48.6)), aO(.3 * ON(t, 53.2, 53.6, 54.4, 54.8)), aP(.5 * ON(t, 55.4, 55.8, 57.2, 57.7))) });
  still(gu1, [-6.0, -1.55], 0, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 0, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // ---- the servants of Pharaoh speak to him (10:7)
  [[TP[0], -5.25, -1.5, -.7], [TP[1], -5.4, .1, -2.4], [TP[2], -4.95, -.55, -1.62]].forEach(([f, x, z, h], j) => still(f, [x, z], 6.4, 13.2, { face: () => h, ex: tt => mixA({ lx: .06 + .02 * Math.sin(tt * 1.2 + j) }, j === 0 ? aO(.6 * ON(tt, 9.9, 10.3, 11.0, 11.5)) : j === 1 ? aP(.7 * ON(tt, 10.7, 11.1, 12.2, 12.7)) : aF(.4 * ON(tt, 7.6, 8.0, 12.5, 13.0))) }));
  // ---- Moses and Aaron before Pharaoh: the warning (10:3-4), 'we will go with our young and our old' (10:9), 'not a hoof' (10:26), 'just as you say' (10:29); they are not in the court during the darkness
  still(MO, xMC, [[0, 20.8], [27.4, 36.8], [44.4, 60.7]], 0, { face: t => aLerp(HW, -.8, ON(t, 14.4, 14.8, 18.4, 18.8) + ON(t, 48.6, 49.0, 60.7, 61.0)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aP(.5 * ON(tt, .8, 1.3, 2.4, 2.9)), aO(.6 * ON(tt, 3.0, 3.4, 4.3, 4.8)), aO(.8 * ON(tt, 14.7, 15.1, 17.6, 18.2)), aP(.8 * ON(tt, 50.0, 50.4, 51.8, 52.5)), aF(.5 * ON(tt, 58.0, 58.4, 60.0, 60.5))) });
  still(AA, xAC, [[0, 20.8], [27.4, 36.8], [44.4, 60.7]], 0, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 }, aF(.3 * ON(tt, 1.0, 1.5, 59.0, 60.2))) });
  // ---- the people of the court in the darkness (10:23): they stand and shuffle with their hands out, and cannot see one another
  [[TP[0], -5.0, -1.7, .3], [TP[1], -4.6, -.7, -1.0], [TP[2], -5.4, -.15, 2.2], [TP[3], -3.95, -1.4, 3.4], [TP[4], -4.3, .1, 1.6], [TP[5], -5.5, -2.2, .6]].forEach(([f, x, z, h], j) => {
    const r = route(36.8, [x, z]).go(.12, [x + .22 * Math.cos(h + j), z + .22 * Math.sin(h * 1.3)]);
    act(f, r.keys, { show: W_(36.8, 41.6), sp: 3.2, face: tt => h + .35 * Math.sin(tt * .9 + j * 1.7), ex: tt => mixA({ lx: .16 + .05 * Math.sin(tt * 1.4 + j) }, aE(.9)) }); });
  // ---- Israel in Goshen (10:9, 10:23, 10:26): the old man, the men, the women and the children, calm; in the light they look up
  const IS = mkIsaac(rng(6001)); g.add(IS.group);
  [[IS, -3.75, 3.3, .02], [HB[0], -4.75, 3.3, .25], [HB[1], -2.7, 3.2, -.25], [HB[2], -5.05, 4.15, .35], [HB[3], -2.4, 4.25, -.35], [HB[11], -4.25, 3.8, .1], [WIV[0], -3.2, 3.75, -.1], [HB[12], -2.9, 4.55, -.15], [WIV[1], -4.55, 4.55, .2],
   [KID[0], -3.95, 4.05, 0], [KID[1], -3.4, 4.12, .1], [KID[2], -4.55, 3.95, .2], [KID[3], -2.95, 4.05, -.2], [KID[4], -3.7, 4.4, 0]]
    .forEach(([f, x, z, h], j) => still(f, [x, z], GW, 0, { face: () => h, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + j) - .1 * ON(tt, 42.0, 42.6, 44.6, 45.1) * (j < 9 ? 1 : .6) }, j < 9 ? aO(.28 * ON(tt, 42.1, 42.7, 44.5, 45.0)) : aF(.3 * ON(tt, 42.1, 42.7, 44.5, 45.0))) }));

"""
a0 = s.index("  // ---- the places (Exodus 9)"); b0 = s.index("  [ben, joL, ...br, sv, pha, ")
s = s[:a0] + NEW + s[b0:]
# ---- update(): the props, the livestock, the tents and the lights follow the Exodus 10 timeline
s = rep(s, "    // ---- Exodus 9\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 10\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    tentObjs.forEach(o => { o.m.visible = sid === 'goshen' || sid === 'flock'; });\n", "    tentObjs.forEach(o => { o.m.visible = GOSID.includes(sid); });\n")
s = rep(s, "    { fLush.scale.y = 1; fLush.visible = true; fDry.visible = false; }\n", "")
s = rep(s, "    bedL.visible = true; bedL2.visible = true; caveL.visible = true;", "    bedL.visible = true; bedL2.visible = true; caveL.visible = true; goshL.visible = true;")
s = rep(s, "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL, bedL2, caveL]", "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL, bedL2, caveL, goshL]")
# ---- the light presets of the swarm days, the night and the darkness
s = rep(s, "  const GOLDS = ['#a0a4c0', '#5a4c44', .88, '#ffc890', 2.8, [9, 2.6, -5], .5, '#ffcf9a', FD, 14];\n",
        "  const GOLDS = ['#a0a4c0', '#5a4c44', .88, '#ffc890', 2.8, [9, 2.6, -5], .5, '#ffcf9a', FD, 14];\n"
        "  const LOCU = ['#b0a090', '#5a4a3c', .92, '#ffc080', 2.4, [9, 2.6, -5], .45, '#e8b880', FD, 14];\n"
        "  const DARK = ['#2a3254', '#12121c', .5, '#6a78b8', .4, [9, 3.4, -5], .22, '#4a5a98', FD, 14];\n"
        "  const DARKG = ['#364066', '#181826', .55, '#8aa0e0', .42, [-6, 5, 8], .24, '#ffc880', FD, 14];\n")
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world60.js', 'w').write(s)
print('world60.js', len(s))
