#!/usr/bin/env python3
# Derives g11/src/world56.js from world55.js (the same floating country: Pharaoh's court in the west, the brick yard east of the river, the roads, the sky),
# replacing the Exodus 5 acts with the Exodus 6 acts: the LORD speaks to Moses at the prayer place (the shaft of light), Pharaoh on his throne, the three altars of the fathers,
# the groaning of Israel in the brick yard, Moses telling the people the LORD's promises on the road, the people who do not listen, and Moses and Aaron side by side at dusk.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world55.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 56: Exodus 6 (NRSV-CE). The LORD answered Moses' complaint: 'Now you shall see what I will do to Pharaoh' (6:1). God spoke to Moses: 'I am the LORD. I appeared to Abraham, Isaac and Jacob as God Almighty, but by my name LORD I did not make myself known to them' (6:2-3); he established his covenant with them and remembered it (6:4-5), and heard the groaning of the Israelites (6:5).",
 "// 'Say to the Israelites: I am the LORD, and I will free you from the burdens of the Egyptians, deliver you from slavery, and redeem you with an outstretched arm... I will take you as my people, and I will be your God... I will bring you into the land I swore to give to Abraham, Isaac and Jacob' (6:6-8).",
 "// Moses told the Israelites, but they would not listen, from dejection and cruel slavery (6:9). The LORD told Moses to go to Pharaoh (6:10-11); Moses answered that the Israelites had not listened to him, so how would Pharaoh (6:12). The chapter ends with the family heads and the lines of Reuben, Simeon and Levi, and the family of Aaron and Moses (6:14-27); the narration gives that as one line.",
 "// Omitted: the lists of the family heads (6:14-25), the ages of Levi, Kohath, Amram and Aaron, the sons of Aaron and the descent of Phinehas; Moses' 'uncircumcised lips' (6:12, 6:30), and Pharaoh's name in the last verses (6:28-30).",
 "// Cinematic interpretation (Scripture gives none of these): the prayer place and the shaft of light that marks the LORD's presence (God is not drawn), the three altars standing for the fathers, the brick yard at dusk, the road where Moses speaks to the people, the people who put down their loads and raise their hands, the people who turn away, Pharaoh's throne room, and Moses and Aaron standing together at night."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run
