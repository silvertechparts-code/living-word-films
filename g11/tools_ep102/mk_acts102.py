#!/usr/bin/env python3
# Builds acts102.js (the people and the animals of Leviticus 12) from the helpers of the earlier acts (acts101.js, up to the garments of Aaron and his sons) plus the new acts.
# Leviticus 12 (NRSV-CE 12:1-8): the LORD tells Moses to speak to the Israelites about a woman who gives birth (12:1-2); the boy is circumcised on the eighth day (12:3); she waits thirty-three more days (12:4); for a daughter the times are doubled (12:5);
# she brings a lamb and a pigeon or a turtledove to the priest at the entrance of the tent of meeting, and he makes atonement for her (12:6-7); if she cannot afford a lamb, two turtledoves or two pigeons (12:8).
# Cinematic interpretation: the two homes, the walking and the gestures are a picture; no animal is hurt, no blood and no wound is shown, and the circumcision itself is not shown.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep102')
T = '/home/claude/g11/tools_ep102/'
src = open('/home/claude/g11/tools_ep101/acts101.js').read().split('\n')
k = [i for i, x in enumerate(src) if x.startswith('  const qDressAll = ')][0]
pre = src[2:k + 1]            # helpers (drop the two header comment lines)
HDR = ['  // ================================ the acts (Leviticus 12): the people and the animals of the camp. Moses listens to the LORD (12:1) and speaks to the Israelites (12:2); two mothers sit at their homes with their newborn children (12:2-5);',
       '  // the eighth day (12:3), the stones that count the days, the mother who brings a lamb and a dove to the priest at the entrance (12:6-7) and a poorer woman who brings two birds (12:8); (cinematic interpretation: who stands where, the walking and the gestures are not in the verses; no animal is hurt, no blood, no wound and no face of the LORD is shown.)']
