#!/usr/bin/env python3
# Builds acts100.js (the people of Leviticus 10) from the helpers of the earlier acts plus the new acts.
# Leviticus 10: Nadab and Abihu, the sons of Aaron, each take a censer, put fire and incense on it and offer unholy fire before the LORD, which he had not commanded (10:1); fire comes out from the LORD and consumes them and they die before the LORD (10:2);
# Moses tells Aaron: this is what the LORD meant, among those who are near me I will be shown holy (10:3); Aaron is silent (10:3); the cousins of Aaron carry them out of the camp in their tunics (10:4-5); Aaron and his remaining sons are not to show mourning, but the whole house of Israel may mourn (10:6);
# the LORD speaks to Aaron: no wine or strong drink when you enter the tent of meeting, to tell the holy from the common and the clean from the unclean, and to teach the Israelites the laws given through Moses (10:8-11); Moses questions how a sin offering was handled, Aaron answers and Moses accepts it (10:16-20).
# (Cinematic interpretation: who stands where, the walking and the gestures are not in the verses; no body, no wound and no face of the LORD is shown: the two fall in the light and are then covered with cloth.)
import json, math, sys
sys.path.insert(0, '/home/claude/g11/tools_ep100')
import data100 as DD
from data100 import *
TD = '/home/claude/g11/tools_ep100/'
A99 = open('/home/claude/g11/tools_ep99/acts99.js').read().split('\n')
i0 = [n for n, x in enumerate(A99) if x.startswith('  const toP = ')][0]
i1 = [n for n, x in enumerate(A99) if x.startswith('  const anPos = ')][0]
helpers = A99[i0:i1 + 1]
head = ["  // ================================ the acts (Leviticus 10): the people of the camp. Aaron the priest in his garments, his sons Nadab and Abihu with their censers and Eleazar beside him; Moses; the two cousins who carry the bodies out of the camp; the community of Israel (10:6); the listeners who are taught (10:11);",
        "  // (Cinematic interpretation: who stands where, the walking and the gestures are not in the verses; no body, no wound and no face of the LORD is shown.)"]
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
def actjs(var, name, wins, iv, ph, face, ex, sp=8, yf=None):
    return ("  { const wins = %s; CHK('%s', wins);\n    actU(%s, pth(wins), { show: t => %s, sp: %d, ph: %s, face: (tt, p) => p.mv ? null : %s,%s\n      ex: tt => %s }); }\n" % (winjs(name, wins), name, var, showjs(iv), sp, ph, face, (' y: tt => %s,' % yf) if yf else '', ex))
def to(q): return 'toP([p.x, p.z], %s)' % P(q)
def ON_(k, a, b, c, d, fn): return '%s(%s * ON(tt, %s, %s, %s, %s))' % (fn, k, a, b, c, d)
def FACE(segs):
    """segs: [(until, (x, z)), ..., (None, (x, z))] -> a JS chain of heading expressions"""
    out = ''
    for u, q in segs:
        out += (to(q) if u is None else 'tt < %s ? %s : ' % (u, to(q)))
    return out

# ---- the community: 14 figures in two rows to the south (z 12.4, 12.9); they come in from the sides at 30.0-32.2 and stand with bowed heads; they step forward to listen at 47.4-48.9 (10:11); they are gone at 54.0
ROWA = ['VQ[0]', 'VQ[1]', 'VQ[2]', 'VQ[3]', 'VQ[4]', 'VQ[5]', 'VQ[6]']
ROWB = ['HB[7]', 'HB[8]', 'HB[9]', 'HB[10]', 'WIV[0]', 'HB[11]', 'HB[12]']
CRW = ROWA + ROWB
ROW = [(round(2.3 + .5 * k, 2), ROWZ[0]) for k in range(7)] + [(round(2.55 + .5 * k, 2), ROWZ[1]) for k in range(7)]
LIS = [(round(2.3 + .5 * k, 2), 11.95 + .06 * (k % 2)) for k in range(7)] + [(round(2.55 + .5 * k, 2), 12.4 + .06 * (k % 2)) for k in range(7)]
assert len(CRW) == len(ROW) == len(LIS) == 14

