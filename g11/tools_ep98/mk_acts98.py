#!/usr/bin/env python3
# Builds acts98.js (the people and the animals of Leviticus 8) from the helpers of the Ep97 acts plus the new acts.
# Leviticus 8: the LORD tells Moses to gather the community at the tent of meeting and to bring Aaron and his sons, their garments, the oil, a bull, two rams and the basket of bread (8:1-3); Moses washes Aaron and his sons (8:6), dresses Aaron (8:7-9),
# anoints the tabernacle and all in it and pours oil on Aaron's head (8:10-12), clothes his sons (8:13), the offerings are made and Moses touches Aaron's right ear, right thumb and right big toe with blood from the ram of ordination (8:14-24),
# sprinkles Aaron, his sons and their garments with oil and blood (8:30), and they stay seven days at the entrance of the tent of meeting (8:31-36).
# (Cinematic interpretation: the stage, the row, the cloth with the garments, the jars, the places and the walking are not in the verses; no animal is killed and no blood is poured in the picture, the marks and the drops are small and restrained.)
import json, math, sys
sys.path.insert(0, '/home/claude/g11/tools_ep98')
import data98 as DD
from data98 import *
TD = '/home/claude/g11/tools_ep98/'
A97 = open('/home/claude/g11/tools_ep97/acts97.js').read().split('\n')
i0 = [n for n, x in enumerate(A97) if x.startswith('  const toP = ')][0]
i1 = [n for n, x in enumerate(A97) if x.startswith('  const anPos = ')][0]
helpers = A97[i0:i1 + 1]
head = ["  // ================================ the acts (Leviticus 8): the people of the camp. Moses at the door of the tent, who washes, dresses and anoints Aaron and consecrates his sons (8:1-36); Aaron the priest and his three sons, in one row before the altar; the community that is gathered at the tent of meeting (8:3);",
        "  // the bull and the two rams (8:2). (Cinematic interpretation: who stands where, the cloth with the garments, the jars, the walking and the gestures are not in the verses; no animal is killed and no blood is poured in the picture, the marks on the ear, the thumb and the toe and the drops are small and restrained.)"]

bad = []
def P(p): return '[%s, %s]' % (p[0], p[1])
def winjs(name, wins):
    for q, (a, b, pts) in enumerate(wins):
        assert a < b, (name, q, a, b)
        if q: assert abs(wins[q - 1][1] - a) < 1e-9, (name, q, wins[q - 1][1], a)
        if len(pts) > 1:
            d = sum(math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]) for k in range(1, len(pts)))
            sp = d / (b - a - .002)
            if sp > 1.5 or sp < .15: bad.append('%s window %d (%.2f-%.2f) speed %.2f' % (name, q, a, b, sp))
    return '[' + ', '.join('[%s, %s, [%s]]' % (a, b, ', '.join(P(p) for p in pts)) for a, b, pts in wins) + ']'
def showjs(iv): return ' || '.join('(t >= %s && t < %s)' % (a, b) for a, b in iv)
def actjs(var, name, wins, iv, ph, face, ex, sp=8):
    return ("  { const wins = %s; CHK('%s', wins);\n    actU(%s, pth(wins), { show: t => %s, sp: %d, ph: %s, face: (tt, p) => p.mv ? null : %s,\n      ex: tt => %s }); }\n" % (winjs(name, wins), name, var, showjs(iv), sp, ph, face, ex))
def to(q): return 'toP([p.x, p.z], %s)' % P(q)
def ON_(k, a, b, c, d, fn): return '%s(%s * ON(tt, %s, %s, %s, %s))' % (fn, k, a, b, c, d)

# the pieces of the dressing (word times)
TA = [T['tunic'], T['sash'], T['robe'], T['ephod'], T['breastpiece']]            # Aaron's tunic, sash, robe, ephod, breastpiece (8:7-8)
TTB, TPL = 20.7, 22.6                                                             # the turban (8:9) and the gold plate in front
TS = [T['tunics'], T['sashes'], T['headbands']]                                   # the sons' tunics, sashes, headbands (8:13)

