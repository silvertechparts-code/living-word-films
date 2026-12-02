#!/usr/bin/env python3
# Derives g11/src/world59.js from world58.js (the same floating country: Pharaoh's court in the west, the fields, the Nile, Goshen in the south-west, the sky),
# replacing the Exodus 8 acts with the Exodus 9 acts (NRSV-CE 9): the livestock of Egypt dead and Israel's alive, the soot from the kiln and the boils, Pharaoh's hardened heart, the hail warning,
# the servants who brought their animals in and the people who did not, Moses' staff, the thunder, hail and lightning, Goshen spared, Pharaoh's confession and request, Moses' hands, the hail stopping, Pharaoh sinning again.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world58.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 59: Exodus 9 (NRSV-CE; the same events are 9:1-35 in the NABRE). The LORD struck the livestock of Egypt with a deadly pestilence, and none of Israel's livestock died (9:3-7); Pharaoh's heart was hardened (9:7).",
 "// Moses took soot from the kiln and threw it toward heaven in the sight of Pharaoh, and it became fine dust over the land, with festering boils on people and animals (9:8-10); the LORD hardened Pharaoh's heart (9:12).",
 "// The LORD warned: tomorrow a hail such as has never been in Egypt (9:18); gather your livestock under shelter (9:19). Those of Pharaoh's servants who feared the word of the LORD hurried their slaves and livestock into the houses; those who did not take it to heart left them in the open (9:20-21).",
 "// Moses stretched out his staff toward heaven, and the LORD sent thunder and hail, fire flashing (9:23); the hail struck down everything in the open, people and animals (9:25); but in Goshen, where the Israelites were, there was no hail (9:26). Pharaoh sent for Moses and Aaron: 'This time I have sinned; the LORD is in the right, and I and my people are in the wrong' (9:27); 'pray, and I will let you go' (9:28); Moses: 'you do not yet fear the LORD God' (9:30); he spread out his hands and the hail stopped (9:33); Pharaoh sinned again and hardened his heart (9:34-35).",
 "// Cinematic interpretation (Scripture gives none of these): the shaft of light at the first shot (God is not drawn), where the kiln, the fields, the barn and the court stand, the look of the boils and the soot, which animals are brought in and which are not, how the storm and the lightning look, and how Pharaoh turns away."]
s = '\n'.join(hdr + L[5:])
s = rep(s, "import { pk, makeMotes, roundTreeGeo, oliveGeo, makeSheep, makeQuad, makeCamel, makeDonkey, walkLegs } from './props.js';", "import { pk, makeMotes, roundTreeGeo, oliveGeo, makeSheep, makeOx, makeQuad, makeCamel, makeDonkey, walkLegs } from './props.js';")

# ---- the light of the sea and the sky, one preset per run; the storm has its own flashes
RUNS = [(0.0, 4.0, 'MORN0'), (4.0, 7.5, 'GOLD'), (7.5, 10.2, 'PHAR'), (10.2, 13.4, 'HAZE'), (13.4, 18.9, 'PHAR'), (21.0, 24.2, 'COLD'), (24.2, 30.5, 'PRE'), (30.5, 38.4, 'STORM'), (38.4, 40.0, 'GOLDS'), (40.0, 55.4, 'STORM'), (56.5, 57.1, 'GOLD'), (57.1, 60.6, 'COLD')]
LP = {'MORN0': 'MORN'}
CL = {'MORN0': '#e8b8a8', 'MORN': '#f0d0a8', 'PHAR': '#e8c8a8', 'HAZE': '#d8c0a0', 'GOLD': '#f4d8a8', 'COLD': '#c8c0b8', 'PRE': '#b8aeb0', 'STORM': '#6a7088', 'GOLDS': '#8a8a98'}
CE = {'MORN0': '#6a4a58', 'MORN': '#6a5848', 'PHAR': '#6a5848', 'HAZE': '#6a5c4a', 'GOLD': '#6a5a48', 'COLD': '#5e5058', 'PRE': '#4a4a58', 'STORM': '#2a2e40', 'GOLDS': '#3a3a48'}
BGG = {'MORN0': ['#4a5a9c', '#f4b890'], 'MORN': ['#6a8cc8', '#f8d098'], 'PHAR': ['#5a86c4', '#f0c898'], 'HAZE': ['#7a88a8', '#d0b8a0'], 'GOLD': ['#6a90cc', '#fadca0'], 'COLD': ['#6a8ac0', '#e8c8a8'],
       'PRE': ['#6a7898', '#c8b8a8'], 'STORM': ['#34406a', '#7a86a0'], 'GOLDS': ['#3e486a', '#e8c890'], 'FLASH': ['#c0cce8', '#e0e4f4']}
