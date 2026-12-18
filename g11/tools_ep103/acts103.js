  // ================================ the acts (Leviticus 13): the people of the camp. Moses and Aaron listen to the LORD (13:1); three men come to the priest with a mark on the arm (13:2): the first is declared unclean (13:3), the second is kept apart seven days and examined again, the mark has faded, he is clean and washes his clothes (13:4-6),
  // the third has a mark that has spread and is declared unclean (13:7-8); the same examination for a boil, a burn, a sore on the head and in the beard (13:18-44); the third man puts on torn clothes, lets his hair hang loose, covers his lip, cries out "unclean" and lives alone outside the camp (13:45-46). (Cinematic interpretation: the men, the places, the walking and the gestures are not in the verses; nothing is graphic.)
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
  // a heading that follows the shot: [[t0, heading in degrees, blend seconds], ...] (0 degrees faces the camera of a shot from the south; a heading of a person always turns the shortest way)
  const FH = (...sg) => (tt, p) => { let i = 0; for (let q = 0; q < sg.length; q++) if (tt >= sg[q][0]) i = q; const cur = D(sg[i][1]); if (i === 0) return cur; const pv = D(sg[i - 1][1]), k = smooth(sg[i][0], sg[i][0] + (sg[i][2] ?? .35), tt); let d = cur - pv; d = Math.atan2(Math.sin(d), Math.cos(d)); return pv + d * k; };
  const ST2 = (f, x, z, face, show, ph, ex, y) => { const wins = [[0, 100, [[x, z]]]]; CHK('s2' + ph, wins); actU(f, pth(wins), { show, sp: 8, ph, face, ex, y }); };
  const sitD = f => -.27 * f.sc;                                                              // a seated person is lowered by this part of his height
  const EXPP = [4.16, 11.12];                                                                 // where a person stands before the priest
  // ---- the people of the story: three men, a woman with a rash, and the same third man again in torn clothes with his hair hanging loose
  const SX = PROPT(13601, { pants: '#d8c9a0', top: '#b0883a', skin: '#b08058', hair: '#2a1a10', cloth: '#efe6d0', sash: '#6a4a2a' }, .44);               // the first man (ochre): a swelling on the forearm
  const SY = PROPT(13602, { pants: '#d4c8a8', top: '#5a7a8a', skin: '#a8714a', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#6a4a2a' }, .44);   // the second man (blue-grey): a spot
  const SZ = PROPT(13603, { pants: '#d8ccb0', top: '#9a5a3a', skin: '#9a6a44', hair: '#1e1208', beard: '#2a1a10', cloth: '#d8c9a8', sash: '#6a4a2a' }, .45);   // the third man (rust): the mark spreads
  const SZT = PROPT(13604, { pants: '#a49470', top: '#6a4a32', skin: '#9a6a44', hair: '#1e1208', long: true, beard: '#2a1a10', cloth: null, sash: null }, .45); // the same third man in torn clothes
  const SR = PROPT(13605, { pants: '#e8dcc0', top: '#b8944a', skin: '#c58c60', hair: '#1e1208', long: true, cloth: '#efe6d0', sash: '#8a6a3a' }, .41);        // a woman with a rash
  // ---- the marks: small muted patches on the forearm (3 or 4 to a ring around the arm so they show from every side); nothing is graphic
  const mkMark = (fig, ai, y, items) => { const grp = new THREE.Group(); fig.arms[ai].add(grp); grp.position.set(0, y, 0);
    const ms = items.map(([a, dy, s, col]) => { const m = new THREE.Mesh(G.ico0, lamC(col)); m.position.set(.033 * Math.sin(D(a)), dy, .033 * Math.cos(D(a))); m.scale.set(s, s * 1.1, s); m.userData.s = s; grp.add(m); return m; }); return { grp, ms }; };
  const mkSpots = (fig, items) => { const grp = new THREE.Group(); fig.group.add(grp); items.forEach(([x, y, z, s, col]) => { const m = new THREE.Mesh(G.ico0, lamC(col)); m.position.set(x, y, z); m.scale.set(s, s, s * .8); grp.add(m); }); return grp; };
  const mkX = mkMark(SX, 0, -.3, [[0, 0, .034, '#cf9578'], [75, .012, .026, '#cf9578'], [-75, -.012, .026, '#c98d70'], [180, 0, .03, '#cf9578']]);
  const mkR = mkMark(SR, 0, -.3, Array.from({ length: 10 }, (_, k) => [(k * 67) % 360, ((k % 5) - 2) * .02, .012, '#a8523f']));
  const mkYm = mkMark(SY, 0, -.3, [[20, 0, .036, '#e6cdb6'], [200, .008, .03, '#e6cdb6'], [110, -.01, .024, '#e0c4ac']]);
  const mkZm = mkMark(SZ, 0, -.3, [[0, 0, .04, '#e4c8b0'], [60, .045, .032, '#e4c8b0'], [120, -.04, .03, '#e0c4ac'], [-60, .035, .034, '#e4c8b0'], [180, 0, .04, '#e4c8b0'], [-120, -.045, .03, '#e0c4ac'], [240, .02, .03, '#e4c8b0'], [0, .09, .028, '#e4c8b0'], [180, -.09, .026, '#e4c8b0']]);
  const cYp = new THREE.Color('#e6cdb6'), cYs = new THREE.Color('#a8714a');
  // ---- torn clothes, hair hanging loose, a cloth over the upper lip (13:45) on the third man
  const tornM = qmk(13620, b => { for (let k = 0; k < 11; k++) { const a = k / 11 * 6.283 + .2, r = .2 - .02 * (k % 3), h = .06 + .07 * ((k * 5) % 4) / 3; b.box(k % 2 ? '#8a7650' : '#6a5238', [Math.sin(a) * r, h / 2 + .005, Math.cos(a) * r], [.05, h, .024], [0, a, (k % 3 - 1) * .18], .01); }
    b.box('#e8dcc0', [.05, .6, .145], [.035, .2, .012], [0, 0, .5], .002); b.box('#e8dcc0', [-.06, .38, .13], [.03, .14, .012], [0, 0, -.4], .002); b.box('#4a3622', [.07, .46, .14], [.022, .12, .012], [0, 0, .5], .002); });
  const locksM = qmk(13621, b => { for (const s of [-1, 1]) { b.box('#1e1208', [.088 * s, .93, .0], [.034, .22, .06], [0, 0, .08 * s], .01); b.box('#1e1208', [.07 * s, .9, -.06], [.04, .2, .05], [0, 0, .1 * s], .01); } });
  const lipC = qmk(13622, b => { b.box('#efe6d0', [0, .958, .098], [.115, .05, .03], [.1, 0, 0], .002); b.box('#d8c9a8', [0, .945, .102], [.1, .02, .02], [.1, 0, 0], .001); });
  SZT.group.add(tornM, locksM, lipC); lipC.visible = false;
  // ---- Moses and Aaron stand side by side before the dwelling and listen (13:1); Aaron stays as the priest
  ST2(MO, 3.2, 10.95, FH([0, 80], [1.3, 25, .3], [2.2, -35, .3]), W_(0, 2.95), 9.2,
    tt => q9ex(tt, 9, aR(0.55 * ON(tt, 1.45, 1.7, 1.95, 2.2)), aO(0.5 * ON(tt, 2.2, 2.4, 2.7, 2.95)), lbk(0.12 * ON(tt, 0.2, 0.6, 2.0, 2.4))));
  // the priest (Aaron): hand out to the arm that is shown to him (13:3), raised when he declares (13:3, 13:6, 13:8), toward the shelter when he keeps a man apart (13:4)
  ST2(AAR, 3.75, 11.05, FH([0, -100], [2.2, -60, .4], [2.95, 80, .5], [18.7, 80], [18.85, -75, .5], [20.0, 80, .5], [43.1, 68, .6], [52.6, 75, .6]), W_(0, 100), 11.4,
    tt => q9ex(tt, 11, aF(0.35 * ON(tt, 0.2, 0.5, 1.6, 2.2) + 0.3 * ON(tt, 2.2, 2.6, 4.2, 4.5) + 0.3 * ON(tt, 43.1, 43.5, 62.0, 62.9)),
      aR(0.9 * (ON(tt, 10.9, 11.3, 14.6, 14.9) + ON(tt, 17.0, 17.3, 18.5, 18.7) + ON(tt, 21.95, 22.3, 26.0, 26.3) + ON(tt, 32.4, 32.7, 33.4, 33.6) + ON(tt, 36.2, 36.5, 43.0, 43.1))),
      aR2(0.9 * (ON(tt, 14.8, 15.1, 15.6, 15.8) + ON(tt, 26.3, 26.6, 27.7, 27.95) + ON(tt, 33.5, 33.8, 34.6, 34.8) + ON(tt, 18.75, 19.0, 19.7, 20.0))),
      lean(0.06 * (ON(tt, 11.4, 11.8, 14.0, 14.4) + ON(tt, 22.3, 22.7, 25.8, 26.1) + ON(tt, 36.6, 37.0, 42.8, 43.1))), lbk(0.08 * ON(tt, 12.9, 13.3, 14.4, 14.8))));
  // ---- the first men: a swelling (13:2), a rash and a spot; they stand in the yard and wait to be seen by the priest (2.95-9.2)
  const FHX = FH([2.95, -35], [10.9, -100, .4]);
  { const wins = [[2.95, 9.2, [[5.3, 11.7]]], [9.2, 10.9, [[5.3, 11.7], [4.85, 11.45], EXPP]], [10.9, 17.1, [EXPP]]]; CHK('x', wins);
    actU(SX, pth(wins), { show: W_(2.95, 17.1), sp: 8, ph: 71.0, face: (tt, p) => p.mv ? null : FHX(tt, p),
      ex: tt => q9ex(tt, 71, aR(0.85 * (ON(tt, 2.95, 3.35, 9.0, 9.3) + ON(tt, 10.8, 11.2, 15.7, 16.0))), lean(0.07 * ON(tt, 15.7, 16.0, 16.8, 17.1) + 0.05 * ON(tt, 8.2, 8.6, 9.0, 9.2)), lbk(0.06 * ON(tt, 12.9, 13.2, 14.6, 14.9))) }); }
  { const wins = [[4.5, 8.1, [[3.2, 12.0]]]]; CHK('r', wins);
    actU(SR, pth(wins), { show: W_(4.5, 8.1), sp: 8, ph: 72.0, face: FH([4.5, -30]), ex: tt => q9ex(tt, 72, aR(0.85 * ON(tt, 4.7, 5.1, 7.9, 8.1)), lean(0.06 * ON(tt, 6.4, 6.8, 7.2, 7.4))) }); }
  // the second man (13:4-6): the spot (7.3), kept apart in the shelter for seven days (18.7-21.95), examined again, the mark has faded, he is clean (26.3), washes his clothes at the trough (29.8-32.4)
  const FHY = FH([4.5, -30], [17.0, -100], [19.95, 0, .01], [21.95, -100, .01], [29.8, 0, .01]);
  { const wins = [[4.5, 9.2, [[2.3, 11.8]]], [17.0, 18.7, [EXPP]], [18.7, 19.95, [EXPP, [3.0, 11.6], [1.62, 11.3]]], [19.95, 21.9, [[1.27, 11.15]]], [21.95, 29.8, [EXPP]], [29.8, 32.4, [[6.3, 11.6]]]]; CHK('y', wins);
    actU(SY, pth(wins), { show: t => (t >= 4.5 && t < 9.2) || (t >= 17.0 && t < 32.4), sp: 8, ph: 73.0, face: (tt, p) => p.mv ? null : FHY(tt, p),
      y: tt => sitD(SY) * smooth(19.95, 20.4, tt) * (1 - smooth(21.8, 21.9, tt)),
      ex: tt => q9ex(tt, 73, aR(0.85 * (ON(tt, 4.6, 5.0, 8.9, 9.2) + ON(tt, 17.1, 17.4, 18.5, 18.7) + ON(tt, 22.0, 22.4, 26.0, 26.4) + ON(tt, 28.0, 28.4, 29.4, 29.7))),
        aF(0.5 * ON(tt, 20.2, 20.6, 21.7, 21.9)), lean(0.1 * ON(tt, 20.3, 20.7, 21.6, 21.9) + 0.05 * ON(tt, 8.2, 8.6, 9.0, 9.2) + 0.12 * ON(tt, 28.2, 28.6, 29.5, 29.8)),
        aCar(0.8 * ON(tt, 29.9, 30.1, 32.2, 32.4)), { a0x: -.22 * Math.sin(tt * 6.5) * ON(tt, 30.0, 30.2, 31.5, 31.7), a1x: -.22 * Math.sin(tt * 6.5 + 1.6) * ON(tt, 30.0, 30.2, 31.5, 31.7) }, lean(0.18 * ON(tt, 29.9, 30.2, 31.6, 31.9))) }); }
  // the third man (13:7-8, 13:45-46): the mark has spread, he is declared unclean (32.4-36.2); alone in the yard (43.1); in torn clothes (44.6), his hair hanging loose, a cloth over his lip, he cries out; he walks out of the camp and lives alone in a shelter east of the tents
  const FHZ = FH([32.4, -100], [43.1, -30, .01]);
  { const wins = [[32.4, 36.2, [EXPP]], [43.1, 44.6, [[5.1, 11.6]]]]; CHK('z', wins);
    actU(SZ, pth(wins), { show: t => (t >= 32.4 && t < 36.2) || (t >= 43.1 && t < 44.6), sp: 8, ph: 74.0, face: (tt, p) => p.mv ? null : FHZ(tt, p),
      ex: tt => q9ex(tt, 74, aR(0.85 * ON(tt, 32.45, 32.85, 34.7, 35.0)), lean(0.12 * ON(tt, 34.8, 35.2, 35.8, 36.1) + 0.06 * ON(tt, 43.4, 43.8, 44.3, 44.6))) }); }
  const FHT = FH([44.6, -30], [48.1, -20, .5], [49.3, -55, .4], [52.6, -70, .4], [56.2, -90, .5]);
  { const wins = [[44.6, 52.6, [[5.1, 11.6]]], [52.6, 56.2, [[5.1, 11.6], [6.4, 11.4], [7.2, 10.95], [7.7, 10.55]]], [56.2, 100, [[7.7, 10.55]]]]; CHK('zt', wins);
    actU(SZT, pth(wins), { show: W_(44.6, 100), sp: 8, ph: 75.0, face: (tt, p) => p.mv ? null : FHT(tt, p),
      ex: tt => q9ex(tt, 75, aRU(0.9 * ON(tt, 49.4, 49.8, 52.2, 52.6)), lbk(0.12 * ON(tt, 49.5, 49.9, 52.0, 52.5)), lean(0.05 * ON(tt, 44.8, 45.4, 48.0, 48.3) + 0.08 * ON(tt, 56.6, 57.2, 62.0, 62.9))) }); }
  // ---- the examination of a boil, a burn, a sore on the head and in the beard (13:18-44): four people stand before the priest one after the other
  [[HB[1], 36.2, 39.7, 76.0, 0.9], [WIV[1], 39.7, 40.5, 77.0, 0.9], [HB[2], 40.5, 41.8, 78.0, 0.2], [HB[3], 41.8, 43.1, 79.0, 0.2]].forEach(([f, a, b, ph, ar]) => {
    ST2(f, EXPP[0], EXPP[1], FH([a, -100]), W_(a, b), ph, tt => q9ex(tt, ph, aR(ar * ON(tt, a + .15, a + .5, b - .3, b)), lean(0.06 * ON(tt, a + .6, a + 1.0, b - .3, b)))); });
  const mkP1 = mkMark(HB[1], 0, -.14, [[0, 0, .036, '#c0766a'], [40, .012, .022, '#d49a8a'], [180, 0, .03, '#c0766a'], [-70, -.01, .024, '#c8806f']]);
  const mkP2 = mkMark(WIV[1], 0, -.3, [[0, 0, .04, '#9c6a52'], [40, .02, .03, '#d8b09a'], [-40, -.02, .03, '#c89a82'], [180, 0, .04, '#9c6a52'], [110, -.01, .028, '#d8b09a']]);
  const spP3 = mkSpots(HB[2], [[-.05, 1.055, .085, .02, '#c87a68'], [.045, 1.065, .083, .017, '#d89a88'], [-.01, 1.085, .075, .018, '#c87a68'], [.075, 1.03, .07, .014, '#c8806f'], [-.08, 1.03, .065, .015, '#d89a88']]);
  const spP4 = mkSpots(HB[3], [[-.03, .935, .102, .02, '#e4c8b0'], [.032, .91, .097, .016, '#e4c8b0'], [0, .95, .105, .012, '#d8b8a0']]);
  // ---- the people of the yard who keep their distance from the third man (43.1-52.6)
  [[HB[4], [2.2, 11.5], 80.0], [VQ[1], [3.0, 12.05], 81.0], [WIV[2], [2.55, 11.0], 82.0], [KID[2], [3.45, 12.2], 83.0]].forEach(([f, p, ph]) => {
    ST2(f, p[0], p[1], (tt, q) => Math.atan2(5.1 - q.x, 11.6 - q.z), W_(43.1, 52.6), ph, tt => q9ex(tt, ph, lean(0.05 * ON(tt, 44.0, 44.4, 52.0, 52.6)))); });
  // a friend goes with the first man to the priest (9.2-12.2)
  { const wins = [[9.2, 10.9, [[5.9, 12.1], [5.0, 11.7]]], [10.9, 12.2, [[5.0, 11.7]]]]; CHK('fr', wins);
    actU(VQ[0], pth(wins), { show: W_(9.2, 12.2), sp: 8, ph: 84.0, face: (tt, p) => p.mv ? null : D(-100), ex: tt => q9ex(tt, 84, lean(0.05 * ON(tt, 11.2, 11.6, 12.0, 12.2))) }); }
  const hold103 = t => {
    // the pale spot of the second man fades (13:6): the patches take on the colour of the skin and shrink
    { const f = smooth(24.7, 26.0, t); mkYm.ms.forEach(m => { m.material.color.copy(cYp).lerp(cYs, .88 * f); m.scale.setScalar(m.userData.s * (1 - .45 * f)); m.scale.y *= 1.1; }); }
    // the mark of the third man has spread (13:7)
    mkZm.grp.scale.setScalar(.55 + .45 * smooth(32.45, 33.3, t));
    // the cloth over the lip while he cries out (13:45)
    lipC.visible = SZT.group.visible && t >= 48.1 && t < 52.6;
  };
  const post103 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
    hold103(t);
  };
