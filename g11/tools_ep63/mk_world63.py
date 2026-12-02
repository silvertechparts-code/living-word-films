#!/usr/bin/env python3
# Derives g11/src/world63.js from world62.js (the same floating country: the people's country, the fields, the Nile, Goshen in the south-west, the sky),
# replacing the Exodus 12 acts with the Exodus 13 acts (NRSV-CE 13): the LORD speaks to Moses (13:1-2), Moses speaks to the people (13:3-10), the unleavened bread, the child who asks (13:6-8), the sign on the hand
# and the reminder between the eyes (13:9), God does not lead them by the short road (13:17), he leads them by the wilderness road (13:18), Moses takes the bones of Joseph (13:19),
# they camp at Etham, on the edge of the wilderness (13:20), the LORD goes before them in a pillar of cloud by day and a pillar of fire by night (13:21-22).
import os
S = '/home/claude/g11/src/'
s = open(S + 'world62.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 63: Exodus 13 (NRSV-CE; the same events are 13:1-22 in the NABRE). The LORD spoke to Moses: consecrate to me all the firstborn; whatever is the first to open the womb among the Israelites, of human beings and of animals, is mine (13:1-2); Moses said to the people: remember this day on which you came out of Egypt, out of the house of slavery, for by strength of hand the LORD brought you out (13:3);",
 "// seven days you shall eat unleavened bread (13:6-7); you shall tell your child on that day what the LORD did for you (13:8); it shall serve as a sign on your hand and as a reminder on your forehead (13:9); when Pharaoh let the people go, God did not lead them by way of the land of the Philistines, though that was nearer, for God thought: the people may change their minds when they see war, and return to Egypt (13:17);",
 "// but God led the people by the roundabout way of the wilderness toward the Red Sea (13:18); and Moses took with him the bones of Joseph, who had made the Israelites solemnly swear that God would surely come to their aid (13:19); they set out from Succoth and camped at Etham, on the edge of the wilderness (13:20); the LORD went in front of them in a pillar of cloud by day to lead them along the way, and in a pillar of fire by night to give them light, so that they might travel by day and by night (13:21);",
 "// the pillar of cloud by day and the pillar of fire by night did not depart from before the people (13:22).",
 "// Cinematic interpretation (Scripture gives none of these): the rock of Moses at the fork of two roads, the people gathered round it, the family at its table, the lamp, the dark cloud bank at the end of the short road, the litter and the chest of Joseph's bones, the tents and the fires of Etham, the shape of the two pillars. The land is still the land the locusts left bare (Ex 10:15). No soldier and no battle is shown."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 14.6, 'MORN'), (14.6, 27.0, 'SUNSET'), (27.0, 44.6, 'DRY'), (44.6, 51.8, 'GOLD'), (51.8, 60.6, 'NIGHT')]