NEW = r'''
  const D = a => a * Math.PI / 180;
  // a heading that follows the shot: [[t0, heading in degrees, blend seconds], ...] (0 degrees faces the camera of a shot from the south; a heading of a person always turns the shortest way)
  const FH = (...sg) => (tt, p) => { let i = 0; for (let q = 0; q < sg.length; q++) if (tt >= sg[q][0]) i = q; const cur = D(sg[i][1]); if (i === 0) return cur; const pv = D(sg[i - 1][1]), k = smooth(sg[i][0], sg[i][0] + (sg[i][2] ?? .35), tt); let d = cur - pv; d = Math.atan2(Math.sin(d), Math.cos(d)); return pv + d * k; };
  const aLift = k => k > .001 ? { a0x: -1.65 * k, a1x: -1.65 * k, a0z: .12 * k, a1z: -.12 * k } : {};     // both arms forward and up (lifting a child)
  const ST2 = (f, x, z, face, show, ph, ex, y) => { const wins = [[0, 100, [[x, z]]]]; CHK('s2' + ph, wins); actU(f, pth(wins), { show, sp: 8, ph, face, ex, y }); };
  const sitD = f => -.27 * f.sc;                                                              // a seated person is lowered by this part of her height (the long dress folds on the mat)
  // Moses and Aaron stand side by side before the dwelling and listen (12:1), then Moses turns to the yard and speaks to the Israelites (12:2)
  ST2(MO, 3.2, 10.95, FH([0, 80], [1.3, 25, .3], [2.5, -35, .3]), W_(0, 3.75), 9.2,
    tt => q9ex(tt, 9, aR(0.55 * ON(tt, 1.45, 1.7, 2.1, 2.4)), aO(0.5 * ON(tt, 2.6, 2.9, 3.5, 3.75)), lbk(0.12 * ON(tt, 0.2, 0.6, 2.4, 2.9))));
  ST2(AAR, 3.75, 11.05, FH([0, -100], [2.5, -70, .3]), W_(0, 3.75), 11.4,
    tt => q9ex(tt, 11, aF(0.35 * ON(tt, 2.3, 2.5, 3.5, 3.75)), lbk(0.1 * ON(tt, 0.2, 0.6, 2.2, 2.9))));
  // the Israelites in the yard listen to Moses (12:2) in the picture of the whole yard
  [[HB[3], [2.35, 11.55], 21.0], [HB[4], [3.95, 12.05], 22.0], [VQ[0], [2.85, 12.2], 23.0], [VQ[1], [3.55, 11.65], 24.0], [KID[3], [2.15, 12.05], 25.0], [HB[5], [4.45, 11.2], 26.0]].forEach(([f, p, ph]) => {
    ST2(f, p[0], p[1], (tt, q) => Math.atan2(3.2 - q.x, 10.95 - q.z), W_(2.45, 3.75), ph, tt => q9ex(tt, ph, lean(0.06 * ON(tt, 2.8, 3.1, 3.5, 3.75)))); });
  // ---- the first mother (the mother of the son): she sits on her mat with her newborn (12:2), the older woman sits with her (the days of her period), the father lifts the child on the eighth day (12:3), the family gathers around him;
  // she waits the thirty-three days (12:4), she rises when the days are complete (12:6), takes a basket with a pigeon and a dove and goes to the entrance, a yearling lamb follows her (12:6); the priest makes atonement for her (12:7); at dusk she sits at her lamp again
  const m1sit = tt => tt < 33.6 ? 1 : tt < 34.6 ? 1 - smooth(33.6, 34.6, tt) : tt >= 59.9 ? 1 : 0;
  const SE1 = [H1[0] - .03, H1[1] + .05];
  const FHM1 = FH([2.45, -35], [6.0, 12], [7.5, -40, .3], [10.0, 75, .4], [12.3, -90, .3], [16.1, 5, .3], [17.0, -20, .3], [18.6, -25, .3], [20.9, -143, .9], [25.0, -20, 1.3], [33.3, -25, .3], [33.45, 80, .3], [34.2, -110, .6], [41.4, -127, .6], [48.9, 25, .4], [50.2, -40, .3], [59.9, -20, .01]);
  { const wins = [[2.45, 36.6, [SE1]], [36.6, 41.4, [SE1, [4.4, 11.3]]], [41.4, 51.4, [[4.4, 11.3]]], [51.4, 59.9, [[4.4, 11.3]]], [59.9, 100, [SE1]]]; CHK('m1', wins);
    actU(WIV[0], pth(wins), { show: t => (t >= 2.45 && t < 51.4) || t >= 59.95, sp: 8, ph: 60.0,
      face: (tt, p) => p.mv ? null : FHM1(tt, p),
      y: tt => sitD(WIV[0]) * m1sit(tt),
      ex: tt => q9ex(tt, 60,
        aCar(ON(tt, 2.4, 2.45, 13.0, 13.6) + ON(tt, 15.0, 15.7, 33.4, 34.0) + ON(tt, 34.9, 35.3, 45.0, 45.3) + ON(tt, 59.9, 60.0, 62.9, 63.0)),
        lean(0.12 * ON(tt, 3.9, 4.4, 7.4, 7.5) + 0.1 * ON(tt, 18.8, 19.2, 19.8, 20.1) + 0.14 * ON(tt, 46.9, 47.4, 48.6, 48.9) + 0.1 * ON(tt, 60.3, 60.8, 62.2, 62.8)),
        lbk(0.1 * ON(tt, 22.6, 23.1, 23.8, 24.2) + 0.12 * ON(tt, 48.9, 49.3, 50.0, 50.3)),
        aF(0.6 * ON(tt, 46.9, 47.3, 48.6, 48.9)), aO(0.7 * ON(tt, 48.9, 49.3, 51.1, 51.4)), aCar(0.5 * ON(tt, 20.2, 20.6, 21.4, 21.7))) }); }
  // the older woman sits beside her (10.0-12.3) and takes the child while the mother goes to the entrance (33.3-60.0)
  ST2(WIV[1], 5.85, 11.75, FH([10.0, -105], [33.3, -105]), t => (t >= 10.0 && t < 12.3) || (t >= 33.3 && t < 60.0), 61.0,
    tt => q9ex(tt, 61, aCar(ON(tt, 33.3, 33.8, 59.6, 60.0)), lean(0.08 * ON(tt, 10.6, 11.0, 12.0, 12.3) + 0.08 * ON(tt, 34.6, 35.2, 59.0, 59.6))), t => sitD(WIV[1]));
  // the father (12:3): he stands beside the mother on the eighth day, takes the child (13.0-13.7), lifts him (13.7-14.3), the family bows around them (14.4-15.8) and gives him back (15.5-16.1)
  ST2(HB[0], 4.72, 11.72, FH([12.3, -30], [13.4, -15, .3], [14.4, -50, .3], [15.5, 80, .5]), W_(12.3, 16.1), 62.0,
    tt => q9ex(tt, 62, aCar(ON(tt, 12.9, 13.5, 15.3, 15.9)), aLift(0.75 * ON(tt, 13.6, 13.9, 14.3, 14.55)), lean(0.12 * ON(tt, 14.9, 15.2, 15.7, 16.0))));
  [[HB[2], [4.22, 11.95], 63.0], [VQ[2], [5.05, 12.08], 64.0], [KID[0], [4.5, 12.22], 65.0], [HB[6], [4.1, 11.55], 66.0]].forEach(([f, p, ph]) => {
    ST2(f, p[0], p[1], (tt, q) => Math.atan2(4.72 - q.x, 11.72 - q.z), W_(14.4, 16.1), ph, tt => q9ex(tt, ph, lean(0.14 * ON(tt, 14.9, 15.2, 15.7, 16.0)), aF(0.4 * ON(tt, 14.7, 15.0, 15.7, 16.0)))); });
  // ---- the second mother (the mother of the daughter) at her own home (12:5) with her husband
  ST2(WIV[2], H2[0] - .03, H2[1] + .05, FH([26.9, 20], [28.3, -15, .3], [30.7, 10, .3]), W_(26.9, 33.3), 67.0,
    tt => q9ex(tt, 67, aCar(1), lean(0.1 * ON(tt, 27.2, 27.7, 28.2, 28.3))), t => sitD(WIV[2]));
  ST2(HB[1], 1.9, 10.9, (tt, q) => Math.atan2(H2[0] - q.x, H2[1] - q.z), W_(26.9, 33.3), 68.0, tt => q9ex(tt, 68, aF(0.4 * ON(tt, 27.0, 27.4, 33.0, 33.3)), lean(0.08 * ON(tt, 27.4, 27.9, 28.3, 28.6))));
  // ---- the priest: Aaron stands at the entrance, he takes his place at 42.5 and stretches out his hand over the mother (12:7) and over the poorer woman (12:8)
  ST2(AAR, 3.75, 10.8, FH([42.5, 50], [57.0, 40, .3]), W_(42.5, 60.0), 12.4,
    tt => q9ex(tt, 12, aF(0.4 * ON(tt, 42.6, 42.9, 46.8, 47.2) + 0.4 * ON(tt, 49.0, 49.4, 56.8, 57.2)), aR2(0.9 * ON(tt, 47.0, 47.5, 48.5, 48.9)), aR2(0.9 * ON(tt, 57.2, 57.7, 58.5, 58.9)), lean(0.06 * ON(tt, 47.2, 47.6, 48.5, 48.9)), lbk(0.08 * ON(tt, 45.2, 45.6, 46.6, 46.9))));
  // ---- the poorer woman (12:8): she comes with two birds in a basket, stands at the entrance and the priest stretches out his hand over her
  const FHP = FH([53.3, -127], [57.0, -100, .4], [58.6, -25, .3]);
  { const wins = [[51.4, 53.3, [[5.4, 11.75], [4.4, 11.3]]], [53.3, 100, [[4.4, 11.3]]]]; CHK('poor', wins);
    actU(WIV[3], pth(wins), { show: W_(51.4, 60.0), sp: 8, ph: 69.0, face: (tt, p) => p.mv ? null : FHP(tt, p),
      ex: tt => q9ex(tt, 69, aCar(ON(tt, 51.0, 51.4, 59.6, 60.0)), lean(0.12 * ON(tt, 57.3, 57.8, 58.4, 58.7)), lbk(0.14 * ON(tt, 58.7, 59.0, 59.8, 60.0))) }); }
  // ---- the father stands near the lamp at dusk (the family is at home again)
  ST2(HB[0], 4.55, 11.78, (tt, q) => Math.atan2(H1[0] - q.x, H1[1] - q.z), t => t >= 60.0, 70.0, tt => q9ex(tt, 70, aF(0.3 * ON(tt, 60.4, 60.9, 62.5, 62.9)), lean(0.07 * ON(tt, 61.0, 61.5, 62.4, 62.9))));
  // ---- the yearling lamb (12:6): it stands near the home (35.0-36.6) and follows the mother to the entrance; it stays there until 45.2
  { const wins = [[35.0, 36.9, [[5.62, 11.98]]], [36.9, 41.7, [[5.62, 11.98], [5.2, 11.9], [4.75, 11.78], [4.55, 11.52]]], [41.7, 45.2, [[4.55, 11.52]]]]; CHK('lamb', wins);
    const ls = mkAn('sh', 12501); lvFoot(ls, 'cloven'); const lo = addAn(ls, pth(wins), { sc: .3, hd: null, show: W_(35.0, 45.2) }); lvChew.push({ s: ls, a0: 35.0, a1: 36.8, amp: .04, sp: 7, ph: 0 }); }
  const post102 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
    hold102(t);
  };
'''
open(T + 'acts102.js', 'w').write('\n'.join(HDR + pre) + '\n' + NEW)
print('acts102.js', len(pre) + len(NEW.split('\n')))