# ---- the crowd: 14 figures, two rows to the south (the first 7 in the back row)
CR = ['VQ[0]', 'VQ[1]', 'VQ[2]', 'VQ[3]', 'VQ[4]', 'VQ[5]', 'WIV[2]', 'WIV[3]', 'KID[3]', 'KID[4]', 'HB[0]', 'HB[1]', 'HB[2]', 'HB[3]']
ROW = [(round(2.3 + .45 * k, 2), 12.0) for k in range(7)] + [(round(2.52 + .45 * k, 2), 12.45) for k in range(7)]
assert len(CR) == len(ROW) == 14

body = r"""  const aR = k => k > .001 ? { a0x: -1.25 * k, a0z: .3 * k } : {};                    // the right hand forward (the arm on the south side when he faces east)
  const aRU = k => k > .001 ? { a0x: -2.35 * k, a0z: .25 * k } : {};                  // the right hand raised
  const aR2 = k => k > .001 ? { a0x: -1.75 * k, a0z: .3 * k } : {};                   // the right hand forward and up (the jar of oil toward the tent)
  const aUpB = k => k > .001 ? { a0x: -2.4 * k, a1x: -2.4 * k, a0z: -.3 * k, a1z: .3 * k } : {};      // both hands raised
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const sit = k => k > .001 ? { s: -.36 * k, lx: .05 * k } : {};          // sits down (the figure shortens toward its feet)
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#e0d8c0' }, .5);       // Aaron: white linen, a grey beard (the same Aaron as in Episodes 89 and 90)
  const CR8 = [__CR__];
  // ---- the animals: the bull and the two rams (8:2) west of the cloth
  addAn(mkAn('ox', 9150), [[0, 2.3, 10.8, 'L']], { sc: .55, show: t => t >= 7.5 && t < 37.5, hd: 1.45 });
  addAn(mkAn('sh', 9171), [[0, 1.75, 11.15, 'L'], [37.5, 1.75, 11.15, 'L'], [39.4, 3.0, 10.7, 'L'], [100, 3.0, 10.7, 'L']], { sc: .46, show: t => t >= 8.9 && t < 42.0, hd: null });
  addAn(mkAn('sh', 9172), [[0, 1.4, 10.85, 'L']], { sc: .46, show: t => t >= 8.9 && t < 37.5, hd: 1.7 });
  // the dress of the priests (8:7-9, 8:13)
  const qDressAll = [...qDress(AAR, 'aaron', 0, [__TA__, __TB__, __TP__]), ...SN.flatMap((f, k) => qDress(f, 'son', k, [__TS__]))];
  // the marks of the ordination offering (8:23-24): the right ear, the right thumb, the right big toe (small and restrained); the foot that shows below the robe
  const z8Ft = qmk(9890, b => b.add(G.ico0, '#8c5a38', [0, 0, 0], [.05, .026, .095], [0, 0, 0], .02), false); z8Ft.position.set(-.085, .02, .335); z8Ft.visible = false; AAR.group.add(z8Ft);
  const z8Er = mkMark(AAR.group, -.098, 1.0, .02, .02), z8Th = mkMark(AAR.arms[0], 0, -.455, .032, .022), z8To = mkMark(z8Ft, 0, .022, .075, .026);
"""
body = body.replace('__CR__', ', '.join(CR)).replace('__TA__', ', '.join(str(x) for x in TA)).replace('__TB__', str(TTB)).replace('__TP__', str(TPL)).replace('__TS__', ', '.join(str(x) for x in TS))

acts = []
# ---- Moses: at the door of the tent (1.25-4.7), walks to the row (4.7-6.5), in the row beside Aaron (6.5-54.3), back to the door (54.3-55.6), at the door (-)
MOw = [(0, 4.7, [MD]), (4.7, 6.5, [MD, MS]), (6.5, 54.3, [MS]), (54.3, 55.6, [MS, MD]), (55.6, 100, [MD])]
face_mo = ("tt < 4.7 ? toP([p.x, p.z], [3.9, 13.0]) : tt < 12.7 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 13.6 ? toP([p.x, p.z], [2.8, 9.95]) : tt < 33.2 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 37.5 ? toP([p.x, p.z], [2.0, 9.95])"
           " : tt < 49.0 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 50.4 ? toP([p.x, p.z], [2.0, 9.95]) : tt < 52.6 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 55.6 ? toP([p.x, p.z], [3.3, 13.0]) : toP([p.x, p.z], [2.9, 9.7])")
