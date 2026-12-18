  // ================================ the acts (Leviticus 4): the people of the camp. Moses, to whom the LORD speaks (4:1); the anointed priest Aaron with his young bull (4:3-12); the elders of the community with theirs (4:13-21); a ruler with his male goat (4:22-26);
  // an ordinary person with his lamb (4:27-35); Aaron's sons the priests, who lay the fat on the altar and make atonement; the community in the yard. (Cinematic interpretation: who does what, the bowl, the platter, the ropes and the way they move are not in the verses; the slaughter is not shown.)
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
  const ropeTo = (m, a, b, on) => { m.visible = !!on; if (!on) return; dirV.set(b.x - a.x, b.y - a.y, b.z - a.z); const L = dirV.length(); dirV.normalize(); m.position.set(a.x, a.y, a.z); m.quaternion.setFromUnitVectors(UPV, dirV); m.scale.set(1, qn(L), 1); };
  const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const midH = (f, dy = -.43) => { const a = handW(f, 0, dy), b = handW(f, 1, dy); return a.add(b).multiplyScalar(.5); };
  const anPos = (o, t, L, y) => { const p = kp(t, o.keys), hd = o.hd != null ? o.hd : hdgAt(o.keys, t); return new THREE.Vector3(p.x + Math.sin(hd) * L, gAt(p.x, p.z) + y, p.z + Math.cos(hd) * L); };
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = CROWD.slice(0, 3), HBS = CROWD.slice(17, 31);
  const aUp = k => k > .001 ? { a1x: -2.45 * k, a1z: -.2 * k } : {};      // one hand raised over a bowed head
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const RU = PROPT(5851, { pants: '#d8ccb0', top: '#7a6a52', skin: '#a8714a', hair: '#2a1a10', beard: '#3a2a1c', cloth: '#c8b48c', mantle: '#6a5a44', sash: '#5a4a30' }, .47);   // the ruler, in a plain cloak
  const FM = PROPT(5852, { pants: '#e0d4b8', top: '#a8987a', skin: '#b8855a', hair: '#3a2a1a', beard: '#4a3a2a', cloth: '#d8c9a8', sash: '#6a4a2a' }, .44);                   // the ordinary person
  const EL = HBS.slice(0, 4);   // the elders
  // ---- the animals: the herd (west), the flock (east), and the four gifts: the young bull of the priest (4:3), the young bull of the community (4:14), the male goat of the ruler (4:23) and the lamb of the ordinary person (4:32)
  const AN_H = [[1.55, 11.05, 'ox', 9161, 2.2], [2.0, 11.75, 'ox', 9162, 1.1], [2.75, 11.6, 'ox', 9163, 3.6], [1.2, 11.55, 'ox', 9164, .4]];
  AN_H.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: .55, show: t => t < 62.95, hd }));
  const AN_F = [[6.3, 11.0, 'sh', 9171, 4.2], [6.8, 11.45, 'sh', 9172, 5.0], [7.25, 10.9, 'sh', 9173, 3.4], [6.1, 11.65, 'sh', 9174, 4.6], [6.9, 11.95, 'sh', 9175, 3.9], [7.4, 11.55, 'sh', 9176, 5.4], [5.85, 11.25, 'go', 9177, 4.4], [7.3, 11.25, 'go', 9178, 3.0]];
  AN_F.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: k === 'go' ? .5 : .46, show: t => t < 62.95, hd }));
  const BULL = addAn(mkAn('ox', 9150), [[0, 2.2, 11.3, 'L'], [11.9, 2.2, 11.3, 'L'], [13.0, 2.85, 10.95, 'L'], [13.9, 3.45, 10.58, 'L'], [16.4, 3.45, 10.58, 'L'], [17.2, 2.7, 11.1, 'L']], { sc: .5, show: t => t < 17.3 });
  const BULL2 = addAn(mkAn('ox', 9153), [[0, 1.5, 12.2, 'L'], [24.9, 1.5, 12.2, 'L'], [25.7, 2.7, 11.4, 'L'], [26.3, 3.45, 10.62, 'L'], [30.2, 3.45, 10.62, 'L'], [31.3, 2.3, 11.6, 'L']], { sc: .5, show: t => t >= 22.55 && t < 31.4 });
  const GOAT = addAn(mkAn('go', 9152), [[0, 6.9, 11.7, 'L'], [32.7, 6.9, 11.7, 'L'], [34.5, 5.3, 11.1, 'L'], [35.4, 4.6, 10.72, 'L'], [36.6, 4.6, 10.72, 'L'], [37.5, 5.5, 11.3, 'L']], { sc: .46, show: t => t >= 30.55 && t < 37.65 });
  const LAMB = addAn(mkAn('sh', 9151), [[0, 4.4, 11.75, 'L'], [38.2, 4.4, 11.75, 'L'], [39.6, 4.6, 11.1, 'L'], [40.9, 4.62, 10.55, 'L'], [52.3, 4.62, 10.55, 'L']], { sc: .42, show: t => t >= 35.55 && t < 52.4 });
  // ---- Moses: at the door of the tent while the LORD tells him (0-8.4)
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t < 8.4, sp: 8, ph: 9.2, face: (tt, p) => toP([p.x, p.z], [4.0, 8.7]), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.4, 6.4, 7.4))) }); }
  // ---- the ordinary person, alone at first (0-4.3): he crosses the yard, stops, and bows his head (4:2: a sin committed unintentionally)
  { const wins = [[0, 2.7, [[4.0, 13.4], [4.0, 11.6]]], [2.7, 100, [[4.0, 11.6]]]]; CHK('fm1', wins);
    actU(FM, pth(wins), { show: t => t < 4.3, sp: 8, ph: 14.2, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 9.3]), ex: tt => q9ex(tt, 14, lean(.2 * ON(tt, 2.95, 3.5, 4.2, 4.3)), aF(.4 * ON(tt, 2.8, 3.3, 4.2, 4.3))) }); }
  // ---- Aaron, the anointed priest (4:3): he comes out of the tent (8.9), goes to the herd (10.1-11.9), leads the young bull to the altar (11.9-13.9), lays his hand on its head (15.0-16.3) (the bull is led away: the slaughter is not shown),
  // carries the bowl of the blood to the door of the tent (16.4-18.3) and stands before the LORD with it (18.3-19.5), then steps back to the altar (19.5-20.6)
  { const wins = [[0, 10.1, [[4.0, 9.32]]], [10.1, 11.9, [[4.0, 9.32], [3.2, 10.2], [2.55, 11.4]]], [11.9, 13.9, [[2.55, 11.4], [3.3, 10.78], [3.78, 10.32]]], [13.9, 16.4, [[3.78, 10.32]]], [16.4, 18.3, [[3.78, 10.32], [3.55, 9.9], [3.55, 9.5], [4.0, 9.3]]],
      [18.3, 19.5, [[4.0, 9.3]]], [19.5, 20.6, [[4.0, 9.3], [4.45, 9.4], [4.45, 9.85]]], [20.6, 50.5, [[4.45, 9.85]]], [50.5, 52.0, [[4.45, 9.85], [4.45, 9.4], [4.0, 9.3]]], [52.0, 100, [[4.0, 9.3]]]]; CHK('aa', wins);
    actU(AA, pth(wins), { show: t => t >= 8.9, sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : tt < 10.1 ? toP([p.x, p.z], [4.0, 12.5]) : tt < 13.9 ? null : tt < 16.4 ? toP([p.x, p.z], [3.45, 10.58]) : tt < 19.5 ? toP([p.x, p.z], [4.0, 8.5]) : tt < 50.5 ? toP([p.x, p.z], [4.0, 10.15]) : toP([p.x, p.z], [4.0, 12.5]),
      ex: tt => q9ex(tt, 31, aF(.3 * ON(tt, 9.2, 9.7, 10.0, 10.3)), aOne(.5 * ON(tt, 11.9, 12.3, 13.5, 13.9)), aOne(1.0 * ON(tt, 15.0, 15.35, 15.9, 16.3)), lean(.1 * ON(tt, 15.9, 16.2, 16.4, 16.6)), aF(.45 * ON(tt, 17.3, 17.7, 19.3, 19.7)), lean(.08 * ON(tt, 18.4, 18.7, 19.2, 19.5)), aF(.3 * ON(tt, 52.0, 52.6, 62.4, 62.9))) }); }
  // ---- Aaron's sons the priests: the first comes to the altar (17.9-19.2), carries the platter with the fat (19.3-20.6) and lays it on the wood (20.45), then steps back; the second does the same for the bull of the community (27.0-30.9)
  // and makes atonement over the ordinary person (48.0-50.6): his hand is raised over the head of the man who bows
  const spP = [[3.78, 9.12], [4.0, 9.1], [4.22, 9.12]], stP = [[3.52, 10.3], [4.52, 10.3]], pS = [[3.3, 9.9], [4.78, 9.9]];
  const PL = [[19.3, 20.6], [28.2, 29.4]], PLP = [20.5, 29.3], PLW = [0, 1];                                            // when the platter is held, when the fat is laid on the altar, and which son holds it
  { const wins = [[0, 17.9, [spP[0]]], [17.9, 19.2, [spP[0], stP[0]]], [19.2, 21.0, [stP[0]]], [21.0, 22.0, [stP[0], pS[0]]], [22.0, 100, [pS[0]]]]; CHK('sn0', wins);
    actU(SN[0], pth(wins), { show: t => t >= 17.9, sp: 8, ph: 12.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 12, aF(.4 * ON(tt, 19.3, 19.7, 20.2, 20.45)), aOne(.9 * ON(tt, 20.0, 20.25, 20.5, 20.85)), aF(.3 * ON(tt, 21.5, 22.2, 62.4, 62.9))) }); }
  { const wins = [[0, 27.0, [spP[1]]], [27.0, 28.1, [spP[1], stP[1]]], [28.1, 29.9, [stP[1]]], [29.9, 30.9, [stP[1], pS[1]]], [30.9, 48.0, [pS[1]]], [48.0, 48.8, [pS[1], [4.55, 10.2]]], [48.8, 50.6, [[4.55, 10.2]]], [50.6, 51.5, [[4.55, 10.2], pS[1]]], [51.5, 100, [pS[1]]]]; CHK('sn1', wins);
    actU(SN[1], pth(wins), { show: t => t >= 26.9, sp: 8, ph: 13.0, face: (tt, p) => p.mv ? null : (tt >= 48.8 && tt < 50.6) ? toP([p.x, p.z], [4.88, 10.42]) : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 13, aF(.4 * ON(tt, 28.2, 28.6, 29.0, 29.25)), aOne(.9 * ON(tt, 28.7, 28.95, 29.2, 29.55)), aUp(1.0 * ON(tt, 49.0, 49.45, 50.0, 50.5)), aF(.3 * ON(tt, 30.9, 31.6, 47.5, 48.0)), aF(.3 * ON(tt, 51.5, 52.2, 62.4, 62.9))) }); }
  // ---- the community (4:13): the families come into the yard from the south (22.55-24.9) and stay to the end; the elders among them go to the bull (24.9-26.4), lay their hands on its head (26.5-28.9) and go back (30.0-31.4)
  const CP = [[MEN[3], [2.95, 11.8]], [WOM[0], [3.25, 11.85]], [KIDS[0], [3.1, 11.55]], [MEN[4], [3.65, 12.1]], [WOM[1], [4.55, 12.15]], [KIDS[1], [4.5, 11.8]], [HBS[4], [5.05, 12.0]], [KIDS[2], [5.25, 11.75]], [WOM[2], [5.55, 12.15]], [HBS[5], [5.85, 12.05]], [HBS[6], [2.5, 12.2]], [WOM[3], [3.9, 12.35]]];
  CP.forEach(([f, p1], k) => { const s0 = [p1[0] + .25 * ((k % 3) - 1), 13.6], wins = [[0, 22.55, [s0]], [22.55, 24.9, [s0, p1]], [24.9, 100, [p1]]]; CHK('cp' + k, wins);
    actU(f, pth(wins), { show: t => t >= 22.5, sp: 8, ph: 25.3 + k, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.15]), ex: tt => q9ex(tt, 25 + k, aF(.35 * ON(tt, 24.95 + .05 * k, 25.6, 62.4, 62.9))) }); });
  const ES = [[2.35, 11.95], [2.7, 12.3], [3.1, 12.35], [3.5, 12.4]], ER = [[3.03, 10.58], [3.15, 10.28], [3.2, 10.92], [3.72, 10.9]];
  EL.forEach((f, k) => { const d = .12 * k, s0 = [ES[k][0] + .2 * (k % 2 ? 1 : -1), 13.6], wins = [[0, 22.55, [s0]], [22.55, 24.7, [s0, ES[k]]], [24.7, 24.9 + d, [ES[k]]], [24.9 + d, 26.4, [ES[k], ER[k]]], [26.4, 30.0 + d, [ER[k]]], [30.0 + d, 31.5, [ER[k], ES[k]]], [31.5, 100, [ES[k]]]]; CHK('el' + k, wins);
    actU(f, pth(wins), { show: t => t >= 22.5, sp: 8, ph: 40.2 + k, face: (tt, p) => p.mv ? null : (tt >= 26.4 && tt < 30.0 + d) ? toP([p.x, p.z], [3.45, 10.58]) : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 40 + k, aF(.3 * ON(tt, 24.9, 25.5, 26.3, 26.6)), aOne(1.0 * ON(tt, 26.55 + .18 * k, 26.95 + .18 * k, 28.6, 28.95)), lean(.1 * ON(tt, 28.8, 29.1, 29.8, 30.1)), aF(.3 * ON(tt, 31.8, 32.4, 62.4, 62.9))) }); });
  // ---- the ruler (4:22): he stands by the flock (30.5), leads the male goat to the altar (32.7-34.9), stands with it (35.5-36.6) and goes back (36.6-37.6)
  { const wins = [[0, 32.7, [[5.9, 11.5]]], [32.7, 34.9, [[5.9, 11.5], [4.98, 10.62]]], [34.9, 35.5, [[4.98, 10.62], [4.84, 10.46]]], [35.5, 36.6, [[4.84, 10.46]]], [36.6, 37.6, [[4.84, 10.46], [5.75, 11.25]]], [37.6, 100, [[5.75, 11.25]]]]; CHK('ru', wins);
    actU(RU, pth(wins), { show: t => t >= 30.5, sp: 8, ph: 22.9, face: (tt, p) => p.mv ? null : tt < 32.7 ? toP([p.x, p.z], [4.0, 12.5]) : tt < 36.6 ? toP([p.x, p.z], [4.6, 10.72]) : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 22, aOne(.5 * ON(tt, 32.9, 33.3, 35.2, 35.6)), lean(.12 * ON(tt, 35.6, 36.0, 36.4, 36.7)), aF(.3 * ON(tt, 37.8, 38.4, 62.4, 62.9))) }); }
  // ---- the ordinary person (4:27): in the crowd (22.5-38.2), he leads his lamb to the altar (38.2-41.0), lays his hand on its head (42.35-43.6), bows his head while the priest makes atonement (47.6-50.7) and lifts it when they are forgiven
  { const wins = [[0, 22.55, [[4.0, 13.7]]], [22.55, 24.9, [[4.0, 13.7], [4.05, 11.55]]], [24.9, 38.2, [[4.05, 11.55]]], [38.2, 41.0, [[4.05, 11.55], [4.6, 10.95], [4.88, 10.42]]], [41.0, 100, [[4.88, 10.42]]]]; CHK('fm2', wins);
    actU(FM, pth(wins), { show: t => t >= 22.5, sp: 8, ph: 14.2, face: (tt, p) => p.mv ? null : tt < 38.2 ? toP([p.x, p.z], [4.0, 10.15]) : tt < 44.0 ? toP([p.x, p.z], [4.62, 10.55]) : toP([p.x, p.z], [4.55, 10.2]),
      ex: tt => q9ex(tt, 14, aF(.3 * ON(tt, 25.0, 25.6, 37.8, 38.2)), aOne(.5 * ON(tt, 38.4, 38.8, 41.2, 41.6)), aOne(1.0 * ON(tt, 42.35, 42.7, 43.3, 43.6)), lean(.3 * ON(tt, 47.6, 48.3, 50.7, 51.4)), aF(.4 * ON(tt, 47.8, 48.4, 50.6, 51.2)), aO(.25 * ON(tt, 51.2, 51.8, 62.4, 62.9))) }); }
  // ---- what is added to the figures: the bowl of the blood, the platter with the fat, the ropes; the figures and tents that this episode does not use are not drawn
  const post94 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    // the bowl of the blood brought before the LORD (4:5-7), in the hands of the anointed priest
    { const on = t >= 17.4 && t < 19.7 && AA.group.visible; if (on) { const m = midH(AA); qBw3[0].position.set(m.x, m.y + .02, m.z); } qBw3[0].visible = on; qBw3[1].visible = false; qBw3[2].visible = false; }
    qDrp.forEach(d => { d.visible = false; });
    // the platter of the first son (the fat of the bull of the priest, 4:8-10) and of the second (the fat of the bull of the community, 4:19)
    { const iv = PL.findIndex(([s, e]) => t >= s && t < e), who = iv >= 0 ? SN[PLW[iv]] : null, on = iv >= 0 && who.group.visible; qPl.visible = on;
      if (on) { const m = midH(who), s = PL[iv][0]; qPl.position.set(m.x, m.y + .02, m.z); qPFt.visible = t >= s + .3 && t < PLP[iv]; qPFt.scale.setScalar(qn(smooth(s + .3, s + .7, t) * qPop(t, s + .3, .35))); qPKd.visible = false; } }
    // the ropes of the bull, the goat and the lamb between the hand of the giver and the head of the animal
    { const on0 = AA.group.visible && BULL.s.group.visible && t >= 11.9 && t < 16.4; ropeTo(qRope[0], handW(AA, 1), anPos(BULL, t, .3, .26), on0);
      const on1 = RU.group.visible && GOAT.s.group.visible && ((t >= 32.9 && t < 35.45) || (t >= 36.55 && t < 37.6)); ropeTo(qRope[1], handW(RU, 1), anPos(GOAT, t, .24, .22), on1);
      const on2 = FM.group.visible && LAMB.s.group.visible && t >= 38.35 && t < 41.5; ropeTo(qRope[2], handW(FM, 1), anPos(LAMB, t, .22, .2), on2); }
  };
