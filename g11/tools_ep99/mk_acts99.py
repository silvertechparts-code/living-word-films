#!/usr/bin/env python3
# Builds acts99.js (the people and the animals of Leviticus 9) from the helpers of the earlier acts plus the new acts.
# Leviticus 9: on the eighth day Moses calls Aaron, his sons and the elders of Israel (9:1); he tells Aaron to take a bull calf for a sin offering and a ram for a burnt offering, both without blemish (9:2), and the Israelites to bring their offerings (9:3-4);
# the community stands before the LORD, Moses: do as the LORD commanded and his glory will appear to you (9:5-6); Aaron makes the offerings, first for himself, then for the people (9:7-21), raises his hands and blesses the people (9:22);
# Moses and Aaron go into the tent of meeting, come out and bless the people (9:23); the glory of the LORD appears to all the people, fire comes out from before the LORD and consumes the offering and the fat on the altar; the people shout for joy and fall on their faces (9:23-24).
# (Cinematic interpretation: the stage, the places, the animals, the walking and the gestures are not in the verses; no animal is killed and no blood is shown in the picture; Moses and Aaron bow at the end.)
import json, math, sys
sys.path.insert(0, '/home/claude/g11/tools_ep99')
import data99 as DD
from data99 import *
TD = '/home/claude/g11/tools_ep99/'
A98 = open('/home/claude/g11/tools_ep98/acts98.js').read().split('\n')
i0 = [n for n, x in enumerate(A98) if x.startswith('  const toP = ')][0]
i1 = [n for n, x in enumerate(A98) if x.startswith('  const anPos = ')][0]
helpers = A98[i0:i1 + 1]
head = ["  // ================================ the acts (Leviticus 9): the people of the camp. Moses at the door of the tent and then at the altar; Aaron the priest in his garments and his three sons; the four elders of Israel; the community in three rows before the altar (9:5);",
        "  // the three who bring the animals of the people (9:4); the calf and the ram of Aaron and the three animals of the people. (Cinematic interpretation: who stands where, the walking and the gestures are not in the verses; no animal is killed and no blood is shown in the picture.)"]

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

# ---- the crowd: 24 figures: three bring the animals (BR), 21 stand in three rows to the south (z 12.0, 12.5, 13.0) from "the community" (9:5)
ROWA = ['VQ[0]', 'VQ[1]', 'VQ[2]', 'VQ[3]', 'VQ[4]', 'VQ[5]', 'VQ[6]']
ROWB = ['HB[7]', 'HB[8]', 'HB[9]', 'HB[10]', 'WIV[0]', 'HB[11]', 'HB[12]']
ROWC = ['KID[0]', 'KID[1]', 'KID[2]', 'WIV[1]', 'WIV[2]', 'WIV[3]', 'VQ[7]']
CR = ROWA + ROWB + ROWC
ROW = [(round(2.3 + .5 * k, 2), ROWZ[0]) for k in range(7)] + [(round(2.55 + .5 * k, 2), ROWZ[1]) for k in range(7)] + [(round(2.3 + .5 * k, 2), ROWZ[2]) for k in range(7)]
BRF = ['HB[4]', 'HB[5]', 'HB[6]']
BW = [(1.05, 11.55), (.75, 11.95), (1.05, 12.35)]       # where the three wait with their animals (west of the rows)
BEND = [(1.8, 12.0), (1.8, 12.5), (1.8, 13.0)]          # the west end of the rows, where they stand after the offerings
assert len(CR) == len(ROW) == 21
EL = ['HB[0]', 'HB[1]', 'HB[2]', 'HB[3]']

