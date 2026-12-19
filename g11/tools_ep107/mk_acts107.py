#!/usr/bin/env python3
# Builds acts107.js (the people and the animals of Leviticus 17) from the helpers of the earlier acts (acts104.js, up to the garments of Aaron and his sons) plus the new acts.
# Leviticus 17 (NRSV-CE 17:1-16): the LORD tells Moses to speak to Aaron, his sons and all Israel (17:1-2); anyone who slaughters an ox, a lamb or a goat must bring it to the entrance of the tent of meeting as an offering (17:3-5); the priest splashes the blood on the altar and burns the fat as a pleasing aroma (17:6);
# they must no longer sacrifice to the goat demons, a lasting law (17:7); anyone, Israelite or foreigner, who eats blood is cut off from his people (17:10); the life of the flesh is in the blood, given on the altar to make atonement for their lives (17:11); a hunter must pour out the blood of the animal or bird and cover it with earth (17:13); the life of every creature is its blood (17:14).
# Cinematic interpretation: the givers and their animals, the post with the horned head, the lone man at his fire, the hunter, the child with the dove and the people are a picture; no killing is shown, the blood is a few dark drops, and the verses on the stranger who eats an animal found dead (17:15-16) are not told.
import sys, re
sys.path.insert(0, '/home/claude/g11/tools_ep107')
T = '/home/claude/g11/tools_ep107/'
src = open('/home/claude/g11/tools_ep104/acts104.js').read().split('\n')
k = [i for i, x in enumerate(src) if x.startswith('  const qDressAll = ')][0]
pre = src[2:k + 1]
HDR = ['  // ================================ the acts (Leviticus 17): Moses and Aaron listen to the LORD, the sons of Aaron wait at the tent, the gifts of an ox, a lamb and a goat are brought to the altar, the blood is splashed and the fat is burned, the man who leads a goat away from the post of the goat demons,',
       '  // the three generations, the Israelite and the foreigner, the lone man at his fire, the lamb whose blood makes atonement, the hunter who pours out the blood and covers it with earth, the child who lets a dove go. (Cinematic interpretation: Scripture gives none of the pictures.)']
r106 = open('/home/claude/g11/tools_ep106/mk_acts106.py').read().split('\n')
def line(prefix):
    m = [x for x in r106 if x.startswith(prefix)]; assert len(m) == 1, (prefix, len(m)); return m[0]
