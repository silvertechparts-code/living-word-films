  // ================================ the acts (Leviticus 16): Aaron in plain white linen enters once a year; the bull, the two goats, the lots, the censer inside the veil, the blood before the cover, the live goat with the confession and the man who leads it away into the wilderness; the people in the court of the dwelling;
  // the lasting law of the tenth day (humble yourselves) and the cleansing before the LORD (16:30). (Cinematic interpretation: Scripture gives none of the pictures; the censer, the lots, the red cord and the crowd are a picture.)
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
  // a heading that follows the shot: [[t0, heading in degrees, blend seconds], ...] (0 degrees faces the camera of a shot from the south, 90 faces east, -90 faces west; a heading of a person always turns the shortest way)
  const FH = (...sg) => (tt, p) => { let i = 0; for (let q = 0; q < sg.length; q++) if (tt >= sg[q][0]) i = q; const cur = D(sg[i][1]); if (i === 0) return cur; const pv = D(sg[i - 1][1]), k = smooth(sg[i][0], sg[i][0] + (sg[i][2] ?? .35), tt); let d = cur - pv; d = Math.atan2(Math.sin(d), Math.cos(d)); return pv + d * k; };
  const ST2 = (f, x, z, face, show, ph, ex, y) => { const wins = [[0, 100, [[x, z]]]]; CHK('s2' + ph, wins); actU(f, pth(wins), { show, sp: 8, ph, face, ex, y }); };
  const sit = k => k > .001 ? { s: -.36 * k, lx: .05 * k } : {};                              // sits down (the figure shortens toward its feet)
  const aL = k => k > .001 ? { a1x: -1.25 * k, a1z: -.3 * k } : {};                           // the left hand forward
  const carry = (f, i, m, on, dx = 0, dy = 0, dz = 0, ry = 0, sc = 1) => { if (on && f.group.visible) { const hd = handW(f, i); m.position.set(hd.x + dx, hd.y + dy, hd.z + dz); m.rotation.set(0, f.group.rotation.y - Math.PI / 2 + ry, 0); m.scale.setScalar(sc); m.visible = true; } else m.visible = false; };
  const EN = [4.55, 9.85], A1 = [5.0, 10.45], AI = [4.5, 10.6], AB = [3.55, 11.3], AL = [4.35, 11.25], AP = [3.75, 11.05], AG = [4.5, 11.5];   // the places of Aaron (see data106.py)
  // ---- Aaron in plain white linen (the garments of the priests are not worn on the day of atonement, 16:4): he comes to the entrance (3.3-4.6), is told not to enter (4.7-9.4), bathes at the laver (10.9-12.3), goes to the bull (12.4-14.3) and puts a hand on it (15.4-16.7),
  // casts the lots over the two goats (17.7-20.6), puts a hand on each (20.7-23.5), takes the censer (24.3-26.0) and goes in (26.0); he comes out (30.2), offers the goat of the LORD (30.7-32.1), sprinkles the blood before the dwelling (33.8-34.6) and lays both hands on the live goat (36.2-41.6)
  const AAW = [[3.3, 4.6, [[5.7, 11.2], A1]], [4.6, 9.8, [A1]], [9.8, 10.9, [A1, EN]], [10.9, 12.4, [EN]], [12.4, 14.3, [EN, [4.9, 10.4], [4.55, 11.1], AB]], [14.3, 16.6, [AB]], [16.6, 17.7, [AB, AL]], [17.7, 23.5, [AL]], [23.5, 24.3, [AL, AI]], [24.3, 25.3, [AI]], [25.3, 25.99, [AI, EN]], [25.99, 30.2, [AP]],
    [30.2, 31.9, [AP]], [31.9, 33.3, [AP, [4.55, 10.7], EN]], [33.3, 34.6, [EN]], [34.6, 35.9, [EN, [4.9, 10.5], [4.75, 11.15], AG]], [35.9, 41.7, [AG]], [41.7, 42.5, [AG, [4.1, 11.35]]], [42.5, 100, [[4.1, 11.35]]]]; CHK('aw', AAW);
  const FHA = FH([0, 212], [10.9, -90, .3], [17.7, 0, .3], [21.95, 55, .4], [24.3, -132, .3], [30.2, 164, .01], [33.3, -147, .3], [35.9, 80, .3], [41.7, -80, .4], [46.0, 180, .6]);
  const flk = (tt, a, b) => ON(tt, a, a + .1, b - .1, b);
  actU(AAR, pth(AAW), { show: t => t >= 3.3 && (t < 25.99 || t >= 30.2), sp: 8, ph: 11.4, face: (tt, p) => p.mv ? null : FHA(tt, p),
    ex: tt => q9ex(tt, 11, aR(0.7 * ON(tt, 4.7, 5.0, 5.9, 6.3)), lean(0.22 * ON(tt, 7.9, 8.4, 9.0, 9.6)),
      aCar(0.8 * ON(tt, 11.15, 11.3, 12.0, 12.2)), lean(0.2 * ON(tt, 11.2, 11.35, 12.0, 12.2)), { a0x: -.22 * Math.sin(tt * 6.5) * ON(tt, 11.3, 11.4, 12.0, 12.1), a1x: -.22 * Math.sin(tt * 6.5 + 1.6) * ON(tt, 11.3, 11.4, 12.0, 12.1) },
      aR(0.9 * ON(tt, 15.4, 15.7, 16.4, 16.7)), lean(0.08 * ON(tt, 15.6, 15.9, 16.3, 16.6)),
      aL(0.9 * ON(tt, 18.6, 18.8, 19.5, 19.7)), aBl(0.8 * ON(tt, 19.7, 19.95, 20.5, 20.7)), aR(0.9 * ON(tt, 20.8, 21.05, 21.75, 22.0)), aR(0.9 * ON(tt, 22.1, 22.35, 23.2, 23.5)),
      aR(0.8 * ON(tt, 24.3, 24.6, 25.95, 26.0)), aL(0.9 * ON(tt, 24.9, 25.1, 25.4, 25.6)),
      aUpB(0.9 * ON(tt, 30.7, 31.0, 31.8, 32.1)), lbk(0.1 * ON(tt, 30.7, 31.0, 31.8, 32.1)),
      aL(0.8 * ON(tt, 32.0, 32.2, 34.5, 34.7)), { a0x: (-1.1 - .3 * Math.sin(tt * 14)) * ON(tt, 33.8, 33.9, 34.5, 34.6), a0z: .3 * ON(tt, 33.8, 33.9, 34.5, 34.6) },
      aCar(0.95 * ON(tt, 36.3, 36.6, 41.4, 41.8)), lean(0.12 * ON(tt, 38.2, 38.6, 41.2, 41.6)), lbk(0.1 * ON(tt, 44.6, 45.0, 47.4, 48.0))) });
  // ---- a small Aaron inside the dwelling (the dwelling is as high as Aaron stands; the same face, the same linen): he carries the censer to the veil (26.05-27.4), goes in, sprinkles the blood before the cover (27.65-28.5) and bows (28.9-30.1)
  const AARm = PROPT(5837, { pants: '#efe6d0', top: '#f4ecd8', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#f0e8d4', sash: '#e0d8c0' }, .2);
  const AMW = [[26.05, 26.7, [[4.0, 9.5], [3.85, 8.75]]], [26.7, 27.2, [[3.85, 8.75], [3.78, 8.4], [3.74, 8.15]]], [27.2, 31, [[3.74, 8.15]]]]; CHK('am', AMW);
  const FHAM = FH([26.05, 180], [27.2, 129, .4]);
  actU(AARm, pth(AMW), { show: W_(26.05, 30.15), sp: 8, ph: 12.4, face: (tt, p) => p.mv ? null : FHAM(tt, p),
    ex: tt => q9ex(tt, 12, aCar(0.8 * ON(tt, 26.05, 26.2, 27.1, 27.4)), aL(0.8 * ON(tt, 27.35, 27.5, 28.9, 29.1)), { a0x: (-1.4 - .3 * Math.sin(tt * 13)) * ON(tt, 27.65, 27.75, 28.4, 28.5), a0z: .3 * ON(tt, 27.65, 27.75, 28.4, 28.5) }, lean(0.12 * ON(tt, 28.9, 29.3, 30.0, 30.2))) });
  // ---- the man who leads the goats (blue-grey tunic): he brings them to the court (16.0-17.9), waits (17.9-41.2), takes the rope (41.2-41.9), leads the goat away (41.9-44.0), watches it go (44.0-46.8) and returns (46.8-48.7)
  const MAN = PROPT(16101, { pants: '#d4c8a8', top: '#5a7a8a', skin: '#a8714a', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#6a4a2a' }, .45);
  const MNW = [[16.0, 17.9, [[7.4, 12.5], [5.7, 12.0]]], [17.9, 41.2, [[5.7, 12.0]]], [41.2, 41.9, [[5.7, 12.0], [5.2, 12.3]]], [41.9, 43.1, [[5.2, 12.3], [3.2, 12.45]]], [43.1, 44.0, [[3.2, 12.45], [2.0, 12.45]]], [44.0, 46.8, [[2.0, 12.45]]], [46.8, 48.7, [[2.0, 12.45], [5.0, 12.3]]], [48.7, 100, [[5.0, 12.3]]]]; CHK('mn', MNW);
  const FHM = FH([16.0, -100], [17.9, -131, .5], [44.0, -90, .4], [46.8, 90, .4], [48.7, -100, .5]);
  actU(MAN, pth(MNW), { show: W_(16.0, 100), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : FHM(tt, p),
    ex: tt => q9ex(tt, 31, aR(0.8 * ON(tt, 41.2, 41.5, 43.9, 44.2)), lbk(0.14 * ON(tt, 44.1, 44.4, 46.5, 46.9))) });
  // ---- the people of the court: five on the east side, five on the west side; they face the altar; they bow and kneel on the tenth day (52.6-55.4) and lift their heads when they are cleansed (55.4)
  const CRD = [[VQ[0], 6.7, 11.5], [VQ[1], 7.15, 11.15], [HB[7], 6.85, 12.0], [WIV[0], 7.35, 11.75], [KID[0], 6.55, 11.95], [VQ[2], 2.5, 10.85], [VQ[3], 2.0, 11.2], [HB[9], 2.6, 11.4], [WIV[1], 1.55, 10.95], [HB[10], 2.05, 10.6]];
  CRD.forEach(([f, x, z], k) => ST2(f, x, z, (tt, q) => Math.atan2(4.0 - q.x, 10.9 - q.z), W_(16.0, 100), 50.0 + k,
    tt => q9ex(tt, 50 + k, aF(0.5 * ON(tt, 31.6, 32.0, 33.0, 33.4)), lean(0.1 * ON(tt, 39.5, 40.0, 41.4, 41.7)), sit(0.9 * ON(tt, 52.7, 53.3, 54.8, 55.4)), lean(0.35 * ON(tt, 52.6, 53.2, 54.8, 55.4)), lbk(0.8 * ON(tt, 55.4, 56.0, 100, 101)))));
  // ---- the animals: the bull (12.8-17.0), the goat for the LORD (16.0-31.7, offered at 31.3-31.7), the goat for Azazel with a darker coat and the red cord (16.0-48.9; it leaves with the man at 41.9 and goes far away over the plain, 44.5-48.6)
  const bullO = addAn(mkAn('ox', 16203), [[0, 3.0, 11.6, 'L'], [100, 3.0, 11.6, 'L']], { sc: .5, hd: Math.PI / 2, show: W_(12.8, 17.0) });
  const goatL = addAn(mkGoat(16201), [[0, 6.6, 12.3, 'L'], [16.0, 6.6, 12.3, 'L'], [17.9, 4.3, 11.75, 'L'], [24.0, 4.3, 11.75, 'L'], [24.9, 3.3, 11.5, 'L'], [100, 3.3, 11.5, 'L']], { sc: .55, show: W_(16.0, 31.8), fo: [31.3, 31.7] });
  const goatA = addAn(mkGoatB(16202), [[0, 7.1, 12.4, 'L'], [16.0, 7.1, 12.4, 'L'], [17.9, 5.0, 11.7, 'L'], [41.9, 5.0, 11.7, 'L'], [43.1, 3.5, 12.2, 'L'], [44.5, 1.2, 12.1, 'L'], [46.0, -1.9, 10.9, 'L'], [47.7, -4.4, 9.0, 'L'], [48.7, -6.4, 7.7, 'L'], [100, -6.4, 7.7, 'L']], { sc: .55, show: W_(16.0, 48.9), fo: [47.4, 48.6], wf: 1.4 });
  goatA.s.group.add(cordG);
  const hold106 = t => {
    // the censer: carried by Aaron (24.4-26.0), then by the small Aaron (26.05-27.4), then set down before the ark (27.4-30.2); the coals glow, the smoke rises after the incense is put on (25.1)
    const cA = AAR.group.visible && t >= 24.4 && t < 26.0, cM = AARm.group.visible && t >= 26.05 && t < 27.4, cF = t >= 27.4 && t < 30.2; let csc = .9;
    if (cA) { const hd = handW(AAR, 0, -.43); cens.position.set(hd.x, hd.y - .005, hd.z); cens.rotation.set(0, AAR.group.rotation.y, 0); csc = .9; }
    else if (cM) { const hd = handW(AARm, 0, -.43); cens.position.set(hd.x, hd.y - .002, hd.z); cens.rotation.set(0, AARm.group.rotation.y, 0); csc = .36; }
    else if (cF) { cens.position.set(4.2, qB + .012, 8.2); cens.rotation.set(0, 0, 0); csc = .36; }
    cens.visible = cA || cM || cF; cens.scale.setScalar(csc);
    const lit = smooth(24.45, 25.4, t);
    cCoal.forEach((c, k) => { c.material.color.setRGB(1, .45 + .2 * Math.sin(t * 9 + k * 2) + .2 * lit, .12 + .1 * lit); });
    censGl.visible = cens.visible; if (cens.visible) { censGl.position.set(cens.position.x, cens.position.y + .05 * csc, cens.position.z); censGl.scale.set(.28 * csc / .9, .28 * csc / .9, 1); censGl.material.opacity = (.25 + .4 * lit) * (.92 + .08 * Math.sin(t * 13)); }
    SMK16.forEach((m, k) => { const on = cens.visible && t >= 25.1; m.visible = on; if (on) { const u = ((t * .38 + k / 16) % 1 + 1) % 1, rs = csc / .9;
      m.position.set(cens.position.x + .05 * rs * Math.sin(k * 1.9 + t * .8) * u, cens.position.y + .03 * rs + .3 * rs * u, cens.position.z + .03 * rs * Math.cos(k * 2.3 + t * .7) * u); m.scale.setScalar((.018 + .05 * u) * rs * 1.4); m.material.opacity = .5 * Math.sin(Math.PI * u) * smooth(25.1, 25.9, t); } });
    // the bag with the two lots (18.65-19.65), the white lot and the dark lot in the hands (19.75-20.6), the white lot over the goat for the LORD (20.7-21.85), the dark lot over the goat for Azazel (22.0-23.4)
    carry(AAR, 1, lotBag, t >= 18.65 && t < 19.65, 0, .02, 0, 0, .9);
    carry(AAR, 0, lotA, t >= 19.75 && t < 21.85, 0, .02, 0, 0, 1.6);
    { const on0 = t >= 19.75 && t < 20.6, on1 = t >= 22.0 && t < 23.4; carry(AAR, on1 ? 0 : 1, lotB, on0 || on1, 0, .02, 0, 0, 1.6); }
    cordG.visible = t >= 22.6;
    // the bowl with the blood: the small Aaron (27.35-29.0), then Aaron (32.0-34.7); the drops fly to the front of the cover (27.65-28.5) and toward the front of the dwelling (33.8-34.6)
    carry(AARm, 1, qBw3[0], t >= 27.35 && t < 29.0, 0, .005, 0, 0, .5);
    if (AAR.group.visible && t >= 32.0 && t < 34.7) carry(AAR, 1, qBw3[0], true, 0, .01, 0, 0, .9);
    const dr = (k0, n, f, t0, dt, tg, sc, arc) => { for (let i = 0; i < n; i++) { const m = qDrp[k0 + i], u = (t - (t0 + i * dt)) / .42, on = f.group.visible && u > 0 && u < 1; m.visible = on; if (on) { const hd = handW(f, 0, -.43); m.position.set(hd.x + (tg[0] + .05 * (i - 3) * sc - hd.x) * u, hd.y + (tg[1] - hd.y) * u + arc * 4 * u * (1 - u), hd.z + (tg[2] - hd.z) * u); m.scale.setScalar(sc); } } };
    dr(0, 7, AARm, 27.65, .11, [4.0, qB + .13, 8.06], .5, .03);
    dr(7, 7, AAR, 33.8, .11, [4.05, hC(4.05, 9.2) + .22, 9.15], 1.0, .1);
    // the water at the laver (11.3-12.1)
    wat16.forEach((d, k) => { const t0 = 11.3 + .1 * k, u = ((t - t0) % .5) / .5, on = AAR.group.visible && t >= t0 && t < 12.1; d.visible = on; if (on) { const q = AAR.group.position; d.position.set(q.x - .15 + .05 * Math.sin(k * 2.3), q.y + .25 - .22 * u * u, q.z + .04 * Math.cos(k * 1.9)); d.scale.setScalar(.011); } });
    // the rope of the man (41.7-44.3)
    ropeTo(qRope[0], handW(MAN, 0), anPos(goatA, t, .17, .27), MAN.group.visible && goatA.s.group.visible && t >= 41.7 && t < 44.3);
  };
  const post106 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = false; });   // (plain white linen, 16:4)
    if (t >= 32.8 && t < 35.4) MAN.group.visible = false;   // (the man who will lead the goat waits outside this shot's frame)
    hold106(t);
    if (t >= 26.0 && t < 30.3) { qIn.visible = false; qSmk.forEach(o => { o.m.visible = false; }); qInGl.visible = false; }   // (the little golden altar of incense is left out while the camera looks behind the veil)
    { const dm = 1 - .84 * ON(t, 25.9, 26.1, 30.1, 30.4);   // inside the veil the glows (lampstand, incense altar, the glory) are dimmed so the little interior reads
      if (dm < .999) { [...qGl, qDwGl, qInGl, qLmGl, qAlGl, ...qFlm.map(o => o.gl)].forEach(sp => { sp.material.opacity *= dm; }); qSh.material.opacity *= dm; fireL.intensity *= (1 - .55 * ON(t, 25.9, 26.1, 30.1, 30.4)); censGl.material.opacity *= (1 - .55 * ON(t, 25.9, 26.1, 30.1, 30.4)); } }
  };
