  // ================================ the acts (Leviticus 14): the people of the camp. The priest goes out of the camp to the healed man (14:1-3), the rite with the two birds at the flat stone (14:4-7), the bird flies away (14:7), he washes, shaves and bathes at the pond (14:8), enters the camp and sits seven days outside his tent (14:8-9),
  // on the eighth day he brings lambs, flour and oil to the priest at the altar (14:10), the priest puts oil and a dark red touch on his right ear, thumb and toe (14:14-17), a poor man brings one lamb and two birds (14:21-22), the priest makes atonement and he is clean (14:20, 14:31). (Cinematic interpretation: the men, the places, the walking and the gestures are not in the verses; nothing is graphic and the killing of the bird is not shown.)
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

  const D = a => a * Math.PI / 180;
  const P14 = { ap: [3.75, 11.05], rk: [7.95, 10.85], pri: [7.2, 11.12], man: [7.85, 11.0], ts: [7.0, 10.3], exp: [4.16, 11.12] };   // the places of the story (see data104.py)
  // a heading that follows the shot: [[t0, heading in degrees, blend seconds], ...] (0 degrees faces the camera of a shot from the south, 90 faces east, -90 faces west; a heading of a person always turns the shortest way)
  const FH = (...sg) => (tt, p) => { let i = 0; for (let q = 0; q < sg.length; q++) if (tt >= sg[q][0]) i = q; const cur = D(sg[i][1]); if (i === 0) return cur; const pv = D(sg[i - 1][1]), k = smooth(sg[i][0], sg[i][0] + (sg[i][2] ?? .35), tt); let d = cur - pv; d = Math.atan2(Math.sin(d), Math.cos(d)); return pv + d * k; };
  const ST2 = (f, x, z, face, show, ph, ex, y) => { const wins = [[0, 100, [[x, z]]]]; CHK('s2' + ph, wins); actU(f, pth(wins), { show, sp: 8, ph, face, ex, y }); };
  const sit = k => k > .001 ? { s: -.36 * k, lx: .05 * k } : {};                              // sits down (the figure shortens toward its feet)
  const aDn = k => k > .001 ? { a0x: -.7 * k, a1x: -.7 * k, a0z: .2 * k, a1z: -.2 * k } : {};   // both hands low and forward (over a basin)
  const aL1 = k => k > .001 ? { a1x: -1.3 * k, a1z: -.2 * k } : {};                            // the left hand forward (holds the bird)
  const aL1U = k => k > .001 ? { a1x: -2.3 * k, a1z: -.25 * k } : {};                          // the left hand raised
  const carry = (f, i, m, on, dx = 0, dy = 0, dz = 0, ry = 0, sc = 1) => { if (on && f.group.visible) { const hd = handW(f, i); m.position.set(hd.x + dx, hd.y + dy, hd.z + dz); m.rotation.set(0, f.group.rotation.y - Math.PI / 2 + ry, 0); m.scale.setScalar(sc); m.visible = true; } else m.visible = false; };
  // ---- the people of the story: the healed man in the torn clothes of Episode 103 (his hair hanging loose, a beard), the same man clean with his head shaved, bathing, and a poor man
  const HMT = PROPT(14201, { pants: '#a49470', top: '#6a4a32', skin: '#9a6a44', hair: '#1e1208', long: true, beard: '#2a1a10', cloth: null, sash: null }, .45);                       // the healed man in torn clothes
  const HC = PROPT(14202, { pants: '#efe6d0', top: '#e8dcc0', skin: '#9a6a44', hair: '#9a6a44', cloth: null, sash: '#4a7a8a' }, .45);                                               // the same man, washed, his head shaved
  const HWB = PROPT(14203, { pants: '#efe6d0', top: '#9a6a44', skin: '#9a6a44', hair: '#9a6a44', cloth: null, sash: null }, .45);                                                     // the same man bathing (bare to the waist)
  const PM = PROPT(14204, { pants: '#c8b890', top: '#8a7a60', skin: '#a8714a', hair: '#3a2a1c', beard: '#4a3a2a', cloth: '#b8a888', sash: null }, .43);                              // a poor man
  const tornM = qmk(14220, b => { for (let k = 0; k < 11; k++) { const a = k / 11 * 6.283 + .2, r = .2 - .02 * (k % 3), h = .06 + .07 * ((k * 5) % 4) / 3; b.box(k % 2 ? '#8a7650' : '#6a5238', [Math.sin(a) * r, h / 2 + .005, Math.cos(a) * r], [.05, h, .024], [0, a, (k % 3 - 1) * .18], .01); }
    b.box('#e8dcc0', [.05, .6, .145], [.035, .2, .012], [0, 0, .5], .002); b.box('#e8dcc0', [-.06, .38, .13], [.03, .14, .012], [0, 0, -.4], .002); b.box('#4a3622', [.07, .46, .14], [.022, .12, .012], [0, 0, .5], .002); });
  const locksM = qmk(14221, b => { for (const s of [-1, 1]) { b.box('#1e1208', [.088 * s, .93, .0], [.034, .22, .06], [0, 0, .08 * s], .01); b.box('#1e1208', [.07 * s, .9, -.06], [.04, .2, .05], [0, 0, .1 * s], .01); } });
  HMT.group.add(tornM, locksM);
  // the marks (14:14-17): the right ear, the right thumb, the right big toe: small and restrained; the foot that shows below the tunic
  const fooM = qmk(14222, b => b.add(G.ico0, '#c8946a', [0, 0, 0], [.05, .026, .095], [0, 0, 0], .02), false); fooM.position.set(-.085, .02, .335); fooM.visible = false; HC.group.add(fooM);
  const mEar = mark14(HC.group, -.098, 1.0, .02, .02), mTh = mark14(HC.arms[0], 0, -.455, .032, .022), mToe = mark14(fooM, 0, .022, .075, .026);
  // ---- Aaron the priest goes out of the camp to the healed man (14:1-3), does the rite at the flat stone (14:4-7), and returns to the altar (14:10)
  const PRIW = [[0, 4.55, [P14.ap]], [4.55, 8.3, [P14.ap, [4.75, 11.35], [5.8, 11.5], [6.6, 11.28], P14.pri]], [8.3, 33.4, [P14.pri]], [33.4, 39.4, [P14.pri, [6.3, 11.4], [5.0, 11.4], P14.ap]], [39.4, 100, [P14.ap]]]; CHK('priest', PRIW);
  const FHA = FH([0, -20], [1.3, -10], [8.3, 80, .4], [10.3, 15, .5], [16.0, 15, .4], [24.15, 80, .5], [29.6, 70, .5], [33.4, 80, .5], [44.0, 85, .5]);
  actU(AAR, pth(PRIW), { show: W_(0, 100), sp: 8, ph: 11.4, face: (tt, p) => p.mv ? null : FHA(tt, p),
    ex: tt => { const dip1 = ON(tt, 19.2, 19.55, 19.95, 20.3), dip2 = ON(tt, 23.2, 23.5, 23.85, 24.15), hld = ON(tt, 18.8, 19.1, 24.2, 24.5) * (1 - dip1) * (1 - dip2);
      let fl = 0; for (let k = 0; k < 7; k++) fl += ON(tt, 24.35 + .42 * k, 24.45 + .42 * k, 24.55 + .42 * k, 24.8 + .42 * k);
      return q9ex(tt, 11, aF(0.4 * ON(tt, 1.3, 1.7, 2.3, 2.6)), aR(0.5 * ON(tt, 8.9, 9.3, 9.7, 9.9)), aR2(0.8 * ON(tt, 9.8, 10.1, 10.9, 11.2)), aF(0.4 * ON(tt, 10.6, 11.0, 12.3, 12.6)),
        aR(0.6 * ON(tt, 12.6, 12.9, 13.3, 13.5)), aR(0.6 * ON(tt, 13.5, 13.8, 14.2, 14.4)), aR(0.6 * ON(tt, 14.5, 14.8, 15.9, 16.1)),
        aR(0.9 * ON(tt, 16.1, 16.4, 16.6, 16.9)), aDn(0.9 * ON(tt, 16.9, 17.3, 18.0, 18.4)), aF(0.9 * hld), aDn(0.5 * (dip1 + dip2)),
        aR2(0.55 * Math.min(1, fl)), aRU(0.9 * ON(tt, 27.0, 27.3, 28.4, 28.7)), aL1(0.9 * ON(tt, 28.6, 28.9, 29.5, 29.75)), aL1U(0.9 * ON(tt, 29.6, 29.8, 30.3, 30.7)),
        aR(0.6 * ON(tt, 41.0, 41.3, 41.9, 42.2)), aR(0.9 * ON(tt, 44.3, 44.6, 46.6, 46.9)), aRU(0.55 * ON(tt, 46.6, 46.9, 47.2, 47.4)), aR(0.8 * ON(tt, 47.4, 47.7, 47.9, 48.1)), aR(0.9 * ON(tt, 48.0, 48.3, 49.4, 49.7)),
        aF(0.3 * ON(tt, 50.0, 50.4, 54.2, 54.5)), aR(0.8 * ON(tt, 54.4, 54.7, 55.6, 55.9)), aRU(0.9 * ON(tt, 56.2, 56.5, 58.0, 58.4)), aO(0.3 * ON(tt, 58.6, 58.9, 62.0, 62.9)),
        lean(0.05 * ON(tt, 10.6, 11.0, 12.3, 12.6)), lean(0.3 * (ON(tt, 16.2, 16.5, 16.7, 16.9) + ON(tt, 16.9, 17.3, 18.0, 18.4) + dip1 + dip2)), lean(0.1 * hld), lean(0.3 * ON(tt, 47.9, 48.2, 49.4, 49.7)), lbk(0.1 * ON(tt, 27.0, 27.3, 28.4, 28.7))); } });
  // ---- the healed man sits on the low rock before his shelter (14:1-3: outside the camp), stands when the priest comes, bows while he is sprinkled (14:7), is declared clean, and goes to the pond
  const HMTW = [[2.45, 8.4, [P14.rk]], [8.4, 9.0, [P14.rk, P14.man]], [9.0, 31.0, [P14.man]], [31.0, 32.7, [P14.man, [8.1, 10.2], [8.15, 9.3], [7.75, 8.9]]], [32.7, 33.9, [[7.75, 8.9]]]]; CHK('ht', HMTW);
  const FHMT = FH([2.45, -75], [8.9, -95, .5], [31.0, -95], [32.7, 85, .01]);
  actU(HMT, pth(HMTW), { show: W_(2.45, 33.9), sp: 8, ph: 14.0, face: (tt, p) => p.mv ? null : FHMT(tt, p),
    ex: tt => q9ex(tt, 14, sit(1 - smooth(8.4, 8.95, tt)), aR(0.85 * ON(tt, 2.9, 3.3, 4.2, 4.5)), aF(0.3 * ON(tt, 9.5, 9.9, 16.0, 16.4)), lean(0.1 * ON(tt, 24.2, 24.6, 26.8, 27.0)),
      aO(0.45 * ON(tt, 27.2, 27.6, 29.0, 29.5)), lbk(0.14 * ON(tt, 29.7, 30.1, 30.9, 31.2)), aCar(0.8 * ON(tt, 33.0, 33.2, 33.7, 33.85)), lean(0.2 * ON(tt, 33.0, 33.2, 33.7, 33.85)), { a0x: -.22 * Math.sin(tt * 6.5) * ON(tt, 33.1, 33.3, 33.6, 33.8), a1x: -.22 * Math.sin(tt * 6.5 + 1.6) * ON(tt, 33.1, 33.3, 33.6, 33.8) }) });
  // ---- the same man, clean with his head shaved (14:9): at the pond he shaves (33.85-34.55), bathes (34.55-35.7), walks into the camp (35.7-36.85) and sits outside his tent seven days (36.85-40.8)
  const HCW = [[33.85, 34.55, [[7.75, 8.9]]], [35.7, 36.85, [[7.7, 9.1], [7.45, 9.65], [7.2, 10.05], P14.ts]], [36.85, 41.1, [P14.ts]], [41.1, 44.35, [P14.ts, [6.7, 10.9], [5.8, 11.3], [4.95, 11.25], P14.exp]], [44.35, 49.8, [P14.exp]], [49.8, 51.0, [P14.exp, [5.7, 11.7]]], [51.0, 100, [[5.7, 11.7]]]]; CHK('hc', HCW);
  const FHC = FH([33.85, 80], [35.7, -150, .01], [36.85, -20, .4], [41.1, -90, .01], [44.35, -35, .3], [49.8, -130, .5], [50.9, -60, .6], [58.5, -20, .5]);
  actU(HC, pth(HCW), { show: t => (t >= 33.85 && t < 34.55) || t >= 35.7, sp: 8, ph: 15.0, face: (tt, p) => p.mv ? null : FHC(tt, p),
    ex: tt => q9ex(tt, 15, aRU(0.7 * ON(tt, 33.95, 34.15, 34.35, 34.5)), sit(ON(tt, 36.85, 37.2, 40.85, 41.1)), aF(0.25 * ON(tt, 37.3, 37.7, 40.5, 40.9)), aCar(0.9 * ON(tt, 41.2, 41.45, 44.2, 44.4)), lean(0.08 * ON(tt, 44.4, 44.8, 46.5, 46.8)),
      aR(0.9 * ON(tt, 47.2, 47.5, 47.8, 48.0)), aF(0.3 * ON(tt, 50.9, 51.3, 58.0, 58.4)), aO(0.3 * ON(tt, 58.6, 58.9, 62.0, 62.9))) });
  ST2(HWB, 8.0, 8.7, FH([34.55, 80]), W_(34.55, 35.7), 16.0, tt => q9ex(tt, 16, aBl(0.5 * ON(tt, 34.7, 35.0, 35.4, 35.6)), lbk(0.08 * ON(tt, 34.9, 35.2, 35.5, 35.7))));
  // ---- the people who welcome him at the edge of the camp (35.7-40.8) and the people of the yard at the eighth day
  [[WIV[0], [6.65, 10.05], FH([35.0, 85]), 35.0, 40.8, 17.0], [KID[0], [7.35, 10.2], FH([35.0, 150]), 35.2, 40.8, 18.0], [HB[5], [6.7, 9.7], FH([35.0, 100]), 35.4, 38.2, 19.0]].forEach(([f, p, fh, a, b, ph]) => {
    ST2(f, p[0], p[1], (tt, q) => fh(tt, q), W_(a, b), ph, tt => q9ex(tt, ph, aO(0.5 * ON(tt, 35.9, 36.2, 36.9, 37.2)), lean(0.04 * ON(tt, 37.5, 37.9, 40.3, 40.8)))); });
  // the people of the yard at the eighth day and at the atonement (the offerings are brought to the priest in front of them)
  [[HB[4], [3.2, 10.65], 41.0, 62.9, 20.0], [VQ[1], [2.6, 10.55], 41.0, 62.9, 21.0], [WIV[2], [5.9, 11.0], 41.0, 62.9, 22.0], [KID[2], [5.25, 10.85], 41.0, 62.9, 23.0]].forEach(([f, p, a, b, ph]) => {
    ST2(f, p[0], p[1], (tt, q) => Math.atan2(4.4 - q.x, 11.2 - q.z), W_(a, b), ph, tt => q9ex(tt, ph, lean(0.04 * ON(tt, 44.5, 44.9, 56.0, 56.5)))); });
  // ---- the poor man (14:21-22): he waits in the yard, comes to the priest with one lamb and a basket with two birds, kneels while the priest makes atonement (14:20, 14:31), rises clean
  const PMW = [[49.8, 52.6, [[6.4, 12.0], [5.6, 11.75], [4.95, 11.4], [4.5, 11.3]]], [52.6, 100, [[4.5, 11.3]]]]; CHK('pm', PMW);
  const FHP = FH([49.8, -110], [52.6, -40, .4], [58.5, -30, .5]);
  actU(PM, pth(PMW), { show: W_(49.8, 100), sp: 8, ph: 24.0, face: (tt, p) => p.mv ? null : FHP(tt, p),
    ex: tt => q9ex(tt, 24, aCar(ON(tt, 49.6, 50.0, 54.3, 54.7)), lean(0.1 * ON(tt, 54.4, 54.8, 55.8, 56.0)), sit(ON(tt, 55.9, 56.3, 58.2, 58.5)), aBl(0.7 * ON(tt, 58.7, 59.0, 61.5, 62.2))) });
  // ---- the lambs of the eighth day (14:10) follow the healed man, and the poor man's lamb (14:21)
  [[0, 0.0, 0.0], [1, .15, .14], [2, .3, -.14]].forEach(([k, dl, off]) => {
    const wins = [[41.1 + dl, 44.5 + dl, [[P14.ts[0] - .35, P14.ts[1] + .35 + off], [6.3, 10.9 + off], [5.5, 11.35 + off], [5.1, 11.5 + off]]], [44.5 + dl, 50.0, [[5.1, 11.5 + off]]]]; CHK('lamb' + k, wins);
    const ls = mkAn('sh', 14500 + k); lvFoot(ls, 'cloven'); addAn(ls, pth(wins), { sc: .3, hd: null, show: W_(41.1, 50.0) }); });
  { const wins = [[49.8, 52.7, [[6.5, 12.2], [5.7, 11.95], [5.1, 11.65], [4.9, 11.5]]], [52.7, 100, [[4.9, 11.5]]]]; CHK('lamp', wins);
    const ls = mkAn('sh', 14510); lvFoot(ls, 'cloven'); addAn(ls, pth(wins), { sc: .3, hd: null, show: W_(49.8, 100) }); }
  const hold104 = t => {
    // the cage, the birds: the darker bird is taken in the right hand (16.5-18.3: over the basin, nothing is shown), the pale bird in the left hand (18.9-29.75)
    { const cp = cageG.position, cs = cageG.scale.x, cv = cageG.visible, put = (m, dx, dz, ry) => { m.position.set(cp.x + dx * cs, cp.y + .016 * cs, cp.z + dz * cs); m.rotation.set(0, ry, 0); m.scale.setScalar(.72 * cs); m.visible = true; };
      if (cv && t < 16.5) put(birdD, .04, .015, -.5); else if (AAR.group.visible && t >= 16.5 && t < 18.3) { const hd = midH(AAR, -.43); birdD.position.set(hd.x, hd.y + .01, hd.z); birdD.rotation.set(0, AAR.group.rotation.y - Math.PI / 2, 0); birdD.scale.setScalar(.72); birdD.visible = true; } else birdD.visible = false;
      if (cv && t < 18.9) put(birdP, -.035, -.01, .6); else if (AAR.group.visible && t >= 18.9 && t < 29.75) { const hd = handW(AAR, 1); birdP.position.set(hd.x, hd.y + .005, hd.z); birdP.rotation.set(0, AAR.group.rotation.y - Math.PI / 2, 0); birdP.scale.setScalar(.72); birdP.visible = true; } else birdP.visible = false; }
    // the bundle in the right hand (18.8-27.0: upright, then upside down over the basin at the two dips; it points toward the man while he is sprinkled)
    { const on = t >= 18.8 && t < 27.4 && AAR.group.visible; bundleH.visible = on; if (on) { const hd = handW(AAR, 0), dp = ON(t, 19.2, 19.55, 19.95, 20.3) + ON(t, 23.2, 23.5, 23.85, 24.15), sp = ON(t, 24.3, 24.6, 26.9, 27.2);
        bundleH.position.set(hd.x, hd.y - .02, hd.z); bundleH.rotation.set(0, AAR.group.rotation.y, 0); bundleH.rotation.z = Math.PI * .92 * Math.min(1, dp) + (-1.1) * sp * (1 - Math.min(1, dp)); bundleH.rotation.order = 'YXZ'; bundleH.scale.setScalar(1); } }
    // the seven drops of the sprinkling (14:7): from the bundle to the man
    drops14.forEach((d, k) => { const t0 = 24.4 + .42 * k, u = (t - t0) / .5; if (u < 0 || u > 1 || !AAR.group.visible || !HMT.group.visible) { d.visible = false; return; } const h = handW(AAR, 0), q = HMT.group.position;
      d.visible = true; d.position.set(lerp(h.x, q.x + .02, u), lerp(h.y + .03, q.y + .36, u) + .06 * Math.sin(Math.PI * u), lerp(h.z, q.z, u)); d.scale.setScalar(.013 * (1 - .3 * u)); });
    // the living bird takes off from the left hand (29.75) and flies north-west over the camp into the open country (14:7)
    { const FK = [[29.75, 7.45, .0, 11.0, .3], [30.0, 7.4, .0, 10.95, .42], [30.4, 7.1, .0, 10.8, .75], [30.9, 6.3, .0, 10.4, 1.2], [31.6, 4.7, .0, 9.3, 1.9], [32.3, 2.4, .0, 7.8, 2.6], [32.9, -0.2, .0, 6.2, 3.2], [33.6, -3.5, .0, 3.8, 3.8], [34.5, -7.5, .0, 0.5, 4.4]];
      const on = t >= 29.75 && t < 34.5; flyB.group.visible = on; if (on) { let i = 0; while (i < FK.length - 2 && t >= FK[i + 1][0]) i++; const a = FK[i], b = FK[i + 1], u = (t - a[0]) / (b[0] - a[0]);
        const x = lerp(a[1], b[1], u), z = lerp(a[3], b[3], u), y = hC(x, z) + lerp(a[4], b[4], u); flyB.group.position.set(x, y, z); flyB.group.rotation.set(0, Math.atan2(-(b[3] - a[3]), b[1] - a[1]), .1 * Math.sin(t * 5));
        const fl = Math.sin(t * 24) * (.5 + .4 * smooth(29.8, 30.6, t)); flyB.wings.forEach((w2, kk) => { w2.rotation.x = (kk ? 1 : -1) * (.2 + fl); }); } }
    // the razor and the hair that falls (14:9)
    carry(HC, 0, razorM, HC.group.visible && t >= 33.9 && t < 34.55, .0, .0, .0, Math.PI / 2, 1);
    clipM.forEach((m, k) => { const t0 = 33.95 + .035 * k, u = (t - t0) / .5; if (u < 0 || u > 1 || !HC.group.visible) { m.visible = false; return; } const q = HC.group.position, y0 = q.y + .46;
      m.visible = true; m.position.set(q.x + .06 * Math.sin(k * 2.1) + .04 * u * Math.cos(k), lerp(y0, q.y + .02, u * u), q.z + .06 * Math.cos(k * 1.7)); m.rotation.set(u * 3, k, u * 2); });
    // the cloak in the water while he washes his clothes (14:8)
    { const w = HMT.group.visible && t >= 33.1 && t < 33.85; cloakP.visible = w; if (w) { const q = Math.sin((t - 33.1) * 6.5); cloakP.position.set(7.95 + .05 * q, hC(7.95, 8.75) + .09 + .006 * Math.sin(t * 9), 8.75 + .01 * q); cloakP.rotation.y = .25 * q; } }
    // the water of the bath (14:9)
    bathD.forEach((d, k) => { const t0 = 34.8 + .12 * k, u = ((t - t0) % .6) / .6, on = HWB.group.visible && t >= t0 && t < 35.6; d.visible = on; if (on) { const q = HWB.group.position; d.position.set(q.x + .14 * Math.sin(k * 2.3) , q.y + .4 - .38 * u * u, q.z + .1 * Math.cos(k * 1.9)); d.scale.setScalar(.012); } });
    // the tray of the eighth day (14:10): flour and oil carried in both hands from his tent to the priest
    { const on = HC.group.visible && t >= 41.3 && t < 44.5, hd = midH(HC, -.43); trayG.visible = on; if (on) { trayG.position.set(hd.x, hd.y - .01, hd.z); trayG.rotation.set(0, HC.group.rotation.y, 0); trayG.scale.setScalar(.9); } }
    // the bowl of oil in the right hand of the priest (14:14-17)
    carry(AAR, 0, bowlG, AAR.group.visible && t >= 44.4 && t < 49.6, .0, .0, .0, 0, 1);
    // the marks: the right ear (46.85-), the right thumb (47.5-), the foot and the right big toe (48.0-49.9)
    mEar.visible = HC.group.visible && t >= 46.85 && t < 50.0; mTh.visible = HC.group.visible && t >= 47.5 && t < 50.0;
    { const on = HC.group.visible && t >= 48.0 && t < 50.0; fooM.visible = on; if (on) fooM.scale.setScalar(qn(smooth(48.0, 48.25, t))); mToe.visible = on && t >= 48.2; }
    // the poor man's basket with two birds (14:21-22)
    { const on = PM.group.visible && t >= 49.8 && t < 54.9, hd = midH(PM, -.43); bskP.visible = on; if (on) { bskP.position.set(hd.x, hd.y - .02, hd.z); bskP.rotation.set(0, PM.group.rotation.y, 0); bskP.scale.setScalar(.9); } }
    dvP.forEach(d => { d.visible = bskP.visible; });
    if (window.__DBG104) window.__d104 = { h0: handW(AAR, 0).toArray(), h1: handW(AAR, 1).toArray(), pri: AAR.group.position.toArray(), man: HMT.group.position.toArray(), manVis: HMT.group.visible, bsn: bsnG.position.toArray(), cage: cageG.position.toArray(), hc: HC.group.position.toArray(), mh0: handW(HC, 0).toArray(), pm: PM.group.position.toArray() };
    // the soft light when he is clean (14:20, 14:31)
    { const k = ON(t, 58.5, 58.9, 60.0, 61.2); cleanGl.visible = k > .01 && PM.group.visible; if (cleanGl.visible) { const q = PM.group.position; cleanGl.position.set(q.x, q.y + .28, q.z); cleanGl.material.opacity = .55 * k; } }
  };
  const post104 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
    hold104(t);
  };