body = r"""  const aR = k => k > .001 ? { a0x: -1.25 * k, a0z: .3 * k } : {};                    // the right hand forward
  const aRU = k => k > .001 ? { a0x: -2.35 * k, a0z: .25 * k } : {};                  // the right hand raised
  const aR2 = k => k > .001 ? { a0x: -1.75 * k, a0z: .3 * k } : {};                   // the right hand forward and up (toward the altar)
  const aUpB = k => k > .001 ? { a0x: -2.4 * k, a1x: -2.4 * k, a0z: -.3 * k, a1z: .3 * k } : {};      // both hands raised
  const aBl = k => k > .001 ? { a0x: -2.0 * k, a1x: -2.0 * k, a0z: -.55 * k, a1z: .55 * k } : {};      // both hands raised and open (the blessing)
  const aPro = k => k > .001 ? { a0x: -2.9 * k, a1x: -2.9 * k, a0z: -.15 * k, a1z: .15 * k } : {};     // both arms stretched forward (on the face)
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const lbk = k => k > .001 ? { lx: -.14 * k } : {};                     // the head and the body tilt back (looking up)
  const fall = k => k > .001 ? { lx: 1.5 * k, s: -.5 * k, ...aPro(k) } : {};   // falls on the face: the body pitches forward and shortens toward the feet
  const bwd = k => k > .001 ? { lx: .85 * k, s: -.22 * k, ...aF(.7 * k) } : {};   // bows low with the hands together
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#e0d8c0' }, .5);       // Aaron: white linen, a grey beard (the same Aaron as in Episodes 89-98)
  const CR9 = [__CR__], BR9 = [__BR__], EL9 = [__EL__];
  // ---- the animals: Aaron's bull calf and ram (9:2), west of the altar; the goat, the calf and the lamb of the people (9:3-4), brought by three Israelites to the south-west
  addAn(mkAn('ox', 9250), [[0, -.2, 10.0, 'L'], [6.9, -.2, 10.0, 'L'], [9.2, __CA0__, __CA1__, 'L'], [100, __CA0__, __CA1__, 'L']], { sc: .42, show: t => t >= 6.8 && t < 33.0, hd: null });
  addAn(mkAn('sh', 9251), [[0, -.2, 10.7, 'L'], [7.3, -.2, 10.7, 'L'], [9.6, __RA0__, __RA1__, 'L'], [100, __RA0__, __RA1__, 'L']], { sc: .44, show: t => t >= 7.2 && t < 33.0, hd: null });
  addAn(mkAn('go', 9252), [[0, 1.55, 11.55, 'L'], [16.2, 1.55, 11.55, 'L'], [18.4, __GP0__, __GP1__, 'L'], [100, __GP0__, __GP1__, 'L']], { sc: .42, show: t => t >= 15.9 && t < 34.0, hd: null });
  addAn(mkAn('ox', 9253), [[0, 1.3, 11.95, 'L'], [16.4, 1.3, 11.95, 'L'], [18.6, __CP0__, __CP1__, 'L'], [100, __CP0__, __CP1__, 'L']], { sc: .4, show: t => t >= 15.9 && t < 34.0, hd: null });
  addAn(mkAn('sh', 9254), [[0, 1.55, 12.3, 'L'], [16.6, 1.55, 12.3, 'L'], [18.8, __LP0__, __LP1__, 'L'], [100, __LP0__, __LP1__, 'L']], { sc: .36, show: t => t >= 15.9 && t < 34.0, hd: null });
  // the garments of Aaron and his sons (put on in Leviticus 8), worn from the first picture
  const qDressAll = [...qDress(AAR, 'aaron', 0, [-9, -9, -9, -9, -9, -9, -9]), ...SN.flatMap((f, k) => qDress(f, 'son', k, [-9, -9, -9]))];
"""
body = (body.replace('__CR__', ', '.join(CR)).replace('__BR__', ', '.join(BRF)).replace('__EL__', ', '.join(EL))
        .replace('__CA0__', str(CA[0])).replace('__CA1__', str(CA[1])).replace('__RA0__', str(RA[0])).replace('__RA1__', str(RA[1]))
        .replace('__GP0__', str(GP[0])).replace('__GP1__', str(GP[1])).replace('__CP0__', str(CP[0])).replace('__CP1__', str(CP[1])).replace('__LP0__', str(LP[0])).replace('__LP1__', str(LP[1])))