RUNS = [(0.0, 3.0, 'DUSK'), (3.0, 6.0, 'PHAR'), (6.0, 19.1, 'DUSK'), (19.1, 22.2, 'COLD'), (22.2, 37.5, 'MORN'), (37.5, 41.1, 'DRY'), (41.1, 47.0, 'COLD'), (47.0, 52.4, 'DUSK'), (52.4, 54.8, 'PHAR'), (54.8, 60.6, 'DUSK')]
CL = {'DUSK': '#c898a8', 'MORN': '#f0d0a8', 'PHAR': '#e8c8a8', 'COLD': '#c8c0b8', 'DRY': '#e8d8b8'}
CE = {'DUSK': '#5a4458', 'MORN': '#6a5848', 'PHAR': '#6a5848', 'COLD': '#5e5058', 'DRY': '#6a5848'}
BGG = {'DUSK': ['#2e3c80', '#d87c78'], 'MORN': ['#6a8cc8', '#f8d098'], 'PHAR': ['#5a86c4', '#f0c898'], 'COLD': ['#6a8ac0', '#e8c8a8'], 'DRY': ['#5a8cc8', '#f6d8a0']}
s = rep(s, "const nightF = t => .4 * smooth(56.0, 59.5, t);",
        "const PHW = t => Math.max(ON(t, 3.0, 3.1, 5.9, 6.0), ON(t, 52.4, 52.5, 54.7, 54.8));   // Pharaoh's shots are in daylight\n"
        "  const nightF = t => (.5 * (1 - smooth(12.0, 17.0, t)) + .45 * smooth(47.0, 50.0, t)) * (1 - PHW(t));")
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    cloud_keys += ["[%s, '%s']" % (a, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a, p), "Dk(%s, ...%s)" % (round(b - .1, 2), p)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

# ---- the Exodus 5 block: keep its helpers, people and the brick yard
s = rep(s, "  // ---- Exodus 5 (5:1-23)", "  // ---- Exodus 6 (6:1-30)")
s = rep(s, "const inCt = t => t < 30.9 || (t >= 43.0 && t < 51.4);", "const inCt = t => (t >= 3.0 && t < 6.0) || (t >= 52.4 && t < 54.8);")
s = rep(s, "const YARD = t => t >= 21.9 && t < 43.4;", "const YARD = t => t >= 17.0 && t < 22.2;")

NEW = r"""  // ---- the three altars of the fathers (6:3), the shafts of light of the LORD (God is not drawn), Aaron
  const ALT = [[-3.9, 3.0], [-3.3, 3.3], [-2.7, 3.6]], A3 = [-2.3, 2.6];
  const altG = new THREE.Group(); { const b = new GB(rng(6101));
    for (const [x, z] of ALT) { const y = hC(x, z);
      for (const [dx, dz, sz, c] of [[-.11, -.07, .2, '#b8a888'], [.1, -.08, .19, '#a89878'], [0, .11, .2, '#c4b494'], [-.02, -.01, .17, '#b0a080']]) b.add(G.ico0, c, [x + dx, y + sz * .32, z + dz], [sz, sz * .8, sz], [0, dx * 9, 0], .02);
      b.box('#d0c29c', [x, y + .21, z], [.34, .07, .26], [0, .3, 0], .004); b.box('#c8b88c', [x + .02, y + .26, z - .01], [.2, .04, .15], [0, .5, 0], .003); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; altG.add(m); altG.visible = false; g.add(altG); }
  const holyS = shaft(8, .18, .6, [1, .86, .52], .9, .3); holyS.position.set(PRAY[0], hC(PRAY[0], PRAY[1]) - .05, PRAY[1]); holyS.visible = false; g.add(holyS);
  const holyS2 = shaft(8, .18, .6, [1, .86, .52], .9, .3); holyS2.position.set(ALT[1][0], hC(ALT[1][0], ALT[1][1]) - .05, ALT[1][1]); holyS2.visible = false; g.add(holyS2);
  const exoProps = t => {
    altG.visible = t >= 5.9 && t < 19.2;
    { const hs = .6 * (ON(t, -.1, 0.0, 2.9, 3.0) + ON(t, 11.9, 12.3, 18.9, 19.1) + ON(t, 47.0, 47.4, 52.3, 52.4)) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01; }
    { const hs = .6 * ON(t, 6.0, 6.6, 11.8, 11.9) * (.92 + .08 * Math.sin(t * 1.1 + 1)); holyS2.material.opacity = hs; holyS2.visible = hs > .01; }
  };
  // ---- Aaron (6:13, 6:20, 6:26-27): Moses' brother; the Aaron of Exodus 4 and 5
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);

  // ================================ the acts
  // ---- Pharaoh on his throne (6:1, 6:12) and his guards: in the picture only in the two Pharaoh shots (inCt)
  still(pha, TH, 0, 60.7, { show: inCt, face: () => HE, ex: t => mixA({ lx: -.03 }, aO(.5 * ON(t, 3.5, 3.9, 5.1, 5.7)), aOne(.5 * ON(t, 52.8, 53.2, 54.1, 54.6))) });
  still(gu1, [-6.0, -1.55], 0, 60.7, { show: inCt, face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 0, 60.7, { show: inCt, face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // ---- Moses: at the prayer place while the LORD speaks (6:1-8), on the road when he tells the people (6:9), back at the prayer place (6:10-12), with Aaron at the end (6:13, 6:26-27)
  act(MO, route(0, PRAY).wait(21.4).go(1.0, M2).wait(45.6).go(.9, PRAY).wait(61).keys, { sp: 7, show: W_(0, 60.7),
    face: (tt, p) => p.mv ? null : (tt < 21.5 || tt >= 46.7 ? HE : faceTo([p.x, p.z], [-3.6, 1.6])),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .1 * ON(tt, 44.2, 44.8, 45.6, 46.2) },
      aO(.55 * ON(tt, .9, 1.5, 2.8, 3.1)), aF(.35 * ON(tt, 12.4, 12.9, 15.8, 16.4)), aF(.3 * ON(tt, 16.6, 17.2, 18.6, 19.1)),
      aO(.7 * ON(tt, 22.6, 23.0, 25.2, 25.8)), aP(.95 * ON(tt, 27.4, 27.9, 29.8, 30.4)), aO(.7 * ON(tt, 30.9, 31.4, 33.4, 33.9)), aO(.5 * ON(tt, 34.2, 34.8, 36.6, 37.2)),
      aO(.6 * ON(tt, 41.3, 41.8, 43.4, 43.9)), aF(.4 * ON(tt, 44.2, 44.8, 45.8, 46.4)),
      aO(.65 * ON(tt, 47.2, 47.8, 49.4, 49.9)), aO(.5 * ON(tt, 50.3, 50.7, 51.9, 52.3)), aF(.3 * ON(tt, 55.4, 56.0, 59.2, 60.2))) });
  still(AA, A3, 54.7, 60.7, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aF(.35 * ON(tt, 55.6, 56.2, 59.2, 60.2))) });

  // ---- the brick yard at dusk (6:5, the groaning): the Hebrews carry bricks and mud, bent under the loads
  const LDS = [];
  for (let k = 0; k < 9; k++) { const f = HB[k], ld = mkLoad(5430 + k); f.group.add(ld); LDS.push(ld);
    const c = cyc(17.0 + .5 * (k % 5), 23.0, [[RW1[0] - .5 + .12 * k, RW1[1] + .5], [WLL[0] + .3 + .35 * (k % 4), WLL[1] - .55], [PIT[0] - .6 + .1 * (k % 3), PIT[1] - .45]], .42 + .03 * (k % 3), .45);
    act(f, c.keys, { sp: 7, show: W_(17.0, 22.2), ex: tt => { const ldd = c.carry.some(([a, b]) => tt >= a && tt < b); ld.visible = ldd;
      return ldd ? mixA({ lx: .12 + .08 * smooth(19.0, 22.0, tt) }, aE(.95)) : mixA({ lx: .08 }, aF(.1)); } }); }
  // ---- the people on the road before Moses (6:6-9): they carry their loads, put them down, raise their hands, then turn away and walk off, worn down
  const RP = [[-3.35, 1.05], [-3.3, 1.6], [-3.4, 2.15], [-3.9, .8], [-3.85, 1.3], [-3.95, 1.85], [-3.85, 2.4], [-4.4, 1.05], [-4.45, 1.6], [-4.4, 2.15], [-4.9, 1.3], [-4.9, 1.9], [-3.6, 2.7], [-4.2, 2.65]];
  HB.forEach((f, k) => { const p = RP[k], ld = LDS[k] || null;
    act(f, route(22.2, p).wait(44.4).go(.2, [p[0] - .45, p[1] + .08 * (k % 3 - 1)]).wait(47.0).keys, { sp: 7, show: W_(22.2, 47.0),
      face: (tt, q) => q.mv ? null : (tt >= 44.6 ? headZ(-1, 0) : faceTo([q.x, q.z], M2)),
      ex: tt => { if (ld) ld.visible = tt < 25.5;
        const bow = ON(tt, 25.0, 25.4, 25.9, 26.4), up = ON(tt, 30.9 + .1 * (k % 3), 31.4, 33.4, 33.9), calm = ON(tt, 34.2, 34.8, 37.0, 37.8), hear = ON(tt, 27.4, 27.9, 29.8, 30.4), worn = ON(tt, 44.0, 44.6, 46.6, 47.0);
        return mixA({ lx: .05 + .55 * bow + .22 * worn }, ld && tt < 25.5 ? aE(.9 * (1 - bow)) : {}, aD(.7 * bow + .5 * worn), k % 2 ? aU(.7 * up) : aO(.8 * up), aF(.35 * calm + .25 * hear)); } }); });

"""
a0 = s.index("  // ---- the straw heaps of the yard (5:7-8)"); b0 = s.index("  [ben, joL, ...br, sv, pha, ")
s = s[:a0] + NEW + s[b0:]

# ---- update(): the props and the lights follow the Exodus 6 timeline
s = rep(s, "    // ---- Exodus 5\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 6\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    yardM.m.visible = t >= 21.5 && t < 43.6;\n", "    yardM.m.visible = t >= 17.0 && t < 22.4;\n")
s = rep(s, "const so = .7 * smooth(56.5, 59.5, t);", "const so = .7 * ((1 - smooth(12.0, 17.0, t)) + smooth(47.0, 50.0, t)) * (1 - PHW(t));")
s = rep(s, "{ const dk = ON(t, 22.5, 24.0, 41.5, 43.4); dust.update(", "{ const dk = ON(t, 18.4, 19.4, 21.8, 22.4); dust.update(")

# ---- the light and the sky over the story (0-60.6), one preset per run
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world56.js', 'w').write(s)
print('world56.js', len(s))
