  // ================================ the acts (Exodus 23)
@@SH@@
  const WIN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const IN = id => W_(SHW[id][0], SHW[id][1] + (id === 'follow' ? 1.6 : 0));   // the last shot stays populated through the reflection crossfade (62.1-63.7)
  const aUp = k => k > .001 ? { a0x: -2.7 * k, a1x: -2.7 * k, a0z: -.28 * k, a1z: .28 * k } : {};          // both arms raised
  const aEat = (tt, k) => k > .001 ? { a1x: (-1.0 + .4 * Math.sin(tt * 2.3)) * k, a0x: -.35 * k } : {};      // a hand now and then to the mouth
  const aCut = (tt, k) => k > .001 ? { a0x: (-.9 + .45 * Math.sin(tt * 4.2)) * k, a1x: (-.9 + .45 * Math.sin(tt * 4.2 + .6)) * k, a0z: -.1 * k, a1z: .1 * k } : {};   // both hands working low, to and fro
  const aHo = (tt, k) => k > .001 ? { a0x: (-1.0 + .3 * Math.sin(tt * 3.0)) * k, a1x: (-.4 + .2 * Math.sin(tt * 3.0 + 1)) * k, a0z: -.08 * k, a1z: .08 * k } : {};
  const toP = (a, b) => faceTo(a, b);
  const stand = (id, f, p, o = {}) => act(f, route(0, p).keys, { show: o.show || IN(id), sp: o.sp ?? 7, ph: o.ph, face: o.face, y: o.y, ex: o.ex });
  // the people of these laws: the one who is alone against the crowd (and who later welcomes the foreigner and lifts the fallen donkey), his enemy, the elder who judges, the poor man (of Episode 72, in his cloak), the accusers, the one with the bribe, the reaper, the widow and the orphan, the foreigner (of Episode 72) and the pilgrims
  const JUST = HB[3], ENM = VQ[1], JDG = VQ[4], POOR = HB[7], RICH = VQ[3], SHEP = HB[10], WID = WIV[0], ORP = KID[2], PASS = HB[4], MAST = VQ[0], SERV = HB[2];
  const FORG = person(rng(7290), { pants: '#d8c9a8', top: '#3a5a6a', skin: '#9a6a44', hair: '#1a1410', beard: '#2a2018', cloth: '#c8a050', mantle: '#7a4a3a', sash: '#c8a050', seed: 7290 }, .44); g.add(FORG.group);
  const bundleF = mkBundle(7203), bundleW = mkBundle(7304); FORG.group.add(bundleF); HB[12].group.add(bundleW); POOR.group.add(cloakD);
  const stSh = mkStaffW();
  // ---- 23:1 the laws go on: Moses sits on his stone at the meeting ground; the people stand before him in an arc
  const ARCW = WIN(SHW.hall);
  act(MO, route(0, SEAT).keys, { show: ARCW, sp: 7, face: () => toP(SEAT, [SEAT[0] - 1, SEAT[1] + .04]), y: () => -.14,
    ex: tt => mixA({ lx: .06 + .012 * Math.sin(tt * 1.1) }, aO(.6 * ON(tt, .5, .9, 1.7, 1.9))) });
  const AUDO = [[KID[0], 1], [KID[1], 1], [KID[2], 1], [KID[3], 1], [KID[4], 1], [WIV[3], 1], [HB[11], 1],
    [VQ[0], 2], [VQ[2], 2], [VQ[3], 2], [VQ[4], 2], [VQ[5], 2], [VQ[6], 2], [VQ[7], 2], [HB[12], 2],
    [HB[0], 3], [HB[1], 3], [HB[3], 3], [HB[4], 3], [HB[9], 3], [HB[10], 3], [HB[13], 3]];
  const ROWS = { 1: [1.1, 128, 232], 2: [1.55, 124, 236], 3: [2.0, 126, 234] };
  AUDO.forEach(([f, r], i) => { const row = AUDO.filter(x => x[1] === r), q = row.findIndex(x => x[0] === f), n = row.length, [R, a0, a1] = ROWS[r], th = (a0 + (a1 - a0) * (n === 1 ? .5 : q / (n - 1))) * Math.PI / 180, RR = R + .06 * Math.sin(i * 2.3);
    const p = [SEAT[0] + RR * Math.cos(th), SEAT[1] + RR * Math.sin(th)];
    act(f, route(0, p).keys, { show: ARCW, sp: 7, ph: i * 1.7, face: (tt, q2) => toP([q2.x, q2.z], SEAT) + .05 * Math.sin(tt * .7 + i),
      ex: tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) }, (i % 3 === 0) ? aF(.4 * ON(tt, .3, .7, 1.7, 1.9)) : {}) }); });
  // ---- 23:1 do not repeat a false report: four people stand in a row at the meeting ground; the first whispers to the second, the second to the third, and the report grows as it goes (a small cool light that passes from head to head)
  const WH = [[HB[0], [5.45, 7.5]], [HB[1], [6.0, 7.5]], [VQ[2], [6.55, 7.5]], [HB[5], [7.1, 7.5]]];
  WH.forEach(([f, p], i) => stand('report', f, p, { ph: i * 1.9, face: (tt) => toP(p, [p[0] + 1, p[1] + (i === 3 ? .55 : -.05)]) + (i === 3 ? .0 : 0),
    ex: tt => mixA({ lx: .03 + .26 * ON(tt, 1.95 + .5 * i, 2.15 + .5 * i, 2.5 + .5 * i, 2.8 + .5 * i) }, i === 3 ? aF(.4 * ON(tt, 3.3, 3.5, 3.7, 3.85)) : aF(.3 * ON(tt, 1.9, 2.1, 3.6, 3.85))) }));
  // ---- 23:2 do not follow the crowd in doing wrong: a crowd (the four, and eight more) walks away together along the meeting ground; one man stands still in front of it, and does not go with it
  const CRW = [HB[0], HB[1], VQ[2], HB[5], HB[2], HB[4], HB[6], HB[9], HB[12], HB[13], VQ[5], VQ[6]];
  CRW.forEach((f, i) => { const col = i % 3, row = Math.floor(i / 3), p0 = [7.1 + .55 * col + .12 * (row % 2), 6.8 + .25 * row], p1 = [p0[0] - 3.1 + .15 * ((i * 5) % 3), p0[1] + .04 * ((i * 3) % 4)];
    act(f, route(SHW.crowd[0], p0).go(.82, p1).keys, { show: IN('crowd'), sp: 8, ph: i * 1.3 }); });
  const LONE = [6.05, 7.95];
  stand('crowd', JUST, LONE, { face: tt => toP(LONE, [LONE[0] + .35 * smooth(6.2, 7.2, tt) + .1, LONE[1] + 1 - .8 * smooth(6.2, 7.2, tt)]), ex: tt => mixA({ lx: .02 }, aF(.5 * ON(tt, 4.2, 4.7, 7.4, 7.7))) });
  // ---- 23:2-3, 23:6-8 the court: the elder sits on his bench before the door; the poor man stands before him in his cloak with his head lowered; four of the crowd press in on him and point; then one of them holds out a pouch, and the elder turns his face away and raises his open hand
  const POORP = [-4.15, 4.55], JDGF = () => toP(BENCHP, [BENCHP[0] - .1, BENCHP[1] + 1]);
  const ACCP = [[HB[8], [-3.45, 4.5]], [HB[9], [-3.2, 4.2]], [VQ[5], [-2.85, 4.55]], [VQ[6], [-3.75, 4.85]]];
  act(JDG, route(0, BENCHP).keys, { show: WIN(SHW.court, SHW.bribe), sp: 7, face: tt => tt < 12.0 ? JDGF() : toP(BENCHP, [BENCHP[0] - 1, BENCHP[1] + .5 * smooth(12.0, 12.6, tt)]) , y: () => -.14,
    ex: tt => mixA({ lx: .12 * (1 - smooth(11.2, 11.8, tt)) }, aO(.6 * ON(tt, 12.3, 12.8, 13.5, 13.9)), aF(.3 * ON(tt, 7.8, 8.2, 10.6, 10.9))) });
  stand('court', POOR, POORP, { face: () => toP(POORP, BENCHP), ex: tt => mixA({ lx: .24 }, aF(.4 * ON(tt, 7.7, 8.2, 10.6, 10.9))) });
  ACCP.forEach(([f, p], i) => stand('court', f, p, { ph: i * 2.2, face: () => toP(p, POORP), ex: tt => mixA({ lx: .06 + .05 * Math.sin(tt * 3 + i * 2) }, aP(.8 * ON(tt, 8.1 + .35 * i, 8.5 + .35 * i, 10.0 + .2 * i, 10.7))) }));
  const RP0 = [-3.0, 4.6], RP1 = [-3.75, 4.3];
  act(RICH, route(SHW.bribe[0], RP0).go(.7, RP1).wait(13.1).go(.7, [-3.1, 4.7]).keys, { show: IN('bribe'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], BENCHP), ex: tt => mixA({ lx: .04 }, aOne(1.0 * ON(tt, 11.6, 12.0, 13.0, 13.4))) });
  // ---- 23:4 if you find your enemy's ox wandering, bring it back: the ox goes slowly along the lane, past the man who sees it; he looks toward his enemy's closed door, then goes to it and takes it by the rope and leads it to the door
  const ENMD = [-2.4, 3.78], MAN0 = [-4.7, 4.1];
  addAn(makeOx(rng(7320)), route(0, [-1.55, 4.75]).go(.42, [-3.45, 4.6]).keys, { sc: .55, show: IN('stray') });
  act(JUST, route(SHW.stray[0], MAN0).wait(15.9).go(.7, [-3.85, 4.5]).keys, { show: IN('stray'), sp: 8, face: (tt, p) => p.mv ? null : tt < 15.4 ? toP(MAN0, [-3.0, 4.6]) : toP(MAN0, [-3.0, 3.9]), ex: tt => mixA({ lx: .02 }, aF(.5 * ON(tt, 14.1, 14.5, 15.8, 16.0))) });
  addAn(makeOx(rng(7320)), route(0, [-3.5, 4.62]).go(.45, [-2.85, 4.42]).keys, { sc: .55, show: IN('return') });
  act(JUST, route(SHW.return[0], [-3.85, 4.5]).go(.7, [-2.8, 4.18]).keys, { show: IN('return'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], ENMD), ex: () => mixA({ lx: .03, a1x: -.45, a1z: .1 }) });
  act(ENM, route(0, ENMD).keys, { show: WIN(SHW.return), sp: 7, face: () => toP(ENMD, [-2.7, 4.5]), ex: tt => mixA({ lx: .03 }, aF(.4 * ON(tt, 17.5, 17.8, 18.1, 18.4)), aO(.7 * ON(tt, 18.5, 18.9, 19.3, 19.4))) });
  // ---- 23:5 if it has collapsed under its load, help lift it: the donkey of the enemy lies in the lane under its sacks; the man and his enemy bend over it; the load is taken off and they lift it to its feet
  const DNP = FALLP, dnk73 = makeDonkey(rng(7330)), loadD = mkSacksM(); loadD.scale.setScalar(.55); g.add(loadD);
  addAn(dnk73, route(0, DNP).keys, { sc: .55, show: IN('fallen'), hd: toP([0, 0], [1, .35]), lie: tt => 1 - smooth(22.1, 22.95, tt), hw: .2, sg: 1 });
  act(JUST, route(0, [DNP[0] - .42, DNP[1] - .1]).keys, { show: IN('fallen'), sp: 7, face: () => toP([DNP[0] - .42, DNP[1] - .1], DNP), ex: tt => mixA({ lx: .05 + .2 * ON(tt, 19.8, 20.3, 22.8, 23.3) }, aD(.7 * ON(tt, 20.0, 20.4, 22.7, 23.2))) });
  act(ENM, route(0, [DNP[0] + .42, DNP[1] + .05]).keys, { show: IN('fallen'), sp: 7, face: () => toP([DNP[0] + .42, DNP[1] + .05], DNP), ex: tt => mixA({ lx: .04 + .2 * ON(tt, 20.2, 20.7, 22.8, 23.3) }, aD(.7 * ON(tt, 20.4, 20.8, 22.7, 23.2))) });
  // ---- 23:9 you shall not oppress a foreigner, you were foreigners in Egypt: the camp at the east edge; a foreigner comes alone along the edge, the people turn their backs; one of them (the man who lifted the donkey) goes to him and opens his hands
  const CAMPF = [[VQ[5], [3.3, 8.2]], [HB[1], [4.7, 8.0]], [WIV[1], [2.6, 9.4]], [KID[0], [3.4, 9.6]], [WIV[2], [5.8, 9.9]], [HB[9], [2.2, 8.0]], [VQ[6], [6.4, 7.5]], [KID[3], [4.3, 9.2]]];
  const CAMPW = WIN(SHW.stranger, SHW.egypt);
  CAMPF.forEach(([f, p], i) => act(f, route(0, p).keys, { show: CAMPW, sp: 7, ph: i * 2.1, face: () => toP(p, [p[0] - (i % 2 ? .8 : .5), p[1] + 1.2]) + .06 * Math.sin(i), ex: tt => mixA({ lx: .02 + .01 * Math.sin(tt * 1.2 + i) }, (i % 3 === 0) ? aF(.3) : {}) }));
  const FST = [8.95, 9.55];
  act(FORG, route(SHW.stranger[0], [9.7, 7.9]).go(.7, FST).keys, { show: WIN(SHW.stranger, SHW.egypt), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [6.2, 9.6]), ex: tt => mixA({ lx: .1 - .14 * smooth(29.6, 30.3, tt) + .12 * ON(tt, 30.4, 30.9, 31.1, 31.2) }) });
  act(PASS, route(SHW.stranger[0], [8.0, 10.6]).go(.85, [8.1, 8.2]).keys, { show: IN('stranger'), sp: 8, ex: () => mixA({ lx: .02 }) });
  act(JUST, route(SHW.egypt[0], [6.9, 9.2]).go(.55, [8.15, 9.55]).keys, { show: IN('egypt'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], FST), ex: tt => mixA({ lx: .02 }, aO(.65 * ON(tt, 29.5, 29.9, 31.0, 31.2))) });
  // ---- 23:10-11 six years you shall sow and harvest, the seventh year let the land lie fallow, that the poor may eat from it: the reaper cuts the grain and leaves the sheaves; in the seventh year he rests at the edge with his hands open, and the poor man, the widow and her child go into the field and pick the ears and eat
  act(SHEP, route(SHW.harvest[0], [-7.4, 9.1]).wait(31.5).go(.9, [-5.0, 9.1]).keys, { show: IN('harvest'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [p.x + 1, p.z]), ex: tt => mixA({ lx: .2 }, aCut(tt, .9 * ON(tt, 31.6, 31.9, 33.6, 33.9))) });
  const SHF = [-3.95, 9.3];
  act(SHEP, route(0, SHF).keys, { show: IN('fallow'), sp: 7, face: () => toP(SHF, [-5.2, 9.5]), y: () => -.1, ex: tt => mixA({ lx: .1 }, aO(.55 * smooth(34.4, 35.2, tt))) });
  const GL = [[POOR, [-5.3, 9.2], 0], [WID, [-4.6, 10.2], .7], [ORP, [-6.2, 10.0], 1.4]];
  GL.forEach(([f, p, dl], i) => { const p0 = [-3.0, 9.7 + .3 * i];
    act(f, route(SHW.gleaning[0], p0).go(.8, p).keys, { show: IN('gleaning'), sp: 8, ph: i * 1.7, face: (tt, q) => q.mv ? null : toP([q.x, q.z], [p[0] - .6, p[1] - .2]), y: tt => (f === WID ? -.06 : 0) * ON(tt, 37.6, 38.1, 39.9, 40.0),
      ex: tt => mixA({ lx: .06 + .2 * ON(tt, 37.3 + dl * .2, 37.7 + dl * .2, 38.3 + dl * .2, 38.6 + dl * .2) }, aCut(tt, .6 * ON(tt, 37.5 + dl * .2, 37.8 + dl * .2, 38.4 + dl * .2, 38.7 + dl * .2)), aEat(tt, .8 * ON(tt, 38.6 + dl * .2, 38.9 + dl * .2, 39.6, 39.8))) }); });
  // ---- 23:12 six days you shall work, on the seventh you shall rest: the lane at work (one carries a bundle, one bends at his task, one hurries the other way); then the household at rest in front of the house: the master, the servant and the foreigner sit; the ox and the donkey lie down
  act(HB[12], route(SHW.work[0], [-5.9, 4.5]).go(.95, [-3.3, 4.5]).keys, { show: IN('work'), sp: 8, ph: 1.1 });
  act(MAST, route(0, [-4.65, 4.05]).keys, { show: IN('work'), sp: 8, face: () => toP([-4.65, 4.05], [-4.4, 3.65]), ex: tt => mixA({ lx: .22 }, aHo(tt, .9)) });
  act(HB[13], route(SHW.work[0], [-2.6, 4.85]).go(.95, [-4.4, 4.85]).keys, { show: IN('work'), sp: 8, ph: 3.3 });
  const RS = { mast: [-3.7, 4.3], serv: [-4.3, 4.4], forg: [-4.95, 4.35] };
  act(MAST, route(0, RS.mast).keys, { show: IN('rest'), sp: 7, face: () => toP(RS.mast, [RS.mast[0] - .3, RS.mast[1] + 1]), y: () => -.14, ex: tt => mixA({ lx: .04 }, aO(.5 * smooth(42.6, 43.3, tt))) });
  act(SERV, route(0, RS.serv).keys, { show: IN('rest'), sp: 7, face: () => toP(RS.serv, [RS.serv[0] + .1, RS.serv[1] + 1]), y: () => -.14, ex: tt => mixA({ lx: .05 }, aEat(tt, .8 * ON(tt, 43.6, 44.0, 45.2, 45.6))) });
  act(FORG, route(0, RS.forg).keys, { show: IN('rest'), sp: 7, face: () => toP(RS.forg, [RS.forg[0] + .2, RS.forg[1] + 1]), y: () => -.14, ex: tt => mixA({ lx: .05 }, aEat(tt, .8 * ON(tt, 44.5, 44.9, 45.9, 46.2))) });
  addAn(makeOx(rng(7320)), route(0, [-3.0, 4.85]).keys, { sc: .55, show: IN('rest'), hd: toP([0, 0], [1, .2]), lie: tt => smooth(42.5, 43.3, tt), hw: .2, sg: 1 });
  addAn(makeDonkey(rng(7330)), route(0, [-2.45, 4.7]).keys, { sc: .55, show: IN('rest'), hd: toP([0, 0], [1, -.2]), lie: tt => smooth(42.7, 43.5, tt), hw: .2, sg: 1 });
  // ---- 23:14-17 three times a year keep a feast for me: the pilgrims go up along the meeting ground with their staffs (and a lamb), and stand behind the three offerings, unleavened bread, the harvest, the ingathering; at the end they stand before the pillar of light and walk toward it
  const PIL = [[HB[0], [5.5, 7.0], 1], [HB[1], [6.1, 6.95], 0], [HB[5], [6.7, 7.0], 1], [HB[6], [7.3, 6.95], 0], [VQ[2], [7.9, 7.0], 1], [VQ[7], [8.5, 7.1], 0], [WIV[1], [5.85, 6.6], 0], [WIV[2], [7.15, 6.55], 0], [KID[0], [6.45, 6.62], 0], [KID[3], [7.6, 6.6], 0]];
  const STP = [];
  PIL.forEach(([f, e, staff], i) => { const s0 = [e[0] - 3.3 - .2 * (i % 3), e[1] + 1.15 + .13 * (i % 4)];
    if (staff) STP.push({ f, m: mkStaffW() });
    act(f, route(SHW.pilgrims[0], s0).go(.78, e).keys, { show: WIN([SHW.pilgrims[0], SHW.follow[0]]), sp: 8, ph: i * 1.6,
      face: (tt, q) => q.mv ? null : tt < SHW.feasts[0] + 1 ? toP(e, [e[0] + .1, e[1] + 1]) : toP(e, LIGHTP) + .04 * Math.sin(i),
      ex: tt => mixA({ lx: .03 + .12 * ON(tt, 57.6 + .1 * i, 58.0 + .1 * i, 58.8, 59.4) }, aO(.7 * ON(tt, 51.2 + .08 * i, 51.7 + .08 * i, 53.6, 54.2)), aUp(.55 * ON(tt, 52.2 + .1 * i, 52.6 + .1 * i, 53.3, 53.6)), aO(.6 * ON(tt, 56.6 + .1 * i, 57.1 + .1 * i, 59.3, 59.7))) }); });
  addAn(mkAn('sh', 7340), route(SHW.pilgrims[0], [3.2, 8.6]).go(.78, [5.9, 7.6]).keys, { sc: .5, show: WIN([SHW.pilgrims[0], SHW.angel[1]]) });
  PIL.forEach(([f, e], i) => { const e2 = [e[0] + 2.5 + .12 * (i % 3), e[1] - .25 + .12 * (i % 4)];
    act(f, route(SHW.follow[0], e).go(.7, e2).keys, { show: IN('follow'), sp: 8, ph: i * 1.6 }); });
