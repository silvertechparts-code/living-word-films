  // ================================ the acts (Exodus 18)
  const HS_ = 0;
  const K = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  const aHug = k => k > .001 ? { a0x: -1.55 * k, a1x: -1.55 * k, a0z: -.3 * k, a1z: .3 * k } : {};          // both arms forward: the embrace (18:7)
  const aEat = (tt, k) => k > .001 ? { a1x: (-1.0 + .4 * Math.sin(tt * 2.3)) * k, a0x: -.35 * k } : {};     // a hand now and then to the mouth: the meal (18:12)
  // ---- the people of the camp: the same thirty-one as in Episodes 60 to 67
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, ELD = [20, 23, 26], ORD = CROWD.map((f, i) => (i * 7) % 31);
  const TA = 22.35, TM = 24.59, TD2 = 27.34;                  // the cuts at which the people are moved: to the altar, to the meal, to the second day
  const kSit = tt => ON(tt, TM + .05, TM + .4, 43.4, 44.2);   // Moses sits at the meal and then on his seat, until he stands to listen
  const MALT = [10.5, 7.5], AALT = [10.45, 6.3], JALT = [9.4, 6.9], LAMBP = [9.95, 7.55], ELALT = [[8.95, 6.35], [8.9, 7.45], [8.55, 6.9]];
  const SJ = [AWN[0], AWN[1] - .42], SMO = [AWN[0] + .42, AWN[1] - .42], SAA = [AWN[0] - .42, AWN[1] - .42], SEL = [[AWN[0] - .74, AWN[1]], [AWN[0] + .74, AWN[1]], [AWN[0] - .46, AWN[1] + .44]];
  const MSTAND = [8.45, 6.55], JADV = JD2;
  const QX = k => 7.75 - .27 * k, QZ = k => 6.2 + .04 * Math.sin(k * 1.9), slotP = k => [QX(k), QZ(k)];
  // the line of the people before Moses (18:13): first the eight who are served and leave, then the fourteen who stay; the leaders LD are chosen from among them (18:21)
  const DEP = [28.3, 29.5, 31.0, 33.2, 35.6, 37.7, 39.9, 41.9];
  const QO = [9, 11, 13, 15, 17, 19, 28, 5, 18, 10, 21, 22, 12, 24, 25, 14, 27, 29, 16, 30, 6, 7];
  const LD = [10, 12, 14, 16], LSTEP = [46.2, 47.0, 47.8, 48.6], LSTAFF = [46.7, 47.5, 48.3, 49.1], XC = [6.4, 5.2, 4.0, 2.8];
  const QM = {}; QO.forEach((c, m) => { QM[c] = m; });
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const HOME2 = CROWD.map((f, i) => { const [tx, tz] = CTE[(i + 4) % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, p = ((i * 3) % 5 - 2) * .16; return [tx + ux * 1.1 - uz * p, tz + uz * 1.1 + ux * p]; });
  // ---- Moses (18:7-24)
  const MOR = route(0, MOSP).wait(9.0).go(1.55, [5.2, 6.6]).go(1.55, [7.0, 6.75]).go(1.55, MM).wait(TA).go(1000, MALT).wait(TM).go(1000, SMO).wait(TD2).go(1000, SEAT).wait(43.5).go(.6, MSTAND);
  act(MO, MOR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 9.0 ? faceTo(MOSP, [CAMP[0], CAMP[1] + .5]) : tt < TA ? faceTo(MM, MJ) : tt < TM ? faceTo(MALT, ALT) : tt < TD2 ? faceTo(SMO, AWN) : tt < 31.0 ? faceTo(SEAT, [SEAT[0] - 1, SEAT[1] + .1]) : tt < 43.5 ? faceTo(SEAT, JD2) : tt < 58.2 ? faceTo(MSTAND, JD2) : faceTo(MSTAND, [4.6, 6.7]),
    y: tt => -.14 * kSit(tt), ex: tt => { const e = mixA({ lx: .02 * Math.sin(tt * 1.2) + .55 * ON(tt, 11.9, 12.3, 12.9, 13.3) },
      aF(.3 * ON(tt, 0.5, 1.2, 3.0, 3.8)), aHug(.9 * ON(tt, 13.2, 13.5, 14.2, 14.7)), aO(.5 * ON(tt, 14.6, 15.0, 15.6, 16.0)), aP(.5 * ON(tt, 16.0, 16.3, 16.6, 17.0)), aF(.3 * ON(tt, 17.6, 18.0, 21.8, 22.3)),
      aF(.4 * ON(tt, 22.5, 22.9, 24.2, 24.55)), aEat(tt, .8 * ON(tt, 25.2, 25.6, 26.9, 27.2)), aO(.4 * ON(tt, 28.0, 28.5, 29.3, 29.8)), aO(.55 * ON(tt, 35.6, 36.0, 38.8, 39.3)), aF(.3 * ON(tt, 40.5, 41.0, 43.0, 43.4)),
      aF(.3 * ON(tt, 44.6, 45.0, 52.0, 52.6)), aP(.6 * ON(tt, 58.4, 58.9, 59.6, 60.1))); return kSit(tt) > .001 ? { ...e, lx: (e.lx || 0) + .12 * kSit(tt) } : e; } });
  // ---- Aaron (18:12): at the altar and at the meal
  const AAR = route(0, AARP).wait(TA).go(1000, AALT).wait(TM).go(1000, SAA);
  act(AA, AAR.keys, { show: W_(0, TD2), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 11.0 ? faceTo(AARP, [AARP[0] + 1, AARP[1] - .6]) : tt < TA ? faceTo(AARP, MM) : tt < TM ? faceTo(AALT, ALT) : faceTo(SAA, AWN), y: tt => -.14 * ON(tt, TM + .05, TM + .4, 99, 100),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 1) }, aO(.3 * ON(tt, 1.0, 1.6, 3.0, 3.6)), aF(.3 * ON(tt, 22.5, 22.9, 24.2, 24.55)), aEat(tt, .7 * ON(tt, 25.4, 25.8, 26.7, 27.2))) });
  // ---- Jethro (18:1-24): on the hill, down to the camp, the meeting, the rejoicing, the sacrifice, the meal, the day of judging, the advice
  const JER = route(0, HILLP).wait(5.9).go(.7, [10.4, 5.7]).go(.7, [9.4, 6.3]).go(.7, [8.8, 6.65]).go(.7, MJ).wait(TA).go(1000, JALT).wait(TM).go(1000, SJ).wait(TD2).go(1000, JD2);
  act(JETH, JER.keys, { show: W_(0, 60.7), sp: 8.2, face: (tt, p) => p.mv ? null : tt < 5.9 ? faceTo(HILLP, [6.0, 8.0]) : tt < TA ? faceTo(MJ, MM) : tt < TM ? faceTo(JALT, ALT) : tt < TD2 ? faceTo(SJ, AWN) : tt < 31.0 ? faceTo(JD2, [JD2[0] - 1, JD2[1] - .5]) : tt < 45.8 ? faceTo(JD2, SEAT) + .3 * Math.sin(tt * 5.5) * ON(tt, 41.9, 42.2, 43.1, 43.4) : tt < 52.9 ? faceTo(JD2, [JD2[0] - 1, JD2[1] - .35]) : faceTo(JD2, MSTAND),
    y: tt => -.14 * ON(tt, TM + .05, TM + .4, TD2 + .02, TD2 + .06),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3) + .1 * ON(tt, TM + .05, TM + .4, TD2 + .02, TD2 + .06) },
      aF(.4 * ON(tt, 4.2, 4.8, 5.6, 5.9)), aO(.5 * ON(tt, 12.4, 13.0, 13.2, 13.5)), aHug(.9 * ON(tt, 13.2, 13.5, 14.2, 14.7)), aF(.3 * ON(tt, 14.6, 15.0, 17.2, 17.6)), aO(.6 * ON(tt, 17.6, 18.1, 19.0, 19.5)), aU(.85 * ON(tt, 19.4, 20.0, 21.7, 22.3)),
      aU(.6 * ON(tt, 22.6, 23.1, 24.0, 24.5)), aEat(tt, .8 * ON(tt, 25.0, 25.4, 26.9, 27.2)), aF(.35 * ON(tt, 27.6, 28.2, 31.0, 31.4)), aO(.5 * ON(tt, 31.8, 32.3, 33.4, 33.9)), aO(.6 * ON(tt, 40.3, 40.8, 42.0, 42.4)), aD(.4 * ON(tt, 42.0, 42.4, 43.2, 43.6)),
      aP(.6 * ON(tt, 44.5, 45.0, 45.6, 45.9)), aP(.7 * ON(tt, 46.0, 46.5, 48.4, 48.8)), aO(.6 * ON(tt, 49.0, 49.5, 52.0, 52.6)), aO(.5 * ON(tt, 53.0, 53.5, 56.0, 56.6)), aF(.3 * ON(tt, 57.0, 57.5, 59.8, 60.6))) });
  // ---- Zipporah, her two sons and the donkey (18:5-6): they come down the hill behind Jethro
  const FZ = [[9.15, 7.55], [8.78, 7.98], [9.5, 7.95]], FDK = [10.05, 8.4];
  const FZ2 = [[3.7, 8.0], [3.35, 8.35], [4.1, 8.4]], FDK2 = [3.0, 8.9];   // after the meal the family goes back to the camp and watches from there
  { const r = route(0, [12.1, 4.5]).wait(6.3).go(.72, [10.9, 5.5]).go(.72, [9.9, 6.6]).go(.72, FZ[0]).wait(TD2).go(1000, FZ2[0]);
    act(ZIP, r.keys, { show: W_(6.2, 60.7), sp: 8, face: (tt, p) => p.mv ? null : tt < TD2 ? faceTo(FZ[0], MM) : faceTo(FZ2[0], [FZ2[0][0] + 1, FZ2[0][1] - .8]), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 2) }, aF(.3 * ON(tt, 12.6, 13.2, 22.0, 22.6)), aO(.4 * ON(tt, 17.8, 18.4, 19.0, 19.5))) });
    [[[12.4, 4.9], [11.1, 5.3], [10.1, 6.3], FZ[1]], [[11.9, 4.2], [10.9, 5.0], [10.0, 6.0], FZ[2]]].forEach((P, k) => { const q = route(0, P[0]).wait(6.4 + .15 * k).go(.75, P[1]).go(.75, P[2]).go(.75, P[3]).wait(TD2).go(1000, FZ2[k + 1]);
      act(SON[k], q.keys, { show: W_(6.2, 60.7), sp: 13, face: (tt, p) => p.mv ? null : tt < TD2 ? faceTo(P[3], k ? MM : MJ) : faceTo(FZ2[k + 1], [FZ2[k + 1][0] + 1, FZ2[k + 1][1] - .8]), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.7 + k) }) }); });
    DKR.push({ d: dnk[0], keys: route(0, [12.6, 4.7]).wait(6.4).go(.65, [11.3, 5.6]).go(.65, [10.4, 6.8]).go(.65, FDK).wait(TD2).go(1000, FDK2).keys, show: W_(6.2, 60.7) }); }
  // ---- the lamb of the sacrifice (18:12)
  addAn(makeSheep(rng(6805)), [[0, LAMBP[0], LAMBP[1], 'L']], { sc: .46, show: W_(21.8, TM), hd: faceTo(LAMBP, ALT) });
  // ---- every one of the people has a route: at the tents, the altar and the meal for the elders, the line before Moses, the clusters of the leaders (18:21-22)
  const tAr = [], CROWD_KEYS = [];
  CROWD.forEach((f, i) => {
    const kid = KID.includes(f), v = (kid ? 1.0 : .95) + ((i * 3) % 5) * .02, m = QM[i] ?? -1, ei = ELD.indexOf(i), li = LD.indexOf(i), rt = route(0, HOME[i]);
    let role = 'idle', ci = -1, mem = -1;
    if (ei >= 0) rt.wait(TA).go(1000, ELALT[ei]).wait(TM).go(1000, SEL[ei]).wait(TD2).go(1000, HOME2[i]);
    else if (m >= 0) { rt.wait(TD2).go(1000, slotP(m)); role = 'q';
      for (let j = 0; j < Math.min(m, 8); j++) rt.wait(DEP[j] + .12).go(.55, slotP(m - j - 1));
      if (m < 8) { role = 'served'; rt.wait(DEP[m] + .25).go(1.1, [QX(0) - .35, QZ(0) + .5]).go(1.2, HOME2[i]); }
      else if (li >= 0) { role = 'leader'; ci = li; rt.wait(LSTEP[li]).go(.7, [QX(m - 8), QZ(m - 8) + .5]).wait(49.8 + .15 * li).go(.9, [XC[li], 6.75]); }
      else if (m === 8) role = 'hard1';
      else if (m === 21) { role = 'hard2'; rt.wait(50.4).go(.9, slotP(1)); }
      else { role = 'member'; mem = [10, 11, 13, 14, 16, 17, 19, 20].indexOf(m); ci = mem >> 1; rt.wait(50.1 + .1 * mem).go(.95, [XC[ci] + (mem % 2 ? .34 : -.34), 6.25]); } }
    CROWD_KEYS[i] = rt.keys;
    const fc = (tt, p) => { if (p.mv) return null;
      if (ei >= 0) return tt < TA ? faceTo([p.x, p.z], MM) : tt < TM ? faceTo([p.x, p.z], ALT) : tt < TD2 ? faceTo([p.x, p.z], AWN) : faceTo([p.x, p.z], [9.0, 8.0]);
      if (m < 0) return tt < TD2 ? faceTo([p.x, p.z], MM) + .05 * Math.sin(tt * .7 + i) : faceTo([p.x, p.z], [8.0, 6.4]) + .05 * Math.sin(tt * .8 + i);
      if (tt < TD2) return faceTo([p.x, p.z], MM) + .05 * Math.sin(tt * .7 + i);
      if (role === 'leader' && tt > 50.2) return faceTo([p.x, p.z], [p.x, p.z - 1]);
      if (role === 'member' && tt > 50.9) return faceTo([p.x, p.z], [p.x, p.z + 1]);
      return faceTo([p.x, p.z], [p.x + 1, p.z]) + .05 * Math.sin(tt * .9 + i); };
    const sitK = tt => ei >= 0 ? ON(tt, TM + .05, TM + .4, TD2 + .02, TD2 + .06) : 0;
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + .12 * sitK(tt) },
      aEat(tt, ei >= 0 ? .7 * ON(tt, 25.3 + .1 * ei, 25.8, 26.9, 27.2) : 0),
      (i % 3 === 0) ? aO(.4 * ON(tt, 1.0 + .1 * (i % 5), 1.8, 4.6, 5.4)) : {}, (i % 2) ? aP(.5 * ON(tt, 9.0 + .06 * (i % 6), 9.8, 11.4, 12.4)) : aO(.5 * ON(tt, 9.2 + .06 * (i % 5), 10.0, 11.4, 12.4)),
      (i % 2) ? aO(.5 * ON(tt, 14.8 + .1 * (i % 6), 15.6, 17.0, 17.6)) : {}, (i % 3 === 1) ? aU(.5 * ON(tt, 19.6 + .06 * (i % 5), 20.2, 21.5, 22.1)) : {},
      role === 'served' ? aO(.55 * ON(tt, DEP[m] - 1.1, DEP[m] - .6, DEP[m] - .1, DEP[m] + .3)) : {},
      role === 'hard1' ? aO(.5 * ON(tt, 56.6, 57.0, 58.0, 58.4)) : {},
      role === 'leader' ? aO(.5 * ON(tt, 51.0, 51.4, 52.4, 52.8)) : {}, role === 'leader' ? aD(.3 * ON(tt, 46.0, 46.4, 48.9, 49.3)) : {},
      role === 'member' ? aO(.55 * ON(tt, 52.6 + .1 * (mem % 4), 53.0 + .1 * (mem % 4), 55.2, 55.6)) : {});
    act(f, rt.keys, { show: W_(0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: fc, y: tt => -.14 * sitK(tt), ex: exf });
  });
