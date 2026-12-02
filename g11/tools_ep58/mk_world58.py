#!/usr/bin/env python3
# Derives g11/src/world58.js from world57.js (the same floating country: Pharaoh's court in the west, the Nile, Goshen in the south-west, the sky),
# replacing the Exodus 7 acts with the Exodus 8 acts (NRSV-CE 8, NABRE 7:26-8:28): the frog warning, the frogs from the Nile and in the court, the magicians' frogs,
# Pharaoh's prayer request and 'tomorrow', the dead frogs in heaps and the stench, the dust that becomes gnats, the finger of God, the flies, Goshen spared, the bargaining, the flies leaving.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world57.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 58: Exodus 8 (NRSV-CE; the same events are 7:26-8:28 in the NABRE). The LORD told Moses to say to Pharaoh: 'Let my people go, so that they may worship me. If you refuse, I will plague your whole country with frogs' (8:1-2); the Nile shall swarm with frogs that come into the house, the bedroom, the bed, the ovens and the kneading bowls (8:3-4).",
 "// Aaron stretched out his hand over the waters of Egypt, and the frogs came up and covered the land (8:6); the magicians did the same by their secret arts (8:7). Pharaoh asked Moses and Aaron to pray that the LORD take the frogs away, and he would let the people go (8:8); Moses asked when (8:9); 'Tomorrow,' said Pharaoh (8:10).",
 "// The frogs died in the houses, the courtyards and the fields; they were gathered in heaps and the land stank (8:13-14). But when Pharaoh saw there was a respite, he hardened his heart (8:15). Aaron struck the dust with his staff and it became gnats on people and animals (8:16-17); the magicians could not do the same and said 'This is the finger of God' (8:18-19); Pharaoh's heart was hard and he would not listen (8:19).",
 "// The LORD sent swarms of flies into Pharaoh's house and over all Egypt, and the land was ruined (8:24); but Goshen, where the LORD's people lived, was set apart, and there were no flies (8:22). Pharaoh said 'Sacrifice here in the land' (8:25); Moses: 'a three days' journey into the wilderness' (8:27); Pharaoh agreed, 'only not too far', and asked for prayer (8:28); Moses promised to pray and warned: let Pharaoh not deal falsely again (8:29); the flies went away (8:31); Pharaoh hardened his heart this time also (8:32). Omitted: the frogs in every oven and bowl as separate scenes, the animals of Egypt and Israel's sacrifice detail (8:26).",
 "// Cinematic interpretation (Scripture gives none of these): the shaft of light at the first shot (God is not drawn), the court, the throne and the guards, the three magicians and where they stand, how the frogs hop out of the Nile and spread, the heaps and the Egyptians who gather them, the gnats and the flies as specks, Goshen as a calm camp of Hebrews, the light and the sky in every shot."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run
