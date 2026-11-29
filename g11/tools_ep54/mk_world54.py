#!/usr/bin/env python3
# Derives g11/src/world54.js from world53.js (the same floating country: the plateau of Horeb with the bush, the slope, the brick yard, Pharaoh's court, the stars),
# replacing the Exodus 3 acts with the Exodus 4 acts: the three signs (the staff and the snake, the white hand, the Nile water and the blood), Moses' reasons, the LORD's anger, Aaron who is coming,
# the family setting out, Pharaoh's hard heart, "Israel is my firstborn", Aaron meeting Moses at the mountain of God, and the people who believed and bowed.
S = '/home/claude/g11/src/'
s = open(S + 'world53.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[4].startswith('// Cinematic interpretation (Scripture gives none of these): the shape and size of the bush') and L[5].startswith('import'), L[4][:60]
hdr = ["// Episode 54: Exodus 4 (NRSV-CE). Moses: 'What if they will not believe me?' (4:1). The LORD: 'What is that in your hand?' - 'A staff.' - 'Throw it on the ground' - it became a snake and Moses drew back; 'Reach out your hand and seize it by the tail' - it became a staff again (4:2-5).",
 "// The second sign: his hand, put into his cloak, was leprous, white as snow, and healed when put in again (4:6-8). The third sign: water from the Nile poured on the dry ground will become blood (4:9). Moses: 'I have never been eloquent... I am slow of speech and slow of tongue' (4:10); the LORD: 'Who gives speech to mortals?... Is it not I, the LORD? Now go, and I will be with your mouth and teach you what you are to speak' (4:11-12).",
 "// Moses: 'O my Lord, please send someone else' (4:13). The LORD's anger was kindled; 'Is there not your brother Aaron, the Levite? I know that he can speak fluently; even now he is coming out to meet you' (4:14). Moses set out for Egypt with his wife and sons (4:20); 'I will harden his heart' (4:21); 'Israel is my firstborn son... Let my son go, that he may worship me' (4:22-23).",
 "// Aaron met Moses at the mountain of God and kissed him (4:27); Aaron spoke all the words the LORD had spoken to Moses and performed the signs, and the people believed (4:30-31). Omitted: the cloak (the hand), the second voice of the signs (4:8-9), the staff of God (4:17), Jethro's leave (4:18), Moses' return in Midian, the night attack at the inn (4:24-26), the elders' bowing words in full, the death of the firstborn (4:23).",
 "// Cinematic interpretation (Scripture gives none of these): the night over the mountain with the bush still burning, the size and colour of the snake, the white of the hand, the jar and the red patch on the ground, Aaron's looks and age, the dawn on the slope, the donkey and the family, the brick yard and the mother and child standing for Israel, the court, and the gathering of the elders."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run
B = [0.0, 3.4, 5.7, 7.9, 10.8, 14.5, 17.9, 20.0, 22.3, 28.2, 31.1, 32.6, 36.0, 39.2, 43.4, 45.3, 49.5, 52.7, 55.4, 60.6]
RUNS = [(0.0, 31.1, 'NIGHT'), (31.1, 32.6, 'DUSK'), (32.6, 36.0, 'DAWN'), (36.0, 39.2, 'MORN'), (39.2, 43.4, 'PHAR'), (43.4, 49.5, 'GOLD'), (49.5, 55.4, 'MORN'), (55.4, 60.6, 'SUNSET')]
CL = {'GOLD': '#e8d0ac', 'SUNSET': '#e8a078', 'DUSK': '#6a5a80', 'NIGHT': '#58507a', 'DAWN': '#8a78a0', 'MORN': '#e8c0a0', 'PHAR': '#e8c8a8'}
CE = {'GOLD': '#6a5c4a', 'SUNSET': '#5a4444', 'DUSK': '#3a3450', 'NIGHT': '#2e2a48', 'DAWN': '#46405e', 'MORN': '#6a5444', 'PHAR': '#6a5848'}
BGG = {'GOLD': ['#5a86c4', '#f6c890'], 'SUNSET': ['#3a56a4', '#f08a62'], 'DUSK': ['#141e4c', '#6a4a70'], 'NIGHT': ['#0e1640', '#4a3a68'], 'DAWN': ['#2a3470', '#c88a8a'], 'MORN': ['#4a76b8', '#f6b888'], 'PHAR': ['#5a86c4', '#f0c898']}
s = rep(s, "const nightF = t => Math.min(.5, .5 * ON(t, 8.0, 24.0, 60.0, 60.6) * (1 - .7 * ON(t, 31.1, 31.4, 34.3, 34.6)));",
        "const nightF = t => Math.min(.5, .5 * (1 - smooth(31.0, 33.4, t)));")
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    cloud_keys += ["[%s, '%s']" % (a, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a, p), "Dk(%s, ...%s)" % (round(b - .1, 2), p)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

# ---- the Exodus 3 block: reuse its places, people and props, change the constants and the acts
i = s.index("  // ---- Exodus 3 (3:1-15)"); j = s.index("  // ---- the cave of Machpelah")
blk = s[i:j]
blk = rep(blk, "  // ---- Exodus 3 (3:1-15)", "  // ---- Exodus 4 (4:1-31)")
blk = rep(blk, "MP = [11.25, 5.3];", "MP = [11.0, 5.28];")
blk = rep(blk, "const inCt = () => false;", "const inCt = t => t >= 38.9 && t < 43.7;")
blk = rep(blk, "[MO, VQ[3], ofc].forEach(f => f.group.add(mkStaff()));", "const stM = mkStaff(); MO.group.add(stM);")
# the flock rests at the plateau (a few sheep, not walking)
a0 = blk.index("  // ---- Jethro's flock, led up the slope to the plateau"); b0 = blk.index("  // ---- the people: Moses")
blk = blk[:a0] + """  // ---- Jethro's flock rests near the plateau (it is there at night, while the LORD speaks)
  const SHP = [];
  for (let i = 0; i < 5; i++) { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const p1 = [9.1 + .42 * (i % 3) + .1 * Math.sin(i * 2.3), 6.3 + .38 * Math.floor(i / 3) + .12 * (i % 2)];
    SHP.push({ s: sh, keys: [[0, p1[0], p1[1], 'L']], i, sc: .6, ap: 0, show: t => t < 36.0 }); }

""" + blk[b0:]
blk = rep(blk, "const YARD = t => (t >= 30.9 && t < 33.0) || (t >= 34.6 && t < 44.3), CRY = W_(33.0, 34.6);", "const YARD = t => t >= 43.2 && t < 49.7;")
# everything from the props to the acts is new
blk = between(blk, "  // ---- the props follow the clock", "  [ben, joL, ...br, sv, pha,", r"""  // ---- Aaron (4:14, 4:27-31): Moses' brother, the Levite who speaks well. Scripture gives him three years more than Moses (7:7); his looks are a cinematic interpretation
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);

  // ---- the signs: the staff on the ground, the snake, the hand that turns white, the jar, the water and the blood (4:2-9)
  const _hv = new THREE.Vector3(), _hv2 = new THREE.Vector3();
  const handW = (f, i, dy = -.43) => { g.updateMatrixWorld(true); _hv.set(0, dy, 0); f.arms[i].localToWorld(_hv); return g.worldToLocal(_hv).clone(); };
  const SNT = [11.32, 5.58], STL = [11.58, 5.58], BLD = [11.46, 5.5], MGR = [11.1, 5.4];
  const mkStaffW = () => { const b = new GB(rng(5411)); b.box('#6b4a2c', [0, 0, 0], [.02, .5, .02], [0, 0, 0], .003); b.add(G.ico0, '#5a3a20', [0, .25, 0], [.028, .028, .028], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const stW = mkStaffW(), stH = mkStaffW();
  const SEG = 16, snG = new THREE.Group(); g.add(snG); const snM = [];
  { const ba = new GB(rng(5420)), bb = new GB(rng(5421)), bh = new GB(rng(5422));
    ba.box('#6a7a34', [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bb.box('#4e5a28', [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bh.box('#8a9a44', [0, 0, 0], [1, 1, 1], [0, 0, 0], .001); bh.add(G.ico0, '#d8c050', [.35, .35, .3], [.2, .2, .2], [0, 0, 0], .001); bh.add(G.ico0, '#d8c050', [-.35, .35, .3], [.2, .2, .2], [0, 0, 0], .001);
    const ga = ba.build(), gb2 = bb.build(), gh = bh.build();
    for (let k = 0; k < SEG; k++) { const m = new THREE.Mesh(k === SEG - 1 ? gh : (k % 2 ? gb2 : ga), lam); m.castShadow = true; snG.add(m); snM.push(m); } }
  snG.visible = false;
  const whiteHand = new THREE.Mesh(new THREE.IcosahedronGeometry(.056, 1), new THREE.MeshLambertMaterial({ color: 0xf6f6fa, emissive: 0x383840, transparent: true, opacity: 0 })); whiteHand.position.set(0, -.43, 0); whiteHand.visible = false; MO.arms[0].add(whiteHand);
  const jar = new THREE.Group(); { const b = new GB(rng(5460)); b.add(G.cyl6, '#b8825a', [0, .06, 0], [.06, .12, .06], [0, 0, 0], .004); b.add(G.cyl6, '#a8724a', [0, .145, 0], [.036, .05, .036], [0, 0, 0], .003); b.box('#8a5a3a', [0, .172, 0], [.055, .012, .055], [0, 0, 0], .002); jar.add(new THREE.Mesh(b.build(), lam)); jar.visible = false; g.add(jar); }
  const streamMat = new THREE.MeshBasicMaterial({ color: 0x9cd0f4, transparent: true, opacity: .85, toneMapped: false });
  const stream = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), streamMat); stream.visible = false; g.add(stream);
  const patchMat = new THREE.MeshLambertMaterial({ color: 0x5a7a98, emissive: 0x101c28, transparent: true, opacity: .92 });
  const patch = new THREE.Mesh(new THREE.CircleGeometry(1, 22), patchMat); patch.rotation.x = -Math.PI / 2; patch.visible = false; g.add(patch);
  const WATER = new THREE.Color(0x5a7a98), BLOOD = new THREE.Color(0x7a0c0c), WE = new THREE.Color(0x101c28), BE = new THREE.Color(0x3a0404);
  const fxG = spriteGlow(0, 0, 0, 1.0, 0xffe6a8, 0); fxG.visible = false; g.add(fxG);
  const FXE = [[5.72, 'S'], [10.27, 'H'], [11.55, 'W'], [13.4, 'W'], [17.97, 'B']];

  // ---- the props follow the clock
  const exoProps = t => {
    const ig = 1 - smooth(34.6, 36.0, t), ang = ON(t, 31.0, 31.5, 32.2, 33.0), fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    FL.forEach(o => { const sc = Math.max(.001, ig * (1 + .55 * ang) * (1 + .2 * Math.sin(t * 8.3 + o.ph) + .1 * Math.sin(t * 17.1 + o.ph * 1.7)));
      o.m.visible = ig > .01; o.m.scale.set(1 + .12 * Math.sin(t * 11 + o.ph * 2.3), sc, 1 + .12 * Math.cos(t * 9.7 + o.ph));
      o.m.position.set(o.bx + .015 * Math.sin(t * 5 + o.ph), o.by + o.h * .5 * sc, o.bz + .015 * Math.cos(t * 4.6 + o.ph)); o.m.rotation.z = .1 * Math.sin(t * 3.1 + o.ph); o.m.rotation.x = .1 * Math.cos(t * 2.7 + o.ph * 1.3); });
    bushH1.material.opacity = .5 * ig * fl * (1 + .6 * ang); bushH2.material.opacity = .6 * ig * fl; bushH1.visible = bushH2.visible = ig > .01;
    EMB.forEach(o => { const u = (t * o.sp + o.ph) % 1; o.m.visible = ig > .3; o.m.position.set(BUSH[0] + o.r * Math.cos(o.ax + u * 3) + .1 * u * Math.sin(t + o.ph * 9), BYG + .5 + u * 1.3, BUSH[1] + o.r * Math.sin(o.ax + u * 3)); o.m.scale.setScalar(Math.max(.01, 1 - u)); o.m.material.opacity = .9 * (1 - u) * ig; });
    caveL.position.set(BUSH[0] - .15, BYG + .7, BUSH[1]); caveL.distance = 6; caveL.intensity = 3.0 * ig * fl * (1 + .45 * ang);
    // the LORD speaks (4:2-4, 4:11-12, 4:14): a column of light over the bush
    const hs = (.55 * ON(t, 3.4, 3.9, 5.6, 6.0) + .6 * ON(t, 22.3, 22.8, 27.3, 27.9) + .7 * ON(t, 30.9, 31.3, 32.5, 33.0) + .4 * ON(t, 18.1, 18.5, 18.9, 19.4)) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01 && ig > .01;
    // the staff: in his hand, thrown (4:3), lying, the snake, in his hand again (4:4)
    stM.visible = !(t >= 4.5 && t < 11.0);
    { const kk = smooth(4.55, 5.05, t), th = handW(MO, 1);
      stW.visible = t >= 4.55 && t < 5.66;
      const x = lerp(th.x, STL[0], kk), z = lerp(th.z, STL[1], kk), y = lerp(th.y, hC(STL[0], STL[1]) + .016, kk) + .14 * Math.sin(Math.PI * kk);
      stW.position.set(x, y, z); stW.rotation.set(0, 0, 0); stW.rotation.z = -Math.PI / 2 + 1.1 * (1 - kk); stW.rotation.y = .0; }
    { const th = handW(MO, 1); stH.visible = t >= 10.2 && t < 11.1; stH.position.set(th.x, th.y + .12, th.z); stH.rotation.set(0, 0, .12); }
    // the snake: it lies and rears (4:3), is taken by the tail (4:4), hangs from his hand and is a staff again
    { const vis = t >= 5.62 && t < 10.3; snG.visible = vis;
      if (vis) { const hold = smooth(8.15, 8.85, t), calm = smooth(9.4, 10.2, t), rise = smooth(6.1, 7.0, t) * (1 - hold), Hh = handW(MO, 1), gy = hC(SNT[0], SNT[1]), P = [];
        const amp = .045 * smooth(5.7, 6.5, t) * (1 - .55 * hold) * (1 - calm), L0 = .56, ax = lerp(SNT[0], Hh.x, hold), ay = lerp(gy + .014, Hh.y, hold), az = lerp(SNT[1], Hh.z, hold);
        let dx = lerp(1, .35, hold), dy = lerp(0, -.93, hold), dz = 0; const dl = Math.hypot(dx, dy, dz); dx /= dl; dy /= dl;
        for (let k = 0; k <= SEG; k++) { const u = k / SEG, s2 = u * L0, env = Math.sin(Math.PI * Math.min(1, u * 1.15)) ** .7, w = amp * env * Math.sin(u * 15 - t * 9.5);
          const x = ax + dx * s2 - 0 * w, y0 = ay + dy * s2 + (rise * .16 * Math.pow(u, 2.4)), z = az + w;
          P.push(new THREE.Vector3(x, Math.max(y0, hC(x, z) + .012), z)); }
        for (let k = 0; k < SEG; k++) { const a = P[k], b = P[k + 1], m = snM[k], th = (k === SEG - 1 ? .05 : .024 + .012 * Math.sin(Math.PI * (k + .5) / SEG)); m.position.copy(a).add(b).multiplyScalar(.5); m.lookAt(_hv2.copy(b)); m.scale.set(th, th * .85, Math.max(.01, a.distanceTo(b) * 1.18)); } } }
    // the hand turns white as snow and is healed (4:6-7)
    { const wk = smooth(11.1, 12.0, t) * (1 - smooth(13.1, 13.8, t)); whiteHand.material.opacity = wk; whiteHand.visible = wk > .01; }
    // the jar of Nile water, the stream and the patch that turns to blood (4:9)
    { const jv = t >= 14.9 && t < 19.0, tilt = lerp(.12, 1.15, smooth(15.5, 16.1, t)) * (1 - smooth(17.9, 18.6, t)) + .12 * smooth(17.9, 18.6, t); jar.visible = jv;
      if (jv) { const h1 = handW(MO, 1, -.4); jar.position.set(h1.x, h1.y, h1.z + 0); jar.rotation.set(tilt, MO.group.rotation.y, 0, 'YXZ'); jar.updateMatrixWorld(true);
        const M = g.worldToLocal(jar.localToWorld(_hv2.set(0, .17, 0))), pour = smooth(15.9, 16.2, t) * (1 - smooth(17.7, 18.1, t)), gy = hC(BLD[0], BLD[1]) + .008;
        stream.visible = pour > .02; if (stream.visible) { const dxv = BLD[0] - M.x, dyv = gy - M.y, dzv = BLD[1] - M.z, len = Math.hypot(dxv, dyv, dzv); stream.position.set(M.x + dxv / 2, M.y + dyv / 2, M.z + dzv / 2); stream.lookAt(BLD[0], gy, BLD[1]); stream.scale.set(.009, .009, len); streamMat.opacity = .85 * pour; } }
      else stream.visible = false;
      const pr = .12 * smooth(16.2, 17.9, t) + .02 * smooth(17.9, 19.4, t), bk = smooth(17.96, 18.9, t);
      patch.visible = pr > .004 && t < 35.5; patch.position.set(BLD[0], hC(BLD[0], BLD[1]) + .008, BLD[1]); patch.scale.setScalar(Math.max(.001, pr));
      patchMat.color.copy(WATER).lerp(BLOOD, bk); patchMat.emissive.copy(WE).lerp(BE, bk); }
    // flashes where a sign changes (4:3, 4:4, 4:7, 4:9)
    { let kk = 0, pos = null, ev = null; for (const e of FXE) { const v = Math.exp(-(((t - e[0]) / .14) ** 2)); if (v > kk) { kk = v; ev = e[1]; } }
      if (kk > .02) { pos = ev === 'S' ? [SNT[0] + .15, hC(SNT[0], SNT[1]) + .08, SNT[1]] : ev === 'B' ? [BLD[0], hC(BLD[0], BLD[1]) + .04, BLD[1]] : (() => { const q = handW(MO, ev === 'H' ? 1 : 0); return [q.x, q.y + (ev === 'H' ? .1 : 0), q.z]; })();
        fxG.position.set(pos[0], pos[1], pos[2]); fxG.material.opacity = .85 * kk; fxG.scale.set(.55, .55, 1); fxG.visible = true; } else fxG.visible = false; }
  };

  // ---- 0 - 36  Moses at the bush on the mountain of God: the signs, his reasons, the LORD's anger; at 35.2 he sets out (4:20)
  const MOk = route(0, MP).wait(5.0).go(.3, [10.82, 5.22]).wait(7.35).go(.5, MGR).wait(11.0).go(.35, MP).wait(35.2).go(.45, [10.3, 5.4]).go(.45, [8.0, 4.55]).go(.45, [6.2, 3.9]).keys;
  act(MO, MOk, { sp: 7, show: W_(0, 39.3),
    face: (tt, p) => p.mv ? null : aLerp(faceTo([p.x, p.z], BUSH), faceTo([p.x, p.z], [STL[0] - .1, STL[1]]), ON(tt, 4.0, 4.6, 10.5, 11.2)),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .5 * ON(tt, 7.5, 8.1, 8.8, 9.5) - .13 * ON(tt, 5.3, 5.75, 6.8, 7.3) + .25 * ON(tt, 14.9, 15.5, 17.8, 18.6) + .1 * ON(tt, 20.1, 20.6, 21.9, 22.4) - .1 * ON(tt, 31.2, 31.6, 32.3, 32.8) },
      aO(.55 * ON(tt, 0.7, 1.2, 3.0, 3.5)), aOne(.85 * ON(tt, 4.2, 4.5, 4.9, 5.3)), aO(.5 * ON(tt, 5.8, 6.1, 6.9, 7.4)),
      { a1x: -.45 * ON(tt, 7.7, 8.2, 8.8, 9.2) - 1.15 * ON(tt, 8.9, 9.4, 10.6, 11.2), a1z: -.25 * ON(tt, 8.9, 9.4, 10.6, 11.2) },
      { a0x: -1.25 * ON(tt, 10.7, 11.1, 13.6, 14.1), a0z: .25 * ON(tt, 10.7, 11.1, 13.6, 14.1) },
      { a1x: -1.0 * ON(tt, 14.8, 15.4, 18.4, 19.0), a1z: -.2 * ON(tt, 14.8, 15.4, 18.4, 19.0) },
      aF(.5 * ON(tt, 20.2, 20.8, 22.0, 22.5)), aF(.25 * ON(tt, 22.6, 23.2, 27.4, 28.0)), aO(.8 * ON(tt, 28.5, 29.0, 30.6, 31.0)), aU(.3 * ON(tt, 31.2, 31.6, 32.3, 32.7)), aF(.3 * ON(tt, 33.0, 33.6, 35.0, 35.4))) });
  // 49.5 - 52.7  Moses comes down to meet Aaron at the foot of the mountain (4:27); 52.7 on: he stands with Aaron before the elders
  const MEA = [8.32, 4.66], MEM = [8.06, 4.56], AAC = [9.5, 5.45], MCC = [9.55, 5.84];
  act(MO, route(49.5, [9.2, 4.95]).go(.6, MEM).wait(52.7).keys, { sp: 7, show: W_(49.5, 52.7), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], MEA),
    ex: tt => mixA({ lx: .1 * ON(tt, 51.4, 51.8, 52.4, 52.7) }, aE(.8 * ON(tt, 51.2, 51.6, 52.4, 52.7))) });
  still(MO, MCC, 52.7, 60.7, { face: () => HE, ex: tt => { const bw = ON(tt, 57.0, 57.8, 60.1, 60.7); return mixA({ lx: .02 * Math.sin(tt * 1.3) + .6 * bw }, aOne(.7 * ON(tt, 55.4, 55.7, 56.5, 56.8)), aD(.7 * bw)); } });
  // Aaron: 32.6 - 36.1 he is coming (4:14), 49.5 - 52.7 he meets Moses and kisses him (4:27), 52.7 on he speaks to the elders (4:30)
  act(AA, route(32.4, [7.0, 4.15]).go(.65, [9.3, 4.95]).wait(36.2).keys, { sp: 7, show: W_(32.4, 36.2), face: (tt, p) => p.mv ? null : HE });
  act(AA, route(49.5, [7.3, 4.15]).go(.7, MEA).wait(52.7).keys, { sp: 7, show: W_(49.5, 52.7), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], MEM),
    ex: tt => mixA({ lx: .1 * ON(tt, 51.4, 51.8, 52.4, 52.7) }, aE(.8 * ON(tt, 51.2, 51.6, 52.4, 52.7))) });
  still(AA, AAC, 52.7, 60.7, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aO(.55 * ON(tt, 53.0, 53.5, 54.1, 54.5)), aP(.6 * ON(tt, 54.6, 55.0, 55.6, 56.0)), aO(.5 * ON(tt, 56.0, 56.4, 56.9, 57.3)), aF(.3 * ON(tt, 57.6, 58.2, 60.0, 60.7))) });
  // the elders and the people (4:29-31): a half-circle around Aaron; they bow and worship
  { const ELC = [AAC[0] + .62, AAC[1]]; HB.forEach((f, k) => { const th = -120 + 24 * k, p = ringAt(ELC, .62, th);
      still(f, p, 52.7, 60.7, { face: () => faceTo(p, AAC) + .05 * Math.sin(k), ex: tt => { const bw = ON(tt, 57.0, 57.8, 60.1, 60.7); return mixA({ lx: .02 * Math.sin(tt * 1.4 + k) + .62 * bw }, aD(.7 * bw)); } }); }); }
  // 36.0 - 39.3  Moses sets out with his wife and sons, and the donkey (4:20)
  { const FW = (t0, st, v) => route(0, st).wait(t0).go(v, [10.3, 5.4]).go(v, [8.0, 4.55]).go(v, [6.2, 3.9]).wait(60).keys, SO = W_(35.9, 39.3);
    act(WIV[0], FW(35.9, [11.15, 5.3], .45), { sp: 7, show: SO, ex: () => mixA({ lx: .03 }, aF(.2)) }); act(KID[0], FW(35.9, [11.4, 5.35], .45), { sp: 7, show: SO }); act(KID[1], FW(35.9, [11.62, 5.42], .45), { sp: 7, show: SO });
    DKR.push({ d: dnk[0], keys: FW(35.9, [11.9, 5.5], .42), show: SO, face: null }); }
  // 39.2 - 43.4  Pharaoh on his throne (4:21)
  still(pha, TH, 39.2, 43.5, { y: () => .06, face: () => HE, ex: t => mixA({ lx: -.03 }, aO(.45 * ON(t, 40.6, 41.2, 42.0, 42.6))) });
  still(gu1, [-6.0, -1.55], 39.2, 43.5, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 39.2, 43.5, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // 43.4 - 49.5  Israel is my firstborn son (4:22): the people of the brick yard, a mother and her child
  const LDS = [];
  for (let k = 0; k < 6; k++) { const f = HB[k], ld = mkLoad(5430 + k); f.group.add(ld); LDS.push(ld);
    const c = cyc(43.0 + .5 * (k % 5), 52, [[RW1[0] - .5 + .12 * k, RW1[1] + .5], [WLL[0] + .3 + .35 * (k % 4), WLL[1] - .55], [PIT[0] - .6 + .1 * (k % 3), PIT[1] - .45]], .5 + .03 * (k % 3), .45);
    act(f, c.keys, { sp: 7, show: YARD, ex: tt => { const ldd = c.carry.some(([a, b]) => tt >= a && tt < b); ld.visible = ldd && YARD(tt); return ldd ? mixA({ lx: .1 }, aE(.95)) : mixA({ lx: .08 }, aF(.1)); } }); }
  const MWP = [7.95, 2.45];
  still(WIV[1], MWP, 45.2, 49.7, { face: () => HE + .3, ex: tt => mixA({ lx: .03 }, aF(.5 * ON(tt, 45.6, 46.2, 49.0, 49.6))) });
  still(KID[2], [MWP[0] + .2, MWP[1] + .06], 45.2, 49.7, { face: () => HE + .3, ex: tt => mixA({ lx: .02 }) });

""")
s = s[:i] + blk + s[j:]

# ---- the dry rise of Canaan (Genesis 42: three tents, dead trees, scrub) is not at Horeb: hide it for this episode
s = rep(s, "  // ---- Canaan: three tents on a dry rise, dead trees, dry scrub (Genesis 42:1-5, 42:29-38)\n", "  // ---- Canaan: three tents on a dry rise, dead trees, dry scrub (Genesis 42:1-5, 42:29-38)\n  const CANH = [];\n")
s = rep(s, "m.rotation.y = ry; m.castShadow = true; ca.add(m); });\n  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - CAN[0]", "m.rotation.y = ry; m.castShadow = true; ca.add(m); CANH.push(m); });\n  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - CAN[0]")
s = rep(s, "m.rotation.y = rr() * 6; ca.add(m); occ.push({ m, s: .9 * s }); return m; };", "m.rotation.y = rr() * 6; ca.add(m); CANH.push(m); occ.push({ m, s: .9 * s }); return m; };")
s = rep(s, "m.receiveShadow = true; ca.add(m); }\n\n  // ---- Genesis 43", "m.receiveShadow = true; ca.add(m); CANH.push(m); }\n\n  // ---- Genesis 43")
s = rep(s, "    tentObjs.forEach(o => { o.m.visible = false; });\n    stoolG.visible", "    tentObjs.forEach(o => { o.m.visible = false; });\n    CANH.forEach(m => { m.visible = false; });\n    stoolG.visible")
# ---- the brick yard belongs to the vision of Egypt (43.2 - 49.7) only
s = rep(s, "  const PIT = [7.1, 3.3], RW1 = [6.2, 2.0], WLL = [5.1, 3.7];\n", "  const yardM = {}; const PIT = [7.1, 3.3], RW1 = [6.2, 2.0], WLL = [5.1, 3.7];\n")
s = rep(s, "    ca.add(meshOf(b)); }\n  const YARD = t => t >= 43.2 && t < 49.7;", "    yardM.m = meshOf(b); ca.add(yardM.m); }\n  const YARD = t => t >= 43.2 && t < 49.7;")
s = rep(s, "    CANH.forEach(m => { m.visible = false; });\n", "    CANH.forEach(m => { m.visible = false; });\n    yardM.m.visible = t >= 42.9 && t < 49.9;\n")

# ---- update(): the props and the lights follow the Exodus 4 timeline
s = rep(s, "    // ---- Exodus 3\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 4\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "const so = ON(t, 20.0, 27.0, 60.0, 60.6) * (1 - ON(t, 31.1, 31.4, 34.3, 34.6));", "const so = 1 - smooth(31.0, 33.0, t);")
s = rep(s, "{ const dk = ON(t, 30.9, 31.6, 44.0, 44.3); dust.update(", "{ const dk = ON(t, 43.4, 44.2, 48.9, 49.5); dust.update(")

# ---- the light and the sky over the story (0-60.6), one preset per run
i = s.index("  const light = [Dk(0.0, ...GOLD)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world54.js', 'w').write(s)
print('world54.js', len(s))
