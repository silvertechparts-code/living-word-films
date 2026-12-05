  // ================================ the acts (Exodus 22)
@@SH@@
  const WIN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const IN = id => W_(SHW[id][0], SHW[id][1] + (id === 'equal' ? 1.6 : 0));   // the last shot stays populated through the reflection crossfade (62.1-63.7)
  const aU72 = k => k > .001 ? { a0x: -2.7 * k, a1x: -2.7 * k, a0z: -.28 * k, a1z: .28 * k } : {};        // both arms raised over the head (a cry for help)
  const aUp1 = k => k > .001 ? { a1x: -2.8 * k, a1z: .12 * k } : {};                                       // the right arm raised (an oath)
  // the people of these laws: the owner of goods and of the field, the thief, the keeper, the lender, the poor neighbor, the shepherd, the widow, the orphan, the foreigner, and the one who welcomes him
  const OWN = VQ[1], THF = HB[8], KEEP = VQ[4], LEND = VQ[0], POOR = HB[7], SHEP = HB[10], WID = WIV[0], ORP = KID[2], WELC = HB[3], PASS = HB[4];
  const FORG = person(rng(7290), { pants: '#d8c9a8', top: '#3a5a6a', skin: '#9a6a44', hair: '#1a1410', beard: '#2a2018', cloth: '#c8a050', mantle: '#7a4a3a', sash: '#c8a050', seed: 7290 }, .44); g.add(FORG.group);
  const bundleT = mkBundle(7201), bundleF = mkBundle(7203); THF.group.add(bundleT); FORG.group.add(bundleF); POOR.group.add(cloakD);
  const stSh = mkStaffW();
  const STEP = [-4.4, 3.82], PSEAT = [-4.3, 3.88];
  const stand = (id, f, p, o = {}) => act(f, route(0, p).keys, { show: o.show || IN(id), sp: o.sp ?? 7, ph: o.ph, face: o.face, y: o.y, ex: o.ex });
  const toP = (a, b) => faceTo(a, b);
  // ---- 22:1 the LORD gave Moses more laws for his people: Moses sits on his stone at the meeting ground; the people stand before him in an arc
  const ARCW = WIN(SHW.hall);
  act(MO, route(0, SEAT).keys, { show: ARCW, sp: 7, face: () => toP(SEAT, [SEAT[0] - 1, SEAT[1] + .04]), y: () => -.14,
    ex: tt => mixA({ lx: .06 + .012 * Math.sin(tt * 1.1) }, aO(.6 * ON(tt, 1.6, 2.1, 3.6, 4.2))) });
  const AUDO = [[KID[0], 1], [KID[1], 1], [KID[2], 1], [KID[3], 1], [KID[4], 1], [WIV[3], 1], [HB[11], 1],
    [VQ[0], 2], [VQ[2], 2], [VQ[3], 2], [VQ[4], 2], [VQ[5], 2], [VQ[6], 2], [VQ[7], 2], [HB[12], 2],
    [HB[0], 3], [HB[1], 3], [HB[3], 3], [HB[4], 3], [HB[9], 3], [HB[10], 3], [HB[13], 3]];
  const ROWS = { 1: [1.1, 128, 232], 2: [1.55, 124, 236], 3: [2.0, 126, 234] };
  AUDO.forEach(([f, r], i) => { const row = AUDO.filter(x => x[1] === r), q = row.findIndex(x => x[0] === f), n = row.length, [R, a0, a1] = ROWS[r], th = (a0 + (a1 - a0) * (n === 1 ? .5 : q / (n - 1))) * Math.PI / 180, RR = R + .06 * Math.sin(i * 2.3);
    const p = [SEAT[0] + RR * Math.cos(th), SEAT[1] + RR * Math.sin(th)];
    act(f, route(0, p).keys, { show: ARCW, sp: 7, ph: i * 1.7, face: (tt, q2) => toP([q2.x, q2.z], SEAT) + .05 * Math.sin(tt * .7 + i),
      ex: tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) }, (i % 3 === 0) ? aF(.4 * ON(tt, 1.8, 2.3, 3.6, 4.2)) : {}, (i % 4 === 1) ? aO(.4 * ON(tt, 2.0, 2.6, 3.7, 4.2)) : {}) }); });
  // ---- 22:1-4 a thief must pay back what he took: he comes along the lane with the bundle on his back, puts it down before its owner, and bows his head; the owner opens his hands
  act(THF, route(SHW.thief[0], [-2.6, 4.45]).go(.6, [-3.6, 4.3]).keys, { show: IN('thief'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], STEP), ex: tt => mixA({ lx: .14 * (1 - smooth(5.9, 6.2, tt)) + .3 * smooth(6.1, 6.5, tt) }, aD(.55 * ON(tt, 6.2, 6.5, 7.5, 7.7))) });
  stand('thief', OWN, STEP, { face: () => toP(STEP, [-3.6, 4.3]), ex: tt => mixA({ lx: .02 }, aF(.3 * (1 - smooth(6.3, 6.7, tt))), aO(.6 * ON(tt, 6.7, 7.1, 7.5, 7.7))) });
  // ---- 22:5 animals graze in a neighbor's field: the sheep stand in the grain while their shepherd sits by his small fire and does not see
  [[-6.7, 8.7, 4.4], [-5.9, 9.5, 1.4], [-5.0, 8.7, 3.0], [-4.6, 10.1, 5.3], [-6.4, 10.3, 2.2], [-5.5, 9.9, 0.6], [-6.9, 9.7, 3.8]]
    .forEach(([x, z, hd], i) => addAn(mkAn('sh', 7210 + i), route(0, [x, z]).keys, { sc: .5, show: WIN(SHW.graze), hd }));
  const SHP0 = [-2.65, 9.05];
  stand('graze', SHEP, SHP0, { y: () => -.14, face: () => toP(SHP0, FIRE0), ex: () => mixA({ lx: .1 }, aF(.3)) });
  // ---- 22:6 a fire spreads and burns the grain: the shepherd jumps up, the owner of the field raises his arms
  act(SHEP, route(SHW.fire[0], SHP0).keys, { show: IN('fire'), sp: 9, face: () => toP(SHP0, [-4.6, 9.5]), y: tt => -.14 * (1 - smooth(11.3, 11.7, tt)), ex: tt => mixA({ lx: -.05 * smooth(11.6, 12.0, tt) }, aU72(.8 * ON(tt, 11.8, 12.2, 13.0, 13.1))) });
  const FARP = [-5.4, 7.6];
  stand('fire', OWN, FARP, { face: () => toP(FARP, [-5.4, 9.5]), ex: tt => mixA({ lx: -.06 * smooth(11.3, 11.7, tt) }, aU72(.95 * ON(tt, 11.5, 12.0, 13.0, 13.1))) });
  // ---- 22:5-6 whoever caused the loss must make it good: the shepherd kneels and the sheaves are set down before the owner of the field
  const GOP = [-3.65, 9.3], OWP = [-4.65, 8.8];
  act(SHEP, route(SHW.good[0], [-2.7, 9.6]).go(.7, GOP).keys, { show: IN('good'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], OWP), y: tt => -.08 * smooth(14.1, 14.5, tt), ex: tt => mixA({ lx: .16 * (1 - smooth(14.0, 14.3, tt)) + .28 * smooth(14.1, 14.5, tt) }, aD(.55 * ON(tt, 14.2, 14.5, 15.6, 15.8))) });
  act(OWN, route(SHW.good[0], OWP).keys, { show: IN('good'), sp: 7, face: () => toP(OWP, GOP), ex: tt => mixA({ lx: .02 }, aO(.6 * ON(tt, 14.2, 14.6, 15.2, 15.5)), aF(.4 * smooth(15.2, 15.6, tt))) });
  // ---- 22:7 goods left in someone's care go missing: a jar stands on the step between the owner and his neighbor; it is gone when the owner asks
  const CK = [-3.55, 4.2];
  act(OWN, route(SHW.care[0], [-2.7, 4.4]).go(.8, CK).keys, { show: IN('care'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], STEP), ex: tt => mixA({ lx: .22 * ON(tt, 16.1, 16.4, 16.5, 16.8) }, aD(.4 * ON(tt, 16.15, 16.4, 16.5, 16.8)), aOne(.9 * ON(tt, 17.9, 18.2, 18.7, 19.0)), aO(.5 * smooth(18.5, 18.9, tt))) });
  stand('care', KEEP, STEP, { face: () => toP(STEP, CK), ex: tt => mixA({ lx: .02 }, aF(.5 * ON(tt, 16.5, 16.9, 17.6, 17.9)), aO(.5 * smooth(18.4, 18.8, tt))) });
  // ---- 22:8-10 he swears before God that he did not take them: the keeper raises his hand
  stand('swear', KEEP, STEP, { face: () => toP(STEP, [-3.6, 4.2]), ex: tt => mixA({ lx: -.03 * ON(tt, 19.8, 20.3, 22.6, 23.2) }, aUp1(ON(tt, 19.8, 20.4, 22.7, 23.3))) });
  stand('swear', OWN, [-3.55, 4.2], { face: () => toP([-3.55, 4.2], STEP), ex: tt => mixA({ lx: .02 }, aF(.3)) });
  // ---- 22:21-24 the laws turn to those no one protects: the camp, the widow and her child at their tent, a foreigner who comes alone along the edge
  const CAMPF = [[VQ[2], [3.3, 8.2]], [HB[1], [4.7, 8.0]], [WIV[1], [2.6, 9.4]], [KID[0], [3.4, 9.6]], [WIV[2], [5.8, 9.9]], [HB[9], [2.2, 8.0]], [VQ[5], [6.4, 7.5]], [KID[3], [4.3, 9.2]]];
  const CAMPW = WIN(SHW.turn, SHW.stranger, SHW.egypt, SHW.equal);
  const campW = t => CAMPW(t) || (t >= SHW.equal[1] && t < SHW.equal[1] + 1.6);
  CAMPF.forEach(([f, p], i) => act(f, route(0, p).keys, { show: campW, sp: 7, ph: i * 2.1, face: () => toP(p, [p[0] + (i % 2 ? .8 : -.6), p[1] - 1.2]) + .06 * Math.sin(i), ex: tt => mixA({ lx: .02 + .01 * Math.sin(tt * 1.2 + i) }, (i % 3 === 0) ? aF(.3) : {}) }));
  const widEx = tt => mixA({ lx: .13 - .26 * ON(tt, 35.9, 36.6, 37.9, 38.3) + .1 * smooth(39.8, 40.6, tt) }, aF(.45 * (1 - smooth(35.8, 36.2, tt)) + .45 * smooth(40.0, 40.7, tt)), aU72(.95 * ON(tt, 36.0, 36.7, 38.6, 39.6)), aO(.6 * ON(tt, 39.3, 39.8, 40.5, 40.9)));
  act(WID, route(0, WIDP).keys, { show: WIN(SHW.turn, SHW.widow, SHW.cry, SHW.listen), sp: 7, face: () => toP(WIDP, [WIDP[0] - .05, WIDP[1] - 1.5]), y: () => -.14, ex: widEx });
  const ORPP = [5.05, 10.4];
  act(ORP, route(0, ORPP).keys, { show: WIN(SHW.turn, SHW.widow, SHW.cry, SHW.listen), sp: 7, face: () => toP(ORPP, [ORPP[0] - .15, ORPP[1] - 1.5]), y: () => -.1, ex: tt => mixA({ lx: .12 - .08 * ON(tt, 36.0, 36.6, 38.6, 39.4) }, aF(.5 * ON(tt, 32.6, 33.2, 35.8, 36.2)), aU72(.5 * ON(tt, 36.2, 36.8, 38.5, 39.4))) });
  act(FORG, route(SHW.turn[0], [9.5, 7.2]).go(.5, [9.2, 8.2]).go(.8, [8.95, 9.55]).keys, { show: WIN(SHW.turn, SHW.stranger, SHW.egypt), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [6.2, 9.6]) , ex: tt => mixA({ lx: .1 - .14 * smooth(30.0, 30.8, tt) }) });
  act(PASS, route(SHW.stranger[0], [8.0, 10.6]).go(.85, [8.1, 8.2]).keys, { show: IN('stranger'), sp: 8, ex: () => mixA({ lx: .02 }) });
  // ---- 22:21 for you were foreigners in Egypt: one of the camp turns to him and opens his hands
  act(WELC, route(SHW.egypt[0], [6.9, 9.2]).go(.55, [8.15, 9.55]).keys, { show: IN('egypt'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [8.95, 9.55]), ex: tt => mixA({ lx: .02 }, aO(.65 * ON(tt, 30.9, 31.4, 32.3, 32.5))) });
  // ---- 22:25 you lend money to a poor neighbor: no interest. The lender and the poor man stand on either side of a mat; the coins pass over it
  const LP = [-3.02, 4.36], PP = [-3.98, 4.28];
  act(LEND, route(0, LP).keys, { show: WIN(SHW.lend, SHW.pledge), sp: 7, face: () => toP(LP, PP), ex: tt => mixA({ lx: .03 }, aF(.5 * ON(tt, 41.6, 41.9, 42.5, 42.9)), aOne(.9 * ON(tt, 42.5, 42.9, 43.2, 43.5)), aO(.6 * ON(tt, 43.7, 44.2, 45.0, 45.3)), aOne(.9 * ON(tt, 47.3, 47.7, 48.1, 48.5)) ) });
  act(POOR, route(0, PP).keys, { show: WIN(SHW.lend, SHW.pledge), sp: 7, face: () => toP(PP, LP), ex: tt => mixA({ lx: .1 }, aF(.4 * ON(tt, 42.9, 43.3, 44.2, 44.6)), aOne(.9 * ON(tt, 46.9, 47.3, 47.9, 48.3))) });
  // ---- 22:26 return it before sunset: the lender carries the cloak back along the lane in the last light
  act(LEND, route(SHW.sunset[0], LP).go(.85, [-4.0, 4.4]).keys, { show: IN('sunset'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], PSEAT), ex: () => mixA({ lx: .03, a1x: -.5, a1z: .1 }) });
  act(POOR, route(0, PSEAT).keys, { show: IN('sunset'), sp: 7, face: () => toP(PSEAT, [PSEAT[0] + .1, PSEAT[1] + 1.5]), y: () => -.14, ex: tt => mixA({ lx: .22 }, aF(.35)) });
  // ---- 22:27 it is his only covering for sleeping: the lender spreads the cloak over the poor man at his door
  act(LEND, route(SHW.sleep[0], [-4.0, 4.4]).go(.6, [-3.9, 4.12]).keys, { show: IN('sleep'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], PSEAT), ex: tt => mixA({ lx: .03 + .2 * ON(tt, 51.4, 51.8, 52.2, 52.7) }, aD(.45 * ON(tt, 51.5, 51.8, 52.2, 52.7)), aF(.3 * smooth(52.9, 53.4, tt))) });
  act(POOR, route(0, PSEAT).keys, { show: IN('sleep'), sp: 7, face: () => toP(PSEAT, [PSEAT[0] + .1, PSEAT[1] + 1.5]), y: () => -.14, ex: tt => mixA({ lx: .22 + .08 * smooth(52.5, 53.5, tt) }, aF(.35)) });
  // ---- 22:27 if he cries out to me, I will listen, for I am compassionate: the poor man lifts his face and his hands, wrapped in his cloak
  act(POOR, route(0, PSEAT).keys, { show: IN('cry2'), sp: 7, face: () => toP(PSEAT, [PSEAT[0] + .1, PSEAT[1] + 1.5]), y: () => -.14, ex: tt => mixA({ lx: .3 - .42 * smooth(55.3, 56.2, tt) + .1 * smooth(57.2, 57.9, tt) }, aU72(.9 * ON(tt, 55.5, 56.3, 57.4, 58.0))) });
  // ---- the widow and her child, the foreigner and the poor man: the same light on all of them
  const EQ = { wid: [5.0, 10.3], orp: [5.45, 10.25], poor: [6.25, 10.05], forg: [7.25, 9.85] };
  act(WID, route(0, EQ.wid).keys, { show: IN('equal'), sp: 7, face: () => toP(EQ.wid, [EQ.wid[0] - .2, EQ.wid[1] - 1.5]), y: () => -.14, ex: tt => mixA({ lx: .02 }, aO(.55 * smooth(58.4, 59.2, tt))) });
  act(ORP, route(0, EQ.orp).keys, { show: IN('equal'), sp: 7, face: () => toP(EQ.orp, [EQ.orp[0] - .3, EQ.orp[1] - 1.5]), y: () => -.1, ex: () => mixA({ lx: .02 }) });
  act(POOR, route(0, EQ.poor).keys, { show: IN('equal'), sp: 7, face: () => toP(EQ.poor, [EQ.poor[0] - .1, EQ.poor[1] - 1.5]), y: () => -.14, ex: tt => mixA({ lx: .02 }, aO(.55 * smooth(58.6, 59.4, tt))) });
  act(FORG, route(0, EQ.forg).keys, { show: IN('equal'), sp: 7, face: () => toP(EQ.forg, [EQ.forg[0] - .2, EQ.forg[1] - 1.5]), y: () => -.14, ex: tt => mixA({ lx: .02 }, aO(.55 * smooth(58.8, 59.6, tt))) });
