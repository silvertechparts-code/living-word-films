  // ================================ the acts (Exodus 33)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31: all the people of the camp
  const KK = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  const aV = k => k > .001 ? { a0x: -2.35 * k, a1x: -2.35 * k, a0z: -.45 * k, a1z: .45 * k } : {};                 // both arms up and out
  // a path through windows: [t0, t1, [p, q, ...], 'eq'?]: the points are reached at equal distances (at equal times with 'eq'); a window with a single place is a stay; the jump to the next window falls in the millisecond before the cut
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const within8 = wins => t => wins.some(([a, b]) => t >= a && t < b);
  // ---- the places. Moses stands before the pillar at MSP (33:9-11); he pitches the tent at MPT (33:7); he walks out of the camp from MWK (33:8); in the camp he stands at MCE (33:15-16); on the ledge at LEDP (33:21-23)
  const PRP = [-TMD[1], TMD[0]];                                  // the line across the door direction: to the north
  const MPT = [atD(1.5)[0] + .9 * PRP[0], atD(1.5)[1] + .9 * PRP[1]];
  const MWK = [6.3, 7.7], MCE = [6.9, 7.45];
  const SUMF = [SINP[0] - .6, SINP[1] + .4];
  // ---- Moses
  const MOSEG = [[0, 9.1, [LEDP]], [15.3, 18.1, [MPT]], [18.1, 20.6, [MWK, MSP]], [20.6, 48.5, [MSP]], [48.5, 52.4, [MCE]], [52.4, 62.9, [LEDP]]];
  const KN = tt => ON(tt, 30.7, 31.2, 38.2, 38.8);                // kneeling in the prayer (the figures have no legs: the body is lowered and leans forward)
  act(MO, pth(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 9.1) return toP([p.x, p.z], SUMF); if (tt < 18.1) return toP([p.x, p.z], TM); if (tt < 20.6) return null; if (tt < 48.5) return toP([p.x, p.z], PIL) + .03 * Math.sin(tt * .5); if (tt < 52.4) return toP([p.x, p.z], TM);
      if (tt < 58.0) return toP([p.x, p.z], SUMF); return toP([p.x, p.z], PS2); },
    ex: tt => { const k = KN(tt);
      return mixA({ lx: .015 * Math.sin(tt * 1.2) + .18 * k + .07 * ON(tt, 5.6, 6.2, 8.4, 9.0) + .12 * ON(tt, 55.5, 56.0, 57.6, 58.0) },
        { s: 1 - .12 * k + .006 * Math.sin(tt * 1.4) },
        aF(.3 * ON(tt, 2.6, 3.1, 8.2, 9.0)), aV(.5 * ON(tt, 15.8, 16.3, 17.2, 17.8)), aF(.35 * ON(tt, 21.4, 22.2, 30.2, 30.7)), aF(.4 * k), aO(.4 * ON(tt, 38.9, 39.4, 43.6, 44.4)), aO(.55 * ON(tt, 44.9, 45.4, 48.2, 48.5)),
        aO(.45 * ON(tt, 48.8, 49.3, 51.6, 52.2)), aO(.6 * ON(tt, 53.3, 53.9, 55.1, 55.5)), aF(.3 * ON(tt, 55.9, 56.3, 57.5, 57.9)), aO(.35 * ON(tt, 58.3, 58.9, 62.0, 62.9))); } });
  // ---- the people: each stands at the door of a tent of the camp (33:8, 33:10); three or four at each of the ten tents
  const DOORP = (i) => { const ti = i % 10, sl = Math.floor(i / 10), [cx, cz, d] = CTE[ti], dd = d * Math.PI / 180, dx = Math.cos(dd), dz = -Math.sin(dd), px = -dz, pz = dx, r = .78 + .15 * (sl % 2), lat = (sl - 1) * .24 + (ti % 2 ? .05 : -.05); return [cx + dx * r + px * lat, cz + dz * r + pz * lat]; };
  const HG = [2, 8, 14, 20, 26];                                 // five people kneel at the cloth with the laid-down ornaments (33:4-6)
  CROWD.forEach((f, i) => {
    const home = DOORP(i), hg = HG.indexOf(i), kid = KID.includes(f), ph = i * 1.7;
    let wins;
    if (hg >= 0) { const a = TAU * hg / HG.length + .5, hp = [ORN[0] + .6 * Math.cos(a), ORN[1] + .55 * Math.sin(a)]; wins = [[0, 9.0, [home]], [9.0, 10.3, [home, hp]], [10.3, 15.3, [hp]], [15.3, 17.4, [hp, home]], [17.4, 62.9, [home]]]; }
    else wins = [[0, 62.9, [home]]];
    act(f, pth(wins), { show: within8(wins), sp: kid ? 13.5 : 11, ph,
      face: (tt, p) => { if (p.mv) return null; if (hg >= 0 && tt >= 10.2 && tt < 15.4) return toP([p.x, p.z], ORN); if (tt < 17.5) return toP([p.x, p.z], CAMP) + .03 * Math.sin(tt * .7 + i); return toP([p.x, p.z], TM) + .03 * Math.sin(tt * .6 + i); },
      ex: tt => { const bw = ON(tt, 9.5 + .05 * (i % 7), 10.0 + .05 * (i % 7), 14.8, 15.4), kh = hg >= 0 ? ON(tt, 10.6, 11.0, 14.8, 15.3) : 0, wk = ON(tt, 21.5 + .07 * (i % 9), 22.3 + .07 * (i % 9), 50.4, 51.4);
        return mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + (hg >= 0 ? .1 : .16) * bw + .22 * kh + .3 * wk }, { s: 1 - .22 * kh - .2 * wk + .006 * Math.sin(tt * 1.4 + ph) },
          aF((hg >= 0 ? .3 : .5) * bw), (hg >= 0 && i % 2) ? aD(.7 * kh) : aF(.5 * kh), (i % 3 === 0) ? aF(.4 * ON(tt, 18.2, 18.6, 20.4, 20.9)) : {}, aF(.45 * wk)); } }); });
  // ---- what is added to the figures: nothing is held in the hands in this episode
  const post83 = t => { TP.forEach(f => { f.group.visible = false; }); ofc.group.visible = false; };
