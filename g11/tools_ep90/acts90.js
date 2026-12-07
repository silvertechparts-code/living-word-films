  // ================================ the acts (Exodus 40): the people of the camp. Moses (40:1-38), who does everything just as the LORD commanded him; Aaron and his sons (40:12-15), washed, dressed and anointed;
  // the unnamed helpers at the setting up of the dwelling (40:2, 40:17-19); the Israelites who set out when the cloud lifts and who see the cloud by day and the fire by night (40:36-38).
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
  const aUp = k => k > .001 ? { a0x: -2.55 * k, a1x: -2.55 * k, a0z: -.32 * k, a1z: .32 * k } : {};                                   // both arms raised
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#3a5a9a' }, .44);       // Aaron: white linen, a grey beard (the same Aaron as in Episode 89)
  const SN = [5838, 5839, 5840].map((sd, k) => PROPT(sd, { pants: '#efe6d0', top: '#f4ecd8', skin: ['#b08058', '#a8714a', '#b8855a'][k], hair: '#2a1a10', beard: '#3a2a1c', cloth: null, sash: '#6a4a2a' }, .42 + .005 * k));
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = CROWD.slice(0, 3), HBS = CROWD.slice(17, 31);
  const qDressAll = [...qDress(AAR, 'aaron', 0), ...SN.flatMap((f, k) => qDress(f, 'son', k))];
  const qPriShow = t => t >= 18.8 && t < 26.8;
  // the glow of the anointing over the heads of the priests (40:13-15)
  const qHd = [AAR, ...SN].map(() => qGlow(0, 0, 0, .2, '#ffe090'));
  // ---- Moses: at the marked place (0.5-4.35), near the dwelling while it is raised (4.35-7.9), (not seen while the LORD names the pieces 7.9-15.5), at the basin pouring the water (15.5-17.8), anointing (17.8-18.8), beside the priests (18.8-20.65),
  //      at the anointing of the priests (20.65-23.6), into the dwelling (23.6-26.8), at the ark with the tablets (26.8-28.9), hanging the veil (28.9-30.4), at the door: the bread, the lamps, the incense (30.4-36.4), outside: the work is finished (36.4-39),
  //      the cloud and the glory (39-44.6), at the door he cannot enter (44.6-50), the cloud lifts (50-52.4), leads Israel (52.4-55.4), under the fire at night (55.4-)
  { const wins = [[0, 4.35, [[4.15, 9.62]]], [4.35, 15.5, [[4.62, 10.05]]], [15.5, 17.8, [[4.27, 9.62]]], [17.8, 18.8, [[4.5, 10.0]]], [18.8, 20.65, [[3.42, 9.66]]], [20.65, 23.6, [[3.92, 10.75]]], [23.6, 26.8, [[4.0, 10.7], [4.0, 9.7], [3.9, 8.7], [3.72, 8.5]]],
      [26.8, 28.4, [[3.72, 8.5]]], [28.4, 28.9, [[3.72, 8.5], [3.76, 8.6]]], [28.9, 30.4, [[3.76, 8.6]]], [30.4, 31.4, [[3.76, 8.6], [4.0, 9.35]]], [31.4, 33.9, [[4.0, 9.35]]], [33.9, 34.4, [[4.0, 9.35], [4.5, 9.3]]], [34.4, 36.4, [[4.5, 9.3]]],
      [36.4, 37.4, [[4.5, 9.3], [4.45, 10.0]]], [37.4, 43.0, [[4.45, 10.0]]], [43.0, 43.4, [[4.45, 10.0], [4.75, 9.8]]], [43.4, 44.6, [[4.75, 9.8]]], [44.6, 52.4, [[4.3, 9.6]]], [52.4, 55.4, [[5.5, 11.3], [7.3, 11.4]]], [55.4, 100, [[4.0, 10.6]]]]; CHK('mo', wins);
    const FC = (tt, p) => p.mv ? null : tt < 4.35 ? toP([p.x, p.z], [4.15, 7.9]) : tt < 15.5 ? toP([p.x, p.z], [4.0, 8.6]) : tt < 17.8 ? toP([p.x, p.z], [4.0, 9.62]) : tt < 18.8 ? toP([p.x, p.z], [4.0, 10.15]) : tt < 20.65 ? toP([p.x, p.z], [3.72, 9.66]) : tt < 23.6 ? toP([p.x, p.z], [4.2, 10.75])
      : tt < 28.4 ? toP([p.x, p.z], [4.0, 7.98]) : tt < 37.4 ? toP([p.x, p.z], [4.0, 8.6]) : tt < 52.4 ? toP([p.x, p.z], [4.0, 8.6]) : tt < 55.4 ? null : toP([p.x, p.z], [4.0, 8.45]);
    actU(MO, pth(wins), { show: t => (t >= .5 && t < 7.9) || t >= 15.5, sp: 8, ph: 9.2, face: FC,
      ex: tt => q9ex(tt, 9, aP(.5 * ON(tt, 2.4, 2.8, 4.1, 4.34)), aP(.4 * ON(tt, 4.5, 5.0, 7.0, 7.8)), aOne(.95 * ON(tt, 15.9, 16.2, 17.5, 17.8)), aOne(.7 * ON(tt, 17.95, 18.2, 18.7, 18.8)), aOne(.6 * ON(tt, 20.2, 20.4, 20.9, 21.1)), aOne(.6 * ON(tt, 21.3, 21.5, 22.9, 23.2)),
        aOne(.5 * ON(tt, 26.95, 27.3, 28.2, 28.45)), aUp(.55 * ON(tt, 29.0, 29.4, 29.9, 30.3)), aF(.4 * ON(tt, 31.5, 31.9, 32.6, 33.0)), aOne(.55 * ON(tt, 33.3, 33.5, 33.8, 34.0)), aF(.45 * ON(tt, 34.45, 34.7, 35.6, 36.0)), aO(.5 * ON(tt, 37.4, 37.8, 38.8, 39.2)),
        aO(.7 * ON(tt, 41.9, 42.4, 43.0, 43.3)), aP(.6 * ON(tt, 45.0, 45.4, 46.5, 46.9)), aP(.4 * ON(tt, 50.2, 50.6, 51.8, 52.3)), aP(.5 * ON(tt, 52.6, 53.0, 54.6, 55.3)), aF(.45 * ON(tt, 56.0, 56.4, 62.4, 62.8))) }); }
  // ---- Aaron (40:12-15): at the basin (18.8-19.7), in the new garments (19.7-20.65), anointed in the row (20.65-23.6), waiting (-26.8)
  { const wins = [[0, 20.65, [[3.72, 9.64]]], [20.65, 100, [[4.2, 10.75]]]]; CHK('aar', wins);
    actU(AAR, pth(wins), { show: t => qPriShow(t), sp: 8, ph: 11.4, face: (tt, p) => tt < 19.7 ? toP([p.x, p.z], [4.0, 9.64]) : tt < 20.65 ? toP([p.x, p.z], [p.x + .1 * Math.sin(tt * .8), p.z + 1.0]) : toP([p.x, p.z], [3.92, 10.75]),
      ex: tt => q9ex(tt, 11, aOne(.8 * ON(tt, 18.9, 19.1, 19.6, 19.7)), aF(.4 * ON(tt, 20.0, 20.3, 20.6, 20.64)), aF(.4 * ON(tt, 20.9, 21.2, 23.3, 23.6))) }); }
  // ---- the sons of Aaron (40:12-15)
  SN.forEach((f, k) => { const w0 = [[4.28, 9.64], [4.4, 9.88], [3.58, 9.88]][k], w1 = [[4.45, 10.78], [4.68, 10.8], [4.9, 10.8]][k], wins = [[0, 20.65, [w0]], [20.65, 100, [w1]]]; CHK('sn' + k, wins);
    actU(f, pth(wins), { show: t => qPriShow(t), sp: 8, ph: 12.1 + k * .9, face: (tt, p) => tt < 20.65 ? toP([p.x, p.z], [4.0, 9.64]) : toP([p.x, p.z], [3.92, 10.75]),
      ex: tt => q9ex(tt, 12 + k, k === 0 ? aOne(.8 * ON(tt, 19.0, 19.2, 19.6, 19.7)) : {}, aF(.4 * ON(tt, 21.9, 22.3, 23.3, 23.6))) }); });
  // ---- the unnamed helpers while the dwelling is raised (4.35-7.9)
  [[3.28, 8.15], [4.72, 8.3], [3.28, 9.2], [4.72, 9.35]].forEach((pp, k) => { const f = MEN[k], wins = [[0, 100, [pp]]]; CHK('wk' + k, wins);
    actU(f, pth(wins), { show: t => t >= 4.35 && t < 7.9, sp: 8, ph: 14.2 + k * 1.3, face: (tt, p) => toP([p.x, p.z], [4.0, 8.55]),
      ex: tt => q9ex(tt, 14 + k, aOne(.75 * ON(tt, 4.9 + .3 * k, 5.2 + .3 * k, 7.0, 7.5)), ON(tt, 4.9, 5.2, 7.0, 7.5) > .01 ? { a1x: .1 * Math.sin(tt * 4.4 + k * 1.7) } : {}) }); });
  // ---- Israel (40:36-38): sets out behind Moses (52.4-55.4); at night they stand in the court and look up at the fire (55.4-)
  const CR = [...MEN.slice(4, 8), ...HBS.slice(0, 6), WOM[0], WOM[1]];
  CR.forEach((f, k) => { const s0 = [2.3 + .25 * k, 11.15 + .12 * ((k % 3) - 1)], s1 = [s0[0] + 1.6, s0[1]], np = k < 8 ? [2.9 + .33 * k, 10.95] : [3.2 + .5 * (k - 8) + .1, 11.3], wins = [[0, 52.4, [s0]], [52.4, 55.4, [s0, s1]], [55.4, 100, [np]]]; CHK('cr' + k, wins);
    actU(f, pth(wins), { show: t => t >= 52.4, sp: 9, ph: 16.3 + k * .8, face: (tt, p) => p.mv ? null : tt < 55.4 ? toP([p.x, p.z], [p.x + 1, p.z]) : toP([p.x, p.z], [4.0, 8.45]),
      ex: tt => q9ex(tt, 16 + k, aF(.3 * ON(tt, 56.4 + .1 * k, 56.9 + .1 * k, 61.5, 62.4))) }); });
  // ---- what is added to the figures: the jar and the stream, the flask of oil; the heads of the priests; the figures and tents that this episode does not use are not drawn
  const post90 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    { const pr = smooth(15.6, 16.1, t); holdO(MO, 1, qJar, [0, lerp(1, -.25, pr), lerp(.3, 1, pr)], .04, t >= 15.6 && t < 17.8);
      if (qJar.visible && t >= 16.1 && t < 17.6) { const top = qJar.position.y + .0, bot = qBSy + (.1 + .007 * smooth(16.1, 17.5, t)) * qBSS + .003; qStr.visible = top > bot + .01; qStr.position.set(qJar.position.x + dirV.x * .088, bot, qJar.position.z + dirV.z * .088); qStr.scale.set(1, Math.max(.001, top - bot), 1); }
      else qStr.visible = false; }
    holdO(MO, 1, qFk, [0, .9, .3], .03, t >= 17.85 && t < 18.9);
    [AAR, ...SN].forEach((f, k) => { const on = qPriShow(t) && f.group.visible, a = k === 0 ? ON(t, 20.24, 20.5, 20.9, 21.3) : ON(t, 21.3 + .2 * (k - 1), 21.55 + .2 * (k - 1), 22.0 + .2 * (k - 1), 22.4 + .2 * (k - 1)), b = .22 * ON(t, 21.9, 22.3, 23.2, 23.6);
      qHd[k].position.set(f.group.position.x, f.group.position.y + f.sc * 1.12, f.group.position.z); qSet(qHd[k], on ? Math.min(1, .8 * a + b) : 0); });
  };