FLS = [32.9, 33.7, 34.7, 36.0, 37.0, 41.2, 43.9, 47.5, 50.8]
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    lp = LP.get(p, p)
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, lp))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for tf in FLS:
    for tt, nm in ((round(tf - .06, 2), 'STORM'), (tf, 'FLASH'), (round(tf + .16, 2), 'STORM')):
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, nm))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[nm][0], BGG[nm][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

# ---- no blood in this episode (BST stays at 99999 from Ep58)
s = rep(s, "  // ---- Exodus 8 (8:1-32)", "  // ---- Exodus 9 (9:1-35)")
s = rep(s, "const inCt = t => t >= 2.9 && t < 60.7;", "const inCt = t => t >= 10.0 && t < 60.7;")

NEW = r"""  // ---- the places (Exodus 9)
  const KL = [-2.35, -1.5], MK = [-2.95, -1.0], AK = [-3.45, -.95];                // the kiln and where Moses and Aaron stand beside it (9:8)
  const xMC = [-4.25, -1.1], xAC = [-4.3, -.3];                                   // Moses and Aaron before Pharaoh
  const BN = [-1.7, 2.7];                                                         // the barn: its door is on the north face (9:20)
  const GOSH = [[0, -4.8, 3.4, -.3], [1, -3.1, 3.2, -.5], [11, -5.5, 4.3, .1], [4, -1.9, 4.4, -.3], [12, -3.5, 4.8, 0], [6, -4.3, 2.9, .3]];   // Israel in Goshen (9:26)
  const holyS = shaft(8, .18, .6, [1, .86, .52], .9, .3); holyS.position.set(-2.3, hC(-2.3, .5) - .03, .5); holyS.visible = false; g.add(holyS);
  const stMo = mkStaffW();
  const _fo = new THREE.Object3D(); _fo.rotation.order = 'YXZ';
  // ---- the people of the court, with boils (9:9-10), the servants who bring their animals in (9:20) and the farmer who does not (9:21)
  const EGT = ['#efe6d0', '#e8dcc0', '#d8c9a8', '#f2ead6', '#e0d4b8', '#d8ccb0'], EGS = ['#a8714a', '#b98a62', '#9a6a44', '#c58c60', '#a8714a', '#b98a62'];
  const TP = EGT.map((top, j) => person(rng(5810 + j), { pants: '#efe6d0', top, skin: EGS[j], hair: '#1a1410', long: j === 2 || j === 5, sash: '#8a6a3a', seed: 5810 + j }, j === 2 || j === 5 ? .42 : .45));
  g.add(...TP.map(o => o.group));
  const SV3 = [[5820, '#e8dcc0', '#a8714a'], [5821, '#d8c9a8', '#b98a62'], [5822, '#efe6d0', '#9a6a44']].map(([sd, top, skin]) => person(rng(sd), { pants: '#e0d4b8', top, skin, hair: '#1a1410', sash: '#6a4a2a', seed: sd }, .45));
  g.add(...SV3.map(o => o.group));
  const FM = person(rng(5830), { pants: '#d8ccb0', top: '#a8884a', skin: '#a8714a', hair: '#1a1410', beard: '#1a1410', cloth: '#d8c9a8', sash: '#4a3a24', seed: 5830 }, .46);
  g.add(FM.group);
  const sores = [];
  TP.forEach((f, j) => { const mk = (arm, sd) => { const b = new GB(rng(5950 + sd)); for (const [x, y, z, k] of [[.05, -.12, .02, 1], [-.05, -.26, .01, .9], [.02, -.2, -.05, .95], [.0, -.35, .05, .8]]) { b.add(G.ico0, '#a8402e', [x, y, z], [.05 * k, .05 * k, .05 * k], [0, 0, 0], .004); b.add(G.ico0, '#d8805a', [x + .012, y + .012, z + .012], [.02 * k, .02 * k, .02 * k], [0, 0, 0], .002); }
      const m = new THREE.Mesh(b.build(), lam); m.visible = false; f.arms[arm].add(m); sores.push(m); }; mk(0, j * 2); mk(1, j * 2 + 1); });
  // ---- the kiln (9:8): a clay oven with a dome and a dark opening facing west, a glow and a thread of smoke
  const kilnG = new THREE.Group(); { const b = new GB(rng(5961)), x = KL[0], z = KL[1], y = hC(x, z);
    b.add(G.cyl6, '#a8704a', [x, y + .0, z], [.2, .3, .2], [0, 0, 0], .008); b.add(G.ico0, '#b07a52', [x, y + .31, z], [.17, .1, .17], [0, 0, 0], .01);
    b.box('#5a3a24', [x, y + .015, z], [.5, .03, .5], [0, 0, 0], .006); b.box('#1a0e08', [x - .16, y + .11, z], [.04, .14, .12], [0, 0, 0], .002); b.box('#6a4a2c', [x - .165, y + .2, z], [.045, .02, .17], [0, 0, 0], .002);
    b.box('#2a1c12', [x - .34, y + .02, z + .1], [.2, .02, .2], [0, .3, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; kilnG.add(m); g.add(kilnG); }
  const kilnGl = spriteGlow(KL[0] - .18, hC(KL[0], KL[1]) + .12, KL[1], .38, 0xff8a38, .0); g.add(kilnGl);
  const kilnSm = makeMotes({ n: 26, area: [.14, .8, .14], size: .05, v: .16, seed: 63, color: 0x6a6258 }); g.add(kilnSm.mesh);
  // ---- the barn (9:20): stone walls, a wooden gabled roof, a dark door on the north face
  const barnG = new THREE.Group(); { const b = new GB(rng(5962)), x = BN[0], z = BN[1], y = hC(x, z);
    b.box('#a89878', [x, y + .03, z], [.96, .06, .68], [0, 0, 0], .006); b.box('#b8a888', [x, y + .2, z], [.9, .28, .62], [0, 0, 0], .01);
    for (let k = 0; k < 3; k++) b.box(k % 2 ? '#c4b494' : '#a89878', [x, y + .1 + k * .09, z - .312], [.9, .012, .012], [0, 0, 0], .002);
    b.box('#1a120c', [x, y + .14, z - .316], [.22, .24, .02], [0, 0, 0], .002);
    b.box('#6a4a2a', [x - .125, y + .14, z - .322], [.028, .26, .02], [0, 0, 0], .002); b.box('#6a4a2a', [x + .125, y + .14, z - .322], [.028, .26, .02], [0, 0, 0], .002); b.box('#6a4a2a', [x, y + .275, z - .322], [.28, .028, .02], [0, 0, 0], .002);
    b.box('#8a5a38', [x, y + .42, z - .16], [1.0, .03, .4], [-.48, 0, 0], .006); b.box('#8a5a38', [x, y + .42, z + .16], [1.0, .03, .4], [.48, 0, 0], .006); b.box('#6a4a2a', [x, y + .505, z], [1.02, .035, .035], [0, 0, 0], .003);
    for (const sx of [-.435, .435]) { b.box('#b8a888', [sx + x, y + .365, z], [.03, .055, .52], [0, 0, 0], .003); b.box('#b8a888', [sx + x, y + .42, z], [.03, .055, .36], [0, 0, 0], .003); b.box('#b8a888', [sx + x, y + .475, z], [.03, .055, .18], [0, 0, 0], .003); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; barnG.add(m); g.add(barnG); }
  // ---- the soot (9:8-9): flung from the hand and drifting over the land as fine dust
  const NSO = 200, SOOT = new THREE.InstancedMesh(G.tet, new THREE.MeshBasicMaterial({ color: 0x2a1c10, toneMapped: false }), NSO), SOS = []; SOOT.frustumCulled = false; SOOT.visible = false; g.add(SOOT);
  { const R = rng(5940); for (let j = 0; j < NSO; j++) { if (j < 140) { const a = R() * TAU, sp = .25 + .9 * R(); SOS.push({ burst: true, t0: 9.02 + .24 * R(), vx: Math.cos(a) * sp * .5 - .3 * R(), vz: Math.sin(a) * sp * .5, vy: .8 + 1.5 * R(), k: 1.4 + 1.2 * R(), s: .016 + .014 * R(), ph: R() * 6.28 }); }
      else SOS.push({ burst: false, t0: 9.9 + 1.8 * R(), x: -6.0 + 2.8 * R(), z: -2.5 + 2.9 * R(), h: .08 + .7 * R(), w: (R() < .5 ? -1 : 1) * (.8 + 1.4 * R()), ph: R() * 6.28, s: .016 + .014 * R() }); } }
  const sootAt = t => { const on = t >= 9.0 && t < 14.3; SOOT.visible = on; if (!on) return; const P0 = [MK[0] + .05, hC(MK[0], MK[1]) + .62, MK[1] + .05];
    for (let j = 0; j < NSO; j++) { const o = SOS[j], u = t - o.t0; let x, y, z, sc;
      if (o.burst) { const d = u > 0 ? (1 - Math.exp(-o.k * u)) / o.k : 0; x = P0[0] + o.vx * d - .16 * Math.max(0, u); y = P0[1] + o.vy * d - .05 * Math.max(0, u) ** 2; z = P0[2] + o.vz * d; sc = o.s * smooth(0, .1, u) * (1 - smooth(11.0, 13.6, t)); }
      else { x = o.x + .25 * Math.sin(t * o.w * .6 + o.ph) - .08 * (t - 10); y = hC(o.x, o.z) + o.h + .05 * Math.sin(t * 1.7 + o.ph) - .03 * Math.max(0, t - 10); z = o.z + .2 * Math.cos(t * o.w * .5 + o.ph); sc = o.s * smooth(o.t0, o.t0 + .8, t) * (1 - smooth(12.8, 14.1, t)); }
      _fo.position.set(x, y, z); _fo.rotation.set(t * 4 + j, t * 3, 0); _fo.scale.setScalar(sc + .0001); _fo.updateMatrix(); SOOT.setMatrixAt(j, _fo.matrix); }
    SOOT.instanceMatrix.needsUpdate = true; };
  // ---- the hail (9:23-25, 9:33): stones fall slanting from a dark sky and bounce; none fall on Goshen (z > 2.5)
  const NHL = 520, HH = 4.2, HAIL = new THREE.InstancedMesh(G.ico0, new THREE.MeshBasicMaterial({ color: 0xe6eeff, toneMapped: false }), NHL), HS = []; HAIL.frustumCulled = false; HAIL.visible = false; g.add(HAIL);
  { const R = rng(5970); for (let j = 0; j < NHL; j++) { const B = j >= 320; HS.push({ B, x: B ? -7.0 + 3.6 * R() : -3.4 + 4.4 * R(), z: B ? -2.8 + 3.6 * R() : -3.0 + 5.5 * R(), v: 8 + 3 * R(), o: R() * 4.5, px: 6 + 4 * R(), rk: B ? (j - 320) / 200 : j / 320 }); } }
  const hailAt = t => { const ramp = smooth(32.3, 33.5, t) * (1 - smooth(55.3, 56.6, t)), on = ramp > .003; HAIL.visible = on; if (!on) return; const cp = CAMREF ? CAMREF.position : null;
    for (let j = 0; j < NHL; j++) { const o = HS[j], dens = o.B ? ramp * (1 - .72 * smooth(38.4, 39.6, t)) : ramp, act = o.rk < dens, per = HH / o.v + .3, u = (((t + o.o) % per) + per) % per, fall = u * o.v;
      let y; if (fall < HH) y = HH - fall; else { const bb = (u - HH / o.v) / .3; y = .16 * 4 * bb * (1 - bb); }
      const sl = .35 * (HH - y) / HH, x = o.x - sl, yy = hC(x, o.z) + Math.max(.012, y); let sc = .0001;
      if (act) { const dc = cp ? Math.hypot(x - cp.x, yy - cp.y, o.z - cp.z) : 6; sc = Math.max(.0001, Math.min(.05, Math.max(.007, o.px * .425 * dc / 1920)) * smooth(1.3, 2.8, dc)); }   // a stone keeps about the same size on screen, and fades out as it passes the lens
      _fo.position.set(x, yy, o.z); _fo.rotation.set(0, 0, .08); _fo.scale.set(sc, sc * (fall < HH ? 2.6 : 1.1), sc); _fo.updateMatrix(); HAIL.setMatrixAt(j, _fo.matrix); }
    HAIL.instanceMatrix.needsUpdate = true; };
  // ---- the lightning (9:23-24): jagged bolts from the dark sky over the northern fields at the flash times
  const FLS = [32.9, 33.7, 34.7, 36.0, 37.0, 41.2, 43.9, 47.5, 50.8], BOLT = [[-1.4, -2.6], [-3.9, -3.0], [-5.6, -2.8], [-.3, -2.2], [-2.6, -2.9], [-6.0, -2.4], [-3.0, -2.6], [-1.0, -2.9], [-4.6, -2.7]];
  const boltM = new THREE.MeshBasicMaterial({ color: 0xeaf0ff, toneMapped: false }), boxU = new THREE.BoxGeometry(1, 1, 1);
  const bolts = FLS.map((tf, k) => { const grp = new THREE.Group(), R = rng(5980 + k); let P = [], x0 = BOLT[k][0], z0 = BOLT[k][1]; const gx = x0 + (R() - .5) * .8, gz = z0 + (R() - .5) * .5, gy = hC(gx, gz) + .02, N = 9;
    for (let i = 0; i <= N; i++) { const u = i / N, jit = (i > 0 && i < N) ? .42 * (1 - .5 * u) : 0; P.push(new THREE.Vector3(lerp(x0, gx, u) + (R() - .5) * jit, lerp(4.6, gy, u), lerp(z0, gz, u) + (R() - .5) * jit * .6)); }
    for (let i = 0; i < N; i++) { const a = P[i], b = P[i + 1], m = new THREE.Mesh(boxU, boltM); m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(b); const w = .03 * (1 - .4 * i / N); m.scale.set(w, w, a.distanceTo(b) * 1.08); grp.add(m); }
    { const a = P[4], b = new THREE.Vector3(a.x + (R() - .5) * 1.0, a.y - 1.2, a.z + (R() - .5) * .5), m = new THREE.Mesh(boxU, boltM); m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(b); m.scale.set(.018, .018, a.distanceTo(b)); grp.add(m); }
    const gl = spriteGlow(gx, gy + .12, gz, .9, 0xcfe0ff, .9); grp.add(gl); grp.visible = false; g.add(grp); return { grp, tf }; });
  // ---- the livestock: a standing animal, or one lying on its side; every one is a function of time
  const addAn = (s, keys, o = {}) => { g.add(s.group); SHP.push({ s, keys, i: SHP.length, sc: o.sc ?? .6, ap: 0, show: o.show || (() => true), lie: o.lie || null, hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1 }); return SHP[SHP.length - 1]; };
  const mkAn = (k, sd) => k === 'ox' ? makeOx(rng(sd)) : k === 'go' ? mkGoat(sd) : makeSheep(rng(sd));
  // the herd that lies dead in the fields (9:3-6)
  [[-2.9, .3, 'ox', 1.1, 1], [-2.3, .9, 'ox', -.4, -1], [-1.8, .2, 'ox', 2.0, 1], [-2.6, 1.35, 'ox', .6, -1], [-3.05, -.3, 'sh', .3, 1], [-2.2, -.35, 'sh', 1.9, -1], [-1.7, 1.0, 'sh', -.9, 1], [-2.5, .6, 'sh', 2.6, -1], [-1.9, 1.55, 'sh', .1, 1], [-3.1, 1.0, 'sh', 1.5, -1]]
    .forEach(([x, z, k, h, sg], i) => addAn(mkAn(k, 5700 + i), [[0, x, z, 'L']], { sc: k === 'ox' ? .55 : .6, show: t => t < 7.6, lie: () => 1, hd: h, sg, hw: k === 'ox' ? .15 : .1 }));
  // the flock of Israel in Goshen, alive (9:6-7, 9:26)
  [[-4.1, 3.6, 'sh'], [-3.6, 4.2, 'sh'], [-2.9, 3.5, 'sh'], [-2.4, 4.0, 'sh'], [-4.4, 4.4, 'sh'], [-3.1, 5.1, 'sh'], [-1.7, 3.3, 'sh'], [-3.8, 3.0, 'go'], [-3.4, 5.5, 'go'], [-2.0, 4.7, 'ox'], [-4.8, 5.0, 'ox']]
    .forEach(([x, z, k], i) => addAn(mkAn(k, 5800 + i), [[0, x, z, 'L']], { sc: k === 'ox' ? .55 : .6, show: t => t < 7.6 || (t >= 38.3 && t < 40.1), hd: (i * 1.7) % 6.28 }));
  // the animals the servants hurry into the barn (9:20)
  const SVX = [[-2.0, .5, 'ox'], [-1.6, 1.1, 'ox'], [-2.3, 1.5, 'ox'], [-1.8, .2, 'sh'], [-2.5, .8, 'sh'], [-1.5, 1.6, 'sh']];
  SVX.forEach(([x, z, k], i) => { const r = route(24.5 + .3 * i, [x, z]).go(.85, [BN[0] + (i % 3 - 1) * .08, 2.0]).go(.85, [BN[0] + (i % 3 - 1) * .08, 2.7]); addAn(mkAn(k, 5710 + i), r.keys, { sc: k === 'ox' ? .55 : .6, show: t => t >= 19.0 && t < 29.4 }); });
  // the animals left in the open (9:21): they graze until the hail comes, then fall
  const OPX = [[-2.9, .1, 'ox'], [-3.1, .7, 'ox'], [-3.2, -.5, 'sh'], [-2.7, -.45, 'sh'], [-2.45, .35, 'sh'], [-3.25, .3, 'sh']];
  OPX.forEach(([x, z, k], i) => addAn(mkAn(k, 5720 + i), [[0, x, z, 'L']], { sc: k === 'ox' ? .55 : .6, show: t => t >= 19.0 && t < 38.5, hd: .6 + i * 1.3, sg: i % 2 ? 1 : -1, hw: k === 'ox' ? .15 : .1, lie: t => smooth(35.95 + .13 * i, 36.5 + .13 * i, t) }));
  // ---- Moses' staff (9:23): held upright, then raised toward heaven
  const exoProps = t => {
    { const hs = .6 * ON(t, -.1, 0.0, 3.2, 3.9) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01; }
    stMo.visible = false;
    if (MO.group.visible && t >= 30.4 && t < 38.0) { const hd = handW(MO, 1); held(stMo, hd, [.04, 1, 0]); }
    barnG.visible = !(SID === 'flock' || SID === 'goshen');
    { const fk = .9 + .08 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7), on = ON(t, 7.2, 7.8, 9.8, 10.8); kilnGl.material.opacity = .7 * on * fk; kilnGl.visible = on > .01; kilnSm.update(t, ON(t, 7.0, 7.8, 13.0, 14.5) * .8, [KL[0], hC(KL[0], KL[1]) + .3, KL[1]]); }
    sores.forEach(m => { m.visible = ON(t, 10.6, 11.2, 59.0, 59.5) > .5 && t >= 10.6 && t < 14.0; });
    sootAt(t); hailAt(t);
    bolts.forEach(o => { o.grp.visible = t > o.tf - .03 && t < o.tf + .13; });
  };
  // ---- Aaron (9:8, 9:27-35), Moses' brother, the Aaron of Exodus 4 to 8
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);

  // ================================ the acts
  // ---- Pharaoh on his throne (9:7, 9:12, 9:27-35), the guards with him; he turns away at the end (9:34-35)
  still(pha, TH, 10.0, 60.7, { face: t => aLerp(aLerp(HE, HN, smooth(57.4, 58.4, t)), HW, smooth(58.4, 59.6, t)), ex: t => mixA({ lx: -.03 }, aO(.35 * ON(t, 14.2, 14.6, 15.2, 15.8)), aO(.45 * ON(t, 41.2, 41.6, 42.4, 43.0)), aF(.3 * ON(t, 46.6, 47.0, 47.8, 48.4)), aO(.4 * ON(t, 49.0, 49.4, 49.9, 50.3)), aO(.3 * ON(t, 58.9, 59.2, 59.8, 60.3))) });
  still(gu1, [-6.0, -1.55], 10.0, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 10.0, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // ---- Israel's shepherds in Goshen, calm (9:26)
  GOSH.forEach(([k, x, z, h], j) => still(HB[k], [x, z], [[4.0, 7.6], [38.3, 40.1]], 0, { face: () => h, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + j) }, j % 3 === 0 ? aO(.25 * ON(tt, 4.6 + .1 * j, 5.1 + .1 * j, 6.5, 7.2)) : {}) }));
  // ---- the kiln (9:8): Aaron and Moses take soot in their hands, Moses throws it toward heaven in the sight of Pharaoh
  still(MO, MK, 7.0, 16.3, { face: t => aLerp(2.27, 0, smooth(8.5, 9.0, t)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aE(.7 * ON(tt, 7.9, 8.3, 8.7, 9.0)), aU(.95 * ON(tt, 9.0, 9.25, 9.7, 10.3)), aF(.25 * ON(tt, 11.5, 12.0, 15.0, 16.0))) });
  still(AA, AK, 7.0, 16.3, { face: t => aLerp(2.0, 0, smooth(9.2, 10.0, t)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aE(.6 * ON(tt, 7.9, 8.3, 8.8, 9.2))) });
  // ---- the people of the court with boils (9:9-11)
  [[-4.9, -1.6, 2.4], [-4.5, -.2, 1.0], [-5.25, -.75, -.3], [-3.95, -1.3, 3.5], [-4.15, .2, 2.0], [-5.4, -2.1, 0.6]].forEach(([x, z, h], j) => still(TP[j], [x, z], 10.0, 14.0, { face: () => h, ex: tt => mixA({ lx: .28 + .05 * Math.sin(tt * 1.3 + j) }, j % 2 ? { a0x: -.7, a1x: .1, a0z: .2 } : aF(.55)) }));
  // ---- the brothers before Pharaoh: the warning (9:13-19) and the confession (9:27-35)
  still(MO, xMC, 16.3, 30.4, { face: t => aLerp(HW, -.8, smooth(16.3, 16.6, t)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 16.6, 17.0, 17.6, 18.0)), aP(.7 * ON(tt, 18.2, 18.6, 19.4, 19.9)), aO(.5 * ON(tt, 21.0, 21.4, 22.2, 22.6))) });
  still(AA, xAC, 16.3, 30.4, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 }, aF(.3 * ON(tt, 16.5, 17.0, 29.0, 30.0))) });
  still(MO, xMC, 38.4, 53.9, { face: t => -.8, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 42.0, 42.4, 45.0, 45.8)), aP(.7 * ON(tt, 50.0, 50.4, 51.8, 52.4)), aF(.3 * ON(tt, 52.6, 53.0, 53.6, 53.9))) });
  still(AA, xAC, 38.4, 53.9, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1), a1x: -.3 }, aF(.3 * ON(tt, 39.0, 39.5, 52.8, 53.6))) });
  // ---- Moses stretches out his staff toward heaven (9:22-23) and, outside the city, spreads out his hands (9:29, 9:33)
  still(MO, MK, 30.4, 38.4, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, { a1x: -2.4 * ON(tt, 30.9, 31.6, 33.9, 36.6), a1z: .2 * ON(tt, 30.9, 31.6, 33.9, 36.6) }) });
  still(AA, AK, 30.4, 38.4, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aF(.35 * ON(tt, 31.0, 31.6, 37.0, 38.0))) });
  still(MO, MK, 53.9, 60.7, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aU(.9 * ON(tt, 54.0, 54.6, 56.4, 57.2)), aF(.3 * ON(tt, 57.4, 57.8, 60.0, 60.7))) });
  still(AA, AK, 53.9, 60.7, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aF(.35 * ON(tt, 54.5, 55.0, 59.0, 60.2))) });
  // ---- the servants hurry their animals in (9:20)
  SV3.forEach((f, j) => { const r = route(24.4 + .35 * j, [-2.2 + .3 * j, 1.0 + .25 * j]).go(.9, [BN[0] + (j - 1) * .35, 2.05]).wait(28.3); act(f, r.keys, { show: t => t >= 19.0 && t < 28.4, face: null, ex: tt => (tt < 24.4 + .35 * j ? mixA({}, aP(.6)) : mixA({ lx: .1 }, aP(.4 * (.5 + .5 * Math.sin(tt * 3 + j)))) ) }); });
  // ---- the farmer who does not look up (9:21), and the hail that strikes everything in the open (9:25)
  still(FM, [-2.65, -.8], 19.0, 38.5, { face: tt => aLerp(1.2, 2.0, smooth(30.0, 30.4, tt)), ex: tt => mixA({ lx: .12 - 1.5 * smooth(36.6, 37.2, tt) + .03 * Math.sin(tt * 1.3) }, aD(.25 + .15 * Math.sin(tt * 1.7))) });

"""
a0 = s.index("  // ---- the places (Exodus 8)"); b0 = s.index("  [ben, joL, ...br, sv, pha, ")
s = s[:a0] + NEW + s[b0:]
# ---- update(): the props, the livestock and the lights follow the Exodus 9 timeline
s = rep(s, "  let SID = '';", "  let SID = ''; let CAMREF = null;")
s = rep(s, "    SID = sid;", "    SID = sid; CAMREF = camera;")
s = rep(s, "    // ---- Exodus 8\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 9\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    tentObjs.forEach(o => { o.m.visible = sid === 'goshen'; });\n", "    tentObjs.forEach(o => { o.m.visible = sid === 'goshen' || sid === 'flock'; });\n")
s = rep(s, "{ dust.update(t, 0, [0, 0, 0]); dustR.update(t, ON(t, 28.55, 28.8, 29.6, 30.6) * .8, [-2.2, .1, -.15]); stinkM.update(t, ON(t, 22.6, 23.4, 27.0, 28.0) * .55, [-4.4, .1, -.7]); }",
        "{ dust.update(t, 0, [0, 0, 0]); dustR.update(t, 0, [-2.2, .1, -.15]); }")
OLDSHP = "    SHP.forEach(o => { const p = kp(t, o.keys), hd = hdgAt(o.keys, t), grp = o.s.group, k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + .8, t)) : 1, on = (o.show ? o.show(t) : true) && k > .01; grp.visible = on; if (!on) return;\n      grp.scale.setScalar(o.sc * k); grp.position.set(p.x, gAt(p.x, p.z) - .02, p.z); grp.rotation.y = hd - Math.PI / 2; walkLegs(o.s.legs, t + o.i * .7, 7, p.mv ? .4 : 0); });"
NEWSHP = "    SHP.forEach(o => { const p = kp(t, o.keys), hd = o.hd != null ? o.hd : hdgAt(o.keys, t), grp = o.s.group, k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + .8, t)) : 1, on = (o.show ? o.show(t) : true) && k > .01; grp.visible = on; if (!on) return;\n      const lie = o.lie ? o.lie(t) : 0; grp.rotation.order = 'YXZ'; grp.scale.setScalar(o.sc * k); grp.position.set(p.x, gAt(p.x, p.z) - .02 + lie * (o.hw ?? .1) * o.sc, p.z); grp.rotation.set(lie * 1.52 * (o.sg || 1), hd - Math.PI / 2, lie * .1 * (o.sg || 1)); walkLegs(o.s.legs, t + o.i * .7, 7, lie > .4 ? 0 : (p.mv ? .4 : 0)); });"
s = rep(s, OLDSHP, NEWSHP)
# ---- the light presets of the storm, and the light and the sky over the story (0-60.6), one preset per run
s = rep(s, "  const COLD = ['#a8b0c8', '#5e5058', .92, '#e8c8a8', 2.2, [9, 2.8, -5], .45, '#e8c8a0', FD, 14];\n",
        "  const COLD = ['#a8b0c8', '#5e5058', .92, '#e8c8a8', 2.2, [9, 2.8, -5], .45, '#e8c8a0', FD, 14];\n"
        "  const PRE = ['#a8a8b8', '#4a4a58', .9, '#d8c0a8', 1.8, [9, 3.4, -5], .5, '#c8b8a8', FD, 14];\n"
        "  const STORM = ['#8090b0', '#4a4a58', .85, '#c8d0e0', 1.3, [9, 3.6, -5], .5, '#9aa8c0', FD, 14];\n"
        "  const FLASH = ['#e0e8ff', '#8890a8', 1.45, '#ffffff', 3.4, [9, 3.6, -5], .6, '#e0e8ff', FD, 14];\n"
        "  const GOLDS = ['#a0a4c0', '#5a4c44', .88, '#ffc890', 2.8, [9, 2.6, -5], .5, '#ffcf9a', FD, 14];\n")
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world59.js', 'w').write(s)
print('world59.js', len(s))
