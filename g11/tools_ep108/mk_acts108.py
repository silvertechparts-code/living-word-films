#!/usr/bin/env python3
# Builds acts108.js (the people of Leviticus 18) from the helpers of the earlier acts (acts104.js, up to the garments of Aaron and his sons) plus the new acts.
# Leviticus 18 (NRSV-CE 18:1-30): the LORD tells Moses to speak to the Israelites: I am the LORD your God; do not live as they do in Egypt or in Canaan (18:1-3); keep my statutes: the one who keeps them shall live by them (18:4-5); no one is to have sexual relations with a close relative (18:6-18);
# nor with a neighbour's wife (18:20); no child is to be given to Molech (18:21); the other sexual wrongs (18:22-23) are told in one line only; such practices defile a person and the land, the nations before them defiled themselves and the land cast out its inhabitants (18:24-28); keep my laws (18:26-30).
# Cinematic interpretation: the family at its lamp under an awning, the neighbours, the crowd that listens and the father who stands at the front of his home are a picture; nothing of the wrongs themselves is shown.
import sys, re
sys.path.insert(0, '/home/claude/g11/tools_ep108')
T = '/home/claude/g11/tools_ep108/'
src = open('/home/claude/g11/tools_ep104/acts104.js').read().split('\n')
k = [i for i, x in enumerate(src) if x.startswith('  const qDressAll = ')][0]
pre = src[2:k + 1]
HDR = ['  // ================================ the acts (Leviticus 18): Moses hears the LORD at the dwelling and speaks to the people of the camp; a family sits at its lamp under an awning (the grandfather, the grandmother, the father, the mother with the baby, the boy and the girl);',
       '  // the neighbours stand at their own lamp; at dusk the father rises and stands at the front of his home and looks out over the land. (Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs is shown.)']
r106 = open('/home/claude/g11/tools_ep106/mk_acts106.py').read().split('\n')
def line(prefix):
    m = [x for x in r106 if x.startswith(prefix)]; assert len(m) == 1, (prefix, len(m)); return m[0]
