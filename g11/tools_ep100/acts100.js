  // ================================ the acts (Leviticus 10): the people of the camp. Aaron the priest in his garments, his sons Nadab and Abihu with their censers and Eleazar beside him; Moses; the two cousins who carry the bodies out of the camp; the community of Israel (10:6); the listeners who are taught (10:11);
  // (Cinematic interpretation: who stands where, the walking and the gestures are not in the verses; no body, no wound and no face of the LORD is shown.)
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
  const aR = k => k > .001 ? { a0x: -1.25 * k, a0z: .3 * k } : {};                    // the right hand forward
  const aRU = k => k > .001 ? { a0x: -2.35 * k, a0z: .25 * k } : {};                  // the right hand raised
  const aR2 = k => k > .001 ? { a0x: -1.75 * k, a0z: .3 * k } : {};                   // the right hand forward and up (toward the tent)
  const aUpB = k => k > .001 ? { a0x: -2.4 * k, a1x: -2.4 * k, a0z: -.3 * k, a1z: .3 * k } : {};      // both hands raised
  const aBl = k => k > .001 ? { a0x: -2.0 * k, a1x: -2.0 * k, a0z: -.55 * k, a1z: .55 * k } : {};      // both hands raised and open
  const aCar = k => k > .001 ? { a0x: -1.15 * k, a1x: -1.15 * k, a0z: .12 * k, a1z: -.12 * k } : {};   // both arms forward and low (carrying)
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const lbk = k => k > .001 ? { lx: -.14 * k } : {};                     // the head and the body tilt back (looking up)
  const fall = k => k > .001 ? { lx: 1.5 * k, s: -.5 * k, a0x: -2.9 * k, a1x: -2.9 * k, a0z: -.15 * k, a1z: .15 * k } : {};   // falls on the face: the body pitches forward and shortens toward the feet
  const AAR = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#e0d8c0' }, .5);       // Aaron: white linen, a grey beard (the same Aaron as in Episodes 89-99)
  const CRW = [VQ[0], VQ[1], VQ[2], VQ[3], VQ[4], VQ[5], VQ[6], HB[7], HB[8], HB[9], HB[10], WIV[0], HB[11], HB[12]], BRF = [HB[4], HB[5]];
  // the garments of Aaron and his sons (put on in Leviticus 8), worn from the first picture
  const qDressAll = [...qDress(AAR, 'aaron', 0, [-9, -9, -9, -9, -9, -9, -9]), ...SN.flatMap((f, k) => qDress(f, 'son', k, [-9, -9, -9]))];
  { const wins = [[13.0, 16.1, [[0.9, 11.05], [3.2, 10.95]]], [16.1, 47.0, [[3.2, 10.95]]], [47.0, 49.4, [[3.2, 10.95], [3.35, 10.3], [3.5, 9.85], [3.78, 9.42]]], [49.4, 53.9, [[3.78, 9.42]]], [53.9, 55.3, [[3.78, 9.42], [3.5, 9.9], [3.35, 10.3], [3.2, 10.95]]], [55.3, 100, [[3.2, 10.95]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => (t >= 13.0 && t < 62.95), sp: 8, ph: 9.2, face: (tt, p) => p.mv ? null : tt < 16.1 ? toP([p.x, p.z], [3.75, 11.05]) : tt < 47.0 ? toP([p.x, p.z], [3.75, 11.05]) : tt < 52.2 ? toP([p.x, p.z], [4.0, 8.9]) : tt < 53.9 ? toP([p.x, p.z], [3.3, 12.6]) : tt < 55.3 ? toP([p.x, p.z], [3.75, 11.05]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 9, aR(0.7 * ON(tt, 16.3, 16.55, 17.3, 17.7)), aUpB(0.35 * ON(tt, 18.1, 18.4, 19.4, 19.9)), aO(0.5 * ON(tt, 20.3, 20.6, 21.8, 22.1)), aUpB(0.45 * ON(tt, 22.3, 22.6, 23.4, 23.8)), aF(0.3 * ON(tt, 24.0, 24.5, 36.2, 36.8)), aO(0.3 * ON(tt, 52.4, 52.7, 53.5, 53.9)), aR(0.8 * ON(tt, 55.0, 55.3, 55.8, 56.1)), aO(0.4 * ON(tt, 56.2, 56.5, 58.0, 58.3)), lean(0.1 * ON(tt, 60.45, 60.62, 60.7, 60.85)), lean(0.1 * ON(tt, 61.2, 61.35, 61.45, 61.6)), aR(0.75 * ON(tt, 61.0, 61.5, 200, 201))) }); }
  { const wins = [[0, 34.6, [[3.75, 11.05]]], [34.6, 36.6, [[3.75, 11.05], [3.62, 10.1]]], [36.6, 42.2, [[3.62, 10.1]]], [42.2, 43.9, [[3.62, 10.1], [3.85, 9.5]]], [43.9, 44.6, [[3.85, 9.5]]], [44.6, 45.3, [[3.85, 9.5], [3.72, 9.8]]], [45.3, 47.3, [[3.72, 9.8]]], [47.3, 49.0, [[3.72, 9.8], [3.75, 11.05]]], [49.0, 100, [[3.75, 11.05]]]]; CHK('aar', wins);
    actU(AAR, pth(wins), { show: t => (t >= 0 && t < 62.95), sp: 8, ph: 11.4, face: (tt, p) => p.mv ? null : tt < 3.5 ? toP([p.x, p.z], [3.05, 10.95]) : tt < 6.4 ? toP([p.x, p.z], [3.3, 10.4]) : tt < 13.4 ? toP([p.x, p.z], [3.62, 9.52]) : tt < 28.9 ? toP([p.x, p.z], [3.2, 10.95]) : tt < 31.3 ? toP([p.x, p.z], [3.55, 9.6]) : tt < 34.6 ? toP([p.x, p.z], [3.4, 12.8]) : tt < 36.6 ? toP([p.x, p.z], [4.0, 8.9]) : tt < 38.6 ? toP([p.x, p.z], [4.0, 8.9]) : tt < 42.2 ? toP([p.x, p.z], [3.4, 12.8]) : tt < 44.6 ? toP([p.x, p.z], [4.0, 8.8]) : tt < 47.3 ? toP([p.x, p.z], [4.0, 9.62]) : tt < 49.0 ? toP([p.x, p.z], [4.0, 9.62]) : tt < 54.0 ? toP([p.x, p.z], [3.4, 12.8]) : tt < 55.3 ? toP([p.x, p.z], [3.2, 10.95]) : toP([p.x, p.z], [3.2, 10.95]),
      ex: tt => q9ex(tt, 11, aF(0.3 * ON(tt, 0.3, 0.7, 6.4, 6.9)), aUpB(0.55 * ON(tt, 10.7, 11.1, 13.0, 13.6)), lbk(0.3 * ON(tt, 10.7, 11.1, 13.0, 13.6)), aF(0.5 * ON(tt, 13.8, 14.2, 16.0, 16.5)), aF(0.3 * ON(tt, 16.6, 17.0, 23.6, 24.0)), aF(0.5 * ON(tt, 24.0, 24.5, 28.4, 29.0)), lean(0.1 * ON(tt, 24.0, 24.8, 28.0, 28.8)), aF(0.4 * ON(tt, 29.1, 29.5, 34.2, 34.8)), lbk(0.8 * ON(tt, 36.6, 37.1, 38.4, 38.9)), aO(0.6 * ON(tt, 36.7, 37.1, 38.4, 38.9)), aF(0.3 * ON(tt, 38.9, 39.3, 42.0, 42.4)), aF(0.3 * ON(tt, 42.3, 42.6, 44.5, 44.8)), aR2(0.6 * ON(tt, 45.5, 45.9, 47.0, 47.4)), aR(0.55 * ON(tt, 49.2, 49.5, 49.9, 50.2)), aO(0.4 * ON(tt, 50.3, 50.6, 52.0, 52.4)), aF(0.3 * ON(tt, 52.4, 52.8, 57.8, 58.3)), aO(0.5 * ON(tt, 58.4, 58.7, 59.4, 59.8)), aF(0.3 * ON(tt, 59.9, 60.3, 62.9, 63.0))) }); }
  { const wins = [[0, 100, [[4.25, 11.25]]]]; CHK('sn2', wins);
    actU(SN[2], pth(wins), { show: t => (t >= 0 && t < 62.95), sp: 8, ph: 35.4, face: (tt, p) => p.mv ? null : tt < 6.4 ? toP([p.x, p.z], [3.05, 10.95]) : tt < 13.4 ? toP([p.x, p.z], [3.62, 9.52]) : tt < 28.9 ? toP([p.x, p.z], [3.75, 11.05]) : tt < 36.0 ? toP([p.x, p.z], [3.4, 12.8]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 35, aF(0.3 * ON(tt, 0.3, 0.8, 100, 101)), lean(0.12 * ON(tt, 24.0, 24.8, 28.0, 28.8)), lean(0.12 * ON(tt, 31.3, 32.0, 36.2, 36.9))) }); }
  { const wins = [[0, 6.4, [[3.05, 10.95]]], [6.4, 8.2, [[3.05, 10.95], [3.2, 10.3], [3.45, 9.85], [3.62, 9.52]]], [8.2, 100, [[3.62, 9.52]]]]; CHK('sn0', wins);
    actU(SN[0], pth(wins), { show: t => (t >= 0 && t < 14.45), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : tt < 6.4 ? toP([p.x, p.z], [4.0, 10.15]) : toP([p.x, p.z], [4.0, 8.8]), y: tt => .02 * smooth(12.75, 13.35, tt),
      ex: tt => q9ex(tt, 31, aR(0.55 * ON(tt, 3.3, 3.6, 7.6, 8.0)), aR2(0.8 * ON(tt, 7.9, 8.4, 12.6, 12.9)), lbk(0.15 * ON(tt, 6.7, 7.2, 8.0, 8.4)), lbk(0.5 * ON(tt, 11.0, 11.3, 12.6, 12.9)), fall(ON(tt, 12.75, 13.35, 200, 201))) }); }
  { const wins = [[0, 6.4, [[2.55, 11.0]]], [6.4, 8.2, [[2.55, 11.0], [2.8, 10.3], [3.05, 9.9], [3.22, 9.62]]], [8.2, 100, [[3.22, 9.62]]]]; CHK('sn1', wins);
    actU(SN[1], pth(wins), { show: t => (t >= 0 && t < 14.45), sp: 8, ph: 32.7, face: (tt, p) => p.mv ? null : tt < 6.4 ? toP([p.x, p.z], [3.05, 10.95]) : toP([p.x, p.z], [4.0, 8.8]), y: tt => .02 * smooth(12.81, 13.41, tt),
      ex: tt => q9ex(tt, 32, aR(0.55 * ON(tt, 3.3, 3.6, 7.6, 8.0)), aR2(0.8 * ON(tt, 7.9, 8.4, 12.6, 12.9)), lbk(0.15 * ON(tt, 6.7, 7.2, 8.0, 8.4)), lbk(0.5 * ON(tt, 11.0, 11.3, 12.6, 12.9)), fall(ON(tt, 12.81, 13.41, 200, 201))) }); }
  { const wins = [[0, 24.5, [[-1.2, 10.3]]], [24.5, 28.9, [[-1.2, 10.3], [1.6, 10.2], [3.62, 9.8]]], [28.9, 29.55, [[3.62, 9.8]]], [29.55, 33.4, [[3.62, 9.8], [3.2, 10.5], [1.5, 10.9], [-0.8, 11.0]]]]; CHK('br0', wins);
    actU(HB[4], pth(wins), { show: t => (t >= 24.5 && t < 33.5), sp: 8, ph: 60.0, face: (tt, p) => p.mv ? null : tt < 28.9 ? toP([p.x, p.z], [3.5, 9.6]) : toP([p.x, p.z], [3.5, 9.5]),
      ex: tt => q9ex(tt, 60, lean(0.55 * ON(tt, 28.7, 29.0, 29.3, 29.6)), aCar(0.9 * ON(tt, 29.4, 29.8, 33.2, 33.5)), lbk(0.3 * ON(tt, 29.6, 30.0, 33.0, 33.5)), aF(0.3 * ON(tt, 28.0, 28.4, 28.8, 29.0))) }); }
  { const wins = [[0, 24.5, [[-1.4, 10.0]]], [24.5, 28.9, [[-1.4, 10.0], [1.4, 9.95], [3.2, 9.85]]], [28.9, 29.55, [[3.2, 9.85]]], [29.55, 33.4, [[3.2, 9.85], [2.4, 10.3], [1.2, 10.5], [-1.0, 10.5]]]]; CHK('br1', wins);
    actU(HB[5], pth(wins), { show: t => (t >= 24.5 && t < 33.5), sp: 8, ph: 61.1, face: (tt, p) => p.mv ? null : tt < 28.9 ? toP([p.x, p.z], [3.5, 9.6]) : toP([p.x, p.z], [3.5, 9.5]),
      ex: tt => q9ex(tt, 61, lean(0.55 * ON(tt, 28.7, 29.0, 29.3, 29.6)), aCar(0.9 * ON(tt, 29.4, 29.8, 33.2, 33.5)), lbk(0.3 * ON(tt, 29.6, 30.0, 33.0, 33.5)), aF(0.3 * ON(tt, 28.0, 28.4, 28.8, 29.0))) }); }
  { const wins = [[30.0, 32.2, [[-0.3, 12.4], [2.3, 12.4]]], [32.2, 47.4, [[2.3, 12.4]]], [47.4, 48.9, [[2.3, 12.4], [2.3, 11.95]]], [48.9, 100, [[2.3, 11.95]]]]; CHK('cr0', wins);
    actU(VQ[0], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 41.0, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 40, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.230000000000004, [[5.4, 12.4], [2.8, 12.4]]], [32.230000000000004, 47.4, [[2.8, 12.4]]], [47.4, 48.9, [[2.8, 12.4], [2.8, 12.01]]], [48.9, 100, [[2.8, 12.01]]]]; CHK('cr1', wins);
    actU(VQ[1], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 41.9, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 41, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.260000000000005, [[0.7, 12.4], [3.3, 12.4]]], [32.260000000000005, 47.4, [[3.3, 12.4]]], [47.4, 48.9, [[3.3, 12.4], [3.3, 11.95]]], [48.9, 100, [[3.3, 11.95]]]]; CHK('cr2', wins);
    actU(VQ[2], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 42.8, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 42, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.290000000000006, [[6.4, 12.4], [3.8, 12.4]]], [32.290000000000006, 47.4, [[3.8, 12.4]]], [47.4, 48.9, [[3.8, 12.4], [3.8, 12.01]]], [48.9, 100, [[3.8, 12.01]]]]; CHK('cr3', wins);
    actU(VQ[3], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 43.7, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 43, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.32, [[1.7, 12.4], [4.3, 12.4]]], [32.32, 47.4, [[4.3, 12.4]]], [47.4, 48.9, [[4.3, 12.4], [4.3, 11.95]]], [48.9, 100, [[4.3, 11.95]]]]; CHK('cr4', wins);
    actU(VQ[4], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 44.6, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 44, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.35, [[7.4, 12.4], [4.8, 12.4]]], [32.35, 47.4, [[4.8, 12.4]]], [47.4, 48.9, [[4.8, 12.4], [4.8, 12.01]]], [48.9, 100, [[4.8, 12.01]]]]; CHK('cr5', wins);
    actU(VQ[5], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 45.5, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 45, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.38, [[2.7, 12.4], [5.3, 12.4]]], [32.38, 47.4, [[5.3, 12.4]]], [47.4, 48.9, [[5.3, 12.4], [5.3, 11.95]]], [48.9, 100, [[5.3, 11.95]]]]; CHK('cr6', wins);
    actU(VQ[6], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 46.4, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 46, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.410000000000004, [[5.15, 12.9], [2.55, 12.9]]], [32.410000000000004, 47.4, [[2.55, 12.9]]], [47.4, 48.9, [[2.55, 12.9], [2.55, 12.4]]], [48.9, 100, [[2.55, 12.4]]]]; CHK('cr7', wins);
    actU(HB[7], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 47.3, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 47, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.440000000000005, [[0.45, 12.9], [3.05, 12.9]]], [32.440000000000005, 47.4, [[3.05, 12.9]]], [47.4, 48.9, [[3.05, 12.9], [3.05, 12.46]]], [48.9, 100, [[3.05, 12.46]]]]; CHK('cr8', wins);
    actU(HB[8], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 48.2, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 48, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.470000000000006, [[6.15, 12.9], [3.55, 12.9]]], [32.470000000000006, 47.4, [[3.55, 12.9]]], [47.4, 48.9, [[3.55, 12.9], [3.55, 12.4]]], [48.9, 100, [[3.55, 12.4]]]]; CHK('cr9', wins);
    actU(HB[9], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 49.1, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 49, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.5, [[1.45, 12.9], [4.05, 12.9]]], [32.5, 47.4, [[4.05, 12.9]]], [47.4, 48.9, [[4.05, 12.9], [4.05, 12.46]]], [48.9, 100, [[4.05, 12.46]]]]; CHK('cr10', wins);
    actU(HB[10], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 50.0, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 50, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.53, [[7.15, 12.9], [4.55, 12.9]]], [32.53, 47.4, [[4.55, 12.9]]], [47.4, 48.9, [[4.55, 12.9], [4.55, 12.4]]], [48.9, 100, [[4.55, 12.4]]]]; CHK('cr11', wins);
    actU(WIV[0], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 50.9, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 51, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.56, [[2.45, 12.9], [5.05, 12.9]]], [32.56, 47.4, [[5.05, 12.9]]], [47.4, 48.9, [[5.05, 12.9], [5.05, 12.46]]], [48.9, 100, [[5.05, 12.46]]]]; CHK('cr12', wins);
    actU(HB[11], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 51.8, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 52, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  { const wins = [[30.0, 32.59, [[8.15, 12.9], [5.55, 12.9]]], [32.59, 47.4, [[5.55, 12.9]]], [47.4, 48.9, [[5.55, 12.9], [5.55, 12.4]]], [48.9, 100, [[5.55, 12.4]]]]; CHK('cr13', wins);
    actU(HB[12], pth(wins), { show: t => (t >= 30.0 && t < 54.0), sp: 8, ph: 52.7, face: (tt, p) => p.mv ? null : tt < 47.4 ? toP([p.x, p.z], [3.9, 10.2]) : toP([p.x, p.z], [3.75, 11.05]),
      ex: tt => q9ex(tt, 53, lean(0.2 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.5 * ON(tt, 32.3, 32.9, 36.4, 37.0)), aF(0.1 * ON(tt, 37.0, 37.6, 47.0, 47.4)), aF(0.3 * ON(tt, 49.0, 49.5, 53.5, 54.0))) }); }
  const post100 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
  };
