  // ================================ the acts (Exodus 21)
@@SH@@
  const WIN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const IN = id => W_(SHW[id][0], SHW[id][1] + (id === 'out' ? 1.6 : 0));   // the last shot stays populated through the reflection crossfade (62.1-63.7)
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const MAST = VQ[1], SLV = HB[2], DAU = WIV[1], RUNR = HB[5], HURT = HB[7], ATT = HB[8], HELP = WIV[2], WOM = WIV[0], HUS = HB[6];
  const PRIN = [MAST, SLV, DAU, RUNR, HURT, ATT, HELP, WOM, HUS];
  const bundleS = mkBundle(7101), bundleD = mkBundle(7102); SLV.group.add(bundleS); DAU.group.add(bundleD); HURT.arms[1].add(bandM);
  const STEP = [-4.4, 3.82], DOORP = [-4.4, 3.45], DSEAT = [-3.9, 3.84], SLVD = [-4.95, 3.95];
  const stand = (id, f, p, o = {}) => act(f, route(0, p).keys, { show: o.show || IN(id), sp: o.sp ?? 7, ph: o.ph, face: o.face, y: o.y, ex: o.ex });
  const toP = (a, b) => faceTo(a, b);
  // ---- Moses sits on his stone at the meeting ground and gives the laws (21:1); the people stand before him in an arc
  const ARCW = WIN(SHW.hall, SHW.kill, SHW.avenge, SHW.scale);
  act(MO, route(0, SEAT).keys, { show: ARCW, sp: 7, face: () => toP(SEAT, [SEAT[0] - 1, SEAT[1] + .04]), y: () => -.14,
    ex: tt => mixA({ lx: .06 + .012 * Math.sin(tt * 1.1) }, aO(.55 * ON(tt, 2.9, 3.4, 4.0, 4.5)), aF(.55 * ON(tt, 20.3, 20.8, 22.0, 22.5)), aF(.5 * ON(tt, 36.4, 36.9, 37.9, 38.2)), aP(.5 * ON(tt, 53.4, 53.9, 55.7, 56.3))) });
  const AUDO = [[KID[0], 1], [KID[1], 1], [KID[2], 1], [KID[3], 1], [KID[4], 1], [WIV[3], 1], [HB[11], 1],
    [VQ[0], 2], [VQ[2], 2], [VQ[3], 2], [VQ[4], 2], [VQ[5], 2], [VQ[6], 2], [VQ[7], 2], [HB[12], 2],
    [HB[0], 3], [HB[1], 3], [HB[3], 3], [HB[4], 3], [HB[9], 3], [HB[10], 3], [HB[13], 3]];
  const ROWS = { 1: [1.1, 128, 232], 2: [1.55, 124, 236], 3: [2.0, 126, 234] };
  AUDO.forEach(([f, r], i) => { const row = AUDO.filter(x => x[1] === r), q = row.findIndex(x => x[0] === f), n = row.length, [R, a0, a1] = ROWS[r], th = (a0 + (a1 - a0) * (n === 1 ? .5 : q / (n - 1))) * Math.PI / 180, RR = R + .06 * Math.sin(i * 2.3);
    const p = [SEAT[0] + RR * Math.cos(th), SEAT[1] + RR * Math.sin(th)];
    act(f, route(0, p).keys, { show: ARCW, sp: 7, ph: i * 1.7, face: (tt, q2) => toP([q2.x, q2.z], SEAT) + .05 * Math.sin(tt * .7 + i),
      ex: tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + .08 * ON(tt, 36.3, 36.8, 38.0, 38.2) }, (i % 3 === 0) ? aF(.4 * ON(tt, 20.2, 20.7, 22.0, 22.5)) : {}, (i % 4 === 1) ? aO(.4 * ON(tt, 2.8, 3.4, 4.1, 4.5)) : {}, (i % 3 === 2) ? aF(.4 * ON(tt, 36.4, 36.9, 37.9, 38.2)) : {}) }); });
  // ---- 21:2 a Hebrew slave serves six years: he carries a heavy bundle along the lane while his master watches from the step
  act(SLV, route(SHW.work[0], [-1.7, 4.45]).go(.72, [-4.1, 4.4]).keys, { show: IN('work'), sp: 8, ex: () => mixA({ lx: .14 }) });
  stand('work', MAST, STEP, { face: () => toP(STEP, [-3.2, 4.4]), ex: tt => mixA(aF(.35)) });
  // ---- 21:2 in the seventh year he goes out free, owing nothing
  stand('free', MAST, STEP, { face: () => toP(STEP, [-4.3, 4.55]), ex: tt => mixA(aO(.65 * ON(tt, 8.2, 8.6, 10.2, 10.8))) });
  act(SLV, route(SHW.free[0], [-4.3, 4.55]).wait(8.9).go(.85, [-2.0, 4.5]).keys, { show: IN('free'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], STEP), ex: tt => mixA(aO(.3 * ON(tt, 9.0, 9.4, 10.2, 10.8))) });
  // ---- 21:7 a daughter sold as a slave does not go free as the men do; 21:10-11 if the master withholds food, clothing or marriage rights she may leave
  stand('daughter', DAU, DSEAT, { face: () => toP(DSEAT, [-3.9, 5.2]), y: () => -.14, ex: tt => mixA({ lx: .2 }, aF(.45)) });
  stand('daughter', MAST, DOORP, { face: () => toP(DOORP, [-4.4, 5.2]), ex: () => mixA(aF(.3)) });
  stand('denied', DAU, DSEAT, { face: () => toP(DSEAT, [-3.9, 5.2]), y: () => -.14, ex: tt => mixA({ lx: .18 }, aO(.55 * ON(tt, 14.6, 15.1, 17.5, 18.1))) });
  act(MAST, route(SHW.denied[0], [-4.4, 3.82]).wait(15.3).go(.6, DOORP).keys, { show: IN('denied'), sp: 7, face: (tt, p) => p.mv ? null : (tt < 15.3 ? toP([p.x, p.z], DSEAT) : null), ex: tt => mixA(aF(.3 * (1 - smooth(15.1, 15.4, tt)))) });
  act(DAU, route(SHW.leave[0], DSEAT).wait(18.6).go(.7, [-4.0, 4.4]).go(.8, [-6.6, 4.4]).keys, { show: IN('leave'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [-3.9, 5.2]), y: tt => -.14 * (1 - smooth(18.3, 18.7, tt)), ex: tt => mixA({ lx: .2 * (1 - smooth(18.3, 18.8, tt)) + .06 }) });
  stand('leave', MAST, DOORP, { face: () => toP(DOORP, [-4.4, 5.2]), ex: () => mixA(aF(.3)) });
  // ---- 21:12-14 whoever kills a man so that he dies shall be put to death; whoever did not lie in wait but God let it happen may flee to a place appointed: the man runs to the gate of the town
  act(RUNR, route(SHW.refuge[0], [2.6, .95]).wait(22.8).go(1.1, [5.3, .3]).go(.8, [6.6, .2]).keys, { show: IN('refuge'), sp: 13, ex: tt => mixA({ lx: .16 * (1 - smooth(25.4, 26.0, tt)) }) });
  // ---- 21:18-19 a quarrel: the man is hurt and keeps his bed; the attacker pays for his loss of time and has him thoroughly healed
  const HP = [4.62, 10.28];
  const hurtEx = tt => mixA({ lx: .12, a1x: -.8, a1z: .3 });
  act(HURT, route(0, HP).keys, { show: WIN(SHW.hurt, SHW.pay), sp: 7, face: () => toP(HP, [3.0, 10.4]), y: () => -.14, ex: hurtEx });
  act(ATT, route(SHW.pay[0], [2.7, 10.05]).go(.8, [3.9, 10.3]).keys, { show: IN('pay'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], HP), y: tt => -.1 * smooth(30.8, 31.1, tt), ex: tt => mixA({ lx: .3 * smooth(30.8, 31.1, tt) }, aD(.5 * ON(tt, 30.9, 31.2, 32.0, 32.4))) });
  act(HELP, route(SHW.pay[0], [6.0, 10.8]).wait(30.6).go(.7, [5.15, 10.5]).keys, { show: IN('pay'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], HP), y: tt => -.12 * smooth(32.0, 32.3, tt), ex: tt => mixA({ lx: .2 * smooth(32.0, 32.3, tt) }, aD(.5 * ON(tt, 32.3, 32.6, 33.0, 33.2))) });
  act(KID[0], route(0, [5.4, 9.9]).keys, { show: WIN(SHW.hurt, SHW.pay), sp: 8, face: () => toP([5.4, 9.9], MAT1), ex: () => mixA({ lx: .02 }) });
  act(KID[1], route(0, [3.7, 11.1]).keys, { show: WIN(SHW.hurt, SHW.pay), sp: 8, face: () => toP([3.7, 11.1], MAT1), ex: () => mixA({ lx: .02 }) });
  // ---- 21:20-21 a slave dies under the master's rod, the act is avenged; if he lives a day or two the master is not punished: the slave is his property
  stand('day', MAST, STEP, { show: WIN(SHW.day, SHW.property), face: () => toP(STEP, [-4.4, 5.2]), ex: () => mixA(aD(.3)) });
  stand('day', SLV, SLVD, { show: WIN(SHW.day, SHW.property), face: () => toP(SLVD, [-4.9, 5.2]), ex: tt => mixA({ lx: .28 }, aF(.5)) });
  // ---- 21:22-25 men fight and strike a pregnant woman and she miscarries, but no further injury follows: the offender pays what her husband demands; if harm follows, life for life, eye for eye
  const WP = [2.72, 7.55], HUP = [3.35, 7.55], ATP = [2.3, 7.72];
  stand('miscarry', WOM, WP, { show: WIN(SHW.miscarry, SHW.husband), face: () => toP(WP, [1.5, 7.9]), y: () => -.14, ex: tt => mixA({ lx: .14 }, aF(.6)) });
  stand('miscarry', HUS, HUP, { face: () => toP(HUP, WP) , ex: tt => mixA({ lx: .1 }, aO(.35 * ON(tt, 46.0, 46.5, 47.8, 48.2))) });
  act(HUS, route(SHW.husband[0], HUP).keys, { show: IN('husband'), sp: 7, face: () => toP(HUP, ATP), ex: tt => mixA({ lx: .06 }, aP(.55 * ON(tt, 51.5, 51.9, 52.4, 52.8))) });
  act(ATT, route(SHW.husband[0], [1.8, 8.3]).go(.8, ATP).keys, { show: IN('husband'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], HUP), y: tt => -.1 * smooth(49.3, 49.7, tt), ex: tt => mixA({ lx: .3 * smooth(49.3, 49.7, tt) }, aD(.5 * ON(tt, 50.9, 51.2, 52.2, 52.6))) });
  act(KID[2], route(0, [3.5, 8.35]).keys, { show: WIN(SHW.miscarry, SHW.husband), sp: 8, face: () => toP([3.5, 8.35], WP), ex: () => mixA({ lx: .02 }) });
  act(KID[3], route(0, [2.6, 6.85]).keys, { show: WIN(SHW.miscarry, SHW.husband), sp: 8, face: () => toP([2.6, 6.85], WP), ex: () => mixA({ lx: .02 }) });
  // ---- 21:26-27 a master who strikes out the eye or tooth of his slave lets him go free
  stand('eye', MAST, STEP, { face: () => toP(STEP, [-4.4, 4.35]), ex: () => mixA(aD(.3)) });
  stand('eye', SLV, [-4.4, 4.35], { face: () => toP([-4.4, 4.35], STEP), ex: tt => mixA({ lx: .2 }, { a1x: -1.9 * ON(tt, 58.9, 59.3, 60.0, 60.4), a1z: .25 * ON(tt, 58.9, 59.3, 60.0, 60.4) }) });
  stand('out', MAST, STEP, { face: () => toP(STEP, [-4.4, 4.35]), ex: tt => mixA({ lx: .3 }, aD(.3)) });
  act(SLV, route(SHW.out[0], [-4.4, 4.35]).wait(60.7).go(.9, [-2.0, 4.4]).keys, { show: IN('out'), sp: 8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], STEP), ex: tt => mixA({ lx: .02 }, aO(.35 * ON(tt, 60.9, 61.4, 62.9, 63.3))) });
