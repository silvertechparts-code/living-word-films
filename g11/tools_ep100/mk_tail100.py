#!/usr/bin/env python3
# Builds newobj_tail100.js (the objects of Leviticus 10: the censers of Nadab and Abihu with their coals and smoke, the fire that came out from before the LORD as two lines of light with its flashes and sparks, the cloth over the two (10:4-5) and the same bundles carried by the cousins,
# a clay jar and a cup (10:9), the glory over the tent) from the Ep99 tail (altar fire, wood, smoke, the garments, the dwelling logic) with the times of this episode.
T = '/home/claude/g11/tools_ep100/'
s = open('/home/claude/g11/tools_ep99/newobj_tail99.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
L = s.split('\n')
assert L[0].startswith('  // ---------------- Leviticus 9'), L[0][:50]
head = ["  // ---------------- Leviticus 10 (NRSV-CE 10:1-20): Nadab and Abihu, the sons of Aaron, each take a censer, put fire and incense on it and offer unholy fire before the LORD, which he had not commanded (10:1); fire comes out from the LORD and consumes them and they die before the LORD (10:2);",
        "  // Moses tells Aaron what the LORD meant: among those who are near me I will be shown holy (10:3); Aaron is silent (10:3); the cousins of Aaron carry the bodies out of the camp (10:4-5); Aaron and his sons are not to show mourning, but the whole house of Israel may mourn (10:6);",
        "  // the LORD speaks to Aaron: no wine or strong drink when you enter the tent of meeting, to tell the holy from the common and the clean from the unclean and to teach the Israelites all the laws the LORD has given through Moses (10:8-11); Moses questions how the sin offering was handled and accepts Aaron's answer (10:16-20).",
        "  // Cinematic interpretation (Scripture gives none of the pictures): who stands where, the censers, the two lines of light from the tent (the fire), the cloth over the bodies (no body, no wound and no face of the LORD is shown), the walking; the places and the light are a picture, not a Bible quotation."]
s = '\n'.join(head + L[4:])
s = s.replace('exo99', 'exo100')
i = s.index("  // the parts of the offerings on the altar (9:8-21): small pieces of meat and of fat"); j = s.index("  // the glow (the altar) and the glory (the tent) share one light")
NEW = r"""  // the censers of Nadab and Abihu (10:1): a bronze pan hanging on a chain from the hand (the chain runs along the prop's +y: it hangs down when the prop is turned to point down), the coals, a glow and a thread of smoke
  const qCen = [0, 1].map(k => { const m = qmk(10001 + k, b => { b.box('#8a8272', [0, .06, 0], [.006, .12, .006], [0, 0, 0], .002); b.add(G.cylT, '#9a7438', [0, .125, 0], [.052, .03, .052], [0, 0, 0], .008); b.add(G.cyl6, '#ff7a28', [0, .122, 0], [.04, .008, .04], [0, 0, 0], .002); }, false); m.visible = false; g.add(m); return m; });
  const qCenG = [0, 1].map(() => qGlow(0, 0, 0, .34, '#ff9a50'));
  const qCS = Array.from({ length: 14 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e8e0d4', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, c: k & 1, ph: (k >> 1) / 7, a: k * 2.1 }; });
  const qNP = [__ND__, __AD__], qBD = [__B0__, __B1__], qCP = [__C0__, __C1__];
  // the fire from before the LORD (10:2): two thin lines of light from the door of the tent, each with a head of light that runs to one of the two; a trail of glows, the flash on them, the sparks that rise
  const qFSb = [0, 1].map(() => { const geo = new THREE.BoxGeometry(.016, 1, .016); geo.translate(0, .5, 0); const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#fff0b8', transparent: true, opacity: 0, toneMapped: false })); m.visible = false; g.add(m); return m; });
  const qFSg = [0, 1].map(() => [0, 1, 2, 3, 4, 5].map(k => qGlow(0, 0, 0, .34 - .03 * k, k < 2 ? '#fff6d0' : '#ffd890')));
  const qFlA = [0, 1].map(() => qGlow(0, 0, 0, 1.1, '#ffe8b0'));
  const qSpk = Array.from({ length: 16 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k % 3 ? '#ffd070' : '#fff0b8', toneMapped: false })); m.visible = false; g.add(m); return { m, ph: (k * .618) % 1, dx: .1 * Math.sin(k * 2.1), dz: .1 * Math.cos(k * 1.7), c: k & 1 }; });
  // the two bodies under cloth (10:4-5): a long bundle of linen with a darker fold; first it lies before the door of the tent, then the cousins carry it west
  const qBun = [0, 1].map(k => { const m = qmk(10010 + k, b => { b.box('#ece4d0', [0, 0, 0], [.12, .52, .1], [0, 0, 0], .035); b.box('#d6ccb2', [.018, 0, .004], [.03, .46, .09], [0, 0, 0], .01); b.box('#e4dcc6', [-.02, .12, .001], [.04, .2, .09], [0, 0, 0], .012); }, true); m.visible = false; g.add(m); return m; });
  // a clay jar and a cup for the wine (10:9)
  const qCup = qmk(10030, b => { b.add(G.cylT, '#b87a4a', [0, 0, 0], [.03, .045, .03], [0, 0, 0], .006); b.add(G.cyl6, '#8a5a2a', [0, .003, 0], [.036, .006, .036], [0, 0, 0], .002); }, false); qCup.visible = false; g.add(qCup);
"""
NEW = NEW.replace('__ND__', '[%s, %s]' % ('3.62', '9.52')).replace('__AD__', '[3.22, 9.62]').replace('__B0__', '[3.62, 9.44]').replace('__B1__', '[3.22, 9.54]').replace('__C0__', '[3.8, 9.6]').replace('__C1__', '[3.04, 9.7]')
s = s[:i] + NEW + s[j:]
# the glow of the altar fire: (kept low) and the smoke at the sin offering (10:16-18) at the end
s = rep(s, "const qK1 = t => ON(t, 31.5, 31.9, 32.8, 33.2), qK2 = t => ON(t, 33.1, 33.5, 35.4, 36.2), qK3 = t => ON(t, 50.4, 51.2, 57.5, 59.6);   // the glow of the altar fire: Aaron's own offerings (9:8-14), the offerings of the people (9:15-21) and the fire from before the LORD (9:24)",
         "const qK1 = t => ON(t, 55.0, 55.7, 58.2, 59.2), qK2 = t => ON(t, 10.9, 11.4, 12.4, 13.4), qK3 = t => 0;   // the glow of the altar fire: the smoke at the sin offering (10:16-18) and a flicker when the fire from the LORD comes out (10:2)")
s = rep(s, "const qFire = t => Math.min(1, .3 + .2 * qK1(t) + .2 * qK2(t) + .5 * qK3(t));", "const qFire = t => Math.min(1, .3 + .3 * qK1(t) + .2 * qK2(t));")
s = rep(s, "bf = .3 * (qK1(t) + qK2(t)) + .55 * qK3(t);", "bf = .3 * (qK1(t) + qK2(t));")
s = rep(s, "qSet(qBsGl, (.12 + .25 * ON(t, 46.5, 47.5, 64, 65)) * fl); qSet(qDwGl, (.3 + .3 * ON(t, 18.4, 19.1, 20.4, 21.2) + .2 * ON(t, 41.9, 42.4, 43.2, 43.8) + .75 * ON(t, 46.4, 47.4, 64, 65)) * fl);",
         "qSet(qBsGl, (.12 + .3 * ON(t, 45.6, 46.2, 47.0, 47.6)) * fl); qSet(qDwGl, (.3 + .5 * ON(t, 10.3, 10.7, 12.8, 14.0) + .3 * ON(t, 21.9, 22.5, 23.5, 24.4) + .3 * ON(t, 36.3, 36.9, 39.0, 40.4) + .3 * ON(t, 43.6, 44.1, 45.0, 45.6) + .2 * ON(t, 50.5, 51.0, 52.0, 52.7)) * fl);")
s = rep(s, "qSet(qAlGl, (.1 + .35 * fk + .5 * qK3(t)) * fl); }", "qSet(qAlGl, (.1 + .35 * fk + .3 * qK1(t)) * fl); }")
# the censers, the fire from the LORD, the bodies and the jar (instead of the parts of the offerings and the fire of Ep99)
i = s.index("    // ---- the parts of the offerings on the altar (9:8-21)"); j = s.index("    // ---- the smoke: a thin thread from the altar all through")
ADD = r"""    // ---- the censers (10:1): the coals and the incense: held in the right hand of Nadab and Abihu from "took" (3.55) to the fall (12.75), then they lie before the bodies until the cousins have gone (33.0)
    { const heldO = [], cp = [];
      [0, 1].forEach(k => { const m = qCen[k], f = SN[k], held = t >= 3.5 && t < 12.75 && f.group.visible, lying = t >= 12.75 && t < 33.0;
        if (held) { const hd = handW(f, 0); dirV.set(0, -1, 0); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x, hd.y + .015, hd.z); m.visible = true; m.scale.setScalar(qn(smooth(3.5, 3.8, t) * qPop(t, 3.5, .3))); }
        else if (lying) { dirV.set(k ? -.92 : .95, .06, k ? .4 : -.3).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(qCP[k][0], hC(qCP[k][0], qCP[k][1]) + .03, qCP[k][1]); m.visible = true; m.scale.setScalar(1); }
        else m.visible = false;
        const on = m.visible; cp.push(m.position.clone());
        qSet(qCenG[k], (held ? .5 * smooth(4.2, 4.9, t) + .25 * smooth(5.3, 6.0, t) : lying ? .3 * (1 - smooth(13.0, 26.0, t)) : 0) * fl);
        if (on) qCenG[k].position.set(cp[k].x, cp[k].y + (held ? -.03 : .03), cp[k].z); });
      const sm = t < 5.4 ? .2 * smooth(4.6, 5.3, t) : t < 12.75 ? .2 + .8 * smooth(5.4, 6.1, t) : t < 33.0 ? .5 * (1 - smooth(13.0, 30.0, t)) + .05 : 0;
      qCS.forEach((o, k) => { const q = (((t * .55 + o.ph) % 1) + 1) % 1, on = qCen[o.c].visible && sm > .02; o.m.visible = on; if (!on) return; const p = cp[o.c];
        o.m.position.set(p.x + .03 * Math.sin(o.a + t * .9 + q * 4) * (.3 + q), p.y + .03 + .34 * q, p.z + .02 * Math.cos(o.a + t * .7)); o.m.scale.setScalar(.012 + .03 * q * (.6 + sm)); o.m.material.opacity = .6 * sm * Math.sin(Math.PI * q); }); }
    // ---- the fire from before the LORD (10:2, 10.55-13.5): two thin lines of light from the door of the tent run to the two sons; the flash on them; the sparks that rise (11.4-14.2)
    { const A = ON(t, 10.55, 10.85, 11.7, 12.3), ud = smooth(10.6, 11.25, t), P0 = [qDW.x, qB + .26, qDW.front - .2];
      [0, 1].forEach(k => { const Pk = [qNP[k][0], hC(qNP[k][0], qNP[k][1]) + .3, qNP[k][1]];
        const at = u => new THREE.Vector3(lerp(P0[0], Pk[0], u), lerp(P0[1], Pk[1], u) + .1 * Math.sin(Math.PI * u), lerp(P0[2], Pk[2], u));
        qFSb[k].material.opacity = A; ropeTo(qFSb[k], new THREE.Vector3(P0[0], P0[1], P0[2]), at(ud), A > .02 && ud > .005);
        qFSg[k].forEach((sp, j) => { const q = at(Math.max(0, ud - .07 * j)); sp.position.copy(q); qSet(sp, A * (1 - j / 6) * .95); });
        qFlA[k].position.set(Pk[0], Pk[1], Pk[2]); qSet(qFlA[k], .75 * ON(t, 11.1, 11.45, 12.4, 13.4) * fl); });
      const sk = ON(t, 11.4, 11.8, 13.4, 14.2);
      qSpk.forEach((o, k) => { const q = (((t * .6 + o.ph) % 1) + 1) % 1, Pk = qNP[o.c]; o.m.visible = sk > .02; o.m.position.set(Pk[0] + o.dx * (.3 + q), hC(Pk[0], Pk[1]) + .12 + .7 * q, Pk[1] + o.dz * (.3 + q)); o.m.scale.setScalar(.007 * (1 - q) * sk + .0001); }); }
    // ---- the two bodies under cloth (10:4-5): the bundles lie before the door of the tent from 14.45 and are lifted by the bearers at 29.4; carried west (29.6-33.4) they are held in front of the two cousins
    { [0, 1].forEach(k => { const m = qBun[k], f = BRF[k], tOn = 14.45 + .12 * k, lifted = smooth(29.3, 29.6, t), carry = t >= 29.3 && t < 33.5 && f.group.visible;
        if (t < tOn || t >= 33.5) { m.visible = false; return; }
        if (carry) { const a = handW(f, 0), b = handW(f, 1); const mid = a.add(b).multiplyScalar(.5); const p0 = qBD[k]; const gy = hC(p0[0], p0[1]) + .045;
          const hx = lerp(p0[0], mid.x, lifted), hy = lerp(gy, mid.y + .02, lifted), hz = lerp(p0[1], mid.z, lifted);
          dirV.set(lerp(0, -.95, lifted), lerp(0, .05, lifted), lerp(-1, .1, lifted)).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hx, hy, hz); m.visible = true; m.scale.setScalar(1); }
        else { dirV.set(0, .05, -1).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(qBD[k][0], hC(qBD[k][0], qBD[k][1]) + .045, qBD[k][1]); m.visible = true; m.scale.setScalar(qn(smooth(tOn, tOn + .3, t) * qPop(t, tOn, .35))); } }); }
    // ---- the jar and the cup of wine (10:9): on the ground beside Aaron while the LORD tells him what to avoid
    { const u = smooth(39.5, 39.8, t) * (1 - smooth(42.9, 43.2, t)); JARP.visible = u > .01; qCup.visible = u > .01;
      if (u > .01) { JARP.position.set(__JX__, hC(__JX__, __JZ__), __JZ__); JARP.scale.setScalar(qn(1.2 * u)); JARP.rotation.y = .6; qCup.position.set(__JX__ + .16, hC(__JX__ + .16, __JZ__ + .05), __JZ__ + .05); qCup.scale.setScalar(qn(u)); } }
"""
ADD = ADD.replace('__JX__', '3.3').replace('__JZ__', '10.25')
s = s[:i] + ADD + s[j:]
# the glory over the tent: a first glow in the first light, at the fire from the LORD, at "I will be shown holy" (10:3), when the LORD speaks to Aaron (10:8), at "the holy" and at the laws (10:11)
a = s.index("gk = Math.min(1, .3 * ON(t, .3, .9, 1.7, 2.5)"); b = s.index("\n", a)
s = s[:a] + ("gk = Math.min(1, .3 + .4 * ON(t, 10.3, 10.7, 12.8, 14.0) + .35 * ON(t, 21.9, 22.5, 23.5, 24.4) + .4 * ON(t, 36.3, 36.9, 39.0, 40.4) + .3 * ON(t, 43.6, 44.1, 45.0, 45.6) + .25 * ON(t, 50.5, 51.0, 52.0, 52.7)), gp = .6 * ON(t, 10.4, 10.9, 12.2, 13.4) + .5 * ON(t, 22.0, 22.6, 23.3, 24.2) + .6 * ON(t, 37.0, 37.6, 38.8, 39.6) + .5 * ON(t, 43.8, 44.3, 44.9, 45.5) + .35 * ON(t, 50.6, 51.1, 51.9, 52.6);") + s[b:]
s = rep(s, "the glory shows faintly in the first light, at \"the LORD will appear\" (9:4), at \"his glory will appear\" (9:6), inside the tent (9:23) and fully from \"the glory of the LORD appeared\" (9:23) to the last picture",
         "the glory shows faintly all through, strongly when the fire comes out (10:2), at \"I will be shown holy\" (10:3), when the LORD speaks to Aaron (10:8), at \"the holy\" and at the laws (10:11)")
s = rep(s, "orange at the altar while the offerings burn and when the fire from the LORD consumes them", "orange at the altar; a white-gold light at the door of the tent when the fire from the LORD comes out")
a = s.index("      const kf = Math.max(qK1(t), qK2(t), qK3(t)); fireL.color"); b = s.index("}\n  };", a)
s = s[:a] + r"""      const ks = ON(t, 10.5, 10.8, 12.6, 13.6), kf = qK1(t);
      fireL.color.setRGB(1, .72 + .16 * (1 - ks) * (1 - kf), .4 + .35 * (1 - ks) * (1 - kf)); fireL.position.set(lerp(qAX, 3.45, ks), qALtop + .5, lerp(qAZ + .1, 9.9, ks));
      fireL.intensity = (.55 * fk + .9 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * .5 + 1.9 * ks * fl; """ + s[b:]
bad = [r'Leviticus 9', r'exo99', r'qParts', r'qPPos', r'qPG\b', r'\(9:']
import re
hits = [l[:120] for l in s.split('\n') if any(re.search(x, l) for x in bad)]
hits = [h for h in hits if 'put on in Leviticus 8' not in h]
assert not hits, hits
open(T + 'newobj_tail100.js', 'w').write(s if s.endswith('\n') else s + '\n')
print('newobj_tail100.js', len(s))