body = r"""  const aR = k => k > .001 ? { a0x: -1.25 * k, a0z: .3 * k } : {};                    // the right hand forward
  const aRU = k => k > .001 ? { a0x: -2.35 * k, a0z: .25 * k } : {};                  // the right hand raised
  const aR2 = k => k > .001 ? { a0x: -1.75 * k, a0z: .3 * k } : {};                   // the right hand forward and up (toward the tent)
  const aUpB = k => k > .001 ? { a0x: -2.4 * k, a1x: -2.4 * k, a0z: -.3 * k, a1z: .3 * k } : {};      // both hands raised
  const aBl = k => k > .001 ? { a0x: -2.0 * k, a1x: -2.0 * k, a0z: -.55 * k, a1z: .55 * k } : {};      // both hands raised and open
  const aCar = k => k > .001 ? { a0x: -1.15 * k, a1x: -1.15 * k, a0z: .12 * k, a1z: -.12 * k } : {};   // both arms forward and low (carrying)
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const lbk = k => k > .001 ? { lx: -.14 * k } : {};                     // the head and the body tilt back (looking up)
  const fall = k => k > .001 ? { lx: 1.5 * k, s: -.5 * k, a0x: -2.9 * k, a1x: -2.9 * k, a0z: -.15 * k, a1z: .15 * k } : {};   // falls on the face: the body pitches forward and shortens toward the feet
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#e0d8c0' }, .5);       // Aaron: white linen, a grey beard (the same Aaron as in Episodes 89-99)
  const CRW = [__CRW__], BRF = [HB[4], HB[5]];
  // the garments of Aaron and his sons (put on in Leviticus 8), worn from the first picture
  const qDressAll = [...qDress(AAR, 'aaron', 0, [-9, -9, -9, -9, -9, -9, -9]), ...SN.flatMap((f, k) => qDress(f, 'son', k, [-9, -9, -9]))];
"""
body = body.replace('__CRW__', ', '.join(CRW))

acts = []
# ---- Moses: comes from the west (13.0-16.1), stands west of Aaron (16.1-47.0), goes to the door of the tent when the LORD gives the laws (47.0-49.4), stands there (-53.9), comes back (53.9-55.3) and stands west of Aaron to the end
MOw = [(13.0, 16.1, [(0.9, 11.05), MP]), (16.1, 47.0, [MP]), (47.0, 49.4, [MP, (3.35, 10.3), (3.5, 9.85), MD]), (49.4, 53.9, [MD]), (53.9, 55.3, [MD, (3.5, 9.9), (3.35, 10.3), MP]), (55.3, 100, [MP])]
face_mo = FACE([(16.1, AP), (47.0, AP), (52.2, (4.0, 8.9)), (53.9, (3.3, 12.6)), (55.3, AP), (None, AP)])
ex = [ON_(.7, 16.3, 16.55, 17.3, 17.7, 'aR'), ON_(.35, 18.1, 18.4, 19.4, 19.9, 'aUpB'), ON_(.5, 20.3, 20.6, 21.8, 22.1, 'aO'), ON_(.45, 22.3, 22.6, 23.4, 23.8, 'aUpB'), ON_(.3, 24.0, 24.5, 36.2, 36.8, 'aF'), ON_(.3, 52.4, 52.7, 53.5, 53.9, 'aO'),
      ON_(.8, 55.0, 55.3, 55.8, 56.1, 'aR'), ON_(.4, 56.2, 56.5, 58.0, 58.3, 'aO'), ON_(.1, 60.45, 60.62, 60.7, 60.85, 'lean'), ON_(.1, 61.2, 61.35, 61.45, 61.6, 'lean'), ON_(.75, 61.0, 61.5, 200, 201, 'aR')]
acts.append(actjs('MO', 'mo', MOw, [(13.0, 62.95)], '9.2', face_mo, 'q9ex(tt, 9, %s)' % ', '.join(ex)))

