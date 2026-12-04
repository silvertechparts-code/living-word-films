  // ================================ the acts (Exodus 20)
  const HS_ = 0;
  const K = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  // ---- the people of the camp: the same thirty-one as in Episodes 60 to 69
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, ORD = CROWD.map((f, i) => (i * 7) % 31);
  const slotA = (r, a) => [SINP[0] + r * Math.cos(a * Math.PI / 180) / .9, SINP[1] + r * Math.sin(a * Math.PI / 180)];
  // the people stand in three arcs at the foot of the mountain, facing it (19:17); when they see the thunder, the lightning and the smoking mountain they stand far off (20:18)
  const FOOT = []; [[6.3, 11], [6.75, 10], [7.2, 10]].forEach(([r, n], q) => { for (let j = 0; j < n; j++) FOOT.push(slotA(r, 64 + 52 * j / (n - 1) + (q === 1 ? 2.2 : 0))); });
  const FAR = []; [[7.6, 11], [8.05, 10], [8.5, 10]].forEach(([r, n], q) => { for (let j = 0; j < n; j++) { let p = slotA(r, 62 + 56 * j / (n - 1) + (q === 1 ? 2.4 : 0));
    for (let it = 0; it < 8; it++) for (const [tx, tz] of CTE) { const d = Math.hypot(p[0] - tx, p[1] - tz); if (d < .8) { const k = (.8 - d) / Math.max(d, .01); p = [p[0] + (p[0] - tx) * k, p[1] + (p[1] - tz) * k]; } }
    FAR.push(p); } });
  // the family at the west end of the foot (the close shots): the old man (HB 11) at slot 10, the father (HB 0), the mother (WIV 0) and the child (KID 0) beside him
  const SLOTOF = ORD.slice();
  const putAt = (p, s) => { const j = SLOTOF.indexOf(s); SLOTOF[j] = SLOTOF[p]; SLOTOF[p] = s; };
  [[28, 10], [17, 19], [5, 20], [0, 9]].forEach(([p, s]) => putAt(p, s));
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const HOME2 = CROWD.map((f, i) => { const [tx, tz] = CTE[(i + 4) % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, p = ((i * 3) % 5 - 2) * .16; return [tx + ux * 1.1 - uz * p, tz + uz * 1.1 + ux * p]; });
  const MS = [7.2, 4.5], MT = [7.2, 5.5];                                     // where Moses stands among the people (where he stood when God answered him in thunder), and where he goes to them
  const trem = tt => ON(tt, 42.7, 43.3, 54.6, 56.2);                            // 20:18 they were afraid and trembled
  const afraid = tt => ON(tt, 42.8, 43.5, 56.4, 58.0);
  // ---- Moses at the foot of the mountain: he listens with the people, the people tell him (20:19), he comes to them and says: do not be afraid (20:20)
  const MOR = route(0, MS); MOR.wait(52.9).go(.55, MT);
  act(MO, MOR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : tt < 48.6 ? faceTo([p.x, p.z], SINP) : faceTo([p.x, p.z], [7.2, 8.0]),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .03 * trem(tt) * Math.sin(tt * 33) },
      aF(.3 * ON(tt, 3.2, 3.8, 6.4, 6.9)), aF(.3 * ON(tt, 13.0, 13.4, 20.0, 20.8)), aF(.3 * ON(tt, 27.8, 28.2, 40.0, 41.0)),
      aF(.35 * ON(tt, 49.2, 49.6, 52.6, 53.0)), aO(.85 * ON(tt, 53.5, 54.0, 55.7, 56.1)), aF(.4 * ON(tt, 56.2, 56.6, 58.9, 59.8))) });
  // ---- every one of the people has a route: at the foot of the mountain, at the tents for a moment (the sabbath, the neighbour's house), then far off
  CROWD.forEach((f, i) => {
    const kid = KID.includes(f), v = (kid ? 1.0 : .95) + ((i * 3) % 5) * .02, fs = FOOT[SLOTOF[i]], fr = FAR[SLOTOF[i]], sab = i % 3 === 2, cov = i % 3 === 1, rt = route(0, fs);
    if (sab) rt.wait(T_SAB[0]).go(1000, HOME[i]).wait(T_SAB[1]).go(1000, fs);
    if (cov) rt.wait(T_TENT[0]).go(1000, HOME2[i]).wait(T_TENT[1]).go(1000, fs);
    rt.wait(T_BACK).go(1.9 * v, fr);
    const fc = (tt, p) => { if (p.mv) return null;
      if (sab && tt >= T_SAB[0] && tt < T_SAB[1]) return faceTo([p.x, p.z], CAMP) + .05 * Math.sin(tt * .7 + i);
      if (cov && tt >= T_TENT[0] && tt < T_TENT[1]) return faceTo([p.x, p.z], CAMP) + .05 * Math.sin(tt * .7 + i);
      if (tt >= T_BACK + 1.5) return faceTo([p.x, p.z], MS) + .05 * Math.sin(tt * .7 + i);
      return faceTo([p.x, p.z], SINP) + .05 * Math.sin(tt * .7 + i); };
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + .035 * trem(tt) * Math.sin(tt * 33 + i * 1.9), lz: .03 * trem(tt) * Math.sin(tt * 27 + i * 2.3) },
      (i % 3 === 0) ? aF(.3 * ON(tt, 2.0 + .1 * (i % 5), 3.0, 10.4, 11.0)) : {}, (i % 3 === 1) ? aF(.3 * ON(tt, 14.0 + .1 * (i % 5), 15.0, 22.0, 23.0)) : {}, (i % 2) ? aF(.25 * ON(tt, 24.0 + .08 * (i % 6), 25.0, 33.0, 34.0)) : {},
      (i % 2) ? aF(.5 * afraid(tt)) : aD(.35 * afraid(tt)), kid ? aF(.3 * afraid(tt)) : {});
    act(f, rt.keys, { show: W_(0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: fc, y: tt => .012 * trem(tt) * Math.abs(Math.sin(tt * 21 + i)), ex: exf });
  });
