  // ================================ the acts (Leviticus 21): Moses speaks to the priests, the sons of Aaron, who stand in a row before the altar; a priest and the family he may mourn with; the head, the beard and the arms of a priest are whole; a priest washes his hands at the laver;
  // a priest carries the loaves to the altar; Aaron, the high priest in his garments, stands at the door of the dwelling and does not leave; Moses tells it to Aaron, his sons and all Israel, who wait behind the rope. (Cinematic interpretation: Scripture gives none of these pictures; no dead person and no grief are shown.)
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
  const aDn = k => k > .001 ? { a0x: -.7 * k, a1x: -.7 * k, a0z: .2 * k, a1z: -.2 * k } : {};         // both hands low and forward (over the laver)
  const sitD = f => -.27 * f.sc;                                                              // a seated person is lowered by this part of her height (the long dress folds on the mat)
  // ---- the places: the home of the priest's family (centre HA, scale KA), the seats on the mat; the court south of the altar where the priests stand; Moses stands south of them and speaks to them
  const HAx = 5.3, HAz = 11.0, KAf = 1.55, LMP = [HAx, HAz + .11 * KAf];
  const SAt = (lx, lz) => [HAx + lx * KAf, HAz + lz * KAf];
  const toL = q => toP([q.x, q.z], LMP);
  let PHC = 100;
  const P = (f, wins, show, ex, o = {}) => { CHK('p' + PHC, wins); actU(f, pth(wins), { show, sp: 8, ph: PHC++, ...o, ex }); };
  const S1 = (f, x, z, face, show, ex, o = {}) => P(f, [[0, 100, [[x, z]]]], show, ex, { face, ...o });
  const HD = deg => () => D(deg);
  const UN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const MP = [2.5, 10.8], AD = [4.0, 9.32];
  // ---- the people of the pictures (nobody is a person of the Bible except Moses, Aaron and his sons): the father and the mother of the priest (the grandfather and the grandmother of the earlier chapters), his brother, his unmarried sister, his son and his daughter
  const GF = PROPT(18201, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);
  const GM = PROPT(18202, { pants: '#e0d4b8', top: '#8a6a7a', skin: '#a8714a', hair: '#cfcac0', long: true, cloth: '#d8c8a8', sash: '#6a4a2a' }, .40);
  const BRO = HB[0], SIS = WIV[1], PSON = KID[1], PDTR = KID[0];
  const SN0 = SN[0], SN1 = SN[1], SN2 = SN[2];
  // ---- (1-4) Moses stands in the court and speaks to the priests (0-7.2): he listens to the LORD (0-2.0), turns to the priests (2.0), tells them (5.0); at the end he tells it to Aaron, his sons and all Israel (53.4-60.4)
  const MOF = FH([0, 180], [2.0, 90, .4]);
  S1(MO, MP[0], MP[1], MOF, UN([0, 7.2], [53.4, 62.9]),
    tt => q9ex(tt, 9, aF(.3 * ON(tt, 0.4, 0.8, 1.6, 2.0)), lbk(.12 * ON(tt, .3, .8, 2.0, 2.4)), aO(.5 * ON(tt, 2.1, 2.4, 3.2, 3.6)), aR(.5 * ON(tt, 5.0, 5.3, 6.0, 6.4)), aO(.4 * ON(tt, 6.4, 6.7, 6.9, 7.1)),
      lbk(.12 * ON(tt, 53.5, 53.9, 55.6, 56.0)), aF(.3 * ON(tt, 53.6, 54.0, 55.5, 55.9)), aO(.45 * ON(tt, 56.1, 56.4, 57.0, 57.4)), aR(.4 * ON(tt, 57.6, 57.9, 58.6, 58.9)), aO(.45 * ON(tt, 59.0, 59.3, 59.9, 60.3))), { y: null });
  // ---- the three sons of Aaron: they come in from the east (0.2-2.0) and stand in a row south of the altar, facing Moses (2.0-); one of them is the priest of the pictures
  const R0 = [3.75, 10.7], R1 = [3.15, 10.75], R2 = [4.35, 10.75], WP = [4.25, 11.5], C0 = [3.75, 10.75], LV1 = [4.45, 9.7], AL2 = [4.38, 10.55];
  const F180 = (tt, p) => p.mv ? null : D(0);
  const SW0 = [[0, 11.0, [R0]], [11.0, 12.9, [R0, [3.95, 11.15], WP]], [12.9, 16.9, [WP]], [16.9, 18.6, [WP, C0]], [18.6, 57.3, [C0]], [57.3, 100, [[3.1, 10.8]]]]; CHK('sw0', SW0);
  const FH0 = (tt, p) => p.mv ? null : tt < 9.6 ? D(0) : tt < 18.6 ? D(90) : tt < 25.0 ? D(0) : toP([p.x, p.z], AD);
  P(SN0, SW0, W_(0, 100), tt => q9ex(tt, 21, aF(.35 * ON(tt, 2.4, 2.9, 7.0, 7.3)), lbk(.08 * ON(tt, 5.2, 5.6, 6.6, 7.0)), aF(.5 * ON(tt, 7.6, 8.0, 10.9, 11.0)), lbk(.1 * ON(tt, 9.0, 9.4, 10.0, 10.4)),
      aF(.4 * ON(tt, 13.0, 13.4, 18.4, 18.6)), lean(.05 * ON(tt, 13.2, 13.6, 14.2, 14.6)), aF(.3 * ON(tt, 18.7, 19.0, 22.5, 22.7)), lbk(.06 * ON(tt, 19.3, 19.7, 20.2, 20.6)), aO(.5 * ON(tt, 22.9, 23.3, 24.6, 24.95)),
      aF(.4 * ON(tt, 25.2, 25.5, 33.5, 33.9)), lean(.12 * ON(tt, 27.4, 27.9, 28.8, 29.2)), lean(.1 * ON(tt, 37.9, 38.3, 38.9, 39.3)), lean(.08 * ON(tt, 46.0, 46.4, 47.0, 47.4)), lean(.1 * ON(tt, 53.7, 54.1, 55.4, 55.8)), lbk(.06 * ON(tt, 58.9, 59.3, 60.0, 60.4))), { face: FH0 });
  const SW1 = [[0, 25.0, [R1]], [25.0, 27.2, [LV1]], [27.2, 57.3, [R1]], [57.3, 100, [[3.55, 10.75]]]]; CHK('sw1', SW1);
  const FH1 = (tt, p) => p.mv ? null : tt >= 25.0 && tt < 27.1 ? D(-90) : tt >= 33.9 ? toP([p.x, p.z], AD) : D(0);
  P(SN1, SW1, W_(0, 100), tt => q9ex(tt, 22, aF(.35 * ON(tt, 2.4, 2.9, 7.0, 7.3)), lbk(.06 * ON(tt, 5.4, 5.8, 6.6, 7.0)), aDn(.85 * ON(tt, 25.5, 25.8, 26.7, 27.0)), lean(.1 * ON(tt, 25.6, 25.9, 26.7, 27.0)),
      aF(.4 * ON(tt, 27.3, 27.6, 33.5, 33.9)), lean(.12 * ON(tt, 27.4, 27.9, 28.8, 29.2)), lean(.1 * ON(tt, 37.9, 38.3, 38.9, 39.3)), lean(.08 * ON(tt, 53.7, 54.1, 55.4, 55.8)), lbk(.06 * ON(tt, 58.9, 59.3, 60.0, 60.4))), { face: FH1 });
  const SW2 = [[0, 29.2, [R2]], [29.2, 31.9, [[6.2, 12.0], [5.2, 12.0], [4.5, 11.4], AL2]], [31.9, 33.9, [AL2]], [33.9, 57.3, [R2]], [57.3, 100, [[4.45, 10.75]]]]; CHK('sw2', SW2);
  const FH2 = (tt, p) => p.mv ? null : tt >= 31.9 && tt < 33.9 ? toP([p.x, p.z], [4.0, 10.15]) : tt >= 33.9 ? toP([p.x, p.z], AD) : D(0);
  P(SN2, SW2, W_(0, 100), tt => q9ex(tt, 23, aF(.35 * ON(tt, 2.4, 2.9, 7.0, 7.3)), lbk(.06 * ON(tt, 5.4, 5.8, 6.6, 7.0)), aF(.4 * ON(tt, 25.2, 25.5, 28.8, 29.1)), lean(.12 * ON(tt, 27.4, 27.9, 28.8, 29.2)),
      aCar(.9 * ON(tt, 29.3, 29.6, 32.0, 32.3)), aCar(.7 * ON(tt, 32.0, 32.1, 32.2, 32.3)), lean(.18 * ON(tt, 32.5, 32.9, 33.5, 33.85)), lean(.1 * ON(tt, 37.9, 38.3, 38.9, 39.3)), lean(.08 * ON(tt, 53.7, 54.1, 55.4, 55.8)), lbk(.06 * ON(tt, 58.9, 59.3, 60.0, 60.4))), { face: FH2 });
  // ---- (7-9) the priest's family at their home (11.0-18.6): the mother, the father, the son, the daughter, the brother and the unmarried sister sit on the mat; the priest stands at its edge
  { const PGF = SAt(-.42, -.08), PGM = SAt(.42, -.08), PBO = SAt(-.23, .14), PFA = [HAx, HAz - .31 * KAf], PMO = SAt(.26, .24), PCH = SAt(.26, .44), sh = W_(11.0, 18.6);
    S1(GM, PGM[0], PGM[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 71, sit(1), lbk(.09 * ON(tt, 13.2, 13.5, 13.7, 13.9)), aF(.3 * ON(tt, 13.2, 13.5, 13.9, 14.2))), { y: t => sitD(GM) });
    S1(GF, PGF[0], PGF[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 72, sit(.9), lbk(.09 * ON(tt, 13.94, 14.2, 14.4, 14.6)), aF(.3 * ON(tt, 13.9, 14.2, 14.6, 14.9))));
    S1(PSON, PBO[0], PBO[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 73, sit(.9), lbk(.1 * ON(tt, 14.48, 14.7, 14.9, 15.1)), lean(.04 * ON(tt, 16.8, 17.2, 17.8, 18.2))));
    S1(PDTR, PCH[0], PCH[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 74, sit(.9), lbk(.1 * ON(tt, 15.06, 15.3, 15.5, 15.7)), lean(.04 * ON(tt, 16.8, 17.2, 17.8, 18.2))), { y: t => 0 });
    S1(BRO, PFA[0], PFA[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 75, sit(.9), lbk(.1 * ON(tt, 15.72, 15.95, 16.2, 16.4)), aF(.3 * ON(tt, 15.7, 16.0, 16.6, 16.9))));
    S1(SIS, PMO[0], PMO[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 76, sit(1), lbk(.1 * ON(tt, 17.16, 17.4, 17.6, 17.9)), aF(.3 * ON(tt, 16.5, 16.9, 17.8, 18.2))), { y: t => sitD(SIS) }); }
  // ---- Aaron, the high priest, in all his garments: he stands at the door of the dwelling from 33.0 and does not leave it (33.9-57.3); at "Aaron, his sons" he stands with them in the court (57.3-)
  const AAW = [[0, 100, [AD]]]; CHK('aaw', AAW);
  const FHA = (tt, p) => D(0);
  actU(AAR, pth(AAW), { show: W_(33.9, 100), sp: 8, ph: 11.4, face: FHA,
    ex: tt => q9ex(tt, 11, lbk(.07 * ON(tt, 36.4, 36.8, 38.6, 39.0)), aF(.3 * ON(tt, 34.0, 34.3, 35.8, 36.1)), lean(.06 * ON(tt, 40.0, 40.4, 40.9, 41.0)), lean(.1 * ON(tt, 44.3, 44.8, 45.9, 46.4)), lbk(.05 * ON(tt, 46.4, 46.8, 47.0, 47.2)), lean(.08 * ON(tt, 47.5, 47.9, 48.4, 48.8)),
      lean(.07 * ON(tt, 53.7, 54.1, 55.4, 55.8)), aF(.3 * ON(tt, 57.4, 57.8, 60.0, 60.4)), lbk(.06 * ON(tt, 58.0, 58.4, 59.0, 59.4))) });
  // ---- all Israel waits behind the low rope on the south edge of the court with its gifts (53.4-62.9); the figures face the altar
  const CR = [[HB[7], 2.55, 12.75], [HB[8], 3.2, 12.95], [HB[9], 3.95, 12.8], [HB[10], 4.6, 12.95], [VQ[0], 5.3, 12.8], [VQ[1], 5.95, 12.95], [WIV[0], 2.9, 13.3], [WIV[2], 4.25, 13.35], [VQ[2], 5.6, 13.35], [KID[2], 3.55, 13.3], [KID[3], 4.95, 13.3], [VQ[3], 2.2, 13.3]];
  CR.forEach(([f, x, z], k) => S1(f, x, z, HD(180), W_(57.3, 62.9), tt => q9ex(tt, 40 + k, aF(.35 * ON(tt, 54.0, 54.5, 58.0, 58.8)), lbk(.08 * ON(tt, 58.9 + .05 * (k % 4), 59.3, 60.0, 60.4)), lean(.06 * ON(tt, 55.6, 56.0, 56.6, 57.0)))));
  // ---- what the priests hold and the little pictures: the basket of loaves (29.2-32.2), the loaves on the altar (32.2-), the water at the laver (25.5-27.0), the gleam on the brow of Aaron (36.2-39.1 and 49.3-53.4)
  const hold111 = t => {
    const bk = SN2.group.visible && t >= 29.2 && t < 32.2;
    if (bk) { const hd = midH(SN2, -.43); basketM.position.set(hd.x, hd.y - .01, hd.z); basketM.rotation.set(0, SN2.group.rotation.y, 0); basketM.scale.setScalar(.55); basketM.visible = true; } else basketM.visible = false;
    loafAlt.visible = t >= 32.2;
    wat111.forEach((d, k) => { const t0 = 25.7 + .12 * k, u = ((t - t0) % .5) / .5, on = SN1.group.visible && t >= t0 && t < 26.9; d.visible = on; if (on) { const hd = midH(SN1, -.43); d.position.set(hd.x + .03 * Math.sin(k * 2.3), hd.y - .02 - .13 * u * u, hd.z + .02 * Math.cos(k * 1.9)); d.scale.setScalar(.008); } });
    const ok = ON(t, 36.2, 36.8, 38.8, 39.1) + ON(t, 49.3, 49.8, 53.0, 53.4), on = AAR.group.visible && ok > .01;
    const sc = AAR.group.scale.x, ry = AAR.group.rotation.y, c = Math.cos(ry), sn = Math.sin(ry), q = AAR.group.position;
    const hw = (lx, ly, lz) => V3(q.x + sc * (lx * c + lz * sn), q.y + sc * ly, q.z + sc * (-lx * sn + lz * c));
    oilGl.visible = on; if (on) { const p = hw(0, .985, .14); oilGl.position.copy(p); oilGl.material.opacity = (.3 + .06 * Math.sin(t * 7)) * Math.min(1, ok); oilGl.scale.set(.1, .1, 1); }
    oilM.forEach((m, k) => { const u = ((t * .35 + k / 12) % 1 + 1) % 1, v = on && u < .95; m.visible = v; if (v) { const p = hw(.16 * Math.sin(k * 2.7), 1.0 - .55 * u, .12 + .08 * Math.cos(k * 1.9)); m.position.copy(p); m.scale.setScalar(.006 + .004 * Math.sin(k)); m.material.opacity = .85 * Math.sin(Math.PI * u) * Math.min(1, ok); } });
  };
  const post111 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [1, 2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });   // (the garments of Aaron and his sons, put on in Leviticus 8)
    hold111(t);
  };
