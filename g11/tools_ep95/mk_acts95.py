#!/usr/bin/env python3
# Builds acts95.js (the people and the animals of Leviticus 5) from the helpers of the Ep94 acts plus the new acts.
T = '/home/claude/g11/tools_ep95/'
A94 = open('/home/claude/g11/tools_ep94/acts94.js').read().split('\n')
i0 = [n for n, x in enumerate(A94) if x.startswith('  const toP = ')][0]
i1 = [n for n, x in enumerate(A94) if x.startswith('  const anPos = ')][0]
helpers = A94[i0:i1 + 1]
head = ["  // ================================ the acts (Leviticus 5): the people of the camp. Moses, to whom the LORD speaks (5:1); the man who keeps silent as a witness (5:1) and the two who argue; the man who touches something unclean (5:2-3); the man who swears a rash oath and forgets it (5:4);",
        "  // the three before the priest, who confess (5:5); Aaron the priest, who makes atonement (5:6, 5:10, 5:13); the man with the lamb (5:6); the old man with the two turtledoves (5:7); the child with the bag of fine flour (5:11). (Cinematic interpretation: who does what, the carcass, the basket, the bag and the way they move are not in the verses; the slaughter is not shown.)"]
body = r"""  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = CROWD.slice(0, 3), HBS = CROWD.slice(17, 31);
  const aUp = k => k > .001 ? { a1x: -2.45 * k, a1z: -.2 * k } : {};      // one hand raised
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const FM = PROPT(5852, { pants: '#e0d4b8', top: '#a8987a', skin: '#b8855a', hair: '#3a2a1a', beard: '#4a3a2a', cloth: '#d8c9a8', sash: '#6a4a2a' }, .44);                   // the witness, the one who confesses and brings the lamb
  const A1 = MEN[0], A2 = MEN[1], UM = MEN[3], OM = MEN[5], O2 = MEN[6], OLD = HBS[7], CH = KIDS[0];
  // ---- the animals: the herd (west), the flock (east); the lamb of the man (5:6) and the carcass (5:2)
  const AN_H = [[1.55, 11.05, 'ox', 9161, 2.2], [2.0, 11.75, 'ox', 9162, 1.1], [1.3, 10.45, 'ox', 9163, 3.6], [1.2, 11.55, 'ox', 9164, .4]];
  AN_H.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: .55, show: t => t < 62.95 && !HIDE_H, hd }));
  const AN_F = [[6.3, 11.0, 'sh', 9171, 4.2], [6.8, 11.45, 'sh', 9172, 5.0], [7.25, 10.9, 'sh', 9173, 3.4], [6.9, 11.95, 'sh', 9175, 3.9], [7.4, 11.55, 'sh', 9176, 5.4], [5.85, 11.25, 'go', 9177, 4.4], [7.3, 11.25, 'go', 9178, 3.0]];
  AN_F.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: k === 'go' ? .5 : .46, show: t => t < 62.95, hd }));
  const LAMB = addAn(mkAn('sh', 9151), [[0, 6.1, 11.6, 'L'], [32.3, 6.1, 11.6, 'L'], [33.4, 5.6, 11.1, 'L'], [34.8, 5.0, 10.74, 'L'], [35.4, 4.78, 10.68, 'L'], [100, 4.78, 10.68, 'L']], { sc: .42, show: t => t < 62.95 });
  const CARC = addAn(mkAn('sh', 9181), [[0, 5.0, 11.95, 'L']], { sc: .44, hd: .8, lie: t => 1, show: t => t >= 10.0 && t < 19.1 });
  // ---- Moses: at the door of the tent while the LORD speaks to him (0-10.5)
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t < 10.5, sp: 8, ph: 9.2, face: (tt, p) => toP([p.x, p.z], [4.0, 8.7]), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.4, 8.4, 9.4))) }); }
  // ---- the witness (5:1): he crosses the yard alone (0-2.7), stops and bows his head (2.8-4.4), stands apart while two men argue, silent (4.4-10); he stays at his place until the three go before the priest (26-27.2),
  // steps up to the priest and confesses (28.0-30.2), fetches a lamb (30.2-32.3), leads it to the altar (32.3-35.2) and bows while the priest makes atonement for him (37.3-39.0)
  { const wins = [[0, 2.7, [[4.0, 13.4], WP_]], [2.7, 26.0, [WP_]], [26.0, 27.2, [WP_, RW]], [27.2, 28.0, [RW]], [28.0, 28.6, [RW, WCONF]], [28.6, 30.2, [WCONF]], [30.2, 32.3, [WCONF, [4.9, 11.55], [5.7, 11.45]]], [32.3, 35.2, [[5.7, 11.45], [5.25, 10.95], LAMB_P]], [35.2, 100, [LAMB_P]]]; CHK('w', wins);
    actU(FM, pth(wins), { show: t => t < 62.95, sp: 8, ph: 14.2, face: (tt, p) => p.mv ? null : tt < 4.4 ? toP([p.x, p.z], [4.0, 9.3]) : tt < 26.0 ? toP([p.x, p.z], A2P) : tt < 30.2 ? toP([p.x, p.z], PR) : tt < 39.5 ? toP([p.x, p.z], PR2) : toP([p.x, p.z], PR2),
      ex: tt => q9ex(tt, 14, lean(.2 * ON(tt, 2.95, 3.5, 4.2, 4.3)), aF(.4 * ON(tt, 2.8, 3.3, 4.2, 4.3)), lean(.14 * ON(tt, 5.8, 6.3, 8.4, 8.8)), aF(.35 * ON(tt, 5.8, 6.3, 8.4, 8.8)), lean(.28 * ON(tt, 8.6, 9.1, 10.4, 11.4)), aF(.55 * ON(tt, 8.6, 9.1, 10.4, 11.4)),
        lean(.3 * ON(tt, 28.4, 28.9, 30.0, 30.4)), aF(.55 * ON(tt, 28.2, 28.7, 30.0, 30.4)), aOne(.4 * ON(tt, 32.6, 33.0, 35.0, 35.4)), lean(.32 * ON(tt, 37.3, 37.9, 38.8, 39.4)), aF(.4 * ON(tt, 37.3, 37.9, 38.8, 39.4)),
        lean(.28 * ON(tt, 55.6, 56.4, 58.0, 58.8)), aF(.4 * ON(tt, 55.6, 56.4, 58.0, 58.8)), aO(.25 * ON(tt, 58.6, 59.2, 62.4, 62.9))) }); }
  // ---- the two who argue (a public charge, 5:1): one points, the other spreads his hands; they leave toward the west when the witness has borne the guilt (10-12.4)
  { const wins = [[0, 10.0, [A1P]], [10.0, 12.2, [A1P, [2.3, 12.5]]], [12.2, 100, [[2.3, 12.5]]]]; CHK('a1', wins);
    actU(A1, pth(wins), { show: t => t < 12.4, sp: 8, ph: 3.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], A2P), ex: tt => q9ex(tt, 3, aP(.9 * ON(tt, 4.5, 4.9, 9.4, 9.9)), lean(.05 * ON(tt, 4.6, 5.0, 9.4, 9.9))) }); }
  { const wins = [[0, 10.0, [A2P]], [10.0, 12.3, [A2P, [3.0, 13.5]]], [12.3, 100, [[3.0, 13.5]]]]; CHK('a2', wins);
    actU(A2, pth(wins), { show: t => t < 12.5, sp: 8, ph: 4.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], A1P), ex: tt => q9ex(tt, 4, aO(.8 * ON(tt, 4.7, 5.1, 9.4, 9.9))) }); }
  // ---- the man who touches the carcass (5:2-3): he walks along the east of the yard (10.4-12.3), his foot brushes it, he walks on without a glance (12.3-17.0), stops and turns when he learns of it (17.2-19), goes before the priest (26-27.2) and confesses
  { const wins = [[0, 10.4, [[7.1, 11.2]]], [10.4, 12.3, [[7.1, 11.2], [6.0, 11.6], [5.1, 11.76]]], [12.3, 15.4, [[5.1, 11.76], [4.3, 12.1]]], [15.4, 17.0, [[4.3, 12.1], [3.5, 12.3]]], [17.0, 26.0, [[3.5, 12.3]]], [26.0, 27.2, [[3.5, 12.3], RU]], [27.2, 100, [RU]]]; CHK('u', wins);
    actU(UM, pth(wins), { show: t => t >= 10.3 && t < 62.95, sp: 8, ph: 6.6, face: (tt, p) => p.mv ? null : tt < 19.1 ? toP([p.x, p.z], CARC) : toP([p.x, p.z], PR),
      ex: tt => q9ex(tt, 6, aO(.55 * ON(tt, 17.2, 17.6, 18.9, 19.1)), lean(.08 * ON(tt, 17.2, 17.7, 18.9, 19.1)), lean(.2 * ON(tt, 27.6, 28.4, 56.0, 57.0)), aF(.45 * ON(tt, 27.6, 28.4, 56.0, 57.0)), lean(-.05 * ON(tt, 58.6, 59.2, 62.4, 62.9))) }); }
  // ---- the man of the rash oath (5:4): he swears with a raised hand to his friend (19.9-21.9), walks away and forgets (23.3-24.6), stops when he learns of it (24.8-26), goes before the priest (26-27.2)
  { const wins = [[0, 23.3, [OP]], [23.3, 24.6, [OP, [6.3, 12.05]]], [24.6, 26.0, [[6.3, 12.05]]], [26.0, 27.2, [[6.3, 12.05], RO]], [27.2, 100, [RO]]]; CHK('o', wins);
    actU(OM, pth(wins), { show: t => t >= 19.0 && t < 62.95, sp: 8, ph: 8.8, face: (tt, p) => p.mv ? null : tt < 23.3 ? toP([p.x, p.z], O2P) : tt < 27.2 ? toP([p.x, p.z], [4.0, 10.15]) : toP([p.x, p.z], PR),
      ex: tt => q9ex(tt, 8, aUp(1.0 * ON(tt, 19.9, 20.3, 21.6, 22.0)), aOne(.3 * ON(tt, 23.5, 23.9, 24.4, 24.6)), lean(.2 * ON(tt, 24.9, 25.4, 25.9, 26.2)), aF(.5 * ON(tt, 24.9, 25.4, 25.9, 26.2)), lean(.2 * ON(tt, 27.6, 28.4, 56.0, 57.0)), aF(.45 * ON(tt, 27.6, 28.4, 56.0, 57.0)), lean(-.05 * ON(tt, 58.6, 59.2, 62.4, 62.9))) }); }
  { const wins = [[0, 100, [O2P]]]; CHK('o2', wins);
    actU(O2, pth(wins), { show: t => t >= 19.0 && t < 26.5, sp: 8, ph: 9.9, face: (tt, p) => toP([p.x, p.z], OP), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, 19.8, 20.3, 22.0, 22.6)), aO(.3 * ON(tt, 22.4, 22.8, 25.8, 26.3))) }); }
  // ---- Aaron the priest: he comes out of the tent (24.0-26.5) and stands before the three (26.5-31.0), then at the altar; his hand is raised over the man with the lamb (37.3-38.9) and over the three who have brought a gift (56.0-57.6)
  { const wins = [[0, 24.0, [[4.0, 9.32]]], [24.0, 26.5, [[4.0, 9.32], [4.45, 9.85], PR]], [26.5, 31.0, [PR]], [31.0, 32.5, [PR, PR2]], [32.5, 100, [PR2]]]; CHK('aa', wins);
    actU(AA, pth(wins), { show: t => t >= 23.9, sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : tt < 31.0 ? toP([p.x, p.z], [4.0, 12.5]) : tt < 39.5 ? toP([p.x, p.z], LAMB_P) : tt < 46.0 ? toP([p.x, p.z], OLD_P) : tt < 54.0 ? toP([p.x, p.z], CHILD_P) : toP([p.x, p.z], [4.1, 11.0]),
      ex: tt => q9ex(tt, 31, aF(.3 * ON(tt, 26.6, 27.2, 31.0, 31.6)), aUp(1.0 * ON(tt, 37.1, 37.5, 38.7, 39.2)), aOne(.5 * ON(tt, 43.3, 43.6, 44.6, 45.0)), aOne(.5 * ON(tt, 50.1, 50.4, 51.2, 51.8)), aUp(1.0 * ON(tt, 55.9, 56.4, 57.6, 58.2)), aF(.3 * ON(tt, 59.0, 59.6, 62.4, 62.9))) }); }
  // ---- the old man with the two turtledoves (5:7): he stands at the edge of the yard with his hands together (39-41.6), carries the basket to the altar (41.6-43.2) and sets it down
  { const wins = [[0, 41.6, [[2.5, 12.6]]], [41.6, 43.2, [[2.5, 12.6], [2.9, 11.65], OLD_P]], [43.2, 100, [OLD_P]]]; CHK('old', wins);
    actU(OLD, pth(wins), { show: t => t >= 38.9 && t < 62.95, sp: 8, ph: 15.5, face: (tt, p) => p.mv ? null : tt < 41.6 ? toP([p.x, p.z], [6.0, 11.4]) : toP([p.x, p.z], PR2),
      ex: tt => q9ex(tt, 15, aF(.5 * ON(tt, 39.2, 39.8, 41.4, 41.8)), aF(.7 * ON(tt, 41.7, 42.2, 43.0, 43.4)), lean(.1 * ON(tt, 43.4, 44.0, 45.0, 45.6)), lean(.28 * ON(tt, 55.6, 56.4, 58.0, 58.8)), aF(.4 * ON(tt, 55.6, 56.4, 58.0, 58.8)), aO(.25 * ON(tt, 58.6, 59.2, 62.4, 62.9))) }); }
  // ---- the child with the bag of fine flour (5:11): at the south edge of the yard (46-48.2), then to the altar (48.2-50.2), the bag held in both hands to the end
  { const wins = [[0, 48.2, [[4.5, 12.9]]], [48.2, 50.2, [[4.5, 12.9], [4.35, 12.0], CHILD_P]], [50.2, 100, [CHILD_P]]]; CHK('ch', wins);
    actU(CH, pth(wins), { show: t => t >= 45.9 && t < 62.95, sp: 8, ph: 17.7, face: (tt, p) => p.mv ? null : tt < 48.2 ? toP([p.x, p.z], PR2) : toP([p.x, p.z], PR2),
      ex: tt => q9ex(tt, 17, aF(.8 * ON(tt, 46.0, 46.6, 99, 100)), lean(.1 * ON(tt, 55.6, 56.4, 58.0, 58.8)), lean(-.04 * ON(tt, 58.6, 59.2, 62.4, 62.9))) }); }
  // ---- what is added to the figures: the lamb on its rope, the basket with the doves, the bag with the flour, the golden motes of the words of confession; the figures and tents that this episode does not use are not drawn
  const post95 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qBw3.forEach(m => { m.visible = false; }); qDrp.forEach(d => { d.visible = false; }); qPl.visible = false;
    qRope[0].visible = false; qRope[1].visible = false;
    { const on = FM.group.visible && LAMB.s.group.visible && t >= 32.4 && t < 39.6; ropeTo(qRope[2], handW(FM, 1), anPos(LAMB, t, .22, .2), on); }
    // the basket with the two turtledoves: in the hands of the old man while he walks (39-43.2), on the ground before the altar after it
    { const carry = OLD.group.visible && t >= 39.0 && t < 43.25, down = OLD.group.visible && t >= 43.25; qBk.visible = carry || down;
      if (carry) { const m = midH(OLD); qBk.position.set(m.x, m.y - .01, m.z); } else if (down) qBk.position.set(BASK[0], gAt(BASK[0], BASK[1]) + .004, BASK[1]);
      qBk.scale.setScalar(carry || down ? qn(smooth(39.0, 39.4, t) * qPop(t, 43.25, .3)) : 1);
      qDv.forEach((m, k) => { const d = m.userData; m.position.y = d.y + .004 * Math.sin(t * 5 + k * 2.1); m.rotation.y = d.ry + .22 * Math.sin(t * 1.7 + k * 1.3); }); }
    // the bag of flour: in both hands of the child to the end
    { const on = CH.group.visible; qFB.visible = on; if (on) { const m = midH(CH); qFB.position.set(m.x, m.y - .015, m.z); qFB.scale.setScalar(qn(smooth(46.0, 46.4, t))); } }
    // the golden motes: the words of the confession rise from the man at the priest to the dwelling (28.3-31.6)
    { const a = ON(t, 28.3, 28.9, 30.6, 31.7), on = a > .01 && FM.group.visible; const sh = handW(FM, 0, 0), y1 = qB + qHT + .09, z1 = qDW.front - .1;
      qMo.forEach((o, k) => { const q = ((t * .42 + o.ph) % 1 + 1) % 1, e = q * q * (3 - 2 * q); o.m.visible = on;
        o.m.position.set(lerp(sh.x, qDW.x, e) + .05 * Math.sin(o.a + t * 1.3) * (1 - e), lerp(sh.y + .1, y1, e) + .14 * Math.sin(Math.PI * q), lerp(sh.z, z1, e) + .04 * Math.cos(o.a));
        o.m.scale.setScalar(.011 + .007 * Math.sin(o.a * 3 + t * 4) * .5 + .005); o.m.material.opacity = .95 * a * Math.sin(Math.PI * q); }); }
  };
"""
import re, sys
sys.path.insert(0, '/home/claude/g11/tools_ep95')
import data95 as DD
body = body.replace('const CARC = addAn(', 'const CARCA = addAn(')
MAP = {'WP_': 'YWP', 'A1P': 'YA1P', 'A2P': 'YA2P', 'OP': 'YOP', 'O2P': 'YO2P', 'RW': 'YRW', 'RU': 'YRU', 'RO': 'YRO', 'PR2': 'YPR2', 'PR': 'YPR', 'WCONF': 'YWCONF', 'LAMB_P': 'YLAMBP', 'OLD_P': 'YOLDP', 'BASK': 'YBASK', 'CHILD_P': 'YCHILDP', 'CARC': 'YCARC'}
for a, b in MAP.items():
    body = re.sub(r'(?<![A-Za-z0-9_])' + re.escape(a) + r'(?![A-Za-z0-9_])', b, body)
