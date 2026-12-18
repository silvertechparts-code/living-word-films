#!/usr/bin/env python3
# Builds newobj_tail97.js (the objects of Leviticus 7: the guilt offering and the communion sacrifice, the thanksgiving with loaves, flat cakes and oil, the meal on the day it is offered, what is left over burned on the third day, the fat and the blood, the breast and the right thigh for the priests) from the Ep96 tail
# (altar fire, wood, smoke, dwelling logic) with the times of this episode, plus the new things: the loaves in the hands, the large loaf of the hook, the pieces of meat, the platters (breast and right thigh; the meal; the covered platter), the two cloths, the flat cakes with their oil, the jar and the thread of oil,
# and the fire pit at the clean place with its flames, its glow and its smoke.
T = '/home/claude/g11/tools_ep97/'
s = open('/home/claude/g11/tools_ep96/newobj_tail96.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
L = s.split('\n')
assert L[0].startswith('  // ---------------- Leviticus 6'), L[0][:50]
head = ["  // ---------------- Leviticus 7 (NRSV-CE 7:1-38): the law of the guilt offering is most holy and the priests eat it in a holy place (7:1-6); the communion sacrifice, for a thanksgiving the giver brings loaves and flat cakes mixed with oil (7:11-12); the meat of the thanksgiving offering is eaten on the day it is offered, none left until morning (7:15);",
        "  // a vow offering or a freewill offering may be eaten that day and what is left over the next day (7:16), but what is left on the third day must be burned (7:17-18); the fat and the blood are forbidden (7:22-27); the breast and the right thigh of the communion sacrifices are the priests' lasting due from the Israelites (7:28-36); these are the laws the LORD gave Moses on Mount Sinai on the day he commanded Israel to bring their offerings (7:37-38).",
        "  // Cinematic interpretation (Scripture gives none of the pictures): the two families, the cloths, the loaves, the flat cakes, the oil, the platters and the pieces of meat, the covered platter, the fire at the clean place, the people who bring their offerings; the slaughter and the blood are not shown."]
s = '\n'.join(head + L[3:])
s = s.replace('exo96', 'exo97')
i = s.index("  // the props of Leviticus 6: the purse"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
NEW = r"""  // the props of Leviticus 7: the small loaves in the hands (14), the large loaf of the first picture, the pieces of meat in the hands (8), the platters (the breast and the right thigh, 8), the two platters of the meals, the covered platter, the two cloths,
  // the flat cakes with their oil, the jar and the thread of oil (7:12), and the fire pit at the clean place outside the camp with its flames, its glow and its smoke (7:17)
  const qHL = Array.from({ length: 14 }, (_, k) => { const m = qmk(9700 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .011, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c8a064', [0, .011, 0], [.026, .003, .026], [0, 0, 0], .006); b.add(G.ico0, '#e8cc8e', [.004, .015, -.003], [.012, .004, .012], [0, 0, 0], .004); }, false); m.visible = false; g.add(m); return m; });
  const qHK = qmk(9720, b => { b.add(G.ico1, '#d6a860', [0, 0, 0], [.052, .034, .052], [0, .3, 0], .014); b.add(G.ico0, '#e8c07c', [0, .02, 0], [.034, .012, .034], [0, 0, 0], .008); b.box('#a4742e', [-.012, .03, 0], [.006, .004, .05], [0, .6, 0], .002); b.box('#a4742e', [.014, .03, 0], [.006, .004, .05], [0, -.4, 0], .002); }, false); qHK.visible = false; g.add(qHK);
  const qMt = Array.from({ length: 8 }, (_, k) => { const m = qmk(9730 + k, b => { b.add(G.ico1, '#8a5430', [0, 0, 0], [.02, .013, .015], [0, k * .8, 0], .008); b.add(G.ico0, '#b0703c', [0, .008, 0], [.013, .005, .01], [0, k * .8, 0], .005); }, false); m.visible = false; g.add(m); return m; });
  const mkPlt = (sd, kind) => qmk(sd, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.075, .014, .075], [0, 0, 0], .004); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.062, .005, .062], [0, 0, 0], .003);
    if (kind === 'bt') { b.add(G.ico1, '#8a5430', [-.022, .02, .004], [.036, .015, .026], [0, .3, 0], .01); b.add(G.ico0, '#b0703c', [-.022, .03, .004], [.026, .006, .019], [0, .3, 0], .006);
      b.add(G.ico1, '#7a4824', [.028, .018, -.006], [.032, .014, .018], [0, -.55, 0], .01); b.box('#ecdfc2', [.055, .02, -.016], [.02, .006, .006], [0, -.55, 0], .003); b.add(G.ico0, '#ecdfc2', [.066, .02, -.02], [.007, .006, .007], [0, 0, 0], .003); } }, false);
  const qBTs = Array.from({ length: 8 }, (_, k) => { const m = mkPlt(9740 + k, 'bt'); m.visible = false; g.add(m); return m; });
  const qMP = [0, 1].map(k => { const grp = qG(g, 0, 0, 0); grp.visible = false; grp.add(mkPlt(9750 + k, ''));
    grp.userData.pc = [[-.03, .016, .01], [.03, .016, .014], [0, .02, -.032], [-.02, .016, -.02], [.034, .016, -.016]].map(([x, y, z], j) => { const m = qP(grp, 9752 + 10 * k + j, b => { b.add(G.ico1, '#8a5430', [0, 0, 0], [.022, .013, .016], [0, j * .7, 0], .008); b.add(G.ico0, '#b0703c', [0, .008, 0], [.015, .005, .011], [0, j * .7, 0], .005); }, false); m.position.set(x, y, z); m.visible = true; return m; });
    return grp; });
  const qCv = qG(g, 0, 0, 0); qCv.visible = false; qCv.add(mkPlt(9770, ''));
  const qCvD = qP(qCv, 9771, b => { b.add(G.cone7, '#efe6d0', [0, 0, 0], [.07, .05, .07], [0, .3, 0], .02); b.box('#d8c9a8', [0, .004, 0], [.14, .006, .14], [0, .4, 0], .004); b.box('#c8b898', [.02, .02, .03], [.04, .004, .02], [0, .8, .3], .003); }, false); qCvD.visible = true; qCvD.position.y = .012;
  const qClo = [0, 1].map(k => { const m = qmk(9780 + k, b => { const c = k ? '#5e8696' : '#b0583a'; b.box('#b8a888', [0, -.0125, 0], [.8, .035, .5], [0, 0, 0], .003); b.box(c, [0, .0062, .215], [.8, .002, .036], [0, 0, 0], .001); b.box(c, [0, .0062, -.215], [.8, .002, .036], [0, 0, 0], .001); b.box(c, [.372, .0062, 0], [.036, .002, .5], [0, 0, 0], .001); b.box(c, [-.372, .0062, 0], [.036, .002, .5], [0, 0, 0], .001); }, false); m.visible = false; g.add(m); return m; });
  const qCk = qmk(9790, b => { [[0, 0, 0, .036, '#dcb26c'], [.075, 0, .01, .033, '#d6aa62'], [.03, .0065, .005, .03, '#e0b870'], [-.04, 0, .06, .028, '#d8b068']].forEach(([x, y, z, r, c], i) => { b.add(G.cyl6, c, [x, y, z], [r, .0065, r], [0, i, 0], .004); b.add(G.cyl6, '#f0d48c', [x, y + .0065, z], [r * .82, .0016, r * .82], [0, 0, 0], .002); }); }, false); qCk.visible = false; g.add(qCk);
  const qOil = qmk(9791, b => { b.add(G.cylT, '#a8723a', [0, 0, 0], [.022, .056, .022], [0, 0, 0], .008); b.add(G.cyl6, '#8a5a2c', [0, .056, 0], [.011, .018, .011], [0, 0, 0], .004); b.box('#8a5a2c', [.012, .07, 0], [.016, .005, .007], [0, 0, 0], .002); }, false); qOil.visible = false; g.add(qOil);
  const qOS = qmk(9792, b => b.box('#f2d878', [0, .5, 0], [.0045, 1, .0045], [0, 0, 0], .0008), false); qOS.visible = false; g.add(qOS);
  const qPit = qmk(9793, b => { for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; b.add(G.ico0, i % 2 ? '#8a867a' : '#9a968a', [Math.cos(a) * .13, .012, Math.sin(a) * .13], [.036, .024, .03], [0, a, 0], .01); }
    b.add(G.cyl6, '#4a423a', [0, 0, 0], [.105, .006, .105], [0, 0, 0], .004); b.box('#6a4a2c', [0, .014, -.03], [.15, .026, .03], [0, .2, 0], .008); b.box('#5e4228', [0, .014, .03], [.15, .026, .03], [0, -.25, 0], .008); b.box('#7a5a38', [0, .036, 0], [.04, .03, .13], [0, .5, 0], .008); }); qPit.visible = false; g.add(qPit);
  const qTr = qG(g, 0, 0, 0); qTr.visible = false; qTr.add(qmk(9795, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.11, .014, .11], [0, 0, 0], .008); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.1, .004, .1], [0, 0, 0], .004); }, false));
  [[-.04, .02, -.03], [.045, .02, -.025], [0, .02, .045], [-.05, .02, .042], [.05, .02, .04], [.002, .036, -.002]].forEach(([x, y, z], k) => { const m = qP(qTr, 9796 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .008, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c09858', [0, .008, 0], [.026, .002, .026], [0, 0, 0], .006); }, false); m.position.set(x, y, z); m.visible = true; });
  const qBF = new THREE.Group(); qBF.visible = false; g.add(qBF);
  const qBFT = [[-.06, 0, .035, '#ff8a30'], [.06, 0, .035, '#ff9a40'], [0, .02, .05, '#ffa848'], [-.03, .05, .035, '#ffc060'], [.035, .055, .032, '#ffc868'], [0, .1, .03, '#ffe090']].map(([x, y, s, c], k) => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.userData = { x, y, s, k }; qBF.add(m); return m; });
  const qBFg = [qGlow(0, 0, 0, .55, '#ff9a50'), qGlow(0, 0, 0, .34, '#ffd890'), qGlow(0, 0, 0, 1.0, '#ff8a40')];
  const qBPool = pool(.95, '#ff9a50', 0); qBPool.visible = false; g.add(qBPool);
  const qBSm = Array.from({ length: 12 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#d8ccbc', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 12, a: k * 2.39 }; });
"""
s = s[:i] + NEW + s[j:]
# the glow of the altar fire and the glory of the tent
s = rep(s, "const qK1 = t => ON(t, 24.4, 24.9, 26.4, 27.6), qK2 = t => ON(t, 29.6, 30.3, 35.0, 35.6), qK3 = t => ON(t, 47.4, 48.0, 51.9, 52.6);   // the glow of the altar fire: at the atonement (6:7), through the night of the burnt offering (6:9) and when the wood is added (6:12-13)",
         "const qK1 = t => ON(t, 38.7, 39.2, 40.0, 40.9), qK2 = t => ON(t, 2.7, 3.2, 3.8, 4.4), qK3 = t => ON(t, 57.2, 57.8, 58.6, 59.4);   // the glow of the altar fire: at the fat (7:23-25), at the law of the guilt offering (7:1-5) and when the offerings are brought (7:38)")
s = rep(s, "gk = Math.min(1, ON(t, .5, 1.1, 2.4, 3.4) + .5 * ON(t, 26.4, 26.9, 27.8, 28.4) + .4 * ON(t, 34.0, 34.6, 35.3, 36.0) + .5 * ON(t, 50.9, 51.4, 52.0, 52.8) + .6 * ON(t, 57.6, 58.3, 61.0, 62.5) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.4, 3.3);",
         "gk = Math.min(1, ON(t, .5, 1.1, 2.4, 3.4) + .6 * ON(t, 4.0, 4.4, 5.2, 5.8) + .5 * ON(t, 37.4, 38.0, 38.6, 39.2) + .6 * ON(t, 51.4, 52.0, 53.4, 54.2) + .6 * ON(t, 57.6, 58.3, 61.0, 62.5) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.4, 3.3) + .8 * ON(t, 52.0, 52.5, 53.2, 53.8);")
s = rep(s, "the glory shows at \"the LORD told Moses\" (6:1), at the forgiveness (6:7), when the fire is kept burning (6:9), when it shall not go out (6:13) and in the last picture", "the glory shows at \"the LORD gave Moses\" (7:1), at \"most holy\" (7:1), when the LORD forbids (7:23), when the LORD gave Moses the laws (7:38) and in the last picture")
s = rep(s, "orange at the altar while the priest makes atonement and through the night", "orange at the altar while the fat burns")
assert not any(x in s for x in ('Leviticus 6', 'exo96', 'qPan', 'qStone', 'qLnW', 'qTray', 'qLfT', 'qEat', 'qAshM', 'qLg', 'qPu', 'qBn', 'qSk', 'qCo')), [l[:100] for l in s.split('\n') if any(x in l for x in ('Leviticus 6', 'exo96', 'qPan', 'qStone', 'qTray', 'qAshM'))]
open(T + 'newobj_tail97.js', 'w').write(s if s.endswith('\n') else s + '\n')
print('newobj_tail97.js', len(s))