acts = []
# ---- Moses: at the door of the tent (0-3.4), calls Aaron (1.4-3.1), walks to the altar (3.4-4.9), west of Aaron (4.9-40.7), into the tent (40.7-42.0), inside (42.0-42.85), out to the blessing place (42.85-44.3), blesses (43.8-46.2), looks at the glory, bows (59.9-)
MOw = [(0, 3.4, [MD]), (3.4, 4.9, [MD, (3.5, 9.7), MS]), (4.9, 40.7, [MS]), (40.7, 42.0, [MS, (3.5, 9.55), (3.8, 9.3), MI]), (42.0, 42.85, [MI]), (42.85, 44.3, [MI, (3.8, 9.3), (3.45, 9.85), MB]), (44.3, 100, [MB])]
face_mo = FACE([(3.4, (3.9, 13.0)), (6.5, (4.0, 10.1)), (13.6, (3.62, 10.05)), (22.0, (3.5, 13.0)), (36.0, (3.6, 13.0)), (39.4, (3.62, 10.05)), (40.7, (3.9, 9.3)), (42.0, (3.9, 9.0)), (42.85, (3.9, 13.0)), (46.4, (3.9, 13.0)), (47.0, (4.0, 8.9)), (59.5, (4.0, 8.9)), (None, (4.0, 8.9))])
ex = [ON_(.9, 1.4, 1.7, 2.7, 3.1, 'aRU'), ON_(.7, 6.9, 7.2, 7.8, 8.1, 'aR'), ON_(.7, 8.3, 8.6, 9.5, 9.9, 'aR'), ON_(.6, 12.3, 12.6, 13.3, 13.6, 'aO'),
      ON_(.6, 15.2, 15.5, 17.3, 17.7, 'aO'), ON_(.5, 18.2, 18.6, 19.6, 20.1, 'aUpB'), ON_(.7, 23.8, 24.1, 25.9, 26.3, 'aO'), ON_(.8, 25.2, 25.5, 26.0, 26.3, 'aR'), ON_(.5, 26.8, 27.2, 28.0, 28.4, 'aUpB'),
      ON_(.8, 39.7, 40.0, 40.7, 41.0, 'aR'), ON_(.5, 42.1, 42.4, 42.8, 43.1, 'aF'), ON_(.95, 43.8, 44.3, 45.9, 46.5, 'aBl'), ON_(.9, 46.8, 47.5, 57.5, 58.0, 'lbk'), ON_(.3, 47.0, 47.6, 57.5, 58.0, 'aO'),
      ON_(1.0, 59.9, 60.7, 200, 201, 'bwd')]
acts.append(actjs('MO', 'mo', MOw, [(1.2, 62.95)], '9.2', face_mo, 'q9ex(tt, 9, %s)' % ', '.join(ex)))

# ---- Aaron: comes from the east (1.3-3.4), at the west side of the altar (3.4-40.9), into the tent after Moses (40.9-42.1), inside (42.1-42.85), out to the blessing place east of the altar (42.85-44.3)
AAw = [(0, 1.3, [AARR]), (1.3, 3.4, [AARR, AVIA[0], AVIA[1], AS]), (3.4, 40.9, [AS]), (40.9, 42.1, [AS, (3.62, 9.45), (4.1, 9.2), AI]), (42.1, 42.85, [AI]), (42.85, 44.3, [AI, (4.3, 9.4), (4.55, 9.9), AB]), (44.3, 100, [AB])]
face_aa = FACE([(3.4, (3.6, 10.1)), (13.6, (3.2, 9.9)), (21.3, (3.7, 13.0)), (30.0, (3.7, 13.0)), (36.2, (4.0, 10.15)), (39.4, (3.7, 13.0)), (40.9, (3.2, 9.9)), (42.1, (3.9, 9.3)), (42.85, (4.0, 13.0)), (46.4, (3.9, 13.0)), (47.0, (4.0, 13.0)), (59.5, (4.0, 8.9)), (None, (4.0, 8.9))])
PT = [31.75 + .22 * k for k in range(4)] + [33.3 + .25 * k for k in range(3)]          # when the parts are laid on the altar (the same times as in newobj_tail99.js)
ex = [ON_(.3, 21.3, 21.8, 23.6, 24.0, 'aF'), ON_(.12, 31.5, 31.9, 33.8, 34.3, 'lean')]
for tp in PT: ex.append('aR(.8 * ON(tt, %s, %s, %s, %s))' % (round(tp - .35, 2), round(tp - .1, 2), round(tp + .2, 2), round(tp + .45, 2)))
ex += [ON_(.95, 36.7, 37.3, 39.0, 39.6, 'aBl'), ON_(.5, 42.2, 42.5, 42.8, 43.1, 'aF'), ON_(.95, 43.9, 44.4, 45.9, 46.5, 'aBl'), ON_(.9, 46.8, 47.5, 57.5, 58.0, 'lbk'), ON_(.3, 47.0, 47.6, 57.5, 58.0, 'aO'), ON_(1.0, 59.95, 60.75, 200, 201, 'bwd')]
acts.append(actjs('AAR', 'aar', AAw, [(1.3, 62.95)], '11.4', face_aa, 'q9ex(tt, 11, %s)' % ', '.join(ex)))

