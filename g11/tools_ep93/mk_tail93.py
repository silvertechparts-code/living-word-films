#!/usr/bin/env python3
# Builds newobj_tail93.js (the objects of Leviticus 3: the communion sacrifice) from the Ep92 tail (altar fire, wood, smoke, dwelling logic) plus the bowls of blood, the drops and the stains, the platter with the fat and the kidneys, the fat on the altar and the ropes.
import re
T = '/home/claude/g11/tools_ep93/'
L = open('/home/claude/g11/tools_ep92/newobj_tail92.js').read().split('\n')
assert L[3].startswith('  const qAX = qALp[0]'), L[3][:40]
assert L[79].startswith('  // the flames of the altar'), L[79][:40]
assert L[92].startswith('  const qAcc = qGlow'), L[92][:40]
assert L[97].startswith('  const exo92 = t => {'), L[97][:40]
head = ["  // ---------------- Leviticus 3 (3:1-17): the communion sacrifice: an animal from the herd (3:1-5), from the flock (3:6-11) or a goat (3:12-16); the giver lays his hand on its head and slaughters it at the entrance of the tent of meeting; Aaron's sons splash the blood against the altar on every side (3:2);",
        "  // the fat around the inner parts and the kidneys are burned on the altar as an offering by fire to the LORD (3:3-5); all fat belongs to the LORD, a lasting law (3:16-17); no fat and no blood is eaten (3:17).",
        "  // Cinematic interpretation (Scripture gives none of the pictures): the dwelling with the cloud at rest, the bowls, the platter, the ropes, the stains and who stands where; the slaughter itself is not shown: the animal is led away and the giver bows.",
        L[3]]
mid = L[79:93]
new = r"""
  // the bowls of the blood (3:2, 3:8, 3:13), one for each of Aaron's sons; the drops that go against the altar and the stains that stay on its four sides
  const qBw3 = [0, 1, 2].map(k => { const m = qmk(9204 + k, b => { b.add(G.cylT, qBR, [0, 0, 0], [.05, .03, .05], [0, 0, 0], .01); b.add(G.cyl6, '#7a2a24', [0, .029, 0], [.043, .004, .043], [0, 0, 0], .005); b.add(G.cyl6, qBRH, [0, -.016, 0], [.026, .008, .026], [0, 0, 0], .005); }, false); m.visible = false; g.add(m); return m; });
  const qDrp = Array.from({ length: 28 }, (_, k) => { const m = qmk(9230 + k, b => b.add(G.ico0, '#7a1e1a', [0, 0, 0], [.012, .012, .012], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  const qSt = [[-.178, 0, 0], [.178, 0, 0], [0, -.178, Math.PI / 2], [0, .178, Math.PI / 2]].map(([dx, dz, ry], k) => { const m = qmk(9400 + k, b => { b.box('#8a2018', [0, 0, 0], [.006, .07, .11], [0, 0, 0], .004); b.box('#9a2a1e', [0, -.058, -.03], [.006, .05, .025], [0, 0, 0], .003); b.box('#9a2a1e', [0, -.045, .035], [.006, .04, .02], [0, 0, 0], .003); b.box('#a83a2a', [0, .03, .04], [.007, .025, .04], [0, 0, 0], .003); }, false);
    m.position.set(qAX + dx, qALy + .11, qAZ + dz); m.rotation.y = ry; m.visible = false; g.add(m); return m; });
  // the platter of Aaron's first son with the fat around the inner parts and the kidneys (3:3-4); the same platter carries the fat of the lamb (3:9) and of the goat (3:14)
  const qPl = qG(g, 0, 0, 0); qPl.visible = false;
  qPl.add(qmk(9410, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.075, .014, .075], [0, 0, 0], .004); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.062, .005, .062], [0, 0, 0], .003); }, false));
  const qPFt = qP(qPl, 9411, b => { [[-.03, .026, .01, .026, '#f2e6c2'], [.025, .028, -.015, .03, '#ece0b8'], [0, .036, .03, .024, '#f4eac8'], [-.01, .034, -.03, .022, '#e8dcb0'], [.04, .024, .03, .02, '#f0e4bc']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.3, s * .8, s * 1.1], [x * 20, 0, 0], .008)); }, false);
  const qPKd = qP(qPl, 9412, b => { [[-.048, .026, -.012, .018, '#6a2622'], [.048, .026, .012, .018, '#5e2020']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.5, s * .9, s * 1.0], [0, x * 30, 0], .006)); }, false);
  // the fat and the kidneys laid on the wood of the altar (3:5, 3:11, 3:16): three times
  const qAFp = [0, 1, 2].map(k => { const m = qmk(9420 + k, b => { [[-.07, 0, .03, .045, '#f0e2b4'], [.05, .005, -.04, .05, '#e8d8a4'], [0, .02, .05, .04, '#f4e8c0'], [-.03, .03, -.05, .042, '#ecdcae'], [.06, .035, .035, .036, '#f0e0b0']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.3, s * .8, s * 1.1], [x * 20, 0, 0], .015));
      [[-.02, .01, -.02, .026, '#6a2622'], [.035, .012, .02, .026, '#5a1e1c']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.5, s * .9, s * 1.0], [0, x * 30, 0], .01)); }, false);
    m.position.set(qAX + (k - 1) * .02, qALtop + .15 + .012 * k, qAZ + (k === 1 ? -.02 : .015)); m.visible = false; g.add(m); return m; });
  // the ropes of the calf, the lamb and the goat
  const qRope = [9220, 9221, 9222].map(sd => { const m = qmk(sd, b => b.box('#a8884e', [0, .5, 0], [.008, 1, .008], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  // the fat (the altar) and the glory (the tent) share one light: gold at the door of the tent before the fat is burned, orange at the altar after it
  const qK1 = t => ON(t, 28.9, 29.6, 31.8, 34.5), qK2 = t => ON(t, 40.3, 40.9, 42.4, 44.5), qK3 = t => ON(t, 45.9, 46.6, 49.0, 52.0);   // the fat of the calf (3:3-5), of the lamb (3:9-11) and of the goat (3:14-16) is burned
  const qFire = t => Math.min(1, .3 + .24 * qK1(t) + .24 * qK2(t) + .24 * qK3(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;"""
