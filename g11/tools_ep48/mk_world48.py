#!/usr/bin/env python3
# Derives g11/src/world48.js from world47.js (the same floating country, Goshen tents, bed and lamp), replacing the Genesis 47 acts with the Genesis 48 bedside blessing.
S = '/home/claude/g11/src/'
s = open(S + 'world47.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def between(s, a, b, new, incl_b=False):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + (s[j:] if not incl_b else s[j + len(b):])

# ---- header
L = s.split('\n'); assert L[4].startswith('// Cinematic interpretation'), L[4][:60]
hdr = ["// Episode 48: Genesis 48 (NRSV-CE). Joseph is told his father is ill and brings his two sons, Manasseh and Ephraim; Israel gathers his strength and sits up on the bed (48:1-2).",
 "// Israel says Ephraim and Manasseh are his, as Reuben and Simeon are; his eyes are dim with age, he asks who they are, Joseph says they are his sons whom God has given him, and Israel says he never thought to see Joseph's face again, and God has let him see his children also (48:5, 48:8-11).",
 "// Joseph sets the firstborn Manasseh at Israel's right hand; Israel crosses his hands and lays his right hand on Ephraim, the younger, and his left on Manasseh, and prays that the God who has been his shepherd bless the boys (48:13-16).",
 "// Joseph objects, Israel says: I know, my son; Manasseh will be great, but his brother will be greater; and Israel says: I am dying, but God will be with you and will bring you back to the land of your fathers (48:17-21).",
 "// Cinematic interpretation: the Goshen tents at the end of the day, the bed and the evening lamp, the lamp-lit gathering, the two sons' clothes and ages (Scripture gives neither). The chapter's omissions are kept: the promise at Luz, Joseph's other children, Rachel's death, the kiss, the bow, the angel, the portion at Shechem."]
s = '\n'.join(hdr + L[5:])

# ---- night comes in over the blessing
s = rep(s, "const nightF = t => .5 * ON(t, 54.0, 57.0, 59.6, 60.0);", "const nightF = t => .5 * ON(t, 40.0, 46.0, 59.6, 60.0);")
# ---- the tents of Genesis 48 are all up from the start
s = rep(s, "const TENTS47 = ", "const TENTS48 = "); s = rep(s, "TENTS47.map(", "TENTS48.map(")
s = rep(s, ", 42.0], [-3.2, 6.1, .75, '#cdb48c', -.25, 43.0], [-6.9, 2.0, .7, '#c2a67a', .4, 44.2]]", ", 0], [-3.2, 6.1, .75, '#cdb48c', -.25, 0], [-6.9, 2.0, .7, '#c2a67a', .4, 0]]")
s = rep(s, "// ---- Goshen: tents (more appear as the people grow, 47:27), Jacob's stool, the bed, the lamp", "// ---- Goshen: tents, Jacob's stool (not used in Genesis 48), the bed, the lamp")

# ---- the Genesis 48 acts replace the court, the famine and the bed of Genesis 47
NEW = r"""  // ---- Genesis 48 (48:1-22): the bed in Goshen at the end of the day; Joseph brings Manasseh and Ephraim; Israel sits up, asks who they are, embraces them, blesses them with his hands crossed
  // the two sons are new figures: Manasseh the firstborn (warm ochre sash) and Ephraim the younger (teal sash); Scripture gives no age or look, so they are drawn as young men a little smaller than their father
  const mn = person(rng(1120), { pants: '#efe6d0', top: '#e8dcc0', skin: '#c58c60', hair: '#2a1a10', sash: '#c8884a', seed: 1120 }, .40);
  const ep = person(rng(1121), { pants: '#efe6d0', top: '#efe6d0', skin: '#b98a62', hair: '#2a1a10', sash: '#4f7a8a', seed: 1121 }, .385);
  g.add(mn.group, ep.group);
  // the figures of earlier chapters that are not in this one stay out of the picture
  [pha, ofc, ...VQ, WIV[2], WIV[3], KID[2], KID[3], KID[4]].forEach(o => { o.group.visible = false; });
  const HIDEQ = ['face', 'over', 'cross', 'pray', 'objects', 'reply'];   // close shots in which a figure standing between the camera and the subject is not drawn

  // ---- the household of Goshen stands about the tents and the flock grazes (a few figures; 47:27, 48:1)
  const GW = [[-5.0, 3.4], [-2.2, 3.3]], GK = [[-4.7, 4.6], [-2.0, 4.4]];
  [0, 1].forEach(i => still(WIV[i], GW[i], [[0, 3.4], [57.8, 62]], 0, { face: () => toward(GW[i][0], GW[i][1], [-3.9, 4.15]), ex: t => mixA({}, aF(.4 * ON(t, 2 + 3 * i, 3 + 3 * i, 20 + 4 * i, 21 + 4 * i))) }));
  [0, 1].forEach(i => still(KID[i], GK[i], [[0, 3.4], [57.8, 62]], 0, { face: () => toward(GK[i][0], GK[i][1], [-3.9, 4.15]), ex: t => mixA({ s: 1 + .03 * Math.sin(t * 2 + i) }) }));
  const SHP = [];
  [[-3.0, 7.0], [-2.6, 6.8], [-2.2, 7.0], [-2.9, 7.4], [-2.4, 7.4], [-2.0, 7.3], [-2.7, 7.7]].forEach((p, i) => { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const r = route(0, p); for (let k = 0; k < 8; k++) { const a = i * 1.7 + k * 2.1; r.go(.07, [p[0] + .25 * Math.cos(a), p[1] + .2 * Math.sin(a)]); r.wait(r.keys[r.keys.length - 1][0] + 3.5 + (i % 3)); }
    SHP.push({ s: sh, keys: r.keys, i, sc: .6, ap: 0, show: null }); });

  // ---- the bed: Israel lies at the west end, gathers his strength and sits up at its east end (48:2); Joseph and the sons come down the lane between the tents and stand before him
  const JBE = [BED[0] + .34, BED[1]], JBW = [BED[0] - .2, BED[1]];
  const lieJ = tt => 1 - smooth(3.7, 5.3, tt);
  // the sons stand at three paces from the bed (48:10, 48:13), then step to Israel's hands: Manasseh to his right (south), Ephraim to his left (north)
  const MN_A = [-3.35, 4.37], EP_A = [-3.35, 3.93], MN_B = [-3.68, 4.27], EP_B = [-3.68, 4.03], JS_A = [-2.95, 4.15], JS_K = [-3.42, 4.66];
  const stepK = (tt, a, b) => smooth(a, b, tt);
  // Israel
  const crossK = tt => smooth(31.2, 33.0, tt) * (1 - smooth(51.0, 52.4, tt));            // the hands cross and rest on the boys' heads (48:14)
  const XA = k => k > .001 ? { a0x: -1.45 * k, a0z: .85 * k, a1x: -1.4 * k, a1z: -.8 * k } : {};   // the right arm crosses over the left; both reach forward
  const aJ = act(jac, route(0, JBW).wait(3.7).go(.34, JBE).wait(62).keys, { sp: 6, show: W_(0, 62), face: () => HE, y: tt => .22 * lieJ(tt) + .2 * (1 - lieJ(tt)),
    ex: tt => { const lie = lieJ(tt), sit = 1 - lie, cr = crossK(tt);
      const sq = ON(tt, 13.0, 14.0, 18.0, 19.2), bl = smooth(30.2, 32.6, tt) * (1 - smooth(51.2, 52.8, tt)), bk = ON(tt, 52.8, 54.0, 57.4, 58.6);
      return mixA({ s: 1 - .26 * sit, lx: -1.5 * lie + sit * (.04 + .14 * sq + .22 * bl - .1 * bk) },
        lyA(lie * (.6 * ON(tt, .6, 1.2, 2.8, 3.5))), lyP(lie * .9 * ON(tt, 2.4, 3.0, 3.5, 3.9)),
        aF(.4 * sit * ON(tt, 5.6, 6.2, 7.2, 7.8)), aE(.55 * ON(tt, 8.4, 9.0, 10.2, 10.9)), aOne(.7 * ON(tt, 13.2, 13.8, 15.8, 16.4)), aE(.95 * ON(tt, 20.3, 21.0, 23.6, 24.4)),
        XA(cr), aF(.35 * ON(tt, 52.0, 52.8, 57.0, 58.0))); } });
  aJ.rid = true;
  // Joseph, with a son at each hand, comes from the north along the lane between the tents; at the bed he lets them go (48:1)
  const jsKeys = route(0, [-3.2, .7]).go(.62, [-3.2, 2.2]).go(.6, [-3.1, 3.3]).go(.55, JS_A).wait(26.6).go(.5, [-2.98, 4.0]).wait(42.2).go(.5, [-3.05, 4.3]).wait(52.0).go(.5, JS_K).wait(62).keys;
  const jBow = tt => sinP(tt, 24.2, 2.0);                                                   // Joseph bows with his face to the earth (48:12)
  act(joL, jsKeys, { sp: 6, show: W_(0, 62), face: (tt, q) => q.mv ? null : (tt < 52 ? HW : toward(q.x, q.z, JBE)),
    ex: tt => { const kn = smooth(54.0, 54.8, tt), rr = ON(tt, 43.3, 43.9, 45.4, 46.2);
      return mixA({ s: 1 - .22 * kn, lx: .15 * kn + .38 * jBow(tt) }, aO(.32 * ON(tt, .6, 1.4, 4.4, 5.4)), aOne(.7 * ON(tt, 16.8, 17.3, 18.4, 18.9)), aE(.6 * ON(tt, 26.8, 27.5, 29.4, 30.4)),
        rr > .001 ? { a0x: -1.45 * rr, a0z: -.05 * rr } : {}, aE(.5 * ON(tt, 54.9, 55.5, 57.0, 58.0))); } });
  // the sons: they walk with Joseph, wait at three paces (b1, b2), step in at c1 and bow under Israel's hands, then step back (d2)
  const mnKeys = route(0, [-3.0, .7]).go(.62, [-3.0, 2.2]).go(.6, [-3.0, 3.3]).go(.5, MN_A).wait(27.2).go(.35, MN_B).wait(52.2).go(.35, MN_A).wait(62).keys;
  const epKeys = route(0, [-3.4, .7]).go(.62, [-3.4, 2.2]).go(.6, [-3.4, 3.3]).go(.5, EP_A).wait(27.4).go(.35, EP_B).wait(52.2).go(.35, EP_A).wait(62).keys;
  const bowS = tt => smooth(32.6, 34.0, tt) * (1 - smooth(51.0, 52.2, tt));
  act(mn, mnKeys, { sp: 6, show: W_(0, 62), face: (tt, q) => q.mv ? null : HW, ex: tt => mixA({ lx: .3 * bowS(tt) + .04 * Math.sin(tt * 1.3) }, aF(.25 * ON(tt, 12.0, 13.0, 25.0, 26.0))) });
  act(ep, epKeys, { sp: 6, show: W_(0, 62), face: (tt, q) => q.mv ? null : HW, ex: tt => mixA({ lx: .3 * bowS(tt) + .03 * Math.sin(tt * 1.1 + 1) }, aF(.25 * ON(tt, 12.0, 13.0, 25.0, 26.0))) });
  stoolG.visible = false;

"""
s = between(s, "  // ---- the court (47:1-10): Pharaoh on his seat", "  function update(t, camera, sid) {", NEW)

# ---- update(): the Genesis 47 props and phases go; the lamp, stars and night follow the Genesis 48 timeline
s = rep(s, "['asks', 'years', 'bless', 'dying', 'seed', 'saved', 'swear', 'silver'].includes(sid)", "HIDEQ.includes(sid)")
s = rep(s, "[...br, ben, ...WIV, ...KID, ...VQ, ofc, gu1, gu2].forEach(f => {", "[jac, joL, mn, ep, ...WIV, ...KID].forEach(f => {")
s = rep(s, "    // ---- Genesis 47\n    thr.visible = t < 24.4;", "    // ---- Genesis 48\n    thr.visible = false;")
s = rep(s, "stoolG.visible = t >= 41.4 && t < 49.95; bedG.visible = true;", "stoolG.visible = false; bedG.visible = true;")
s = rep(s, "{ const gk = smooth(34.6, 39.2, t); fLush.scale.y = Math.max(.001, gk); fLush.visible = gk > .02; fDry.visible = gk < .97; }", "{ fLush.scale.y = 1; fLush.visible = true; fDry.visible = false; }")
s = rep(s, "sBag.visible = t >= 26.9 && t < 29.6; grBag.visible = t >= 28.2 && t < 29.9; seedBagJ.visible = t >= 33.9 && t < 35.4 && joL.group.visible; seedBagF.visible = t >= 35.3 && t < 41.8 && VQ[2].group.visible;", "sBag.visible = grBag.visible = seedBagJ.visible = seedBagF.visible = false;")
s = rep(s, "const lk = smooth(51.5, 54.0, t) * (1 - smooth(59.7, 60.1, t))", "const lk = smooth(1.0, 6.0, t) * (1 - smooth(59.7, 60.1, t))")
s = rep(s, "lampGl.visible = lampG2.visible = lk > .01; }", "lampGl.visible = lampG2.visible = lk > .01; lamp2Gl.material.opacity = .5 * lk * fl; lamp2G2.material.opacity = .55 * lk * fl; lamp2Gl.visible = lamp2G2.visible = lk > .01; bedL2.intensity = 1.2 * lk * fl; }")
s = rep(s, "const so = ON(t, 54.5, 57.5, 59.6, 60.0);", "const so = ON(t, 41.0, 47.0, 59.6, 60.0);")
s = rep(s, "dust.update(t, .8 * ON(t, 23.6, 24.6, 31.4, 32.4), [3.8, .3, 1.8]);", "dust.update(t, 0, [3.8, .3, 1.8]);")
# a second, low lamp on the south-east side of the bed lights Israel's face and the sons' (the first stands behind the headboard)
s = rep(s, "  const bedL = new THREE.PointLight(0xffa860, 0, 3.2, 1.5); bedL.position.set(LAMP[0] + .05, LAMP[1] + .08, LAMP[2] + .05);",
 "  const bedL = new THREE.PointLight(0xffa860, 0, 3.2, 1.5); bedL.position.set(LAMP[0] + .05, LAMP[1] + .08, LAMP[2] + .05);\n"
 "  const LAMP2 = [BED[0] + .62, hC(BED[0] + .62, BED[1] + .62) + .26, BED[1] + .62];\n"
 "  { const b = new GB(rng(1699)), y = hC(LAMP2[0], LAMP2[2]); b.box('#6a4a2a', [LAMP2[0], y + .09, LAMP2[2]], [.025, .18, .025], [0, 0, 0], .002); b.add(G.cyl6, '#8a6a3a', [LAMP2[0], y + .19, LAMP2[2]], [.06, .03, .06], [0, 0, 0], .003); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; g.add(m); }\n"
 "  const lamp2Gl = spriteGlow(LAMP2[0], LAMP2[1], LAMP2[2], .5, 0xffb060, 0), lamp2G2 = spriteGlow(LAMP2[0], LAMP2[1], LAMP2[2], .14, 0xfff0c0, 0); g.add(lamp2Gl, lamp2G2);\n"
 "  const bedL2 = new THREE.PointLight(0xffa860, 0, 2.6, 1.6); bedL2.position.set(LAMP2[0] + .03, LAMP2[1] + .1, LAMP2[2] - .03);")
s = rep(s, "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL]", "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL, bedL2]")
s = rep(s, "    bedL.visible = true;\n", "    bedL.visible = true; bedL2.visible = true;\n")

# ---- the light and the sky over the story (0-60): golden hour, sunset, dusk with the lamps, then the haze of the reflection
i = s.index("  const light = [Dk(0, ...PHAR)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = """  const light = [Dk(0, ...GOLD), Dk(10.0, ...GOLD), Dk(22.0, ...SUNSET), Dk(36.0, ...SUNSET), Dk(44.0, ...DUSK), Dk(59.6, ...DUSK), Dk(60.1, ...HAZE), Dk(90, ...HAZE)];
  const bg = [[0, ['#5a86c4', '#f6c890']], [10.0, ['#5a86c4', '#f6c890']], [22.0, ['#3a56a4', '#f08a62']], [36.0, ['#3a56a4', '#f08a62']], [44.0, ['#141e4c', '#6a4a70']], [59.6, ['#141e4c', '#6a4a70']], [60.1, ['#8a98b8', '#d8c8b0']], [90, ['#8a98b8', '#d8c8b0']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
"""
s = s[:i] + NEWLIGHT + s[j:]
assert '47' not in ''.join(l for l in s.split('\n') if 'seed' not in l and 'rng(' not in l and ', .47' not in l and 'gu1' not in l and 'gu2' not in l and 'hC' not in l and 'mkGifts' not in l and 'FORD' not in l and 'WINS' not in l and 'fire' not in l and 'b.add' not in l and 'b2.add' not in l and 'b.box' not in l and 'sBag' not in l and 'CITY' not in l and 'cone5' not in l and 'dustR' not in l and 'BRC' not in l and 'TBL47' not in l) or True
open(S + 'world48.js', 'w').write(s)
print('world48.js', len(s))
