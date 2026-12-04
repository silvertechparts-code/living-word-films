  // ================================ the acts (Exodus 19)
  const HS_ = 0;
  const K = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  // ---- the people of the camp: the same thirty-one as in Episodes 60 to 68
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, ELD = [20, 23, 26], ORD = CROWD.map((f, i) => (i * 7) % 31);
  const TA = 17.45, TB = 22.0, TC = 28.8, TD = 33.6, TE = 37.3, TF = 41.8, TG = 44.9;   // the cuts at which the people are moved
  const slotA = (r, a) => [SINP[0] + r * Math.cos(a * Math.PI / 180) / .9, SINP[1] + r * Math.sin(a * Math.PI / 180)];
  // the people stand in three arcs at the foot of the mountain, facing it (19:17)
  const FOOT = []; [[6.3, 11], [6.75, 10], [7.2, 10]].forEach(([r, n], q) => { for (let j = 0; j < n; j++) FOOT.push(slotA(r, 64 + 52 * j / (n - 1) + (q === 1 ? 2.2 : 0))); });
  const M7 = [6.9, 4.75], ELP = [[6.1, 5.3], [6.9, 5.45], [7.7, 5.3]], WM = [9.1, 7.9], MR0 = [6.5, 3.75], MR1 = [7.7, 3.7], MH = [6.55, 5.2], HP = [5.9, 5.2], MF = [6.9, 4.85], MS = [7.2, 4.5];
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const HOME2 = CROWD.map((f, i) => { const [tx, tz] = CTE[(i + 4) % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, p = ((i * 3) % 5 - 2) * .16; return [tx + ux * 1.1 - uz * p, tz + uz * 1.1 + ux * p]; });
  // the washing (19:10, 19:14): eleven kneel at the pool, ten hang clothes on the line, ten look on from the tents
  const WSP = CROWD.map((f, i) => { const k = i % 3, j = Math.floor(i / 3); if (k === 0) { const a = (j * 360 / 11 + 20) * Math.PI / 180; return [WASH[0] + .9 * Math.cos(a), WASH[1] + .88 * Math.sin(a)]; } if (k === 1) return [WASH[0] - 1.0 + .22 * j, WASH[1] - 1.2 + .1 * j + .42]; return HOME2[i]; });
  const wk = i => i % 3;   // 0 kneels, 1 hangs clothes, 2 looks on
  // ---- Moses (19:3-25): in the camp, up the climb, on the ledge before God, down again to the elders, the people, the washing, the limit, the horn, the third morning, the speaking
  const MOR = route(0, MOSP).wait(3.2); MOR.go(1.7, PATH[0]); for (const q of PATH.slice(1)) MOR.go(1.7, q);
  MOR.wait(TA); for (const q of [...PATH].reverse().slice(1)) MOR.go(1.8, q); MOR.go(1.4, M7).wait(TC).go(1000, WM).wait(TD).go(1000, MR0).go(.9, MR1).wait(TE).go(1000, MH).wait(TF).go(1000, [4.5, 7.1]).wait(TG).go(1000, MF).wait(54.4).go(.45, MS);
  act(MO, MOR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 3.2 ? faceTo(MOSP, SINP) : tt < TA ? faceTo(LEDP, [LEDP[0] - .7, LEDP[1] + 3]) : tt < TC ? faceTo(M7, ELP[1]) : tt < TD ? faceTo(WM, WASH) : tt < TE ? faceTo([p.x, p.z], [7.2, 6.4]) : tt < TF ? faceTo(MH, HP) : tt < TG ? faceTo([p.x, p.z], SINP) : faceTo([p.x, p.z], SINP),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .03 * ON(tt, TG, TG + .4, 59.2, 60.4) * Math.sin(tt * 33) },
      aF(.3 * ON(tt, 10.0, 10.6, 12.0, 12.4)), aO(.6 * ON(tt, 12.4, 12.9, 13.7, 14.1)), aF(.3 * ON(tt, 14.2, 14.7, 16.4, 16.9)), aO(.5 * ON(tt, 17.0, 17.3, 17.4, 17.5)),
      aP(.5 * ON(tt, 22.3, 22.7, 23.9, 24.3)), aO(.5 * ON(tt, 25.2, 25.6, 27.6, 28.2)), aF(.3 * ON(tt, 29.4, 29.9, 32.8, 33.3)),
      aP(.9 * ON(tt, 34.2, 34.7, 36.4, 37.0)), aP(.5 * ON(tt, 37.8, 38.2, 40.4, 41.0)), aF(.3 * ON(tt, 42.0, 42.5, 44.0, 44.6)),
      aF(.4 * ON(tt, 45.0, 45.4, 53.8, 54.3)), aO(.8 * ON(tt, 54.8, 55.2, 56.0, 56.4)), aU(.5 * ON(tt, 56.5, 56.9, 58.3, 58.7)), aO(.5 * ON(tt, 58.8, 59.2, 60.2, 60.6))) });
  // ---- every one of the people has a route: at the tents, at the foot of the mountain, round the elders, at the pool, at the foot again (19:7-17)
  CROWD.forEach((f, i) => {
    const kid = KID.includes(f), v = (kid ? 1.0 : .95) + ((i * 3) % 5) * .02, ei = ELD.indexOf(i), rt = route(0, HOME[i]), fs = FOOT[ORD[i]];
    rt.wait(TA).go(1000, fs);
    if (ei >= 0) rt.wait(TB).go(1000, ELP[ei]); else rt.wait(TB);
    rt.wait(TC).go(1000, WSP[i]).wait(TD).go(1000, fs);
    if (ei === 0) rt.wait(TE).go(1000, HP); else rt.wait(TE);
    rt.wait(TF).go(1000, HOME2[i]).wait(TG).go(1000, fs);
    const fc = (tt, p) => { if (p.mv) return null;
      if (tt >= TB && tt < TC && ei >= 0) return faceTo([p.x, p.z], [6.9, 4.75]);
      if (tt >= TC && tt < TD) return wk(i) === 0 ? faceTo([p.x, p.z], WASH) : wk(i) === 1 ? faceTo([p.x, p.z], [WASH[0], WASH[1] - 1.3]) : faceTo([p.x, p.z], WASH) + .05 * Math.sin(tt * .7 + i);
      if (tt >= TE && tt < TF && ei === 0) return faceTo([p.x, p.z], MH);
      return faceTo([p.x, p.z], SINP) + .05 * Math.sin(tt * .7 + i); };
    const kn = tt => wk(i) === 0 ? ON(tt, TC + .02, TC + .06, TD - .06, TD - .02) : 0;
    const trem = tt => ON(tt, TG, TG + .5, 59.2, 60.4);
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + .3 * kn(tt) + .035 * trem(tt) * Math.sin(tt * 33 + i * 1.9), lz: .03 * trem(tt) * Math.sin(tt * 27 + i * 2.3) },
      (i % 3 === 0) ? aO(.4 * ON(tt, 1.0 + .1 * (i % 5), 1.8, 4.6, 5.4)) : {}, (i % 2) ? aO(.45 * ON(tt, 18.2 + .06 * (i % 6), 19.0, 21.4, 21.9)) : aF(.4 * ON(tt, 18.2 + .06 * (i % 5), 19.0, 21.4, 21.9)),
      aU(.85 * ON(tt, 24.9 + .06 * (i % 5), 25.5, 28.0, 28.6)),
      wk(i) === 0 ? aD(.75 * ON(tt, TC + .1, TC + .5, TD - .3, TD - .05)) : {}, wk(i) === 0 ? { a0x: .22 * Math.sin(tt * 5 + i) * ON(tt, TC + .5, TC + .9, TD - .3, TD - .05) } : {},
      wk(i) === 1 ? aU(.5 * ON(tt, TC + .3, TC + .8, TD - .4, TD - .05)) : {},
      aO(.4 * ON(tt, 34.6, 35.0, 36.6, 37.1)), (i % 2) ? aF(.5 * trem(tt)) : aD(.35 * trem(tt)), kid ? aF(.3 * trem(tt)) : {},
      (ei === 0) ? aU(.55 * ON(tt, TE + .7, TE + 1.3, TF - .8, TF - .2)) : {});
    act(f, rt.keys, { show: W_(0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: fc, y: tt => -.14 * kn(tt) + .012 * trem(tt) * Math.abs(Math.sin(tt * 21 + i)), ex: exf });
  });
