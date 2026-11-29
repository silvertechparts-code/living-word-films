#!/usr/bin/env python3
# Derives g11/src/world55.js from world54.js (the same floating country: Pharaoh's court in the west, the brick yard east of the river, the roads, the sky),
# replacing the Exodus 4 acts (the bush, the signs) with the Exodus 5 acts: Moses and Aaron before Pharaoh, Pharaoh's refusal, the order of no more straw, the heavier work,
# the people scattering for stubble, the foremen beaten, the foremen before Pharaoh, the foremen blaming Moses and Aaron, and Moses' prayer at dusk.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world54.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 55: Exodus 5 (NRSV-CE). Moses and Aaron went to Pharaoh: 'Thus says the LORD, the God of Israel: Let my people go, so that they may celebrate a festival to me in the wilderness' (5:1). Pharaoh: 'Who is the LORD, that I should heed him and let Israel go? I do not know the LORD, and I will not let Israel go' (5:2).",
 "// They asked for a three days' journey into the wilderness to sacrifice (5:3); the king: 'Why do you take the people away from their work? Get to your labors' (5:4). That same day Pharaoh commanded the taskmasters and the foremen: no more straw for bricks, let them gather it themselves, the same number of bricks as before (5:6-8); 'they are lazy... let heavier work be laid on them' (5:8-9).",
 "// The people scattered throughout Egypt to gather stubble for straw (5:12); the foremen of the Israelites were beaten for the bricks (5:14). They came and cried out to Pharaoh (5:15); he answered: 'You are lazy... go now, and work; no straw shall be given you, but you shall still deliver the same number of bricks' (5:17-18).",
 "// The foremen met Moses and Aaron and blamed them (5:20-21). Moses turned again to the LORD: 'O LORD, why have you mistreated this people? Why did you ever send me?... you have done nothing at all to deliver your people' (5:22-23). Omitted: the foremen's quarrel with the quota in detail (5:13-16, 5:19), the wording of their complaint to Moses (5:21), the foremen's walk to Pharaoh.",
 "// Cinematic interpretation (Scripture gives none of these): the court and its throne, where Moses and Aaron stand, the officer and the taskmasters, the rods, the heaps of straw and the bricks, the fields of stubble, who is beaten and how, the road where the foremen meet Moses and Aaron, the dusk and the shaft of light. God is not drawn: only a shaft of light marks his presence."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run
