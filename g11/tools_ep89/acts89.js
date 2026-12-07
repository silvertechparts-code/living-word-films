  // ================================ the acts (Exodus 39): the people of the camp. The skilled workers at the loom, the stand and the bench (39:1-31), Aaron for whom the garments are made (39:1), Moses who gave the commands, the Israelites who did the work (39:32),
  // the display of the finished work (39:33-41), Moses who inspects and blesses (39:42-43). Each one is shown only in the shots in which the chapter speaks of him; the workers are unnamed.
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const CHK = (nm, w) => { for (let q = 1; q < w.length; q++) if (!(w[q][0] >= w[q - 1][0] - 1e-9 && w[q][0] < w[q][1])) throw new Error('window ' + nm + ' ' + q + ' ' + JSON.stringify(w[q - 1].slice(0, 2)) + JSON.stringify(w[q].slice(0, 2))); if (!(w[0][0] < w[0][1])) throw new Error('window ' + nm + ' 0'); };
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const USED = new Set(); const actU = (f, keys, o) => { USED.add(f); return act(f, keys, o); };
  const e9ex = (tt, i, ...extra) => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, ...extra);
  const e9south = (p, i, tt) => toP([p.x, p.z], [p.x + .12 * Math.sin(tt * .5 + i), p.z + 1.0]);
  const holdO = (f, i, m, d, off, on) => { if (on && f.group.visible) { const hd = handW(f, i); dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * off, hd.y + dirV.y * off, hd.z + dirV.z * off); m.visible = true; } else m.visible = false; };
  const aUp = k => k > .001 ? { a0x: -2.55 * k, a1x: -2.55 * k, a0z: -.32 * k, a1z: .32 * k } : {};                                   // both arms raised (the blessing)
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#3a5a9a' }, .44);       // Aaron the priest: white linen, a white head cloth, a grey beard
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = CROWD.slice(0, 3), HBS = CROWD.slice(17, 31);
  const e9LP = [[e9LMp[0] - .1, e9LMp[1] - .17], [e9LMp[0] + .17, e9LMp[1] - .17]], SWP = [e9SDp[0] - .2, e9SDp[1] - .15], BWP = [e9BNp[0] + .2, e9BNp[1] - .17], ENP = [e9ST.ENG[0], e9ST.ENG[1]], DYP = [e9SDp[0] - .36, e9SDp[1] - .15];
  const AAP = [4.68, 9.62], M1 = [5.2, 9.5], MRC = [3.35, 9.62], MEND = [4.7, 9.62];
  // the finished work (37.75-): the workers in the back row, the Israelites in the second; they stand behind Moses and the row of the display and face the camp
  const FA = [0, 1, 2, 3, 4, 5].map(k => [3.55 + .33 * k, 9.1]), FB = [0, 1, 2, 3, 4, 5].map(k => [3.72 + .33 * k, 9.3]);
  const e9show = (a, b) => t => t >= a && t < b;
  // ---- the two weavers at the loom (0-37.75): the hands pass the weft; later they stand with the others
  [WOM[0], WOM[1]].forEach((f, k) => { const wins = [[0, 37.74, [e9LP[k]]], [37.74, 100, [FA[k]]]]; CHK('lw' + k, wins);
    actU(f, pth(wins), { show: t => true, sp: 9, ph: 1.7 + k * 1.1, face: (tt, p) => tt < 37.74 ? e9south(p, k, tt) : e9south(p, k, tt),
      ex: tt => { const w = ON(tt, .2, .5, 37.4, 37.74); return e9ex(tt, k, aF(.55 * w), w > .01 ? { a0x: .12 * w * Math.sin(tt * 6.2 + 3.1 * k), a1x: .12 * w * Math.sin(tt * 6.2 + 3.1 * k + 3.1) } : {}, aO(.4 * ON(tt, 59.4, 59.9, 62.4, 63))); } }); });
  // ---- the seamstress at the stand (7.45-37.75), the dyer beside her (9.9-12.4), the worker at the bench (18.3-37.75)
  { const wins = [[0, 37.74, [SWP]], [37.74, 100, [FA[2]]]]; CHK('sw', wins);
    actU(WOM[2], pth(wins), { show: t => true, sp: 9, ph: 3.3, face: (tt, p) => e9south(p, 3, tt), ex: tt => { const w = ON(tt, 7.6, 8.0, 31.0, 31.5); return e9ex(tt, 3, aF(.5 * w), w > .01 ? { a0x: .09 * w * Math.sin(tt * 5), a1x: .09 * w * Math.sin(tt * 5 + 1.6) } : {}, aF(.3 * ON(tt, 59.4, 59.9, 62.4, 63))); } }); }
  { const wins = [[0, 37.74, [BWP]], [37.74, 100, [FA[3]]]]; CHK('bw', wins);
    actU(WOM[3], pth(wins), { show: t => true, sp: 9, ph: 4.1, face: (tt, p) => e9south(p, 4, tt), ex: tt => { const w = ON(tt, 18.5, 18.9, 37.0, 37.5); return e9ex(tt, 4, aF(.5 * w), w > .01 ? { a0x: .08 * w * Math.sin(tt * 4), a1x: .08 * w * Math.sin(tt * 4 + 1.4) } : {}, aF(.3 * ON(tt, 59.4, 59.9, 62.4, 63))); } }); }
  { const wins = [[0, 37.74, [DYP]], [37.74, 100, [FA[5]]]]; CHK('dy', wins);
    actU(MEN[1], pth(wins), { show: t => t >= 7.45, sp: 9, ph: 5.2, face: (tt, p) => tt < 37.74 ? toP([p.x, p.z], [e9SDp[0], e9SDp[1]]) : e9south(p, 5, tt), ex: tt => { const w = ON(tt, 9.8, 10.1, 12.2, 12.5); return e9ex(tt, 5, aOne(.8 * w), w > .01 ? { a1x: .07 * w * Math.sin(tt * 7) } : {}, aF(.3 * ON(tt, 59.4, 59.9, 62.4, 63))); } }); }
  // ---- the engraver (14.9-18.3 the stones, 23.4-25.15 the gems, 33.52-35.8 the plate); the stylus is in his hand while he works
  const ENW = [[14.9, 18.3], [23.4, 25.15], [33.52, 35.8]], ENON = tt => ENW.some(([a, b]) => tt >= a && tt < b);
  { const wins = [[0, 37.74, [ENP]], [37.74, 100, [FA[4]]]]; CHK('en', wins);
    actU(MEN[0], pth(wins), { show: t => true, sp: 9, ph: 6.4, face: (tt, p) => tt < 37.74 ? toP([p.x, p.z], tt < 20 ? [e9SDp[0] + .02, e9SDp[1]] : tt < 31 ? [e9BNp[0] - .1, e9BNp[1]] : [e9BNp[0], e9BNp[1]]) : e9south(p, 6, tt),
      ex: tt => { const w = Math.max(...ENW.map(([a, b]) => ON(tt, a + .05, a + .3, b - .3, b - .05))); return e9ex(tt, 6, aOne(.85 * w), w > .01 ? { a1x: .07 * w * Math.sin(tt * 13) } : {}, aF(.3 * ON(tt, 59.4, 59.9, 62.4, 63))); } }); }
  // ---- Aaron, for whom the garments are made (3.2-5.35)
  actU(AAR, pth([[0, 100, [AAP]]]), { show: t => t >= 3.2 && t < 5.35, sp: 8, ph: 11.4, face: (tt, p) => toP([p.x, p.z], [e9SDp[0] - .3, e9SDp[1] + 1.2]), ex: tt => e9ex(tt, 11, aF(.5 * ON(tt, 3.5, 4.0, 5.0, 5.3))) });
  // ---- the Israelites (41.4-): they come in from the south-west and stand behind the row; some raise their hands when the pieces are brought; they bow their hands together when Moses blesses
  const ISR = [...MEN.slice(2, 8), ...HBS.slice(0, 3), ...KIDS];
  ISR.forEach((f, k) => { const fin = k < 6 ? FB[k] : k < 9 ? [5.25 + .17 * (k - 6), 9.6 + .05 * (k - 6)] : [5.45 + .14 * (k - 9), 9.45 + .04 * (k - 9)], st = [2.6 + .2 * k, 11.3], t1 = 42.3 + .22 * k;
    const wins = [[0, 41.3, [st]], [41.3, 41.4 + (t1 - 41.4) + 1.9, [st, fin]], [t1 + 1.95, 100, [fin]]]; CHK('isr' + k, wins);
    actU(f, pth(wins), { show: t => t >= 41.4, sp: 9, ph: 7.3 + k * .8, face: (tt, p) => p.mv ? null : e9south(p, 7 + k, tt),
      ex: tt => e9ex(tt, 7 + k, k < 4 ? aO(.5 * ON(tt, 46.4, 46.9, 48.0, 48.6)) : {}, aF(.45 * ON(tt, 59.4, 59.9, 62.4, 63))) }); });
  // ---- Moses: the command (5.35-7.45), among the Israelites (41.4-46.1), at the display receiving (46.1-53.7), walking along it (53.77-55.6), at its end (55.6-); he blesses at 59.29
  { const wins = [[0, 7.5, [M1]], [7.5, 41.3, [MRC]], [41.3, 53.77, [MRC]], [53.77, 55.6, [MRC, MEND]], [55.6, 100, [MEND]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => (t >= 5.35 && t < 7.45) || t >= 41.4, sp: 8, ph: 9.2, face: (tt, p) => tt < 7.5 ? toP([p.x, p.z], [e9SDp[0] + .3, e9SDp[1] + .7]) : p.mv ? null : e9south(p, 9, tt),
      ex: tt => e9ex(tt, 9, aP(.55 * ON(tt, 5.5, 5.9, 6.9, 7.4)), aO(.5 * ON(tt, 47.1, 47.5, 48.3, 48.9)), aF(.5 * ON(tt, 56.2, 56.6, 58.3, 58.9)), aUp(ON(tt, 59.2, 59.7, 62.6, 63.0))) }); }
  // ---- what is added to the figures: the stylus in the hand of the engraver; the figures and tents that this episode does not use are not drawn
  const post89 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    holdO(MEN[0], 1, e9Sty, [0, -.55, .8], .04, ENON(t));
  };