# ---- Aaron: south of the altar (0-34.6), west of the altar when the LORD speaks (36.6-42.2), at the door of the tent (43.9-44.6), at the basin (45.3-47.3), back to his place (49.0-)
AAw = [(0, 34.6, [AP]), (34.6, 36.6, [AP, AS2]), (36.6, 42.2, [AS2]), (42.2, 43.9, [AS2, DS]), (43.9, 44.6, [DS]), (44.6, 45.3, [DS, BS2]), (45.3, 47.3, [BS2]), (47.3, 49.0, [BS2, AP]), (49.0, 100, [AP])]
face_aa = FACE([(3.5, NS0), (6.4, (3.3, 10.4)), (13.4, ND), (28.9, MP), (31.3, (3.55, 9.6)), (34.6, (3.4, 12.8)), (36.6, (4.0, 8.9)), (38.6, (4.0, 8.9)), (42.2, (3.4, 12.8)), (44.6, (4.0, 8.8)), (47.3, (4.0, 9.62)), (49.0, (4.0, 9.62)), (54.0, (3.4, 12.8)), (55.3, MP), (None, MP)])
ex = [ON_(.3, 0.3, 0.7, 6.4, 6.9, 'aF'), ON_(.55, 10.7, 11.1, 13.0, 13.6, 'aUpB'), ON_(.3, 10.7, 11.1, 13.0, 13.6, 'lbk'), ON_(.5, 13.8, 14.2, 16.0, 16.5, 'aF'), ON_(.3, 16.6, 17.0, 23.6, 24.0, 'aF'),
      ON_(.5, 24.0, 24.5, 28.4, 29.0, 'aF'), ON_(.1, 24.0, 24.8, 28.0, 28.8, 'lean'), ON_(.4, 29.1, 29.5, 34.2, 34.8, 'aF'), ON_(.8, 36.6, 37.1, 38.4, 38.9, 'lbk'), ON_(.6, 36.7, 37.1, 38.4, 38.9, 'aO'),
      ON_(.3, 38.9, 39.3, 42.0, 42.4, 'aF'), ON_(.3, 42.3, 42.6, 44.5, 44.8, 'aF'), ON_(.6, 45.5, 45.9, 47.0, 47.4, 'aR2'), ON_(.55, 49.2, 49.5, 49.9, 50.2, 'aR'), ON_(.4, 50.3, 50.6, 52.0, 52.4, 'aO'), ON_(.3, 52.4, 52.8, 57.8, 58.3, 'aF'),
      ON_(.5, 58.4, 58.7, 59.4, 59.8, 'aO'), ON_(.3, 59.9, 60.3, 62.9, 63.0, 'aF')]
acts.append(actjs('AAR', 'aar', AAw, [(0, 62.95)], '11.4', face_aa, 'q9ex(tt, 11, %s)' % ', '.join(ex)))

# ---- Eleazar, the third son: beside Aaron all through
wins = [(0, 100, [EZ])]
face = FACE([(6.4, NS0), (13.4, ND), (28.9, AP), (36.0, (3.4, 12.8)), (None, AP)])
ex = [ON_(.3, .3, .8, 100, 101, 'aF'), ON_(.12, 24.0, 24.8, 28.0, 28.8, 'lean'), ON_(.12, 31.3, 32.0, 36.2, 36.9, 'lean')]
acts.append(actjs('SN[2]', 'sn2', wins, [(0, 62.95)], '35.4', face, 'q9ex(tt, 35, %s)' % ', '.join(ex)))

# ---- Nadab and Abihu: stand west of Aaron (0-6.4), walk to the door of the tent with their censers (6.4-8.2), stand before it (-10.6); the fire comes out of the tent (10.6-12.3); they fall (12.75-13.35); gone at 14.45 (cloth lies over them)
for k, (S0, DP, mid) in enumerate([(NS0, ND, [(3.2, 10.3), (3.45, 9.85)]), (AB0, AD, [(2.8, 10.3), (3.05, 9.9)])]):
    wins = [(0, 6.4, [S0]), (6.4, 8.2, [S0] + mid + [DP]), (8.2, 100, [DP])]
    face = FACE([(6.4, (4.0, 10.15) if k == 0 else NS0), (None, (4.0, 8.8))])
    F0 = 12.75 + .06 * k
    ex = [ON_(.55, 3.3, 3.6, 7.6, 8.0, 'aR'), ON_(.8, 7.9, 8.4, 12.6, 12.9, 'aR2'), ON_(.15, 6.7, 7.2, 8.0, 8.4, 'lbk'), ON_(.5, 11.0, 11.3, 12.6, 12.9, 'lbk'), 'fall(ON(tt, %s, %s, 200, 201))' % (F0, round(F0 + .6, 2))]
    acts.append(actjs('SN[%d]' % k, 'sn%d' % k, wins, [(0, 14.45)], '%s' % (31.0 + k * 1.7), face, 'q9ex(tt, %d, %s)' % (31 + k, ', '.join(ex)), yf='.02 * smooth(%s, %s, tt)' % (F0, round(F0 + .6, 2))))

