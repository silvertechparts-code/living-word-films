#!/usr/bin/env python3
# Derives g11/src/world64.js from world63.js (the same floating country: the people's country, the fields, the Nile, Goshen in the south-west, the sky),
# replacing the Exodus 13 acts with the Exodus 14 acts (NRSV-CE 14): the LORD tells Moses to camp by the sea (14:1-2), Pharaoh thinks Israel is lost (14:3) and changes his mind (14:5), he hitches up his chariot and takes six hundred chosen chariots (14:6-7),
# the Israelites cry out (14:10), were there no graves in Egypt (14:11), Moses: do not be afraid, stand firm, the LORD will fight for you, you have only to keep still (14:13-14), the LORD: tell the Israelites to go forward, stretch out your hand over the sea (14:15-16),
# a strong east wind drove the sea back all night and the Israelites went into the sea on dry ground, the waters a wall on their right and on their left (14:21-22), the Egyptians pursued them into the sea (14:23), in the morning watch the LORD threw the Egyptian army into panic (14:24),
# the Egyptians said: let us flee from Israel, for the LORD is fighting for them (14:25), at daybreak Moses stretched out his hand and the sea returned (14:26-27), not one of them remained (14:28), Israel saw the great work and believed in the LORD and in his servant Moses (14:31).
# Cinematic interpretation (Scripture gives none of these): the rock of Moses on the west shore, the people gathered round it, the tents and the fires, the pillar of fire between the two camps (14:19-20, 24), the shape of the sea and of the road across it, the six chariots standing for the six hundred, the floating timbers. Nobody is shown dying.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world63.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 64: Exodus 14 (NRSV-CE; the same events are 14:1-31 in the NABRE). The LORD told Moses to camp by the sea (14:1-2); Pharaoh would say of the Israelites: they are wandering aimlessly in the land (14:3); Pharaoh changed his mind (14:5), he had his chariot made ready and took six hundred picked chariots (14:6-7);",
 "// the Israelites cried out to the LORD and said to Moses: was it because there were no graves in Egypt that you have taken us away to die in the wilderness (14:10-11); Moses said: do not be afraid, stand firm, the LORD will fight for you, you have only to keep still (14:13-14); the LORD said: tell the Israelites to go forward, and lift up your staff and stretch out your hand over the sea (14:15-16);",
 "// Moses stretched out his hand and the LORD drove the sea back by a strong east wind all night (14:21); the Israelites went into the sea on dry ground, the waters forming a wall for them on their right and on their left (14:22); the Egyptians pursued and went in after them, all of Pharaoh's horses, chariots and chariot drivers (14:23); in the morning watch the LORD threw the Egyptian army into a panic (14:24);",
 "// the Egyptians said: let us flee from the Israelites, for the LORD is fighting for them (14:25); at daybreak Moses stretched out his hand and the sea returned to its normal depth (14:26-27); not one of them remained (14:28); Israel saw the great work that the LORD did against the Egyptians, and the people believed in the LORD and in his servant Moses (14:31).",
 "// Cinematic interpretation (Scripture gives none of these): the rock of Moses on the west shore, the people gathered round it, the tents and the fires, the pillar of fire between the two camps (14:19-20, 24), the shape of the sea and of the road across it, the six chariots that stand for the six hundred, the floating timbers. Nobody is shown dying."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 14.0, 'GOLD'), (14.0, 20.2, 'SUNSET'), (20.2, 27.2, 'DUSK'), (27.2, 49.4, 'NIGHTE'), (49.4, 52.0, 'DAWNE'), (52.0, 60.6, 'MORN')]