ex = ["aO(.5 * ON(tt, 2.9, 3.3, 4.2, 4.6))", ON_(.85, 11.4, 11.7, 13.3, 13.6, 'aR')]
for tp in TA: ex.append('aR(.55 * ON(tt, %s, %s, %s, %s))' % (round(tp - .4, 2), round(tp - .15, 2), round(tp + .3, 2), round(tp + .6, 2)))
ex += [ON_(.9, 20.2, 20.5, 21.8, 22.1, 'aRU'), ON_(.6, 22.3, 22.55, 23.0, 23.3, 'aR'), ON_(.95, 24.9, 25.3, 27.9, 28.3, 'aR2'), ON_(.9, 28.3, 28.7, 31.0, 31.5, 'aRU')]
for tp in TS: ex.append('aR(.55 * ON(tt, %s, %s, %s, %s))' % (round(tp - .4, 2), round(tp - .15, 2), round(tp + .3, 2), round(tp + .6, 2)))
ex += [ON_(.8, 37.9, 38.3, 39.0, 39.4, 'aUpB'), ON_(.6, 40.2, 40.5, 41.6, 41.9, 'aR'), ON_(.65, 42.2, 42.5, 43.7, 44.0, 'aRU'), ON_(.8, 44.4, 44.6, 45.1, 45.3, 'aR'),
       ON_(.35, 45.5, 45.8, 46.8, 47.1, 'lean'), ON_(.5, 45.5, 45.8, 46.8, 47.1, 'aR'), ON_(.75, 47.5, 47.7, 52.3, 52.6, 'aR'),
       "{ a0x: .14 * Math.sin(tt * 9) * ON(tt, 47.6, 47.8, 52.2, 52.5) }", ON_(.3, 52.8, 53.2, 54.0, 54.3, 'aF'), ON_(.3, 59.8, 60.2, 61.8, 62.4, 'aF')]
acts.append(actjs('MO', 'mo', MOw, [(1.25, 62.95)], '9.2', face_mo, 'q9ex(tt, 9, %s)' % ', '.join(ex)))

# ---- Aaron: comes from the east (4.7-6.9), in the row (6.9-54.3), to his seat at the entrance (54.3-55.6), seated (55.6-)
EA, ESN = ES[0], ES[1:]
AAw = [(0, 4.7, [AARR]), (4.7, 6.9, [AARR, (4.0, 10.85), (3.72, 10.45), AS]), (6.9, 54.3, [AS]), (54.3, 55.6, [AS, EA]), (55.6, 100, [EA])]
face_aa = "tt < 13.6 ? toP([p.x, p.z], [3.3, 9.95]) : tt < 54.3 ? toP([p.x, p.z], [3.7, 13.0]) : toP([p.x, p.z], [3.4, 13.0])"
ex = [ON_(.9, 11.5, 11.8, 13.2, 13.5, 'aF'), ON_(.3, 29.3, 29.6, 31.0, 31.6, 'lean'), ON_(.5, 29.3, 29.6, 31.0, 31.6, 'aF'), ON_(.9, 44.2, 44.45, 45.2, 45.45, 'aR'), ON_(.3, 52.8, 53.2, 54.0, 54.3, 'aF'),
      'sit(ON(tt, 55.3, 55.7, 58.0, 58.5))', ON_(.3, 59.8, 60.2, 61.8, 62.4, 'aF')]
