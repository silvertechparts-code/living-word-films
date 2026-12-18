#!/usr/bin/env python3
# Builds newobj_tail99.js (the objects of Leviticus 9: the priests' garments (put on in Leviticus 8) worn from the first picture, the parts of the offerings on the altar, the fire that came out from before the LORD with its sparks and flash,
# the glory over the tent) from the Ep98 tail (altar fire, wood, smoke, dwelling logic) with the times of this episode.
T = '/home/claude/g11/tools_ep99/'
s = open('/home/claude/g11/tools_ep98/newobj_tail98.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
L = s.split('\n')
assert L[0].startswith('  // ---------------- Leviticus 8'), L[0][:50]
head = ["  // ---------------- Leviticus 9 (NRSV-CE 9:1-24): on the eighth day Moses calls Aaron, his sons and the elders of Israel (9:1); he tells Aaron to take a bull calf for a sin offering and a ram for a burnt offering, both without blemish (9:2), and the Israelites to bring their offerings, for today the LORD will appear to them (9:3-4);",
        "  // the community stands before the LORD and Moses says: do as he commanded, and his glory will appear to you (9:5-6); Aaron makes the offerings, first for himself, then for the people, as commanded (9:7-21); he raises his hands and blesses the people (9:22); Moses and Aaron go into the tent of meeting, come out and bless the people (9:23);",
        "  // the glory of the LORD appears to all the people; fire comes out from before the LORD and consumes the offering and the fat on the altar; the people shout for joy and fall on their faces (9:23-24).",
        "  // Cinematic interpretation (Scripture gives none of the pictures): who stands where, the animals, the parts on the altar, the fire that comes out of the tent as a light, the sparks, the gold light of the glory; no animal is killed and no blood is shown in the picture."]
s = '\n'.join(head + L[4:])
s = s.replace('exo98', 'exo99')
i = s.index("  // the props of Leviticus 8:"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
old = s[i:j]
a = old.index("  const qGEM = "); b = old.index("  // the cloth with the garments laid out")
VEST = old[a:b]
assert 'const qDress' in VEST and VEST.count('\n') > 14, VEST.count('\n')
NEW = r"""  // the props of Leviticus 9: the garments of Aaron and his sons (put on in Leviticus 8), the parts of the offerings on the altar, the fire from before the LORD (a light that runs from the door of the tent to the altar) with its flash and its sparks
""" + VEST + r"""  // the parts of the offerings on the altar (9:8-21): small pieces of meat and of fat; the fire that came out from before the LORD consumes them (9:24)
  const qParts = Array.from({ length: 7 }, (_, k) => { const m = qmk(9900 + k, b => { b.box(k % 3 === 2 ? '#e4d4a8' : '#8a3a2a', [0, 0, 0], [.07 + .01 * (k % 3), .035, .05], [0, k * .7, 0], .006); b.box(k % 2 ? '#e8d8b0' : '#a8503a', [0, .026, 0], [.05, .02, .04], [0, k * .4, 0], .005); }, false); m.visible = false; g.add(m); return m; });
  const qPPos = [[-.09, -.05], [.08, -.06], [0, .07], [-.07, .08], [.1, .06], [0, -.02], [-.02, .02]];
  const qPG = qGlow(0, 0, 0, .8, '#ffd890');
  // the fire from before the LORD (9:24): a thin bright line from the door of the tent to a head of light that runs to the altar, a trail of glows, the flash on the altar, the sparks that rise
  const qFSb = (() => { const geo = new THREE.BoxGeometry(.016, 1, .016); geo.translate(0, .5, 0); const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#fff0b8', transparent: true, opacity: 0, toneMapped: false })); m.visible = false; g.add(m); return m; })();
  const qFSg = [0, 1, 2, 3, 4, 5].map(k => qGlow(0, 0, 0, .34 - .03 * k, k < 2 ? '#fff6d0' : '#ffd890'));
  const qFlA = qGlow(0, 0, 0, 1.7, '#ffe8b0');
  const qSpk = Array.from({ length: 16 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k % 3 ? '#ffd070' : '#fff0b8', toneMapped: false })); m.visible = false; g.add(m); return { m, ph: (k * .618) % 1, dx: .12 * Math.sin(k * 2.1), dz: .12 * Math.cos(k * 1.7) }; });
"""
s = s[:i] + NEW + s[j:]
# the glow of the altar fire, the fire from the LORD and the glory of the tent
s = rep(s, "const qK1 = t => ON(t, 37.6, 38.2, 40.0, 41.2), qK2 = t => ON(t, 50.6, 51.2, 52.4, 53.4), qK3 = t => ON(t, 59.8, 60.3, 61.3, 62.4);   // the glow of the altar fire: when the offerings are made (8:14-21), at the sprinkling (8:30) and at the end (8:36)",
         "const qK1 = t => ON(t, 31.5, 31.9, 32.8, 33.2), qK2 = t => ON(t, 33.1, 33.5, 35.4, 36.2), qK3 = t => ON(t, 50.4, 51.2, 57.5, 59.6);   // the glow of the altar fire: Aaron's own offerings (9:8-14), the offerings of the people (9:15-21) and the fire from before the LORD (9:24)")
s = rep(s, "const qFire = t => Math.min(1, .3 + .24 * qK1(t) + .24 * qK2(t) + .24 * qK3(t));", "const qFire = t => Math.min(1, .3 + .2 * qK1(t) + .2 * qK2(t) + .5 * qK3(t));")
s = rep(s, "bf = .3 * (qK1(t) + qK2(t) + qK3(t));", "bf = .3 * (qK1(t) + qK2(t)) + .55 * qK3(t);")
s = rep(s, "qSet(qBsGl, (.12 + .5 * ON(t, 27.6, 27.95, 28.6, 29.1)) * fl); qSet(qDwGl, (.3 + .5 * ON(t, .6, 1.2, 2.4, 3.4) + .6 * ON(t, 25.6, 26.0, 27.3, 27.9)) * fl);",
         "qSet(qBsGl, (.12 + .25 * ON(t, 46.5, 47.5, 64, 65)) * fl); qSet(qDwGl, (.3 + .3 * ON(t, 18.4, 19.1, 20.4, 21.2) + .2 * ON(t, 41.9, 42.4, 43.2, 43.8) + .75 * ON(t, 46.4, 47.4, 64, 65)) * fl);")
s = rep(s, "qSet(qAlGl, (.1 + .35 * fk + .55 * ON(t, 27.3, 27.6, 28.5, 29.0)) * fl); }", "qSet(qAlGl, (.1 + .35 * fk + .5 * qK3(t)) * fl); }")
# the parts on the altar, the fire from the LORD, the sparks (after the empty blood block, before the smoke)
k = s.index("    // ---- the smoke: a thin thread from the altar all through")
ADD = r"""    // ---- the parts of the offerings on the altar (9:8-21): four of Aaron's own (31.75-32.6), three of the people (33.3-33.8); the fire from before the LORD consumes them (52.3-54.4)
    { const top = qALtop + .018; qParts.forEach((m, k) => { const ton = k < 4 ? 31.75 + .22 * k : 33.3 + .25 * (k - 4), toff = 52.3 + .28 * k, u = smooth(ton, ton + .25, t) * (1 - smooth(toff, toff + .5, t));
        m.visible = u > .01; if (m.visible) { m.position.set(qAX + qPPos[k][0], top + (k > 4 ? .02 : 0), qAZ + qPPos[k][1]); m.scale.setScalar(qn(u * qPop(t, ton, .3))); } });
      qPG.position.set(qAX, qALtop + .12, qAZ); qSet(qPG, .9 * ON(t, 52.0, 52.5, 54.4, 55.4) * fl); }
    // ---- the fire from before the LORD (9:24, 49.85-52.0): a thin line of light from the door of the tent to a head that runs to the altar; the flash on the altar; the sparks that rise (51.2-55.8)
    { const A = ON(t, 49.85, 50.2, 51.2, 51.8), ud = smooth(49.9, 50.95, t), P0 = [qDW.x, qB + .26, qDW.front - .2], P1 = [qAX, qALtop + .18, qAZ];
      const at = u => new THREE.Vector3(lerp(P0[0], P1[0], u), lerp(P0[1], P1[1], u) + .12 * Math.sin(Math.PI * u), lerp(P0[2], P1[2], u));
      qFSb.material.opacity = A; ropeTo(qFSb, new THREE.Vector3(P0[0], P0[1], P0[2]), at(ud), A > .02 && ud > .005);
      qFSg.forEach((sp, k) => { const q = at(Math.max(0, ud - .07 * k)); sp.position.copy(q); qSet(sp, A * (1 - k / 6) * .95); });
      qFlA.position.set(qAX, qALtop + .15, qAZ); qSet(qFlA, .7 * ON(t, 50.85, 51.15, 51.8, 52.6) * fl);
      const sk = ON(t, 51.2, 51.6, 55.0, 55.8);
      qSpk.forEach((o, k) => { const q = (((t * .45 + o.ph) % 1) + 1) % 1; o.m.visible = sk > .02; o.m.position.set(qAX + o.dx * (.3 + q), qALtop + .15 + .75 * q, qAZ + o.dz * (.3 + q)); o.m.scale.setScalar(.007 * (1 - q) * sk + .0001); }); }
"""
s = s[:k] + ADD + s[k:]
# the glory over the tent: a first glow at "the LORD will appear" (9:4), at "his glory will appear" (9:6), inside the tent (9:23) and from "the glory of the LORD appeared" to the end
s = rep(s, "gk = Math.min(1, ON(t, .5, 1.1, 2.4, 3.4) + .5 * ON(t, 31.3, 31.7, 32.8, 33.3) + .6 * ON(t, 52.3, 52.8, 53.9, 54.5) + .6 * ON(t, 60.5, 61.0, 62.0, 62.9) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.4, 3.3) + .8 * ON(t, 52.6, 53.0, 53.6, 54.2);",
         "gk = Math.min(1, .3 * ON(t, .3, .9, 1.7, 2.5) + .5 * ON(t, 18.4, 19.1, 20.4, 21.2) + .6 * ON(t, 26.6, 27.4, 28.2, 29.0) + .2 * ON(t, 41.9, 42.4, 43.2, 43.8) + ON(t, 46.4, 47.5, 64, 65)), gp = .5 * ON(t, 18.8, 19.4, 20.0, 20.8) + .6 * ON(t, 27.0, 27.6, 28.0, 28.8) + 1.0 * ON(t, 46.5, 47.6, 64, 65);")
s = rep(s, "the glory shows at \"the LORD told Moses\" (8:1), at \"to consecrate him\" (8:12), at \"consecrated them\" (8:30) and in the last picture", "the glory shows faintly in the first light, at \"the LORD will appear\" (9:4), at \"his glory will appear\" (9:6), inside the tent (9:23) and fully from \"the glory of the LORD appeared\" (9:23) to the last picture")
s = rep(s, "orange at the altar while the offerings are made", "orange at the altar while the offerings burn and when the fire from the LORD consumes them")
bad = [r'Leviticus 8', r'exo98', r'\bqClo\b', r'\bqGBi\b', r'\bqGBp\b', r'\bqWJ\b', r'\bqOil\b', r'\bqTr\b', r'\bqBw\b', r'\bmkMark\b', r'\bqDr8\b', r'\bqDays\b', r'\bqHd\b', r'\bqOilGl\b']
import re
hits = [l[:110] for l in s.split('\n') if any(re.search(x, l) for x in bad)]
hits = [h for h in hits if 'put on in Leviticus 8' not in h]
assert not hits, hits
open(T + 'newobj_tail99.js', 'w').write(s if s.endswith('\n') else s + '\n')
print('newobj_tail99.js', len(s))
