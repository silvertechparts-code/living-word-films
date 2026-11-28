#!/usr/bin/env python3
# Derives g11/src/world50.js from world49.js (the same floating country, Goshen tents, bed and lamps, Pharaoh's court, the cave), replacing the Genesis 49 gathering of the sons with the Genesis 50 acts:
# the mourning at Jacob's bed, Pharaoh's leave, the procession with chariots and horsemen, Machpelah, the brothers' fear, Joseph's answer, and his last words.
S = '/home/claude/g11/src/'
s = open(S + 'world49.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[4].startswith('// The ten brothers'), L[4][:60]
hdr = ["// Episode 50: Genesis 50 (NRSV-CE). Joseph falls on his father's face, weeps and kisses him; Egypt mourns seventy days (50:1-3). Joseph asks Pharaoh's leave to bury his father in Canaan as he swore, and Pharaoh says: go up (50:4-6).",
 "// A great company goes up with him, with chariots and horsemen; they mourn seven days (50:7-10). His sons bury Jacob in the cave of Machpelah, and Joseph returns to Egypt (50:12-14). The brothers fear that Joseph will pay them back and send word (50:15-17); Joseph weeps; they fall before him (50:17-18).",
 "// Joseph says: do not be afraid; am I in the place of God? You meant evil against me, but God meant it for good, to preserve many people alive (50:19-20); he will provide for them and their children, and speaks kindly (50:21). He lives 110 years and says: God will bring you up to the land he swore; carry up my bones (50:22-25).",
 "// Cinematic interpretation: the lamps at the bed, the mourners, the procession and where the bier is carried, the cave drawn as a picture of the place, the huddle of the brothers and who kneels where, the chest, Joseph's white hair at 110 (Scripture gives none of these). Omissions kept: the embalming and the forty days (50:2-3), the funeral place and the Canaanites' remark (50:10-11), Joseph's great-grandchildren (50:23), the last verse.",
 "// The ten brothers, Benjamin and Joseph are the figures of Genesis 42 to 49; the Egyptians are those of Genesis 47."]
s = '\n'.join(hdr + L[5:])

# ---- night only at the start (the lamps at the bed); the rest is daylight
s = rep(s, "const nightF = t => .5 * ON(t, 44.0, 52.0, 59.6, 60.0);", "const nightF = t => .5 * ON(t, -1.0, 0.0, 6.0, 6.7);")
i = s.index("  const CLOUD = [[0, '#e8d0ac']"); j = s.index("  const colAt = ")
s = s[:i] + """  const CLOUD = [[0, '#6a5a80'], [6.6, '#6a5a80'], [6.9, '#e8d0ac'], [13.4, '#e8d0ac'], [13.7, '#e8d0ac'], [19.2, '#e8d0ac'], [19.4, '#e8a078'], [24.1, '#e8a078'], [24.4, '#d8c4a8'], [37.2, '#d8c4a8'], [37.6, '#e8d0ac'], [50.0, '#e8d0ac'], [50.3, '#e8c8b0'], [60.0, '#e8c8b0'], [60.4, '#e8d0ac'], [90, '#d8c4a8'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0, '#3a3450'], [6.6, '#3a3450'], [6.9, '#6a5c4a'], [19.2, '#6a5c4a'], [19.4, '#5a4444'], [24.1, '#5a4444'], [24.4, '#6a5c4a'], [60.4, '#6a5c4a'], [90, '#6a5c4a'], [110, '#7a5668'], [130, '#6a5c4a']];
""" + s[j:]

cave_txt = s[s.index("  // ---- the cave of Machpelah"):s.index("  function update(t, camera, sid) {")]

NEW = r"""  // ---- Genesis 50 (50:1-26)
  [gu1, gu2, sv].forEach(o => { o.group.visible = false; });
  const HIDEQ = ['hook', 'ask', 'go', 'word', 'fall', 'afraid', 'meant', 'kindly', 'years', 'land', 'bones'];   // close shots in which a figure standing between the camera and the subject is not drawn
  const SHP = [];
  [[-3.0, 7.0], [-2.6, 6.8], [-2.2, 7.0], [-2.9, 7.4], [-2.4, 7.4], [-2.0, 7.3], [-2.7, 7.7]].forEach((p, i) => { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const r = route(0, p); for (let k = 0; k < 8; k++) { const a = i * 1.7 + k * 2.1; r.go(.07, [p[0] + .25 * Math.cos(a), p[1] + .2 * Math.sin(a)]); r.wait(r.keys[r.keys.length - 1][0] + 3.5 + (i % 3)); }
    SHP.push({ s: sh, keys: r.keys, i, sc: .6, ap: 0, show: tt => tt < 6.8 || tt >= 24.3 }); });

  // ---- Joseph at 110 (50:22): the same face and body (seed 930), white hair and beard, the gold chain
  const joOld = person(rng(930), { pants: '#efe6d0', top: '#f4ecd8', skin: '#c58c60', hair: '#d6d2ca', beard: '#e2dfd8', sash: '#d8b048', seed: 930 }, .44); g.add(joOld.group);
  { const b = new GB(rng(791)), N = 20; for (let k = 0; k < N; k++) { const a = k / N * TAU, sn = Math.sin(a), fr = sn > 0 ? sn * sn : 0; b.box(k % 2 ? '#e8c040' : '#d8aa30', [Math.cos(a) * .17, .925 - .17 * fr, sn * .17], [.038, .03, .038], [0, -a, 0], .003); }
    b.box('#f2ce50', [0, .735, .175], [.05, .06, .02], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; joOld.group.add(m); }

  // ---- helpers: places on the road, walks east and west along it, bearers' offsets, rings
  const rdZ = x => { if (x <= PATH[0][0]) return PATH[0][1]; for (let i = 0; i < PATH.length - 1; i++) { const a = PATH[i], b = PATH[i + 1]; if (x <= b[0]) return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]); } return PATH[PATH.length - 1][1]; };
  const rdKeys = (t0, x0, v, off) => { const r = route(t0, [x0, rdZ(x0) + off]); for (const q of PATH) if (q[0] > x0 + .01) r.go(v, [q[0], q[1] + off * .6]); r.go(v, [6.3, -.9 + off * .4]).go(v, [7.0, -2.5]); return r.keys; };
  const rvKeys = (t0, x0, v, off) => { const r = route(t0, [x0, rdZ(x0) + off]); for (let i = PATH.length - 1; i >= 0; i--) if (PATH[i][0] < x0 - .01) r.go(v, [PATH[i][0], PATH[i][1] + off * .6]); r.go(v, [-6.5, .8 + off * .4]); return r.keys; };
  const offKeys = (keys, du, dv) => { let last = null; for (let i = 0; i < keys.length - 1; i++) { const dx = keys[i + 1][1] - keys[i][1], dz = keys[i + 1][2] - keys[i][2]; if (Math.hypot(dx, dz) > .01) { last = [dx, dz]; break; } } if (!last) last = [1, 0];
    return keys.map((k, i) => { if (i < keys.length - 1) { const dx = keys[i + 1][1] - k[1], dz = keys[i + 1][2] - k[2]; if (Math.hypot(dx, dz) > .01) last = [dx, dz]; } const l = Math.hypot(last[0], last[1]), fx = last[0] / l, fz = last[1] / l; return [k[0], k[1] + du * fx - dv * fz, k[2] + du * fz + dv * fx, k[3]]; }); };
  const ringAt = (c, R, th) => [c[0] + R * Math.cos(th * Math.PI / 180), c[1] + R * Math.sin(th * Math.PI / 180)];
  const faceTo = (p, c) => headZ(c[0] - p[0], c[1] - p[1]);
  const ride = { a0x: -.9, a1x: -.9, a0z: .2, a1z: -.2 };

  // ---- props: the bier (50:13), the chest for Joseph's bones (50:25), the chariots (50:9)
  const bierG = new THREE.Group(); { const b = new GB(rng(2501));
    for (const sz of [-.14, .14]) b.box('#6a4a2a', [0, .0, sz], [.8, .022, .022], [0, 0, 0], .003);
    b.box('#8a6a3a', [0, .03, 0], [.52, .022, .3], [0, 0, 0], .004);
    b.box('#e8dcc0', [0, .09, 0], [.46, .08, .2], [0, 0, 0], .004); b.box('#e8dcc0', [.2, .1, 0], [.1, .1, .13], [0, 0, 0], .003);
    b.box('#c8452e', [-.04, .1, 0], [.05, .09, .21], [0, 0, 0], .002); b.box('#d8aa48', [.06, .1, 0], [.02, .09, .21], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; bierG.add(m); bierG.visible = false; g.add(bierG); }
  const CHEST = [-2.98, .72];
  const chestG = new THREE.Group(); { const b = new GB(rng(2502)), x = CHEST[0], z = CHEST[1], y = hC(x, z);
    b.box('#6a4a2a', [x, y + .06, z], [.26, .12, .14], [0, 0, 0], .004); b.box('#7a5a38', [x, y + .13, z], [.27, .03, .15], [0, 0, 0], .004);
    for (const dx of [-.09, .09]) b.box('#d8aa48', [x + dx, y + .08, z], [.025, .14, .152], [0, 0, 0], .002); b.box('#e8c458', [x, y + .1, z + .076], [.03, .04, .006], [0, 0, 0], .001);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; chestG.add(m); chestG.visible = false; g.add(chestG); }
  const CHS = [];
  const mkChariot = k => { const cg = new THREE.Group(), whl = []; { const b = new GB(rng(2510 + k)), rr = rng(2520 + k);
      b.box('#8a6a3a', [0, .17, 0], [.34, .03, .26], [0, 0, 0], .004); b.box('#6a4a28', [.14, .27, 0], [.035, .22, .27], [0, 0, 0], .004);
      for (const sz of [-.125, .125]) b.box('#7a5a32', [0, .3, sz], [.3, .028, .022], [0, 0, 0], .003);
      b.box(k ? '#2e5a9a' : '#c8452e', [0, .185, 0], [.22, .012, .16], [0, 0, 0], .002); b.box('#d8aa48', [.14, .385, 0], [.04, .02, .29], [0, 0, 0], .002);
      b.box('#5a4028', [0, .13, 0], [.03, .03, .4], [0, 0, 0], .003);
      b.box('#7a5a38', [.6, .2, 0], [.9, .022, .022], [0, 0, 0], .003); b.box('#d8aa48', [1.02, .24, 0], [.035, .035, .26], [0, 0, 0], .003);
      const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; cg.add(m);
      for (const sz of [-.2, .2]) { const wb = new GB(rr); wb.add(G.cyl6, '#6a4a2a', [0, 0, 0], [.13, .026, .13], [Math.PI / 2, 0, 0], .004); for (let q = 0; q < 3; q++) wb.box('#d8b070', [0, 0, 0], [.26, .018, .02], [0, 0, q * 1.0472], .002); const w = new THREE.Mesh(wb.build(), lam); w.position.set(0, .13, sz); w.castShadow = true; cg.add(w); whl.push(w); } }
    const hs = [0, 1].map(i => { const h = makeQuad({ rn: rng(2530 + 2 * k + i), len: .95, h: .36, w: .25, legL: .46, legW: .068, col: (i + k) % 2 ? '#7a4a2a' : '#9a5a30', col2: (i + k) % 2 ? '#5a3418' : '#6a4020', neck: [.44, .7, .13], head: [.34, .16, .12], ears: true }); h.group.position.set(.98, 0, i ? .12 : -.12); h.group.scale.setScalar(.62); cg.add(h.group); return h; });
    cg.scale.setScalar(1.45); cg.visible = false; g.add(cg); return { cg, whl, hs }; };
  const addChariot = (k, keys, show, hd = null) => { const o = { c: mkChariot(k), keys, show, hd }; CHS.push(o); return o; };
  const HM = [];
  const addHorse = (k, f, keys, show, c1, c2) => { const h = makeQuad({ rn: rng(2560 + k), len: .95, h: .36, w: .25, legL: .46, legW: .068, col: c1, col2: c2, neck: [.44, .7, .13], head: [.34, .16, .12], ears: true }); h.group.scale.setScalar(.9); h.group.visible = false; g.add(h.group); HM.push({ h, keys, show });
    if (f) act(f, keys, { sp: 6, show, face: tt => hdgAt(keys, tt), y: () => .3, ex: () => mixA({ s: .74 }, ride) }); };

  // ---- 0 - 6.8  the bed at night: Joseph falls on his father's face, weeps and kisses him (50:1); Egypt mourns (50:3)
  const JBW = [BED[0] + .4, BED[1]], JOB = [BED[0] - .3, BED[1] + .45];
  still(jac, JBW, 0, 6.8, { face: () => HE, y: () => .22, ex: () => mixA({ s: 1, lx: -1.5 }, lyA(.5)) });
  still(joL, JOB, 0, 6.8, { face: () => HN, ex: tt => { const lean = ON(tt, .3, 1.3, 3.2, 4.2); return mixA({ lx: .1 + .8 * lean + .05 * Math.sin(tt * 2.6) * lean }, aE(.5 * lean), aF(.5 * ON(tt, 4.3, 4.9, 6.2, 6.8))); } });
  [VQ[0], WIV[0], VQ[1], WIV[1], VQ[2], WIV[2], VQ[3], WIV[3], VQ[4], VQ[5]].forEach((f, k) => { const th = -35 + 21 * k, R = 1.05 + .2 * (k % 3), fin = ringAt(BED, R, th), st = [fin[0] + .9, fin[1] - .1 + .08 * k];
    const keys = route(3.2, st).go(.9, fin).wait(7).keys;
    act(f, keys, { sp: 6, show: W_(3.2, 6.8), face: (tt, q) => q.mv ? null : faceTo([q.x, q.z], BED), ex: tt => mixA({ lx: .06 + .06 * Math.sin(tt * 1.4 + k) }, aU(.55 * ON(tt, 4.0 + .12 * k, 4.6 + .12 * k, 6.3, 6.8)), aF(.4 * ON(tt, 3.4, 3.8, 3.9 + .12 * k, 4.4))) }); });

  // ---- 6.8 - 13.6  Pharaoh's court: Joseph asks leave to bury his father; Pharaoh says: go up (50:4-6)
  const CPJ = [-5.1, -.6];
  still(pha, TH, 6.8, 13.6, { y: () => .06, face: () => HE, ex: t => mixA({ lx: -.03 }, aO(.55 * ON(t, 8.8, 9.2, 10.0, 10.4)), aOne(.75 * ON(t, 11.2, 11.7, 12.6, 13.1))) });
  still(gu1, [-5.75, -1.55], 6.8, 13.6, { face: () => HE }); still(gu2, [-5.75, .35], 6.8, 13.6, { face: () => HE });
  still(ofc, [-6.35, -1.1], 6.8, 13.6, { face: () => HE, ex: () => mixA({}, aF(.4)) });
  act(joL, route(6.5, [-3.9, -.6]).go(.8, CPJ).wait(13.6).keys, { sp: 6, show: W_(6.8, 13.6), face: (tt, q) => q.mv ? null : HW, ex: tt => mixA({ lx: .04 + .12 * ON(tt, 12.8, 13.1, 13.4, 13.6) }, aO(.5 * ON(tt, 7.6, 8.0, 9.2, 9.6)), aF(.5 * ON(tt, 9.4, 9.8, 10.6, 11.0))) });

  // ---- 13.6 - 16.6  the great company goes up: the bier, Joseph and his brothers, the elders, chariots and horsemen (50:7-9)
  const TR0 = 13.0, TRW = W_(13.6, 16.6);
  const bierK = rdKeys(TR0, -3.8, 1.1, 0);
  [[0, .3, .14], [1, .3, -.14], [2, -.3, .14], [3, -.3, -.14]].forEach(([i, du, dv]) => act(br[i], offKeys(bierK, du, dv), { sp: 7, show: TRW, face: tt => hdgAt(bierK, tt), ex: () => mixA({ lx: .03 }, aE(.4)) }));
  [[joL, -5.0, 0], [br[4], -5.6, .32], [br[5], -5.6, -.32], [br[6], -6.2, .32], [br[7], -6.2, -.32], [br[8], -6.8, .3], [br[9], -6.8, -.3], [ben, -5.3, .36]].forEach(([f, x0, off]) => { const ks = rdKeys(TR0, x0, 1.1, off); act(f, ks, { sp: 7, show: TRW, face: tt => hdgAt(ks, tt), ex: () => mixA({ lx: .05 }, aF(.3)) }); });
  [[VQ[2], -2.7, -.34], [VQ[3], -2.7, .34], [VQ[4], -3.0, 0]].forEach(([f, x0, off]) => { const ks = rdKeys(TR0, x0, 1.15, off); act(f, ks, { sp: 7, show: TRW, face: tt => hdgAt(ks, tt), ex: () => mixA({}, aF(.25)) }); });
  { const kA = rdKeys(TR0, .2, 1.6, -.15), kB = rdKeys(TR0, -1.0, 1.6, .15);
    addChariot(0, kA, TRW); addChariot(1, kB, TRW);
    act(VQ[5], kA, { sp: 6, show: TRW, face: tt => hdgAt(kA, tt), y: () => .25, ex: () => mixA({ s: 1 }, ride) }); act(ofc, kB, { sp: 6, show: TRW, face: tt => hdgAt(kB, tt), y: () => .25, ex: () => mixA({ s: 1 }, ride) }); }
  addHorse(0, VQ[0], rdKeys(TR0, -1.9, 1.5, -.5), TRW, '#9a5a30', '#6a4020'); addHorse(1, VQ[1], rdKeys(TR0, -1.9, 1.5, .55), TRW, '#7a4a2a', '#5a3418');

  // ---- 16.6 - 19.35  they mourn seven days at the halt (50:10); the bier on the ground, the sons and the elders about it
  const AT = [7.1, -3.2], ATW = W_(16.6, 19.35);
  [[br[0], .72, 200], [br[1], .72, 250], [br[2], .72, 300], [br[3], .72, 345], [br[4], .72, 30], [br[5], .72, 75], [br[6], 1.1, 215], [br[7], 1.1, 285], [br[8], 1.1, 335], [br[9], 1.1, 40], [ben, 1.1, 85]].forEach(([f, R, th], k) => { const p = ringAt(AT, R, th);
    still(f, p, 16.6, 19.35, { face: () => faceTo(p, AT), ex: tt => mixA({ lx: .08 + .1 * Math.sin(tt * 1.1 + k) }, aU(.55 * ON(tt, 17.0 + .1 * k, 17.6 + .1 * k, 18.3, 18.8)), aF(.5 * ON(tt, 18.6, 19.0, 19.3, 19.4))) }); });
  { const p = ringAt(AT, .62, 180); still(joL, p, 16.6, 19.35, { face: () => faceTo(p, AT), ex: tt => mixA({ lx: .35 + .1 * Math.sin(tt * 1.0) }, aF(.55)) }); }
  [VQ[2], VQ[3], VQ[4], VQ[6], VQ[7], VQ[0]].forEach((f, k) => { const p = ringAt(AT, 1.7 + .15 * (k % 2), 10 + 60 * k); still(f, p, 16.6, 19.35, { face: () => faceTo(p, AT), ex: tt => mixA({ lx: .05 }, aU(.5 * ON(tt, 17.3 + .1 * k, 17.9 + .1 * k, 18.6, 19.0))) }); });
  addChariot(0, [[0, 5.7, -1.7, 'L']], ATW, 1.1); addChariot(1, [[0, 6.2, -.9, 'L']], ATW, 1.2);

  // ---- 19.35 - 21.9  the sons carry Jacob to the cave of Machpelah and lay him there (50:13)
  const CVW = W_(19.35, 21.9);
  const bierK2 = route(19.2, [7.55, -5.2]).go(.8, [8.82, -5.3]).wait(22.1).keys;
  [[0, .3, .14], [1, .3, -.14], [2, -.3, .14], [3, -.3, -.14]].forEach(([i, du, dv]) => act(br[i], offKeys(bierK2, du, dv), { sp: 7, show: CVW, face: () => HE, ex: tt => mixA({ lx: .03 + .22 * ON(tt, 20.6, 21.2, 21.8, 21.9) }, aE(.4 * (1 - smooth(20.9, 21.5, tt)) + .1)) }));
  { const p = [7.8, -5.3]; still(joL, p, 19.35, 21.9, { face: () => HE, ex: tt => mixA({ lx: .06 + .24 * ON(tt, 21.0, 21.5, 21.8, 21.9) }, aF(.5)) }); }
  [[br[4], 7.4, -4.5], [br[5], 7.4, -6.1], [br[6], 7.0, -4.9], [br[7], 7.0, -5.7], [br[8], 6.6, -4.4], [br[9], 6.6, -6.2], [ben, 6.8, -5.3]].forEach(([f, x, z], k) => still(f, [x, z], 19.35, 21.9, { face: () => HE, ex: tt => mixA({ lx: .06 + .16 * ON(tt, 20.8 + .05 * k, 21.4, 21.8, 21.9) }, aF(.4)) }));

  // ---- 21.9 - 24.3  he returned to Egypt, Joseph, his brothers and all who went up with him (50:14): the road west at sunset
  const RTW = W_(21.9, 24.3);
  { const ks = rvKeys(21.5, 2.6, 1.0, 0); act(joL, ks, { sp: 7, show: RTW, face: tt => hdgAt(ks, tt), ex: () => mixA({}, aF(.25)) }); }
  [[br[0], 3.3, .32], [br[1], 3.3, -.32], [br[2], 3.9, .32], [br[3], 3.9, -.32], [br[4], 4.5, .3], [br[5], 4.5, -.3], [br[6], 5.1, .32], [br[7], 5.1, -.32], [br[8], 5.7, .3], [br[9], 5.7, -.3], [ben, 3.0, .38]].forEach(([f, x0, off]) => { const ks = rvKeys(21.5, x0, 1.0, off); act(f, ks, { sp: 7, show: RTW, face: tt => hdgAt(ks, tt), ex: () => mixA({ lx: .04 }, aF(.2)) }); });
  [[VQ[2], 1.9, -.4], [VQ[3], 1.9, .4], [VQ[4], 2.2, 0]].forEach(([f, x0, off]) => { const ks = rvKeys(21.5, x0, 1.05, off); act(f, ks, { sp: 7, show: RTW, face: tt => hdgAt(ks, tt), ex: () => mixA({}, aF(.2)) }); });
  { const kC = rvKeys(21.5, 1.5, 1.4, .1); addChariot(0, kC, RTW); act(VQ[5], kC, { sp: 6, show: RTW, face: tt => hdgAt(kC, tt), y: () => .25, ex: () => mixA({ s: 1 }, ride) }); }

  // ---- 24.3 - 46.1  by the river bank: the brothers huddle in fear (50:15), send word (50:16-17), Joseph weeps, they fall before him (50:17-18); Joseph answers (50:19-21)
  const HC = [-3.3, 1.7], JP = [-3.4, .45], HS = 0;
  const SONS = [br[0], br[1], br[2], br[3], br[4], br[5], br[6], br[7], br[8], br[9], ben];
  const huddle = k => ringAt(HC, k % 2 ? .75 : .42, 360 * k / 11 + 20);
  const kneel = k => k % 2 ? ringAt(JP, .98, 150 - 30 * ((k - 1) / 2)) : ringAt(JP, .62, 165 - 30 * (k / 2));
  const lean = tt => ON(tt, 35.4, 36.0, 41.0, 41.8);
  const rise = tt => smooth(46.2, 47.6, tt);
  const MSP = [JP[0] + .1, JP[1] + .62];
  SONS.forEach((f, k) => { const h = huddle(k), q = kneel(k), tw = 34.0 + .1 * k;
    const keys = k === 9 ? route(24.3, h).wait(28.6).go(.5, MSP).wait(33.9).go(.8, q).wait(60).keys : route(24.3, h).wait(tw).go(.8, q).wait(60).keys;
    act(f, keys, { sp: 6, show: W_(24.3, 50.2), face: (tt, p) => p.mv ? null : (tt < 33.8 ? (k === 9 && tt > 29.5 ? faceTo([p.x, p.z], JP) : faceTo([p.x, p.z], HC)) : faceTo([p.x, p.z], JP)),
      ex: tt => { const hud = ON(tt, 24.3, 24.8, 28.0, 28.4); const bowK = lean(tt) * (1 - rise(tt));
        return mixA({ lx: .1 * hud + 1.05 * bowK + .5 * ON(tt, 41.0, 41.8, 46.0, 46.4) * (1 - rise(tt)) + .02 * Math.sin(tt * 1.3 + k) }, aF(.35 * hud + .3 * ON(tt, 33.5, 34, 34.8, 35.0)), aD(1.0 * bowK), k === 9 ? aO(.5 * ON(tt, 29.9, 30.4, 32.0, 32.4)) : {}); } }); });
  act(joL, [[0, JP[0], JP[1], 'L']], { sp: 6, show: W_(27.7, 50.2), face: () => HS,
    ex: tt => mixA({ lx: .15 * ON(tt, 32.4, 33.0, 35.0, 35.6) }, aO(.5 * ON(tt, 37.9, 38.4, 39.2, 39.7)), aU(.45 * ON(tt, 39.4, 39.9, 40.6, 41.1)), aF(.55 * ON(tt, 32.3, 32.8, 34.8, 35.4) + .45 * ON(tt, 41.6, 42.0, 43.4, 43.9)), aO(.7 * ON(tt, 43.9, 44.4, 45.2, 45.8)), aE(.6 * ON(tt, 46.4, 46.9, 47.6, 48.0)), aOne(.6 * ON(tt, 48.4, 48.9, 49.6, 50.1))) });
  // ---- 43.9 - 46.1  to preserve many people alive (50:20): the green fields and the granary yard, the people
  { const FP = [[VQ[0], [3.3, 5.1]], [VQ[1], [3.9, 5.5]], [VQ[2], [4.4, 6.0]], [VQ[3], [3.1, 6.1]], [WIV[0], [2.9, 4.3]], [WIV[1], [3.7, 4.1]], [WIV[2], [4.5, 4.9]], [WIV[3], [3.5, 6.5]]];
    FP.forEach(([f, p], k) => { const ks = route(43.6, [p[0] - .6, p[1] + .5]).go(.35, p).wait(46.2).keys; act(f, ks, { sp: 6, show: W_(43.9, 46.1), face: (tt, q) => q.mv ? null : HW + .6, ex: tt => mixA({}, aU(.35 * ON(tt, 44.6 + .15 * k, 45.1 + .15 * k, 45.8, 46.1))) }); });
    KID.forEach((f, k) => { const ks = route(43.6, [2.7 + .45 * k, 5.9 - .25 * k]).go(.5, [3.3 + .3 * k, 5.2 + .3 * Math.sin(k)]).wait(46.2).keys; act(f, ks, { sp: 6, show: W_(43.9, 46.1), face: (tt, q) => q.mv ? null : HW - .4 + .3 * k }); }); }
  // ---- 46.1 - 50.2  I will provide for you and your little ones (50:21): the children and the wives come in from the river side
  KID.forEach((f, k) => { const fin = ringAt(JP, .45, 40 + 25 * k); const ks = route(46.2, ringAt(JP, 1.9, 12 + 8 * k)).go(.55, fin).wait(50.2).keys;
    act(f, ks, { sp: 6, show: W_(46.4, 50.2), face: (tt, q) => q.mv ? null : HS, ex: tt => mixA({}, k === 2 ? aOne(.3 * ON(tt, 48.6, 49.0, 49.8, 50.1)) : {}) }); });
  WIV.forEach((f, k) => { const fin = ringAt(JP, 1.5, 25 + 35 * k); const ks = route(46.2, ringAt(JP, 2.4, 20 + 30 * k)).go(.5, fin).wait(50.2).keys;
    act(f, ks, { sp: 6, show: W_(46.4, 50.2), face: (tt, q) => q.mv ? null : faceTo([q.x, q.z], JP), ex: () => mixA({}, aF(.3)) }); });

  // ---- 50.2 - 60.1  Joseph lived 110 years; he says: God will bring you up to the land he swore; carry up my bones (50:22-25)
  { const fa = tt => HS + (HE - HS) * ON(tt, 54.2, 55.0, 56.6, 57.3);
    act(joOld, [[0, JP[0], JP[1], 'L']], { sp: 6, show: W_(50.2, 60.2), face: (tt, p) => fa(tt), ex: tt => mixA({ s: .97, lx: .05 }, aF(.35 * ON(tt, 50.3, 50.8, 52.0, 52.4)), aO(.6 * ON(tt, 52.6, 53.1, 54.0, 54.4)), aP(.8 * ON(tt, 55.0, 55.5, 56.6, 57.0)), aE(.6 * ON(tt, 57.4, 57.9, 59.0, 59.6))) }); }
  SONS.forEach((f, k) => { const p = k % 2 ? ringAt(JP, 1.15, 150 - 28 * ((k - 1) / 2)) : ringAt(JP, .78, 160 - 30 * (k / 2));
    still(f, p, 50.2, 60.2, { face: () => faceTo(p, JP), ex: tt => mixA({ lx: .04 + .06 * ON(tt, 57.4, 58.0, 59.2, 59.7) }, aF(.35 * (1 - ON(tt, 57.4, 57.9, 59.2, 59.7)) + .1), aOne(.55 * ON(tt, 57.4, 57.9, 59.2, 59.7))) }); });

""" + cave_txt
s = between(s, "  // ---- Genesis 49 (49:1-33)", "  function update(t, camera, sid) {", NEW)

# ---- update(): the figures between the camera and a close subject, the props, the lamps and stars follow the Genesis 50 timeline
s = rep(s, "[jac, joL, ben, ...br].forEach(f => { if (f === jac && sid === 'death') return;", "[jac, joL, joOld, ben, ...br, ...VQ, ...WIV, ...KID, ofc].forEach(f => {")
s = rep(s, "    // ---- Genesis 49\n    thr.visible = false;", "    // ---- Genesis 50\n    thr.visible = t >= 6.8 && t < 13.6;")
s = rep(s, "stoolG.visible = false; bedG.visible = true; staffG.visible = t >= 20.0 && t < 60.2 && sid !== 'archer' && sid !== 'joseph'; bowG.visible = t >= 33.0 && t < 60.2; caveG.visible = sid === 'cave'; caveL.intensity = sid === 'cave' ? 2.6 : 0;",
        "stoolG.visible = false; bedG.visible = true; caveG.visible = sid === 'cave'; caveL.intensity = sid === 'cave' ? 2.6 : 0; chestG.visible = t >= 56.6 && t < 60.2;")
s = rep(s, "const lk = smooth(.1, 1.6, t) * (1 - .8 * smooth(55.5, 59.4, t)) * (1 - smooth(59.7, 60.1, t))", "const lk = 1 - smooth(6.3, 6.8, t)")
s = rep(s, "const so = ON(t, 46.0, 53.0, 59.6, 60.0);", "const so = ON(t, -1.0, 0.0, 6.0, 6.7);")
s = rep(s, "dust.update(t, 0, [3.8, .3, 1.8]); dustR.update(t, 0, [8, .3, -5]);",
        "{ const c0 = kp(t, CHS[0].keys), c1 = kp(t, CHS[1].keys), dk = ON(t, 13.6, 14.0, 16.2, 16.6); dust.update(t, dk * .6, [c0.x - .3, .25, c0.z]); dustR.update(t, dk * .8, [c1.x - .4, .2, c1.z]); }")
EXTRA = r"""    // ---- the bier, the chariots and the horsemen of Genesis 50
    { const sg = [...BS].reverse().find(o => t >= o.a && t < o.b); bierG.visible = !!sg; if (sg) { const p = kp(t, sg.keys); bierG.position.set(p.x, gAt(p.x, p.z) + sg.y(t), p.z); bierG.rotation.y = (sg.hd != null ? sg.hd : hdgAt(sg.keys, t)) - Math.PI / 2; } }
    CHS.forEach(o => { const on = o.show(t); o.c.cg.visible = on; if (!on) return; const p = kp(t, o.keys), hd = o.hd != null ? o.hd : hdgAt(o.keys, t); o.c.cg.position.set(p.x, gAt(p.x, p.z) - .01, p.z); o.c.cg.rotation.y = hd - Math.PI / 2;
      const sx = Math.hypot(p.x - o.keys[0][1], p.z - o.keys[0][2]) / .19; o.c.whl.forEach(w => { w.rotation.z = -sx; }); o.c.hs.forEach((h, i) => walkLegs(h.legs, t + i * .4, 11, p.mv ? .55 : 0)); });
    HM.forEach(o => { const on = o.show(t); o.h.group.visible = on; if (!on) return; const p = kp(t, o.keys), hd = hdgAt(o.keys, t); o.h.group.position.set(p.x, gAt(p.x, p.z) - .02, p.z); o.h.group.rotation.y = hd - Math.PI / 2; walkLegs(o.h.legs, t * 1.3, 10, p.mv ? .55 : 0); });
"""
s = rep(s, "    bedL.visible = true; bedL2.visible = true; caveL.visible = true;", EXTRA + "    bedL.visible = true; bedL2.visible = true; caveL.visible = true;")
# the bier's path segments belong with the props (after the acts)
s = rep(s, "  const CHS = [];\n", "  const CHS = [], BS = [];\n")
s = rep(s, "  // ---- 19.35 - 21.9  the sons carry Jacob", "  BS.push({ a: 13.6, b: 16.6, keys: bierK, y: () => .3 }, { a: 16.6, b: 19.35, keys: [[0, AT[0], AT[1], 'L']], y: () => .035, hd: HE });\n  // ---- 19.35 - 21.9  the sons carry Jacob")
s = rep(s, "  // ---- 21.9 - 24.3  he returned", "  BS.push({ a: 19.35, b: 21.9, keys: bierK2, y: tt => .3 - .265 * smooth(20.7, 21.5, tt) });\n  // ---- 21.9 - 24.3  he returned")

# ---- the light and the sky over the story (0-60): night at the bed, morning at court, the road at midday, sunset at the cave, the haze of fear, gold for the answer, dawn for the last words
i = s.index("  const light = [Dk(0, ...GOLD)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = """  const light = [Dk(0, ...DUSK), Dk(6.7, ...DUSK), Dk(6.8, ...MORN), Dk(13.5, ...MORN), Dk(13.6, ...GOLD), Dk(19.25, ...GOLD), Dk(19.35, ...SUNSET), Dk(24.2, ...SUNSET), Dk(24.3, ...HAZE), Dk(37.4, ...HAZE), Dk(37.5, ...GOLD), Dk(50.1, ...GOLD), Dk(50.2, ...MORN), Dk(60.0, ...MORN), Dk(60.1, ...HAZE), Dk(90, ...HAZE)];
  const bg = [[0, ['#141e4c', '#6a4a70']], [6.7, ['#141e4c', '#6a4a70']], [6.8, ['#8a98b8', '#f0c8a0']], [13.5, ['#8a98b8', '#f0c8a0']], [13.6, ['#5a86c4', '#f6c890']], [19.25, ['#5a86c4', '#f6c890']], [19.35, ['#3a56a4', '#f08a62']], [24.2, ['#3a56a4', '#f08a62']], [24.3, ['#8a98b8', '#d8c8b0']], [37.4, ['#8a98b8', '#d8c8b0']], [37.5, ['#5a86c4', '#f6c890']], [50.1, ['#5a86c4', '#f6c890']], [50.2, ['#9a98c0', '#f8c8a0']], [60.0, ['#9a98c0', '#f8c8a0']], [60.1, ['#8a98b8', '#d8c8b0']], [90, ['#8a98b8', '#d8c8b0']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
"""
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world50.js', 'w').write(s)
print('world50.js', len(s))