acts.append(actjs('AAR', 'aar', AAw, [(4.7, 62.95)], '11.4', face_aa, 'q9ex(tt, 11, %s)' % ', '.join(ex)))
# ---- the three sons: come from the west (4.7-6.9), in the row (6.9-54.3), to their seats (54.3-55.6)
for k in range(3):
    wins = [(0, 4.7, [SARR[k]]), (4.7, 6.9, [SARR[k], SR[k]]), (6.9, 54.3, [SR[k]]), (54.3, 55.6, [SR[k], ESN[k]]), (55.6, 100, [ESN[k]])]
    face = "toP([p.x, p.z], [%s, 13.0])" % (SR[k][0] + .3)
    ex = [ON_(.9, 12.7, 12.95, 13.35, 13.55, 'aF') if k == 0 else ON_(.25, 12.7, 13.0, 13.4, 13.6, 'aF'), ON_(.25, 36.6, 37.0, 37.3, 37.5, 'aO'), ON_(.3, 52.8, 53.2, 54.0, 54.3, 'aF'),
          'sit(ON(tt, %s, %s, 58.0, 58.5))' % (round(55.3 + .1 * k, 2), round(55.7 + .1 * k, 2)), ON_(.3, 59.8, 60.2, 61.8, 62.4, 'aF')]
    acts.append(actjs('SN[%d]' % k, 'sn%d' % k, wins, [(4.7, 62.95)], '%s' % (33.0 + k * 1.7), face, 'q9ex(tt, %d, %s)' % (33 + k, ', '.join(ex))))

# ---- the community (8:3): the first seven stand in the back row, the others in the front row; they come in from the sides while "gather" is said (2.5-4.4) and leave at the entrance shots (54.55)
for k, (f, R) in enumerate(zip(CR, ROW)):
    S0 = (round(R[0] - 1.6, 2), R[1]) if k % 2 == 0 else (round(R[0] + 1.6, 2), R[1])
    wins = [(0, 2.5, [S0]), (2.5, 4.4 + .03 * k, [S0, R]), (4.4 + .03 * k, 100, [R])]
    acts.append(actjs(f, 'cr%d' % k, wins, [(2.45, 54.55)], '%s' % (41.0 + k * .9), "toP([p.x, p.z], [3.3, 10.0])",
                      'q9ex(tt, %d, %s)' % (40 + k, ON_(.25, 52.9, 53.3, 54.0, 54.4, 'aF'))))

