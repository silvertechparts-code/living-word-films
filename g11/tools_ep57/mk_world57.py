#!/usr/bin/env python3
# Derives g11/src/world57.js from world56.js (the same floating country: Pharaoh's court in the west, the Nile, the roads, the sky),
# replacing the Exodus 6 acts with the Exodus 7 acts: Aaron's staff becomes a snake before Pharaoh, the magicians' staffs, the swallowing,
# the bank of the Nile in the morning, the strike, the blood spreading up and down the river, the dead fish, the magicians' bowls, Pharaoh going into his house, the Egyptians digging, seven notches.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world56.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 57: Exodus 7 (NRSV-CE). The LORD said to Moses: 'I have made you like God to Pharaoh, and your brother Aaron shall be your prophet' (7:1); Pharaoh will not listen, but the LORD will lay his hand on Egypt, and the Egyptians shall know that he is the LORD (7:2-5). Moses was eighty and Aaron eighty-three when they spoke to Pharaoh (7:7).",
 "// Aaron threw down his staff before Pharaoh and it became a snake (7:10). Pharaoh's wise men and the magicians of Egypt did the same with their secret arts: each threw down a staff and it became a snake, but Aaron's staff swallowed theirs (7:11-12). Pharaoh's heart was hardened and he would not listen, as the LORD had said (7:13).",
 "// 'Go to Pharaoh in the morning, as he is going out to the water; stand by the bank of the Nile' (7:14-15). Moses told him: 'Let my people go, so that they may worship me... by this you shall know that I am the LORD: I will strike the water of the Nile, and it shall be turned to blood' (7:16-17). Aaron lifted up the staff and struck the water before Pharaoh, and all the water of the Nile was turned to blood (7:20).",
 "// The fish died, the river stank and the Egyptians could not drink (7:21); the magicians did the same by their secret arts (7:22); Pharaoh turned and went into his house (7:23); the Egyptians dug along the Nile for water to drink (7:24); seven days passed (7:25). Omitted: the command to Aaron to stretch his hand over every water of Egypt, ponds and cisterns (7:19), and the staff-and-blood detail that all water in vessels of wood and stone turned (7:19-20).",
 "// Cinematic interpretation (Scripture gives none of these): the shaft of light over the Nile that marks the LORD's word (God is not drawn), the court with the throne and the guards, the three magicians and their placing, how the snakes move and swallow each other, the bank where the brothers wait, the bowls of the magicians, the way the red spreads up and down the river, the fish, the flies, the diggers and the post with seven notches."]
s = '\n'.join(hdr + L[5:])
s = rep(s, "import { GB, G, rng, lerp, clamp, smooth, lam, person, pose, spriteGlow, shaft, pool } from './kit.js';", "import { GB, G, rng, lerp, clamp, smooth, lam, person, pose, spriteGlow, shaft, pool, ringMesh } from './kit.js';")