B = [0.0, 3.6, 8.1, 11.6, 14.4, 17.2, 20.2, 23.3, 28.0, 30.6, 35.0, 38.6, 43.5, 47.2, 51.2, 55.0, 60.6]
RUNS = [(0.0, 22.7, 'PHAR'), (22.7, 35.0, 'COLD'), (35.0, 43.4, 'DRY'), (43.4, 51.2, 'PHAR'), (51.2, 60.6, 'SUNSET')]
CL = {'COLD': '#c8c0b8', 'DRY': '#e8d8b8', 'SUNSET': '#e8a078', 'PHAR': '#e8c8a8'}
CE = {'COLD': '#5e5058', 'DRY': '#6a5848', 'SUNSET': '#5a4444', 'PHAR': '#6a5848'}
BGG = {'COLD': ['#6a8ac0', '#e8c8a8'], 'DRY': ['#5a8cc8', '#f6d8a0'], 'SUNSET': ['#3a56a4', '#f08a62'], 'PHAR': ['#5a86c4', '#f0c898']}
s = rep(s, "const nightF = t => Math.min(.5, .5 * (1 - smooth(31.0, 33.4, t)));", "const nightF = t => .4 * smooth(56.0, 59.5, t);")
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    cloud_keys += ["[%s, '%s']" % (a, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a, p), "Dk(%s, ...%s)" % (round(b - .1, 2), p)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

# ---- the Exodus 4 block: keep its helpers, people and the brick yard; replace the bush, the signs and the acts
i = s.index("  // ---- Exodus 4 (4:1-31)"); j = s.index("  // ---- the cave of Machpelah")
blk = s[i:j]
blk = rep(blk, "  // ---- Exodus 4 (4:1-31)", "  // ---- Exodus 5 (5:1-23)")
blk = rep(blk, "const BUSH = [12.15, 5.3], BYG = hC(BUSH[0], BUSH[1]), MP = [11.0, 5.28];", "const PRAY = [-2.3, 2.0], MC = [-4.7, -.95], ACP = [-4.7, -.3], M2 = [-2.2, 1.55], A2 = [-2.2, 2.1];")
blk = rep(blk, "const inCt = t => t >= 38.9 && t < 43.7;", "const inCt = t => t < 30.9 || (t >= 43.0 && t < 51.4);")
a0 = blk.index("  // ---- Jethro's flock rests near the plateau"); b0 = blk.index("  // ---- the people: Moses")
blk = blk[:a0] + "  const SHP = [];   // no flock in this episode\n\n" + blk[b0:]
blk = rep(blk, "const HB = []; for (let i = 0; i < 11; i++) HB.push(mkHeb(5200 + i, i, i >= 9));", "const HB = []; for (let i = 0; i < 14; i++) HB.push(mkHeb(5200 + i, i, i >= 11));")
# the bush, its flames and rocks are not part of this episode
a0 = blk.index("  // ---- the bush: dry thorny stems"); b0 = blk.index("  // ---- the brick yard of the vision")
blk = blk[:a0] + blk[b0:]
blk = rep(blk, "  // ---- the brick yard of the vision (the work of the Hebrews in Egypt, Exodus 1:11-14): rows of bricks, the unfinished wall, the mud pit", "  // ---- the brick yard (the work of the Hebrews in Egypt, Exodus 1:11-14, 5:7-19): rows of bricks, the unfinished wall, the mud pit; the straw is a separate prop")
blk = rep(blk, "    b.add(G.ico1, '#d8c068', [7.7, hC(7.7, 3.95) + .06, 3.95], [.3, .12, .26], [0, .4, 0], .02); b.add(G.ico1, '#c8b058', [6.3, hC(6.3, 4.3) + .05, 4.3], [.22, .1, .2], [0, 1, 0], .02);\n", "")
blk = rep(blk, "const YARD = t => t >= 43.2 && t < 49.7;", "const YARD = t => t >= 21.9 && t < 43.4;")

NEW = r"""  // ---- the straw heaps of the yard (5:7-8), the stubble of the fields (5:12) and the rods of the taskmasters
  const strawG = new THREE.Group(); { const b = new GB(rng(5440));
    for (const [x, z, k] of [[7.7, 3.95, 1], [6.3, 4.3, .8], [7.2, 4.65, .7], [5.6, 4.0, .6]]) { const y = hC(x, z); b.add(G.ico1, '#d8c068', [x, y + .06 * k, z], [.3 * k, .12 * k, .26 * k], [0, .4 * k, 0], .02); b.add(G.ico1, '#e0cc78', [x + .08, y + .12 * k, z - .05], [.2 * k, .09 * k, .18 * k], [0, 1, 0], .02); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; strawG.add(m); g.add(strawG); }
  const stubG = new THREE.Group(); { const b = new GB(rng(5445)), rr = rng(5446);
    for (let k = 0; k < 150; k++) { const x = 1.9 + rr() * 5.0, z = -5.0 + rr() * 4.0; if (x > 4.9 && z > -1.6) continue; const y = hC(x, z);
      b.box(['#d0b870', '#c8ae62', '#dcc680'][k % 3], [x, y + .03, z], [.014, .06 + .03 * rr(), .014], [0, rr(), .25 * (rr() - .5)], .004); b.box('#c8ae62', [x + .03, y + .028, z + .02], [.012, .05, .012], [0, 0, .2], .004); }
    const m = new THREE.Mesh(b.build(), lam); stubG.add(m); stubG.visible = false; g.add(stubG); }
  const mkRod = () => { const b = new GB(rng(5412)); b.box('#5a3a20', [0, -.43 - .27, 0], [.024, .54, .024], [0, 0, 0], .003); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; return m; };
  [VQ[0], VQ[1], VQ[2]].forEach(f => f.arms[1].add(mkRod()));
  const holyS = shaft(8, .2, 1.0, [1, .86, .52], .9, .08); holyS.position.set(PRAY[0], hC(PRAY[0], PRAY[1]) - .05, PRAY[1]); holyS.visible = false; g.add(holyS);
  const exoProps = t => {
    strawG.visible = t >= 21.5 && t < 25.6; strawG.position.y = -.14 * smooth(24.3, 25.5, t);
    stubG.visible = t >= 34.6 && t < 43.6;
    { const hs = .6 * ON(t, 55.3, 56.3, 59.8, 60.5) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01; }
  };

  // ---- the foremen of the Israelites (5:14-15, 5:19): three men with a white head-cloth and a gold sash
  const FM = [[5290, '#6a7a5a', '#b98a62'], [5291, '#8a5a4a', '#a8714a'], [5292, '#4a7a8a', '#c58c60']].map(([sd, top, skin]) => person(rng(sd), { pants: '#cdbf9c', top, skin, hair: '#241610', beard: '#2a1a10', cloth: '#d9cdb0', sash: '#c8a040', seed: sd }, .44));
  g.add(...FM.map(o => o.group));
  // ---- Aaron (5:1): Moses' brother, the Levite who speaks well; the Aaron of Exodus 4
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);

  // ================================ the acts
  // Pharaoh, his guards and the throne are in the picture while inCt(t)
  // ---- Pharaoh on his throne (5:2, 5:4, 5:6-9, 5:17-18) and his guards
  still(pha, TH, 0, 60.7, { show: inCt, face: () => HE, ex: t => mixA({ lx: -.03 },
    aO(.5 * ON(t, 8.6, 9.2, 10.4, 11.0)), aOne(.5 * ON(t, 11.6, 12.0, 13.0, 13.6)), aP(.8 * ON(t, 17.4, 17.9, 19.2, 19.8)), aOne(.6 * ON(t, 21.0, 21.4, 22.6, 23.1)), aO(.5 * ON(t, 28.4, 28.9, 29.8, 30.4)), aP(.8 * ON(t, 47.4, 47.8, 49.4, 50.2))) });
  still(gu1, [-6.0, -1.55], 0, 60.7, { show: inCt, face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 0, 60.7, { show: inCt, face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // ---- Moses and Aaron before Pharaoh (5:1-4); at 17.3 they turn and leave
  const WM = (a, b, f, keys) => act(f, keys, { sp: 7, show: W_(a, b), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], TH), ex: f.__ex });
  MO.__ex = tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aO(.55 * ON(tt, 1.4, 2.0, 5.4, 6.2)), aF(.3 * ON(tt, 11.8, 12.4, 13.8, 14.3)), aE(.7 * ON(tt, 14.6, 15.1, 16.5, 17.0)));
  AA.__ex = tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aO(.5 * ON(tt, 3.4, 3.9, 6.6, 7.2)), aF(.3 * ON(tt, 11.8, 12.4, 13.8, 14.3)));
  WM(0, 20.8, MO, route(0, MC).wait(17.3).go(.75, [-2.9, .9]).go(.75, M2).wait(21).keys);
  WM(0, 20.8, AA, route(0, ACP).wait(17.5).go(.75, [-2.6, 1.5]).go(.75, A2).wait(21).keys);
  // ---- the officer who takes the order (5:6)
  act(ofc, route(19.0, [-3.6, .9]).go(.6, [-4.9, .0]).wait(24).keys, { sp: 7, show: W_(19.0, 24.0), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], TH), ex: tt => mixA({ lx: .02 }, aF(.35 * ON(tt, 21.6, 22.1, 22.8, 23.4))) });

  // ---- the brick yard (5:7-19): the Hebrews carry bricks and mud; the taskmasters stand over them; from 30.5 the loads grow (5:9)
  const LDS = [];
  for (let k = 0; k < 9; k++) { const f = HB[k], ld = mkLoad(5430 + k); f.group.add(ld); LDS.push(ld);
    const c = cyc(21.5 + .5 * (k % 5), 36.0, [[RW1[0] - .5 + .12 * k, RW1[1] + .5], [WLL[0] + .3 + .35 * (k % 4), WLL[1] - .55], [PIT[0] - .6 + .1 * (k % 3), PIT[1] - .45]], .5 + .03 * (k % 3), .45);
    const yk = c.keys.filter(q => q[0] <= 33.9), l0 = yk[yk.length - 1];
    const FX = [[4.3, -1.0], [3.5, -1.6], [4.6, -2.0], [2.9, -2.3], [3.9, -2.7], [5.1, -3.0], [3.0, -3.4], [4.4, -3.6], [2.6, -1.0]][k];
    const sc = route(34.2, [l0[1], l0[2]]).go(1.8 + .08 * (k % 3), FX).wait(38.0).go(.35, [FX[0] + .5, FX[1] - .45]).wait(41.0).go(.35, [FX[0] - .3, FX[1] + .5]).wait(60).keys;
    act(f, yk.concat(sc.slice(0)), { sp: 7, show: W_(21.9, 43.5), ex: tt => { const ldd = tt < 33.9 && c.carry.some(([a, b]) => tt >= a && tt < b), gath = ON(tt, 37.3, 37.8, 40.4, 41.0) + ON(tt, 41.0, 41.4, 42.4, 43.0);
      ld.visible = (ldd && YARD(tt)) || (tt >= 36.2 && tt < 43.5 && k % 2 === 0); ld.scale.setScalar(lerp(1, 1.8, smooth(30.4, 32.4, tt)) * (tt >= 36.2 ? .7 : 1));
      return ldd ? mixA({ lx: .1 + .12 * smooth(30.4, 32.4, tt) }, aE(.95)) : mixA({ lx: .08 + .5 * Math.min(1, gath) }, aF(.1), aD(.6 * Math.min(1, gath))); } }); }
  // the women of the camp gather stubble too
  [[11, [3.6, -1.8]], [12, [4.5, -2.6]], [13, [3.0, -3.0]]].forEach(([n, P], k) => { const f = HB[n];
    act(f, route(34.0, [P[0] + 1.6, P[1] + 1.1]).go(.6, P).wait(37.5).go(.3, [P[0] + .4, P[1] - .4]).wait(40.0).go(.3, [P[0] - .3, P[1] + .3]).wait(60).keys, { sp: 7, show: W_(34.8, 43.5), ex: tt => mixA({ lx: .08 + .5 * ON(tt, 37.0, 37.6, 39.8, 40.4) }, aF(.1), aD(.6 * ON(tt, 37.0, 37.6, 39.8, 40.4))) }); });
  // the taskmasters (5:6, 5:13-14): they stand over the work, point, and from 39.2 they beat the foremen (5:14)
  [[VQ[0], [6.0, 1.45], 22.0], [VQ[1], [5.6, 4.35], 24.0], [VQ[2], [7.6, 1.7], 26.5]].forEach(([f, p, t0], k) => { const q = k % 2 ? [WLL[0] + 1.0, WLL[1] - .2] : RW1;
    still(f, p, 21.9, 43.5, { show: W_(21.9, 43.5), face: (tt) => k === 0 && tt >= 38.7 ? faceTo(p, [6.45, 2.45]) : faceTo(p, k % 2 ? [6.3, 3.3] : [6.3, 2.9]),
      ex: tt => { const sw = k < 2 ? ON(tt, 39.3 + .3 * k, 39.6 + .3 * k, 41.6, 41.9) : 0; return mixA({ lx: .02 }, aP(.8 * ON(tt, t0, t0 + .4, t0 + 1.5, t0 + 1.9)), aP(.8 * ON(tt, t0 + 5, t0 + 5.4, t0 + 6.5, t0 + 6.9)), aP(.7 * ON(tt, 31.0 + k, 31.4 + k, 33.0, 33.4)), aOne(.5 * ON(tt, t0 + 2.4, t0 + 2.8, t0 + 3.6, t0 + 4.0)),
        sw > .01 ? { a1x: -.5 - 1.9 * sw * (.5 + .5 * Math.sin(tt * 9 + k * 1.7)), a1z: -.2 * sw } : {}); } }); });
  // the foremen in the yard: they stand by the bricks, then are beaten (5:14): bent over, hands to the ground
  [[0, [6.45, 2.45]], [1, [5.7, 3.45]], [2, [7.1, 2.0]]].forEach(([n, p]) => { const f = FM[n];
    still(f, p, 21.9, 43.4, { show: W_(21.9, 43.4), face: () => n === 0 ? faceTo(p, [6.0, 1.45]) : (n === 1 ? faceTo(p, [5.6, 4.35]) : HN), y: tt => -.04 * ON(tt, 39.4, 39.8, 41.8, 42.2),
      ex: tt => { const bt = ON(tt, 39.4 + .3 * n, 39.8 + .3 * n, 41.8, 42.3) * (n < 2 ? 1 : 0); return mixA({ lx: .06 + .85 * bt }, aE(.5 * (1 - bt) * ON(tt, 24.5, 25.0, 32.0, 32.6)), aD(.7 * bt), aF(.5 * ON(tt, 42.4, 42.9, 43.2, 43.4) + (n === 2 ? .5 * ON(tt, 38.8, 39.4, 42.6, 43.2) : 0))); } }); });

  // ---- the foremen cry out to Pharaoh (5:15-16): they come before the throne with their hands raised
  FM.forEach((f, n) => { const e = [[-4.75, -.95], [-4.7, -.5], [-4.75, -.05]][n];
    act(f, route(43.0, [-3.3, .9 + .3 * n]).go(.7, e).wait(51.0).keys, { sp: 7, show: W_(43.0, 51.0), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], TH),
      ex: tt => mixA({ lx: .05 + .12 * ON(tt, 45.2, 45.8, 47.2, 47.8) }, aU(.8 * ON(tt, 44.6, 45.2, 46.6, 47.4)), aF(.5 * ON(tt, 47.6, 48.2, 50.0, 50.8))) }); });
  // ---- the foremen meet Moses and Aaron on the road (5:20-21): they stand in front of them, pointing, and the people behind them
  { const FP = [[-3.4, 1.15], [-3.35, 1.6], [-3.45, 2.1]];
    FM.forEach((f, n) => act(f, route(50.4, [FP[n][0] - .5, FP[n][1] + .1]).go(.7, FP[n]).wait(56).keys, { sp: 7, show: W_(50.4, 55.0), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], M2),
      ex: tt => mixA({ lx: .05 }, aP(.85 * ON(tt, 52.0 + .4 * n, 52.4 + .4 * n, 53.4, 54.0)), aU(.5 * ON(tt, 53.8, 54.2, 54.7, 55.1))) }));
    for (let k = 0; k < 6; k++) { const f = HB[k], p = [-4.2 - .35 * (k % 3) + .1 * k % 2, .8 + .45 * k - .2 * (k % 2)];
      act(f, route(50.4, [p[0] - .5, p[1]]).go(.7, p).wait(56).keys, { sp: 7, show: W_(50.4, 55.0), face: (tt, q) => q.mv ? null : faceTo([q.x, q.z], M2), ex: tt => mixA({ lx: .04 }, aF(.3 * ON(tt, 52.0, 52.6, 54.4, 55.0))) }); } }
  // Moses and Aaron stand on the road (5:20); Moses stays alone for his prayer (5:22-23)
  act(MO, route(50.0, M2).wait(61).keys, { sp: 7, show: W_(50.0, 60.7), face: (tt, p) => p.mv ? null : (tt < 54.9 ? faceTo([p.x, p.z], [-3.4, 1.6]) : HE),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .12 * ON(tt, 52.6, 53.2, 54.6, 55.1) }, aF(.35 * ON(tt, 52.0, 52.6, 54.8, 55.2)), aO(.65 * ON(tt, 56.0, 56.6, 59.6, 60.4)), aU(.35 * ON(tt, 57.4, 57.9, 58.6, 59.2))) });
  act(AA, route(50.0, A2).wait(61).keys, { sp: 7, show: W_(50.0, 55.0), face: (tt, p) => p.mv ? null : faceTo([p.x, p.z], [-3.4, 1.6]), ex: tt => mixA({ lx: .02 }, aF(.4 * ON(tt, 52.0, 52.6, 54.8, 55.2))) });

"""
a0 = blk.index("  // ---- Aaron (4:14"); b0 = blk.index("  [ben, joL, ...br, sv, pha,")
blk = blk[:a0] + NEW + blk[b0:]
s = s[:i] + blk + s[j:]

# ---- Moses' prayer place: Moses stands at M2 until 55.1 and then at the prayer place (a single key keeps him still; the camera cuts at 55.0)
# (M2 is the road; PRAY is only where the shaft stands, so Moses is moved to PRAY by the keys below)
s = rep(s, "  act(MO, route(50.0, M2).wait(61).keys,", "  act(MO, route(50.0, M2).wait(54.9).go(2.0, PRAY).wait(61).keys,")

# ---- update(): the props and the lights follow the Exodus 5 timeline
s = rep(s, "    // ---- Exodus 4\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 5\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    yardM.m.visible = t >= 42.9 && t < 49.9;\n", "    yardM.m.visible = t >= 21.5 && t < 43.6;\n")
s = rep(s, "const so = 1 - smooth(31.0, 33.0, t);", "const so = .7 * smooth(56.5, 59.5, t);")
s = rep(s, "{ const dk = ON(t, 43.4, 44.2, 48.9, 49.5); dust.update(", "{ const dk = ON(t, 22.5, 24.0, 41.5, 43.4); dust.update(")

# ---- the light and the sky over the story (0-60.6), one preset per run
i = s.index("  const light = [Dk(0.0, ...NIGHT)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world55.js', 'w').write(s)
print('world55.js', len(s))