for a, b in {'A1': 'ZA1', 'A2': 'ZA2', 'UM': 'ZU', 'OM': 'ZO', 'O2': 'ZO2', 'OLD': 'ZOLD', 'CH': 'ZCH'}.items():
    body = re.sub(r'(?<![A-Za-z0-9_])' + re.escape(a) + r'(?![A-Za-z0-9_])', b, body)
PV = {'YWP': DD.WP_, 'YA1P': DD.A1P, 'YA2P': DD.A2P, 'YOP': DD.OP, 'YO2P': DD.O2P, 'YRW': DD.RW, 'YRU': DD.RU, 'YRO': DD.RO, 'YPR2': DD.PR2, 'YPR': DD.PR, 'YWCONF': DD.WCONF, 'YLAMBP': DD.LAMB_P, 'YOLDP': DD.OLD_P, 'YBASK': DD.BASK, 'YCHILDP': DD.CHILD_P, 'YCARC': DD.CARC}
places = "  const " + ', '.join('%s = [%s, %s]' % (k, v[0], v[1]) for k, v in PV.items()) + ";   // the stations of the yard (data95.py)\n"
import os
out = '\n'.join(head + helpers) + '\n' + places + '  const HIDE_H = ' + ('true' if os.environ.get('HIDE_H') else 'false') + ';\n' + body
assert 'post94' not in out
open(T + 'acts95.js', 'w').write(out)
print('acts95.js', len(out))