# ---- the light of the sea and the sky, one preset per run
RUNS = [(0.0, 1.9, 'SUNSET'), (1.9, 25.4, 'PHAR'), (25.4, 29.0, 'DRY'), (29.0, 43.4, 'MORN'), (46.4, 52.6, 'COLD'), (52.6, 55.4, 'DRY'), (55.4, 57.6, 'HAZE'), (57.6, 60.6, 'SUNSET')]
CL = {'SUNSET': '#e8a898', 'MORN': '#f0d0a8', 'PHAR': '#e8c8a8', 'COLD': '#c8c0b8', 'DRY': '#e8d8b8', 'HAZE': '#e0c8a8'}
CE = {'SUNSET': '#6a4a50', 'MORN': '#6a5848', 'PHAR': '#6a5848', 'COLD': '#5e5058', 'DRY': '#6a5848', 'HAZE': '#6a5c4a'}
BGG = {'SUNSET': ['#3a4a8c', '#f0a070'], 'MORN': ['#6a8cc8', '#f8d098'], 'PHAR': ['#5a86c4', '#f0c898'], 'COLD': ['#6a8ac0', '#e8c8a8'], 'DRY': ['#5a8cc8', '#f6d8a0'], 'HAZE': ['#8a98b8', '#d8c8b0']}
s = rep(s, "  const PHW = t => Math.max(ON(t, 3.0, 3.1, 5.9, 6.0), ON(t, 52.4, 52.5, 54.7, 54.8));   // Pharaoh's shots are in daylight\n"
        "  const nightF = t => (.5 * (1 - smooth(12.0, 17.0, t)) + .45 * smooth(47.0, 50.0, t)) * (1 - PHW(t));",
        "  const nightF = t => .3 * (1 - smooth(1.5, 1.9, t)) + .22 * smooth(57.5, 57.9, t);")
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    cloud_keys += ["[%s, '%s']" % (a, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a, p), "Dk(%s, ...%s)" % (round(b - .1, 2), p)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

# ---- the Nile: the blood is a second sheet just above the water, its opacity set per slice so the red spreads from the strike up and down the river (7:20)
old_w = """  const NWS = 42, water = (() => { const geo = new THREE.BufferGeometry(), P = [], I = [];
    for (let i = 0; i <= NWS; i++) { const z = -10.4 + 20.8 * i / NWS, cx = RV(z), hw = RW + .95; P.push(cx - hw, WL, z, cx + hw, WL, z); }
    for (let i = 0; i < NWS; i++) { const a = 2 * i; I.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
    geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setIndex(I); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color: 0x3a6c92, emissive: 0x14304a, transparent: true, opacity: .92, side: THREE.DoubleSide })); m.receiveShadow = true; g.add(m); return m; })();"""
new_w = """  const NWS = 84, WGEO = (() => { const geo = new THREE.BufferGeometry(), P = [], I = [];
    for (let i = 0; i <= NWS; i++) { const z = -10.4 + 20.8 * i / NWS, cx = RV(z), hw = RW + .95; P.push(cx - hw, WL, z, cx + hw, WL, z); }
    for (let i = 0; i < NWS; i++) { const a = 2 * i; I.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
    geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setIndex(I); geo.computeVertexNormals(); return geo; })();
  const water = (() => { const m = new THREE.Mesh(WGEO, new THREE.MeshLambertMaterial({ color: 0x3a6c92, emissive: 0x14304a, transparent: true, opacity: .92, side: THREE.DoubleSide })); m.receiveShadow = true; g.add(m); return m; })();
  const bloodGeo = WGEO.clone(); bloodGeo.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array((NWS + 1) * 2 * 4).fill(1), 4));
  const BLM = new THREE.MeshLambertMaterial({ color: 0x8a1410, emissive: 0x2a0402, transparent: true, vertexColors: true, side: THREE.DoubleSide, depthWrite: false });
  const bloodM = (() => { const m = new THREE.Mesh(bloodGeo, BLM); m.position.y = .004; m.renderOrder = 2; m.visible = false; g.add(m); return m; })();
  const BST = 43.3, BZS = .95, BSP = 3.6;                                    // the strike at 43.3 on the water at z .95; the red front runs 3.6 units a second both ways
  const bloodCover = (z, t) => { if (t < BST) return 0; const f = (t - BST) * BSP; return 1 - smooth(f - 1.6, f, Math.abs(z - BZS)); };"""
s = rep(s, old_w, new_w)
old_r = "      RIP.forEach(m => { const u = m.userData, z = ((u.z0 + t * u.sp) % 20.8) - 10.4; m.position.set(RV(z) + u.o, WL + .006, z); m.scale.x = u.w / .34; m.material.opacity = .6 * smooth(-9.4, -8, z) * smooth(9.4, 8, z); }); }"
new_r = """      RIP.forEach(m => { const u = m.userData, z = ((u.z0 + t * u.sp) % 20.8) - 10.4, cv = bloodCover(z, t); m.position.set(RV(z) + u.o, WL + .006, z); m.scale.x = u.w / .34; m.material.opacity = .6 * smooth(-9.4, -8, z) * smooth(9.4, 8, z); m.material.color.setRGB(lerp(.62, .55, cv), lerp(.78, .1, cv), lerp(.87, .08, cv)); });
      bloodM.visible = t > BST - .1 && t < 60.8; if (bloodM.visible) { const ca4 = bloodGeo.attributes.color, mx0 = lerp(.72, .95, smooth(BST, 47.0, t)); for (let i = 0; i <= NWS; i++) { const a = mx0 * bloodCover(-10.4 + 20.8 * i / NWS, t); ca4.setW(2 * i, a); ca4.setW(2 * i + 1, a); } ca4.needsUpdate = true; } }"""
s = rep(s, old_r, new_r)

# ---- the Exodus 6 block: keep its helpers; the stage of Exodus 7
s = rep(s, "  // ---- Exodus 6 (6:1-30)", "  // ---- Exodus 7 (7:1-25)")
s = rep(s, "const inCt = t => (t >= 3.0 && t < 6.0) || (t >= 52.4 && t < 54.8);", "const inCt = t => (t >= 1.9 && t < 29.0) || (t >= 52.6 && t < 55.5);")
s = rep(s, "const YARD = t => t >= 17.0 && t < 22.2;", "const YARD = t => false;")

NEW = r"""  // ---- the staffs and the snakes (7:9-12): a world-size staff is a thin box with a knob; a snake is a chain of 16 boxes whose last one is the head
  const _hv = new THREE.Vector3(), _hv2 = new THREE.Vector3(), _hq = new THREE.Quaternion(), _hq2 = new THREE.Quaternion(), UPV = new THREE.Vector3(0, 1, 0), dirV = new THREE.Vector3();
  const handW = (f, i, dy = -.43) => { g.updateMatrixWorld(true); _hv.set(0, dy, 0); f.arms[i].localToWorld(_hv); return g.worldToLocal(_hv).clone(); };
  const mkStaffW = () => { const b = new GB(rng(5411)); b.box('#6b4a2c', [0, 0, 0], [.02, .5, .02], [0, 0, 0], .003); b.add(G.ico0, '#5a3a20', [0, .25, 0], [.028, .028, .028], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const held = (m, hd, d) => { dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * .12, hd.y + dirV.y * .12, hd.z + dirV.z * .12); m.visible = true; };
  const SNSEG = 16;
  const mkSnake = (sd, c1, c2, ch, ce) => { const grp = new THREE.Group(), ms = []; g.add(grp);
    const ba = new GB(rng(sd)), bb = new GB(rng(sd + 1)), bh = new GB(rng(sd + 2));
    ba.box(c1, [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bb.box(c2, [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bh.box(ch, [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bh.add(G.ico0, ce, [.35, .35, .3], [.2, .2, .2], [0, 0, 0], .001); bh.add(G.ico0, ce, [-.35, .35, .3], [.2, .2, .2], [0, 0, 0], .001);
    const ga = ba.build(), gb2 = bb.build(), gh = bh.build();
    for (let k = 0; k < SNSEG; k++) { const m = new THREE.Mesh(k === SNSEG - 1 ? gh : (k % 2 ? gb2 : ga), lam); m.castShadow = true; grp.add(m); ms.push(m); }
    grp.visible = false; return { grp, ms }; };
  const snakePts = (t, T, H, amp, rise, ph) => { const P = [], dx = H[0] - T[0], dz = H[1] - T[1], Ln = Math.hypot(dx, dz) || .001, px = -dz / Ln, pz = dx / Ln;
    for (let k = 0; k <= SNSEG; k++) { const u = k / SNSEG, env = Math.sin(Math.PI * Math.min(1, u * 1.15)) ** .7, w = amp * env * Math.sin(u * 15 - t * 9.5 + ph), x = T[0] + dx * u + px * w, z = T[1] + dz * u + pz * w;
      P.push(new THREE.Vector3(x, hC(x, z) + .014 + rise * .16 * Math.pow(u, 2.4), z)); }
    return P; };
  const setSnake = (S, P, th = 1) => { for (let k = 0; k < SNSEG; k++) { const a = P[k], b = P[k + 1], m = S.ms[k], w = (k === SNSEG - 1 ? .05 : .024 + .012 * Math.sin(Math.PI * (k + .5) / SNSEG)) * th;
    m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(_hv2.copy(b)); m.scale.set(w, w * .85, Math.max(.01, a.distanceTo(b) * 1.18)); } };
  const layOf = (T, H) => { const dx = H[0] - T[0], dz = H[1] - T[1], Ln = Math.hypot(dx, dz); return { c: [T[0] + dx / Ln * .25, T[1] + dz / Ln * .25], d: [dx / Ln, dz / Ln] }; };
  const lay = (m, t, t0, t1, hd, Ly) => { const kk = smooth(t0, t1, t), x = lerp(hd.x, Ly.c[0], kk), z = lerp(hd.z, Ly.c[1], kk), y = lerp(hd.y + .1, hC(Ly.c[0], Ly.c[1]) + .016, kk) + .16 * Math.sin(Math.PI * kk);
    _hq2.setFromUnitVectors(UPV, dirV.set(Ly.d[0], 0, Ly.d[1])); m.quaternion.set(0, 0, 0, 1).slerp(_hq2, kk); m.position.set(x, y, z); m.visible = true; };

  // ---- the places (Exodus 7)
  const xMC = [-4.25, -1.1], xAC = [-4.3, -.3];                                   // Moses and Aaron before Pharaoh
  const xMB = [-1.25, .45], xAB = [-1.2, 1.15], xPB = [-2.3, .85];                  // Moses, Aaron and Pharaoh on the bank of the Nile
  const xMGP = [[-5.55, .12], [-5.05, .1], [-4.55, .12]];                         // the three magicians in the court, facing north
  const xA = [[-4.5, -.75], [-4.98, -.5]];                                         // Aaron's snake: tail and head
  const xV = [[[-5.55, -.04], [-5.2, -.4]], [[-5.0, 0.0], [-4.78, -.45]], [[-4.55, -.02], [-4.55, -.5]]];   // the magicians' snakes
  const xLA = layOf(xA[0], xA[1]), xLV = xV.map(v => layOf(v[0], v[1]));
  const xTH = 11.9, xLAND = 12.35, xSNK = 12.85, xTM = [17.7, 18.2, 18.7], xSW = [20.6, 21.2, 21.8];
  const xSP = [-.62, WL + .02, 1.0];                                               // where the staff strikes the water
  const xBW = [[-2.1, 1.8], [-2.1, 2.15], [-2.1, 2.5]], xMBK = [[-2.7, 1.8], [-2.7, 2.15], [-2.7, 2.5]], xBT = [50.9, 51.3, 51.7];
  const xDG = [[-1.55, .7], [-1.9, 1.9], [-1.5, 2.4], [-2.0, .3], [-1.85, 2.9]], xTP = [-1.7, 1.2];
  const holyS = shaft(8, .18, .6, [1, .86, .52], .9, .3); holyS.position.set(.34, WL - .05, .25); holyS.visible = false; g.add(holyS);
  const stAa = mkStaffW(), stMg = [mkStaffW(), mkStaffW(), mkStaffW()];
  const snAa = mkSnake(5420, '#6a7a34', '#4e5a28', '#8a9a44', '#d8c050'), snV = [0, 1, 2].map(i => mkSnake(5430 + 4 * i, '#8a6a3a', '#6a4a28', '#a88a50', '#d8c050'));
  const fxG = spriteGlow(0, 0, 0, 1.0, 0xffe6a8, 0); fxG.visible = false; g.add(fxG);
  const fxR = spriteGlow(0, 0, 0, 1.0, 0xff6a4a, 0); fxR.visible = false; g.add(fxR);
  const splash = [ringMesh(1, .07, 0xffe8e0, 0), ringMesh(1, .05, 0xffc8b8, 0)]; splash.forEach(r => { r.visible = false; g.add(r); });
  const xFX = [[xSNK, 'A'], [xTM[0] + .5, 0], [xTM[1] + .5, 1], [xTM[2] + .5, 2]];
  // ---- the dead fish (7:21), the flies, the magicians' bowls (7:22), the holes and mounds of the Egyptians (7:24), the post with seven notches (7:25)
  const fishGeo = (() => { const b = new GB(rng(5822)); b.add(G.ico0, '#c4ccc4', [0, 0, 0], [.11, .032, .04], [0, 0, 0], .002); b.box('#4e5e5c', [0, .022, 0], [.12, .012, .036], [0, 0, 0], .002); b.box('#a8b0a8', [-.12, 0, 0], [.045, .012, .055], [0, 0, 0], .002); b.add(G.ico0, '#1a1a1a', [.085, .018, .022], [.012, .012, .012], [0, 0, 0], .001); b.add(G.ico0, '#1a1a1a', [.085, .018, -.022], [.012, .012, .012], [0, 0, 0], .001); return b.build(); })();
  const FSH = [[.2, .3], [-.25, .9], [.3, 1.5], [-.1, 2.1], [.35, .6], [-.3, 1.9], [.05, 1.2], [.25, 2.4], [-.2, .1], [.1, 1.75], [-.35, .45], [.3, 1.0]].map(([o, z], i) => { const m = new THREE.Mesh(fishGeo, lam); m.rotation.order = 'YXZ'; m.visible = false; g.add(m); return { m, o, z, ph: i * 1.7, ry: i * 2.4 + .5 }; });
  const FLY = new THREE.InstancedMesh(G.tet, new THREE.MeshBasicMaterial({ color: 0x1c140c, toneMapped: false }), 40); FLY.frustumCulled = false; FLY.visible = false; g.add(FLY);
  const _fo = new THREE.Object3D();
  const WATERC = new THREE.Color(0x5a7a98), BLOODC = new THREE.Color(0x7a0c0c), WEC = new THREE.Color(0x101c28), BEC = new THREE.Color(0x3a0404);
  const bowlG = new THREE.Group(), bowlD = []; { const b = new GB(rng(5840));
    for (const [x, z] of xBW) { const y = hC(x, z); b.add(G.cyl6, '#b8825a', [x, y, z], [.11, .12, .11], [0, 0, 0], .004); b.add(G.cyl6, '#9a6a44', [x, y + .12, z], [.125, .014, .125], [0, 0, 0], .003);
      const d = new THREE.Mesh(new THREE.CylinderGeometry(.1, .1, .006, 14), new THREE.MeshLambertMaterial({ color: 0x5a7a98, emissive: 0x101c28 })); d.position.set(x, y + .137, z); bowlG.add(d); bowlD.push(d); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; bowlG.add(m); bowlG.visible = false; g.add(bowlG); }
  const digM = (() => { const b = new GB(rng(5850)); for (const [x, z] of xDG) { const y = hC(x + .15, z);
      b.box('#2a1a10', [x + .12, y + .004, z], [.15, .006, .13], [0, 0, 0], .002);
      for (const [dx, dz, sz] of [[.26, -.05, .07], [.3, .06, .06], [.22, .1, .05], [.24, -.12, .045]]) b.add(G.ico0, '#6a4a2a', [x + dx, hC(x + dx, z + dz) + sz * .35, z + dz], [sz * 1.3, sz * .8, sz], [0, dx * 9, 0], .01); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const tallyG = new THREE.Group(), tallyN = []; { const y = hC(xTP[0], xTP[1]), b = new GB(rng(5860));
    b.box('#7a5a34', [xTP[0], y + .27, xTP[1]], [.06, .55, .06], [0, 0, 0], .004); b.box('#6a4a2a', [xTP[0], y + .56, xTP[1]], [.08, .03, .08], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; tallyG.add(m);
    const nb = new GB(rng(5861)); nb.box('#efe0b8', [0, 0, 0], [.014, .03, .05], [0, 0, 0], .001); const ng = nb.build();
    for (let k = 0; k < 7; k++) { const n = new THREE.Mesh(ng, lam); n.position.set(xTP[0] + .034, y + .08 + .066 * k, xTP[1]); n.visible = false; tallyG.add(n); tallyN.push(n); }
    tallyG.visible = false; g.add(tallyG); }
  const swd = (i, t) => smooth(xSW[i] + .3, xSW[i] + .8, t);
  const exoProps = t => {
    // the shaft of light over the Nile marks the LORD's word (7:1-5); God is not drawn
    { const hs = .6 * (ON(t, -.1, 0.0, 1.9, 2.2) + ON(t, 3.9, 4.3, 6.4, 6.9)) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01; }
    stAa.visible = false; snAa.grp.visible = false; stMg.forEach(m => { m.visible = false; }); snV.forEach(S => { S.grp.visible = false; });
    // ---- Aaron's staff in the court: in his hand, thrown down (7:10), lying, then a snake
    if (t >= 6.7 && t < 29.0) { const hd = handW(AA, 1);
      if (t < xTH) held(stAa, hd, [.12, 1, 0]); else if (t < xSNK) lay(stAa, t, xTH, xLAND, hd, xLA);
      if (t >= xSNK - .05) { const rise = smooth(13.35, 14.25, t), amp = .045 * smooth(xSNK, xSNK + .7, t) * (1 - .3 * rise), thk = 1.3 + .14 * (swd(0, t) + swd(1, t) + swd(2, t));
        snAa.grp.visible = true; setSnake(snAa, snakePts(t, xA[0], xA[1], amp, rise, 0), thk); } }
    // ---- the magicians' staffs and snakes (7:11-12); Aaron's snake swallows them
    if (t >= 15.3 && t < 22.95) for (let i = 0; i < 3; i++) { const r = xTM[i], hh = handW(MGs[i], 1), sm = stMg[i], S = snV[i], V = xV[i], ts = r + .5, sw = xSW[i];
      if (t < r) held(sm, hh, [.1, 1, 0]); else if (t < ts) lay(sm, t, r, r + .45, hh, xLV[i]);
      if (t >= ts - .05 && t < sw + .78) { const k1 = smooth(sw, sw + .35, t), k2 = smooth(sw + .35, sw + .8, t), AH = xA[1];
        const Hh = [lerp(V[1][0], AH[0], k1), lerp(V[1][1], AH[1], k1)], Tt = [lerp(V[0][0], AH[0], k2), lerp(V[0][1], AH[1], k2)];
        S.grp.visible = true; setSnake(S, snakePts(t, Tt, Hh, .04 * smooth(ts, ts + .5, t) * (1 - k2), smooth(ts + .4, ts + 1.2, t), i * 2.1 + 1), 1); } }
    // ---- Aaron on the bank: the staff in his hand, lifted (7:17, 7:19), the strike (7:20)
    state.tip = null;
    if (t >= 29.0 && t < 52.6) { const hd = handW(AA, 1), kr = smooth(41.3, 42.5, t), ks = smooth(43.0, 43.35, t), kb = smooth(44.5, 45.5, t), kk = ks * (1 - kb);
      const wx = xSP[0] - hd.x, wy = xSP[1] - hd.y, wz = xSP[2] - hd.z, wl = Math.hypot(wx, wy, wz) || 1;
      const dx = lerp(.12 + .35 * kr, wx / wl, kk), dy = lerp(1, wy / wl, kk), dz = lerp(0, wz / wl, kk), dl = Math.hypot(dx, dy, dz);
      held(stAa, hd, [dx, dy, dz]); const sy = lerp(1, (clamp(wl, .37, .62) - .12) / .25, kk); stAa.scale.y = sy; const rch = .12 + .25 * sy;
      state.tip = [hd.x + dx / dl * rch, hd.y + dy / dl * rch, hd.z + dz / dl * rch, wl]; }
    else stAa.scale.y = 1;
    if (typeof window !== 'undefined') window.__tip = state.tip;
    // ---- the flash where a snake is made, the flash and rings where the water is struck
    { let kk = 0, ev = null; for (const e of xFX) { const v = Math.exp(-(((t - e[0]) / .14) ** 2)); if (v > kk) { kk = v; ev = e[1]; } }
      if (kk > .02) { const Lq = ev === 'A' ? xLA : xLV[ev]; fxG.position.set(Lq.c[0], hC(Lq.c[0], Lq.c[1]) + .09, Lq.c[1]); fxG.material.opacity = .85 * kk; fxG.scale.set(.55, .55, 1); fxG.visible = true; } else fxG.visible = false;
      const vs = Math.exp(-(((t - BST) / .22) ** 2)); fxR.visible = vs > .02; if (fxR.visible) { fxR.position.set(xSP[0], WL + .06, xSP[2]); fxR.material.opacity = .8 * vs; fxR.scale.set(.8, .8, 1); }
      splash.forEach((r, i) => { const kq = smooth(BST + .1 * i, BST + 1.3 + .3 * i, t); r.visible = t >= BST + .1 * i && kq < .999; if (r.visible) { r.position.set(xSP[0], WL + .014, xSP[2]); r.scale.setScalar(.06 + .55 * kq); r.material.opacity = .75 * (1 - kq); } }); }
    // ---- the dead fish float up as the red passes (7:21), the flies gather
    FSH.forEach(o => { const z = o.z, x = RV(z) + o.o, k = smooth(45.6 + .08 * z, 46.4 + .08 * z, t) * bloodCover(z, t); o.m.visible = k > .02 && t < 60.8; if (o.m.visible) {
      o.m.position.set(x, WL + .016 + .005 * Math.sin(t * 1.6 + o.ph), z); o.m.rotation.set(Math.PI + .12 * Math.sin(t * 1.3 + o.ph), o.ry, .1 * Math.cos(t * 1.1 + o.ph)); o.m.scale.setScalar(Math.max(.01, k) * 1.6); } });
    { const fk = ON(t, 46.8, 47.6, 59.0, 60.2); FLY.visible = fk > .02; if (FLY.visible) for (let i = 0; i < 40; i++) { const o = FSH[i % FSH.length], z = o.z + .25 * Math.cos(t * (1.2 + i % 3 * .4) + i), x = RV(o.z) + o.o + .25 * Math.sin(t * (1.5 + i % 4 * .3) + i * 1.7), y = WL + .1 + .09 * (1 + Math.sin(t * 3.7 + i * 1.3));
      _fo.position.set(x, y, z); _fo.scale.setScalar(.012 * fk); _fo.rotation.set(t * 3 + i, t * 2, 0); _fo.updateMatrix(); FLY.setMatrixAt(i, _fo.matrix); } FLY.instanceMatrix.needsUpdate = true; }
    // ---- the magicians' bowls turn red one after another (7:22)
    bowlG.visible = t >= 49.5 && t < 52.7; if (bowlG.visible) bowlD.forEach((d, i) => { const k = smooth(xBT[i], xBT[i] + .5, t); d.material.color.copy(WATERC).lerp(BLOODC, k); d.material.emissive.copy(WEC).lerp(BEC, k); });
    // ---- the Egyptians dig (7:24); seven notches in the post (7:25)
    digM.visible = t >= 55.3 && t < 60.7; tallyG.visible = t >= 57.5 && t < 60.7; tallyN.forEach((n, k) => { n.visible = t >= 57.75 + .22 * k; });
  };
  // ---- Aaron (7:1, 7:7): Moses' brother, the Aaron of Exodus 4 to 6, eighty-three
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);
  // ---- the three magicians of Egypt (7:11): dark blue and maroon robes with gold sashes; Scripture gives no look
  const MGs = [[5801, '#2a3a6a', '#7a2a3a', '#b98a62'], [5802, '#5a2a3a', '#2a3a6a', '#a8714a'], [5803, '#2a4a5a', '#5a2a3a', '#c58c60']].map(([sd, top, mantle, skin]) => person(rng(sd), { pants: '#e0d6bc', top, skin, hair: '#1a1410', cloth: '#d8ccb0', mantle, sash: '#c8a848', seed: sd }, .5));
  g.add(...MGs.map(o => o.group));
  // ---- the Egyptians who dig (7:24)
  const DG = [[5810, '#efe6d0', '#a8714a'], [5811, '#e8dcc0', '#b98a62'], [5812, '#d8c9a8', '#9a6a44'], [5813, '#efe6d0', '#c58c60'], [5814, '#e0d4b8', '#a8714a']].map(([sd, top, skin]) => person(rng(sd), { pants: '#efe6d0', top, skin, hair: '#1a1410', sash: '#8a6a3a', seed: sd }, .43));
  g.add(...DG.map(o => o.group));

  // ================================ the acts
  // ---- Pharaoh (7:3-4, 7:13, 7:15, 7:22-23): on his throne in the court, on the bank of the Nile, and going into his house; the guards with him
  still(pha, TH, 1.9, 29.0, { face: () => HE, ex: t => mixA({ lx: -.03 }, aO(.4 * ON(t, 24.0, 24.4, 25.6, 26.2))) });
  act(pha, route(29.0, [-3.55, .85]).go(.55, xPB).wait(52.6).keys, { sp: 7, show: W_(29.0, 52.6), face: (tt, p) => p.mv ? null : HE, ex: tt => mixA({ lx: -.02 }) });
  act(pha, route(52.6, [-5.4, -1.0]).go(.5, [-6.4, -1.0]).wait(56).keys, { sp: 7, show: W_(52.6, 54.75), face: (tt, p) => p.mv ? null : HW, ex: tt => mixA({ lx: -.02 }) });
  still(gu1, [-6.0, -1.55], 1.9, 29.0, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 1.9, 29.0, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  still(gu1, [-6.0, -1.55], 52.6, 55.5, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 52.6, 55.5, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  act(gu1, route(29.0, [-4.1, .35]).go(.55, [-3.05, .35]).wait(52.6).keys, { sp: 7, show: W_(29.0, 52.6), face: (tt, p) => p.mv ? null : HE, ex: () => mixA({ lx: -.02 }) });
  act(gu2, route(29.0, [-4.1, 1.35]).go(.55, [-3.05, 1.35]).wait(52.6).keys, { sp: 7, show: W_(29.0, 52.6), face: (tt, p) => p.mv ? null : HE, ex: () => mixA({ lx: -.02 }) });
  // ---- Moses and Aaron before Pharaoh (7:8-13)
  act(MO, route(6.6, [-2.65, -1.15]).go(.75, [-3.75, -1.15]).go(.75, xMC).wait(29.0).keys, { sp: 7, show: W_(6.6, 29.0), face: (tt, p) => p.mv ? null : HW,
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 9.0, 9.6, 10.6, 11.1)), aP(.6 * ON(tt, 11.3, 11.7, 12.5, 13.0)), aF(.25 * ON(tt, 24.0, 24.6, 28.0, 28.8))) });
  act(AA, route(6.7, [-2.55, -.75]).go(.75, [-3.75, -.7]).go(.75, xAC).wait(29.0).keys, { sp: 7, show: W_(6.7, 29.0), face: (tt, p) => p.mv ? null : HW,
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 * smooth(9.0, 9.6, tt) * (1 - smooth(xTH, xTH + .6, tt)) }, aOne(1.25 * ON(tt, 11.3, 11.7, 11.95, 12.6)), aF(.3 * ON(tt, 24.0, 24.6, 28.0, 28.8))) });
  // ---- the magicians in the court (7:11): they hold their staffs, throw them down, and watch
  MGs.forEach((f, i) => { const r = xTM[i];
    still(f, xMGP[i], 15.3, 22.95, { face: () => HN, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2 + i) }, { a1x: -.3 * smooth(15.3, 15.8, tt) * (1 - smooth(r, r + .5, tt)) }, aOne(1.25 * ON(tt, r - .45, r - .1, r + .1, r + .6)), aO(.5 * ON(tt, 21.6, 22.0, 22.8, 23.0))) }); });
  // ---- on the bank of the Nile (7:15-20): Moses speaks, Aaron turns to the river and lifts the staff
  still(MO, xMB, 29.0, 52.6, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.35 * ON(tt, 31.8, 32.2, 32.9, 33.3)), aO(.6 * ON(tt, 33.0, 33.4, 34.5, 35.2)), aO(.5 * ON(tt, 36.2, 36.6, 37.6, 38.0)), aP(.7 * ON(tt, 38.4, 38.8, 39.6, 40.2)), aF(.3 * ON(tt, 42.0, 42.6, 51.0, 52.4))) });
  still(AA, xAB, 29.0, 52.6, { face: tt => aLerp(HW, HE, smooth(37.6, 38.3, tt)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 - 1.7 * smooth(41.3, 42.5, tt) + .8 * smooth(43.0, 43.35, tt) + .9 * smooth(44.5, 45.5, tt) }, { a1z: .1 }) });
  // ---- the magicians on the bank do the same (7:22): they lift their hands over their bowls
  MGs.forEach((f, i) => still(f, xMBK[i], 49.5, 52.6, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3 + i) }, aE(.8 * ON(tt, xBT[i] - .6, xBT[i] - .2, xBT[i] + .9, xBT[i] + 1.3))) }));
  // ---- the Egyptians dig along the Nile (7:24)
  DG.forEach((f, j) => still(f, xDG[j], 55.3, 60.7, { face: () => HE, ex: tt => mixA({ lx: .5 + .06 * Math.sin(tt * 5 + j * 1.9) }, aD(.45 + .4 * Math.sin(tt * 5.5 + j * 2.3))) }));

"""
a0 = s.index("  // ---- the three altars of the fathers (6:3)"); b0 = s.index("  [ben, joL, ...br, sv, pha, ")
s = s[:a0] + NEW + s[b0:]

# ---- update(): the props and the lights follow the Exodus 7 timeline
s = rep(s, "    // ---- Exodus 6\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 7\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    yardM.m.visible = t >= 17.0 && t < 22.4;\n", "    yardM.m.visible = false;\n")
s = rep(s, "const so = .7 * ((1 - smooth(12.0, 17.0, t)) + smooth(47.0, 50.0, t)) * (1 - PHW(t));", "const so = 2.2 * nightF(t);")
s = rep(s, "{ const dk = ON(t, 18.4, 19.4, 21.8, 22.4); dust.update(t, dk * .5, [6.2, .35, 2.8]); dustR.update(t, dk * .45, [6.0, .3, 2.6]); }", "{ const dk = ON(t, 55.6, 56.4, 59.4, 60.4); dust.update(t, 0, [0, 0, 0]); dustR.update(t, dk * .4, [-1.7, .25, 1.5]); }")

# ---- the light and the sky over the story (0-60.6), one preset per run
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world57.js', 'w').write(s)
print('world57.js', len(s))
