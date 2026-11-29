#!/usr/bin/env python3
# Derives g11/src/world52.js from world51.js (the same floating country, Goshen tents, the court, the brick yard, the river), replacing the Exodus 1 acts with the Exodus 2 acts:
# the hidden baby, the papyrus basket sealed with pitch, the reeds of the Nile, the sister, Pharaoh's daughter and her maids, the Hebrew nurse, the boy brought to the portico,
# the grown Moses at the brick yard, the Egyptian struck down and hidden in the sand, the two quarrelling Hebrews, the court, the flight east, the groaning camp and the night.
S = '/home/claude/g11/src/'
s = open(S + 'world51.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[4].startswith('// The Egyptians are those of Genesis 47') and L[5].startswith('import'), L[4][:60]
hdr = ["// Episode 52: Exodus 2 (NRSV-CE). A Levite woman bore a son, saw that he was fine, and hid him three months (2:1-2). When she could hide him no longer she took a papyrus basket, daubed it with bitumen and pitch, put the child in it and set it among the reeds on the bank of the Nile (2:3). His sister stood at a distance to know what would be done to him (2:4).",
 "// Pharaoh's daughter came down to bathe at the Nile, her attendants walking beside the river; she saw the basket among the reeds and sent her maid to bring it (2:5). She opened it and saw the child, a boy crying; she took pity on him and said 'This must be one of the Hebrews' children' (2:6). His sister asked whether she should call a Hebrew nurse; she said 'Yes'; the girl called the child's mother, who nursed him for wages (2:7-9).",
 "// When the child grew she brought him to Pharaoh's daughter, who took him as her son and named him Moses, 'because I drew him out of the water' (2:10). When Moses had grown he went out to his people and saw an Egyptian beating a Hebrew; he looked this way and that, saw no one, killed the Egyptian and hid him in the sand (2:11-12). Next day two Hebrews were fighting; 'Who made you a ruler and judge over us?' (2:13-14). Pharaoh heard of it and sought to kill Moses; Moses fled (2:15). Omitted: Midian, the well, Jethro and his daughters, Zipporah, Gershom (2:15b-22).",
 "// Then the Israelites groaned under their slavery and cried out; their cry for help rose up to God (2:23). God heard their groaning and remembered his covenant with Abraham, Isaac and Jacob (2:24-25 kept as 2:24). Omitted: the king of Egypt's death (2:23a).",
 "// Cinematic interpretation (Scripture gives none of these): the dawn at the tent, an Egyptian officer passing on the road, the wet bank and its reed clump, the shape of the basket, the Nile reeds, the number and clothing of the maids, where the portico is, the brick yard and the sand mound, the lit tents and the shaft of light over the camp. The mother, the sister and Pharaoh's daughter are unnamed in Exodus 2; they are named nowhere on screen."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per shot
B = [0.0, 3.5, 9.0, 12.2, 16.9, 20.0, 23.9, 26.7, 29.4, 32.8, 35.2, 38.4, 41.3, 45.2, 46.8, 48.9, 51.1, 53.9, 60.6]
RUNS = [(0.0, 3.5, 'DAWN'), (3.5, 9.0, 'MORN'), (9.0, 16.9, 'GOLD'), (16.9, 20.0, 'DRY'), (20.0, 26.7, 'GOLD'), (26.7, 29.4, 'HAZE'), (29.4, 35.2, 'GOLD'), (35.2, 38.4, 'DRY'), (38.4, 41.3, 'COLD'), (41.3, 45.2, 'HAZE'), (45.2, 46.8, 'COLD'), (46.8, 51.1, 'SUNSET'), (51.1, 53.9, 'DUSK'), (53.9, 60.6, 'NIGHT')]
CL = {'DAWN': '#b8a0b8', 'MORN': '#e0c0b0', 'GOLD': '#e8d0ac', 'DRY': '#e8d8b8', 'HAZE': '#d8c4a8', 'COLD': '#c8c0b8', 'SUNSET': '#e8a078', 'DUSK': '#6a5a80', 'NIGHT': '#58507a'}
CE = {'DAWN': '#5a4a60', 'MORN': '#6a5450', 'GOLD': '#6a5c4a', 'DRY': '#6a5c4a', 'HAZE': '#6a5c4a', 'COLD': '#6a5c4a', 'SUNSET': '#5a4444', 'DUSK': '#3a3450', 'NIGHT': '#2e2a48'}
BGG = {'DAWN': ['#5a6aa8', '#f0b890'], 'MORN': ['#7a80c0', '#f6c098'], 'GOLD': ['#5a86c4', '#f6c890'], 'DRY': ['#7aa0c8', '#f4d8a8'], 'HAZE': ['#8a98b8', '#d8c8b0'], 'COLD': ['#7a88aa', '#d0c0b0'], 'SUNSET': ['#3a56a4', '#f08a62'], 'DUSK': ['#141e4c', '#6a4a70'], 'NIGHT': ['#0e1640', '#4a3a68']}
s = rep(s, "const nightF = t => Math.min(.5, .5 * ON(t, 39.9, 40.4, 43.2, 43.5) + .5 * ON(t, 56.5, 57.5, 60.0, 60.6));",
        "const nightF = t => Math.min(.5, .3 * ON(t, -1.0, 0.0, 2.0, 3.5) + .5 * ON(t, 52.7, 56.0, 60.0, 60.6));")
i = s.index("  const CLOUD = [[0, '#b8a0b8']"); j = s.index("  const colAt = ")   # each run holds its preset from its start to .1 s before its end, so a switch happens inside the .1 s overlap of two shots
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    a0 = a
    cloud_keys += ["[%s, '%s']" % (a0, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a0, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a0, p), "Dk(%s, ...%s)" % (round(b - .1, 2), p)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a0, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

NEW = r"""  // ---- Exodus 2 (2:1-25)
  const HS = 0;
  const HIDEQ = ['pity', 'adopt'];   // shots in which a figure standing between the camera and the subject is not drawn
  const faceTo = (p, c) => headZ(c[0] - p[0], c[1] - p[1]);
  const ringAt = (c, R, th) => [c[0] + R * Math.cos(th * Math.PI / 180), c[1] + R * Math.sin(th * Math.PI / 180)];
  const SHP = [];
  [[-3.0, 7.0], [-2.6, 6.8], [-2.2, 7.0], [-2.9, 7.4], [-2.4, 7.4], [-2.0, 7.3], [-2.7, 7.7]].forEach((p, i) => { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const r = route(0, p); for (let k = 0; k < 8; k++) { const a = i * 1.7 + k * 2.1; r.go(.07, [p[0] + .25 * Math.cos(a), p[1] + .2 * Math.sin(a)]); r.wait(r.keys[r.keys.length - 1][0] + 3.5 + (i % 3)); }
    SHP.push({ s: sh, keys: r.keys, i, sc: .6, ap: 0, show: () => true }); });

  // ---- the people of Exodus 2: the king (the king of Exodus 1), the Hebrews of the yard (HB) and of the camp (HC), the mother, her daughter, Pharaoh's daughter and her maids, Moses
  const kg = person(rng(5100), { pants: '#efe6d0', top: '#f2ead6', skin: '#a8714a', hair: '#0e0a08', cloth: '#8a2a22', mantle: '#4a1e1a', sash: '#d8b048', seed: 5100 }, .52);
  { const b = new GB(rng(5101)); b.box('#d8aa48', [0, 1.12, 0], [.25, .06, .25], [0, 0, 0], .008); b.box('#e8c458', [0, 1.17, .125], [.035, .09, .035], [0, 0, 0], .004); b.box('#d8aa48', [0, 1.16, -.125], [.22, .05, .02], [0, 0, 0], .004); b.box('#f0f0f0', [0, 1.24, 0], [.07, .1, .07], [0, 0, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; kg.group.add(m); }
  g.add(kg.group);
  const TOPS = ['#8a6a4a', '#6a7a5a', '#a07850', '#7a6a8a', '#8a5a4a', '#5a7a8a', '#9a8a5a', '#7a5a3a', '#a8564a', '#4a7a8a', '#8a6a9a', '#b8944a'], SK = ['#c58c60', '#b98a62', '#a8714a', '#c58c60', '#9a6a44'];
  const mkHeb = (sd, i, w) => person(rng(sd), { pants: w ? '#e8dcc0' : (i % 2 ? '#d8ccb0' : '#e0d4b8'), top: TOPS[i % TOPS.length], skin: SK[(i + 2) % SK.length], hair: '#241610', long: w, beard: !w && i % 3 === 0 ? '#2a1a10' : null, cloth: (w || i % 5 === 0) ? ['#efe6d0', '#d8c9a8', '#e8dcc0'][i % 3] : undefined, sash: '#6a4a2a', seed: sd }, w ? .4 : .41 + .015 * (i % 3));
  const HB = []; for (let i = 0; i < 16; i++) HB.push(mkHeb(5200 + i, i, i >= 13));
  const HC = []; for (let i = 0; i < 22; i++) HC.push(mkHeb(5240 + i, i + 3, i >= 17));
  const ML = person(rng(5520), { pants: '#e8dcc0', top: '#b8643f', skin: '#b98a62', hair: '#1e1208', long: true, cloth: '#efe6d0', sash: '#8a6a3a', seed: 5520 }, .42);
  const SIS = person(rng(5530), { pants: '#e8dcc0', top: '#4a7a8a', skin: '#b98a62', hair: '#1e1208', long: true, sash: '#c9a15a', seed: 5530 }, .29);
  const PD = person(rng(5501), { pants: '#f4efe0', top: '#f6f0e2', skin: '#c58c60', hair: '#14100c', long: true, cloth: '#3a6aa8', sash: '#d8b048', seed: 5501 }, .43);
  { const b = new GB(rng(5503)); b.box('#d8aa48', [0, 1.1, 0], [.23, .035, .23], [0, 0, 0], .006); b.box('#e8c458', [0, 1.14, .115], [.03, .05, .03], [0, 0, 0], .003); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; PD.group.add(m); }
  const MD = [[5510, '#8a6a9a', '#c58c60'], [5511, '#6a8a6a', '#b98a62'], [5512, '#b8944a', '#a8714a']].map(([sd, top, skin]) => person(rng(sd), { pants: '#efe6d0', top, skin, hair: '#1a1008', long: true, cloth: '#efe6d0', sash: '#c9a15a', seed: sd }, .4));
  const MO = person(rng(5601), { pants: '#f2ead6', top: '#e8dcc0', skin: '#c08a5e', hair: '#1a1008', beard: '#2a1a10', cloth: '#3a5a8a', sash: '#d8b048', seed: 5601 }, .47);
  const MC = person(rng(5602), { pants: '#efe6d0', top: '#efe6d0', skin: '#c08a5e', hair: '#1a1008', sash: '#d8b048', seed: 5602 }, .21);
  g.add(...HB.map(o => o.group), ...HC.map(o => o.group), ML.group, SIS.group, PD.group, ...MD.map(o => o.group), MO.group, MC.group);
  const mkLoad = sd => { const b = new GB(rng(sd)); b.box('#c4925f', [0, 0, 0], [.3, .1, .2], [0, 0, 0], .01); b.box('#b8854f', [0, .09, 0], [.27, .08, .18], [0, .1, 0], .01); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(0, .9, .4); m.visible = false; return m; };
  const mkStaff = () => { const b = new GB(rng(5410)); b.box('#6b4a2c', [0, .52, 0], [.035, 1.05, .035], [0, 0, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.position.set(.3, 0, .1); return m; };
  [VQ[0], VQ[1], VQ[2], VQ[3], VQ[4], ofc].forEach(f => f.group.add(mkStaff()));

  // ---- the basket, the baby, the pitch pot, the papyrus, the reeds, the sand
  const BKS = [-3.4, 3.55], BKT = [-.55, 3.05], BKP2 = [-.7, 2.5], PIN = [-3.0, 3.9], PDP = [-1.0, 2.0], MND = [6.0, 1.22];
  const mkBask = (k, sd, pale) => { const b = new GB(rng(sd)), c1 = pale ? '#b8a468' : '#3a2c1c', c2 = pale ? '#c8b478' : '#4a3a26';
    b.box(c1, [0, .03 * k, 0], [.2 * k, .06 * k, .13 * k], [0, 0, 0], .004 * k); b.box(c2, [0, .064 * k, 0], [.215 * k, .014 * k, .145 * k], [0, 0, 0], .003 * k);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; return m; };
  const mkBaby = (k, sd) => { const b = new GB(rng(sd));
    b.box('#efe6d0', [0, 0, 0], [.13 * k, .05 * k, .06 * k], [0, 0, 0], .003 * k); b.box('#c8452e', [.01 * k, .027 * k, 0], [.06 * k, .012 * k, .065 * k], [0, 0, 0], .002 * k); b.box('#c8966c', [-.075 * k, .008 * k, 0], [.05 * k, .05 * k, .05 * k], [0, 0, 0], .002 * k);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; return m; };
  const bkP = mkBask(1, 5701, true), bkD = mkBask(1, 5702, false), bkW = mkBask(1, 5703, false), bkC = mkBask(1 / .42, 5704, false), bkM = mkBask(1 / .4, 5705, false);
  const bW = mkBaby(1, 5711), bC = mkBaby(1 / .42, 5712), bM = mkBaby(1 / .4, 5713), bdlC = mkBaby(1 / .42, 5714), bdlW = mkBaby(1, 5715);
  bW.position.y = .06; bkW.add(bW); bC.position.y = .06 / .42; bkC.add(bC); bM.position.y = .06 / .4; bkM.add(bM);
  bkC.position.set(0, .62, .5); ML.group.add(bkC); bkM.position.set(0, .62, .5); MD[0].group.add(bkM);
  bdlC.position.set(0, .66, .4); bdlC.rotation.y = Math.PI / 2; ML.group.add(bdlC); bdlC.visible = false;
  g.add(bkP, bkD, bkW, bdlW); bdlW.visible = false;
  let potG = null;
  { const b = new GB(rng(5720)), x = -3.2, z = 3.95, y = hC(x, z);
    b.add(G.cyl6, '#2a2018', [x, y + .035, z], [.06, .07, .06], [0, 0, 0], .004); b.box('#0e0a08', [x, y + .072, z], [.05, .006, .05], [0, 0, 0], .001); b.box('#6a4a2c', [x + .05, y + .06, z + .02], [.012, .09, .012], [.3, 0, .8], .001);
    for (let k = 0; k < 7; k++) { const a = -.5 + k * .1, px = -3.85 + .02 * k, pz = 3.7 + .035 * k, py = hC(px, pz); b.box(['#a8b060', '#98a454', '#b4b868'][k % 3], [px, py + .014, pz], [.42, .014, .014], [0, a, 0], .003); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; g.add(m); potG = m; }
  { const b = new GB(rng(5710)), rr = rng(5711);
    for (let k = 0; k < 54; k++) { const a = rr() * TAU, d = .15 + rr() * .5, x = BKT[0] + d * Math.cos(a), z = BKT[1] + d * Math.sin(a) * .9, y = Math.max(hC(x, z), WL), h = .34 + rr() * .32;
      b.add(G.cone5, pk(rr, ['#7a8a4a', '#8a9a52', '#6e8044', '#96a05c']), [x, y + h * .5, z], [.024, h, .024], [(rr() - .5) * .3, 0, (rr() - .5) * .3], .03); }
    ca.add(meshOf(b)); }
  const mound = (() => { const b = new GB(rng(5730)); b.add(G.ico1, '#d8c068', [0, .02, 0], [.42, .12, .26], [0, .3, 0], .02); b.add(G.ico1, '#c8b058', [.12, .01, -.1], [.2, .07, .16], [0, 1, 0], .02);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(MND[0], hC(MND[0], MND[1]), MND[1]); m.visible = false; g.add(m); return m; })();

  // ---- the camp's tents, all standing (the camp of Exodus 1), their doorways lit at night
  const EXT = [[-1.0, 5.4, .72, '#d4c29c', .1], [-2.3, 4.9, .7, '#b8946a', -.3], [-4.5, 6.8, .72, '#cdb48c', .2], [-7.2, 4.4, .7, '#d9c8a4', -.2], [-.7, 3.0, .7, '#c2a67a', .3], [-6.7, 6.6, .7, '#c2a67a', .3], [-5.2, 2.2, .65, '#d4c29c', .4], [-1.6, 6.9, .68, '#cdb48c', -.1],
    [-.6, 4.6, .7, '#cdb48c', .2], [-7.6, 5.6, .68, '#d4c29c', -.3], [-4.0, 7.5, .7, '#b8946a', .1], [-2.8, 5.0, .65, '#d9c8a4', -.2], [-6.3, 7.4, .66, '#c2a67a', .3], [-.4, 6.2, .66, '#d4c29c', .2]];
  EXT.forEach(([x, z, sc, c, ry], i) => { const m = tentMesh(rng(1350 + i), c, sc); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.castShadow = true; ca.add(m); tentObjs.push({ m, ap: 0, s: sc }); });
  for (const [cx, cz, cr] of [[6.6, 2.8, 2.7]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const TA = [...TENTS48, ...EXT];
  // tents that would stand inside a place where the story happens (the hiding place, the bank, the reeds) are left out of this episode
  const ACTZ = [[-3.4, 3.55], [-3.0, 3.9], [-3.25, 3.1], [-.55, 3.05], [-.7, 2.5], [-1.0, 2.0], [-1.45, 3.1], [-1.0, 3.15], [-1.25, 2.3], [-1.05, 2.5], [-2.65, 3.2], [-3.4, 3.2]];
  TA.forEach(([x, z, ts], i) => { tentObjs[i].s = ts; if (ACTZ.some(([ax, az]) => Math.hypot(x - ax, z - az) < 1.2 * ts + .45)) tentObjs[i].dead = true; });
  // a tent standing between the camera and its target is hidden for that shot (as the trees are)
  const camHide = (camera, px0, py0, pz0, rad) => { if (!camera || !camera.userData || !camera.userData.T) return false; const C = camera.position, Tt = camera.userData.T, vx = Tt[0] - C.x, vy = Tt[1] - C.y, vz = Tt[2] - C.z, l2 = vx * vx + vy * vy + vz * vz, hw = (camera.userData.W || 4) / 2, px = px0 - C.x, py = py0 - C.y, pz = pz0 - C.z, u = (px * vx + py * vy + pz * vz) / l2;
    if (!(u > 0 && u < .96)) return false; const dx = px - u * vx, dy = py - u * vy, dz = pz - u * vz; return Math.hypot(dx, dy, dz) < rad + .38 * hw * u; };
  const tentGl = TA.map(([x, z], i) => { const sp = spriteGlow(x + .12, hC(x, z) + .2, z + .3, .5, 0xffa850, 0); g.add(sp); return sp; });
  const shaftG = shaft(7, .3, 1.8, [1, .85, .5], .9, .08); shaftG.position.set(-3.8, hC(-3.8, 4.4) - .05, 4.4); shaftG.visible = false; g.add(shaftG);
  const isOpen = (x, z) => TA.every(([tx, tz, ts]) => Math.hypot(x - tx, z - tz) > .42 + .3 * ts) && Math.hypot(x - BED[0], z - BED[1]) > 1.0 && z > 1.7;
  const spots = (n, seed, c, R) => { const r = rng(seed), o = []; let guard = 0; while (o.length < n && guard++ < 6000) { const a = r() * TAU, d = Math.sqrt(r()) * R, x = c[0] + d * Math.cos(a), z = c[1] + d * Math.sin(a) * .8; if (isOpen(x, z) && o.every(q => Math.hypot(q[0] - x, q[1] - z) > .4)) o.push([x, z]); } return o; };
  const CC = [-3.9, 4.4];
  const wanderR = (r, t1, rr, sp = .22, pause = 2.2) => { const l = r.keys[r.keys.length - 1], p = [l[1], l[2]]; let k = 0;
    while (r.keys[r.keys.length - 1][0] < t1 && k++ < 40) { const a = rr() * TAU, d = .25 + .35 * rr(), q = [p[0] + d * Math.cos(a), p[1] + d * Math.sin(a)]; if (!isOpen(q[0], q[1])) { r.wait(r.keys[r.keys.length - 1][0] + .8); continue; }
      r.go(sp, q); r.wait(r.keys[r.keys.length - 1][0] + pause * (.5 + rr())); r.go(sp, p); r.wait(r.keys[r.keys.length - 1][0] + pause * (.5 + rr())); } return r.keys; };

  // ---- the props follow the clock
  const exoProps = t => {
    const cry = ON(t, 20.4, 20.9, 25.8, 26.3), wg = Math.sin(t * 14), gy = (p, dy = .005) => hC(p[0], p[1]) + dy;
    bkP.visible = t >= 3.3 && t < 7.0; bkP.position.set(BKS[0], gy(BKS), BKS[1]);
    bkD.visible = t >= 7.0 && t < 8.8; bkD.position.set(BKS[0], gy(BKS), BKS[1]);
    potG.visible = t >= 3.0 && t < 8.9;
    bdlW.visible = t >= 6.4 && t < 8.8; bdlW.position.set(PIN[0], gy(PIN, .03), PIN[1]); bdlW.rotation.y = .4;
    bdlC.visible = t < 6.4 || (t >= 26.2 && t < 26.9);
    bkC.visible = t >= 8.8 && t < 11.4;
    const onT = t >= 11.4 && t < 20.3, onS = t >= 21.8;
    bkW.visible = onT || onS;
    if (onT) bkW.position.set(BKT[0], Math.max(hC(BKT[0], BKT[1]), WL) + .02 + .006 * Math.sin(t * 1.6), BKT[1]); else bkW.position.set(BKP2[0], gy(BKP2), BKP2[1]);
    bW.visible = t < 26.2; bW.rotation.z = cry * .14 * wg; bW.position.y = .06 + cry * .008 * Math.abs(wg);
    bkM.visible = t >= 20.3 && t < 21.8; bM.rotation.z = .08 * wg;
    mound.visible = t >= 40.5; mound.scale.setScalar(Math.max(.001, smooth(40.5, 41.3, t)));
    const lit = ON(t, 54.2, 55.4, 60.0, 60.6); tentGl.forEach((sp, i) => { sp.material.opacity = .6 * lit * (.88 + .08 * Math.sin(t * 7 + i * 1.7) + .04 * Math.sin(t * 13 + i)); sp.visible = lit > .01 && !tentObjs[i].dead; });
    const sh = .85 * ON(t, 55.2, 56.8, 60.0, 60.6); shaftG.material.opacity = sh; shaftG.visible = sh > .01;
  };

  // ---- 0 - 3.5  Moses' mother hides him (2:2): a woman at her tent holds her baby; an Egyptian officer passes on the road
  act(VQ[4], route(0, [-4.7, 1.25]).go(.55, [-2.3, 1.2]).wait(6).keys, { sp: 6, show: W_(0, 5.0), ex: () => mixA({ lx: .02 }, aF(.2)) });

  // ---- 3.5 - 9.0  she can hide him no more: the papyrus basket, daubed with bitumen and pitch (2:3)
  const MLk = route(0, [-3.25, 3.1]).wait(3.6).go(.5, [-3.05, 3.6]).wait(8.8).go(.9, [-1.0, 3.15]).wait(11.9).go(.9, [-2.65, 3.2]).wait(23.9).go(.75, [-1.3, 2.5]).wait(27.0).keys;
  act(ML, MLk, { sp: 6, show: W_(0, 26.75), face: (tt, p) => p.mv ? null : (tt < 3.7 ? HE : tt < 8.9 ? HW : tt < 24.5 ? HE : faceTo([p.x, p.z], PDP)),
    y: tt => -.15 * (smooth(4.7, 5.2, tt) * (1 - smooth(8.7, 9.0, tt)) + ON(tt, 11.1, 11.5, 11.8, 12.1)),
    ex: tt => { const kn = smooth(4.7, 5.2, tt) * (1 - smooth(8.7, 9.0, tt)), kb = ON(tt, 11.1, 11.5, 11.8, 12.1), hold = 1 - smooth(6.2, 6.5, tt), paint = ON(tt, 6.9, 7.2, 8.5, 8.8) * (.65 + .35 * Math.sin(tt * 6)), carry = ON(tt, 8.7, 9.0, 11.2, 11.4);
      return mixA({ lx: .03 + .32 * kn + .3 * kb + .02 * Math.sin(tt * 1.2) }, aF(.9 * hold), aOne(.9 * paint), aE(.9 * carry + .45 * kb), aF(.6 * smooth(12.0, 12.5, tt) * (1 - smooth(23.8, 24.2, tt)) + .4 * smooth(24.9, 25.5, tt) * (1 - smooth(26.2, 26.6, tt)))); } });

  // ---- 11.2 - 26.8  his sister stands at a distance (2:4); Pharaoh's daughter comes down to the river with her maids (2:5); the sister speaks (2:7) and runs for the mother (2:8)
  const SISk = route(11.2, [-2.4, 4.6]).go(.7, [-1.75, 3.95]).wait(20.0).go(1.5, [-1.4, 2.55]).wait(22.4).go(1.5, [-2.55, 3.3]).wait(23.9).go(.75, [-1.45, 2.75]).wait(27.0).keys;
  act(SIS, SISk, { sp: 8, show: W_(11.1, 26.75), face: (tt, p) => p.mv ? null : (tt < 20.5 ? HE : tt < 23.0 ? faceTo([p.x, p.z], PDP) : tt < 23.8 ? HW + .1 : faceTo([p.x, p.z], PDP)),
    ex: tt => mixA({ lx: .02 }, aF(.4 * ON(tt, 12.3, 12.8, 19.8, 20.2)), aOne(.7 * ON(tt, 21.2, 21.5, 22.2, 22.5)), aP(.8 * ON(tt, 23.3, 23.5, 23.9, 24.1)), aF(.4 * ON(tt, 25.7, 26.0, 26.6, 26.8))) });
  const PDk = route(14.7, [-1.9, -.6]).go(.95, [-1.5, .5]).go(.95, PDP).wait(26.8).keys;
  act(PD, PDk, { sp: 6, show: W_(14.6, 26.75), face: (tt, p) => p.mv ? null : (tt < 20.2 ? faceTo([p.x, p.z], BKT) : tt < 23.0 ? faceTo([p.x, p.z], BKP2) : faceTo([p.x, p.z], [-1.5, 2.6])),
    y: () => 0, ex: tt => mixA({ lx: .02 + .3 * ON(tt, 21.0, 21.6, 23.3, 23.8) }, aP(.85 * ON(tt, 17.8, 18.2, 19.0, 19.4)), aF(.6 * ON(tt, 21.8, 22.2, 23.4, 23.8)), aOne(.6 * ON(tt, 23.6, 23.9, 24.6, 25.0)), aE(.8 * ON(tt, 25.9, 26.2, 26.5, 26.8))) });
  const MD0k = route(15.0, [-2.2, -.5]).go(.95, [-1.7, .6]).go(.95, [-1.6, 1.55]).wait(17.9).go(.75, [-.68, 2.9]).wait(20.3).go(.6, [-1.4, 2.35]).wait(26.7).keys;
  act(MD[0], MD0k, { sp: 6, show: W_(14.9, 26.75), face: (tt, p) => p.mv ? null : (tt < 17.9 ? faceTo([p.x, p.z], BKT) : tt < 21.0 ? faceTo([p.x, p.z], BKT) : faceTo([p.x, p.z], BKP2)),
    ex: tt => mixA({ lx: .02 + .25 * ON(tt, 19.7, 20.0, 20.2, 20.5) }, aF(.4 * (1 - smooth(17.8, 18.2, tt))), aE(.8 * ON(tt, 20.3, 20.6, 21.5, 21.9)), aF(.4 * smooth(22.0, 22.4, tt))) });
  const MD1k = route(15.2, [-2.5, -.9]).go(.95, [-2.0, .4]).go(.95, [-1.85, 1.35]).wait(26.7).keys;
  act(MD[1], MD1k, { sp: 6, show: W_(15.1, 26.75), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], [-.7, 2.7]), ex: () => mixA({}, aF(.4)) });
  const MD2k = route(15.4, [-2.6, -.3]).go(.95, [-2.2, .9]).go(.95, [-1.95, 2.15]).wait(26.7).keys;
  act(MD[2], MD2k, { sp: 6, show: W_(15.3, 26.75), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], [-.7, 2.7]), ex: () => mixA({}, aF(.4)) });

  // ---- 26.7 - 32.9  the child grew: his mother brings him to Pharaoh's daughter, who makes him her son (2:10)
  const PORT = [-5.45, -.6];
  still(PD, PORT, 26.75, 32.85, { face: () => HE, y: tt => -.12 * ON(tt, 29.6, 30.2, 31.2, 31.8), ex: tt => mixA({ lx: .02 + .22 * ON(tt, 29.6, 30.2, 31.2, 31.8) }, aF(.5 * (1 - smooth(29.5, 29.9, tt))), aE(.8 * ON(tt, 29.9, 30.3, 30.6, 31.0)), aF(.7 * smooth(30.8, 31.3, tt))) });
  still(MD[0], [-5.7, -.05], 26.75, 32.85, { face: () => HE, ex: () => mixA({}, aF(.4)) }); still(MD[1], [-5.7, -1.15], 26.75, 32.85, { face: () => HE, ex: () => mixA({}, aF(.4)) }); still(MD[2], [-5.15, -1.45], 26.75, 32.85, { face: () => HE, ex: () => mixA({}, aF(.4)) });
  const MLb = route(26.75, [-3.0, .85]).go(.7, [-4.7, -.25]).wait(31.6).go(.7, [-4.2, .25]).wait(33.0).keys;
  act(ML, MLb, { sp: 6, show: W_(26.75, 32.85), face: (tt, p) => p.mv ? null : (tt < 31.5 ? HW : HE), ex: tt => mixA({ lx: .03 }, aOne(.5 * ON(tt, 26.8, 27.1, 29.2, 29.6)), aF(.7 * ON(tt, 29.6, 30.0, 31.5, 31.9))) });
  const MCb = route(26.75, [-3.0, .55]).go(.7, [-4.85, -.5]).go(.4, [-5.28, -.57]).wait(33.0).keys;
  act(MC, MCb, { sp: 9, show: W_(26.75, 32.85), face: (tt, p) => p.mv ? null : HW, ex: tt => mixA({}, aOne(.4 * ON(tt, 26.8, 27.1, 29.2, 29.6))) });
  // 32.9 - 35.3  Moses: because I drew him out of the water (2:10); they stand at the bank
  still(PD, [-1.25, 2.3], 32.85, 35.3, { face: () => HE, ex: tt => mixA({ lx: .02 }, aP(.85 * ON(tt, 33.4, 33.7, 34.7, 35.0))) });
  still(MC, [-1.05, 2.5], 32.85, 35.3, { face: () => HE, ex: () => mixA({}, aOne(.3)) });
  still(MD[1], [-1.6, 1.6], 32.85, 35.3, { face: () => HE, ex: () => mixA({}, aF(.4)) }); still(MD[2], [-1.6, 3.2], 32.85, 35.3, { face: () => HE, ex: () => mixA({}, aF(.4)) });

  // ---- the brick yard (Exodus 1:11-14 is still the work of the Hebrews): the workers, the mud pit, the rows of bricks, the unfinished wall
  const PIT = [7.1, 3.3], RW1 = [6.2, 2.0], WLL = [5.1, 3.7];
  { const b = new GB(rng(5401)), rr = rng(5402), py = hC(PIT[0], PIT[1]);
    b.box('#4a3420', [PIT[0], py + .012, PIT[1]], [.8, .024, .55], [0, .2, 0], .004); b.box('#6a4a2c', [PIT[0], py + .026, PIT[1]], [.62, .012, .4], [0, .2, 0], .003);
    for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; b.box('#9a8a6a', [PIT[0] + .46 * Math.cos(a), py + .02, PIT[1] + .32 * Math.sin(a)], [.1, .04, .08], [0, a, 0], .006); }
    for (let r = 0; r < 5; r++) for (let k = 0; k < 11; k++) { const x = RW1[0] - .7 + k * .125, z = RW1[1] - .22 + r * .11, y = hC(x, z); b.box('#c9a074', [x, y + .018, z], [.1, .036, .06], [0, (rr() - .5) * .08, 0], .003); }
    for (const [x, z, n] of [[7.9, 2.0, 4], [7.9, 2.35, 3], [7.7, 1.55, 3], [5.5, 1.3, 4], [5.5, 1.65, 3]]) { const y = hC(x, z); for (let l = 0; l < n; l++) for (let k = 0; k < 3; k++) b.box(l % 2 ? '#c8985f' : '#c09058', [x + (l % 2) * .02 + (k - 1) * .105, y + .02 + l * .04, z], [.1, .036, .06], [0, 0, 0], .004); }
    for (let c = 0; c < 7; c++) { const n = 17 - 2 * c; for (let k = 0; k < n; k++) { const x = WLL[0] - .1 + k * .152 + (c % 2) * .07, z = WLL[1] + (rr() - .5) * .01, y = hC(x, z); b.box(['#c9a074', '#c09058', '#d0a87a'][(k + c) % 3], [x, y + .02 + c * .042, z], [.15, .04, .12], [0, 0, 0], .004); } }
    for (const x of [5.0, 5.9, 6.8]) { const y = hC(x, WLL[1] - .22); b.box('#8a6a3a', [x, y + .2, WLL[1] - .22], [.03, .4, .03], [0, 0, 0], .003); } b.box('#7a5a38', [5.9, hC(5.9, WLL[1] - .22) + .3, WLL[1] - .22], [1.9, .025, .03], [0, 0, 0], .003); b.box('#7a5a38', [5.9, hC(5.9, WLL[1] - .22) + .18, WLL[1] - .22], [1.9, .025, .03], [0, 0, 0], .003);
    b.add(G.ico1, '#d8c068', [7.7, hC(7.7, 3.95) + .06, 3.95], [.3, .12, .26], [0, .4, 0], .02); b.add(G.ico1, '#c8b058', [6.3, hC(6.3, 4.3) + .05, 4.3], [.22, .1, .2], [0, 1, 0], .02);
    for (const [x, z] of [[6.5, 3.75], [7.55, 2.85]]) { const y = hC(x, z); b.add(G.cyl6, '#b8825a', [x, y + .06, z], [.06, .12, .06], [0, 0, 0], .004); }
    ca.add(meshOf(b)); }
  const YW1 = W_(32.85, 38.5), YW2 = W_(41.35, 45.3), YW3 = W_(48.9, 51.1), YARD = t => YW1(t) || YW2(t) || YW3(t);
  const cyc = (t0, t1, pts, v, wait) => { const r = route(t0, pts[0]), carry = []; let i = 0; while (r.keys[r.keys.length - 1][0] < t1 && i < 60) { i++; const a = r.keys[r.keys.length - 1][0]; const q = pts[i % pts.length]; r.go(v, q); if (i % pts.length === 1) carry.push([a, r.keys[r.keys.length - 1][0]]); r.wait(r.keys[r.keys.length - 1][0] + wait); } return { keys: r.keys, carry }; };

  // ---- 34.5 - 41.6  Moses goes out to his people and sees an Egyptian beating a Hebrew (2:11); he looks this way and that (2:12), strikes him down and hides him in the sand
  const TMP = [5.85, 1.4], HBP = [5.45, 1.4];
  still(VQ[2], TMP, 34.8, 41.0, { face: (tt) => tt < 39.6 ? HW : faceTo(TMP, [5.4, 1.02]), y: () => 0,
    ex: tt => { const bt = ON(tt, 35.4, 35.6, 39.7, 39.9), fall = smooth(39.9, 40.4, tt); return mixA({ lx: -1.45 * fall + .04 * bt }, aU(bt * (1 - fall) * (.5 + .5 * Math.sin(tt * 5.2)))); } });
  act(HB[0], route(34.8, HBP).wait(39.6).go(1.4, [5.2, 2.4]).go(1.4, [6.6, 3.9]).wait(41.5).keys, { sp: 9, show: W_(34.8, 41.35), face: (tt, p) => p.mv ? null : HE, y: tt => -.12 * (1 - smooth(39.6, 39.9, tt)),
    ex: tt => { const c = 1 - smooth(39.6, 39.9, tt); return mixA({ lx: (.6 + .05 * Math.sin(tt * 9)) * c }, aD(1.0 * c)); } });
  const MOk = route(34.5, [3.0, .85]).go(.75, [4.8, 1.0]).wait(38.6).go(1.0, [5.4, 1.02]).wait(39.6).go(.6, [5.62, .95]).wait(41.6).keys;
  act(MO, MOk, { sp: 7, show: W_(34.4, 41.35), face: (tt, p) => p.mv ? null : (tt < 38.55 ? HE + .9 * Math.sin((tt - 37.2) * 5) * ON(tt, 37.1, 37.3, 38.3, 38.55) : tt < 39.7 ? faceTo([p.x, p.z], TMP) : HE),
    y: tt => -.14 * ON(tt, 40.2, 40.6, 41.1, 41.4), ex: tt => mixA({ lx: .03 + .28 * ON(tt, 39.55, 39.8, 40.0, 40.3) + .5 * ON(tt, 40.2, 40.6, 41.1, 41.4) }, aOne(.9 * ON(tt, 39.6, 39.8, 40.0, 40.3)), aD(.9 * ON(tt, 40.3, 40.6, 41.1, 41.4) * (.7 + .3 * Math.sin(tt * 7))), aF(.4 * ON(tt, 37.2, 37.5, 38.3, 38.6))) });
  // the yard behind them at 34.8 - 38.5 and again from 41.3: carriers, mud-treaders, wall-builders, overseers
  const LDS = [];
  for (let k = 0; k < 6; k++) { const f = HB[3 + k], ld = mkLoad(5430 + k); f.group.add(ld); LDS.push(ld);
    const c = cyc(34.0 + .5 * (k % 5), 55, [[RW1[0] - .5 + .12 * k, RW1[1] + .5], [WLL[0] + .3 + .35 * (k % 4), WLL[1] - .55], [PIT[0] - .6 + .1 * (k % 3), PIT[1] - .45]], .5 + .03 * (k % 3), .45);
    act(f, c.keys, { sp: 7, show: YARD, ex: tt => { const ldd = c.carry.some(([a, b]) => tt >= a && tt < b); ld.visible = ldd; return ldd ? mixA({ lx: .1 }, aE(.95)) : mixA({ lx: .08 }, aF(.1)); } }); }
  for (let k = 0; k < 3; k++) { const f = HB[9 + k], p = ringAt(PIT, .62, 20 + 120 * k); still(f, p, 34.8, 54.0, { show: YARD, face: () => faceTo(p, PIT), ex: tt => mixA({ lx: .66 + .12 * Math.sin(tt * 2.2 + k * 1.9) }, aD(1.0)) }); }
  for (let k = 0; k < 2; k++) { const f = HB[12 + k], p = [WLL[0] + .7 + 1.2 * k, WLL[1] + .3]; still(f, p, 34.8, 54.0, { show: YARD, face: () => HN, ex: tt => mixA({ lx: .4 + .1 * Math.sin(tt * 1.9 + k * 2) }, aE(.8)) }); }
  still(VQ[3], [7.4, 4.0], 34.8, 41.3, { show: YW1, face: () => faceTo([7.4, 4.0], [6.3, 3.3]), ex: tt => mixA({ lx: .02 }, aP(.8 * ON(tt, 36.0, 36.4, 37.4, 37.8))) });
  still(ofc, [4.9, 4.3], 34.8, 45.3, { show: t => YW1(t) || YW2(t), face: () => faceTo([4.9, 4.3], [6.0, 3.3]), ex: tt => mixA({ lx: .02 }, aOne(.5 * ON(tt, 36.4, 36.8, 37.6, 38.0))) });

  // ---- 41.3 - 45.3  next day: two Hebrews fighting; Moses asks why he strikes his fellow; the answer: who made you a ruler and judge over us? (2:13-14)
  still(MO, [5.3, 2.75], 41.35, 45.3, { face: () => HE, ex: tt => mixA({ lx: .03 - .03 * ON(tt, 43.4, 43.8, 44.6, 45.0) }, aP(.9 * ON(tt, 42.0, 42.3, 43.0, 43.3)), aF(.5 * ON(tt, 43.5, 43.9, 45.0, 45.3))) });
  still(HB[1], [5.95, 2.7], 41.35, 45.3, { face: () => HW, ex: tt => mixA({ lx: .02 + .08 * ON(tt, 43.3, 43.7, 44.6, 44.9) }, aU(.8 * ON(tt, 41.5, 41.8, 42.4, 42.7)), aP(.9 * ON(tt, 43.2, 43.5, 44.6, 44.9))) });
  still(HB[2], [5.75, 3.1], 41.35, 45.3, { face: () => HN, y: () => -.12, ex: tt => mixA({ lx: .6 }, aD(.8)) });
  still(VQ[3], [7.4, 4.0], 41.35, 45.3, { show: YW2, face: () => HW, ex: () => mixA({ lx: .02 }, aF(.3)) });

  // ---- 45.2 - 46.9  Pharaoh heard of it (2:15): the court
  const COURT = [[45.2, 46.9]];
  const inCt = t => COURT.some(([a, b]) => t >= a && t < b);
  still(kg, TH, 45.2, 46.9, { y: () => .06, face: () => HE, ex: tt => mixA({ lx: .03 }, aP(.85 * ON(tt, 45.7, 46.0, 46.4, 46.8))) });
  still(gu1, [-5.75, -1.55], 45.2, 46.9, { face: () => HE }); still(gu2, [-5.75, .35], 45.2, 46.9, { face: () => HE });
  still(ofc, [-6.35, -1.1], 45.2, 46.9, { show: W_(45.2, 46.9), face: () => HE, ex: () => mixA({}, aF(.4)) });
  still(VQ[0], [-6.5, .15], 45.2, 46.9, { face: () => HE, ex: () => mixA({}, aF(.35)) }); still(VQ[1], [-6.5, -.9], 45.2, 46.9, { face: () => HE });

  // ---- 46.8 - 49.1  Moses fled from Pharaoh (2:15): he runs east out of the yard toward the ridge
  act(MO, route(46.8, [5.9, 1.4]).go(1.25, [7.0, 1.9]).go(1.25, [8.8, 2.5]).go(1.25, [10.6, 3.6]).go(1.25, [12.2, 5.0]).keys, { sp: 10, show: W_(46.7, 49.4), ex: () => mixA({ lx: .14 }) });

  // ---- 48.9 - 51.3  the Israelites groaned under their slavery (2:23): the yard; an overseer lifts his staff
  still(VQ[3], [6.9, 2.4], 48.9, 51.1, { face: () => HW, ex: tt => mixA({ lx: .03 }, aU(.7 * Math.abs(Math.sin(tt * 2.6)))) });
  still(ofc, [5.0, 4.3], 48.9, 54.0, { show: YW3, face: () => faceTo([5.0, 4.3], [6.0, 3.3]), ex: () => mixA({ lx: .02 }, aF(.3)) });

  // ---- 51.1 - 54.0  their cry for help rose up to God (2:23): the workers stand in the dusk with raised hands
  { const RS = [HB[0], HB[3], HB[4], HB[5], HB[6], HB[7], HB[8], HB[9], HB[10], HB[11], HB[12], HB[13]];
    RS.forEach((f, k) => { const row = k % 3, col = Math.floor(k / 3), p = [5.35 + .45 * col + .12 * (row % 2), 2.55 + .42 * row]; still(f, p, 51.1, 54.0, { face: () => HE + .15 * (row - 1), ex: tt => { LDS.forEach(l => { l.visible = false; }); return mixA({ lx: -.03 }, aU(.95 * ON(tt, 51.5 + .12 * k, 52.1 + .12 * k, 53.6, 53.95))); } }); }); }

  // ---- 53.9 - 60.6  God heard their groaning and remembered his covenant (2:24): the camp at night, its tents lit, a shaft of light over it
  { const sp = spots(22, 4301, CC, 3.7), CW = W_(53.9, 60.8);
    HC.forEach((f, k) => { const rr = rng(4500 + k), r = route(53.0, sp[k]); act(f, wanderR(r, 61, rr, .15, 2.4), { sp: 6, show: CW, ex: tt => mixA({ lx: .03 }, aU(.55 * (k % 3 === 0 ? 1 : 0) * ON(tt, 54.4, 55.2, 59.0, 60.2)), aO(.4 * (k % 3 === 1 ? 1 : 0) * ON(tt, 54.6, 55.4, 59.0, 60.2))) }); });
    WIV.forEach((f, k) => { const p = sp[(k * 5 + 2) % 22], rr = rng(4600 + k); act(f, wanderR(route(53.0, [p[0] + .35, p[1] + .1]), 61, rr, .15, 2.6), { sp: 6, show: CW, ex: () => mixA({}, aF(.35)) }); });
    KID.forEach((f, k) => { const p = sp[(k * 4 + 3) % 22], rr = rng(4700 + k); act(f, wanderR(route(53.0, [p[0] - .3, p[1] + .3]), 61, rr, .4, 1.2), { sp: 8, show: CW }); }); }

  [ben, joL, ...br, sv, pha, kg, SHI, PUA, ...HB, ...HC, ...VQ, ...WIV, ...KID, ofc, gu1, gu2, ML, SIS, PD, ...MD, MO, MC].forEach(f => { if (f && f.group && !ACT.some(a => a.f === f)) f.group.visible = false; });   // a person with no part in this episode is never drawn

"""
# SHI and PUA were defined in the Exodus 1 block (removed); make them harmless here
NEW = NEW.replace("[ben, joL, ...br, sv, pha, kg, SHI, PUA, ...HB,", "[ben, joL, ...br, sv, pha, kg, ...HB,")
s = rep(s, "tentObjs.forEach(o => { const k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + 1.0, t)) : 1; o.m.scale.setScalar(k); o.m.visible = k > .01; });",
  "tentObjs.forEach(o => { const k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + 1.0, t)) : 1; o.m.scale.setScalar(k); const hd = o.dead || (SID !== 'godheard' && camHide(camera, o.m.position.x, o.m.position.y + .55 * (o.s || .8), o.m.position.z, .75 * (o.s || .8))); o.m.visible = k > .01 && !hd; });")
s = between(s, "  // ---- Exodus 1 (1:1-22)", "  // ---- the cave of Machpelah", NEW)

# ---- update(): the figures between the camera and a close subject, the props and the lights follow the Exodus 2 timeline
s = rep(s, "[kg, SHI, PUA, ...HB, ...HC, ...VQ, ...WIV, ...KID, ofc, gu1, gu2].forEach(f => {", "[kg, ...HB, ...HC, ...VQ, ...WIV, ...KID, ofc, gu1, gu2].forEach(f => {")
s = rep(s, "    // ---- Exodus 1\n    thr.visible = inCt(t);", "    // ---- Exodus 2\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "stoolG.visible = false; bedG.visible = true; caveG.visible = sid === 'cave'; caveL.intensity = sid === 'cave' ? 2.6 : 0; chestG.visible = t < 3.6; babyB.visible = t >= 40.3 && t < 43.4;",
        "stoolG.visible = false; bedG.visible = false; caveG.visible = sid === 'cave'; caveL.intensity = sid === 'cave' ? 2.6 : 0;")
s = rep(s, "const lk = ON(t, 40.0, 40.5, 43.2, 43.5)", "const lk = 0")
s = rep(s, "const so = Math.min(1, ON(t, 39.9, 40.4, 43.2, 43.5) + ON(t, 56.5, 57.5, 60.0, 60.6));", "const so = ON(t, 55.0, 56.6, 60.0, 60.6);")
s = between(s, "    { const dk = ON(t, 15.5, 16.2, 29.3, 29.8);", "    // the flock and the livestock", "    { const dk = ON(t, 34.9, 35.6, 53.4, 54.0); dust.update(t, dk * .5, [6.2, .35, 2.8]); dustR.update(t, dk * .45, [6.0, .3, 2.6]); }\n")

# ---- the light and the sky over the story (0-60.6), one preset per shot
i = s.index("  const light = [Dk(0, ...DAWN)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world52.js', 'w').write(s)
print('world52.js', len(s))