CL = {'GOLD': '#e8d0ac', 'SUNSET': '#e8a078', 'DUSK': '#6a5a80', 'NIGHTE': '#3a4468', 'DAWNE': '#b8a0b8', 'MORN': '#f0d0a8'}
CE = {'GOLD': '#6a5a48', 'SUNSET': '#7a5648', 'DUSK': '#3a3450', 'NIGHTE': '#1a2040', 'DAWNE': '#5a4a60', 'MORN': '#6a5848'}
BGG = {'GOLD': ['#6a90cc', '#fadca0'], 'SUNSET': ['#6a7ab8', '#f4b078'], 'DUSK': ['#141e4c', '#6a4a70'], 'NIGHTE': ['#0a1030', '#2a3a6c'], 'DAWNE': ['#5a6aa8', '#f0b890'], 'MORN': ['#6a8cc8', '#f8d098']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#f0d0a8']", "[90, '#f0d0a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#6a5848']", "[90, '#6a5848']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

s = rep(s, "  // ---- Exodus 13 (13:1-22)", "  // ---- Exodus 14 (14:1-31)")
s = rep(s, "  const nightF = t => smooth(51.7, 51.95, t);   // day 0, night 1 (the night of 13:21)", "  const nightF = t => (.45 * smooth(20.4, 22.4, t) + .55 * smooth(27.0, 27.6, t)) * (1 - smooth(49.4, 51.2, t));   // sunset 0, dusk .45, night 1 (14:20-24), the dawn takes it away (14:27)")
s = rep(s, "  const MOOND = { midnight: 22, wail: 17, pharaoh: 8, leave: 8, east: 18, through: 5 };", "  const MOOND = { hand: 20, road: 12 };")
s = rep(s, "    // ---- Exodus 13\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 14\n    thr.visible = false; exoProps(t);")
s = rep(s, "    { dust.update(t, 0, [0, 0, 0]); dustR.update(t, 0, [-2.2, .1, -.15]); }", "    exoDust(t);")
# ---- the light presets of the night (the moon in the east, the warm fill from the pillar in the west) and of the dawn (the sun in the east)
s = rep(s, "  const NIGHT = ['#5a68a4', '#2a2a44', .8, '#8a9ad8', 1.4, [-9, 6, 6], .45, '#ffc890', [-8, 4, 8], 14];\n",
        "  const NIGHT = ['#5a68a4', '#2a2a44', .8, '#8a9ad8', 1.4, [-9, 6, 6], .45, '#ffc890', [-8, 4, 8], 14];\n  const NIGHTE = ['#5a68a4', '#2a2a44', .8, '#8a9ad8', 1.4, [9, 6, -2], .45, '#ffc890', [-8, 4, 6], 14];\n  const DAWNE = ['#5a5c94', '#2e2a40', .8, '#c8a8d0', 1.5, [9, 3, -4], .45, '#ffb078', [-8, 3, 6], 14];\n")

# ---- the terrain: the sea basin east of the camp, the road across it, the sand of the shore
s = rep(s, "const bedAt = z =>", "const SBX = 8.3, SBHX = 3.4, SBHZ = 8.2, SBH = .07, ZC = .3, HWD = 1.15;   // the sea: centre x, half length, half width, floor (above the rock under the island, which tops out at y 0); the road across it runs along z = ZC, 2 x HWD wide\nconst basinD = (x, z) => Math.pow(Math.pow(Math.abs(x - SBX) / SBHX, 4) + Math.pow(Math.abs(z) / SBHZ, 4), .25);\nconst seaCF = x => SBH + (.3 - SBH) * Math.max(1 - smooth(4.3, 5.3, x), smooth(11.1, 12.1, x));   // the floor of the road: down from the west shore, up to the east shore\nconst bedAt = z =>")
s = rep(s, "[-4.6, 4.3, .31, 6.4], [9.0, 4.4, .31, 2.8]];", "[-4.6, 4.3, .31, 6.4]];")
s = rep(s, "  return rimf(RIC, h, r, -.02); };", "  { const bm = smooth(1.13, .87, basinD(x, z)); h = lerp(h, SBH + .02 * Math.sin(x * 1.7 + z * 1.3), bm); const sw = smooth(HWD + .3, HWD - .1, Math.abs(z - ZC)) * smooth(3.9, 4.4, x) * smooth(12.6, 12.1, x); h = lerp(h, seaCF(x), sw); }\n  return rimf(RIC, h, r, -.02); };")
s = rep(s, "  b.lerp(C3('#ecdcae'), .85 * smooth(1.05, .45, dRd(x, z, SHORTR))); b.lerp(C3('#b89a6a'), .7 * smooth(.75, .28, dRd(x, z, LONGR)));\n", "")
s = rep(s, "  if (y < .17) b.lerp(C3('#8a9686'), .75); return b.getHex(); };", "  const bd = basinD(x, z); b.lerp(C3('#d9c9a0'), .75 * smooth(1.3, 1.1, bd));\n  if (y < .17) b.lerp(C3('#8a9686'), .75);\n  b.lerp(C3('#bfa982'), .92 * smooth(HWD + .2, HWD - .15, Math.abs(z - ZC)) * smooth(4.5, 5.2, x) * smooth(12.0, 11.3, x)); return b.getHex(); };")

# ---- the block of the acts: from the places to the cave
a0 = s.index("  // ---- the places (Exodus 13)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
HEAD = blk[blk.index("  // ---- the land is still the land the locusts left bare"):blk.index("  // ---- the people leave Egypt (Exodus 13)")]
MID = blk[blk.index("  // ---- the people of the court"):blk.index("  // ================================ the acts")]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID and 'const TP' in MID and 'const AA' in MID

PLACES = r"""  // ---- the places (Exodus 14)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)
"""

NEWOBJ = r"""
  // ---- Exodus 14: the trees of the sea, of the west shore and of the east landing are cleared
  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (basinD(p.x, p.z) < 1.45) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  for (const [cx, cz, cr] of [[3.0, .4, 3.4], [12.6, .5, 2.0], [3.8, -4.6, 1.0], [1.7, -2.4, 1.4]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const aRs = k => k > .001 ? { a1x: -2.9 * k, a1z: .25 * k } : {};
  const ride = { a0x: -.9, a1x: -.9, a0z: .2, a1z: -.2 };                                           // both hands on the reins                                  // one hand raised
  // ---- the rock of Moses on the west shore (cinematic interpretation), and the light of the LORD that falls on it (14:1, 14:15)
  const ROCK = [4.1, -1.35], ROCKY = hC(ROCK[0], ROCK[1]), RH = .3;
  { const b = new GB(rng(6401)), y = ROCKY - .02;
    b.add(G.cyl6, '#9a8e7c', [ROCK[0], y, ROCK[1]], [.58, RH, .5], [0, .35, 0], .03);
    b.add(G.cyl6, '#a99c86', [ROCK[0] - .05, y, ROCK[1] + .04], [.46, RH * .55, .4], [0, 1.2, 0], .03);
    for (const [dx, dz, sc, c] of [[.62, .2, .3, '#8e8272'], [-.58, -.24, .26, '#a09484'], [.38, -.52, .22, '#85796a'], [-.46, .46, .24, '#99907c'], [.74, -.22, .17, '#a99c86'], [-.2, .62, .18, '#8e8272']])
      b.add(G.ico0, c, [ROCK[0] + dx, y + sc * .3, ROCK[1] + dz], [sc, sc * .7, sc * .9], [dx * 3, dz * 3, 0], .05);
    ca.add(meshOf(b)); }
  const lordS = shaft(5.2, .24, .8, [1, .84, .5], .9, .22); lordS.position.set(ROCK[0], ROCKY + RH - .02, ROCK[1]); lordS.visible = false; g.add(lordS);
  const lordG = spriteGlow(ROCK[0], ROCKY + RH + 1.1, ROCK[1], 2.0, 0xffd890, 0); lordG.visible = false; g.add(lordG);
  // ---- the camp by the sea (14:2): tents on the north and the south side of the place where the people stand, three fires at night
  const CMT = [[1.7, -2.4, '#cdb48c', .3], [2.5, -2.0, '#c2a67a', -.2], [3.1, -2.8, '#d4c29c', .5], [1.5, 2.7, '#b8946a', .1], [2.5, 3.2, '#d9c8a4', -.3], [3.5, 3.4, '#c2a67a', .4], [4.3, 2.8, '#cdb48c', .2]];
  const CMM = CMT.map(([x, z, c, ry], i) => { const m = tentMesh(rng(6420 + i), c, .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.castShadow = true; m.visible = false; ca.add(m); return m; });
  const mkFireP = (x, z, big, sd) => { const y = hC(x, z), bb = new GB(rng(sd)); for (let k = 0; k < 6; k++) { const an = k * 1.047 + .3; bb.add(G.ico0, '#6a5e52', [Math.cos(an) * .12 * big, .02, Math.sin(an) * .12 * big], [.04 * big, .032 * big, .04 * big], [k, an, 0], .03); }
    const m = meshOf(bb); m.position.set(x, y, z); ca.add(m);
    const gl = new THREE.Group(); gl.position.set(x, y, z); gl.visible = false; g.add(gl);
    const fb = new GB(rng(sd + 1)); fb.add(G.cone6, '#ff8a2a', [0, .02, 0], [.07 * big, .2 * big, .07 * big], [0, 0, 0], .06); fb.add(G.cone5, '#ffc040', [.015, .03, .01], [.045 * big, .2 * big, .045 * big], [0, .4, 0], .05);
    gl.add(new THREE.Mesh(fb.build(), new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false })));
    const sp = spriteGlow(x, y + .22 * big, z, .9 * big, 0xff9a48, 0), sp2 = spriteGlow(x, y + .2 * big, z, .28 * big, 0xfff0c0, 0); sp.visible = sp2.visible = false; g.add(sp, sp2);
    return { gl, s: sp, s2: sp2, x, y, z }; };
  const CFIRES = [mkFireP(2.75, -1.55, 1.0, 6430), mkFireP(2.55, 2.25, .9, 6432), mkFireP(3.7, 2.2, 1.0, 6434)];
  // ---- the pillar of fire (14:19-20, 24) between the camp of Israel and the army, by night (cinematic interpretation of its shape)
  const PIL = [1.3, -.85], PILY = hC(PIL[0], PIL[1]);
  const fireP = new THREE.Group(); fireP.position.set(PIL[0], PILY - .02, PIL[1]); fireP.visible = false; g.add(fireP);
  const FPL = [];
  { const rr = rng(6450), layer = (n, r0, r1, H, cols, jit, tr) => { const b = new GB(rr);
      for (let k = 0; k < n; k++) { const u = k / (n - 1), r = lerp(r0, r1, u) * (.85 + .3 * rr()), y = .08 + u * H, x = (rr() - .5) * jit * (.4 + u), z = (rr() - .5) * jit * (.4 + u); b.add(G.ico1, cols[Math.min(cols.length - 1, Math.floor(u * cols.length))], [x, y, z], [r, r * 1.5, r], [rr() * 3, rr() * 3, 0], .05); }
      const m = new THREE.Mesh(b.build(), new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false, transparent: tr < 1, opacity: tr, depthWrite: tr >= 1 })); fireP.add(m); FPL.push(m); };
    layer(16, .36, .22, 2.9, ['#d83c14', '#f0601c', '#ff8a24', '#ffb238', '#ffd160'], .12, .8);
    layer(9, .14, .09, 2.5, ['#ffc858', '#ffe08a', '#fff2c0'], .05, 1); }
  const fireSh = shaft(3.6, .34, .7, [1, .5, .18], .55, .3); fireSh.position.set(PIL[0], PILY - .02, PIL[1]); fireSh.visible = false; g.add(fireSh);
  const fireH1 = spriteGlow(PIL[0], PILY + .6, PIL[1], 3.4, 0xff7a24, 0), fireH2 = spriteGlow(PIL[0], PILY + 1.7, PIL[1], 2.6, 0xffa040, 0), fireH3 = spriteGlow(PIL[0], PILY + 2.8, PIL[1], 2.0, 0xffd080, 0); fireH1.visible = fireH2.visible = fireH3.visible = false; g.add(fireH1, fireH2, fireH3);
  const fpool = pool(2.4, 0xff8a30, 0); fpool.position.set(PIL[0], PILY + .02, PIL[1]); fpool.visible = false; g.add(fpool);
  torchL[0].color.set(0xff8a3a); torchL[0].distance = 7.5; hallL[1].color.set(0xffa050); hallL[1].distance = 6.0;

  // ---- the sea (14:2, 14:21-22, 14:27): the water of the basin, with the road across it that opens and closes, and the two walls of water (cinematic interpretation of the shape; Scripture says: a wall on the right and on the left)
  const WTOP = 1.2, NR = 5;
  const XO = t => 4.5 + 8.4 * smooth(33.6, 36.4, t), XC = t => 12.4 - 9.0 * smooth(52.3, 55.4, t);   // the front of the opening runs west to east, the front of the closing east to west
  const dryAt = (x, t) => smooth(0, .9, XO(t) - x) * (1 - smooth(0, .9, x - XC(t)));
  const SWX0 = 4.5, SWX1 = 12.2, NXS = 38, ZS = [];
  for (let z = -8.4; z <= 8.401; z += .3) ZS.push(Math.round(z * 100) / 100);
  for (const e of [ZC - HWD - .001, ZC - HWD, ZC + HWD, ZC + HWD + .001]) ZS.push(e);
  ZS.sort((a, b) => a - b);
  const SWIN = ZS.map(z => z >= ZC - HWD - 1e-6 && z <= ZC + HWD + 1e-6);
  const swGeo = (() => { const geo = new THREE.BufferGeometry(), nz = ZS.length, P = new Float32Array((NXS + 1) * nz * 3), N = new Float32Array((NXS + 1) * nz * 3), I = [];
    for (let ix = 0; ix <= NXS; ix++) for (let iz = 0; iz < nz; iz++) { const v = (ix * nz + iz) * 3; P[v] = SWX0 + (SWX1 - SWX0) * ix / NXS; P[v + 1] = WL + .04; P[v + 2] = ZS[iz]; N[v + 1] = 1; }
    for (let ix = 0; ix < NXS; ix++) for (let iz = 0; iz < nz - 1; iz++) { const a = ix * nz + iz, b = (ix + 1) * nz + iz; I.push(a, a + 1, b, b, a + 1, b + 1); }
    geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(N, 3)); geo.setIndex(I); return geo; })();
  const swMat = new THREE.MeshLambertMaterial({ color: 0x3a6c92, emissive: 0x14304a, transparent: true, opacity: .92, side: THREE.DoubleSide });
  const swM = new THREE.Mesh(swGeo, swMat); swM.receiveShadow = true; swM.frustumCulled = false; g.add(swM);
  const WX0 = 4.75, WX1 = 12.0, NWX = 36, WCOL = ['#2f6f8f', '#3f86a6', '#58a2c0', '#8cc8dc', '#e6f4f6'].map(c => new THREE.Color(c));
  const mkWall = () => { const geo = new THREE.BufferGeometry(), P = new Float32Array((NWX + 1) * (NR + 1) * 3), C = new Float32Array((NWX + 1) * (NR + 1) * 3), I = [], cc = new THREE.Color();
    for (let i = 0; i <= NWX; i++) for (let r = 0; r <= NR; r++) { const u = r / NR * 4, i0 = Math.min(3, Math.floor(u)); cc.copy(WCOL[i0]).lerp(WCOL[i0 + 1], u - i0); const v = (i * (NR + 1) + r) * 3; C[v] = cc.r; C[v + 1] = cc.g; C[v + 2] = cc.b; }
    for (let i = 0; i < NWX; i++) for (let r = 0; r < NR; r++) { const a = i * (NR + 1) + r, b = (i + 1) * (NR + 1) + r; I.push(a, b, a + 1, a + 1, b, b + 1); }
    geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('color', new THREE.BufferAttribute(C, 3)); geo.setIndex(I);
    const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x1c4a68, transparent: true, opacity: .82, side: THREE.DoubleSide })); m.frustumCulled = false; g.add(m); return { m, geo }; };
  const WALLN = mkWall(), WALLS = mkWall();
  const updWall = (W, zEdge, ins, t) => { const P = W.geo.attributes.position;
    for (let i = 0; i <= NWX; i++) { const x = WX0 + (WX1 - WX0) * i / NWX, dr = dryAt(x, t) * smooth(WX0 + .05, WX0 + .75, x) * smooth(WX1, WX1 - .6, x), wob = 1 + .05 * Math.sin(x * 3.1 + t * 1.7 + (ins > 0 ? 0 : 2)), yb = SBH - .02, yt = yb + (WTOP - yb) * dr * wob, lean = Math.sin(Math.PI * smooth(0, .9, x - XC(t))) * .5;
      for (let r = 0; r <= NR; r++) P.setXYZ(i * (NR + 1) + r, x, yb + (yt - yb) * r / NR, zEdge + ins * lean * r / NR); }
    P.needsUpdate = true; };
  // the streaks of light on the sea
  const SRP = Array.from({ length: 56 }, (_, i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(.34, .008, .035), new THREE.MeshBasicMaterial({ color: 0xcfe4f0, transparent: true, opacity: .4, toneMapped: false })); m.userData = { x0: R() * 6.4, z: -7.6 + 15.2 * R(), sp: .05 + .09 * R(), w: .5 + R() }; m.visible = false; g.add(m); return m; });
  // the timbers that float where the chariots were (14:28)
  const PLKM = new THREE.MeshLambertMaterial({ color: 0x7a5a38 }), PLK = [];

  // ---- the chariots of Pharaoh (14:6-7): six stand for the six hundred. The cart is the cart of Genesis 50, a little smaller
  const mkChariot = k => { const cg = new THREE.Group(), whl = []; { const b = new GB(rng(2510 + k)), rr = rng(2520 + k);
      b.box('#8a6a3a', [0, .17, 0], [.34, .03, .26], [0, 0, 0], .004); b.box('#6a4a28', [.14, .27, 0], [.035, .22, .27], [0, 0, 0], .004);
      for (const sz of [-.125, .125]) b.box('#7a5a32', [0, .3, sz], [.3, .028, .022], [0, 0, 0], .003);
      b.box(k ? '#2e5a9a' : '#c8452e', [0, .185, 0], [.22, .012, .16], [0, 0, 0], .002); b.box('#d8aa48', [.14, .385, 0], [.04, .02, .29], [0, 0, 0], .002);
      b.box('#5a4028', [0, .13, 0], [.03, .03, .4], [0, 0, 0], .003);
      b.box('#7a5a38', [.6, .2, 0], [.9, .022, .022], [0, 0, 0], .003); b.box('#d8aa48', [1.02, .24, 0], [.035, .035, .26], [0, 0, 0], .003);
      const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; cg.add(m);
      for (const sz of [-.2, .2]) { const wb = new GB(rr); wb.add(G.cyl6, '#6a4a2a', [0, 0, 0], [.13, .026, .13], [Math.PI / 2, 0, 0], .004); for (let q = 0; q < 3; q++) wb.box('#d8b070', [0, 0, 0], [.26, .018, .02], [0, 0, q * 1.0472], .002); const w = new THREE.Mesh(wb.build(), lam); w.position.set(0, .13, sz); w.castShadow = true; cg.add(w); whl.push(w); } }
    const hs = [0, 1].map(i => { const h = makeQuad({ rn: rng(2530 + 2 * k + i), len: .95, h: .36, w: .25, legL: .46, legW: .068, col: (i + k) % 2 ? '#7a4a2a' : '#9a5a30', col2: (i + k) % 2 ? '#5a3418' : '#6a4020', neck: [.44, .7, .13], head: [.34, .16, .12], ears: true }); h.group.position.set(.98, 0, i ? .12 : -.12); h.group.scale.setScalar(.62); cg.add(h.group); return h; });
    cg.scale.setScalar(1.25); cg.visible = false; g.add(cg); return { cg, whl, hs }; };
  const CHX0 = [[-10.0, .85], [-10.7, -.4], [-10.9, 2.0], [-11.5, .4], [-11.6, 1.5], [-12.2, -.8]];     // where they stand when Pharaoh decides (the first is Pharaoh's)
  const CHWT = [[-1.6, 1.15], [-1.8, .4], [-1.9, 1.9], [-2.7, .78], [-2.8, 1.53], [-2.9, 2.3]];          // where they wait on the west bank, west of the river
  const CHLZ = [ZC, ZC - .7, ZC + .7, ZC - .35, ZC + .35, ZC];                                          // their lanes on the road across the sea
  const CHSX = [7.15, 6.65, 6.45, 5.6, 5.4, 4.95];                                                       // where they stand when the panic comes
  const CHT = [44.7, 44.6, 44.8, 44.9, 45.0, 45.1];                                                     // the panic (14:24)
  const CHK = CHX0.map((p0, i) => { const ta = 9.0 + .15 * i, zq = (i % 3 - 1) * .22, r = route(ta, p0).go(2.6, CHWT[i]).wait(41.65 + .12 * i).go(2.8, [.45, 1.25 + zq]).go(2.8, [2.4, .7 + zq]).go(2.8, [4.6, CHLZ[i]]); const l = r.keys[r.keys.length - 1];
    r.go(1.5, [CHSX[i], CHLZ[i]]); r.keys[r.keys.length - 1][3] = 'W'; return r.keys; });
  const tHit = x => { for (let tt = 52.3; tt < 55.6; tt += .02) if (smooth(0, .9, x - XC(tt)) >= .5) return tt; return 55.6; };
  const THIT = CHSX.map(x => tHit(x + .3));                                                              // when the sea reaches the chariot (14:27-28)
  const CHH = CHK.map((kk, i) => { const tp = CHT[i], tgt = [HE, HE + 1.1, HE - 1.1, HW + .6, HW - .5, HW][i];
    return tt => aLerp(hdgAt(kk, tt), tgt, smooth(tp, tp + 1.2, tt)) + .22 * Math.sin(tt * 4.6 + i * 1.7) * ON(tt, tp, tp + .8, 52.0, 52.6); });
  const CHS = CHX0.map((p0, i) => ({ c: mkChariot(i === 0 ? 1 : 0) }));
  CHS.forEach((o, i) => { for (let q = 0; q < 3; q++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.5 + .3 * R(), .025, .06 + .03 * R()), PLKM); m.visible = false; g.add(m); PLK.push({ m, i, x: CHSX[i] + .1 + .5 * q + .3 * R(), z: CHLZ[i] + (R() - .5) * .8, r: R() * 3, s: R() * 6 }); } });
"""

EXOPROPS = r"""  const exoProps = t => {
    const sid = SID, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    fLush.visible = false; fDry.visible = true;
    HOUSES.forEach(h => { h.grp.visible = false; h.mL.visible = h.mR.visible = h.mT.visible = false; h.dgl.visible = false; });
    homeL.intensity = 0; lampS.visible = lampS2.visible = false; mealG.visible = roastG.visible = packG.visible = basinG.visible = hyss.visible = false;
    stM.visible = false; hold(MO, 1, stMo, [.04, 1, 0], true);
    // the light of the LORD falls on the rock (14:1, 14:15)
    { const k = Math.max(ON(t, .1, 1.0, 2.8, 3.6), ON(t, 27.5, 28.3, 30.0, 30.8)); lordS.material.opacity = .5 * k * (.95 + .05 * Math.sin(t * 2.1)); lordS.visible = k > .01; lordG.material.opacity = .3 * k; lordG.visible = k > .01; laneL.position.set(ROCK[0] + .05, ROCKY + 1.5, ROCK[1] + .15); laneL.intensity = 1.7 * k; }
    // the warm fill on the faces turned to the west at the east shore, in the dawn and the morning
    { const kb = (sid === 'dawn' || sid === 'believe' || sid === 'end') ? smooth(49.6, 50.6, t) : 0; if (kb > .01) { laneL.position.set(sid === 'end' ? 9.5 : 10.6, 1.2, .5); laneL.intensity = 1.8 * kb; } }
    // the moon in the east, over the sea
    { const mk = ON(t, 27.6, 28.4, 49.4, 51.0), cam = CAMREF, cp = cam && cam.position, on = !!cp && mk > .01 && sid in MOOND; moonM.visible = moonG.visible = on; crescM.visible = crescG.visible = false;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[sid], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
    // the camp rises on the west shore (14:2)
    CMM.forEach((m, i) => { const k = smooth(2.6 + .25 * i, 4.0 + .25 * i, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
    // the sea
    { const P = swGeo.attributes.position, nz = ZS.length, wv = 1 + 1.8 * ON(t, 31.8, 33.5, 37, 39);
      for (let ix = 0; ix <= NXS; ix++) { const x = SWX0 + (SWX1 - SWX0) * ix / NXS, dr = dryAt(x, t);
        for (let iz = 0; iz < nz; iz++) { const z = ZS[iz]; let y = WL + .04 + wv * (.012 * Math.sin(x * 2.3 + z * 1.7 + t * 1.4) + .008 * Math.sin(x * 4.1 - z * 2.9 - t * 1.9)); if (SWIN[iz]) y = lerp(y, SBH - .3, dr); P.setY(ix * nz + iz, y); } }
      P.needsUpdate = true; swMat.color.copy(water.material.color).multiplyScalar(.82); swMat.emissive.copy(water.material.emissive).multiplyScalar(.6);
      updWall(WALLN, ZC - HWD + .004, 1, t); updWall(WALLS, ZC + HWD - .004, -1, t);
      SRP.forEach(m => { const u = m.userData, x = 4.9 + ((u.x0 + t * u.sp * (1 + 2 * ON(t, 31.8, 33.5, 37, 39))) % 6.8), inside = Math.abs(u.z - ZC) < HWD + .1; m.position.set(x, WL + .046, u.z); m.scale.x = u.w; m.visible = true; m.material.opacity = .4 * (1 - (inside ? dryAt(x, t) : 0)) * (1 - .6 * nightF(t)); }); }
    // the chariots (14:6-7, 14:23-25): they come, they wait, they follow, the panic stops them, the sea covers them (14:28)
    CHS.forEach((o, i) => { const kk = CHK[i], on = t < THIT[i] + 1.4; o.c.cg.visible = on; if (!on) return;
      const p = kp(t, kk), hd = CHH[i](t), sk = smooth(THIT[i], THIT[i] + 1.1, t), pa = ON(t, CHT[i], CHT[i] + .4, 51.8, 52.3);
      o.c.cg.position.set(p.x, gAt(p.x, p.z) - .01 - .55 * sk, p.z); o.c.cg.rotation.set(0, hd - Math.PI / 2, -.35 * sk);
      const sx = Math.hypot(p.x - kk[0][1], p.z - kk[0][2]) / .1625; o.c.whl.forEach(w => { w.rotation.z = -sx; }); o.c.hs.forEach((h, j) => walkLegs(h.legs, t + j * .4, 11, Math.max(p.mv ? .55 : 0, .35 * pa))); });
    PLK.forEach(o => { const k = smooth(THIT[o.i] + .5, THIT[o.i] + 1.2, t); o.m.visible = k > .01; if (k > .01) { o.m.position.set(o.x + .05 * Math.sin(t * .9 + o.s), WL + .048 + .006 * Math.sin(t * 1.6 + o.s), o.z + .04 * Math.cos(t * .8 + o.s)); o.m.rotation.y = o.r + .12 * Math.sin(t * .7 + o.s); o.m.scale.setScalar(k); } });
    // the pillar of fire by night (14:19-20, 24), the fires of the camp
    { const kf = ON(t, 24.0, 26.5, 49.0, 51.0), on = kf > .01, kk = ON(t, 24.5, 26.0, 49.6, 51.0);
      fireP.visible = on; fireSh.visible = on; fireH1.visible = fireH2.visible = fireH3.visible = on; fpool.visible = on;
      if (on) { fireP.scale.set(1 + .03 * Math.sin(t * 9), Math.max(.05, kf) * (1 + .05 * Math.sin(t * 7.3) + .03 * Math.sin(t * 17)), 1 + .03 * Math.sin(t * 8.1));
        FPL.forEach((m, i) => { m.rotation.y = t * (.5 + .3 * i); m.scale.set(1 + .07 * Math.sin(t * 5 + i), 1 + .08 * Math.sin(t * 6.3 + i * 2), 1 + .07 * Math.cos(t * 5.5 + i)); });
        fireSh.scale.set(1, Math.max(.05, kf), 1); fireSh.material.opacity = .6 * kf * fl; fireH1.material.opacity = .5 * kf * fl; fireH2.material.opacity = .4 * kf * fl; fireH3.material.opacity = .35 * kf * fl; fpool.material.opacity = .5 * kf * fl; }
      torchL[0].position.set(PIL[0] - .3, PILY + 1.3, PIL[1]); torchL[0].intensity = 5 * kf * fl; hallL[1].position.set(PIL[0] - .5, PILY + 2.4, PIL[1]); hallL[1].intensity = 3 * kf * fl;
      [torchL[1], gateL, hallL[0]].forEach((l, i) => { const f = CFIRES[i]; l.position.set(f.x, f.y + .5, f.z); l.intensity = 1.6 * kk * (fl + .05 * i); });
      CFIRES.forEach((f, i) => { const o = kk > .01; f.gl.visible = o; f.s.visible = f.s2.visible = o; if (o) { f.gl.scale.set(1 + .12 * Math.sin(t * 11 + i), .85 + .3 * Math.abs(Math.sin(t * 9 + i * 2)), 1 + .1 * Math.cos(t * 10 + i)); f.s.material.opacity = .8 * kk * (fl + .05 * i); f.s2.material.opacity = .9 * kk * fl; } }); }
  };
  const exoDust = t => { const p0 = kp(t, CHK[0]), p1 = kp(t, CHK[1]), k = Math.max(ON(t, 9.2, 10.2, 13.4, 14.4), ON(t, 41.9, 42.6, 45.2, 46.4));
    dust.update(t, .6 * k, [p0.x - .3, .25, p0.z]); dustR.update(t, .8 * k, [p1.x - .4, .2, p1.z]); };
"""

ACTS = r"""
  // ================================ the acts
  const HS_ = 0;   // heading south
  // ---- the people: the children first, then the women, the men and the men of the families; the same people on the shore, in the sea and on the far shore
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const SLX = [4.35, 3.95, 3.55, 3.15, 2.75, 2.35], SLZ = [-.4, -.06, .28, .62, .96, 1.3];
  const EMPTY = new Set(['5,0', '5,5', '4,0', '4,5', '0,5']);
  const SLOTS = []; for (let c = 0; c < 6; c++) for (let r = 0; r < 6; r++) if (!EMPTY.has(c + ',' + r)) SLOTS.push([c, r]);   // 31 places on the shore, the east column first
  const findSlot = (c, r) => SLOTS.findIndex(q => q[0] === c && q[1] === r);
  const SPEC = { 5: findSlot(2, 2), 9: findSlot(2, 4) };   // the woman and the man of the question at the graves (14:11)
  const FREE = SLOTS.map((q, k) => k).filter(k => !Object.values(SPEC).includes(k));
  const ASG = CROWD.map((f, i) => i in SPEC ? SPEC[i] : FREE.shift());
  const SLC = ASG.map(k => SLOTS[k]);
  const P0 = CROWD.map((f, i) => [SLX[SLC[i][0]] + ((i * 5) % 3 - 1) * .04, SLZ[SLC[i][1]] + ((i * 3) % 4 - 1.5) * .03]);
  const FIN = CROWD.map((f, i) => [12.45 + (i % 5) * .25 + ((i * 7) % 3 - 1) * .03, -.55 + Math.floor(i / 5) * .3 + ((i * 5) % 3 - 1) * .03]);
  const mFace = tt => { let a = -1.7; a = aLerp(a, -1.0, smooth(6.2, 7.2, tt)); a = aLerp(a, -.96, smooth(20.0, 20.4, tt)); a = aLerp(a, .88, smooth(27.1, 27.9, tt)); a = aLerp(a, HE, smooth(29.9, 30.6, tt)); return a; };
  // ---- Moses on the rock: the LORD speaks to him (14:1-2); he speaks to the people (14:13-14); the LORD speaks to him again (14:15-16); he stretches out his hand (14:21); then he crosses with the people
  act(MO, [[0, ROCK[0], ROCK[1], 'L']], { show: W_(0, 35.4), face: mFace, y: () => RH, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.35 * ON(tt, .6, 1.4, 2.8, 3.6)), aO(.55 * ON(tt, 21.2, 21.7, 22.4, 22.8)), aOne(.8 * ON(tt, 23.5, 24.0, 25.0, 25.4)), aF(.35 * ON(tt, 25.5, 26.0, 26.8, 27.3)), aF(.35 * ON(tt, 27.6, 28.2, 29.5, 30.1)), aRs(.95 * ON(tt, 31.0, 31.7, 33.2, 34.0))) });
  const MR = route(35.4, ROCK).go(.7, [4.5, -.4]).go(.9, [5.2, ZC - .3]).go(.95, [11.8, ZC - .3]).go(.8, [12.05, ZC]);
  act(MO, MR.keys, { show: W_(35.4, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : HW, y: tt => RH * (1 - smooth(35.4, 36.0, tt)), ex: tt => mixA({ lx: .02 }, aRs(.95 * ON(tt, 49.4, 50.1, 53.4, 54.4)), aF(.3 * smooth(57.0, 58.0, tt))) });
  // ---- the people: they come to the shore (14:2), cry out (14:10), say: were there no graves (14:11), are told to keep still (14:14), go forward (14:15), cross on dry ground (14:22), stand on the far shore, watch (14:30) and believe (14:31)
  CROWD.forEach((f, i) => { const c = SLC[i][0], r = SLC[i][1], kid = KID.includes(f), v = (kid ? 1.0 : 1.05) + ((i * 3) % 5) * .008, off = (r - 2.5) * .3, ts = 3.0 + .35 * c, t0 = 35.4 + c * .25 + r * .03,
      S0 = [Math.min(1.9, P0[i][0] - .5) - .3 * (r % 3), roadZ(1.9) + (r - 2.5) * .2 + .15];
    const rt = route(ts, S0).go(.85, P0[i]).wait(t0).go(v, [4.6, ZC + off]).go(v, [11.8, ZC + off]).go(v, FIN[i]);
    const stand = tt => tt < 9.8 ? HE : tt < 20.0 ? HW : tt < 27.0 ? faceTo(P0[i], ROCK) : HE;
    act(f, rt.keys, { show: W_(ts - .05, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: (tt, p) => p.mv ? null : (tt > 47 ? HW : stand(tt)),
      ex: tt => mixA({ lx: .012 + .02 * ON(tt, 0, 1, 34, 36) }, i % 2 ? aU(.55 * ON(tt, 14.4 + .04 * (i % 5), 15.0, 16.0, 16.8)) : aF(.4 * ON(tt, 14.6, 15.2, 19.5, 20.4)), i % 3 === 0 ? aF(.35 * ON(tt, 56.5, 57.2, 99, 100)) : {}, i % 3 === 1 ? aU(.4 * ON(tt, 58.6, 59.3, 99, 100)) : {}) }); });
  // ---- the chariots' drivers (14:7): Pharaoh drives the first
  [pha, TP[0], TP[1], TP[3], gu1, TP[4]].forEach((f, i) => act(f, CHK[i], { show: W_(0, THIT[i] + .9), sp: 6, face: tt => CHH[i](tt), y: tt => .24 - .55 * smooth(THIT[i], THIT[i] + 1.1, tt), ex: () => mixA({ s: 1 }, ride) }));
  // ---- the army is the army of Pharaoh: the first of the chariots drives out of the west when he decides (14:5-6)

"""

new = PLACES + "\n" + HEAD + NEWOBJ + "\n" + EXOPROPS + MID + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the light of the sky
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...MORN)", "Dk(90, ...MORN)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#6a8cc8', '#f8d098']]", "[90, ['#6a8cc8', '#f8d098']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world64.js', 'w').write(s)
print('world64.js', len(s))