HELP = '\n'.join([line('  const D = '), line('  // a heading that follows the shot'), line('  const FH = '), line('  const ST2 = '), line('  const sit = '), line('  const aL = '), line('  const carry = ')])
w106 = open('/home/claude/g11/src/world106.js').read().split('\n')
gi = [i for i, x in enumerate(w106) if x.startswith('  const mkGoatB = ')][0]
GOATB = '\n'.join(w106[gi:gi + 2]); assert GOATB.rstrip().endswith('return s; };'), GOATB[-80:]
NEW = r'''
  __HELP__
  // the darker goat (the goat of the man at the post)
  __GOATB__
  // ---- the places (the altar is at 4.0, 10.15; the dwelling stands north of it; the plain lies to the west; the camp to the south and east)
  const ALT = [qAX, qAZ];
  const SPP = [[3.78, 9.12], [4.0, 9.1], [4.22, 9.12]], STP = [[3.52, 10.3], [4.52, 10.3], [4.0, 9.9]], PSP = [3.74, 10.44], GP7 = [[5.45, 10.75], [5.85, 10.95], [5.5, 11.2]];
  // ---- Moses comes out of the tent to the altar and listens (0.3-2.3); then he speaks to Aaron (2.4-3.9)
  { const w = [[0, .5, [[3.55, 9.05]]], [.5, 1.9, [[3.55, 9.05], [3.45, 10.3], [3.7, 10.9]]], [1.9, 100, [[3.7, 10.9]]]]; CHK('mo7', w);
    actU(MO, pth(w), { show: t => t < 4.0, sp: 8, ph: 9.2, face: (tt, p) => p.mv ? null : tt < 1.0 ? toP([p.x, p.z], [3.55, 10.6]) : toP([p.x, p.z], [4.8, 10.9]),
      ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.3, 1.9, 2.3)), aOne(.7 * ON(tt, 2.4, 2.7, 3.5, 3.85))) }); }
  // ---- Aaron (in his priestly garments) comes from the camp to Moses (1.1-2.1), listens (-4.0), goes to the east side of the altar (4.0-6.2) and stands there with his hands together
  { const w = [[1.1, 2.1, [[6.4, 11.35], [4.8, 10.9]]], [2.1, 4.0, [[4.8, 10.9]]], [4.0, 6.2, [[4.8, 10.9], [5.25, 10.65], [5.6, 10.15]]], [6.2, 100, [[5.6, 10.15]]]]; CHK('aa7', w);
    actU(AAR, pth(w), { show: t => t >= 1.1, sp: 8, ph: 11.4, face: (tt, p) => p.mv ? null : tt < 4.0 ? toP([p.x, p.z], [3.7, 10.9]) : toP([p.x, p.z], ALT),
      ex: tt => q9ex(tt, 11, aF(.3 * ON(tt, 2.2, 2.6, 3.7, 4.0)), aF(.35 * ON(tt, 6.4, 6.9, 56.8, 57.4)), lean(.1 * ON(tt, 57.2, 57.8, 59.0, 59.5))) }); }
  // ---- Aaron's three sons (3.1-): they stand east of Aaron (-6.2), go to the tent door (6.2-8.2), come to the altar with a bowl of blood each (14.3-15.0), splash the blood on four sides (15.25-16.0),
  // the first takes the platter with the fat (16.5-18.2) and lays it on the wood (17.95); the second and the third bring the blood of the lamb (38.0-41.9) and throw it (41.35, 41.6)
  const BW7 = [[[14.0, 16.3]], [[14.0, 16.4], [38.0, 41.9]], [[14.0, 16.4], [38.3, 41.9]]];
  const THR7 = [[0, 0, 15.25], [1, 1, 15.5], [2, 2, 15.75], [0, 3, 16.0], [1, 1, 41.35], [2, 2, 41.6]];
  const PL7 = [[16.5, 18.2]], PLP7 = [17.95];
  const armsP7 = (k, tt) => { const a = [aF(.3 * ON(tt, 3.3, 3.8, 6.0, 6.4))];
    BW7[k].forEach(([s, e]) => a.push(aF(.4 * ON(tt, s, s + .5, e - .4, e))));
    THR7.forEach(([p, , t0]) => { if (p === k) a.push(aOne(.6 * ON(tt, t0 - .12, t0 + .05, t0 + .2, t0 + .45))); });
    if (k === 0) { PL7.forEach(([s, e]) => { a.push(aF(.4 * ON(tt, s, s + .4, e - .5, e - .2))); a.push(aOne(.9 * ON(tt, e - .6, e - .35, e - .1, e + .25))); }); a.push(aF(.3 * ON(tt, 19.0, 19.5, 56.8, 57.4))); }
    else { a.push(aF(.3 * ON(tt, 17.0, 17.5, 37.4, 38.0))); a.push(aF(.3 * ON(tt, 42.4, 43.0, 56.8, 57.4))); }
    a.push(lean(.1 * ON(tt, 57.2, 57.8, 59.0, 59.5)));
    return a; };
  SN.forEach((f, k) => { const g0 = GP7[k], mid = [5.05 + .08 * k, 9.85];
    const w = k === 0 ? [[0, 6.2, [g0]], [6.2, 8.2, [g0, mid, SPP[0]]], [8.2, 14.3, [SPP[0]]], [14.3, 15.0, [SPP[0], STP[0]]], [15.0, 15.65, [STP[0]]], [15.65, 15.95, [STP[0], PSP]], [15.95, 18.3, [PSP]], [18.3, 18.7, [PSP, STP[0]]], [18.7, 100, [STP[0]]]]
      : [[0, 6.2, [g0]], [6.2, 8.2, [g0, mid, SPP[k]]], [8.2, 14.3, [SPP[k]]], [14.3, 15.0, [SPP[k], STP[k]]], [15.0, 100, [STP[k]]]]; CHK('sn7' + k, w);
    actU(f, pth(w), { show: t => t >= 3.1, sp: 8, ph: 12.1 + k * .9, face: (tt, p) => p.mv ? null : tt < 6.2 ? toP([p.x, p.z], [4.8, 10.9]) : toP([p.x, p.z], ALT), ex: tt => q9ex(tt, 12 + k, ...armsP7(k, tt)) }); });
  // ---- the people of Israel (4.0-): the south row and the east group face the altar; three of them come in from the east (4.0-5.6); they bow at dusk (57.2-59.5)
  const CRDS = [[VQ[0], 4.6, 12.5], [VQ[1], 5.15, 12.5], [HB[7], 5.7, 12.4], [WIV[1], 6.2, 12.2], [HB[8], 3.45, 12.45], [VQ[4], 4.05, 12.55], [WIV[0], 7.1, 11.65], [KID[0], 6.3, 10.75]];
  const CRDW = [[VQ[2], 6.75, 11.65], [VQ[3], 7.0, 11.1], [HB[10], 6.5, 11.3]];
  const crdEx = (tt, i) => q9ex(tt, i, aF(.35 * ON(tt, 56.8, 57.4, 61.8, 62.9)), lean(.12 * ON(tt, 57.2, 57.8, 59.0, 59.5)));
  CRDS.forEach(([f, x, z], k) => ST2(f, x, z, (tt, q) => toP([q.x, q.z], [4.0, 10.4]), W_(4.0, 100), 50.0 + k, tt => crdEx(tt, 50 + k)));
  CRDW.forEach(([f, x, z], k) => { const w = [[0, 4.0, [[7.9, 11.3]]], [4.0, 5.6, [[7.9, 11.3], [x, z]]], [5.6, 100, [[x, z]]]]; CHK('cw7' + k, w);
    actU(f, pth(w), { show: W_(4.0, 100), sp: 8, ph: 54.0 + k, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.4]), ex: tt => crdEx(tt, 54 + k) }); });
  // ---- the three gifts that are brought to the tent of meeting (17:3-5): the ox from the far west, the lamb from the west, the goat from the east; each giver leads it by a rope (-12.5) and lays a hand on its head (12.7-14.2); at 14.5 the gifts are taken away
  const gift = (gf, kind, sd, asc, a0, am, a1, g0, gm, g1, face1, ph) => {
    const an = addAn(mkAn(kind, sd), [[0, a0[0], a0[1], 'L'], [10.3, a0[0], a0[1], 'L'], [11.4, am[0], am[1], 'L'], [12.5, a1[0], a1[1], 'L'], [100, a1[0], a1[1], 'L']], { sc: asc, show: W_(4.0, 14.5) });
    const w = [[0, 10.3, [g0]], [10.3, 12.5, [g0, gm, g1]], [12.5, 100, [g1]]]; CHK('gf' + ph, w);
    actU(gf, pth(w), { show: W_(4.0, 14.5), sp: 8, ph, face: (tt, p) => p.mv ? null : tt < 10.3 ? toP([p.x, p.z], a0) : toP([p.x, p.z], face1),
      ex: tt => q9ex(tt, ph, aOne(.5 * ON(tt, 4.3, 4.8, 12.2, 12.5)), aOne(1.0 * ON(tt, 12.7, 13.1, 13.9, 14.2))) });
    return an; };
  const OXG = HB[0], LMG = WIV[2], GTG = HB[1];
  const OXA = gift(OXG, 'ox', 17201, .5, [1.25, 11.2], [2.2, 10.9], [3.2, 10.5], [1.72, 11.05], [2.7, 10.95], [3.55, 10.66], [3.48, 10.4], 40.1);
  const LMA = gift(LMG, 'sh', 17202, .42, [2.45, 11.6], [3.2, 11.4], [3.85, 11.1], [2.9, 11.45], [3.5, 11.35], [4.0, 11.28], [4.05, 11.0], 40.8);
  const GTA = gift(GTG, 'go', 17203, .46, [5.95, 11.65], [5.4, 11.1], [4.9, 10.6], [5.5, 11.55], [5.05, 11.0], [4.72, 10.7], [4.73, 10.43], 41.5);
  // ---- the man who leads a goat to the post of the goat demons and turns back (22.2-25.6)
  const MAN2 = PROPT(17101, { pants: '#d4c8a8', top: '#7a6a4a', skin: '#a8714a', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#6a4a2a' }, .45);
  { const w = [[0, 22.2, [[.8, 11.55]]], [22.2, 23.7, [[.8, 11.55], [-1.25, 11.15]]], [23.7, 24.3, [[-1.25, 11.15]]], [24.3, 25.6, [[-1.25, 11.15], [-.2, 11.35]]], [25.6, 100, [[-.2, 11.35]]]]; CHK('m27', w);
    actU(MAN2, pth(w), { show: W_(22.2, 25.6), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [-1.9, 11.3]), ex: tt => q9ex(tt, 31, aOne(.6 * ON(tt, 22.3, 22.6, 25.2, 25.55)), lbk(.1 * ON(tt, 23.8, 24.1, 24.4, 24.7))) }); }
  const GT2 = addAn(mkGoatB(17102), [[0, 1.25, 11.5, 'L'], [22.2, 1.25, 11.5, 'L'], [23.7, -.8, 11.2, 'L'], [24.3, -.8, 11.2, 'L'], [25.6, .3, 11.4, 'L'], [100, .3, 11.4, 'L']], { sc: .55, show: W_(22.2, 25.6) });
  // ---- three generations walk to the altar (27.5-30.0): the grandfather, the father and the child
  const GF = PROPT(17110, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);
  { const A3 = [6.4, 12.15], B3 = [5.05, 11.1], of = (p, dx, dz) => [p[0] + dx, p[1] + dz];
    [[GF, 0, 0, 36.1], [HB[6], .32, .1, 36.2], [KID[4], .16, .3, 36.3]].forEach(([f, dx, dz, ph]) => { const a = of(A3, dx, dz), b = of(B3, dx, dz), w = [[0, 27.5, [a]], [27.5, 29.3, [a, b]], [29.3, 100, [b]]]; CHK('gen' + ph, w);
      actU(f, pth(w), { show: W_(27.5, 30.0), sp: 8, ph, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.4]), ex: tt => q9ex(tt, ph, aF(.3 * ON(tt, 29.4, 29.8, 30.0, 30.1))) }); }); }
  // ---- the Israelite and the foreigner stand together (30.0-32.9)
  const FRG = PROPT(17111, { pants: '#d0c4a4', top: '#5a6a7a', skin: '#8a5a3a', hair: '#1a1008', beard: '#1a1008', cloth: '#9a5a3a', sash: '#3a2a1a' }, .44);
  ST2(HB[2], 5.6, 11.8, (tt, q) => toP([q.x, q.z], [4.0, 10.4]), W_(30.0, 32.9), 32.1, tt => q9ex(tt, 32, aF(.35 * ON(tt, 30.2, 30.7, 32.5, 32.9))));
  ST2(FRG, 6.1, 11.8, (tt, q) => toP([q.x, q.z], [4.0, 10.4]), W_(30.0, 32.9), 32.4, tt => q9ex(tt, 32.4, aF(.35 * ON(tt, 31.0, 31.5, 32.5, 32.9))));
  // ---- the lone man sits apart at his small fire (32.9-36.6), his face to the fire; the people of the camp stand far from him
  ST2(HB[4], 9.4, 10.05, (tt, q) => toP([q.x, q.z], [9.0, 10.1]), W_(32.9, 36.6), 34.1, tt => q9ex(tt, 34, sit(.9), lean(.08 * ON(tt, 34.0, 34.6, 35.6, 36.3))));
  // ---- the second lamb (36.6-41.1): its giver lays his hand on its head (37.0-40.9); the blood of the lamb is thrown by the second and the third son (41.35, 41.6)
  const LAMB2 = addAn(mkAn('sh', 17140), [[0, 4.62, 10.55, 'L'], [100, 4.62, 10.55, 'L']], { sc: .42, hd: -2.26, show: W_(36.6, 41.1) });
  { const w = [[0, 43.0, [[4.82, 10.3]]], [43.0, 44.4, [[4.95, 10.9], [5.45, 11.7], [5.75, 12.25]]], [44.4, 100, [[5.75, 12.25]]]]; CHK('l2g', w);
    actU(HB[5], pth(w), { show: t => (t >= 36.6 && t < 41.1) || (t >= 43.0 && t < 44.4), sp: 8, ph: 22.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.47, 10.4]), ex: tt => q9ex(tt, 22, aOne(1.0 * ON(tt, 37.0, 37.4, 40.5, 40.9)), aF(.3 * ON(tt, 43.2, 43.6, 44.2, 44.4))) }); }
  { const w = [[0, 43.0, [[5.25, 10.7]]], [43.0, 44.4, [[5.25, 10.7], [5.8, 11.6], [6.05, 12.1]]], [44.4, 100, [[6.05, 12.1]]]]; CHK('l2w', w);
    actU(WIV[3], pth(w), { show: W_(43.0, 44.4), sp: 8, ph: 23.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], ALT), ex: tt => q9ex(tt, 23) }); }
  { const w = [[0, 43.0, [[5.15, 11.05]]], [43.0, 44.4, [[5.15, 11.05], [5.6, 11.9], [5.85, 12.4]]], [44.4, 100, [[5.85, 12.4]]]]; CHK('l2c', w);
    actU(KID[2], pth(w), { show: W_(43.0, 44.4), sp: 8, ph: 24.2, face: (tt, p) => p.mv ? null : toP([p.x, p.z], ALT), ex: tt => q9ex(tt, 24) }); }
  // ---- the hunter (44.4-51.4): he walks to the gazelle he has caught (44.4-46.0), lifts a partridge (46.4-49.4), kneels and pours out the blood (47.9-49.4), covers it with earth (49.6-51.0); no killing is shown
  const HUN = PROPT(17120, { pants: '#a8946a', top: '#6a4a2e', skin: '#9a6a44', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#4a3220' }, .45);
  HUN.group.add(qvM); qvM.visible = true; qvM.position.set(.02, 1.0, -.2); qvM.rotation.set(.2, 0, .55); qvM.scale.setScalar(1.6);
  { const w = [[0, 44.4, [[-.4, 10.9]]], [44.4, 46.0, [[-.4, 10.9], [-1.6, 10.75], [-2.6, 10.55]]], [46.0, 100, [[-2.6, 10.55]]]]; CHK('hun', w);
    actU(HUN, pth(w), { show: W_(44.4, 51.4), sp: 8, ph: 33.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [-3.05, 10.4]),
      ex: tt => q9ex(tt, 33, aR(.9 * ON(tt, 46.4, 46.7, 49.3, 49.6)), aL(.8 * ON(tt, 48.1, 48.35, 49.4, 49.7)), sit(.8 * ON(tt, 47.9, 48.3, 50.8, 51.2)), lean(.25 * ON(tt, 48.1, 48.5, 50.6, 51.0)), aCar(.7 * ON(tt, 49.8, 50.0, 50.8, 51.1))) }); }
  const GAZ = addAn(mkGaz(17121), [[0, -3.15, 10.35, 'L'], [100, -3.15, 10.35, 'L']], { sc: .6, hd: .5, lie: () => 1, show: W_(44.4, 51.4) });
  // ---- the child lets a dove go (51.4-): the child holds it in cupped hands (51.4-54.0), it is let go at 54.0 and circles over the camp until the end; the child looks up
  ST2(KID[3], .7, 11.2, (tt, q) => -.3, W_(51.4, 100), 35.2, tt => q9ex(tt, 35, aF(.9 * ON(tt, 51.5, 51.9, 53.7, 54.1)), aUpB(.5 * ON(tt, 53.85, 54.1, 54.4, 54.9)), lbk(.5 * ON(tt, 54.3, 54.8, 62.0, 62.9))));
  const dvY0 = hC(.7, 11.2) + .3;
  const hold107 = t => {
    // the bowls of the blood in the hands of Aaron's sons
    BW7.forEach((iv, k) => { const on = iv.some(([s, e]) => t >= s && t < e) && SN[k].group.visible; if (on) { const m = midH(SN[k]); qBw3[k].position.set(m.x, m.y + .02, m.z); } qBw3[k].visible = on; });
    // the drops of the blood from the bowl to the side of the altar (west, east, north, south), four drops for each throwing
    THR7.forEach(([p, fc, t0], e) => { const FT = [[-.19, 0], [.19, 0], [0, -.19], [0, .19]][fc], ax = fc < 2;
      for (let k = 0; k < 4; k++) { const d = qDrp[e * 4 + k], u = (t - (t0 + .07 * k)) / .32, ok = u > 0 && u < 1 && SN[p].group.visible; d.visible = ok; if (!ok) continue; const m = midH(SN[p]), sp = (k - 1.5) * .06;
        d.position.set(lerp(m.x, qAX + FT[0] + (ax ? 0 : sp), u), lerp(m.y, qALy + .14 + .02 * k, u) + .16 * Math.sin(Math.PI * u), lerp(m.z, qAZ + FT[1] + (ax ? sp : 0), u)); } });
    // the platter of the first son with the fat (17:6)
    { const iv = PL7.findIndex(([s, e]) => t >= s && t < e), on = iv >= 0 && SN[0].group.visible; qPl.visible = on; qPKd.visible = false;
      if (on) { const m = midH(SN[0]), s = PL7[iv][0]; qPl.position.set(m.x, m.y + .02, m.z); qPFt.visible = t >= s + .5 && t < PLP7[iv]; qPFt.scale.setScalar(qn(smooth(s + .5, s + .9, t) * qPop(t, s + .5, .35))); } }
    // the ropes of the three gifts (-12.6) and of the goat of the man at the post (22.2-25.6): the rope runs from the hand of the leader to the head of the animal
    { const rp = [[0, OXG, OXA, .3, .26, t < 12.6], [0, MAN2, GT2, .24, .24, t >= 22.2 && t < 25.6], [1, LMG, LMA, .22, .2, t < 12.6], [2, GTG, GTA, .24, .22, t < 12.6]];
      [0, 1, 2].forEach(k => { const e = rp.find(r => r[0] === k && r[5] && r[1].group.visible && r[2].s.group.visible); if (e) ropeTo(qRope[k], handW(e[1], 1), anPos(e[2], t, e[3], e[4]), true); else qRope[k].visible = false; }); }
    // the bow of the hunter in his hand (44.4-47.9), then on the ground; the partridge in his hand (46.4-49.4), then on the ground
    carry(HUN, 1, bowM, t >= 44.4 && t < 47.9, 0, .02, 0, 0, 1.4);
    if (HUN.group.visible && t >= 47.9) { bowM.position.set(-2.3, hC(-2.3, 10.8) + .012, 10.8); bowM.rotation.set(0, .4, Math.PI / 2); bowM.scale.setScalar(1.0); bowM.visible = true; }
    carry(HUN, 0, brdP, t >= 46.4 && t < 49.4, 0, .02, 0, 0, .85);
    if (HUN.group.visible && t >= 49.4) { brdP.position.set(-2.8, hC(-2.8, 10.65) + .03, 10.65); brdP.rotation.set(0, .8, 0); brdP.scale.setScalar(.85); brdP.visible = true; }
    // the drops of blood from the hunter's hand (48.3-49.3) fall on the ground and make a dark patch; the earth is pushed over it (49.8-50.9)
    { const hp = V3(-2.95, hC(-2.95, 10.42) + .008, 10.42), hv = HUN.group.visible;
      for (let i = 0; i < 6; i++) { const m = hdr[i], u = (t - (48.3 + .13 * i)) / .3, on = hv && u > 0 && u < 1; m.visible = on; if (on) { const h = handW(HUN, 1, -.43); m.position.set(lerp(h.x, hp.x + .02 * (i % 3 - 1), u), lerp(h.y, hp.y + .01, u * u), lerp(h.z, hp.z + .02 * (i % 2 - .5), u)); } }
      const pk = smooth(48.55, 49.4, t); ptch.visible = hv && t >= 48.55 && t < 50.9; ptch.position.copy(hp); ptch.scale.set(.02 + .05 * pk, .02 + .05 * pk, 1);
      const ms = hv && t >= 49.3 && t < 51.4, sl = smooth(50.0, 50.9, t); mound.visible = ms;
      if (ms) { mound.position.set(lerp(-2.75, -2.95, sl), hC(-2.8, 10.35) + .004, lerp(10.3, 10.42, sl)); mound.scale.setScalar(smooth(49.3, 49.7, t) * (1 - .3 * sl)); }
      for (let i = 0; i < 12; i++) { const m = snd[i], u = (t - (49.85 + .07 * i)) / .3, on = hv && u > 0 && u < 1; m.visible = on; if (on) m.position.set(lerp(-2.75, hp.x + .04 * Math.cos(i * 2.1), u), hp.y + .02 + .07 * Math.sin(Math.PI * u), lerp(10.3, hp.z + .04 * Math.sin(i * 2.1), u)); } }
    // the dove: held in the cupped hands of the child (51.4-54.0), then it climbs and circles over the camp (54.0-62.9)
    { const kv = KID[3].group.visible, held = kv && t >= 51.4 && t < 54.0, fly = kv && t >= 54.0; dove.group.visible = held || fly;
      if (held) { const m = midH(KID[3]); dove.group.position.set(m.x, m.y + .06, m.z); dove.group.rotation.set(0, KID[3].group.rotation.y - Math.PI / 2 + .4, 0); dove.group.scale.setScalar(.36); dove.wings[0].rotation.x = .5 + .05 * Math.sin(t * 3); dove.wings[1].rotation.x = -.5 - .05 * Math.sin(t * 3); }
      if (fly) { const u = t - 54.0, a = 2.54 + .55 * u, R = 1.94 - .24 * smooth(0, 6, u), cx = 2.3, cz = 10.1, x = cx + R * Math.cos(a), z = cz + R * Math.sin(a), y = lerp(dvY0, hC(x, z) + 1.35, smooth(0, 1.6, u)) + .05 * Math.sin(2.1 * u);
        dove.group.position.set(x, y, z); dove.group.rotation.set(0, Math.atan2(-Math.cos(a), -Math.sin(a)), -.2, 'YXZ'); dove.group.scale.setScalar(.5); const f = .65 * Math.sin(t * 44); dove.wings[0].rotation.x = f; dove.wings[1].rotation.x = -f; } }
  };
  const post107 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });   // (Aaron and his sons wear the garments of the priests)
    hold107(t);
  };
'''
NEW = NEW.replace('__HELP__', HELP.lstrip()).replace('__GOATB__', GOATB.lstrip())
open(T + 'acts107.js', 'w').write('\n'.join(HDR + pre) + '\n' + NEW)
print('acts107.js', len(pre) + len(NEW.split('\n')))