# ---- what is added to the figures: the cloth with the garments, the jars, the threads, the glows, the basket, the marks, the drops, the seven lights, the moon
post = r"""  const hpos = (m, f, i, dy = 0, dx = 0) => { const h = handW(f, i); m.position.set(h.x + dx, h.y + dy, h.z); m.quaternion.identity(); m.visible = true; };
  const GC8 = [3.1, 10.65], VT8 = [__VT__];      // the cloth; the times the pieces leave the cloth
  const OILW = [[25.6, 4.0, 9.2], [26.0, 4.0, 8.55], [26.5, 3.64, 8.95], [27.0, 4.36, 8.95], [27.6, 4.0, 8.0]];     // the glow of the oil runs through the dwelling (8:10)
  const post98 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qBw.visible = false; qDr8.forEach(d => { d.visible = false; }); qWS.visible = false; qOS.visible = false;
    const cy = gAt(GC8[0], GC8[1]) + .006;
    // the dress of the priests
    qDressAll.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.gr.visible = u > .01; o.gr.scale.setScalar(qn(u * qPop(t, o.t + .05, .3))); });
    // the cloth with the garments (0-37.4); every piece leaves the cloth when it is put on
    { const on = t < 37.4; qClo.visible = on; if (on) qClo.position.set(GC8[0], cy, GC8[1]);
      qGBi.forEach(([m, x, z], k) => { const u = 1 - smooth(VT8[k], VT8[k] + .25, t), vis = on && u > .01; m.visible = vis; if (vis) { m.position.set(GC8[0] + x, cy + .004, GC8[1] + z); m.scale.setScalar(qn(u)); } });
      const hk = ON(t, -.1, .0, 1.0, 1.4); qSet(qGBg, .55 * hk * (.9 + .1 * Math.sin(t * 13))); qGBg.position.set(GC8[0] + .08, cy + .05, GC8[1] + .04);
      qTr.visible = t >= 9.8 && t < 37.4; if (qTr.visible) { qTr.position.set(GC8[0] - .28, cy, GC8[1] + .1); qTr.scale.setScalar(qn(smooth(9.8, 10.05, t) * qPop(t, 9.8, .3))); } }
    // the jar of water (8:6): on the cloth (6.4-11.4), in the hand of Moses (11.4-13.6), and the thread of water over the hands of Aaron (11.8-12.7) and of the first son (12.7-13.4)
    { const cl = t >= 6.4 && t < 11.4, hd = MO.group.visible && t >= 11.4 && t < 13.6; qWJ.visible = cl || hd; qWJ.rotation.set(0, 0, 0);
      if (cl) { qWJ.position.set(GC8[0] + .38, cy, GC8[1] - .12); qWJ.scale.setScalar(qn(smooth(6.4, 6.65, t) * qPop(t, 6.4, .3))); }
      else if (hd) { hpos(qWJ, MO, 0, .0); qWJ.scale.setScalar(1); const east = t < 12.7; qWJ.rotation.z = (east ? -1 : 1) * .8 * ON(t, 11.6, 11.9, 13.2, 13.5);
        const tg = midH(east ? AAR : SN[0]), sp = new THREE.Vector3(qWJ.position.x + (east ? .035 : -.035), qWJ.position.y + .045, qWJ.position.z); ropeTo(qWS, sp, tg, t >= 11.9 && t < 13.4 && Math.abs(qWJ.rotation.z) > .3); } }
    // the jar of oil (8:10-12): on the cloth (6.6-24.9, 31.6-37.4), in the hand of Moses (24.9-31.6), the thread of oil on the head of Aaron (29.35-31.0)
    { const cl = (t >= 6.6 && t < 24.9) || (t >= 31.6 && t < 37.4), hd = MO.group.visible && t >= 24.9 && t < 31.6; qOil.visible = cl || hd; qOil.rotation.set(0, 0, 0);
      if (cl) { qOil.position.set(GC8[0] + .3, cy, GC8[1] + .1); qOil.scale.setScalar(t < 6.9 ? qn(smooth(6.6, 6.85, t) * qPop(t, 6.6, .3)) : 1); }
      else if (hd) { hpos(qOil, MO, 0, .0); qOil.scale.setScalar(1); qOil.rotation.z = -.9 * ON(t, 29.0, 29.3, 30.9, 31.3);
        const lx = .3 * ON(t, 29.3, 29.6, 31.0, 31.6), gp = AAR.group.position, hd2 = new THREE.Vector3(gp.x, gp.y + 1.13 * AAR.sc * Math.cos(lx), gp.z + 1.13 * AAR.sc * Math.sin(lx)),
          sp = new THREE.Vector3(qOil.position.x + .028, qOil.position.y + .035, qOil.position.z); ropeTo(qOS, sp, hd2, t >= 29.4 && t < 31.0); } }
    // the glow of the oil: through the dwelling (25.6-27.9), over the heads (Aaron 30.3-32.6; all five 52.6-54.6)
    { const k = ON(t, 25.5, 25.8, 27.5, 27.9); let q0 = OILW[0], q1 = OILW[0], u = 0;
      for (let i = 0; i < OILW.length - 1; i++) if (t >= OILW[i][0]) { q0 = OILW[i]; q1 = OILW[i + 1]; u = clamp((t - q0[0]) / (q1[0] - q0[0])); }
      const px = lerp(q0[1], q1[1], u), pz = lerp(q0[2], q1[2], u), py = qB + .22, fl = .9 + .1 * Math.sin(t * 13);
      qOilGl.position.set(px, py, pz); qSet(qOilGl, .85 * k * fl);
      const v = ON(t, 25.75, 26.05, 27.7, 28.1); let r0 = OILW[0], r1 = OILW[0], w = 0; for (let i = 0; i < OILW.length - 1; i++) if (t - .3 >= OILW[i][0]) { r0 = OILW[i]; r1 = OILW[i + 1]; w = clamp((t - .3 - r0[0]) / (r1[0] - r0[0])); }
      qOilGl2.position.set(lerp(r0[1], r1[1], w), py, lerp(r0[2], r1[2], w)); qSet(qOilGl2, .7 * v * fl);
      [AAR, ...SN].forEach((f, i) => { const a = i === 0 ? Math.max(ON(t, 30.3, 30.7, 31.5, 32.8), ON(t, 52.6, 53.0, 54.2, 54.7)) : ON(t, 52.8 + .12 * i, 53.2 + .12 * i, 54.2, 54.7);
        qHd[i].position.set(f.group.position.x, f.group.position.y + f.sc * 1.2, f.group.position.z); qSet(qHd[i], f.group.visible ? .8 * a : 0); }); }
    // the bowl with the blood of the ram of ordination in the hand of Moses (8:23): 40.3-52.7; the drops of the sprinkling (8:30): ten, oil and blood, from his hand to Aaron, his sons and their garments (47.7-52.3)
    { const on = MO.group.visible && t >= 40.3 && t < 52.7; qBw.visible = on; if (on) { hpos(qBw, MO, 0, .0); qBw.scale.setScalar(t < 40.55 ? qn(smooth(40.3, 40.55, t)) : 1); }
      const TG = [AAR, SN[0], SN[1], SN[2], AAR, AAR, SN[2], SN[1], SN[0], AAR];
      qDr8.forEach((d, k) => { const t0 = 47.75 + .42 * k, u = (t - t0) / .5; if (u < 0 || u > 1 || !MO.group.visible) return; const h = handW(MO, 0), f = TG[k], q = f.group.position;
        d.visible = true; d.position.set(lerp(h.x, q.x, u), lerp(h.y + .03, q.y + f.sc * (k < 5 ? .55 : .35), u) + .08 * Math.sin(Math.PI * u), lerp(h.z, q.z + .05, u)); d.scale.setScalar(.014); }); }
    // the marks: the right ear (43.9-), the right thumb (44.9-), the foot and the right big toe (45.3-47.4)
    z8Er.visible = AAR.group.visible && t >= 43.9; z8Th.visible = AAR.group.visible && t >= 44.9;
    { const on = AAR.group.visible && t >= 45.3 && t < 47.4; z8Ft.visible = on; z8To.visible = on && t >= 46.1; if (on) z8Ft.scale.setScalar(qn(smooth(45.3, 45.55, t))); }
    // the seven lights of the seven days (8:33-35): lit one after the other (56.85-58.05), they fade with the first light (58.4-58.9)
    qDays.forEach((o, k) => { const on0 = t >= 56.4 && t < 59.0, lit = smooth(56.85 + .2 * k, 57.0 + .2 * k, t) * (1 - smooth(58.4, 58.9, t)), x = 2.1 + .3 * k, z = 9.88, y = gAt(x, z);
      o.m.visible = on0; if (on0) o.m.position.set(x, y, z);
      const fl = .9 + .1 * Math.sin(t * 11 + k * 2); o.fl.visible = lit > .02; o.fl.position.set(x, y + .05, z); o.fl.scale.set(.011, .02 * fl * lit, .011);
      o.gl.position.set(x, y + .06, z); qSet(o.gl, .6 * lit * fl); });
    // the moon over the night of the seven days (56.5-58.5)
    { const mk = ON(t, 56.4, 56.8, 58.2, 58.6), cam = CAMREF, cp = cam && cam.position, on = !!cp && mk > .01 && SID in MOOND; moonM.visible = moonG.visible = on; crescM.visible = crescG.visible = false;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[SID], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
  };
"""
VT = [TA[0], TA[1], TA[2], TA[3], TA[4], 20.5, TS[0], round(TS[0] + .26, 2), TS[1], round(TS[1] + .26, 2), TS[2], round(TS[2] + .26, 2)]
post = post.replace('__VT__', ', '.join(str(x) for x in VT))
out = '\n'.join(head + helpers) + '\n' + body + ''.join(acts) + post
assert 'post97' not in out and 'z7' not in out and 'Z7' not in out, [l[:80] for l in out.split('\n') if 'z7' in l or 'Z7' in l]
open(TD + 'acts98.js', 'w').write(out)
print('acts98.js', len(out), 'figures', len(acts))
if bad: print('SPEED WARNINGS:\n  ' + '\n  '.join(bad))
