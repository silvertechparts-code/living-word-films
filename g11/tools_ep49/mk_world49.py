#!/usr/bin/env python3
# Derives g11/src/world49.js from world48.js (the same floating country, Goshen tents, bed and lamps), replacing the Genesis 48 bedside blessing with the Genesis 49 gathering of the twelve sons.
S = '/home/claude/g11/src/'
s = open(S + 'world48.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[4].startswith('// Cinematic interpretation'), L[4][:60]
hdr = ["// Episode 49: Genesis 49 (NRSV-CE). Jacob calls his sons to gather round, to tell them what will befall them (49:1-2); he speaks to Reuben (49:3-4), to Simeon and Levi (49:5-7) and to Judah, whose brothers will praise him and from whom the ruler's staff will not depart (49:8-12).",
 "// Between the sayings Jacob prays: I wait for your salvation, Lord (49:18). He speaks of Joseph, whom archers attacked and whose bow stayed firm by the God of Jacob (49:22-24). These are the twelve tribes of Israel, and he blessed each with the blessing suited to him (49:28).",
 "// He charges them to bury him with his fathers in the cave of Machpelah, which Abraham bought (49:29-32); then he drew his feet up into the bed, breathed his last and was gathered to his people (49:33).",
 "// Cinematic interpretation: the Goshen tents at evening, the bed and the two lamps, the circle of the sons and who stands where (Scripture gives neither), the carved staff, the hung bow and the cave drawn as a picture of the place. The chapter's omissions are kept: the reason for Reuben's loss, Shechem, the vine and the wine of Judah, the sayings on the other sons, Benjamin the wolf.",
 "// The ten brothers, Benjamin and Joseph are the figures of Genesis 42 to 48; the order on the bed's east side is staging only."]
s = '\n'.join(hdr + L[5:])

# ---- evening comes in over the story: golden hour, sunset, dusk with the lamps
s = rep(s, "const nightF = t => .5 * ON(t, 40.0, 46.0, 59.6, 60.0);", "const nightF = t => .5 * ON(t, 44.0, 52.0, 59.6, 60.0);")
i = s.index("  const CLOUD = [[0, '#e8d0ac']"); j = s.index("  const colAt = ")
s = s[:i] + """  const CLOUD = [[0, '#e8d0ac'], [16, '#e8d0ac'], [28, '#e8a078'], [44, '#e8a078'], [52, '#6a5a80'], [59.6, '#6a5a80'], [60.4, '#e8d0ac'], [90, '#d8c4a8'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0, '#6a5c4a'], [16, '#6a5c4a'], [28, '#5a4444'], [44, '#5a4444'], [52, '#3a3450'], [59.6, '#3a3450'], [60.4, '#6a5c4a'], [90, '#6a5c4a'], [110, '#7a5668'], [130, '#6a5c4a']];
""" + s[j:]

# ---- the Genesis 49 acts replace the bedside of Genesis 48
NEW = r"""  // ---- Genesis 49 (49:1-33): the bed in Goshen at evening; the twelve sons come and stand about it in two rows; Israel speaks to each in turn, prays, charges them, and lies back and dies
  // the figures of earlier chapters that are not in this one stay out of the picture
  [pha, ofc, ...VQ, ...WIV, ...KID, gu1, gu2, sv].forEach(o => { o.group.visible = false; });
  const HIDEQ = ['eyes', 'scatter', 'pray', 'joseph', 'archer', 'charge', 'death'];   // close shots in which a figure standing between the camera and the subject is not drawn
  const SHP = [];
  [[-3.0, 7.0], [-2.6, 6.8], [-2.2, 7.0], [-2.9, 7.4], [-2.4, 7.4], [-2.0, 7.3], [-2.7, 7.7]].forEach((p, i) => { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const r = route(0, p); for (let k = 0; k < 8; k++) { const a = i * 1.7 + k * 2.1; r.go(.07, [p[0] + .25 * Math.cos(a), p[1] + .2 * Math.sin(a)]); r.wait(r.keys[r.keys.length - 1][0] + 3.5 + (i % 3)); }
    SHP.push({ s: sh, keys: r.keys, i, sc: .6, ap: 0, show: null }); });

  // ---- the bed: Israel sits at its east end, propped up, and at the end draws his feet up and lies back toward the west end (49:33)
  const JBE = [BED[0] + .34, BED[1]], JBW = [BED[0] - .2, BED[1]];
  const lieJ = tt => smooth(55.4, 57.4, tt);
  const C0 = [JBE[0], JBE[1]], RING = (R, th) => [C0[0] + R * Math.cos(th * Math.PI / 180), C0[1] + R * Math.sin(th * Math.PI / 180)];
  const toJ = (q) => toward(q.x, q.z, JBE);
  // Israel
  const aJ = act(jac, route(0, JBE).wait(55.4).go(.34, JBW).wait(62).keys, { sp: 6, show: W_(0, 62), face: () => HE, y: tt => .22 * lieJ(tt) + .2 * (1 - lieJ(tt)),
    ex: tt => { const lie = lieJ(tt), sit = 1 - lie;
      return mixA({ s: 1 - .26 * sit, lx: -1.5 * lie + sit * (.04 + .1 * ON(tt, 30.0, 31.0, 33.4, 34.4)) },
        aE(.5 * ON(tt, .9, 1.5, 4.0, 4.8)), aOne(.6 * ON(tt, 7.4, 8.0, 11.0, 12.0)), aOne(.7 * ON(tt, 14.0, 14.6, 19.0, 20.0)), aOne(.75 * ON(tt, 21.8, 22.4, 26.2, 27.0)),
        aU(.5 * ON(tt, 30.6, 31.4, 33.0, 34.0)), aOne(.6 * ON(tt, 35.4, 36.0, 39.4, 40.4)), aO(.85 * ON(tt, 42.2, 42.9, 45.8, 46.8)), aOne(.6 * ON(tt, 48.4, 49.0, 52.4, 53.4)),
        lyA(lie * (.7 * ON(tt, 56.4, 57.0, 58.4, 59.2)))); } });
  aJ.rid = true;
  // ---- the twelve sons: [figure, ring radius, ring angle (0 = east of Israel, + = south), delay before the walk, lane start]
  const SONS = [[br[0], .55, 0], [br[1], .55, -20], [br[2], .55, 60], [br[3], .55, 40], [br[4], .55, -60], [br[5], .88, -50], [br[6], .88, 0], [br[7], .88, 50], [br[8], .55, 20], [br[9], .88, -25], [joL, .88, 25], [ben, .55, -40]];
  const LANE0 = [[-3.45, .9], [-2.95, .9], [-3.45, .62], [-2.95, .62], [-3.45, .34], [-2.95, .34], [-3.45, .06], [-2.95, .06], [-3.45, -.22], [-2.95, -.22], [-3.45, -.5], [-2.95, -.5]];   // two columns of six, first row nearest the bed
  const ORD = SONS.map((s, k) => [k, RING(s[1], s[2])[1]]).sort((a, b) => b[1] - a[1]).map(x => x[0]), LP = []; ORD.forEach((k, i) => { LP[k] = i; });   // the son whose place is furthest south leaves the lane first
  const APART = { 2: [-3.22, 5.12], 3: [-3.5, 5.05] };      // Levi and Simeon stand apart (49:5), south of the ring, from b1 to the twelve tribes
  const bowAll = tt => ON(tt, 22.8, 23.6, 27.0, 27.8), prayK = tt => ON(tt, 29.2, 30.0, 32.8, 33.6), grieve = tt => ON(tt, 54.6, 55.6, 59.0, 59.8);
  SONS.forEach(([f, R, th], k) => {
    const lane = LANE0[LP[k]], fin = RING(R, th), v = .75;
    let r = route(0, lane).go(v, [-3.2 + (lane[0] + 3.2) * .5, 2.2]).go(v, [-3.1 + (lane[0] + 3.2) * .3, 3.3]);
    r.go(.5, fin);
    if (k === 0) r.wait(6.6).go(.25, RING(.43, 0)).wait(12.6).go(.25, fin);                    // Reuben steps forward to hear his father (49:3-4), then steps back
    if (k === 1) r.wait(20.6).go(.25, RING(.42, -20)).wait(27.8).go(.25, fin);                 // Judah steps forward (49:8-10), then back
    if (k === 2 || k === 3) r.wait(13.2).go(.45, APART[k]).wait(40.0).go(.45, fin);            // Simeon and Levi step apart, and come back for the twelve tribes (49:28)
    r.wait(62);
    const ex = tt => { const rb = ON(tt, 9.0, 9.8, 12.2, 13.2), ap = k === 2 || k === 3 ? ON(tt, 14.2, 15.0, 38.0, 39.4) : 0;
      return mixA({ lx: (k === 0 ? .22 * rb : 0) + (k !== 1 ? .16 * bowAll(tt) : 0) + .11 * prayK(tt) + .1 * ap + .14 * grieve(tt) + .1 * ON(tt, 42.8, 43.6, 45.8, 46.6) + .02 * Math.sin(tt * 1.2 + k) },
        aF(.3 * (k === 0 ? rb : 0) + .35 * prayK(tt) + .3 * grieve(tt)), k === 1 ? aOne(.45 * ON(tt, 22.0, 22.8, 26.4, 27.2)) : {}); };
    act(f, r.keys, { sp: 6, show: W_(0, 62), face: (tt, q) => q.mv ? null : toJ(q), ex });
  });
  // ---- props: Judah's staff with the carved lion's cub (49:9-10), Joseph's bow hung on a post (49:23-24)
  const staffG = new THREE.Group(); { const b = new GB(rng(1751)), x = -3.98, z = 3.72, y = hC(x, z);
    b.box('#6a4a2a', [x, y + .3, z], [.022, .6, .022], [0, 0, 0], .002);
    b.box('#c8a050', [x, y + .63, z], [.07, .05, .05], [0, 0, 0], .003); b.box('#c8a050', [x + .045, y + .66, z], [.045, .05, .045], [0, 0, 0], .003);   // the cub: body and head
    b.box('#a88038', [x + .06, y + .69, z - .016], [.012, .02, .012], [0, 0, 0], .001); b.box('#a88038', [x + .06, y + .69, z + .016], [.012, .02, .012], [0, 0, 0], .001);   // its ears
    b.box('#a88038', [x - .045, y + .62, z], [.03, .028, .03], [0, 0, 0], .002);   // its tail
    for (const sz of [-.02, .02]) for (const dy of [0, .02]) b.box('#c8a050', [x - .02, y + .6 - dy, z + sz], [.014, .02, .012], [0, 0, 0], .001);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; staffG.add(m); staffG.visible = false; g.add(staffG); }
  const bowG = new THREE.Group(); { const b = new GB(rng(1752)), x = -2.8, z = 4.62, y = hC(x, z);
    b.box('#5a3a20', [x + .05, y + .34, z], [.026, .68, .026], [0, 0, 0], .002);
    for (let k = 0; k < 9; k++) { const u = k / 8, yy = y + .14 + .46 * u, zz = z + .1 * Math.sin(Math.PI * u); b.box('#7a4a26', [x - .02, yy, zz], [.02, .075, .02], [0, 0, 0], .002); }
    b.box('#d8cdb0', [x - .02, y + .37, z], [.006, .46, .006], [0, 0, 0], .001);
    b.box('#5a3a20', [x + .01, y + .14, z], [.03, .02, .03], [0, 0, 0], .002); b.box('#5a3a20', [x + .01, y + .6, z], [.03, .02, .03], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; bowG.add(m); bowG.visible = false; g.add(bowG); }
  // ---- the cave of Machpelah (49:29-32) drawn as a picture of the place: a hillside of stone with a dark mouth, lit warm (a cinematic interpretation; Scripture gives no description)
  const CAVEP = [9.45, -5.3];
  const caveG = new THREE.Group(); { const b = new GB(rng(1749)), x = CAVEP[0], z = CAVEP[1], y = hC(x, z);
    for (const [dx, dy, dz, sx, sy, sz, c] of [[.16, .2, 0, .34, .3, .46, '#b8a888'], [.1, .08, .34, .24, .2, .22, '#a89878'], [.1, .08, -.34, .24, .2, .22, '#a89878'], [.26, .42, .06, .24, .2, .3, '#c4b494'], [.02, .02, .55, .2, .13, .18, '#9a8a6a'], [.02, .02, -.55, .2, .13, .18, '#9a8a6a'], [.3, .16, .26, .22, .2, .2, '#b8a888'], [.3, .16, -.26, .22, .2, .2, '#b8a888']])
      b.add(G.ico0, c, [x + dx, y + dy, z + dz], [sx, sy, sz], [0, dx * 3, 0], .02);
    b.box('#1a120c', [x - .1, y + .1, z], [.06, .2, .26], [0, 0, 0], .002);
    b.box('#d8c8a0', [x - .13, y + .23, z], [.08, .05, .36], [0, 0, 0], .003);
    for (const sz of [-.17, .17]) b.box('#c8b890', [x - .13, y + .1, z + sz], [.08, .2, .06], [0, 0, 0], .003);
    b.box('#d8c490', [x - .42, y + .005, z], [.5, .016, .6], [0, 0, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; caveG.add(m); caveG.visible = false; g.add(caveG); }
  const caveL = new THREE.PointLight(0xffc880, 0, 3.0, 1.4); caveL.position.set(CAVEP[0] - .9, hC(CAVEP[0], CAVEP[1]) + .6, CAVEP[1] + .1);

"""
s = between(s, "  // ---- Genesis 48 (48:1-22)", "  function update(t, camera, sid) {", NEW)

# ---- update(): the Genesis 48 props and phases go; the lamps, stars and night follow the Genesis 49 timeline
s = rep(s, "[jac, joL, mn, ep, ...WIV, ...KID].forEach(f => {", "[jac, joL, ben, ...br].forEach(f => { if (f === jac && sid === 'death') return;")
s = rep(s, "    // ---- Genesis 48\n    thr.visible = false;", "    // ---- Genesis 49\n    thr.visible = false;")
s = rep(s, "stoolG.visible = false; bedG.visible = true;", "stoolG.visible = false; bedG.visible = true; staffG.visible = t >= 20.0 && t < 60.2 && sid !== 'archer' && sid !== 'joseph'; bowG.visible = t >= 33.0 && t < 60.2; caveG.visible = sid === 'cave'; caveL.intensity = sid === 'cave' ? 2.6 : 0;")
s = rep(s, "const lk = smooth(1.0, 6.0, t) * (1 - smooth(59.7, 60.1, t))", "const lk = smooth(.1, 1.6, t) * (1 - .8 * smooth(55.5, 59.4, t)) * (1 - smooth(59.7, 60.1, t))")
s = rep(s, "const so = ON(t, 41.0, 47.0, 59.6, 60.0);", "const so = ON(t, 46.0, 53.0, 59.6, 60.0);")
s = rep(s, "bedL.visible = true; bedL2.visible = true;", "bedL.visible = true; bedL2.visible = true; caveL.visible = true;")
s = rep(s, "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL, bedL2]", "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL, bedL2, caveL]")
# ---- the light and the sky over the story (0-60): golden hour, sunset, dusk with the lamps, then the haze of the reflection
i = s.index("  const light = [Dk(0, ...GOLD)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = """  const light = [Dk(0, ...GOLD), Dk(16.0, ...GOLD), Dk(28.0, ...SUNSET), Dk(44.0, ...SUNSET), Dk(52.0, ...DUSK), Dk(59.6, ...DUSK), Dk(60.1, ...HAZE), Dk(90, ...HAZE)];
  const bg = [[0, ['#5a86c4', '#f6c890']], [16.0, ['#5a86c4', '#f6c890']], [28.0, ['#3a56a4', '#f08a62']], [44.0, ['#3a56a4', '#f08a62']], [52.0, ['#141e4c', '#6a4a70']], [59.6, ['#141e4c', '#6a4a70']], [60.1, ['#8a98b8', '#d8c8b0']], [90, ['#8a98b8', '#d8c8b0']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
"""
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world49.js', 'w').write(s)
print('world49.js', len(s))
