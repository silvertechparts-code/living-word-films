  // ================================ the acts (Leviticus 1): the people of the camp. Moses, to whom the LORD speaks from the tent of meeting (1:1) and who tells the Israelites (1:2); Aaron's sons the priests (1:5, 1:7-9), who present the blood, lay the wood and set the fire;
  // the unnamed Israelites who bring a gift from the herd (1:3-9), from the flock (1:10-13) or a bird (1:14-17), and the animals they lead. (Cinematic interpretation: who brings which gift, the way they come, the rope, the bowl and the torch are not in the verses.)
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
  const SN = [5838, 5839, 5840].map((sd, k) => PROPT(sd, { pants: '#efe6d0', top: '#f4ecd8', skin: ['#b08058', '#a8714a', '#b8855a'][k], hair: '#2a1a10', beard: '#3a2a1c', cloth: null, sash: '#6a4a2a' }, .42 + .005 * k));   // the three sons of Aaron of Episode 90
  const WOM = CROWD.slice(5, 9), MEN = CROWD.slice(9, 17), KIDS = CROWD.slice(0, 3), HBS = CROWD.slice(17, 31);
  const hdOf = (a, b) => headZ(b[0] - a[0], b[1] - a[1]);
  // ---- the animals: the herd (west), the flock (east), and the gifts that are led to the altar
  const AN_H = [[1.55, 11.05, 'ox', 9161, 2.2], [2.0, 11.75, 'ox', 9162, 1.1], [2.75, 11.6, 'ox', 9163, 3.6], [1.2, 11.55, 'ox', 9164, .4]];
  AN_H.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: .55, show: t => t < 62.95, hd }));
  const AN_F = [[6.3, 11.0, 'sh', 9171, 4.2], [6.8, 11.45, 'sh', 9172, 5.0], [7.25, 10.9, 'sh', 9173, 3.4], [6.1, 11.65, 'sh', 9174, 4.6], [6.9, 11.95, 'sh', 9175, 3.9], [7.4, 11.55, 'sh', 9176, 5.4], [5.85, 11.25, 'go', 9177, 4.4], [7.3, 11.25, 'go', 9178, 3.0]];
  AN_F.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: k === 'go' ? .5 : .46, show: t => t < 62.95, hd }));
  // the bull of the offering (1:3-5): from the herd to the altar, where the bringer lays his hand on its head; at 28.15 it is led away behind the altar and is not seen again
  const BU_K = [[0, 2.2, 11.3, 'L'], [11.9, 2.2, 11.3, 'L'], [14.4, 2.95, 11.1, 'L'], [16.9, 3.45, 10.58, 'L'], [28.1, 3.45, 10.58, 'L'], [29.75, 4.15, 10.82, 'L']];
  const BULL = addAn(mkAn('ox', 9150), BU_K, { sc: .55, show: t => t < 29.8 });
  // the ram (1:10): from the flock to the altar (37.2-41.1)
  const RM_K = [[0, 6.4, 11.25, 'L'], [37.0, 6.4, 11.25, 'L'], [39.2, 4.95, 10.95, 'L'], [40.2, 4.62, 10.55, 'L'], [41.1, 4.62, 10.55, 'L']];
  const RAM = addAn(mkRam(rng(9151)), RM_K, { sc: .48, show: t => t < 41.15, hw: .08 });
  // the gifts of the people (1:2, 1:17): a bull, a ram, a lamb and a goat stand in a row before the altar (53-62.9)
  const BU2 = addAn(mkAn('ox', 9152), [[0, 2.75, 11.55, 'L']], { sc: .55, show: t => t >= 52.9, hd: 1.4 });
  const RM2 = addAn(mkRam(rng(9153)), [[0, 5.2, 11.5, 'L']], { sc: .48, show: t => t >= 52.9, hd: 4.9, hw: .08 });
  const LB2 = addAn(mkAn('sh', 9154), [[0, 4.65, 11.7, 'L']], { sc: .46, show: t => t >= 52.9, hd: 3.2 });
  const GT2 = addAn(mkAn('go', 9155), [[0, 3.35, 11.8, 'L']], { sc: .5, show: t => t >= 52.9, hd: 3.1 });
  const anPos = (o, t, L, y) => { const p = kp(t, o.keys), hd = o.hd != null ? o.hd : hdgAt(o.keys, t); return new THREE.Vector3(p.x + Math.sin(hd) * L, gAt(p.x, p.z) + y, p.z + Math.cos(hd) * L); };
  const ropeTo = (m, a, b, on) => { m.visible = !!on; if (!on) return; dirV.set(b.x - a.x, b.y - a.y, b.z - a.z); const L = dirV.length(); dirV.normalize(); m.position.set(a.x, a.y, a.z); m.quaternion.setFromUnitVectors(UPV, dirV); m.scale.set(1, qn(L), 1); };
  // ---- Moses: at the door of the tent while the LORD calls and speaks (0.5-5.8), to the Israelites in the yard (5.8-7.85); then not seen
  { const wins = [[0, 5.75, [[3.78, 9.42]]], [5.75, 100, [[4.2, 10.62]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t >= .5 && t < 7.85, sp: 8, ph: 9.2, face: (tt, p) => p.mv ? null : tt < 5.75 ? toP([p.x, p.z], [4.0, 8.7]) : toP([p.x, p.z], [3.9, 12.0]),
      ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, 1.0, 1.5, 5.2, 5.7)), aP(.5 * ON(tt, 6.4, 6.8, 7.2, 7.6)), aO(.35 * ON(tt, 7.0, 7.3, 7.6, 7.85))) }); }
  // ---- the Israelites who listen to Moses (5.7-7.85) and who come with their gifts at the end (52.9-62.9)
  const CR = [...MEN.slice(4, 8), ...HBS.slice(0, 6), WOM[0], WOM[1]];
  CR.forEach((f, k) => { const s0 = [2.7 + .26 * k + .1 * (k % 2), 11.55 + .14 * ((k % 3) - 1)], s1 = [2.9 + .3 * k, 13.3 + .2 * (k % 2)], np = [2.7 + .27 * k + .1 * (k % 2), 12.35 + .14 * ((k % 3) - 1)], wins = [[0, 52.9, [s0]], [52.9, 55.3, [s1, np]], [55.3, 100, [np]]]; CHK('cr' + k, wins);
    actU(f, pth(wins), { show: t => (t >= 5.6 && t < 7.9) || t >= 52.9, sp: 9, ph: 16.3 + k * .8, face: (tt, p) => p.mv ? null : tt < 52.9 ? toP([p.x, p.z], [4.2, 10.62]) : toP([p.x, p.z], [4.0, 10.15]),
      ex: tt => q9ex(tt, 16 + k, aF(.3 * ON(tt, 6.0 + .05 * k, 6.5, 7.4, 7.85)), aF(.35 * ON(tt, 55.4 + .05 * k, 55.9, 58.4, 58.9)), aO(.6 * ON(tt, 59.5 + .08 * k, 60.3 + .08 * k, 62.4, 62.9))) }); });
  // ---- the bringer of the bull (1:3-9): towards the herd (7.9-10.6), at the herd (-11.9), leads the bull to the entrance of the tent (-17.1), waits hopeful (-21.9), lays his hand on the head (22-26), bows (-28.1), leads the bull away (-29.8)
  { const W0 = MEN[0], wins = [[0, 7.9, [[3.6, 11.75]]], [7.9, 10.7, [[3.6, 11.75], [2.55, 11.4]]], [10.7, 11.9, [[2.55, 11.4]]], [11.9, 14.4, [[2.55, 11.4], [3.3, 10.78]]], [14.4, 17.1, [[3.3, 10.78], [3.78, 10.32]]], [17.1, 28.1, [[3.78, 10.32]]],
      [28.1, 29.8, [[3.78, 10.32], [4.5, 10.8]]], [29.8, 100, [[4.5, 10.8]]]]; CHK('w0', wins);
    actU(W0, pth(wins), { show: t => t >= 7.9 && t < 29.8, sp: 8, ph: 20.1, face: (tt, p) => p.mv ? null : tt < 11.9 ? toP([p.x, p.z], [2.2, 11.3]) : tt < 19.5 ? toP([p.x, p.z], [4.0, 8.9]) : tt < 21.9 ? toP([p.x, p.z], [4.0, 8.9]) : tt < 28.1 ? toP([p.x, p.z], [3.72, 10.58]) : null,
      ex: tt => q9ex(tt, 20, aO(.3 * ON(tt, 8.3, 8.8, 10.2, 10.6)), aOne(.5 * ON(tt, 11.0, 11.4, 11.7, 11.9)), aOne(.55 * ON(tt, 12.1, 12.5, 16.8, 17.1)), aOne(.2 * ON(tt, 17.1, 17.4, 18.6, 19.0)), aF(.45 * ON(tt, 19.2, 19.6, 21.4, 21.9)),
        aOne(1.0 * ON(tt, 21.95, 22.4, 25.9, 26.3)), aF(.4 * ON(tt, 26.4, 26.8, 27.8, 28.1)), aOne(.5 * ON(tt, 28.2, 28.5, 29.5, 29.8))) }); }
  // ---- Aaron's sons (1:5, 1:7-9): they come from the tent to the altar (29.8-32), the first presents the blood (32-34.2), the second and the third lay the wood (34.3-34.9), the third sets the fire with a torch (34.95-35.9)
  { const st = [[3.52, 10.3], [4.52, 10.3], [4.0, 9.9]], sp = [[3.78, 9.12], [4.0, 9.1], [4.22, 9.12]];
    SN.forEach((f, k) => { const wins = [[0, 29.8, [sp[k]]], [29.8, 32.0, [sp[k], st[k]]], [32.0, 100, [st[k]]]]; CHK('sn' + k, wins);
      actU(f, pth(wins), { show: t => t >= 29.8, sp: 8, ph: 12.1 + k * .9, face: (tt, p) => p.mv ? null : tt < 29.8 ? toP([p.x, p.z], [4.0, 10.15]) : toP([p.x, p.z], [4.0, 10.15]),
        ex: tt => q9ex(tt, 12 + k, k === 0 ? aF(.75 * ON(tt, 31.7, 32.1, 34.1, 34.5)) : {}, k === 1 ? aF(.5 * ON(tt, 34.0, 34.3, 34.8, 35.1)) : {}, k === 2 ? aOne(.6 * ON(tt, 34.2, 34.6, 35.7, 36.2)) : {}, k === 2 ? aF(.45 * ON(tt, 34.0, 34.2, 34.4, 34.6)) : {},
          aF(.35 * ON(tt, 36.6, 37.0, 46.0, 46.6)), aO(.5 * ON(tt, 59.6 + .1 * k, 60.3, 62.4, 62.9))) }); }); }
  // ---- the bringer of the ram (1:10-13), 37.2-41.1: from the flock he leads the ram to the altar, east of it, and stands with his hand on its back; then he goes
  { const W1 = MEN[1], wins = [[0, 37.0, [[5.9, 11.0]]], [37.0, 39.3, [[5.9, 11.0], [4.95, 10.45]]], [39.3, 40.3, [[4.95, 10.45], [4.82, 10.3]]], [40.3, 41.15, [[4.82, 10.3]]], [41.15, 100, [[4.82, 10.3]]]]; CHK('w1', wins);
    actU(W1, pth(wins), { show: t => t >= 37.0 && t < 41.15, sp: 8, ph: 22.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.6, 10.6]),
      ex: tt => q9ex(tt, 22, aOne(.55 * ON(tt, 37.3, 37.7, 39.2, 39.5)), aOne(.9 * ON(tt, 39.6, 40.0, 40.9, 41.15))) }); }
  // ---- the bringer of the turtledove (1:14), 41.1-47.0, and of the young pigeon (1:14), 44.4-47.0: each carries the bird in the hands
  { const W2 = MEN[2], wins = [[0, 41.1, [[6.0, 11.0]]], [41.1, 43.4, [[6.0, 11.0], [5.0, 10.72]]], [43.4, 100, [[5.0, 10.72]]]]; CHK('w2', wins);
    actU(W2, pth(wins), { show: t => t >= 41.1 && t < 47.2, sp: 8, ph: 23.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.35, 10.2]), ex: tt => q9ex(tt, 23, aF(.75 * ON(tt, 41.2, 41.6, 46.4, 46.9))) });
    const W3 = MEN[3], wins3 = [[0, 44.4, [[2.9, 11.3]]], [44.4, 46.0, [[2.9, 11.3], [3.42, 10.7]]], [46.0, 100, [[3.42, 10.7]]]]; CHK('w3', wins3);
    actU(W3, pth(wins3), { show: t => t >= 44.4 && t < 47.2, sp: 8, ph: 24.2, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.2]), ex: tt => q9ex(tt, 24, aF(.75 * ON(tt, 44.5, 44.9, 46.5, 46.95))) }); }
  // ---- the bringers of the gifts of the people (53-62.9): four of the Israelites stand in a row with a bull, a ram, a lamb and a goat; two others hold a bird
  { const rows = [[HBS[6], [3.2, 11.3], [3.0, 13.2]], [HBS[7], [4.9, 11.4], [5.1, 13.2]], [HBS[8], [4.2, 11.55], [4.2, 13.4]], [HBS[9], [3.75, 11.9], [3.7, 13.4]]];
    rows.forEach(([f, p1, p0], k) => { const wins = [[0, 52.9, [p0]], [52.9, 55.2, [p0, p1]], [55.2, 100, [p1]]]; CHK('rw' + k, wins);
      actU(f, pth(wins), { show: t => t >= 52.9, sp: 8, ph: 25.3 + k, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.15]), ex: tt => q9ex(tt, 25 + k, k < 2 ? aOne(.5 * ON(tt, 53.2, 53.6, 59.0, 59.5)) : aF(.7 * ON(tt, 53.2, 53.6, 62.4, 62.9)), aO(.5 * ON(tt, 59.8, 60.4, 62.4, 62.9))) }); }); }
  // ---- what is added to the figures: the bowl, the torch, the ropes, the birds, the drops of the blood, the glow of the acceptance; the figures and tents that this episode does not use are not drawn
  const midH = (f, dy = -.43) => { const a = handW(f, 0, dy), b = handW(f, 1, dy); return a.add(b).multiplyScalar(.5); };
  const post91 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AA.group.visible = false;
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    // the bowl of the blood (1:5) in the hands of the first son, 32-34.2; the drops that go against the altar from its west side (1:5) at 33.85 and 34.05
    { const on = t >= 32.0 && t < 34.3 && SN[0].group.visible; if (on) { const m = midH(SN[0]); qBowl.position.set(m.x, m.y + .02, m.z); } qBowl.visible = on;
      qDrp.forEach((d, k) => { const t0 = 33.85 + .07 * k, u = (t - t0) / .32, ok = u > 0 && u < 1 && SN[0].group.visible; d.visible = ok; if (!ok) return; const m = midH(SN[0]), ex = qAX - .19, ey = qALy + .14 + .02 * k, ez = qAZ + (k - 1.5) * .06;
        d.position.set(lerp(m.x, ex, u), lerp(m.y, ey, u) + .16 * Math.sin(Math.PI * u), lerp(m.z, ez, u)); }); }
    // the torch (1:7) in the hand of the third son, 34.95-36.0: its flame is a glow at the tip
    { const on = t >= 34.85 && t < 36.0 && SN[2].group.visible; holdO(SN[2], 1, qTorch, [.1, 1, .5], .02, on);
      if (on) { qTG.position.set(qTorch.position.x + dirV.x * .185, qTorch.position.y + dirV.y * .185, qTorch.position.z + dirV.z * .185); qTG2.position.copy(qTG.position); }
      qSet(qTG, on ? .9 * (.9 + .1 * Math.sin(t * 17)) * smooth(34.85, 35.0, t) * (1 - smooth(35.8, 36.0, t)) : 0); qSet(qTG2, on ? .5 * smooth(34.85, 35.0, t) * (1 - smooth(35.8, 36.0, t)) : 0); }
    // the ropes of the bull (1:3-5) and of the ram (1:10) between the hand of the bringer and the head of the animal
    { const b0 = MEN[0], on0 = b0.group.visible && BULL.s.group.visible && t >= 11.9 && t < 21.6; ropeTo(qRope[0], handW(b0, 1), anPos(BULL, t, .3, .26), on0 || (b0.group.visible && BULL.s.group.visible && t >= 28.1));
      const b1 = MEN[1], on1 = b1.group.visible && RAM.s.group.visible && t >= 37.3 && t < 39.6; ropeTo(qRope[1], handW(b1, 1), anPos(RAM, t, .22, .2), on1); }
    // the birds of the bringers: the turtledove (41.1-47), the young pigeon (44.4-47) and, at the end, in the hands of three of the Israelites (53-62.9)
    const BH = [[MEN[2], t >= 41.1 && t < 47.2], [MEN[3], t >= 44.4 && t < 47.2], [CR[10], t >= 52.9], [CR[11], t >= 52.9]];
    qBD.forEach((b, k) => { const [f, on0] = BH[k] || [null, false], on = on0 && f.group.visible; b.group.visible = on; if (!on) return; const m = midH(f); b.group.position.set(m.x, m.y + .035, m.z); b.group.rotation.y = f.group.rotation.y - Math.PI / 2; b.wings.forEach((w, i) => { w.rotation.z = (i ? 1 : -1) * .06 * Math.sin(t * 9 + k * 2) * (k === 0 ? 1 : .5); }); });
    // the glow of the acceptance on the bringer (1:4): at "it shall be accepted" and at "it shall be accepted for him"
    { const f = MEN[0], a = .55 * ON(t, 19.4, 19.9, 21.4, 22.0) + .65 * ON(t, 24.4, 24.9, 25.8, 26.8), on = f.group.visible && a > .01; qAcc.position.set(f.group.position.x, f.group.position.y + f.sc * 1.0, f.group.position.z); qSet(qAcc, on ? a : 0); }
  };