# ---- the two cousins of Aaron (10:4): come from the west (24.5-28.9), bend over the bodies (28.9-29.55), carry them west out of the camp (29.55-33.4)
BW0 = [(0, 24.5, [(-1.2, 10.3)]), (24.5, 28.9, [(-1.2, 10.3), (1.6, 10.2), (3.62, 9.8)]), (28.9, 29.55, [(3.62, 9.8)]), (29.55, 33.4, [(3.62, 9.8), (3.2, 10.5), (1.5, 10.9), (-0.8, 11.0)])]
BW1 = [(0, 24.5, [(-1.4, 10.0)]), (24.5, 28.9, [(-1.4, 10.0), (1.4, 9.95), (3.2, 9.85)]), (28.9, 29.55, [(3.2, 9.85)]), (29.55, 33.4, [(3.2, 9.85), (2.4, 10.3), (1.2, 10.5), (-1.0, 10.5)])]
for k, wins in enumerate((BW0, BW1)):
    face = "tt < 28.9 ? toP([p.x, p.z], [3.5, 9.6]) : toP([p.x, p.z], [3.5, 9.5])"
    ex = [ON_(.55, 28.7, 29.0, 29.3, 29.6, 'lean'), ON_(.9, 29.4, 29.8, 33.2, 33.5, 'aCar'), ON_(.3, 29.6, 30.0, 33.0, 33.5, 'lbk'), ON_(.3, 28.0, 28.4, 28.8, 29.0, 'aF')]
    acts.append(actjs(['HB[4]', 'HB[5]'][k], 'br%d' % k, wins, [(24.5, 33.5)], '%s' % (60.0 + k * 1.1), face, 'q9ex(tt, %d, %s)' % (60 + k, ', '.join(ex))))

# ---- the community (10:6): the 14 come in from the sides (30.0-32.2), stand with bowed heads; step forward to listen (47.4-48.9, 10:11); gone at 54.0
for k, (f, R) in enumerate(zip(CRW, ROW)):
    S0 = (round(R[0] - 2.6, 2), R[1]) if k % 2 == 0 else (round(R[0] + 2.6, 2), R[1])
    wins = [(30.0, 32.2 + .03 * k, [S0, R]), (32.2 + .03 * k, 47.4, [R]), (47.4, 48.9, [R, LIS[k]]), (48.9, 100, [LIS[k]])]
    face = "tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05])"
    ex = [ON_(.2, 32.3, 32.9, 36.4, 37.0, 'lean'), ON_(.5, 32.3, 32.9, 36.4, 37.0, 'aF'), ON_(.1, 37.0, 37.6, 47.0, 47.4, 'aF'), ON_(.3, 49.0, 49.5, 53.5, 54.0, 'aF')]
    acts.append(actjs(f, 'cr%d' % k, wins, [(30.0, 54.0)], '%s' % (41.0 + k * .9), face, 'q9ex(tt, %d, %s)' % (40 + k, ', '.join(ex))))

# ---- what is added to the figures: the garments, the ring tents of the south side hidden
post = r"""  const post100 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
  };
"""
out = '\n'.join(head + helpers) + '\n' + body + ''.join(acts) + post
assert 'post99' not in out and 'CR9' not in out and 'BR9' not in out and 'EL9' not in out
open(TD + 'acts100.js', 'w').write(out)
print('acts100.js', len(out), 'figures', len(acts))
if bad: print('SPEED WARNINGS:\n  ' + '\n  '.join(bad))
