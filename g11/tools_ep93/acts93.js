  // ================================ the acts (Leviticus 3): the people of the camp. Moses, to whom the LORD speaks (3:1); the giver of the calf, of the lamb and of the goat, who lays his hand on its head (3:2, 3:8, 3:13) and slaughters it at the entrance of the tent of meeting (not shown);
  // Aaron's sons the priests, who splash the blood against the altar on every side (3:2) and burn the fat and the kidneys on it (3:3-5); the families who stand in the yard (3:17). (Cinematic interpretation: who does what, the bowls, the platter, the ropes and the way they move are not in the verses.)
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
  // ---- the animals: the herd (west), the flock (east), and the three gifts that are led to the altar: the calf (3:1-5), the lamb (3:6-11) and the goat (3:12-16)
  const AN_H = [[1.55, 11.05, 'ox', 9161, 2.2], [2.0, 11.75, 'ox', 9162, 1.1], [2.75, 11.6, 'ox', 9163, 3.6], [1.2, 11.55, 'ox', 9164, .4]];
  AN_H.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: .55, show: t => t < 62.95, hd }));
  const AN_F = [[6.3, 11.0, 'sh', 9171, 4.2], [6.8, 11.45, 'sh', 9172, 5.0], [7.25, 10.9, 'sh', 9173, 3.4], [6.1, 11.65, 'sh', 9174, 4.6], [6.9, 11.95, 'sh', 9175, 3.9], [7.4, 11.55, 'sh', 9176, 5.4], [5.85, 11.25, 'go', 9177, 4.4], [7.3, 11.25, 'go', 9178, 3.0]];
  AN_F.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: k === 'go' ? .5 : .46, show: t => t < 62.95, hd }));
  const CALF = addAn(mkAn('ox', 9150), [[0, 2.2, 11.3, 'L'], [10.4, 2.2, 11.3, 'L'], [11.5, 2.85, 10.95, 'L'], [12.45, 3.45, 10.58, 'L'], [14.1, 3.45, 10.58, 'L'], [15.2, 4.4, 10.95, 'L']], { sc: .5, show: t => t < 15.3 });
  const LAMB = addAn(mkAn('sh', 9151), [[0, 6.4, 11.25, 'L'], [33.2, 6.4, 11.25, 'L'], [35.4, 4.95, 10.95, 'L'], [36.7, 4.62, 10.55, 'L'], [38.3, 4.62, 10.55, 'L'], [39.3, 5.2, 11.0, 'L']], { sc: .42, show: t => t < 39.45 });
  const GOAT = addAn(mkAn('go', 9152), [[0, 6.9, 11.7, 'L'], [40.8, 6.9, 11.7, 'L'], [42.6, 5.3, 11.1, 'L'], [43.5, 4.6, 10.72, 'L'], [45.6, 4.6, 10.72, 'L'], [46.5, 5.5, 11.3, 'L']], { sc: .46, show: t => t < 46.65 });
  // ---- Moses: at the door of the tent while the LORD tells him (0-3.9)
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t < 3.9, sp: 8, ph: 9.2, face: (tt, p) => toP([p.x, p.z], [4.0, 8.7]), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.4, 2.4, 3.0))) }); }
  // ---- the giver of the calf (3:1-2): he walks to the herd (8.2-9.9), takes the calf by the rope (10.4), leads it to the altar (-12.5), lays his hand on its head (12.7-13.9), bows (14.0-14.9) and leads it away (14.1-15.3): the slaughter is not shown
  { const G1 = MEN[0], wins = [[0, 8.2, [[3.6, 11.75]]], [8.2, 9.9, [[3.6, 11.75], [2.55, 11.4]]], [9.9, 10.4, [[2.55, 11.4]]], [10.4, 12.5, [[2.55, 11.4], [3.3, 10.78], [3.78, 10.32]]], [12.5, 14.1, [[3.78, 10.32]]], [14.1, 15.3, [[3.78, 10.32], [4.5, 10.9]]], [15.3, 100, [[4.5, 10.9]]]]; CHK('g1', wins);
    actU(G1, pth(wins), { show: t => t >= 8.2 && t < 15.3, sp: 8, ph: 20.1, face: (tt, p) => p.mv ? null : tt < 10.4 ? toP([p.x, p.z], [2.2, 11.3]) : tt < 14.1 ? toP([p.x, p.z], [3.72, 10.58]) : null,
      ex: tt => q9ex(tt, 20, aO(.3 * ON(tt, 8.3, 8.8, 9.6, 10.0)), aOne(.5 * ON(tt, 10.0, 10.4, 12.2, 12.5)), aOne(1.0 * ON(tt, 12.65, 13.05, 13.8, 14.1)), aF(.4 * ON(tt, 13.95, 14.25, 14.7, 15.0))) }); }
  // ---- Aaron's sons (3:2-5): they come out of the tent to the altar (15.3-17.6), each with a bowl of blood (16.8-24.2); they splash it against the altar on every side (20.85-23.1);
  // the first takes the platter with the fat and the kidneys (24.4-29.5) and lays them on the wood (28.8-29.4); the second and the third come again with the blood for the lamb (38.0-39.9), the second for the goat (44.5-45.8); the platter returns for the fat of the lamb (39.2-40.7) and of the goat (45.0-46.5)
  const spP = [[3.78, 9.12], [4.0, 9.1], [4.22, 9.12]], stP = [[3.52, 10.3], [4.52, 10.3], [4.0, 9.9]], pS = [3.74, 10.44];
  const THR = [[0, 0, 20.85], [1, 1, 21.15], [2, 2, 21.45], [0, 3, 23.1], [1, 1, 38.8], [2, 2, 39.1], [1, 1, 45.0]];       // [priest, side (west, east, north, south), time]: who throws the blood at which side of the altar
  const BW = [[[16.8, 24.2]], [[16.8, 24.2], [38.0, 39.9], [44.5, 45.8]], [[16.8, 24.2], [38.0, 39.9]]];                  // when each son holds his bowl
  const PL = [[24.4, 29.5], [39.2, 40.7], [45.0, 46.5]], PLP = [29.1, 40.5, 46.1];                                         // when the first son holds the platter, and when its fat is laid on the altar
  const armsP = (k, tt) => { const a = [aF(.35 * ON(tt, 15.8, 16.6, 62.4, 62.9))];
    BW[k].forEach(([s, e]) => a.push(aF(.4 * ON(tt, s, s + .5, e - .4, e))));
    THR.forEach(([p, , t0]) => { if (p === k) a.push(aOne(.6 * ON(tt, t0 - .12, t0 + .05, t0 + .2, t0 + .45))); });
    if (k === 0) PL.forEach(([s, e]) => { a.push(aF(.4 * ON(tt, s, s + .4, e - .5, e - .2))); a.push(aOne(.9 * ON(tt, e - .6, e - .35, e - .1, e + .25))); });
    return a; };
  SN.forEach((f, k) => { const wins = k === 0 ? [[0, 15.3, [spP[0]]], [15.3, 17.6, [spP[0], stP[0]]], [17.6, 22.7, [stP[0]]], [22.7, 23.2, [stP[0], pS]], [23.2, 24.2, [pS]], [24.2, 24.7, [pS, stP[0]]], [24.7, 100, [stP[0]]]]
      : [[0, 15.3, [spP[k]]], [15.3, 17.6, [spP[k], stP[k]]], [17.6, 100, [stP[k]]]]; CHK('sn' + k, wins);
    actU(f, pth(wins), { show: t => t >= 15.3, sp: 8, ph: 12.1 + k * .9, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.15]), ex: tt => q9ex(tt, 12 + k, ...armsP(k, tt)) }); });
  // ---- the giver of the lamb (3:6-8): from the flock (33.2-36.9), his hand on its head (37.15-38.4), then he leads it away (38.4-39.4)
  { const G2 = MEN[1], wins = [[0, 33.2, [[5.9, 11.0]]], [33.2, 36.0, [[5.9, 11.0], [4.95, 10.45]]], [36.0, 36.9, [[4.95, 10.45], [4.82, 10.3]]], [36.9, 38.4, [[4.82, 10.3]]], [38.4, 39.4, [[4.82, 10.3], [5.2, 10.9]]], [39.4, 100, [[5.2, 10.9]]]]; CHK('g2', wins);
    actU(G2, pth(wins), { show: t => t >= 33.2 && t < 39.4, sp: 8, ph: 22.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.6, 10.6]),
      ex: tt => q9ex(tt, 22, aOne(.55 * ON(tt, 33.5, 33.9, 36.5, 36.9)), aOne(1.0 * ON(tt, 37.15, 37.5, 38.1, 38.4)), aF(.35 * ON(tt, 38.0, 38.3, 38.9, 39.2))) }); }
  // ---- the giver of the goat (3:12-13): from the flock (40.8-43.6), his hand on its head (44.2-45.5), then he leads it away (45.6-46.6)
  { const G3 = MEN[2], wins = [[0, 40.8, [[5.9, 11.5]]], [40.8, 43.0, [[5.9, 11.5], [4.98, 10.62]]], [43.0, 43.6, [[4.98, 10.62], [4.84, 10.46]]], [43.6, 45.6, [[4.84, 10.46]]], [45.6, 46.6, [[4.84, 10.46], [5.6, 11.2]]], [46.6, 100, [[5.6, 11.2]]]]; CHK('g3', wins);
    actU(G3, pth(wins), { show: t => t >= 40.8 && t < 46.6, sp: 8, ph: 23.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.5, 10.7]),
      ex: tt => q9ex(tt, 23, aOne(.55 * ON(tt, 41.1, 41.5, 43.2, 43.6)), aOne(1.0 * ON(tt, 44.2, 44.55, 45.3, 45.6)), aF(.35 * ON(tt, 45.3, 45.6, 46.1, 46.4))) }); }
  // ---- the families who stand in the yard (3:17): a father, a mother and a child, and an elder with a child; they come from the south at 50.3 and stay to the end
  { const FAM = [[MEN[3], [2.95, 11.75]], [WOM[0], [3.25, 11.8]], [KIDS[0], [3.1, 11.55]], [MEN[4], [3.7, 12.0]], [WOM[1], [4.0, 11.95]], [KIDS[1], [3.85, 11.75]], [HBS[0], [2.55, 12.1]], [KIDS[2], [2.75, 11.9]]];
    FAM.forEach(([f, p1], k) => { const s0 = [p1[0] + .25 * ((k % 3) - 1), 13.5], wins = [[0, 50.3, [s0]], [50.3, 52.6, [s0, p1]], [52.6, 100, [p1]]]; CHK('fm' + k, wins);
      actU(f, pth(wins), { show: t => t >= 50.3, sp: 8, ph: 25.3 + k, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.15]), ex: tt => q9ex(tt, 25 + k, aF(.35 * ON(tt, 52.6 + .05 * k, 53.3, 62.4, 62.9)), k === 0 ? aO(.55 * ON(tt, 56.9, 57.3, 57.9, 58.3)) : {}, k === 3 ? aO(.55 * ON(tt, 59.1, 59.5, 60.2, 60.6)) : {}) }); }); }
  // ---- what is added to the figures: the bowls, the drops, the platter with the fat and the kidneys, the ropes; the figures and tents that this episode does not use are not drawn
  const post93 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AA.group.visible = false;
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    // the bowls of the blood (3:2, 3:8, 3:13) in the hands of Aaron's sons
    BW.forEach((iv, k) => { const on = iv.some(([s, e]) => t >= s && t < e) && SN[k].group.visible; if (on) { const m = midH(SN[k]); qBw3[k].position.set(m.x, m.y + .02, m.z); } qBw3[k].visible = on; });
    // the drops of the blood: from the bowl to the side of the altar (west, east, north, south), four drops for each throwing
    THR.forEach(([p, fc, t0], e) => { const FT = [[-.19, 0], [.19, 0], [0, -.19], [0, .19]][fc], ax = fc < 2;
      for (let k = 0; k < 4; k++) { const d = qDrp[e * 4 + k], u = (t - (t0 + .07 * k)) / .32, ok = u > 0 && u < 1 && SN[p].group.visible; d.visible = ok; if (!ok) continue; const m = midH(SN[p]), sp = (k - 1.5) * .06;
        d.position.set(lerp(m.x, qAX + FT[0] + (ax ? 0 : sp), u), lerp(m.y, qALy + .14 + .02 * k, u) + .16 * Math.sin(Math.PI * u), lerp(m.z, qAZ + FT[1] + (ax ? sp : 0), u)); } });
    // the platter of the first son: the fat (3:3), the kidneys (3:4); the fat of the lamb (3:9) and of the goat (3:14)
    { const iv = PL.findIndex(([s, e]) => t >= s && t < e), on = iv >= 0 && SN[0].group.visible; qPl.visible = on;
      if (on) { const m = midH(SN[0]), s = PL[iv][0]; qPl.position.set(m.x, m.y + .02, m.z); qPFt.visible = t >= s + .5 && t < PLP[iv]; qPFt.scale.setScalar(qn(smooth(s + .5, s + .9, t) * qPop(t, s + .5, .35))); qPKd.visible = iv === 0 && t >= 27.7 && t < PLP[0]; qPKd.scale.setScalar(qn(smooth(27.7, 28.1, t))); } }
    // the ropes of the calf, the lamb and the goat between the hand of the giver and the head of the animal
    { const b0 = MEN[0], on0 = b0.group.visible && CALF.s.group.visible && ((t >= 10.4 && t < 12.6) || t >= 14.0); ropeTo(qRope[0], handW(b0, 1), anPos(CALF, t, .3, .26), on0);
      const b1 = MEN[1], on1 = b1.group.visible && LAMB.s.group.visible && ((t >= 33.4 && t < 37.1) || t >= 38.35); ropeTo(qRope[1], handW(b1, 1), anPos(LAMB, t, .22, .2), on1);
      const b2 = MEN[2], on2 = b2.group.visible && GOAT.s.group.visible && ((t >= 40.9 && t < 44.1) || t >= 45.55); ropeTo(qRope[2], handW(b2, 1), anPos(GOAT, t, .24, .22), on2); }
  };
