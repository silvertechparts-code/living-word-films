  // ================================ the acts (Exodus 37): the workshop in the camp. Bezalel makes the ark (37:1) and the craftsmen of the camp make the other pieces (the passive verbs of the chapter): they stand north of their pieces, facing the camera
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
  const dist2 = (a, b) => Math.hypot((a.x !== undefined ? a.x : a[0]) - b[0], (a.z !== undefined ? a.z : a[1]) - b[1]);
  const e7WZ = .15, e7at = k => [e7ST[k][0], e7ST[k][1] - e7WZ];                                      // a worker's place: north of his station
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel (as in Episode 86): a tan tunic, a blue sash, bare head, dark curls and beard
  const PFM = PROPT(5833, { pants: '#e0d4b8', top: '#7a6a9a', skin: '#a8714a', hair: '#241610', beard: '#2a1a10', cloth: '#efe6d0', sash: '#b8944a' }, .43);    // the perfumer: a violet-grey tunic, a pale head cloth, a gold sash
  const W1 = CROWD[17], W2 = CROWD[19], W3 = CROWD[21], W4 = CROWD[23], W5 = CROWD[25];
  const BZP = e7at('BEN'), W1H = e7at('ANV'), W2H = e7at('FG'), W3H = e7at('TBS'), W4H = e7at('LPS'), W5H = e7at('ALT'), PFH = e7at('PRF');
  const POLE_E = [e7BNp[0] + e7AL / 2 + .15, e7BNp[1]], POLE_W = [e7BNp[0] - e7AL / 2 - .15, e7BNp[1]], BNC = [e7BNp[0], e7BNp[1]];
  const e7lifts = tt => ON(tt, 14.1, 14.5, 15.5, 15.9);                                               // the two bearers hold the poles
  const WORK = (tt, wins) => wins.reduce((a, [a0, b0, c0, d0, k]) => Math.max(a, ON(tt, a0, b0, c0, d0) * k), 0);
  const e7ex = (tt, i, wk, ...extra) => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, aF(.75 * wk), wk > .01 ? { a0x: .12 * wk * Math.sin(tt * 7 + i * 2), a1x: .1 * wk * Math.sin(tt * 6 + i) } : {}, ...extra);
  const e7south = (p, i, tt) => toP([p.x, p.z], [p.x + .12 * Math.sin(tt * .5 + i), p.z + 1.0]);
  // ---- Bezalel at the bench (37:1): he works at the ark from the first frame
  const BZW = [[0, 62.9, [BZP]]];
  act(BEZ, pth(BZW), { show: () => true, sp: 8, ph: 1.1, face: (tt, p) => e7south(p, 1, tt),
    ex: tt => e7ex(tt, 1, ON(tt, .3, .8, 59.5, 60.4) * .9, aOne(.4 * ON(tt, 17.6, 18.0, 18.5, 19.0))) });
  // ---- the craftsman at the anvil: he beats a sheet of gold from the first frame (the hook), goes with the second to lift the ark by its poles (13.3-15.9) and goes back to the gold
  const W1WINS = [[0, 13.3, [W1H]], [13.3, 14.2, [W1H, POLE_E]], [14.2, 15.8, [POLE_E]], [15.8, 16.7, [POLE_E, W1H]], [16.7, 62.9, [W1H]]]; CHK('w1', W1WINS);
  act(W1, pth(W1WINS), { show: () => true, sp: 9, ph: 2.3,
    face: (tt, p) => { if (p.mv) return null; if (dist2(p, POLE_E) < .1) return toP([p.x, p.z], BNC); return e7south(p, 2, tt); },
    ex: tt => { const hm = e7Hamm(tt) ? 1 : 0, st = e7Strike(tt) * hm; return mixA({ lx: .01 * hm + .012 * Math.sin(tt * 1.3 + 2) }, { s: 1 + .008 * st }, aF(.8 * hm + .85 * e7lifts(tt) + .4 * (1 - hm) * (1 - e7lifts(tt)) * ON(tt, 30.0, 31.0, 62.0, 63.0)), hm ? { a1x: -1.1 * st } : {}); } });
  // ---- the craftsman at the forge: he stirs the coals, helps to pour the gold into the mould (9.3-10.5), and lifts the ark with the other (13.3-15.9)
  const W2WINS = [[0, 13.3, [W2H]], [13.3, 14.2, [W2H, POLE_W]], [14.2, 15.8, [POLE_W]], [15.8, 16.7, [POLE_W, W2H]], [16.7, 62.9, [W2H]]]; CHK('w2', W2WINS);
  act(W2, pth(W2WINS), { show: t => t >= 8.7, sp: 9, ph: 3.1,
    face: (tt, p) => { if (p.mv) return null; if (dist2(p, POLE_W) < .1) return toP([p.x, p.z], BNC); return e7south(p, 3, tt); },
    ex: tt => { const stir = ON(tt, 8.8, 9.2, 9.2, 9.3) + ON(tt, 10.4, 10.8, 13.0, 13.3), pour = ON(tt, 9.1, 9.4, 10.3, 10.7); return mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + 3) }, { s: 1 + .006 * Math.sin(tt * 1.4 + 3) }, aF(.7 * stir + .9 * pour + .85 * e7lifts(tt)), stir > .01 ? { a1x: .1 * stir * Math.sin(tt * 4) } : {}); } });
  // ---- the craftsmen of the table, the lampstand, the altar and the perfumer: each stands north of his piece from the cut that opens its part of the chapter
  const stay = h => [[0, 62.9, [h]]];
  act(W3, pth(stay(W3H)), { show: t => t >= 30.0 && t < 60.0, sp: 9, ph: 4.2, face: (tt, p) => e7south(p, 4, tt),
    ex: tt => e7ex(tt, 4, WORK(tt, [[30.2, 30.7, 36.9, 37.6, .85], [37.6, 38.0, 62.0, 63.0, .3]]), aOne(.7 * ON(tt, 33.7, 34.0, 34.5, 34.8)), aOne(.7 * ON(tt, 35.2, 35.5, 35.8, 36.1))) });
  act(W4, pth(stay(W4H)), { show: t => t >= 38.0 && t < 60.0, sp: 9, ph: 5.3, face: (tt, p) => e7south(p, 5, tt),
    ex: tt => e7ex(tt, 5, WORK(tt, [[38.3, 38.7, 44.2, 44.6, .9], [44.6, 45.0, 62.0, 63.0, .3]]), aP(.5 * ON(tt, 44.6, 44.9, 45.7, 46.1))) });
  act(W5, pth(stay(W5H)), { show: t => t >= 46.0 && t < 60.0, sp: 9, ph: 6.4, face: (tt, p) => e7south(p, 6, tt),
    ex: tt => e7ex(tt, 6, WORK(tt, [[46.2, 46.6, 53.9, 54.4, .9], [54.4, 54.9, 62.0, 63.0, .3]])) });
  act(PFM, pth(stay(PFH)), { show: t => t >= 54.3 && t < 60.0, sp: 9, ph: 7.5, face: (tt, p) => e7south(p, 7, tt),
    ex: tt => { const gr = ON(tt, 54.6, 55.0, 59.8, 60.6); return mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + 7) }, { s: 1 + .006 * Math.sin(tt * 1.4 + 7) }, aF(.75 * gr), gr > .01 ? { a1x: .16 * gr * Math.sin(tt * 5.5), a0x: .06 * gr * Math.sin(tt * 3 + 1) } : {}, aOne(.5 * ON(tt, 55.7, 56.0, 56.7, 57.1))); } });
  // ---- what is added to the figures: the mallet in the hand of the craftsman at the anvil; the other figures of the camp are not used in this episode
  const post87 = t => {
    TP.forEach(f => { f.group.visible = false; }); ofc.group.visible = false; MO.group.visible = false;
    hold(W1, 1, e7Mal, [0, 1, .12], e7Hamm(t) && W1.group.visible);
  };
