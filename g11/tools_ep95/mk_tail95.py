#!/usr/bin/env python3
# Builds newobj_tail95.js (the objects of Leviticus 5: confession and the sin offering of the poor) from the Ep94 tail (altar fire, wood, smoke, dwelling logic, ropes) with the times of this episode, plus three new things:
# the basket with the two turtledoves of the poor man (5:7), the cloth bag with a tenth of an ephah of fine flour (5:11), and the golden motes of the confession (5:5; a picture of words rising to the dwelling, Cinematic interpretation).
T = '/home/claude/g11/tools_ep95/'
s = open('/home/claude/g11/tools_ep94/newobj_tail94.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
L = s.split('\n')
assert L[0].startswith('  // ---------------- Leviticus 4'), L[0][:50]
head = ["  // ---------------- Leviticus 5 (5:1-13): sins that weigh on the conscience: a witness who stays silent (5:1), touching something unclean without knowing it (5:2-3), a rash oath forgotten (5:4); in each case the person must confess the sin he has committed (5:5);",
        "  // then he brings a female lamb or goat as a sin offering and the priest makes atonement for him (5:6); if he cannot afford a lamb, two turtledoves or two pigeons (5:7); if even that is beyond him, a tenth of an ephah of fine flour, with no oil and no frankincense (5:11); in every case the priest makes atonement and he is forgiven (5:10, 5:13).",
        "  // Cinematic interpretation (Scripture gives none of the pictures): the dwelling with the cloud at rest, the yard, who stands where, the carcass, the basket, the bag, the golden motes of the words of confession; the slaughter itself is not shown."]
s = '\n'.join(head + L[3:])
s = s.replace('exo94', 'exo95')
s = rep(s, "const qK1 = t => ON(t, 20.6, 21.3, 23.0, 25.5), qK2 = t => ON(t, 29.2, 29.8, 31.5, 33.0), qK3 = t => ON(t, 50.9, 51.6, 54.5, 58.0);   // the fat of the bull of the priest (4:8-10) and of the bull of the community (4:19) is burned; the third glow is the forgiveness (4:35)",
         "const qK1 = t => ON(t, 28.4, 29.0, 31.0, 33.0), qK2 = t => ON(t, 37.4, 38.0, 39.0, 41.0), qK3 = t => ON(t, 57.2, 57.9, 61.0, 62.9);   // the glow of the altar fire: at the confession (5:5), at the atonement for the man with the lamb (5:6) and at the forgiveness (5:10, 5:13)")
s = rep(s, "gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 17.9, 18.5, 19.4, 20.4) + .3 * ON(t, 29.2, 29.8, 31.0, 32.5) + .6 * ON(t, 50.6, 51.3, 54.0, 56.0) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);",
         "gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 28.6, 29.2, 30.8, 32.0) + .3 * ON(t, 37.6, 38.2, 39.0, 40.5) + .6 * ON(t, 57.6, 58.3, 61.0, 62.5) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);")
s = rep(s, "[20.5, 29.3, 9999].forEach((tp, k) => {", "[9999, 9999, 9999].forEach((tp, k) => {")
s = rep(s, "// ---- the fat laid on the wood of the altar (4:8-10, 4:19) burns and sinks; no blood is shown on the altar", "// ---- (no fat is laid on the altar and no blood is shown in this chapter's story)")
s = rep(s, "the glory shows at \"the LORD told Moses\" (4:1), when the blood is brought before the LORD (4:6-7), at the forgiveness (4:35) and in the last picture", "the glory shows at \"the LORD spoke\" (5:1), at the confession (5:5), at the atonement for the man with the lamb (5:6), at the forgiveness (5:10, 5:13) and in the last picture")
s = rep(s, "// the fat (the altar) and the glory (the tent) share one light: gold at the door of the tent before the fat is burned, orange at the altar after it", "// the glow (the altar) and the glory (the tent) share one light: gold at the door of the tent, orange at the altar while the priest makes atonement")
NEW = """  // the basket of the old man with the two turtledoves (5:7), the cloth bag with a tenth of an ephah of fine flour (5:11) and the golden motes of the words of confession (5:5)
  const qBk = qG(g, 0, 0, 0); qBk.visible = false;
  qBk.add(qmk(9500, b => { b.add(G.cylT, '#9a7a46', [0, 0, 0], [.058, .05, .058], [0, 0, 0], .02); b.add(G.cyl6, '#7a5c32', [0, .046, 0], [.047, .007, .047], [0, 0, 0], .01); b.add(G.cyl6, '#6a4c28', [0, .004, 0], [.052, .006, .052], [0, 0, 0], .01); b.box('#b89a60', [0, .02, .0], [.118, .006, .008], [0, 0, 0], .01); b.box('#b89a60', [0, .034, .0], [.1, .006, .008], [0, 0, 0], .01); }, false));
  const qDv = [[-.016, .066, .004, .6, '#b8a890', '#a89478'], [.02, .066, -.006, 2.7, '#ece8de', '#d0c8b8']].map(([x, y, z, ry, c1, c2], k) => { const m = qmk(9502 + k, b => { b.add(G.ico1, c1, [0, 0, 0], [.025, .017, .016], [0, 0, 0], .015); b.add(G.ico0, c1, [.021, .013, 0], [.009, .009, .009], [0, 0, 0], .01); b.box(c2, [-.027, .004, 0], [.022, .004, .012], [0, 0, .2], .01); b.add(G.cone5, '#c8a060', [.03, .012, 0], [.0035, .008, .0035], [0, 0, -1.57], .005); b.add(G.ico0, c2, [-.004, .008, 0], [.015, .006, .019], [0, 0, 0], .01); }, false); m.userData = { x, y, z, ry, k }; m.position.set(x, y, z); m.rotation.y = ry; qBk.add(m); return m; });
  const qFB = qG(g, 0, 0, 0); qFB.visible = false;
  qFB.add(qmk(9510, b => { b.add(G.ico1, '#d8cba0', [0, .03, 0], [.046, .04, .04], [0, 0, 0], .02); b.add(G.cylT, '#c8b88a', [0, .052, 0], [.028, .02, .028], [0, 0, 0], .015); b.add(G.cyl6, '#7a5a38', [0, .062, 0], [.03, .004, .03], [0, 0, 0], .01); b.add(G.ico0, '#f6f0e0', [0, .078, 0], [.03, .013, .03], [0, 0, 0], .01); b.add(G.ico0, '#ece4cc', [.012, .082, .004], [.014, .007, .014], [0, 0, 0], .01); }, false));
  const qMo = Array.from({ length: 18 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k % 3 ? '#ffe08a' : '#fff0c0', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 18, a: k * 2.39 }; });
"""
s = rep(s, "  // the glow (the altar) and the glory (the tent) share one light", NEW + "  // the glow (the altar) and the glory (the tent) share one light")
assert 'Leviticus 4' not in s and 'exo94' not in s, [l[:80] for l in s.split('\n') if 'exo94' in l or 'Leviticus 4' in l]
open(T + 'newobj_tail95.js', 'w').write(s if s.endswith('\n') else s + '\n')
print('newobj_tail95.js', len(s))
