  // ================================ the acts (Exodus 38): the people of the camp. The women with their mirrors at the entrance of the tent (38:8), the accounts with Moses, Ithamar and Aaron (38:21), Bezalel and Oholiab (38:22-23),
  // the givers of the gold (38:24), the men of the census who bring the silver (38:25-26) and the bronze (38:29); the smith at the anvil and at the pegs. Each one is shown only in the shots in which the chapter speaks of him.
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
  const e8ex = (tt, i, ...extra) => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, ...extra);
  const e8south = (p, i, tt) => toP([p.x, p.z], [p.x + .12 * Math.sin(tt * .5 + i), p.z + 1.0]);
  const holdO = (f, i, m, d, off, on) => { if (on && f.group.visible) { const hd = handW(f, i); dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * off, hd.y + dirV.y * off, hd.z + dirV.z * off); m.visible = true; } else m.visible = false; };
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel (as in Episodes 86-87): a tan tunic, a blue sash, bare head, dark curls and beard
  const OHO = PROPT(5835, { pants: '#d8ccb0', top: '#8a4a3a', skin: '#a8714a', hair: '#1a1008', beard: '#1a1008', cloth: '#e8dcc0', sash: '#3a5a6a' }, .42);       // Oholiab of Dan: a brick-red tunic, a pale head cloth, a teal sash
  const ITH = PROPT(5836, { pants: '#efe6d0', top: '#f4ecd8', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#3a5a9a' }, .4);            // Ithamar: young, in white linen with a blue sash
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#3a5a9a' }, .44);       // Aaron the priest: white linen, a white head cloth, a grey beard
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = [CROWD[0], CROWD[1]], SM1 = CROWD[17], SM2 = CROWD[19], GVM = [CROWD[18], CROWD[20]], GV = [...WOM, ...GVM];
  const ACx = e8ACp[0], ACz = e8ACp[1], BZH = e8ST.HBZ;
  const ITP = [ACx - .03, ACz - .17], AAP = [ACx - .38, ACz - .14], MOA = [ACx + .36, ACz + .02], MOB = [BZH[0] + .38, BZH[1] + .08], BZB = [e8OHp[0] - .36, e8OHp[1] - .1];
  const OPL = [e8OHp[0] - .07, e8OHp[1] - .17], OFR = [e8OHp[0] + .09, e8OHp[1] - .17];
  // the finale (60-62.9): nine of them gather in an arc south of the altar and face it; the two smiths stay at the pegs
  const FIN = [WOM[0], WOM[1], WOM[2], WOM[3], BEZ, OHO, MEN[0], MEN[1], MEN[2]];
  const finOf = p => { const k = FIN.indexOf(p), a = (12 + 156 * k / (FIN.length - 1)) * Math.PI / 180; return [3.75 + .75 * Math.cos(a) + .02 * Math.sin(k * 3.1), 9.75 + .28 * Math.sin(a)]; };
  const toAlt = p => toP([p.x, p.z], [e8ALp[0], e8ALp[1]]);
  // ---- the smith at the anvil: he beats a sheet of bronze from the first frame (the hook; the altar is plated while he works); at the end he drives a peg into the ground
  const W1H = [e8ST.ANV[0], e8ST.ANV[1] - .15], PG2 = e8PgP[2], PG4 = e8PgP[4], W1P = [PG2[0], PG2[1] + .17], W2P = [PG4[0] + .05, PG4[1] + .17];
  const W1WINS = [[0, 56.99, [W1H]], [56.99, 100, [W1P]]]; CHK('w1', W1WINS);
  actU(SM1, pth(W1WINS), { show: t => t < 8.9 || t >= 57.1, sp: 9, ph: 2.3, face: (tt, p) => tt < 9 ? e8south(p, 2, tt) : toP([p.x, p.z], PG2),
    ex: tt => { const hm = e8Hamm(tt) ? 1 : 0, st = e8Strike(tt) * hm; return e8ex(tt, 2, { s: .008 * st }, aF(.8 * hm), hm ? { a1x: -1.1 * st } : {}); } });
  actU(SM2, pth([[0, 100, [W2P]]]), { show: t => t >= 57.1 && t < 60.0, sp: 9, ph: 3.1, face: (tt, p) => toP([p.x, p.z], PG4), ex: tt => e8ex(tt, 3, aF(.55 * ON(tt, 57.4, 57.8, 59.8, 60.2))) });
  // ---- the four women at the entrance of the tent (8.9-18.5) with their mirrors; later the givers of the gold (43.9-46.9) and of the bronze (53.2-55.2); at the end they stand before the altar
  const ringT = (arr, own) => arr.filter(o => o.own === own).map(o => o.t);
  GV.forEach((f, k) => { const tent = k < 4 ? [e8WX[k], e8WZ[k]] : null, heap = [e8HGp[0] + e8GP[k][0], e8HGp[1] + e8GP[k][1]], fin = FIN.includes(f) ? finOf(f) : heap;
    const wins = [[0, 30, [tent || heap]], [30, 59.9, [heap]], [59.9, 100, [fin]]]; CHK('gv' + k, wins);
    const gt = [...ringT(e8GR, k), ...ringT(e8BI, k)];
    actU(f, pth(wins), { show: t => (k < 4 && t >= 8.9 && t < 18.5) || (t >= 43.9 && t < 46.9) || (t >= 53.2 && t < 55.2) || (FIN.includes(f) && t >= 60.0), sp: 9, ph: 4.2 + k * 1.1,
      face: (tt, p) => tt < 30 ? e8south(p, k, tt) : tt < 59.9 ? toP([p.x, p.z], [e8HGp[0], e8HGp[1]]) : toAlt(p),
      ex: tt => e8ex(tt, k, k < 4 ? aOne(.9 * ON(tt, 12.0 + .04 * k, 12.35 + .04 * k, e8MT[k] - .02, e8MT[k] + .18)) : {}, k < 4 ? aF(.7 * ON(tt, 13.9 + .1 * k, 14.4 + .1 * k, 17.8, 18.5)) : {},
        aOne(.85 * Math.max(0, ...gt.map(a => ON(tt, a - .22, a - .06, a + .08, a + .3)))), aO(.55 * ON(tt, 60.3, 61.0, 62.4, 63.0))) }); });
  // ---- the men of the census: each waits in a line (north-east of the table), steps up when the one before him has given, puts his silver in the bowl, and goes away to the north
  const QP = s => [ACx + .22 + .18 * s, ACz - .06 - .05 * s], QX = [ACx + .6, ACz - .75];
  MEN.forEach((f, j) => { const tj = e8MenT(j), inFin = FIN.includes(f), wins = [[0, e8MenT(0) + .35, [QP(j)]]];
    for (let i = 0; i < j; i++) { wins.push([e8MenT(i) + .35, e8MenT(i) + .65, [QP(j - i), QP(j - i - 1)]]); wins.push([e8MenT(i) + .65, i + 1 < j ? e8MenT(i + 1) + .35 : tj + .4, [QP(j - i - 1)]]); }
    if (j === 0) wins[0][1] = tj + .4;
    wins.push([tj + .4, tj + 3.2, [QP(0), [QP(0)[0] + .05, ACz - .5], QX]]);
    if (inFin) { wins.push([tj + 3.2, 59.9, [QX]]); wins.push([59.9, 100, [finOf(f)]]); } else wins.push([tj + 3.2, 100, [QX]]);
    CHK('man' + j, wins);
    actU(f, pth(wins), { show: t => (t >= 46.9 && t < tj + 3.2) || (inFin && t >= 60.0), sp: 9, ph: 5.3 + j * .9,
      face: (tt, p) => tt >= 60.0 ? toAlt(p) : p.mv ? null : toP([p.x, p.z], [ACx + .075, ACz]),
      ex: tt => e8ex(tt, 5 + j, aOne(.85 * ON(tt, tj - .3, tj - .1, tj + .12, tj + .38)), aO(.5 * ON(tt, 60.4, 61.0, 62.4, 63.0))) }); });
  // ---- the children stand to one side while the men of twenty and older give (38:26)
  KIDS.forEach((f, k) => actU(f, pth([[0, 100, [[ACx + .55 + .17 * k, ACz + .3 + .05 * k]]]]), { show: t => t >= 51.15 && t < 53.2, sp: 9, ph: 8.1 + k, face: (tt, p) => toP([p.x, p.z], [ACx + .2, ACz - .1]), ex: tt => e8ex(tt, 8 + k) }));
  // ---- Moses at the table when the accounts are named (38:21) and by Bezalel when the Lord's commands are named (38:22)
  const MOW = [[0, 33.0, [MOA]], [33.0, 100, [MOB]]]; CHK('mo', MOW);
  actU(MO, pth(MOW), { show: t => (t >= 26.9 && t < 32.3) || (t >= 34.8 && t < 38.0), sp: 8, ph: 9.2, face: (tt, p) => tt < 33 ? toP([p.x, p.z], ITP) : toP([p.x, p.z], BZH),
    ex: tt => e8ex(tt, 9, aP(.55 * ON(tt, 27.5, 27.9, 28.6, 29.0)), aOne(.55 * ON(tt, 36.2, 36.5, 37.4, 37.8))) });
  // ---- Ithamar writes the accounts; Aaron the priest stands by him
  actU(ITH, pth([[0, 100, [ITP]]]), { show: t => t >= 25.55 && t < 32.3, sp: 8, ph: 10.3, face: (tt, p) => e8south(p, 10, tt),
    ex: tt => { const w = ON(tt, 25.9, 26.2, 31.8, 32.2); return e8ex(tt, 10, aOne(.8 * w), w > .01 ? { a1x: .05 * w * Math.sin(tt * 6) } : {}); } });
  actU(AAR, pth([[0, 100, [AAP]]]), { show: t => t >= 28.95 && t < 32.3, sp: 8, ph: 11.4, face: (tt, p) => toP([p.x, p.z], ITP), ex: tt => e8ex(tt, 11, aF(.5 * ON(tt, 29.2, 29.7, 31.5, 32.0))) });
  // ---- Bezalel at the middle of the camp (32.3-38.0); then beside the bench of Oholiab (38.0-40.3); at the end before the altar
  const BEZW = [[0, 37.99, [BZH]], [37.99, 59.9, [BZB]], [59.9, 100, [finOf(BEZ)]]]; CHK('bez', BEZW);
  actU(BEZ, pth(BEZW), { show: t => (t >= 32.3 && t < 40.3) || t >= 60.0, sp: 8, ph: 1.1, face: (tt, p) => tt >= 60.0 ? toAlt(p) : tt < 38 ? toP([p.x, p.z], [p.x + .25, p.z + 1.0]) : toP([p.x, p.z], [e8OHp[0] - .07, e8OHp[1]]),
    ex: tt => e8ex(tt, 1, aF(.55 * ON(tt, 32.6, 33.2, 34.6, 35.0)), aP(.45 * ON(tt, 35.1, 35.5, 36.0, 36.4)), aO(.5 * ON(tt, 60.3, 61.0, 62.4, 63.0))) });
  // ---- Oholiab engraves the plate (40.3-42.15) and sets the stitches in the frame (42.15-43.9)
  const OHW = [[0, 42.14, [OPL]], [42.14, 100, [OFR]]]; CHK('oho', OHW);
  actU(OHO, pth(OHW), { show: t => (t >= 38.0 && t < 43.9) || t >= 60.0, sp: 8, ph: 12.5, face: (tt, p) => tt >= 60.0 ? toAlt(p) : e8south(p, 12, tt),
    ex: tt => { const en = ON(tt, 40.35, 40.7, 42.0, 42.15), st = ON(tt, 42.2, 42.5, 43.8, 44.0); return e8ex(tt, 12, aOne(.8 * en), en > .01 ? { a1x: .09 * en * Math.sin(tt * 8) } : {}, aF(.85 * st), st > .01 ? { a0x: .08 * st * Math.sin(tt * 5), a1x: .08 * st * Math.sin(tt * 5 + 1.5) } : {}, aO(.5 * ON(tt, 60.3, 61.0, 62.4, 63.0))); } });
  // ---- what is added to the figures: the hand mirrors (held until they go into the basin), the mallet, the stylus and the silver in the hand of each man; the figures and tents that this episode does not use are not drawn
  const post88 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    WOM.forEach((f, k) => { if (t >= 8.9 && t < e8MT[k]) holdO(f, 1, e8Mir[k], [0, 1, .3], .055, true); });
    hold(SM1, 1, e8Mal, [0, 1, .12], e8Hamm(t));
    holdO(ITH, 1, e8Sty, [0, -.55, .8], .04, t >= 26.2 && t < 32.0);
    MEN.forEach((f, j) => holdO(f, 1, e8MC[j], [0, .15, 1], .02, t >= 46.9 && t < e8MenT(j) + .3));
  };
