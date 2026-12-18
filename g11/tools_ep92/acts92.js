  // ================================ the acts (Leviticus 2): the people of the camp. Moses, to whom the LORD speaks (2:1); the giver who prepares the grain offering and brings it (2:1-2); Aaron's sons the priests (2:2-3, 2:16), one of whom takes the handful and burns it as the token portion;
  // the baker at the oven, the griddle and the pan (2:4-7); the man with the first of the new grain (2:14-16). (Cinematic interpretation: who does what, the board, the sieve, the jug, the tray and the way they move are not in the verses.)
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
  const q9ex = (tt, i, ...extra) => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, ...extra);
  const holdO = (f, i, m, d, off, on) => { if (on && f.group.visible) { const hd = handW(f, i); dirV.set(d[0], d[1], d[2]).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x + dirV.x * off, hd.y + dirV.y * off, hd.z + dirV.z * off); m.visible = true; } else m.visible = false; };
  const SN = [5838, 5839, 5840].map((sd, k) => PROPT(sd, { pants: '#efe6d0', top: '#f4ecd8', skin: ['#b08058', '#a8714a', '#b8855a'][k], hair: '#2a1a10', beard: '#3a2a1c', cloth: null, sash: '#6a4a2a' }, .42 + .005 * k));   // the three sons of Aaron of Episodes 90 and 91
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17);
  const GV = WOM[0], BK = WOM[1], MAN = MEN[0];
  const BPx = qBPp[0], BPz = qBPp[1];
  const ropeTo = (m, a, b, on) => { m.visible = !!on; if (!on) return; dirV.set(b.x - a.x, b.y - a.y, b.z - a.z); const L = dirV.length(); dirV.normalize(); m.position.set(a.x, a.y, a.z); m.quaternion.setFromUnitVectors(UPV, dirV); m.scale.set(1, qn(L), 1); };
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const midH = (f, dy = -.43) => { const a = handW(f, 0, dy), b = handW(f, 1, dy); return a.add(b).multiplyScalar(.5); };
  // ---- Moses: at the door of the tent while the LORD tells him (0-3.9)
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t < 3.9, sp: 8, ph: 9.2, face: (tt, p) => toP([p.x, p.z], [4.0, 8.7]), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.4, 2.4, 3.0))) }); }
  // ---- the giver (WOM[0]): prepares the gift at the board (sifts the flour 3.6-5.0, pours the oil 5.0-6.5, adds the frankincense 6.5-9.0), brings the bowl to the priests (9.1-10.3), holds it for the priest (-20.4), hands what is left to the second son (-21.4) and goes (-23);
  // she is back at the board at 31.4: oil on the flat loaves (31.9-33.9), she takes away the tray with the leaven and the honey (36.5-39.1)
  { const b = [BPx - .3, BPz], h = [3.5, 10.7], s = [4.3, 10.62], wn = [BPx - .3, BPz];
    const wins = [[0, 9.1, [b]], [9.1, 10.3, [b, h]], [10.3, 20.4, [h]], [20.4, 21.4, [h, s]], [21.4, 31.3, [s]], [31.3, 38.5, [wn]], [38.5, 39.4, [wn, [BPx - .95, BPz + .2]]], [39.4, 100, [[BPx - .95, BPz + .2]]]]; CHK('gv', wins);
    actU(GV, pth(wins), { show: t => t < 23.0 || (t >= 31.4 && t < 39.5), sp: 8, ph: 14.3, face: (tt, p) => p.mv ? null : tt < 10.3 ? toP([p.x, p.z], [BPx, BPz]) : tt < 20.4 ? toP([p.x, p.z], [3.52, 10.3]) : tt < 31 ? toP([p.x, p.z], [4.52, 10.3]) : toP([p.x, p.z], [BPx, BPz]),
      ex: tt => q9ex(tt, 14, aF(.85 * ON(tt, 3.3, 3.65, 4.95, 5.2)), aOne(1.0 * ON(tt, 4.85, 5.2, 6.4, 6.7)), aOne(.8 * ON(tt, 6.6, 6.9, 8.0, 8.4)), aF(.85 * ON(tt, 8.95, 9.3, 21.3, 21.7)), aOne(.95 * ON(tt, 31.6, 31.95, 33.7, 34.1)), aF(.8 * ON(tt, 38.2, 38.6, 39.2, 39.45))) }); }
  // ---- the baker (WOM[1]) at the oven (27.55-29.5), the griddle (-30.75) and the pan (-31.8); she walks in at 27.0
  { const o = [4.85, 11.5], gr = [5.5, 11.5], p = [6.1, 11.5];
    const wins = [[0, 27.0, [[4.3, 12.5]]], [27.0, 27.5, [[4.3, 12.5], o]], [27.5, 29.4, [o]], [29.4, 29.9, [o, gr]], [29.9, 30.55, [gr]], [30.55, 31.0, [gr, p]], [31.0, 100, [p]]]; CHK('bk', wins);
    actU(BK, pth(wins), { show: t => t >= 26.9 && t < 31.85, sp: 8, ph: 15.2, face: (tt, q) => q.mv ? null : toP([q.x, q.z], tt < 29.6 ? D92.OVEN : tt < 30.8 ? D92.GRID : D92.PAN),
      ex: tt => q9ex(tt, 15, aOne(.95 * ON(tt, 27.6, 27.95, 28.8, 29.2)), aOne(.9 * ON(tt, 29.55, 29.85, 30.7, 30.95)), aF(.65 * ON(tt, 30.85, 31.1, 31.7, 31.9))) }); }
  // ---- Aaron's sons: all three at the altar from 8.0; the first takes the handful (12.7-14.0), carries it (-17.4) and lays it on the altar (17.5-18.1); he burns the token portion of the new grain (54.0-55.5) and gives the frankincense (56.7-57.6);
  // the second receives what is left (21.4), walks away with it to the door (24-26.8) and comes back with the salt (37.9-39.3, 39.9-42.3); the third stands at the altar
  { const st = [[3.52, 10.3], [4.52, 10.3], [4.0, 9.9]];
    const w0 = [[0, 16.9, [st[0]]], [16.9, 17.4, [st[0], [3.72, 10.33]]], [17.4, 100, [[3.72, 10.33]]]]; CHK('sn0', w0);
    actU(SN[0], pth(w0), { show: t => t >= 8.0, sp: 8, ph: 12.1, face: (tt, p) => p.mv ? null : tt < 10.3 ? toP([p.x, p.z], [4.0, 10.15]) : tt < 16.9 ? toP([p.x, p.z], [3.5, 10.7]) : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 12, aOne(.95 * ON(tt, 12.7, 13.1, 14.0, 14.4)), aOne(.5 * ON(tt, 14.3, 14.7, 17.3, 17.6)), aOne(.9 * ON(tt, 17.45, 17.8, 18.1, 18.6)), aF(.35 * ON(tt, 8.2, 8.8, 12.4, 12.8)), aF(.35 * ON(tt, 19.0, 19.5, 53.3, 53.7)),
        aOne(.55 * ON(tt, 53.6, 53.95, 54.9, 55.2)), aOne(.9 * ON(tt, 54.85, 55.15, 55.5, 55.9)), aOne(.7 * ON(tt, 56.6, 56.9, 57.5, 57.9)), aF(.35 * ON(tt, 57.8, 58.3, 62.4, 62.9))) });
    const ps = [BPx + .45, BPz + .15], w1 = [[0, 24.0, [st[1]]], [24.0, 26.7, [st[1], [4.15, 9.3]]], [26.7, 37.8, [[3.7, 11.8]]], [37.8, 39.3, [[3.7, 11.8], ps]], [39.3, 100, [ps]]]; CHK('sn1', w1);
    actU(SN[1], pth(w1), { show: t => (t >= 8.0 && t < 26.8) || (t >= 37.9 && t < 45.9), sp: 8, ph: 13.0, face: (tt, p) => p.mv ? null : tt < 24 ? toP([p.x, p.z], tt < 21.0 ? [4.0, 10.15] : [4.3, 10.62]) : toP([p.x, p.z], [BPx, BPz]),
      ex: tt => q9ex(tt, 13, aF(.35 * ON(tt, 8.2, 8.8, 20.5, 20.9)), aF(.85 * ON(tt, 20.9, 21.5, 26.5, 26.8)), aOne(.9 * ON(tt, 40.0, 40.4, 41.9, 42.3)), aF(.35 * ON(tt, 42.2, 42.8, 45.4, 45.9))) });
    const w2 = [[0, 100, [st[2]]]]; CHK('sn2', w2);
    actU(SN[2], pth(w2), { show: t => t >= 8.0, sp: 8, ph: 14.1, face: (tt, p) => toP([p.x, p.z], [4.0, 10.15]), ex: tt => q9ex(tt, 14, aF(.4 * ON(tt, 8.2, 8.8, 62.4, 62.9))) }); }
  // ---- the man with the first of the new grain (2:14): he brings the sheaf (45.0-47.6), lays it down, roasts the ears on the griddle (48-50.3) and crushes them in the mortar (50.8-53.9)
  { const gr = [5.45, 11.5], p = [6.05, 11.5], w = [[0, 45.0, [[7.0, 13.2]]], [45.0, 47.5, [[7.0, 13.2], [5.6, 11.85]]], [47.5, 48.0, [[5.6, 11.85], gr]], [48.0, 50.2, [gr]], [50.2, 50.8, [gr, p]], [50.8, 100, [p]]]; CHK('man', w);
    actU(MAN, pth(w), { show: t => t >= 45.0 && t < 53.95, sp: 8, ph: 16.4, face: (tt, q) => q.mv ? null : toP([q.x, q.z], tt < 50.4 ? D92.GRID : D92.PAN),
      ex: tt => q9ex(tt, 16, aF(.9 * ON(tt, 45.0, 45.4, 47.5, 47.9)), aOne(.6 * ON(tt, 48.2, 48.5, 50.0, 50.3)), aOne(.8 * ON(tt, 50.7, 51.0, 53.6, 53.9)), { a1x: .35 * Math.sin(tt * 9.5) * ON(tt, 50.9, 51.2, 53.4, 53.8) }, aOne(.5 * ON(tt, 51.5, 51.8, 52.6, 52.9))) }); }
  // ---- what is added to the figures: the bowl and what is in it, the sieve, the jug and the oil, the token portion, the loaves, the tray, the salt, the sheaf, the ears, the mortar and the pestle; the figures and tents that this episode does not use are not drawn
  const hold92 = (v, o) => { v.position.set(o.x, o.y, o.z); };
  const falling = (ms, t, t0, t1, from, to, k0 = 0) => { ms.forEach((m, k) => { const u = (t - t0 - .09 * (k - k0)) / (t1 - t0 - .09 * ms.length), ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; m.position.set(lerp(from.x, to.x, u) + .01 * Math.sin(k * 3 + t * 5), lerp(from.y, to.y, u * u), lerp(from.z, to.z, u) + .008 * Math.cos(k * 2)); }); };
  const post92 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AA.group.visible = false;
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    // ---- the board with its things (2:1): the cloth, the dish of frankincense, the jug, the loaves, the tray with the leaven and the honey, the dish of salt
    qBdM.visible = t < 45.9; const bx = BPx, bz = BPz, top = qBT;
    // the bowl: on the board (0-9.1), in the hands of the giver (9.1-21.4), in the hands of the second son (21.4-26.7)
    { const uF = smooth(3.7, 4.9, t), uO = smooth(5.6, 6.4, t), uK = smooth(6.9, 7.8, t) * (1 - smooth(16.0, 16.9, t)), tk = 1 - .22 * smooth(13.4, 14.0, t);
      const hand = t >= 9.1 && t < 21.4 ? GV : t >= 21.4 && t < 26.7 ? SN[1] : null;
      let on = t < 26.7;
      if (hand && !hand.group.visible) on = false;
      if (!hand) qBw.position.set(bx - .04, top, bz); else { const m = midH(hand, -.46); qBw.position.set(m.x, m.y - .02, m.z); }
      qBw.visible = on; qMound.visible = on && uF > .01; qMound.scale.setScalar(qn(uF * tk)); qOilF.visible = on && uO > .01; qOilF.scale.set(qn(uO * tk), 1, qn(uO * tk)); qFrk.visible = on && uK > .01; qFrk.scale.setScalar(qn(uK)); }
    // the dish of frankincense, the jug (on the board, or in the hand of the giver), the sieve
    { qFrD.visible = t >= 3.4 && t < 9.1; qFrD.position.set(bx - .2, top, bz + .1); qFrDh.scale.setScalar(1 - .5 * smooth(6.7, 7.6, t));
      const gj = GV.group.visible && ((t >= 4.8 && t < 6.7) || (t >= 31.6 && t < 33.9));
      if (gj) { const hd = handW(GV, 1), tgt = t < 10 ? V3(bx - .04, top + .1, bz) : V3(bx + .1, top + .06, bz); dirV.set(tgt.x - hd.x, 0, tgt.z - hd.z).normalize(); holdO(GV, 1, qJug, [dirV.x * .85, .5, dirV.z * .85], .02, true);
        const mouth = V3(qJug.position.x + dirV.x * .072, qJug.position.y + .094, qJug.position.z + dirV.z * .072); const on = (t >= 5.45 && t < 6.45) || (t >= 32.3 && t < 33.6); ropeTo(qOilS, mouth, tgt, on); }
      else { qJug.visible = t >= 3.4 && t < 33.9; qJug.position.set(bx + .26, top, bz + .09); qJug.quaternion.identity(); qOilS.visible = false; }
      const sv = GV.group.visible && t >= 3.6 && t < 5.15; if (sv) { const m = midH(GV, -.47); qSv.position.set(m.x, m.y + .03, m.z); } qSv.visible = sv;
      ropeTo(qFlS, V3(bx - .04, top + .2, bz), V3(bx - .04, top + .075, bz), sv && t >= 3.8 && t < 4.95); }
    // the frankincense that the giver adds (6.9-7.8): a few specks fall from her hand onto the flour
    falling(qFSp.slice(0, 5), t, 6.8, 7.9, V3(bx - .12, top + .24, bz), V3(bx - .04, top + .1, bz));
    // ---- the token portion (2:2): the handful in the hand of the first son (13.5-17.5), then on the altar (18.1-19.6), then the embers
    { const f = SN[0], vis = f.group.visible, k1 = t >= 13.5 && t < 18.1, tp = smooth(17.5, 18.1, t);
      if (vis && k1) { const hd = handW(f, 1, -.42), a = V3(hd.x, hd.y + .02, hd.z), b = V3(qAX, qALtop + .014, qAZ); qTk.position.set(lerp(a.x, b.x, tp), lerp(a.y, b.y, tp) + .07 * Math.sin(Math.PI * tp), lerp(a.z, b.z, tp)); }
      qTk.visible = vis && k1; qTk.scale.setScalar(qn(smooth(13.4, 13.7, t))); qTkF.visible = t >= 16.2; qTkF.scale.setScalar(qn(smooth(16.0, 16.9, t)));
      qSet(qTkG, qTk.visible ? .7 * smooth(16.5, 17.2, t) : 0); if (qTk.visible) qTkG.position.set(qTk.position.x, qTk.position.y + .05, qTk.position.z);
      qTkA.visible = (t >= 18.1 && t < 19.6) || (t >= 55.4 && t < 57.2); qTkA.scale.setScalar(qn(t < 30 ? 1 - .5 * smooth(18.6, 19.5, t) : 1 - .5 * smooth(56.3, 57.1, t)) * (t < 30 ? qPop(t, 18.1, .3) : qPop(t, 55.4, .3)));
      qTkE.visible = t >= 19.5 && t < 54.9 || t >= 57.0; qTkE.scale.setScalar(qn(t < 30 ? smooth(19.2, 19.7, t) : 1 + .0)); }
    // the token portion of the new grain (54.1-55.5): in the hand of the first son, then on the altar
    { const f = SN[0], vis = f.group.visible && t >= 53.8 && t < 55.5;
      if (vis) { const hd = handW(f, 1, -.42), a = V3(hd.x, hd.y + .02, hd.z), b = V3(qAX, qALtop + .014, qAZ), tp = smooth(54.9, 55.4, t); qTk.visible = true; qTk.scale.setScalar(qn(smooth(53.8, 54.1, t))); qTk.position.set(lerp(a.x, b.x, tp), lerp(a.y, b.y, tp) + .07 * Math.sin(Math.PI * tp), lerp(a.z, b.z, tp)); qTkF.visible = true; qTkF.scale.setScalar(1); qSet(qTkG, .55); qTkG.position.set(qTk.position.x, qTk.position.y + .05, qTk.position.z); }
      else if (t >= 53.8) { /* (the first token portion handled above) */ } }
    // the frankincense on the fire (2:16): specks from the hand of the first son fall onto the flames (56.8-57.7), gold sparks rise (57.2-58.4)
    { const f = SN[0], hd = f.group.visible ? handW(f, 0, -.42) : V3(3.7, .35, 10.3);
      qFSp.slice(0, 4).forEach((m, k) => { const u = (t - 56.8 - .12 * k) / .6, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; m.position.set(lerp(hd.x, qAX, u), lerp(hd.y + .02, qALtop + .1, u * u), lerp(hd.z, qAZ, u)); });
      qFSp.slice(4, 8).forEach((m, k) => { const u = (t - 57.3 - .15 * k) / 1.0, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; m.position.set(qAX + .05 * Math.sin(k * 2.3 + u * 6), qALtop + .12 + .45 * u, qAZ + .04 * Math.cos(k * 1.7)); m.scale.setScalar(1.2 * (1 - u)); }); }
    // ---- the flat loaves (2:4-5): on the oven shelf (28.0-), on the griddle (29.9-), in the pan (31.2-), four on the board (31.9-)
    { const bk = BK.group.visible, hd = bk ? handW(BK, 1, -.42) : V3(qOVp[0], .2, qOVp[1] + .4);
      const tr = (a, b, u) => V3(lerp(a.x, b.x, u), lerp(a.y, b.y, u), lerp(a.z, b.z, u));
      const lo = V3(qOVp[0], qOvY + .045, qOVp[1] + .165), lg = V3(qGRp[0], qGrY + .083, qGRp[1]), lp = V3(qPNp[0], qPnY + .092, qPNp[1]);
      qLf[0].visible = t >= 27.7 && t < 45.9; { const u = smooth(28.2, 28.9, t); qLf[0].position.copy(t < 28.9 ? tr(V3(hd.x, hd.y + .02, hd.z), lo, u) : lo); }
      qLf[1].visible = t >= 29.55 && t < 45.9; { const u = smooth(29.9, 30.3, t); qLf[1].position.copy(t < 30.3 ? tr(V3(hd.x, hd.y + .02, hd.z), lg, u) : lg); qLf[1].rotation.z = Math.PI * smooth(30.5, 30.8, t); qLf[1].position.y += .012 * Math.sin(Math.PI * smooth(30.5, 30.8, t)); }
      qLf[2].visible = t >= 30.85 && t < 45.9; { const u = smooth(31.1, 31.5, t); qLf[2].position.copy(t < 31.5 ? tr(V3(hd.x, hd.y + .02, hd.z), lp, u) : lp); }
      for (let k = 3; k < 7; k++) { const t0 = 31.95 + .4 * (k - 3); qLf[k].visible = t >= t0 && t < 45.9; qLf[k].position.set(bx + .1 + .006 * (k - 3), top + .006 + .009 * (k - 3), bz); qLf[k].scale.setScalar(qn(qPop(t, t0, .25) * smooth(t0, t0 + .08, t))); } }
    // the tray with the leaven and the honey (2:11), carried away by the giver (37.3-39.2); the dish of salt (2:13)
    { const on = t >= 36.3 && t < 39.4; const take = GV.group.visible && t >= 38.45, m = take ? midH(GV, -.46) : V3(bx - .17, top, bz); qLev.visible = qHny.visible = on;
      qLev.position.set(take ? m.x : bx - .17, take ? m.y - .01 : top, take ? m.z : bz - .03); qHny.position.set(take ? m.x + .03 : bx - .1, take ? m.y - .01 : top, take ? m.z + .04 : bz + .09);
      qSa.visible = t >= 39.4 && t < 45.9; qSa.position.set(bx + .22, top, bz - .07);
      const sn = SN[1], hd = sn.group.visible ? handW(sn, 1, -.42) : V3(bx + .3, top + .2, bz);
      qSG.forEach((s, k) => { const u = (t - 40.3 - .1 * k) / .9, ok = u > 0 && u < 1 && t < 42.4; s.visible = ok; if (!ok) return; s.position.set(lerp(hd.x, bx + .1 + .01 * k, u), lerp(hd.y, top + .06, u * u), lerp(hd.z, bz + .01 * (k - 4), u)); }); }
    // the holy glow on the bowl (2:3, "most holy")
    { const f = SN[1], on = f.group.visible && t >= 21.4 && t < 26.7, a = .5 * ON(t, 22.9, 23.4, 24.4, 25.4); if (on) { const m = midH(f, -.46); qHoly.position.set(m.x, m.y + .06, m.z); } qSet(qHoly, on ? a : 0); }
    // ---- the oven, the griddle, the pan (2:4-7), the mortar (2:14-15): embers under each, the smoke of the roasting
    { qOvM.visible = qGrM.visible = true; qPnM.visible = t < 45.9; qMoM.visible = t >= 45.9; const fl = qFl(t);
      qSet(qOvGl, (.15 + .75 * ON(t, 26.8, 27.6, 29.6, 31.6)) * fl); qSet(qGrGl, (.1 + .7 * ON(t, 29.0, 29.6, 31.2, 32.5) + .8 * ON(t, 47.0, 47.8, 50.8, 52.0)) * fl); qSet(qPnGl, qPnM.visible ? (.1 + .7 * ON(t, 30.4, 30.9, 31.8, 33.0)) * fl : 0);
      qSheaf.visible = t < 45.9;
      const mn = MAN.group.visible, sh = mn && t >= 45.0 && t < 47.9;
      if (sh) { const m = midH(MAN, -.46); qSheaf2.position.set(m.x, m.y - .02, m.z); qSheaf2.rotation.set(0, 0, 1.2); } else if (t >= 47.9) { const u = smooth(47.6, 48.0, t); qSheaf2.position.set(lerp(5.5, 5.15, u), hC(5.15, 11.75) + .03 * (1 - u), 11.75); qSheaf2.rotation.set(0, .5, 1.45); }
      qSheaf2.visible = (sh || t >= 47.9) && t < 53.95; qSheaf2.scale.setScalar(.9);
      const eF = ON(t, 48.0, 48.3, 49.2, 49.9), eR = ON(t, 49.2, 49.9, 50.4, 50.6); qEaF.visible = eF > .01; qEaF.scale.setScalar(qn(eF)); qEaR.visible = eR > .01; qEaR.scale.setScalar(qn(eR));
      const ks = ON(t, 48.4, 49.0, 50.2, 50.9) * .8; qGS.forEach((o, k) => { const q = ((t * .5 + o.ph) % 1 + 1) % 1; o.m.visible = ks > .02; o.m.position.set(qGRp[0] + .02 * Math.sin(k * 2 + t), qGrY + .1 + .22 * q, qGRp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .03 * q); o.m.material.opacity = .45 * ks * Math.sin(Math.PI * q); });
      // the mortar: the crushed grain (50.6-), the oil (51.66-52.6), the frankincense (52.1-); the pestle in the hand of the man (50.9-53.9)
      qMoG.visible = t >= 50.5; qMoG.scale.setScalar(qn(smooth(50.5, 51.0, t) * (1 + .1 * Math.sin(t * 9.5) * ON(t, 50.9, 51.2, 53.4, 53.8)))); qMoFr.visible = t >= 52.1; qMoFr.scale.setScalar(qn(smooth(52.1, 52.7, t)));
      const pn = mn && t >= 50.8 && t < 53.95; holdO(MAN, 1, qPst, [0, 1, 0], .0 + .035 * Math.max(0, Math.sin(t * 9.5)), pn); if (pn) qPst.position.y += .04;
      const jg = mn && t >= 51.6 && t < 52.8; if (jg) { const hd = handW(MAN, 0), tgt = V3(qPNp[0], qPnY + .12, qPNp[1]); dirV.set(tgt.x - hd.x, 0, tgt.z - hd.z).normalize(); holdO(MAN, 0, qJug, [dirV.x * .85, .5, dirV.z * .85], .02, true); qJug.scale.setScalar(.65);
        const mouth = V3(qJug.position.x + dirV.x * .072, qJug.position.y + .094, qJug.position.z + dirV.z * .072); ropeTo(qOilS, mouth, tgt, t >= 51.9 && t < 52.6); }
      else if (t >= 45.9) { if (!(t < 45.9)) { qJug.visible = false; } } }
    // the glow of the acceptance is not used in this episode
    qSet(qAcc, 0);
  };