HELP = '\n'.join([line('  const D = '), line('  // a heading that follows the shot'), line('  const FH = '), line('  const ST2 = '), line('  const sit = '), line('  const aL = ')])
NEW = r'''
  __HELP__
  const sitD = f => -.27 * f.sc;                                                              // a seated person is lowered by this part of her height (the long dress folds on the mat)
  const aLift0 = k => k > .001 ? { a0x: -1.65 * k, a1x: -1.65 * k } : {};
  // ---- the places: the home of the family (centre HA, scale KA), the lamp on its mat, the seats around it
  const HAx = 5.3, HAz = 11.0, KAf = 1.55, LMP = [HAx, HAz + .11 * KAf];
  const SAt = (lx, lz) => [HAx + lx * KAf, HAz + lz * KAf];
  const toL = (q) => toP([q.x, q.z], LMP);
  // ---- Moses stands before the dwelling and listens to the LORD (0-3.5), then he speaks to the people of the camp (3.6-13.3); he speaks again at the dwelling (38.0-47.0) and (53.8-56.2)
  ST2(MO, 3.25, 9.85, FH([0, 180], [1.5, 150, .5], [2.3, 175, .4], [3.55, 25, .5], [38.0, 15], [53.8, 10]), t => t < 13.4 || (t >= 38.0 && t < 47.0) || (t >= 53.8 && t < 56.3), 9.2,
    tt => q9ex(tt, 9, aF(.3 * ON(tt, 0.4, 0.8, 1.6, 2.0)), lbk(.12 * ON(tt, .3, .8, 3.0, 3.5)), aO(.55 * ON(tt, 3.7, 4.0, 5.0, 5.5)), aO(.55 * ON(tt, 9.5, 9.9, 10.9, 11.4)), aR(.5 * ON(tt, 11.6, 11.9, 12.7, 13.0)), aO(.5 * ON(tt, 39.0, 39.3, 40.4, 40.7)), aO(.5 * ON(tt, 54.2, 54.5, 55.4, 55.8))));
  // ---- the people of the camp listen (to 13.3): they stand in the yard between the two homes and face Moses
  const CRDS = [[HB[7], 2.75, 11.0], [HB[8], 3.4, 11.7], [HB[9], 2.45, 11.85], [HB[10], 4.0, 11.15], [VQ[0], 3.15, 12.2], [VQ[1], 3.9, 12.1], [VQ[2], 2.7, 10.55], [VQ[3], 3.55, 10.75]];
  CRDS.forEach(([f, x, z], k) => ST2(f, x, z, (tt, q) => toP([q.x, q.z], [3.3, 9.9]), W_(0, 13.3), 50.0 + k, tt => q9ex(tt, 50 + k, aF(.35 * ON(tt, 4.0, 4.5, 12.8, 13.3)), lean(.06 * ON(tt, 9.6, 10.2, 11.2, 11.6)))));
  // ---- the father walks home (11.8-14.3) and sits at the back of his home; at dusk he rises (54.1-55.4) and stands at the front of his home (55.4-62.9)
  { const w = [[0, 11.8, [[3.55, 11.65]]], [11.8, 13.2, [[3.55, 11.65], [4.4, 12.25], [5.0, 12.05]]], [13.2, 14.4, [[5.0, 12.05], [5.3, 11.45], [__FATHER__]]], [14.4, 54.1, [[__FATHER__]]], [54.1, 55.5, [[__FATHER__], [5.3, 11.35], [5.3, 11.95]]], [55.5, 100, [[5.3, 11.95]]]]; CHK('fa8', w);
    actU(HB[0], pth(w), { show: W_(0, 100), sp: 8, ph: 70.0, face: (tt, p) => p.mv ? null : tt < 11.8 ? toP([p.x, p.z], [3.3, 9.9]) : tt < 54.1 ? FHF(tt, p) : FHE(tt, p),
      ex: tt => q9ex(tt, 70, sit(.9 * smooth(14.1, 14.8, tt) * (1 - smooth(54.2, 54.9, tt))), aF(.3 * ON(tt, 3.9, 4.4, 11.4, 11.8)), aR(.45 * ON(tt, 19.3, 19.7, 20.3, 20.9)), aOne(.4 * ON(tt, 21.3, 21.7, 22.3, 22.8)), aF(.3 * ON(tt, 30.0, 30.4, 33.0, 33.4)), aCar(.4 * ON(tt, 34.4, 34.9, 36.6, 37.2)), aF(.35 * ON(tt, 55.9, 56.3, 62.0, 62.9)), lbk(.08 * ON(tt, 56.0, 56.5, 62.0, 62.9))) }); }
  // ---- the family at its lamp (seated from 12.9): the grandfather and the grandmother at the sides, the boy and the girl at the front, the mother with the baby
  const GF = PROPT(18201, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);
  const GM = PROPT(18202, { pants: '#e0d4b8', top: '#8a6a7a', skin: '#a8714a', hair: '#cfcac0', long: true, cloth: '#d8c8a8', sash: '#6a4a2a' }, .40);
  const sh12 = W_(12.9, 100);
  const PGF = SAt(-.42, -.08), PGM = SAt(.42, -.08), PBO = SAt(-.23, .14), PGI = SAt(-.27, .34), PMO = SAt(.26, .24);
  ST2(GF, PGF[0], PGF[1], (tt, q) => toL(q), sh12, 71.0, tt => q9ex(tt, 71, sit(.9), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lean(.06 * ON(tt, 24.9, 25.3, 25.7, 26.0))));
  ST2(GM, PGM[0], PGM[1], (tt, q) => toL(q), sh12, 72.0, tt => q9ex(tt, 72, sit(1), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lean(.07 * ON(tt, 25.9, 26.4, 27.0, 27.3))), t => sitD(GM));
  ST2(KID[1], PBO[0], PBO[1], (tt, q) => toL(q), sh12, 73.0, tt => q9ex(tt, 73, sit(.9), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lean(.05 * ON(tt, 19.8, 20.2, 20.6, 21.0))));
  ST2(KID[0], PGI[0], PGI[1], (tt, q) => toL(q), sh12, 74.0, tt => q9ex(tt, 74, sit(.9), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lbk(.08 * ON(tt, 24.0, 24.4, 24.7, 25.0))));
  ST2(WIV[1], PMO[0], PMO[1], (tt, q) => toL(q), sh12, 75.0, tt => q9ex(tt, 75, sit(1), aCar(1), lean(.07 * ON(tt, 23.0, 23.4, 23.8, 24.1))), t => sitD(WIV[1]));
  // ---- the neighbours (26.0-): a man and his wife stand at the front of their home at their own lamp
  ST2(HB[3], 1.28, 12.2, FH([0, 18], [29.8, 55, .5], [32.5, 18, .4]), W_(26.0, 33.8), 76.0, tt => q9ex(tt, 76, aF(.35 * ON(tt, 26.4, 26.9, 33.0, 33.8)), lean(.04 * ON(tt, 30.0, 30.6, 32.4, 32.8))));
  ST2(WIV[3], 1.82, 12.2, FH([0, -18], [29.8, -55, .5], [32.5, -18, .4]), W_(26.0, 33.8), 77.0, tt => q9ex(tt, 77, aF(.35 * ON(tt, 26.4, 26.9, 33.0, 33.8)), lbk(.06 * ON(tt, 30.0, 30.6, 32.4, 32.8))));
  // ---- the baby in the arms of the mother (from 12.9)
  const V3b = (x, y, z) => new THREE.Vector3(x, y, z);
  const hand2 = f => { const a = handW(f, 0), b2 = handW(f, 1); return V3b((a.x + b2.x) / 2, (a.y + b2.y) / 2, (a.z + b2.z) / 2); };
  const hold108 = t => {
    baby.visible = false; if (t >= 12.9 && WIV[1].group.visible) { const p = hand2(WIV[1]); baby.visible = true; baby.position.set(p.x, p.y + .012, p.z); baby.rotation.set(0, WIV[1].group.rotation.y + .03 * Math.sin(t * 1.7), .08); }
  };
  const post108 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AAR.group.visible = false; SN.forEach(f => { f.group.visible = false; }); qDressAll.forEach(o => { o.gr.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [1, 2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    hold108(t);
  };
'''
NEW = NEW.replace('__HELP__', HELP.lstrip())
fa = 'SAt_FATHER'
# the father's seat: the back centre of the home; his heading follows the lamp, then the land (the south) when he stands at the front
FS = "HAx + 0 * KAf, HAz - .2 * KAf"
NEW = NEW.replace('[__FATHER__]', '[HAx, HAz - .31 * KAf]')
NEW = NEW.replace("  { const w = [[0, 11.8", "  const FHF = (tt, p) => toL(p), FHE = FH([54.1, 0], [55.6, 0], [57.7, 12, .6], [59.8, -8, .8]);\n  { const w = [[0, 11.8")
open(T + 'acts108.js', 'w').write('\n'.join(HDR + pre) + '\n' + NEW)
print('acts108.js', len(pre) + len(NEW.split('\n')))
