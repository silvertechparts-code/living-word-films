  // ================================ the acts (Exodus 17)
  const HS_ = 0;
  const K = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  const aUH = k => k > .001 ? { a0x: -2.75 * k, a1x: -2.75 * k, a0z: -.4 * k, a1z: .4 * k } : {};       // both arms raised and spread: the hands held up on the hill
  const aHA = k => k > .001 ? { a0x: -2.45 * k, a0z: -.5 * k } : {};                                    // Aaron holds up the hand of Moses on his left with his own right arm
  const aHH = k => k > .001 ? { a1x: -2.45 * k, a1z: .5 * k } : {};                                     // Hur holds up the hand on the other side with his left arm
  // ---- the people of the camp: the same thirty-one as in Episodes 60 to 66
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, POTID = [5, 6, 7, 8, 21, 24];
  const ORD = CROWD.map((f, i) => (i * 7) % 31);
  const MEN = [9, 10, 11, 12, 13, 14, 15, 16, 18, 19], ELD = [20, 23, 26], ELPOS = [[6.55, 4.55], [5.95, 5.05], [6.95, 4.15]];   // the men Joshua chooses; the elders who go with Moses (17:5-6)
  const WEST = CROWD.map((f, i) => [-3.4 + ((i * 5) % 7) * .22, 8.2 + ((i * 3) % 6) * .26]);
  // ---- the assembly in front of Moses (17:2-3): four arcs facing north, in the camp
  const ROW0 = [2, 5, 17, 0, 22, 3], REST = CROWD.map((f, i) => i).filter(i => !ROW0.includes(i)), ROWS = [ROW0, REST.slice(0, 8), REST.slice(8, 17), REST.slice(17)];
  const AS = [], AS2 = [], SE = [], SC = [6.1, 3.95];
  ROWS.forEach((row, r) => { const R = [1.1, 1.55, 2.0, 2.45][r], R2 = [1.15, 1.6, 2.05, 2.5][r], n = row.length, sp = [100, 112, 116, 116][r] / (n - 1);
    row.forEach((i, k) => { const a = ((k - (n - 1) / 2) * sp) * Math.PI / 180, a2 = (10 + (k / (n - 1)) * 115) * Math.PI / 180;
      AS[i] = [MOSP[0] + R * Math.sin(a) + ((i * 5) % 3 - 1) * .04, MOSP[1] + R * Math.cos(a) + ((i * 3) % 4 - 1.5) * .03];
      AS2[i] = [MOSP[0] + .8 * (AS[i][0] - MOSP[0]), MOSP[1] + .8 * (AS[i][1] - MOSP[1])];
      SE[i] = [SC[0] + R2 * Math.cos(a2) + ((i * 5) % 3 - 1) * .05, SC[1] + R2 * Math.sin(a2) + ((i * 3) % 4 - 1.5) * .04]; }); });
  // the places round the pool (17:6): they drink where the water lies
  const DR = CROWD.map((f, i) => { let a = (i * 2.399) % 6.283; const R = 1.75 + .12 * (i % 3); let x = PC[0] + R * 1.08 * Math.cos(a), z = PC[1] + R * Math.sin(a); if (x < 5.6) { a = Math.PI - a; x = PC[0] + R * 1.08 * Math.cos(a); z = PC[1] + R * Math.sin(a); } return [x, z]; });
  // the places at the tents
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const HOME2 = CROWD.map((f, i) => { const [tx, tz] = CTE[(i + 4) % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, p = ((i * 3) % 5 - 2) * .16; return [tx + ux * 1.1 - uz * p, tz + uz * 1.1 + ux * p]; });
  // ---- the battle (17:8-13): Israel's men on the west of the line, the raiders on the east; the line moves with the hands of Moses
  const BI = MEN.map((m, k) => [7.45 + .05 * (k % 3), 6.9 + .3 * k]);                                   // the line of Israel
  const SHF = [[0, 0], [38.3, .8], [41.3, -.4], [44.6, .2], [48.4, .9]];                              // how far the line has moved (east is positive): hands up, hands down, tired, held up
  const AL = BI.map(([x, z]) => [x + .6, z]), RS = BI.map((p, j) => [11.5 - .2 * (j % 3), 7.7 + .1 * j]);
  const shifted = (P, s) => [P[0] + s, P[1]];
  const FH = MEN.map((m, k) => [9.1 + .5 * Math.cos(k * .63), 6.9 + .45 * Math.sin(k * .63)]);          // the men at the foot of the hill, at the altar
  const MP = MEN.map((m, k) => [6.9 + 1.0 * Math.cos(k * .628), 5.2 + .7 * Math.sin(k * .628)]);        // where Joshua's men gather round him
  const JP = [6.75, 4.35], JL = [7.3, 8.1], AHP = [11.0, 6.22], HHP = [10.4, 5.58];
  // ---- Moses (17:2-16)
  const mFace = tt => faceTo(MOSP, [CAMP[0], CAMP[1] + .5]);
  const hU = tt => K(tt, [[37.3, 0], [38.1, .95], [41.1, .95], [42.2, .2], [43.8, .2], [44.5, .62], [45.9, .35], [47.2, .2], [48.4, .95], [55.3, .95], [56.1, .12], [57.2, .12], [57.9, .9]]);
  const kS = tt => ON(tt, 46.7, 47.3, 55.3, 55.9);
  const MOR = route(0, MOSP).wait(13.0).go(1.2, [4.45, 6.3]).go(1.2, [5.1, 4.8]).go(1.2, ROCKF).wait(32.1).go(1.2, [7.5, 4.6]).go(1.2, [9.2, 5.5]).go(1.2, [10.0, 5.9]).go(1.2, MH).wait(55.5).go(.9, [11.25, 5.35]);
  act(MO, MOR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 13.0 ? mFace(tt) : tt < 22.8 ? faceTo(ROCKF, [ROCK[0] + .6, ROCK[1]]) : tt < 26.3 ? faceTo(ROCKF, PC) : tt < 32.1 ? faceTo(ROCKF, JP) : tt < 55.5 ? faceTo(MH, BAT) : faceTo([11.25, 5.35], ALT),
    y: tt => -.13 * kS(tt), ex: tt => { const u = hU(tt) + (hU(tt) > .1 && hU(tt) < .7 ? .03 * Math.sin(tt * 16) : 0), e = mixA({ lx: .02 * Math.sin(tt * 1.2) },
      aF(.3 * ON(tt, 0.2, 1.0, 2.6, 3.4)), aO(.45 * ON(tt, 4.6, 5.4, 6.4, 7.0)), aU(.72 * ON(tt, 7.5, 8.2, 8.9, 9.6)), aO(.5 * ON(tt, 9.7, 10.4, 11.8, 12.5)), aF(.3 * ON(tt, 12.7, 13.4, 13.8, 14.4)),
      { a1x: K(tt, [[16.4, 0], [17.05, -2.1], [17.38, -.9], [18.4, -.6], [19.2, 0]]) }, aO(.4 * ON(tt, 19.2, 20.0, 22.0, 23.0)), aF(.3 * ON(tt, 23.4, 24.0, 25.6, 26.3)),
      aP(.6 * ON(tt, 26.6, 27.2, 28.0, 28.6)), aO(.5 * ON(tt, 28.4, 29.0, 29.8, 30.3)), aP(.6 * ON(tt, 30.6, 31.2, 32.0, 32.6)), aUH(u), aD(.5 * ON(tt, 55.8, 56.3, 57.0, 57.4))); return kS(tt) > .001 ? { ...e, lx: (e.lx || 0) + .12 * kS(tt) } : e; } });
  const AAR = route(0, AARP).wait(13.8).go(1.2, [5.3, 6.2]).go(1.2, [5.9, 4.9]).go(1.2, [6.25, 4.2]).wait(32.5).go(1.2, [7.5, 4.7]).go(1.2, [9.3, 5.6]).go(1.2, [10.1, 6.3]).go(1.2, AHP).wait(55.5).go(1.0, [12.35, 5.35]);
  const HRR = route(0, HURP).wait(14.0).go(1.2, [4.0, 6.0]).go(1.2, [4.9, 5.1]).go(1.2, [5.55, 4.75]).wait(32.4).go(1.2, [7.3, 4.4]).go(1.2, [9.2, 5.3]).go(1.2, [9.9, 5.5]).go(1.2, HHP).wait(55.5).go(1.0, [11.8, 4.25]);
  const kH = tt => ON(tt, 47.9, 48.5, 55.2, 55.8);
  act(AA, AAR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 13.8 ? faceTo(AARP, [CAMP[0], CAMP[1] + .5]) : tt < 32.5 ? faceTo([6.25, 4.2], ROCKF) : tt < 55.5 ? faceTo(AHP, BAT) : faceTo([12.35, 5.35], ALT), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 1) },
    aO(.35 * ON(tt, 3.2, 4.2, 11.4, 12.4)), aF(.3 * ON(tt, 13.0, 13.7, 13.9, 14.4)), aO(.3 * ON(tt, 17.8, 18.4, 21.0, 22.0)), aO(.3 * ON(tt, 38.4, 39.2, 40.6, 41.0)), aD(.5 * ON(tt, 46.0, 46.4, 46.9, 47.3)), aHA(kH(tt)), aD(.5 * ON(tt, 55.8, 56.3, 57.0, 57.4))) });
  act(HUR, HRR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 14.0 ? faceTo(HURP, [CAMP[0], CAMP[1] + .5]) : tt < 32.4 ? faceTo([5.55, 4.75], ROCKF) : tt < 55.5 ? faceTo(HHP, BAT) : faceTo([11.8, 4.25], ALT), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3 + 2) },
    aO(.35 * ON(tt, 3.6, 4.6, 11.4, 12.4)), aO(.3 * ON(tt, 17.8, 18.4, 21.0, 22.0)), aO(.3 * ON(tt, 38.4, 39.2, 40.6, 41.0)), aD(.5 * ON(tt, 46.0, 46.4, 46.9, 47.3)), aHH(kH(tt)), aD(.5 * ON(tt, 55.8, 56.3, 57.0, 57.4))) });
  // ---- Joshua (17:9-13): he stands before Moses, leads the men out and fights; at the end he stands with the sword raised
  { const r = route(26.0, JP).wait(30.4).go(1.4, [7.2, 6.4]).go(1.4, JL);
    for (let q = 1; q < SHF.length; q++) r.wait(SHF[q][0]).go(.55, shifted(JL, SHF[q][1]));
    r.wait(55.6).go(1.2, [9.3, 6.9]);
    act(JO, r.keys, { show: W_(26.0, 60.7), sp: 9.5, face: (tt, p) => p.mv ? null : tt < 28.2 ? faceTo(JP, ROCKF) : tt < 30.4 ? faceTo(JP, MP[0]) : tt < 52.0 ? faceTo([p.x, p.z], [p.x + 1, p.z]) : tt < 55.6 ? faceTo([p.x, p.z], [p.x + .4, p.z - .6]) : faceTo([p.x, p.z], ALT),
      ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3) }, aF(.3 * ON(tt, 26.6, 27.2, 29.8, 30.3)), { a1x: (-1.0 + .5 * Math.sin(tt * 6.3)) * ON(tt, 33.9, 34.4, 52.0, 52.6), a1z: .25 * ON(tt, 33.9, 34.4, 52.0, 52.6) },
        { a1x: -2.1 * ON(tt, 52.6, 53.2, 55.3, 55.8), a1z: .3 * ON(tt, 52.6, 53.2, 55.3, 55.8), a0x: -1.2 * ON(tt, 52.8, 53.4, 55.0, 55.6) }, aF(.3 * ON(tt, 56.4, 57.0, 57.6, 58.1)), aU(.6 * ON(tt, 58.0, 58.6, 99, 100))) }); }
  // ---- the raiders of Amalek (17:8): they come over the flank of the hill, hold the line, give way when the hands are up and press when they are down, and break at the end
  AM.forEach((f, j) => { const r = route(26.0, RS[j]).wait(26.2 + .06 * j).go(1.6, AL[j]);
    for (let q = 1; q < SHF.length; q++) r.wait(SHF[q][0] + .05 * (j % 3)).go(.55, shifted(AL[j], SHF[q][1]));
    r.wait(52.3 + .04 * j).go(1.7, RS[j]);
    act(f, r.keys, { show: W_(26.1, 55.4), sp: 11, ph: j * 1.9, face: (tt, p) => p.mv ? null : tt < 33.9 ? faceTo([p.x, p.z], [p.x - 1, p.z]) : tt < 52.3 ? faceTo([p.x, p.z], [p.x - 1, p.z]) : null,
      ex: tt => mixA({ lx: .01 * Math.sin(tt * 1.5 + j) }, { a1x: (-1.9 + .2 * Math.sin(tt * 3 + j)) * ON(tt, 28.3, 28.8, 33.6, 34.2), a1z: .2 * ON(tt, 28.3, 28.8, 33.6, 34.2) },
        { a1x: (-1.1 + .5 * Math.sin(tt * 6 + j * 2)) * ON(tt, 33.9, 34.4, 52.0, 52.5), a1z: .2 * ON(tt, 33.9, 34.4, 52.0, 52.5) }, aU(.5 * ON(tt, 52.6, 53.0, 54.6, 55.2) * 0)) }); });
  // ---- every one of the people has a route: home, the assembly, the pressing, the rock, the pool, home again; the men go to Joshua and to the battle
  const tAr = [], tD = [], tH = [], CROWD_KEYS = [];
  CROWD.forEach((f, i) => {
    const kid = KID.includes(f), v = (kid ? 1.0 : .95) + ((i * 3) % 5) * .02, mi = MEN.indexOf(i), ei = ELD.indexOf(i), rt = route(0, HOME[i]), last = () => rt.keys[rt.keys.length - 1][0];
    rt.wait(1.0 + ORD[i] * .025).go(1.3, AS[i]); tAr[i] = last();
    rt.wait(9.3 + ORD[i] * .02).go(.3, AS2[i]);
    if (ei >= 0) { rt.wait(13.4 + .15 * ei).go(1.2, ELPOS[ei]); tD[i] = 1e9; rt.wait(33.0 + .1 * ei).go(1.2, HOME2[i]); }
    else { rt.wait(14.3 + ORD[i] * .03).go(1.5, SE[i]); rt.wait(18.9 + ORD[i] * .035).go(1.4, DR[i]); tD[i] = last();
      if (mi >= 0) { rt.wait(27.9 + mi * .06).go(1.5, MP[mi]); rt.wait(30.4 + mi * .05).go(1.4, BI[mi]);
        for (let q = 1; q < SHF.length; q++) rt.wait(SHF[q][0]).go(.55, shifted(BI[mi], SHF[q][1]));
        rt.wait(55.7 + mi * .04).go(1.2, FH[mi]); }
      else rt.wait(27.0 + ORD[i] * .04).go(1.4, HOME2[i]); }
    tH[i] = last(); CROWD_KEYS[i] = rt.keys;
    const kneelF = tt => ei >= 0 ? 0 : ON(tt, tD[i] + .15, tD[i] + .75, 25.6, 26.3);
    const fc = (tt, p) => { if (p.mv) return null;
      if (tt < 1.0) return null;
      if (tt < 14.3) return tt > tAr[i] + .2 ? faceTo([p.x, p.z], MOSP) + .04 * Math.sin(tt * .8 + i) : null;
      if (tt < 18.9 || (ei >= 0 && tt < 33.0)) return faceTo([p.x, p.z], ROCKF) + .04 * Math.sin(tt * .7 + i);
      if (tt < 26.3 && tD[i] < 1e8) return faceTo([p.x, p.z], PC);
      if (tt < 29.2) return faceTo([p.x, p.z], [10.4, 8.2]) + .04 * Math.sin(tt + i);
      if (mi >= 0 && tt < 33.9) return faceTo([p.x, p.z], JP) * 0 + faceTo([p.x, p.z], [p.x + 1, p.z]);
      if (mi >= 0 && tt < 55.7) return faceTo([p.x, p.z], [p.x + 1, p.z]);
      if (mi >= 0) return faceTo([p.x, p.z], ALT);
      return faceTo([p.x, p.z], [9.0, 8.0]); };
    const fightK = mi >= 0 ? ON(0, 0, 0, 0, 0) : 0;
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) },
      (i % 3 === 0) ? aO(.4 * ON(tt, 0.2, 0.8, 1.6, 2.4)) : {},
      (i % 2) ? aO(.5 * ON(tt, 4.6 + .06 * (i % 6), 5.4 + .06 * (i % 6), 8.6, 9.4)) : aP(.5 * ON(tt, 5.0 + .06 * (i % 7), 5.8, 9.0, 9.6)),
      (i % 2) ? aP(.6 * ON(tt, 9.8 + .05 * (i % 6), 10.4, 12.0, 12.8)) : aO(.6 * ON(tt, 9.7 + .05 * (i % 5), 10.3, 12.0, 12.8)),
      aF(.35 * ON(tt, 12.8 + .05 * (i % 5), 13.6, 15.6, 16.4)),
      (i % 2) ? aU(.55 * ON(tt, 17.55 + .05 * (i % 6), 17.95, 18.6, 19.2)) : aO(.55 * ON(tt, 17.6 + .04 * (i % 5), 18.0, 18.8, 19.4)),
      aD(.55 * ON(tt, tD[i] + .2, tD[i] + .8, 25.5, 26.2)),
      (i % 3 !== 2) ? aP(.6 * ON(tt, 26.6 + .05 * (i % 6), 27.2, 28.0, 28.6)) : {},
      mi >= 0 ? { a1x: (-1.0 + .5 * Math.sin(tt * 6 + mi * 1.7)) * ON(tt, 33.9, 34.4, 52.0, 52.5), a1z: .2 * ON(tt, 33.9, 34.4, 52.0, 52.5) } : {},
      mi >= 0 ? aU(.5 * ON(tt, 52.6, 53.1, 55.0, 55.6)) : {},
      mi >= 0 ? aU(.5 * ON(tt, 58.0, 58.6, 99, 100)) : {});
    act(f, rt.keys, { show: W_(0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: fc, y: tt => -.1 * kneelF(tt), ex: tt => { const e = exf(tt), k = kneelF(tt); return k > .001 ? { ...e, lx: (e.lx || 0) + .95 * k } : e; } });
  });