CL = {'MORN': '#f0d0a8', 'SUNSET': '#e8b898', 'DRY': '#e8d8b8', 'GOLD': '#f4d8a8', 'NIGHT': '#3a4468'}
CE = {'MORN': '#6a5848', 'SUNSET': '#7a5648', 'DRY': '#6a5848', 'GOLD': '#6a5a48', 'NIGHT': '#1a2040'}
BGG = {'MORN': ['#6a8cc8', '#f8d098'], 'SUNSET': ['#6a7ab8', '#f4b078'], 'DRY': ['#5a8cc8', '#f6d8a0'], 'GOLD': ['#6a90cc', '#fadca0'], 'NIGHT': ['#0a1030', '#2a3a6c']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#3a4468']", "[90, '#3a4468']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#1a2040']", "[90, '#1a2040']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

s = rep(s, "  // ---- Exodus 12 (12:1-51)", "  // ---- Exodus 13 (13:1-22)")
s = rep(s, "  const nightF = t => .5 * smooth(7.35, 7.65, t) + .5 * smooth(13.85, 14.15, t);   // sunset 0, dusk .5, night 1 (the night of 12:12)", "  const nightF = t => smooth(51.7, 51.95, t);   // day 0, night 1 (the night of 13:21)")
s = rep(s, "  const HIDEQ = [];   // no shot of this episode hides a figure standing between the camera and the subject", "  const HIDEQ = ['hand'];   // the shots in which the people standing between the camera and the subject are not drawn")
s = rep(s, "      [...HB, ...VQ, ofc].forEach(f => { if (!f.group.visible) return;", "      [...HB, ...VQ, ...WIV, ...KID, ofc].forEach(f => { if (!f.group.visible) return;")

# ---- the terrain: the two roads (the short road to the north-east, the wilderness road to the south-east), a flat pad under the camp at Etham
s = rep(s, "const gcC = (x, y, z, s) =>", "const SHORTR = [[5.4, .25], [7.0, -.45], [8.7, -1.4], [10.3, -2.5], [11.8, -3.6]], LONGR = [[4.4, .62], [5.3, 1.15], [6.3, 2.0], [7.2, 3.1], [8.3, 4.0], [9.6, 4.5], [11.2, 4.9]];\nconst dRd = (x, z, P) => { let m = 99; for (let i = 0; i < P.length - 1; i++) m = Math.min(m, segD(x, z, ...P[i], ...P[i + 1])); return m; };\nconst gcC = (x, y, z, s) =>")
s = rep(s, "  b.lerp(C3('#c8a670'), .8 * smooth(3.4, 1.1, Math.hypot(x - CAN[0], z - CAN[1])));\n", "  b.lerp(C3('#c8a670'), .8 * smooth(3.4, 1.1, Math.hypot(x - CAN[0], z - CAN[1])));\n  b.lerp(C3('#ecdcae'), .85 * smooth(1.05, .45, dRd(x, z, SHORTR))); b.lerp(C3('#b89a6a'), .7 * smooth(.75, .28, dRd(x, z, LONGR)));\n")
s = rep(s, ".65 * smooth(3.9, 2.7, Math.hypot(x - CITY[0], z - CITY[1]))", ".3 * smooth(3.9, 2.7, Math.hypot(x - CITY[0], z - CITY[1]))")
s = rep(s, "[-4.6, 4.3, .31, 6.4]];", "[-4.6, 4.3, .31, 6.4], [9.0, 4.4, .31, 2.8]];")

# ---- the block of the acts: from the places to the cave. Kept: the land, the torches, the five houses, the hero house with its table and its lamp, the jars (everything up to the props function)
a0 = s.index("  // ---- the places (Exodus 12)"); b0 = s.index("  // ---- the cave of Machpelah")
blk = s[a0:b0]
iLand = blk.index("  // ---- the land is still the land the locusts left bare"); iProps = blk.index("  const exoProps = t => {")
HEAD = blk[iLand:iProps]
iCourt = blk.index("  // ---- the people of the court"); iLamb = blk.index("  addAn(makeSheep(rng(6301))")
MID = blk[iCourt:iLamb]
assert 'const addAn' in MID and 'const mkAn' in MID and 'const stMo' in MID

PLACES = r"""  // ---- the places (Exodus 13)
  const GOSID = [];                                                                // (no tents of Goshen)
  const TOWNSID = [];                                                              // (the walled town is not in this episode)
  const HEROIN = ['bread', 'son', 'father', 'sign', 'family'];                     // the shots in which the roof and the front wall of the family's house are lifted away (a cut-away); the south row of houses is not drawn then
  const NIGHTSID = ['night', 'face', 'never', 'wide'];                             // the shots of the night, with the pillar of fire
"""

NEWOBJ = r"""
  // ---- the people leave Egypt (Exodus 13): the trees near the two roads, the fork and the camp of Etham are cleared
  for (const [cx, cz, cr] of [[4.6, .8, 2.5], [8.9, 4.6, 3.1], [11.4, 4.8, 2.0], [8.2, 2.6, 1.5], [7.2, -1.0, 1.6]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  // ---- the rock of Moses at the fork of the two roads (cinematic interpretation), and the light of the LORD that falls on it (13:1)
  const ROCK = [5.0, -.35], ROCKY = hC(ROCK[0], ROCK[1]), RH = .3;
  { const b = new GB(rng(6401)), y = ROCKY - .02;
    b.add(G.cyl6, '#9a8e7c', [ROCK[0], y, ROCK[1]], [.58, RH, .5], [0, .35, 0], .03);
    b.add(G.cyl6, '#a99c86', [ROCK[0] - .05, y, ROCK[1] + .04], [.46, RH * .55, .4], [0, 1.2, 0], .03);
    for (const [dx, dz, sc, c] of [[.62, .2, .3, '#8e8272'], [-.58, -.24, .26, '#a09484'], [.38, -.52, .22, '#85796a'], [-.46, .46, .24, '#99907c'], [.74, -.22, .17, '#a99c86'], [-.2, .62, .18, '#8e8272']])
      b.add(G.ico0, c, [ROCK[0] + dx, y + sc * .3, ROCK[1] + dz], [sc, sc * .7, sc * .9], [dx * 3, dz * 3, 0], .05);
    ca.add(meshOf(b)); }
  const lordS = shaft(5.2, .24, .8, [1, .84, .5], .9, .22); lordS.position.set(ROCK[0], ROCKY + RH - .02, ROCK[1]); lordS.visible = false; g.add(lordS);
  const lordG = spriteGlow(ROCK[0], ROCKY + RH + 1.1, ROCK[1], 2.0, 0xffd890, 0); lordG.visible = false; g.add(lordG);
  // ---- the dark bank of cloud at the end of the short road (cinematic interpretation of 13:17: war is only hinted at; nobody is shown)
  const WARP = [11.0, -3.2], WARY = hC(WARP[0], WARP[1]), warG = new THREE.Group(); warG.position.set(WARP[0], WARY + .15, WARP[1]); warG.visible = false; g.add(warG);
  { const rr = rng(6410), cols = ['#4a4a5e', '#3a3a50', '#55556a', '#444458'];
    for (let k = 0; k < 9; k++) { const an = k / 9 * TAU + rr(), d = k < 3 ? .2 : .75 + rr() * .5, sc = k < 3 ? 1.0 : .62 + rr() * .3, b = new GB(rr); b.add(G.ico1, cols[k % 4], [0, 0, 0], [sc * 1.15, sc * .62, sc * .95], [rr() * 3, rr() * 3, 0], .04);
      const m = new THREE.Mesh(b.build(), lam); m.position.set(Math.cos(an) * d, .35 + (k < 3 ? k * .45 : rr() * .55), Math.sin(an) * d); warG.add(m); } }
  const warS = spriteGlow(WARP[0], WARY + .6, WARP[1], 3.6, 0xb8452c, 0); warS.visible = false; g.add(warS);
  // ---- Etham, on the edge of the wilderness (13:20): tents on the north and the south side of the place where the people stand, three fires at night
  const ETC = [[8.2, 3.05, '#cdb48c', .3], [9.2, 2.85, '#c2a67a', -.2], [10.2, 3.15, '#d4c29c', .5], [8.3, 6.0, '#b8946a', .1], [9.3, 6.25, '#d9c8a4', -.3], [10.3, 6.0, '#c2a67a', .4]];
  const ETM = ETC.map(([x, z, c, ry], i) => { const m = tentMesh(rng(6420 + i), c, .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.castShadow = true; m.visible = false; ca.add(m); return m; });
  const mkFireP = (x, z, big, sd) => { const y = hC(x, z), bb = new GB(rng(sd)); for (let k = 0; k < 6; k++) { const an = k * 1.047 + .3; bb.add(G.ico0, '#6a5e52', [Math.cos(an) * .12 * big, .02, Math.sin(an) * .12 * big], [.04 * big, .032 * big, .04 * big], [k, an, 0], .03); }
    const m = meshOf(bb); m.position.set(x, y, z); ca.add(m);
    const gl = new THREE.Group(); gl.position.set(x, y, z); gl.visible = false; g.add(gl);
    const fb = new GB(rng(sd + 1)); fb.add(G.cone6, '#ff8a2a', [0, .02, 0], [.07 * big, .2 * big, .07 * big], [0, 0, 0], .06); fb.add(G.cone5, '#ffc040', [.015, .03, .01], [.045 * big, .2 * big, .045 * big], [0, .4, 0], .05);
    gl.add(new THREE.Mesh(fb.build(), new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false })));
    const sp = spriteGlow(x, y + .22 * big, z, .9 * big, 0xff9a48, 0), sp2 = spriteGlow(x, y + .2 * big, z, .28 * big, 0xfff0c0, 0); sp.visible = sp2.visible = false; g.add(sp, sp2);
    return { gl, s: sp, s2: sp2, x, y, z }; };
  const EFIRES = [mkFireP(8.7, 3.65, 1.0, 6430), mkFireP(10.0, 3.6, .9, 6432), mkFireP(9.2, 5.75, 1.0, 6434)];
  // ---- the two pillars (13:21-22): the pillar of cloud by day, the pillar of fire by night, at the same place before the people (cinematic interpretation of their shape)
  const PIL = [11.45, 4.7], PILY = hC(PIL[0], PIL[1]);
  const cloudP = new THREE.Group(); cloudP.position.set(PIL[0], PILY - .02, PIL[1]); cloudP.visible = false; g.add(cloudP);
  const cpM = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x8a8272 }), cpPuffs = [];
  { const rr = rng(6440), cols = ['#e8e4da', '#d6d2c8', '#f2eee6', '#dcd8ce'];
    for (let k = 0; k < 12; k++) { const u = k / 11, r = (.36 - .06 * Math.sin(u * 3.1)) * (.85 + .3 * rr()), b = new GB(rr); b.add(G.ico1, cols[k % 4], [0, 0, 0], [r, r * .8, r], [rr() * 3, rr() * 3, 0], .03);
      const m = new THREE.Mesh(b.build(), cpM); m.userData = { x: (rr() - .5) * .1, z: (rr() - .5) * .1, y: .16 + k * .26 }; m.position.set(m.userData.x, m.userData.y, m.userData.z); cloudP.add(m); cpPuffs.push(m); } }
  const cloudSh = shaft(3.4, .5, .62, [1, .95, .82], .5, .3); cloudSh.position.set(PIL[0], PILY - .02, PIL[1]); cloudSh.visible = false; g.add(cloudSh);
  const cloudG = spriteGlow(PIL[0], PILY + 1.5, PIL[1], 3.0, 0xfff0d0, 0); cloudG.visible = false; g.add(cloudG);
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
  // ---- the chest of the bones of Joseph (13:19), carried on two poles by two men (cinematic interpretation of how)
  const chestG = new THREE.Group(); { const b = new GB(rng(6460));
    b.box('#6a4a2a', [0, .1, 0], [.2, .14, .4], [0, 0, 0], .01); b.box('#7a5632', [0, .19, 0], [.22, .04, .42], [0, 0, 0], .01);
    b.box('#c8a048', [0, .12, .12], [.215, .15, .025], [0, 0, 0], .004); b.box('#c8a048', [0, .12, -.12], [.215, .15, .025], [0, 0, 0], .004); b.box('#d8b058', [0, .212, 0], [.05, .012, .43], [0, 0, 0], .003);
    for (const sx of [-.13, .13]) b.box('#5a3a22', [sx, .02, 0], [.025, .025, 1.2], [0, 0, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; chestG.add(m); chestG.visible = false; g.add(chestG); }
  const aRs = k => k > .001 ? { a1x: -2.9 * k, a1z: .25 * k } : {};                                  // one hand raised
  const polyAt = (P, d) => { const out = [P[0]]; let acc = 0; for (let i = 1; i < P.length; i++) { const l = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); if (acc + l >= d - 1e-6) { const u = (d - acc) / l; out.push([lerp(P[i - 1][0], P[i][0], u), lerp(P[i - 1][1], P[i][1], u)]); return out; } out.push(P[i]); acc += l; } return out; };
  const plen = P => { let q = 0; for (let i = 1; i < P.length; i++) q += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); return q; };
  const CP = [[5.6, 1.5], [6.5, 2.3], [7.5, 3.3], [8.4, 4.0], [9.1, 4.4]];
  const CU = (() => { const dx = CP[1][0] - CP[0][0], dz = CP[1][1] - CP[0][1], l = Math.hypot(dx, dz); return [dx / l, dz / l]; })(), CR0 = [CP[0][0] - 1.2 * CU[0], CP[0][1] - 1.2 * CU[1]];
  const CHF = (() => { const r = route(36.0, CP[0]); for (let i = 1; i < CP.length; i++) r.go(.64, CP[i]); return r.keys; })();
  const CHR = (() => { const P = polyAt([CR0, ...CP], plen(CP)), r = route(36.0, P[0]); for (let i = 1; i < P.length; i++) r.go(.64, P[i]); return r.keys; })();
"""

EXOPROPS = r"""  const exoProps = t => {
    const sid = SID, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    fLush.visible = false; fDry.visible = true;
    // the family's house of Goshen, lifted open for the five shots of the table; the south row of houses is not drawn
    const inH = HEROIN.includes(sid);
    HOUSES.forEach((h, k) => { const cut = k === 0 && inH; h.grp.visible = inH && k < 3; h.front.visible = !cut; h.roof.visible = !cut; h.door.visible = !cut; h.door.rotation.y = 1.7; h.mL.visible = h.mR.visible = h.mT.visible = false; h.dgl.visible = false; });
    { const k = smooth(14.2, 14.8, t) * (1 - smooth(26.6, 27.0, t)); homeL.intensity = 1.9 * k * fl; lampS.material.opacity = .5 * k * fl; lampS2.material.opacity = .55 * k * fl; lampS.visible = lampS2.visible = k > .01; }
    mealG.visible = t > 14.3 && t < 27.2; roastG.visible = false; packG.visible = false; basinG.visible = false; hyss.visible = false;
    hold(MO, 1, stMo, [.04, 1, 0], t < 14.7 || t >= 27.0);
    // the rock of Moses: the light of the LORD falls on it (13:1)
    { const k = ON(t, .2, 1.4, 6.6, 8.2); lordS.material.opacity = .5 * k * (.95 + .05 * Math.sin(t * 2.1)); lordS.visible = k > .01; lordG.material.opacity = .3 * k; lordG.visible = k > .01; laneL.position.set(ROCK[0] + .05, ROCKY + 1.5, ROCK[1] + .15); laneL.intensity = 1.7 * k; }
    // the firelight on the face of Moses at the front of the camp (13:21)
    if (sid === 'face') { const kq = smooth(55.5, 55.9, t) * (1 - smooth(56.9, 57.1, t)); laneL.position.set(10.98, hC(10.5, 4.7) + .95, 4.62); laneL.intensity = 1.7 * kq * fl; }
    // the dark bank of cloud at the end of the short road
    { const k = ON(t, 28.4, 30.0, 33.6, 34.5); warG.visible = k > .01; warG.scale.setScalar(Math.max(.01, k)); warS.visible = k > .01; warS.material.opacity = .22 * k * (.92 + .08 * Math.sin(t * 1.7)); }
    // the camp of Etham rises (13:20)
    ETM.forEach((m, i) => { const k = smooth(42.6 + .25 * i, 44.0 + .25 * i, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
    // the pillar of cloud by day (13:21)
    { const kc = sid === 'cloud' ? smooth(47.6, 49.6, t) : 0, on = kc > .01; cloudP.visible = on; cloudSh.visible = on; cloudG.visible = on;
      if (on) { cloudP.scale.set(1, Math.max(.05, kc), 1); cpPuffs.forEach((m, i) => { const u = m.userData; m.position.set(u.x + .05 * Math.sin(t * .9 + i * 1.7), u.y, u.z + .05 * Math.cos(t * .8 + i * 1.3)); const sc = 1 + .05 * Math.sin(t * 1.3 + i); m.scale.set(sc, sc, sc); }); cloudSh.scale.set(1, Math.max(.05, kc), 1); cloudSh.material.opacity = .5 * kc; cloudG.material.opacity = .4 * kc; } }
    // the pillar of fire by night (13:21), the fires of the camp
    { const nt = NIGHTSID.includes(sid), kf = nt ? smooth(51.8, 53.2, t) : 0, on = kf > .01, kk = nt ? smooth(51.8, 52.6, t) : 0;
      fireP.visible = on; fireSh.visible = on; fireH1.visible = fireH2.visible = fireH3.visible = on; fpool.visible = on;
      if (on) { fireP.scale.set(1 + .03 * Math.sin(t * 9), Math.max(.05, kf) * (1 + .05 * Math.sin(t * 7.3) + .03 * Math.sin(t * 17)), 1 + .03 * Math.sin(t * 8.1));
        FPL.forEach((m, i) => { m.rotation.y = t * (.5 + .3 * i); m.scale.set(1 + .07 * Math.sin(t * 5 + i), 1 + .08 * Math.sin(t * 6.3 + i * 2), 1 + .07 * Math.cos(t * 5.5 + i)); });
        fireSh.scale.set(1, Math.max(.05, kf), 1); fireSh.material.opacity = .6 * kf * fl; fireH1.material.opacity = .5 * kf * fl; fireH2.material.opacity = .4 * kf * fl; fireH3.material.opacity = .35 * kf * fl; fpool.material.opacity = .5 * kf * fl; }
      torchL[0].position.set(PIL[0] - .3, PILY + 1.3, PIL[1]); torchL[0].intensity = 5 * kf * fl; hallL[1].position.set(PIL[0] - .5, PILY + 2.4, PIL[1]); hallL[1].intensity = 3 * kf * fl;
      [torchL[1], gateL, hallL[0]].forEach((l, i) => { const f = EFIRES[i]; l.position.set(f.x, f.y + .5, f.z); l.intensity = 1.6 * kk * (fl + .05 * i); });
      EFIRES.forEach((f, i) => { const o = kk > .01; f.gl.visible = o; f.s.visible = f.s2.visible = o; if (o) { f.gl.scale.set(1 + .12 * Math.sin(t * 11 + i), .85 + .3 * Math.abs(Math.sin(t * 9 + i * 2)), 1 + .1 * Math.cos(t * 10 + i)); f.s.material.opacity = .8 * kk * (fl + .05 * i); f.s2.material.opacity = .9 * kk * fl; } }); }
    // the chest of the bones of Joseph rides between its two bearers
    { const on = t >= 27.0 && t < 60.7, fp = kp(t, CHF), rp = kp(t, CHR); chestG.visible = on;
      if (on) { const mx = (fp.x + rp.x) / 2, mz = (fp.z + rp.z) / 2; chestG.position.set(mx, gAt(mx, mz) - .02 + .36 + (fp.mv ? .012 * Math.abs(Math.sin(t * 8.8)) : 0), mz); chestG.rotation.y = Math.atan2(fp.x - rp.x, fp.z - rp.z); } }
  };
"""

ACTS = r"""
  // ================================ the acts
  const HS_ = 0;   // heading south
  const CHF_ID = HB[2], CHR_ID = HB[5];
  // the people: the children first, then the women, the men and the men of the families; the same people at the rock, at the fork and on the road
  const CROWD = [...KID, ...WIV, ...VQ, ...HB.filter(f => f !== CHF_ID && f !== CHR_ID)];   // 5 + 4 + 8 + 12 = 29
  const ROWS = [[1.05, 4], [1.55, 6], [2.05, 7], [2.55, 7], [3.05, 5]];
  const P1 = []; ROWS.forEach(([R_, n], r) => { for (let j = 0; j < n; j++) P1.push(ringAt(ROCK, R_, 128 + 104 * (j + .5) / n + (r % 2 ? 5 : -5))); });
  const P2 = CROWD.map((f, i) => { const col = Math.floor(i / 5), row = i % 5, x = 4.05 - col * .42 + ((i * 5) % 3 - 1) * .05; return [x, roadZ(x) + (row - 2) * .33 - .05 + ((i * 3) % 4 - 1.5) * .03]; });
  const FIN = CROWD.map((f, i) => [8.75 + (i % 6) * .28 + ((i * 7) % 3 - 1) * .04, 3.95 + Math.floor(i / 6) * .34 + ((i * 5) % 3 - 1) * .03]);
  FIN[0] = [10.05, 4.25];   // the child who asked at the table (13:8) stands in front, to see the pillar
  const WALK = (r, v, off, dest) => r.go(v, [5.6, 1.25 + off]).go(v, [6.5, 2.25 + off]).go(v, [7.5, 3.25 + off]).go(v, [8.35, 3.95 + off * .5]).go(v, dest);
  // ---- Moses on the rock: the LORD speaks to him (13:1-2); he speaks to the people (13:3); at the fork (13:17) he stands there; then he leads (13:18)
  still(MO, ROCK, 0, 7.6, { y: () => RH, face: () => -.85, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.35 * ON(tt, .6, 1.4, 3.0, 3.6)), aO(.35 * ON(tt, 4.6, 5.2, 6.4, 7.0))) });
  still(MO, ROCK, 7.5, 14.7, { y: () => RH, face: () => -1.45, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aO(.55 * ON(tt, 9.3, 9.8, 10.8, 11.3)), aE(.4 * ON(tt, 11.4, 11.9, 12.5, 12.9)), aOne(.9 * ON(tt, 12.9, 13.4, 14.0, 14.5))) });
  still(MO, ROCK, 27.0, 34.4, { y: () => RH, face: tt => aLerp(2.0, .85, smooth(33.4, 34.3, tt)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aP(.8 * ON(tt, 29.1, 29.7, 31.3, 31.9)), aF(.3 * ON(tt, 32.2, 32.8, 33.6, 34.1))) });
  const MR = route(34.4, ROCK).go(.6, [5.15, .5]).go(.8, [5.6, 1.2]).go(.8, [6.5, 2.2]).go(.8, [7.5, 3.2]).go(.8, [8.4, 3.95]).go(.8, [9.5, 4.45]).go(.7, [10.5, 4.7]);
  act(MO, MR.keys, { show: W_(34.4, 60.7), sp: 8.6, y: tt => RH * (1 - smooth(34.4, 35.1, tt)), ex: tt => mixA({ lx: .03 * (1 - smooth(44.5, 45.2, tt)) + .015 }, aF(.35 * smooth(46, 47, tt))) });
  // ---- the people at the rock (13:3-10), the same people at the fork (13:17), then on the wilderness road (13:18) and at Etham (13:20)
  CROWD.forEach((f, i) => { const col = Math.floor(i / 5), row = i % 5, kid = KID.includes(f), v = (kid ? .74 : .78) + ((i * 3) % 5) * .012, off = (row - 2) * .3, t0 = 35.6 + col * .3 + row * .05;
    still(f, P1[i], 0, 14.7, { face: () => faceTo(P1[i], ROCK), ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1 + i) }, i % 3 === 0 ? aF(.3) : {}) });
    const r = WALK(route(t0, P2[i]), v, off, FIN[i]);
    act(f, r.keys, { show: W_(27.0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, ex: tt => mixA({ lx: tt < 44 ? .035 : .012 }) }); });
  // ---- the two bearers of the chest of Joseph's bones (13:19)
  act(CHF_ID, CHF, { show: W_(27.0, 60.7), sp: 7.2, ex: () => mixA({ a0x: -.55, a1x: -.55, lx: .02 }) });
  act(CHR_ID, CHR, { show: W_(27.0, 60.7), sp: 7.2, ex: () => mixA({ a0x: -.55, a1x: -.55, lx: .02 }) });
  // ---- the flock at the assembly: the firstborn of the animals (13:2)
  [['sh', 1.3, .15], ['sh', 1.0, -.55], ['go', 1.45, -1.3], ['ox', 1.75, .95], ['sh', .85, -1.85], ['go', 1.9, -1.95], ['sh', 1.55, 1.7]]
    .forEach(([k, x, z], i) => addAn(mkAn(k, 6500 + i), [[0, x, z, 'L']], { sc: k === 'ox' ? .55 : .5, show: SH([0, 14.7]), hd: HE + ((i * 3) % 5 - 2) * .15 }));
  // ---- the family at its table in Goshen (13:6-9): the bread, the child who asks, the father who tells, the sign on the hand, the reminder on the forehead
  still(HB[3], [-4.85, 2.62], 14.7, 27.0, { face: () => HS_ + .15, ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1) }, aF(.35 * ON(tt, 15.0, 15.6, 21.0, 21.6))) });
  still(WIV[1], [-4.4, 2.6], 14.7, 27.0, { face: tt => HS_ - .2 * ON(tt, 17.8, 18.3, 19.2, 19.7), ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.2 + 1) }, aE(.4 * ON(tt, 15.5, 16.0, 16.9, 17.4))) });
  still(KID[1], [-3.98, 2.64], 14.7, 27.0, { face: () => HS_ - .25, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3 + 2) }, aF(.3)) });
  still(HB[0], [-3.7, 3.05], 14.7, 27.0, { face: tt => aLerp(HW, -.75, smooth(21.4, 22.0, tt)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 3) }, aOne(.55 * ON(tt, 15.2, 15.7, 16.9, 17.4)), aO(.5 * ON(tt, 19.6, 20.1, 21.0, 21.5)), aRs(.9 * ON(tt, 22.6, 23.1, 23.8, 24.2)), aRs(.9 * ON(tt, 24.6, 25.1, 26.2, 26.8))) });
  still(KID[0], [-5.08, 3.0], 14.7, 27.0, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3 + 4) }, aOne(.45 * ON(tt, 17.9, 18.3, 18.9, 19.3))) });

"""

new = PLACES + "\n" + HEAD + NEWOBJ + "\n" + EXOPROPS + MID + ACTS
s = s[:a0] + new + s[b0:]
# ---- update(): the comment, the lights
s = rep(s, "    // ---- Exodus 12\n    thr.visible = false; exoProps(t);", "    // ---- Exodus 13\n    thr.visible = false; exoProps(t);")
# ---- the light presets
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...NIGHT)", "Dk(90, ...NIGHT)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#0a1030', '#2a3a6c']]", "[90, ['#0a1030', '#2a3a6c']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world63.js', 'w').write(s)
print('world63.js', len(s))