# ---- the three sons: come from the west (3.0-4.8), stand south-west of Aaron (SR) to the end
for k in range(3):
    S0 = (round(SARR[k][0] + .6, 2), SARR[k][1] - .1)
    wins = [(0, 3.0 + .05 * k, [S0]), (3.0 + .05 * k, 4.8 + .1 * k, [S0, SR[k]]), (4.8 + .1 * k, 100, [SR[k]])]
    face = FACE([(46.4, (4.0, 10.2)), (None, (4.0, 8.9))])
    ex = [ON_(.3, 21.3, 21.8, 23.6, 24.0, 'aF'), ON_(.35, 31.6, 31.9, 33.8, 34.3, 'aF'), ON_(.35, 38.2, 38.6, 39.4, 39.9, 'aF'), ON_(.35, 44.0, 44.4, 45.6, 46.1, 'aF'), ON_(.8, 46.8, 47.5, 57.5, 58.0, 'lbk'),
          ON_(1.0, 59.95 + .1 * k, 60.75 + .1 * k, 200, 201, 'bwd')]
    acts.append(actjs('SN[%d]' % k, 'sn%d' % k, wins, [(3.0, 62.95)], '%s' % (33.0 + k * 1.7), face, 'q9ex(tt, %d, %s)' % (33 + k, ', '.join(ex))))

# ---- the four elders: come from the east (4.1-5.5) and stand south-east of the altar; they fall on their faces with the people
for k in range(4):
    wins = [(0, 4.1, [EARR[k]]), (4.1, 5.5 + .1 * k, [EARR[k], EP[k]]), (5.5 + .1 * k, 100, [EP[k]])]
    face = FACE([(46.4, (3.9, 10.2)), (None, (4.0, 8.9))])
    F0 = round(59.95 + .06 * k, 2)
    ex = [ON_(.3, 21.3, 21.8, 23.6, 24.0, 'aF'), ON_(.16, 38.2, 38.6, 39.4, 39.9, 'lean'), ON_(.16, 44.0, 44.4, 45.6, 46.1, 'lean'), ON_(.8, 46.8, 47.5, 57.5, 58.0, 'lbk'), ON_(.9, 58.4, 58.7, 59.8, 60.0, 'aBl'),
          'fall(ON(tt, %s, %s, 200, 201))' % (F0, round(F0 + .75, 2))]
    acts.append(actjs(EL[k], 'el%d' % k, wins, [(4.1, 62.95)], '%s' % (20.0 + k * 1.3), face, 'q9ex(tt, %d, %s)' % (20 + k, ', '.join(ex)),
                      yf='.02 * smooth(%s, %s, tt)' % (F0, round(F0 + .75, 2))))