ex = '\n'.join(L[97:])
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
ex = ex.replace('exo92', 'exo93')
ex = rep(ex, "bf = .3 * qK1(t) + .6 * ON(t, 54.7, 55.6, 58.5, 62.0);", "bf = .3 * (qK1(t) + qK2(t) + qK3(t));")
ex = rep(ex, "const ks = .3 + .3 * qK1(t) + .45 * qK2(t), y0", "const ks = .3 + .25 * (qK1(t) + qK2(t) + qK3(t)), y0")
ex = rep(ex, "thread from the altar all through, thicker after each token portion", "thread from the altar all through, thicker after each burning of the fat")
i0 = ex.index("    // ---- the cloud rests over the tent"); i1 = ex.index("      qCl.visible = true;")
ex = ex[:i0] + """    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at "the LORD told Moses" (3:1), at the burning of the fat (3:5, 3:16) and in the last picture (3:17)
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 28.9, 29.8, 31.5, 33.5) + .3 * ON(t, 40.3, 41.0, 42.0, 44.0) + .55 * ON(t, 45.9, 46.7, 49.0, 51.0) + .4 * ON(t, 48.5, 49.3, 51.5, 53.0) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);
""" + ex[i1:]
ex = rep(ex, "const kf = Math.max(qK1(t), qK2(t));", "const kf = Math.max(qK1(t), qK2(t), qK3(t));")
ex = rep(ex, "the fire (orange at the altar) after the token portions", "the fire (orange at the altar) after the burnings of the fat")
blk = """    // ---- the blood against the altar on its four sides (3:2, 3:8, 3:13): the stains grow with each throwing; the fat and the kidneys laid on the wood (3:5, 3:11, 3:16) burn and sink
    { const SE = [[21.2], [21.5, 39.1, 45.4], [21.8, 39.4], [23.4]];
      qSt.forEach((m, k) => { const s = SE[k].reduce((a, e) => a + smooth(e, e + .4, t), 0); m.visible = s > .01; m.scale.set(1, qn((.5 + .42 * s) * (.6 + .4 * Math.min(1, s))), qn(.5 + .42 * s)); });
      [29.1, 40.5, 46.1].forEach((tp, k) => { const m = qAFp[k], u = smooth(tp, tp + .45, t) * (1 - .4 * smooth(tp + 3, tp + 15, t)); m.visible = u > .01; m.scale.setScalar(qn(u * qPop(t, tp, .4))); }); }
"""
ex = rep(ex, "    // ---- the smoke: a thin thread", blk + "    // ---- the smoke: a thin thread")
out = '\n'.join(head) + '\n' + '\n'.join(mid) + new + '\n' + ex
assert 'D92' not in out and 'exo92' not in out and 'qK2(t)' in out
open(T + 'newobj_tail93.js', 'w').write(out if out.endswith('\n') else out + '\n')
print('newobj_tail93.js', len(out))