RUNS = [(0.0, 2.9, 'MORN0'), (2.9, 9.3, 'PHAR'), (9.3, 14.8, 'MORN'), (14.8, 22.3, 'PHAR'), (22.3, 27.7, 'HAZE'), (27.7, 35.6, 'DRY'), (35.6, 37.4, 'PHAR'), (37.4, 40.0, 'HAZE'), (40.0, 43.0, 'GOLD'), (43.0, 56.1, 'PHAR'), (56.1, 58.2, 'GOLD'), (58.2, 60.6, 'COLD')]
LP = {'MORN0': 'MORN'}
CL = {'MORN0': '#e8b8a8', 'MORN': '#f0d0a8', 'PHAR': '#e8c8a8', 'HAZE': '#e0c8a8', 'DRY': '#e8d8b8', 'GOLD': '#f4d8a8', 'COLD': '#c8c0b8'}
CE = {'MORN0': '#6a4a58', 'MORN': '#6a5848', 'PHAR': '#6a5848', 'HAZE': '#6a5c4a', 'DRY': '#6a5848', 'GOLD': '#6a5a48', 'COLD': '#5e5058'}
BGG = {'MORN0': ['#4a5a9c', '#f4b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'PHAR': ['#5a86c4', '#f0c898'], 'HAZE': ['#8a98b8', '#d8c8b0'], 'DRY': ['#5a8cc8', '#f6d8a0'], 'GOLD': ['#6a90cc', '#fadca0'], 'COLD': ['#6a8ac0', '#e8c8a8']}
s = rep(s, "  const nightF = t => .3 * (1 - smooth(1.5, 1.9, t)) + .22 * smooth(57.5, 57.9, t);", "  const nightF = t => .22 * (1 - smooth(1.5, 2.6, t));")
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    lp = LP.get(p, p)
    cloud_keys += ["[%s, '%s']" % (a, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a, lp), "Dk(%s, ...%s)" % (round(b - .1, 2), lp)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

# ---- no blood in this episode
s = rep(s, "const BST = 43.3, BZS = .95, BSP = 3.6;", "const BST = 99999, BZS = .95, BSP = 3.6;")

# ---- the Exodus 7 block: keep Moses, the Hebrews and the helpers; the stage of Exodus 8
s = rep(s, "  // ---- Exodus 7 (7:1-25)", "  // ---- Exodus 8 (8:1-32)")
s = rep(s, "const inCt = t => (t >= 1.9 && t < 29.0) || (t >= 52.6 && t < 55.5);", "const inCt = t => t >= 2.9 && t < 60.7;")

NEW = r"""  // ---- the places (Exodus 8)
  const xMC = [-4.25, -1.1], xAC = [-4.3, -.3];                                   // Moses and Aaron before Pharaoh
  const xMB = [-1.25, .45], xAB = [-1.2, 1.15];                                   // Moses and Aaron on the bank of the Nile (8:6)
  const xMGB = [[-1.65, 2.2], [-1.65, 2.7], [-1.65, 3.2]];                        // the magicians on the bank (8:7)
  const xMD = [-3.0, -1.0], xAD = [-2.2, -.95], xDP = [-2.2, -.15];               // the dust: Moses, Aaron, and the place Aaron strikes (8:16-17)
  const xMGR = [[-2.85, .5], [-2.2, .55], [-1.55, .5]], xPD = [-2.2, 1.55], xG1D = [-2.95, 1.85], xG2D = [-1.45, 1.85];   // the magicians in a row, Pharaoh and his guards (8:18-19)
  const GOSH = [[0, -4.8, 3.4, -.3], [1, -3.9, 3.9, .3], [2, -3.1, 3.2, -.5], [3, -2.5, 3.7, .2], [11, -5.5, 4.3, .1], [4, -1.9, 4.4, -.3], [12, -3.5, 4.8, 0], [5, -2.9, 2.8, .5], [6, -4.3, 2.9, .3]];   // Israel in Goshen (8:22)
  const HPC = [[-4.65, -1.75], [-5.2, .15], [-4.1, -.55], [-3.5, -1.95], [-5.35, -2.05]], NH = 24;   // the heaps of dead frogs (8:14)
  const holyS = shaft(8, .18, .6, [1, .86, .52], .9, .3); holyS.position.set(.34, WL - .05, .25); holyS.visible = false; g.add(holyS);
  const stAa = mkStaffW();
  const fxD = spriteGlow(0, 0, 0, 1.0, 0xe8d0a0, 0); fxD.visible = false; g.add(fxD);
  const stinkM = makeMotes({ n: 46, area: [3.4, .6, 2.6], size: .05, v: .1, seed: 61, color: 0xa8b060 }); g.add(stinkM.mesh);
  const _fo = new THREE.Object3D(); _fo.rotation.order = 'YXZ';
  // ---- the frogs (8:2-6): a green body with a pale belly, a head, two eyes, folded hind legs; 220 of them are one instanced mesh
  const frogGeo = (() => { const b = new GB(rng(5901));
    b.add(G.ico0, '#5f8a3c', [0, .03, 0], [.052, .03, .04], [0, 0, 0], .03);
    b.add(G.ico0, '#c9d090', [.004, .014, 0], [.044, .014, .032], [0, 0, 0], .02);
    b.add(G.ico0, '#6a9a44', [.052, .04, 0], [.03, .022, .034], [0, 0, 0], .03);
    for (const sg of [-1, 1]) {
      b.add(G.ico0, '#d8d070', [.06, .064, sg * .022], [.011, .011, .011], [0, 0, 0], .01);
      b.add(G.ico0, '#1a1a10', [.069, .066, sg * .022], [.005, .005, .005], [0, 0, 0], .005);
      b.box('#4f7a30', [-.034, .024, sg * .042], [.058, .014, .018], [0, sg * .5, 0], .03);
      b.box('#4a7430', [-.07, .01, sg * .056], [.04, .008, .016], [0, sg * .3, 0], .03);
      b.box('#5a8a38', [.032, .014, sg * .03], [.014, .028, .012], [0, 0, 0], .03); }
    b.box('#3e6a2a', [0, .06, 0], [.07, .004, .014], [0, 0, 0], .02);
    return b.build(); })();
  const NF = 220, FR = [], FROG = new THREE.InstancedMesh(frogGeo, lam, NF); FROG.frustumCulled = false; FROG.castShadow = true; g.add(FROG);
  { const R = rng(5910);
    const mk = (hx, hz, o = {}) => { const zs = clamp(hz + (R() - .5) * 1.0, -1.0, 3.2), S = [RV(zs) - 1.4, zs], d = Math.hypot(hx - S[0], hz - zs), v = 1.45 + .35 * R(), T = o.T ?? d / v, t0 = o.t0 ?? 9.5 + R() * (d > 3 ? 1.0 : 2.0);
      FR.push({ hx, hz, S: o.S || S, t0, T, ph: R() * 6.28, sz: o.sz ?? (.52 + .22 * R()), td: 22.45 + .85 * R(), tx: 23.55 + .85 * R(), hp: 3.6 + R() * 1.2, hh: R() * 6.28, hero: !!o.hero }); };
    mk(-1.55, 1.7, { t0: -10, T: .01, S: [-1.55, 1.7], sz: .6, hero: true }); mk(-1.25, 1.35, { t0: -10, T: .01, S: [-1.25, 1.35], sz: .55 }); mk(-1.95, 2.05, { t0: -10, T: .01, S: [-1.95, 2.05], sz: .5 });
    const pick = (n, x0, x1, z0, z1, bad) => { let k = 0, tries = 0; while (k < n && tries++ < 400) { const x = x0 + (x1 - x0) * R(), z = z0 + (z1 - z0) * R(); if (bad && bad.some(([bx, bz, br]) => Math.hypot(x - bx, z - bz) < br)) continue; mk(x, z); k++; } };
    pick(60, -3.3, -1.3, -.9, 1.7, [[-1.25, .45, .2], [-1.2, 1.15, .2]]);                                                                        // the bank and the fields
    pick(90, -6.0, -3.8, -2.5, .5, [[-6.02, -.6, .32], [-4.25, -1.1, .2], [-4.3, -.3, .2], [-6.0, -1.55, .2], [-6.0, .35, .2]]);                   // the court
    pick(24, -6.6, -6.1, -1.9, .1, [[-6.02, -.6, .32], [-6.0, -1.55, .2], [-6.0, .35, .2]]);                                                        // the portico and the door
    pick(NF - FR.length, -5.5, -2.0, .6, 1.7, null); }
  const frogsAt = t => {
    for (let i = 0; i < NF; i++) { const f = FR[i], u = t - f.t0;
      if (u <= 0) { _fo.scale.setScalar(.0001); _fo.position.set(0, -5, 0); _fo.rotation.set(0, 0, 0); _fo.updateMatrix(); FROG.setMatrixAt(i, _fo.matrix); continue; }
      const q = clamp(u / f.T, 0, 1), travel = q < 1, wa = .09 * smooth(f.t0 + f.T, f.t0 + f.T + 1.0, t), ang = f.ph + t * .9;
      const x = lerp(f.S[0], f.hx, q) + wa * Math.sin(ang * .7), z = lerp(f.S[1], f.hz, q) + wa * Math.cos(ang * .55 + 1);
      const kd = smooth(f.td, f.td + .25, t);
      let hop = travel ? Math.abs(Math.sin(Math.PI * u * f.hp)) * .05 : Math.pow(Math.max(0, Math.sin(ang * 3.1 + f.ph)), 4) * .03;
      hop *= (1 - kd);
      const hd = travel ? Math.atan2(-(f.hz - f.S[1]), f.hx - f.S[0]) : f.hh + .6 * Math.sin(ang * .3);
      const grow = Math.min(1, u / .15) * (1 - smooth(f.tx, f.tx + .5, t)), sc = f.sz * (f.hero ? 1 + .5 * (1 - smooth(2.9, 3.0, t)) : 1) * grow + .0001;
      _fo.position.set(x, hC(x, z) - .004 + hop + .055 * f.sz * kd, z); _fo.rotation.set(Math.PI * kd, hd, travel ? .12 * Math.sin(u * f.hp * Math.PI * 2) : 0); _fo.scale.setScalar(sc); _fo.updateMatrix(); FROG.setMatrixAt(i, _fo.matrix); }
    FROG.instanceMatrix.needsUpdate = true; };
  // ---- the dead frogs gathered in heaps (8:14)
  const HEAPF = new THREE.InstancedMesh(frogGeo, lam, HPC.length * NH), HP = []; HEAPF.frustumCulled = false; HEAPF.castShadow = true; HEAPF.visible = false; g.add(HEAPF);
  { const R = rng(5920); for (const [cx, cz] of HPC) for (let j = 0; j < NH; j++) { const r = Math.sqrt(R()) * .3, a = R() * TAU; HP.push({ x: cx + r * Math.cos(a), z: cz + r * Math.sin(a), h: .02 + .085 * Math.pow(Math.max(0, 1 - r / .32), 1.3) + R() * .02, ry: R() * TAU, rx: Math.PI + (R() - .5) * .7, rz: (R() - .5) * .5, s: .55 + .12 * R() }); }
    HP.forEach((p, i) => { HEAPF.setColorAt(i, new THREE.Color().setRGB(.95 - .15 * R(), .9 - .12 * R(), .72 - .1 * R())); }); HEAPF.instanceColor.needsUpdate = true; }
  const heapsAt = t => { const k = smooth(23.2, 24.2, t), on = t >= 23.1 && t < 30.2; HEAPF.visible = on; if (!on) return;
    HP.forEach((p, i) => { _fo.position.set(p.x, hC(p.x, p.z) + p.h * k - (1 - k) * .12 + .03, p.z); _fo.rotation.set(p.rx, p.ry, p.rz); _fo.scale.setScalar(p.s); _fo.updateMatrix(); HEAPF.setMatrixAt(i, _fo.matrix); }); HEAPF.instanceMatrix.needsUpdate = true; };
  // ---- the gnats (8:17): the dust rises into specks that swirl over the people
  const NG = 170, GN = new THREE.InstancedMesh(G.tet, new THREE.MeshBasicMaterial({ color: 0x2a1c10, toneMapped: false }), NG), GNS = []; GN.frustumCulled = false; GN.visible = false; g.add(GN);
  { const R = rng(5930); for (let j = 0; j < NG; j++) GNS.push({ c: j % 3, d: R() * 1.8, r: .08 + .85 * Math.sqrt(R()), a: R() * TAU, w: (R() < .5 ? -1 : 1) * (1.6 + 2.4 * R()), h: .05 + .55 * R(), ph: R() * 6.28 }); }
  const GNC = [[-2.2, -.15], [-2.2, .5], [-2.2, 1.45]];
  const gnatsAt = t => { const on = t >= 28.8 && t < 36.0; GN.visible = on; if (!on) return;
    for (let j = 0; j < NG; j++) { const o = GNS[j], k = smooth(28.9 + o.d, 29.6 + o.d, t) * (1 - smooth(35.2 + o.d * .3, 35.9, t)), sp = smooth(28.9 + o.d, 31.5 + o.d, t), cc = GNC[o.c], P0 = GNC[0], mv = smooth(29.0 + o.d, 30.6 + o.d, t), cx = lerp(P0[0], cc[0], mv), cz = lerp(P0[1], cc[1], mv), a = o.a + o.w * t, rr = o.r * (.25 + .75 * sp);
      _fo.position.set(cx + rr * Math.cos(a), hC(cx, cz) + .03 + o.h * sp + .05 * Math.sin(t * 7 + o.ph), cz + rr * Math.sin(a)); _fo.rotation.set(t * 5 + j, t * 3, 0); _fo.scale.setScalar(.02 * k + .0001); _fo.updateMatrix(); GN.setMatrixAt(j, _fo.matrix); }
    GN.instanceMatrix.needsUpdate = true; };
  // ---- the flies (8:21-24): swarms in Pharaoh's house, his servants' houses and over the land; they go away at 8:31
  const NFL = 80, FL2 = new THREE.InstancedMesh(G.tet, new THREE.MeshBasicMaterial({ color: 0x120c08, toneMapped: false }), NFL), FLS = []; FL2.frustumCulled = false; FL2.visible = false; g.add(FL2);
  { const R = rng(5940); for (let j = 0; j < NFL; j++) { const grp = j < 10 ? [-6.0, -.6, .35, .3, .65] : j < 18 ? [-4.25, -1.1, .4, .25, .6] : j < 40 ? [-5.1, -.7, 1.6, .1, .7] : j < 50 ? [-6.2, -.6, .7, .1, .6] : [-2.6, .8, 2.2, .1, .7];
      FLS.push({ cx: grp[0], cz: grp[1], rad: grp[2] * (.4 + .6 * Math.sqrt(R())), h0: grp[3], h1: grp[4], a: R() * TAU, w: (R() < .5 ? -1 : 1) * (1.2 + 2.2 * R()), ph: R() * 6.28, lv: R() }); } }
  const fliesAt = t => { const am = smooth(37.3, 38.3, t) * (1 - .45 * smooth(42.6, 43.0, t)) * (1 - smooth(56.2, 57.8, t)), cnt = NFL * am, on = t >= 37.2 && t < 58.1; FL2.visible = on; if (!on) return;
    const lv = smooth(56.2, 57.9, t);
    for (let j = 0; j < NFL; j++) { const o = FLS[j], a = o.a + o.w * t, hh = o.h0 + (o.h1 - o.h0) * (.5 + .5 * Math.sin(t * 2.3 + o.ph)), vis = j < cnt ? Math.min(1, cnt - j) : 0;
      const x = o.cx + o.rad * Math.cos(a) * (.6 + .4 * Math.sin(t * 1.7 + o.ph)) + lv * (2.5 + 1.6 * o.lv) + .03 * Math.sin(t * 9 + o.ph), z = o.cz + o.rad * Math.sin(a) - lv * .6 * o.lv;
      _fo.position.set(x, hC(o.cx, o.cz) + hh + lv * (1.0 + .9 * o.lv), z); _fo.rotation.set(t * 4 + j, t * 3, 0); _fo.scale.setScalar(.028 * vis * (1 - smooth(57.3, 58.0, t)) + .0001); _fo.updateMatrix(); FL2.setMatrixAt(j, _fo.matrix); }
    FL2.instanceMatrix.needsUpdate = true; };
  const exoProps = t => {
    // the shaft of light over the Nile marks the LORD's word (8:1); God is not drawn
    { const hs = .6 * ON(t, -.1, 0.0, 2.5, 2.9) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01; }
    // ---- Aaron's staff: upright in his hand, held out over the waters (8:5-6), and the strike on the dust (8:17)
    stAa.visible = false; state.tip = null;
    if (AA.group.visible) { const hd = handW(AA, 1), kx = ON(t, 9.4, 9.9, 12.6, 13.3), kr = smooth(27.75, 28.3, t), ks = smooth(28.45, 28.75, t), kb = smooth(29.4, 30.0, t), kk = ks * (1 - kb);
      const wx = xDP[0] - hd.x, wy = hC(xDP[0], xDP[1]) + .02 - hd.y, wz = xDP[1] - hd.z, wl = Math.hypot(wx, wy, wz) || 1;
      const dx = lerp(lerp(.12, .95, kx) + .2 * kr, wx / wl, kk), dy = lerp(lerp(1, .3, kx), wy / wl, kk), dz = lerp(0, wz / wl, kk), dl = Math.hypot(dx, dy, dz);
      held(stAa, hd, [dx, dy, dz]); const sy = lerp(1, (clamp(wl, .37, .62) - .12) / .25, kk); stAa.scale.y = sy; const rch = .12 + .25 * sy;
      state.tip = [hd.x + dx / dl * rch, hd.y + dy / dl * rch, hd.z + dz / dl * rch, wl]; }
    else stAa.scale.y = 1;
    if (typeof window !== 'undefined') window.__tip = state.tip;
    // ---- the puff where the dust is struck
    { const v = Math.exp(-(((t - 28.75) / .2) ** 2)); fxD.visible = v > .02; if (fxD.visible) { fxD.position.set(xDP[0], hC(xDP[0], xDP[1]) + .06, xDP[1]); fxD.material.opacity = .7 * v; fxD.scale.set(.6, .6, 1); } }
    frogsAt(t); heapsAt(t); gnatsAt(t); fliesAt(t);
  };
  // ---- Aaron (8:5), Moses' brother, the Aaron of Exodus 4 to 7
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);
  // ---- the three magicians of Egypt (8:7, 8:18): dark blue and maroon robes with gold sashes; Scripture gives no look
  const MGs = [[5801, '#2a3a6a', '#7a2a3a', '#b98a62'], [5802, '#5a2a3a', '#2a3a6a', '#a8714a'], [5803, '#2a4a5a', '#5a2a3a', '#c58c60']].map(([sd, top, mantle, skin]) => person(rng(sd), { pants: '#e0d6bc', top, skin, hair: '#1a1410', cloth: '#d8ccb0', mantle, sash: '#c8a848', seed: sd }, .5));
  g.add(...MGs.map(o => o.group));
  // ---- the Egyptians who gather the dead frogs (8:14)
  const DG = [[5810, '#efe6d0', '#a8714a'], [5811, '#e8dcc0', '#b98a62'], [5812, '#d8c9a8', '#9a6a44']].map(([sd, top, skin]) => person(rng(sd), { pants: '#efe6d0', top, skin, hair: '#1a1410', sash: '#8a6a3a', seed: sd }, .43));
  g.add(...DG.map(o => o.group));

  // ================================ the acts
  // ---- Pharaoh on his throne (8:1-15), at the place of the dust (8:19), and on his throne again; the guards with him
  still(pha, TH, 2.9, 27.7, { face: () => HE, ex: t => mixA({ lx: -.03 }, aO(.35 * ON(t, 7.9, 8.2, 8.7, 9.0)), aO(.4 * ON(t, 15.0, 15.4, 17.8, 18.4)), aO(.35 * ON(t, 20.7, 21.0, 21.6, 22.0))) });
  still(pha, TH, 24.9, 27.7, { face: t => aLerp(aLerp(HE, 0, .65), HE, smooth(26.3, 27.0, t)), ex: t => mixA({ lx: -.03 }, aO(.4 * ON(t, 25.0, 25.4, 26.0, 26.5))) });
  still(pha, xPD, 27.7, 35.6, { face: () => HN, ex: t => mixA({ lx: -.03 }, aO(.4 * ON(t, 34.0, 34.4, 35.0, 35.5))) });
  still(pha, TH, 35.6, 60.7, { face: t => aLerp(HE, aLerp(0, HE, .2), smooth(57.6, 58.6, t)), ex: t => mixA({ lx: -.03 }, aO(.5 * ON(t, 43.2, 43.5, 44.4, 44.9)), aO(.4 * ON(t, 48.5, 48.9, 50.0, 50.4)), aF(.3 * ON(t, 50.5, 50.9, 51.3, 51.6))) });
  still(gu1, [-6.0, -1.55], 2.9, 27.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 2.9, 27.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  still(gu1, xG1D, 27.7, 35.6, { face: () => HN, ex: () => mixA({ lx: -.02 }) }); still(gu2, xG2D, 27.7, 35.6, { face: () => HN, ex: () => mixA({ lx: -.02 }) });
  still(gu1, [-6.0, -1.55], 35.6, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 35.6, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // ---- Moses and Aaron before Pharaoh: the warning (8:1-4)
  still(MO, xMC, 2.9, 9.3, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aO(.6 * ON(tt, 3.15, 3.5, 4.4, 4.8)), aP(.7 * ON(tt, 5.2, 5.6, 6.5, 7.0))) });
  still(AA, xAC, 2.9, 9.3, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 }, aF(.3 * ON(tt, 3.0, 3.5, 8.8, 9.2))) });
  // ---- on the bank of the Nile: Aaron stretches out his hand (8:5-6)
  still(MO, xMB, 9.3, 14.8, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aO(.5 * ON(tt, 9.4, 9.8, 11.6, 12.2))) });
  still(AA, xAB, 9.3, 14.8, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 - 1.0 * ON(tt, 9.4, 9.9, 12.6, 13.3) }, { a1z: .1 }) });
  // ---- the magicians bring up frogs too (8:7)
  MGs.forEach((f, i) => still(f, xMGB[i], 12.8, 14.8, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3 + i) }, aE(.8 * ON(tt, 12.9 + .12 * i, 13.3 + .12 * i, 14.4, 14.8))) }));
  // ---- the brothers before Pharaoh: the prayer, 'when', 'tomorrow' (8:8-10)
  still(MO, xMC, 14.8, 22.3, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 15.0, 15.5, 18.0, 18.6)), aO(.6 * ON(tt, 19.0, 19.4, 20.1, 20.5))) });
  still(AA, xAC, 14.8, 22.3, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 }, aF(.3 * ON(tt, 15.0, 15.5, 21.5, 22.0))) });
  // ---- the Egyptians gather the dead frogs (8:14)
  DG.forEach((f, j) => still(f, [[-4.95, -1.35], [-4.5, .05], [-3.8, -.9]][j], 22.3, 27.7, { face: () => [HW, HN, HE][j], ex: tt => mixA({ lx: .5 + .06 * Math.sin(tt * 5 + j * 1.9) }, aD(.45 + .4 * Math.sin(tt * 5.5 + j * 2.3))) }));
  // ---- Aaron strikes the dust (8:16-17) and the magicians fail (8:18-19)
  still(MO, xMD, 27.7, 35.6, { face: () => 0, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 28.0, 28.6, 34.0, 35.0))) });
  still(AA, xAD, 27.7, 35.6, { face: () => 0, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 - 1.7 * smooth(27.75, 28.3, tt) + .8 * smooth(28.45, 28.75, tt) + .9 * smooth(29.4, 30.1, tt) }, { a1z: .1 }) });
  MGs.forEach((f, i) => still(f, xMGR[i], 27.7, 35.6, { face: () => HN, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3 + i) }, aE(.7 * ON(tt, 30.4 + .1 * i, 30.8 + .1 * i, 31.8, 32.2)), aO(.55 * ON(tt, 32.2, 32.6, 33.2, 33.6)), i === 1 ? { a1x: -2.6 * ON(tt, 33.5, 33.9, 34.9, 35.3) } : {}) }));
  // ---- the brothers again before Pharaoh: sacrifice here, three days, agreed, the promise (8:25-29)
  still(MO, xMC, 43.0, 56.1, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 43.2, 43.6, 44.8, 45.2)), aO(.6 * ON(tt, 45.3, 45.7, 47.7, 48.1)), aF(.45 * ON(tt, 52.0, 52.4, 53.9, 54.3)), aP(.7 * ON(tt, 54.2, 54.5, 55.5, 55.9))) });
  still(AA, xAC, 43.0, 56.1, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 }, aF(.3 * ON(tt, 43.2, 43.8, 55.0, 55.8))) });
  // ---- Israel in Goshen (8:22): a calm camp, nobody troubled
  GOSH.forEach(([k, x, z, h], j) => still(HB[k], [x, z], 40.0, 43.0, { face: () => h, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + j) }, j % 3 === 0 ? aO(.25 * ON(tt, 40.4 + .1 * j, 40.9 + .1 * j, 42.0, 42.6)) : {}) }));

"""
a0 = s.index("  // ---- the places (Exodus 7)"); b0 = s.index("  [ben, joL, ...br, sv, pha, ")
s = s[:a0] + NEW + s[b0:]

# ---- update(): the props and the lights follow the Exodus 8 timeline
s = rep(s, "    // ---- Exodus 7\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 8\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    tentObjs.forEach(o => { o.m.visible = false; });\n", "    tentObjs.forEach(o => { o.m.visible = sid === 'goshen'; });\n")
s = rep(s, "{ const dk = ON(t, 55.6, 56.4, 59.4, 60.4); dust.update(t, 0, [0, 0, 0]); dustR.update(t, dk * .4, [-1.7, .25, 1.5]); }",
        "{ dust.update(t, 0, [0, 0, 0]); dustR.update(t, ON(t, 28.55, 28.8, 29.6, 30.6) * .8, [-2.2, .1, -.15]); stinkM.update(t, ON(t, 22.6, 23.4, 27.0, 28.0) * .55, [-4.4, .1, -.7]); }")

# ---- the light and the sky over the story (0-60.6), one preset per run
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world58.js', 'w').write(s)
print('world58.js', len(s))