# ---- the three who bring the animals of the people (9:4): wait west of the rows with their animals (4.4-16.2), lead them to the altar (16.2-18.6), stand beside them (-34.2), then go to the west end of the rows (34.2-36.0)
for k in range(3):
    S0 = (round(BW[k][0] - 1.9, 2), BW[k][1])
    wins = [(0, 4.4, [S0]), (4.4, 6.2, [S0, BW[k]]), (6.2, 16.2 + .2 * k, [BW[k]]), (16.2 + .2 * k, 18.6 + .2 * k, [BW[k], BP[k]]), (18.6 + .2 * k, 34.2, [BP[k]]), (34.2, 36.0, [BP[k], BEND[k]]), (36.0, 100, [BEND[k]])]
    face = "tt < 16.2 ? toP([p.x, p.z], [4.0, 10.6]) : tt < 34.2 ? toP([p.x, p.z], [%s, %s]) : toP([p.x, p.z], [3.9, 10.0])" % (BP[k][0], BP[k][1] - .6)
    F0 = round(59.95 + .06 * (k + 4), 2)
    ex = [ON_(.3, 21.3, 21.8, 23.6, 24.0, 'aF'), ON_(.5, 33.0, 33.4, 33.9, 34.2, 'aR'), ON_(.16, 38.2, 38.6, 39.4, 39.9, 'lean'), ON_(.16, 44.0, 44.4, 45.6, 46.1, 'lean'), ON_(.8, 46.8, 47.5, 57.5, 58.0, 'lbk'), ON_(.9, 58.4, 58.7, 59.8, 60.0, 'aBl'),
          'fall(ON(tt, %s, %s, 200, 201))' % (F0, round(F0 + .75, 2))]
    acts.append(actjs(BRF[k], 'br%d' % k, wins, [(4.4, 62.95)], '%s' % (60.0 + k * 1.1), face, 'q9ex(tt, %d, %s)' % (60 + k, ', '.join(ex)), yf='.02 * smooth(%s, %s, tt)' % (F0, round(F0 + .75, 2))))

# ---- the community (9:5): the 21 come in from the sides while the elders come (4.4-6.4) and stand in three rows facing the altar and the tent
for k, (f, R) in enumerate(zip(CR, ROW)):
    S0 = (round(R[0] - 2.4, 2), R[1]) if k % 2 == 0 else (round(R[0] + 2.4, 2), R[1])
    wins = [(0, 4.4 + .04 * k, [S0]), (4.4 + .04 * k, 6.4 + .04 * k, [S0, R]), (6.4 + .04 * k, 100, [R])]
    F0 = round(59.9 + .035 * k + .02 * (k % 3), 2)
    ex = [ON_(.3, 21.3, 21.8, 23.6, 24.0, 'aF'), ON_(.16, 38.2, 38.6, 39.4, 39.9, 'lean'), ON_(.3, 38.3, 38.7, 39.4, 39.9, 'aF'), ON_(.16, 44.0, 44.4, 45.6, 46.1, 'lean'), ON_(.3, 44.1, 44.5, 45.6, 46.1, 'aF'),
          ON_(.8, 46.8 + .02 * (k % 4), 47.5, 57.4, 58.0, 'lbk'), ON_(.35, 47.0, 47.6, 57.0, 57.6, 'aO'), ON_(.9, 58.4 + .03 * (k % 5), 58.8, 59.8, 60.0, 'aBl'),
          'fall(ON(tt, %s, %s, 200, 201))' % (F0, round(F0 + .75, 2))]
    yf = '(.016 * Math.abs(Math.sin(tt * 10.5 + %d)) * ON(tt, 58.5, 58.8, 59.7, 59.95) + .02 * smooth(%s, %s, tt))' % (k, F0, round(F0 + .75, 2))
    acts.append(actjs(f, 'cr%d' % k, wins, [(4.35, 62.95)], '%s' % (41.0 + k * .9), "toP([p.x, p.z], [3.9, 10.0])", 'q9ex(tt, %d, %s)' % (40 + k, ', '.join(ex)), yf=yf))

# ---- what is added to the figures: the garments, the ring tents of the south side hidden
post = r"""  const post99 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
  };
"""
out = '\n'.join(head + helpers) + '\n' + body + ''.join(acts) + post
assert 'post98' not in out and 'z8' not in out and 'Z8' not in out and 'qDr8' not in out, [l[:80] for l in out.split('\n') if 'z8' in l or 'Z8' in l]
open(TD + 'acts99.js', 'w').write(out)
print('acts99.js', len(out), 'figures', len(acts))
if bad: print('SPEED WARNINGS:\n  ' + '\n  '.join(bad))
