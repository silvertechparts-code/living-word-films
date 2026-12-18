  // ================================ the acts (Leviticus 8): the people of the camp. Moses at the door of the tent, who washes, dresses and anoints Aaron and consecrates his sons (8:1-36); Aaron the priest and his three sons, in one row before the altar; the community that is gathered at the tent of meeting (8:3);
  // the bull and the two rams (8:2). (Cinematic interpretation: who stands where, the cloth with the garments, the jars, the walking and the gestures are not in the verses; no animal is killed and no blood is poured in the picture, the marks on the ear, the thumb and the toe and the drops are small and restrained.)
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
  const aR = k => k > .001 ? { a0x: -1.25 * k, a0z: .3 * k } : {};                    // the right hand forward (the arm on the south side when he faces east)
  const aRU = k => k > .001 ? { a0x: -2.35 * k, a0z: .25 * k } : {};                  // the right hand raised
  const aR2 = k => k > .001 ? { a0x: -1.75 * k, a0z: .3 * k } : {};                   // the right hand forward and up (the jar of oil toward the tent)
  const aUpB = k => k > .001 ? { a0x: -2.4 * k, a1x: -2.4 * k, a0z: -.3 * k, a1z: .3 * k } : {};      // both hands raised
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const sit = k => k > .001 ? { s: -.36 * k, lx: .05 * k } : {};          // sits down (the figure shortens toward its feet)
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#e0d8c0' }, .5);       // Aaron: white linen, a grey beard (the same Aaron as in Episodes 89 and 90)
  const CR8 = [VQ[0], VQ[1], VQ[2], VQ[3], VQ[4], VQ[5], WIV[2], WIV[3], KID[3], KID[4], HB[0], HB[1], HB[2], HB[3]];
  // ---- the animals: the bull and the two rams (8:2) west of the cloth
  addAn(mkAn('ox', 9150), [[0, 2.3, 10.8, 'L']], { sc: .55, show: t => t >= 7.5 && t < 37.5, hd: 1.45 });
  addAn(mkAn('sh', 9171), [[0, 1.75, 11.15, 'L'], [37.5, 1.75, 11.15, 'L'], [39.4, 3.0, 10.7, 'L'], [100, 3.0, 10.7, 'L']], { sc: .46, show: t => t >= 8.9 && t < 42.0, hd: null });
  addAn(mkAn('sh', 9172), [[0, 1.4, 10.85, 'L']], { sc: .46, show: t => t >= 8.9 && t < 37.5, hd: 1.7 });
  // the dress of the priests (8:7-9, 8:13)
  const qDressAll = [...qDress(AAR, 'aaron', 0, [14.84, 15.72, 16.62, 17.44, 18.14, 20.7, 22.6]), ...SN.flatMap((f, k) => qDress(f, 'son', k, [34.76, 35.66, 36.38]))];
  // the marks of the ordination offering (8:23-24): the right ear, the right thumb, the right big toe (small and restrained); the foot that shows below the robe
  const z8Ft = qmk(9890, b => b.add(G.ico0, '#8c5a38', [0, 0, 0], [.05, .026, .095], [0, 0, 0], .02), false); z8Ft.position.set(-.085, .02, .335); z8Ft.visible = false; AAR.group.add(z8Ft);
  const z8Er = mkMark(AAR.group, -.098, 1.0, .02, .02), z8Th = mkMark(AAR.arms[0], 0, -.455, .032, .022), z8To = mkMark(z8Ft, 0, .022, .075, .026);
  { const wins = [[0, 4.7, [[3.78, 9.42]]], [4.7, 6.5, [[3.78, 9.42], [3.3, 9.95]]], [6.5, 54.3, [[3.3, 9.95]]], [54.3, 55.6, [[3.3, 9.95], [3.78, 9.42]]], [55.6, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => (t >= 1.25 && t < 62.95), sp: 8, ph: 9.2, face: (tt, p) => p.mv ? null : tt < 4.7 ? toP([p.x, p.z], [3.9, 13.0]) : tt < 12.7 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 13.6 ? toP([p.x, p.z], [2.8, 9.95]) : tt < 33.2 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 37.5 ? toP([p.x, p.z], [2.0, 9.95]) : tt < 49.0 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 50.4 ? toP([p.x, p.z], [2.0, 9.95]) : tt < 52.6 ? toP([p.x, p.z], [4.6, 9.95]) : tt < 55.6 ? toP([p.x, p.z], [3.3, 13.0]) : toP([p.x, p.z], [2.9, 9.7]),
      ex: tt => q9ex(tt, 9, aO(.5 * ON(tt, 2.9, 3.3, 4.2, 4.6)), aR(0.85 * ON(tt, 11.4, 11.7, 13.3, 13.6)), aR(.55 * ON(tt, 14.44, 14.69, 15.14, 15.44)), aR(.55 * ON(tt, 15.32, 15.57, 16.02, 16.32)), aR(.55 * ON(tt, 16.22, 16.47, 16.92, 17.22)), aR(.55 * ON(tt, 17.04, 17.29, 17.74, 18.04)), aR(.55 * ON(tt, 17.74, 17.99, 18.44, 18.74)), aRU(0.9 * ON(tt, 20.2, 20.5, 21.8, 22.1)), aR(0.6 * ON(tt, 22.3, 22.55, 23.0, 23.3)), aR2(0.95 * ON(tt, 24.9, 25.3, 27.9, 28.3)), aRU(0.9 * ON(tt, 28.3, 28.7, 31.0, 31.5)), aR(.55 * ON(tt, 34.36, 34.61, 35.06, 35.36)), aR(.55 * ON(tt, 35.26, 35.51, 35.96, 36.26)), aR(.55 * ON(tt, 35.98, 36.23, 36.68, 36.98)), aUpB(0.8 * ON(tt, 37.9, 38.3, 39.0, 39.4)), aR(0.6 * ON(tt, 40.2, 40.5, 41.6, 41.9)), aRU(0.65 * ON(tt, 42.2, 42.5, 43.7, 44.0)), aR(0.8 * ON(tt, 44.4, 44.6, 45.1, 45.3)), lean(0.35 * ON(tt, 45.5, 45.8, 46.8, 47.1)), aR(0.5 * ON(tt, 45.5, 45.8, 46.8, 47.1)), aR(0.75 * ON(tt, 47.5, 47.7, 52.3, 52.6)), { a0x: .14 * Math.sin(tt * 9) * ON(tt, 47.6, 47.8, 52.2, 52.5) }, aF(0.3 * ON(tt, 52.8, 53.2, 54.0, 54.3)), aF(0.3 * ON(tt, 59.8, 60.2, 61.8, 62.4))) }); }
  { const wins = [[0, 4.7, [[4.9, 10.9]]], [4.7, 6.9, [[4.9, 10.9], [4.0, 10.85], [3.72, 10.45], [3.68, 9.95]]], [6.9, 54.3, [[3.68, 9.95]]], [54.3, 55.6, [[3.68, 9.95], [3.3, 9.5]]], [55.6, 100, [[3.3, 9.5]]]]; CHK('aar', wins);
    actU(AAR, pth(wins), { show: t => (t >= 4.7 && t < 62.95), sp: 8, ph: 11.4, face: (tt, p) => p.mv ? null : tt < 13.6 ? toP([p.x, p.z], [3.3, 9.95]) : tt < 54.3 ? toP([p.x, p.z], [3.7, 13.0]) : toP([p.x, p.z], [3.4, 13.0]),
      ex: tt => q9ex(tt, 11, aF(0.9 * ON(tt, 11.5, 11.8, 13.2, 13.5)), lean(0.3 * ON(tt, 29.3, 29.6, 31.0, 31.6)), aF(0.5 * ON(tt, 29.3, 29.6, 31.0, 31.6)), aR(0.9 * ON(tt, 44.2, 44.45, 45.2, 45.45)), aF(0.3 * ON(tt, 52.8, 53.2, 54.0, 54.3)), sit(ON(tt, 55.3, 55.7, 58.0, 58.5)), aF(0.3 * ON(tt, 59.8, 60.2, 61.8, 62.4))) }); }
  { const wins = [[0, 4.7, [[1.0, 10.4]]], [4.7, 6.9, [[1.0, 10.4], [2.9, 9.95]]], [6.9, 54.3, [[2.9, 9.95]]], [54.3, 55.6, [[2.9, 9.95], [2.9, 9.55]]], [55.6, 100, [[2.9, 9.55]]]]; CHK('sn0', wins);
    actU(SN[0], pth(wins), { show: t => (t >= 4.7 && t < 62.95), sp: 8, ph: 33.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.1999999999999997, 13.0]),
      ex: tt => q9ex(tt, 33, aF(0.9 * ON(tt, 12.7, 12.95, 13.35, 13.55)), aO(0.25 * ON(tt, 36.6, 37.0, 37.3, 37.5)), aF(0.3 * ON(tt, 52.8, 53.2, 54.0, 54.3)), sit(ON(tt, 55.3, 55.7, 58.0, 58.5)), aF(0.3 * ON(tt, 59.8, 60.2, 61.8, 62.4))) }); }
  { const wins = [[0, 4.7, [[0.65, 10.5]]], [4.7, 6.9, [[0.65, 10.5], [2.5, 9.95]]], [6.9, 54.3, [[2.5, 9.95]]], [54.3, 55.6, [[2.5, 9.95], [2.5, 9.6]]], [55.6, 100, [[2.5, 9.6]]]]; CHK('sn1', wins);
    actU(SN[1], pth(wins), { show: t => (t >= 4.7 && t < 62.95), sp: 8, ph: 34.7, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [2.8, 13.0]),
      ex: tt => q9ex(tt, 34, aF(0.25 * ON(tt, 12.7, 13.0, 13.4, 13.6)), aO(0.25 * ON(tt, 36.6, 37.0, 37.3, 37.5)), aF(0.3 * ON(tt, 52.8, 53.2, 54.0, 54.3)), sit(ON(tt, 55.4, 55.8, 58.0, 58.5)), aF(0.3 * ON(tt, 59.8, 60.2, 61.8, 62.4))) }); }
  { const wins = [[0, 4.7, [[0.3, 10.6]]], [4.7, 6.9, [[0.3, 10.6], [2.1, 9.95]]], [6.9, 54.3, [[2.1, 9.95]]], [54.3, 55.6, [[2.1, 9.95], [2.1, 9.62]]], [55.6, 100, [[2.1, 9.62]]]]; CHK('sn2', wins);
    actU(SN[2], pth(wins), { show: t => (t >= 4.7 && t < 62.95), sp: 8, ph: 36.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [2.4, 13.0]),
      ex: tt => q9ex(tt, 35, aF(0.25 * ON(tt, 12.7, 13.0, 13.4, 13.6)), aO(0.25 * ON(tt, 36.6, 37.0, 37.3, 37.5)), aF(0.3 * ON(tt, 52.8, 53.2, 54.0, 54.3)), sit(ON(tt, 55.5, 55.9, 58.0, 58.5)), aF(0.3 * ON(tt, 59.8, 60.2, 61.8, 62.4))) }); }
  { const wins = [[0, 2.5, [[0.7, 12.0]]], [2.5, 4.4, [[0.7, 12.0], [2.3, 12.0]]], [4.4, 100, [[2.3, 12.0]]]]; CHK('cr0', wins);
    actU(VQ[0], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 41.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 40, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[4.35, 12.0]]], [2.5, 4.430000000000001, [[4.35, 12.0], [2.75, 12.0]]], [4.430000000000001, 100, [[2.75, 12.0]]]]; CHK('cr1', wins);
    actU(VQ[1], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 41.9, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 41, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[1.6, 12.0]]], [2.5, 4.46, [[1.6, 12.0], [3.2, 12.0]]], [4.46, 100, [[3.2, 12.0]]]]; CHK('cr2', wins);
    actU(VQ[2], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 42.8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 42, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[5.25, 12.0]]], [2.5, 4.49, [[5.25, 12.0], [3.65, 12.0]]], [4.49, 100, [[3.65, 12.0]]]]; CHK('cr3', wins);
    actU(VQ[3], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 43.7, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 43, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[2.5, 12.0]]], [2.5, 4.5200000000000005, [[2.5, 12.0], [4.1, 12.0]]], [4.5200000000000005, 100, [[4.1, 12.0]]]]; CHK('cr4', wins);
    actU(VQ[4], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 44.6, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 44, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[6.15, 12.0]]], [2.5, 4.550000000000001, [[6.15, 12.0], [4.55, 12.0]]], [4.550000000000001, 100, [[4.55, 12.0]]]]; CHK('cr5', wins);
    actU(VQ[5], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 45.5, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 45, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[3.4, 12.0]]], [2.5, 4.58, [[3.4, 12.0], [5.0, 12.0]]], [4.58, 100, [[5.0, 12.0]]]]; CHK('cr6', wins);
    actU(WIV[2], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 46.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 46, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[4.12, 12.45]]], [2.5, 4.61, [[4.12, 12.45], [2.52, 12.45]]], [4.61, 100, [[2.52, 12.45]]]]; CHK('cr7', wins);
    actU(WIV[3], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 47.3, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 47, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[1.37, 12.45]]], [2.5, 4.640000000000001, [[1.37, 12.45], [2.97, 12.45]]], [4.640000000000001, 100, [[2.97, 12.45]]]]; CHK('cr8', wins);
    actU(KID[3], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 48.2, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 48, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[5.02, 12.45]]], [2.5, 4.67, [[5.02, 12.45], [3.42, 12.45]]], [4.67, 100, [[3.42, 12.45]]]]; CHK('cr9', wins);
    actU(KID[4], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 49.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 49, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[2.27, 12.45]]], [2.5, 4.7, [[2.27, 12.45], [3.87, 12.45]]], [4.7, 100, [[3.87, 12.45]]]]; CHK('cr10', wins);
    actU(HB[0], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 50.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 50, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[5.92, 12.45]]], [2.5, 4.73, [[5.92, 12.45], [4.32, 12.45]]], [4.73, 100, [[4.32, 12.45]]]]; CHK('cr11', wins);
    actU(HB[1], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 50.9, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 51, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[3.17, 12.45]]], [2.5, 4.760000000000001, [[3.17, 12.45], [4.77, 12.45]]], [4.760000000000001, 100, [[4.77, 12.45]]]]; CHK('cr12', wins);
    actU(HB[2], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 51.8, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 52, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  { const wins = [[0, 2.5, [[6.82, 12.45]]], [2.5, 4.79, [[6.82, 12.45], [5.22, 12.45]]], [4.79, 100, [[5.22, 12.45]]]]; CHK('cr13', wins);
    actU(HB[3], pth(wins), { show: t => (t >= 2.45 && t < 54.55), sp: 8, ph: 52.7, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 10.0]),
      ex: tt => q9ex(tt, 53, aF(0.25 * ON(tt, 52.9, 53.3, 54.0, 54.4))) }); }
  const hpos = (m, f, i, dy = 0, dx = 0) => { const h = handW(f, i); m.position.set(h.x + dx, h.y + dy, h.z); m.quaternion.identity(); m.visible = true; };
  const GC8 = [3.1, 10.65], VT8 = [14.84, 15.72, 16.62, 17.44, 18.14, 20.5, 34.76, 35.02, 35.66, 35.92, 36.38, 36.64];      // the cloth; the times the pieces leave the cloth
  const OILW = [[25.6, 4.0, 9.2], [26.0, 4.0, 8.55], [26.5, 3.64, 8.95], [27.0, 4.36, 8.95], [27.6, 4.0, 8.0]];     // the glow of the oil runs through the dwelling (8:10)
  const post98 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qBw.visible = false; qDr8.forEach(d => { d.visible = false; }); qWS.visible = false; qOS.visible = false;
    const cy = gAt(GC8[0], GC8[1]) + .006;
    // the dress of the priests
    qDressAll.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.gr.visible = u > .01; o.gr.scale.setScalar(qn(u * qPop(t, o.t + .05, .3))); });
    // the cloth with the garments (0-37.4); every piece leaves the cloth when it is put on
    { const on = t < 37.4; qClo.visible = on; if (on) qClo.position.set(GC8[0], cy, GC8[1]);
      qGBi.forEach(([m, x, z], k) => { const u = 1 - smooth(VT8[k], VT8[k] + .25, t), vis = on && u > .01; m.visible = vis; if (vis) { m.position.set(GC8[0] + x, cy + .004, GC8[1] + z); m.scale.setScalar(qn(u)); } });
      const hk = ON(t, -.1, .0, 1.0, 1.4); qSet(qGBg, .55 * hk * (.9 + .1 * Math.sin(t * 13))); qGBg.position.set(GC8[0] + .08, cy + .05, GC8[1] + .04);
      qTr.visible = t >= 9.8 && t < 37.4; if (qTr.visible) { qTr.position.set(GC8[0] - .28, cy, GC8[1] + .1); qTr.scale.setScalar(qn(smooth(9.8, 10.05, t) * qPop(t, 9.8, .3))); } }
    // the jar of water (8:6): on the cloth (6.4-11.4), in the hand of Moses (11.4-13.6), and the thread of water over the hands of Aaron (11.8-12.7) and of the first son (12.7-13.4)
    { const cl = t >= 6.4 && t < 11.4, hd = MO.group.visible && t >= 11.4 && t < 13.6; qWJ.visible = cl || hd; qWJ.rotation.set(0, 0, 0);
      if (cl) { qWJ.position.set(GC8[0] + .38, cy, GC8[1] - .12); qWJ.scale.setScalar(qn(smooth(6.4, 6.65, t) * qPop(t, 6.4, .3))); }
      else if (hd) { hpos(qWJ, MO, 0, .0); qWJ.scale.setScalar(1); const east = t < 12.7; qWJ.rotation.z = (east ? -1 : 1) * .8 * ON(t, 11.6, 11.9, 13.2, 13.5);
        const tg = midH(east ? AAR : SN[0]), sp = new THREE.Vector3(qWJ.position.x + (east ? .035 : -.035), qWJ.position.y + .045, qWJ.position.z); ropeTo(qWS, sp, tg, t >= 11.9 && t < 13.4 && Math.abs(qWJ.rotation.z) > .3); } }
    // the jar of oil (8:10-12): on the cloth (6.6-24.9, 31.6-37.4), in the hand of Moses (24.9-31.6), the thread of oil on the head of Aaron (29.35-31.0)
    { const cl = (t >= 6.6 && t < 24.9) || (t >= 31.6 && t < 37.4), hd = MO.group.visible && t >= 24.9 && t < 31.6; qOil.visible = cl || hd; qOil.rotation.set(0, 0, 0);
      if (cl) { qOil.position.set(GC8[0] + .3, cy, GC8[1] + .1); qOil.scale.setScalar(t < 6.9 ? qn(smooth(6.6, 6.85, t) * qPop(t, 6.6, .3)) : 1); }
      else if (hd) { hpos(qOil, MO, 0, .0); qOil.scale.setScalar(1); qOil.rotation.z = -.9 * ON(t, 29.0, 29.3, 30.9, 31.3);
        const lx = .3 * ON(t, 29.3, 29.6, 31.0, 31.6), gp = AAR.group.position, hd2 = new THREE.Vector3(gp.x, gp.y + 1.13 * AAR.sc * Math.cos(lx), gp.z + 1.13 * AAR.sc * Math.sin(lx)),
          sp = new THREE.Vector3(qOil.position.x + .028, qOil.position.y + .035, qOil.position.z); ropeTo(qOS, sp, hd2, t >= 29.4 && t < 31.0); } }
    // the glow of the oil: through the dwelling (25.6-27.9), over the heads (Aaron 30.3-32.6; all five 52.6-54.6)
    { const k = ON(t, 25.5, 25.8, 27.5, 27.9); let q0 = OILW[0], q1 = OILW[0], u = 0;
      for (let i = 0; i < OILW.length - 1; i++) if (t >= OILW[i][0]) { q0 = OILW[i]; q1 = OILW[i + 1]; u = clamp((t - q0[0]) / (q1[0] - q0[0])); }
      const px = lerp(q0[1], q1[1], u), pz = lerp(q0[2], q1[2], u), py = qB + .22, fl = .9 + .1 * Math.sin(t * 13);
      qOilGl.position.set(px, py, pz); qSet(qOilGl, .85 * k * fl);
      const v = ON(t, 25.75, 26.05, 27.7, 28.1); let r0 = OILW[0], r1 = OILW[0], w = 0; for (let i = 0; i < OILW.length - 1; i++) if (t - .3 >= OILW[i][0]) { r0 = OILW[i]; r1 = OILW[i + 1]; w = clamp((t - .3 - r0[0]) / (r1[0] - r0[0])); }
      qOilGl2.position.set(lerp(r0[1], r1[1], w), py, lerp(r0[2], r1[2], w)); qSet(qOilGl2, .7 * v * fl);
      [AAR, ...SN].forEach((f, i) => { const a = i === 0 ? Math.max(ON(t, 30.3, 30.7, 31.5, 32.8), ON(t, 52.6, 53.0, 54.2, 54.7)) : ON(t, 52.8 + .12 * i, 53.2 + .12 * i, 54.2, 54.7);
        qHd[i].position.set(f.group.position.x, f.group.position.y + f.sc * 1.2, f.group.position.z); qSet(qHd[i], f.group.visible ? .8 * a : 0); }); }
    // the bowl with the blood of the ram of ordination in the hand of Moses (8:23): 40.3-52.7; the drops of the sprinkling (8:30): ten, oil and blood, from his hand to Aaron, his sons and their garments (47.7-52.3)
    { const on = MO.group.visible && t >= 40.3 && t < 52.7; qBw.visible = on; if (on) { hpos(qBw, MO, 0, .0); qBw.scale.setScalar(t < 40.55 ? qn(smooth(40.3, 40.55, t)) : 1); }
      const TG = [AAR, SN[0], SN[1], SN[2], AAR, AAR, SN[2], SN[1], SN[0], AAR];
      qDr8.forEach((d, k) => { const t0 = 47.75 + .42 * k, u = (t - t0) / .5; if (u < 0 || u > 1 || !MO.group.visible) return; const h = handW(MO, 0), f = TG[k], q = f.group.position;
        d.visible = true; d.position.set(lerp(h.x, q.x, u), lerp(h.y + .03, q.y + f.sc * (k < 5 ? .55 : .35), u) + .08 * Math.sin(Math.PI * u), lerp(h.z, q.z + .05, u)); d.scale.setScalar(.014); }); }
    // the marks: the right ear (43.9-), the right thumb (44.9-), the foot and the right big toe (45.3-47.4)
    z8Er.visible = AAR.group.visible && t >= 43.9; z8Th.visible = AAR.group.visible && t >= 44.9;
    { const on = AAR.group.visible && t >= 45.3 && t < 47.4; z8Ft.visible = on; z8To.visible = on && t >= 46.1; if (on) z8Ft.scale.setScalar(qn(smooth(45.3, 45.55, t))); }
    // the seven lights of the seven days (8:33-35): lit one after the other (56.85-58.05), they fade with the first light (58.4-58.9)
    qDays.forEach((o, k) => { const on0 = t >= 56.4 && t < 59.0, lit = smooth(56.85 + .2 * k, 57.0 + .2 * k, t) * (1 - smooth(58.4, 58.9, t)), x = 2.1 + .3 * k, z = 9.88, y = gAt(x, z);
      o.m.visible = on0; if (on0) o.m.position.set(x, y, z);
      const fl = .9 + .1 * Math.sin(t * 11 + k * 2); o.fl.visible = lit > .02; o.fl.position.set(x, y + .05, z); o.fl.scale.set(.011, .02 * fl * lit, .011);
      o.gl.position.set(x, y + .06, z); qSet(o.gl, .6 * lit * fl); });
    // the moon over the night of the seven days (56.5-58.5)
    { const mk = ON(t, 56.4, 56.8, 58.2, 58.6), cam = CAMREF, cp = cam && cam.position, on = !!cp && mk > .01 && SID in MOOND; moonM.visible = moonG.visible = on; crescM.visible = crescG.visible = false;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[SID], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
  };
