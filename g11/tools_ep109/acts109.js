  // ================================ the acts (Leviticus 19): Moses hears the LORD at the dwelling and speaks to the people who gather in the yard; the son bows to his parents; the family rests on the sabbath; a man walks past an idol toward the dwelling;
  // the reapers stop at the strip at the edge of the field and the poor and the foreign family glean; the wages are paid at evening; the old man and the blind man on the road; the judge at the gate; the neighbours at the wall; the young rise before the aged; the foreigner is welcomed. (Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs is shown.)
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
  const sitD = f => -.27 * f.sc;                                                              // a seated person is lowered by this part of her height (the long dress folds on the mat)
  const aLift0 = k => k > .001 ? { a0x: -1.65 * k, a1x: -1.65 * k } : {};
  // ---- the places: the home of the family (centre HA, scale KA), the lamp on its mat, the seats around it; the yard, the field, the road and the gate
  const HAx = 5.3, HAz = 11.0, KAf = 1.55, LMP = [HAx, HAz + .11 * KAf];
  const SAt = (lx, lz) => [HAx + lx * KAf, HAz + lz * KAf];
  const toL = q => toP([q.x, q.z], LMP);
  let PHC = 100;
  const P = (f, wins, show, ex, o = {}) => { CHK('p' + PHC, wins); actU(f, pth(wins), { show, sp: 8, ph: PHC++, ...o, ex }); };
  const S1 = (f, x, z, face, show, ex, o = {}) => P(f, [[0, 100, [[x, z]]]], show, ex, { face, ...o });
  const HD = deg => () => D(deg);
  const UN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  // ---- the people of the new pictures (nobody is a person of the Bible): the old man who is deaf, the old man who is blind, the elder of the camp, the judge at the gate, the poor man, the great man, the employer, the foreign family, the widow
  const OLDD = PROPT(19411, { pants: '#d4c8a8', top: '#7a6a54', skin: '#b08058', hair: '#bdb8ae', beard: '#c8c4ba', cloth: '#c8b898', sash: '#5a3a22' }, .42);
  const BLN = PROPT(19412, { pants: '#d8ccb0', top: '#6a7a8a', skin: '#9a6a44', hair: '#e0dcd2', beard: '#e4e0d8', cloth: '#efe6d0', sash: '#8a6a3a' }, .42);
  const OLDM = PROPT(19414, { pants: '#e0d4b8', top: '#a8884a', skin: '#a8714a', hair: '#e8e4dc', beard: '#ece8e0', cloth: '#f0e8d4', sash: '#6a4a2a' }, .44);
  const JDG = PROPT(19416, { pants: '#e0d4b8', top: '#5a3a6a', skin: '#a8714a', hair: '#8a867c', beard: '#9a968c', cloth: '#efe6d0', sash: '#d8b048' }, .46);
  const POOR = PROPT(19417, { pants: '#b8a888', top: '#8a7a64', skin: '#b08058', hair: '#2a1a10', beard: '#3a2a1c', cloth: null, sash: '#7a6448' }, .41);
  const GRT = PROPT(19418, { pants: '#efe6d0', top: '#8a2a3a', skin: '#c58c60', hair: '#1e1208', beard: '#2a1a10', cloth: '#e8d8b0', sash: '#d8b048' }, .46);
  const EMP = PROPT(19420, { pants: '#e0d4b8', top: '#6a4a2a', skin: '#b98a62', hair: '#3a2a1c', beard: '#4a3a2a', cloth: '#e4d8bc', sash: '#8a6a3a' }, .44);
  const FW = PROPT(19421, { pants: '#e8dcc0', top: '#2a3a6a', skin: '#7a4a2e', hair: '#1e1208', long: true, cloth: '#d8a830', sash: '#d8a830' }, .40);
  const FM = PROPT(19422, { pants: '#e0d4b8', top: '#2a3a6a', skin: '#7a4a2e', hair: '#1e1208', beard: '#2a1a10', cloth: '#e8d8b0', sash: '#d8a830' }, .43);
  const FC = PROPT(19423, { pants: '#e8dcc0', top: '#d8a830', skin: '#7a4a2e', hair: '#1e1208' }, .26);
  const WID = PROPT(19424, { pants: '#d8ccb0', top: '#4a4a5a', skin: '#a8714a', hair: '#8a867c', long: true, cloth: '#b8b0a0', sash: '#5a4a38' }, .40);
  const GF = PROPT(18201, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);   // the grandfather and the grandmother of Episode 108 (the same family)
  const GM = PROPT(18202, { pants: '#e0d4b8', top: '#8a6a7a', skin: '#a8714a', hair: '#cfcac0', long: true, cloth: '#d8c8a8', sash: '#6a4a2a' }, .40);
  const RP = [VQ[0], VQ[1], VQ[2], VQ[3]];                                                   // the reapers
  const YNG = VQ[7], SON = HB[0];
  // ---- (1-4) Moses stands before the dwelling and listens to the LORD (0-3.5), then he speaks to the people who gather in the yard (3.6-8.3)
  S1(MO, 3.25, 9.85, FH([0, 180], [1.5, 150, .5], [2.3, 175, .4], [3.55, 25, .5]), W_(0, 8.3),
    tt => q9ex(tt, 9, aF(.3 * ON(tt, 0.4, 0.8, 1.6, 2.0)), lbk(.12 * ON(tt, .3, .8, 3.0, 3.5)), aO(.55 * ON(tt, 3.7, 4.0, 5.0, 5.5)), aO(.5 * ON(tt, 6.0, 6.4, 7.4, 7.9))), { y: null });
  // the people gather (0.1-3.4): they walk in from the west along the road and stand in the yard facing Moses
  const CRDS = [[HB[7], 2.75, 11.0], [HB[8], 3.4, 11.7], [HB[9], 2.45, 11.85], [HB[10], 4.0, 11.15], [VQ[0], 3.15, 12.2], [VQ[1], 3.9, 12.1], [VQ[2], 2.7, 10.55], [VQ[3], 3.55, 10.75], [VQ[4], 4.55, 12.5], [VQ[5], 2.15, 12.4], [WIV[0], 3.0, 12.6], [WIV[2], 3.8, 12.75], [KID[2], 3.3, 11.2], [KID[3], 3.7, 11.4]];
  CRDS.forEach(([f, x, z], k) => { const sx = x - 2.4 - .25 * (k % 3), sz = 12.95 + .12 * (k % 2), wx = x - .5, wz = Math.max(z + .4, 12.5), t0 = .05 + .04 * (k % 5), t1 = 3.3 + .05 * (k % 4);
    P(f, [[0, t0, [[sx, sz]]], [t0, t1, [[sx, sz], [wx, wz], [x, z]]], [t1, 100, [[x, z]]]], W_(0, 8.3), tt => q9ex(tt, 50 + k, aF(.35 * ON(tt, 4.0, 4.5, 7.8, 8.3)), lean(.05 * ON(tt, 5.2, 5.7, 6.7, 7.1))), { face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.3, 9.9]) }); });
  // ---- (5) revere your mother and father: the son bows before his seated father and mother under the awning of the home
  { const PGF = SAt(-.12, .3), PGM = SAt(.34, .3), PSN = SAt(-.58, .3);
    S1(GF, PGF[0], PGF[1], HD(-90), W_(8.25, 9.9), tt => q9ex(tt, 71, sit(.9), aF(.3 * ON(tt, 8.4, 8.8, 9.7, 9.9)), lean(.04 * ON(tt, 9.1, 9.4, 9.6, 9.8))));
    S1(GM, PGM[0], PGM[1], HD(-90), W_(8.25, 9.9), tt => q9ex(tt, 72, sit(1), aF(.3 * ON(tt, 8.4, 8.8, 9.7, 9.9))), { y: t => sitD(GM) });
    S1(SON, PSN[0], PSN[1], HD(90), W_(8.25, 9.9), tt => q9ex(tt, 70, aF(.5 * ON(tt, 8.5, 8.9, 9.7, 9.9)), lean(.42 * ON(tt, 8.7, 9.2, 9.5, 9.8)))); }
  // ---- (6) keep my sabbaths: the whole family rests around the lamp (the sickle hangs on the pole of the home)
  { const PGF = SAt(-.42, -.08), PGM = SAt(.42, -.08), PBO = SAt(-.23, .14), PGI = SAt(-.27, .34), PMO = SAt(.26, .24), PFA = [HAx, HAz - .31 * KAf], sh = W_(9.9, 11.4);
    S1(GF, PGF[0], PGF[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 73, sit(.9), aF(.3 * ON(tt, 10.0, 10.4, 11.0, 11.4))));
    S1(GM, PGM[0], PGM[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 74, sit(1), aF(.3 * ON(tt, 10.0, 10.4, 11.0, 11.4)), lean(.05 * ON(tt, 10.6, 10.9, 11.1, 11.3))), { y: t => sitD(GM) });
    S1(SON, PFA[0], PFA[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 75, sit(.9), aF(.3 * ON(tt, 10.0, 10.4, 11.0, 11.4))));
    S1(KID[1], PBO[0], PBO[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 76, sit(.9), aF(.3 * ON(tt, 10.0, 10.4, 11.0, 11.4)), lean(.05 * ON(tt, 10.5, 10.8, 11.0, 11.2))));
    S1(KID[0], PGI[0], PGI[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 77, sit(.9), aF(.3 * ON(tt, 10.0, 10.4, 11.0, 11.4)), lbk(.08 * ON(tt, 10.3, 10.7, 10.9, 11.1))));
    S1(WIV[1], PMO[0], PMO[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 78, sit(1), aCar(1), lean(.06 * ON(tt, 10.8, 11.1, 11.2, 11.4))), { y: t => sitD(WIV[1]) }); }
  // ---- (7) do not turn to idols: a man walks past the wooden idol on its stones and goes on toward the dwelling, which glows
  P(VQ[6], [[0, 11.4, [[8.7, 10.9]]], [11.4, 13.2, [[8.7, 10.9], [8.0, 10.55], [7.3, 10.35], [6.7, 10.2], [6.15, 9.95]]], [13.2, 100, [[6.15, 9.95]]]], W_(11.4, 13.2), tt => q9ex(tt, 79, aF(.35 * ON(tt, 11.5, 11.9, 12.9, 13.2))));
  // ---- (8) when you harvest: the four reapers cut the standing barley, one after the other, and move west (13.2-15.2)
  RP.forEach((f, k) => { const z = 6.4 + .6 * k, x0 = -6.05 - .06 * k, x1 = -6.45 - .06 * k;
    P(f, [[0, 13.2, [[x0, z]]], [13.2, 15.2, [[x0, z], [x1, z]], true], [15.2, 100, [[x1, z]]]], W_(13.2, 15.2), tt => q9ex(tt, 80 + k, aR((.55 + .25 * Math.sin(tt * 5.5 + k * 1.7)) * ON(tt, 13.2, 13.5, 14.9, 15.2)), lean((.33 + .08 * Math.sin(tt * 4.1 + k)) * ON(tt, 13.2, 13.6, 14.9, 15.2))), { face: HD(-90) }); });
  // ---- (9) do not reap to the edge of your field: the reapers stop at the strip that is left standing
  RP.forEach((f, k) => { const x = -5.95 + .62 * k, z = 8.32 - .03 * k;
    S1(f, x, z, k === 1 ? FH([0, 0], [16.4, 22, .5]) : HD(0), W_(15.2, 17.7), tt => q9ex(tt, 84 + k, aR(.35 * ON(tt, 15.3, 15.5, 15.7, 15.9)), lean(.3 * ON(tt, 15.2, 15.4, 15.6, 15.9)), k === 1 ? aOne(.5 * ON(tt, 16.4, 16.8, 17.3, 17.7)) : aF(.2 * ON(tt, 16.0, 16.4, 17.3, 17.7)))); });
  // ---- (10) leave the gleanings for the poor: the widow gleans in the standing strip (17.7-21.4; again at the end)
  P(WID, [[0, 17.7, [[-3.7, 9.9]]], [17.7, 18.7, [[-3.7, 9.9], [-5.3, 10.0]]], [18.7, 100, [[-5.3, 10.0]]]], UN([17.7, 21.4], [60.7, 62.9]), tt => q9ex(tt, 90, lean(.62 * ON(tt, 18.5, 18.9, 20.7, 21.1)), aCar(.5 * ON(tt, 18.5, 18.9, 21.0, 21.4))), { face: (tt, p) => p.mv ? null : D(170) });
  // ---- (11) and the foreigner: the foreign mother and her child glean beside her (19.8-21.4; again at the end)
  P(FW, [[0, 19.8, [[-4.3, 10.0]]], [19.8, 100, [[-4.3, 10.0]]]], UN([19.8, 21.4], [60.7, 62.9]), tt => q9ex(tt, 91, lean(.6 * ON(tt, 19.8, 20.2, 20.9, 21.3)), aCar(.45 * ON(tt, 19.8, 20.2, 21.0, 21.4))), { face: HD(190) });
  P(FC, [[0, 19.8, [[-3.85, 10.05]]], [19.8, 100, [[-3.85, 10.05]]]], UN([19.8, 21.4], [60.7, 62.9]), tt => q9ex(tt, 92, lean(.5 * ON(tt, 19.9, 20.3, 20.8, 21.3)), aCar(.4 * ON(tt, 19.9, 20.3, 21.0, 21.4))), { face: HD(165) });
  // ---- (12) do not steal: a man walks past the basket that stands alone at the edge of the field
  P(VQ[6], [[0, 21.4, [[-6.3, 10.75]]], [21.4, 22.7, [[-6.3, 10.75], [-4.5, 10.75]]], [22.7, 100, [[-4.5, 10.75]]]], W_(21.4, 22.7), tt => q9ex(tt, 93, aF(.35 * ON(tt, 21.5, 21.9, 22.4, 22.7))), { face: (tt, p) => p.mv ? null : D(90) });
  // ---- (13) or deceive: two men stand either side of the boundary stone with open hands
  S1(VQ[4], -3.6, 7.4, HD(90), W_(22.7, 24.35), tt => q9ex(tt, 94, aO(.55 * ON(tt, 22.9, 23.3, 24.0, 24.3)), lean(.04 * ON(tt, 23.4, 23.8, 24.1, 24.3))));
  S1(VQ[5], -2.5, 7.4, HD(-90), W_(22.7, 24.35), tt => q9ex(tt, 95, aO(.55 * ON(tt, 23.0, 23.4, 24.0, 24.3)), lean(.04 * ON(tt, 23.2, 23.6, 24.1, 24.3))));
  // ---- (14-15) do not withhold a worker's wages overnight: the worker comes to the home of the employer in the evening and is paid at once
  P(HB[8], [[0, 24.35, [[-1.5, 12.7]]], [24.35, 25.6, [[-1.5, 12.7], [-.05, 12.35]]], [25.6, 100, [[-.05, 12.35]]]], W_(24.35, 28.1), tt => q9ex(tt, 96, aCar(.45 * ON(tt, 26.5, 26.8, 27.9, 28.1)), lean(.12 * ON(tt, 27.3, 27.7, 27.9, 28.1))), { face: (tt, p) => p.mv ? null : D(90) });
  S1(EMP, .6, 12.3, HD(-90), W_(24.35, 28.1), tt => q9ex(tt, 97, aOne(.5 * ON(tt, 25.3, 25.7, 26.5, 26.9)), aF(.3 * ON(tt, 27.0, 27.4, 27.9, 28.1))));
  // ---- (16) do not curse the deaf: the old man who cannot hear holds his hand behind his ear, the young man speaks slowly and kindly
  S1(OLDD, -2.05, 11.6, HD(-90), W_(28.1, 29.8), tt => q9ex(tt, 98, aRU(.6 * ON(tt, 28.3, 28.7, 29.5, 29.8)), lbk(.05)));
  P(YNG, [[0, 29.8, [[-2.6, 11.6]]], [29.8, 31.0, [[-2.6, 11.6], [-1.75, 11.85]]], [31.0, 31.8, [[-1.75, 11.85], [-.95, 12.55]]], [31.8, 100, [[-.95, 12.55]]]], W_(28.1, 33.2), tt => q9ex(tt, 99, aF(.35 * ON(tt, 28.2, 28.6, 29.5, 29.8)), lean(.07 * ON(tt, 28.6, 29.1, 29.3, 29.7)), aCar(.7 * ON(tt, 30.35, 30.75, 31.0, 31.3)), lean(.7 * ON(tt, 30.35, 30.8, 31.0, 31.3)), aF(.3 * ON(tt, 31.6, 32.0, 33.0, 33.2))), { face: (tt, p) => p.mv ? null : tt < 29.8 ? D(90) : tt < 31.4 ? D(90) : toP([p.x, p.z], [-1.8, 11.75]) });
  // ---- (17-18) or put a stumbling block before the blind: the young man lifts the stone from the road and sets it aside; the blind man walks on with his staff
  P(BLN, [[0, 31.4, [[-2.7, 11.75]]], [31.4, 33.2, [[-2.7, 11.75], [-.95, 11.75]], true], [33.2, 100, [[-.95, 11.75]]]], W_(31.4, 33.2), tt => q9ex(tt, 100, aR(.5), lbk(.05)), { face: HD(90) });
  // ---- (19-21) judge fairly: the judge sits on the stone outside the gate of the town; a poor man and a great man stand before him
  S1(JDG, -11.85, -.2, HD(-90), W_(33.2, 38.5), tt => q9ex(tt, 101, sit(.85), aF(.3 * ON(tt, 33.4, 33.8, 38.0, 38.5)), aO(.4 * ON(tt, 33.8, 34.1, 34.5, 34.9)), aO(.4 * ON(tt, 37.3, 37.7, 38.0, 38.4))));
  S1(POOR, -12.9, -1.35, HD(0), W_(33.2, 38.5), tt => q9ex(tt, 102, aF(.35 * ON(tt, 33.3, 33.8, 38.0, 38.5)), lean(.06 * ON(tt, 35.0, 35.4, 36.2, 36.6))));
  S1(GRT, -12.9, .95, HD(180), W_(33.2, 38.5), tt => q9ex(tt, 103, aF(.25 * ON(tt, 33.3, 33.8, 38.0, 38.5)), lbk(.05 * ON(tt, 36.9, 37.3, 38.0, 38.4))));
  // ---- (22-23) do not stand by when your neighbor's life is at stake: a man who is hurt sits on the road; a neighbor runs to him and helps him up
  S1(HB[9], -3.5, 11.55, HD(120), W_(38.5, 42.2), tt => q9ex(tt, 104, fall(.9 * (1 - smooth(40.2, 40.9, tt))), sit(.9 * smooth(40.2, 40.9, tt) * (1 - smooth(41.3, 41.9, tt))), aCar(.5 * smooth(40.2, 40.9, tt) * (1 - smooth(41.3, 41.7, tt))), lean(.12 * smooth(40.2, 40.9, tt) * (1 - smooth(41.3, 41.9, tt)))));
  P(VQ[1], [[0, 38.5, [[-.9, 12.7]]], [38.5, 40.05, [[-.9, 12.7], [-3.05, 11.8]], true], [40.05, 100, [[-3.05, 11.8]]]], W_(38.5, 42.2), tt => q9ex(tt, 105, aR(.4 * ON(tt, 38.7, 39.0, 39.6, 39.9)), sit(.35 * ON(tt, 40.3, 40.7, 41.2, 41.7)), lean(.3 * ON(tt, 40.3, 40.7, 41.2, 41.7)), aOne(.7 * ON(tt, 40.4, 40.8, 41.9, 42.2)), aCar(.6 * ON(tt, 41.3, 41.7, 42.0, 42.2))), { face: (tt, p) => p.mv ? null : toP([p.x, p.z], [-3.5, 11.55]) });
  // ---- (24-27) do not hate your brother in your heart, take revenge or bear a grudge; love your neighbor as yourself: two neighbors at the wall and the loaf over it
  S1(HB[4], 2.85, 11.5, FH([0, 90]), W_(42.2, 51.3), tt => q9ex(tt, 106, aF(.3 * ON(tt, 42.4, 42.8, 47.2, 47.6)), aCar(.8 * ON(tt, 47.6, 48.0, 49.9, 50.4)), aOne(.4 * ON(tt, 44.9, 45.4, 46.5, 47.0)), aF(.3 * ON(tt, 50.4, 50.8, 51.0, 51.3))));
  S1(HB[5], 3.95, 11.5, FH([0, 0], [47.7, -90, .8]), W_(42.2, 51.3), tt => q9ex(tt, 107, aF(.4 * ON(tt, 42.3, 42.8, 47.3, 47.8)), lbk(.06 * ON(tt, 43.0, 43.5, 46.0, 46.6)), aOne(.6 * ON(tt, 49.4, 49.8, 50.5, 50.9)), lean(.1 * ON(tt, 49.9, 50.3, 50.8, 51.2))));
  // ---- (28) stand up before the aged: three young people sit on mats and rise as the old man comes
  S1(HB[7], 4.75, 12.35, FH([0, 0], [51.8, 90, .5]), W_(51.3, 53.4), tt => q9ex(tt, 108, sit(.9 * (1 - smooth(51.5, 52.2, tt))), lean(.2 * ON(tt, 52.4, 52.7, 53.0, 53.4))));
  S1(WIV[2], 5.2, 12.4, FH([0, 0], [51.8, 90, .5]), W_(51.3, 53.4), tt => q9ex(tt, 109, sit(1 * (1 - smooth(51.6, 52.3, tt))), lean(.18 * ON(tt, 52.5, 52.8, 53.0, 53.4))), { y: t => sitD(WIV[2]) * (1 - smooth(51.6, 52.3, t)) });
  S1(HB[8], 5.65, 12.35, FH([0, 0], [51.8, 90, .5]), W_(51.3, 53.4), tt => q9ex(tt, 110, sit(.9 * (1 - smooth(51.5, 52.2, tt))), lean(.2 * ON(tt, 52.4, 52.7, 53.0, 53.4))));
  P(OLDM, [[0, 51.3, [[7.15, 12.9]]], [51.3, 53.4, [[7.15, 12.9], [6.45, 12.7]]], [53.4, 100, [[6.45, 12.7]]]], W_(51.3, 53.4), tt => q9ex(tt, 111, aR(.3 * ON(tt, 52.6, 53.0, 53.3, 53.4))), { face: (tt, p) => p.mv ? null : D(-90) });
  // ---- (29-30) do not mistreat the foreigner among you; love him as yourself: the foreign family is welcomed at the home of the neighbors and shares bread
  P(FM, [[0, 53.4, [[3.7, 12.95]]], [53.4, 55.2, [[3.7, 12.95], [2.25, 12.75]]], [55.2, 55.9, [[2.25, 12.75], [1.15, 12.3]]], [55.9, 100, [[1.15, 12.3]]]], UN([53.4, 57.6]), tt => q9ex(tt, 112, sit(.9 * smooth(55.8, 56.4, tt)), aF(.3 * ON(tt, 55.2, 55.6, 57.0, 57.6)), aCar(.4 * ON(tt, 53.5, 53.9, 54.6, 55.0))), { face: (tt, p) => p.mv ? null : D(90) });
  P(FW, [[0, 53.4, [[4.05, 13.0]]], [53.4, 55.2, [[4.05, 13.0], [2.6, 12.85]]], [55.2, 55.9, [[2.6, 12.85], [1.15, 12.9]]], [55.9, 100, [[1.15, 12.9]]]], UN([53.4, 57.6]), tt => q9ex(tt, 113, sit(.9 * smooth(55.8, 56.4, tt)), aF(.3 * ON(tt, 55.2, 55.6, 57.0, 57.6)), aCar(.4 * ON(tt, 53.5, 53.9, 54.6, 55.0))), { face: (tt, p) => p.mv ? null : tt < 55.9 ? D(90) : toP([p.x, p.z], [1.5, 12.3]), y: t => sitD(FW) * smooth(55.8, 56.4, t) });
  P(FC, [[0, 53.4, [[3.5, 13.2]]], [53.4, 55.2, [[3.5, 13.2], [2.3, 13.0]]], [55.2, 55.9, [[2.3, 13.0], [1.55, 12.9]]], [55.9, 100, [[1.55, 12.9]]]], UN([53.4, 57.6]), tt => q9ex(tt, 114, sit(.9 * smooth(55.8, 56.4, tt))), { face: (tt, p) => p.mv ? null : tt < 55.9 ? D(90) : toP([p.x, p.z], [1.5, 12.3]) });
  S1(HB[3], 1.8, 12.3, FH([0, 90], [54.3, 120, .5], [55.5, -90, .5]), UN([53.4, 57.6]), tt => q9ex(tt, 115, aOne(.55 * ON(tt, 54.0, 54.4, 55.0, 55.4)), sit(.9 * smooth(55.8, 56.4, tt)), aCar(.5 * ON(tt, 56.5, 56.9, 57.2, 57.6))));
  S1(WIV[3], 1.5, 11.85, FH([0, 180], [54.2, 150, .5], [55.8, 180, .5]), UN([53.4, 57.6]), tt => q9ex(tt, 116, aF(.35 * ON(tt, 53.6, 54.0, 55.0, 55.4)), aCar(.5 * ON(tt, 55.6, 56.0, 57.0, 57.6))));
  // ---- (31) for you were foreigners: the elder looks west toward the land where they were foreigners
  S1(OLDM, 4.0, 12.8, (tt, p) => toP([p.x, p.z], [-4.4, 4.2]), W_(57.6, 58.9), tt => q9ex(tt, 117, aF(.3 * ON(tt, 57.7, 58.1, 58.6, 58.9)), lbk(.06 * ON(tt, 57.8, 58.2, 58.6, 58.9))));
  const V3b = (x, y, z) => new THREE.Vector3(x, y, z);
  const hand2 = f => { const a = handW(f, 0), b2 = handW(f, 1); return V3b((a.x + b2.x) / 2, (a.y + b2.y) / 2, (a.z + b2.z) / 2); };
  // ---- what the people hold (the sickles, the pouch, the loaf, the stone, the staffs, the jug)
  const stf = (m, f, on) => { m.visible = !!on && f.group.visible; if (!m.visible) return; const hd = handW(f, 0), gy = hC(hd.x, hd.z), hdg = f.group.rotation.y, bx = hd.x + Math.sin(hdg) * .11, bz = hd.z + Math.cos(hdg) * .11, dx = hd.x - bx, dy = hd.y + .05 - gy, dz = hd.z - bz, L = Math.hypot(dx, dy, dz);
    dirV.set(dx / L, dy / L, dz / L); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(bx, gy, bz); m.scale.setScalar(L / .52); };
  const STN = [-1.4, 11.85], STO = [-1.5, 12.25];
  const hold109 = t => {
    const sh = (a, b) => t >= a && t < b;
    RP.forEach((f, i) => holdO(f, 0, SICK[i], [-.6, 1, .1], -.02, sh(13.2, 17.7)));
    holdO(EMP, 0, POUCH[0], [0, 1, 0], .0, sh(25.35, 26.65));
    holdO(HB[8], 0, POUCH[1], [0, 1, 0], .0, sh(26.65, 28.1));
    holdO(HB[4], 0, LOAF[0], [0, 1, 0], .0, sh(48.0, 49.7));
    holdO(HB[5], 0, LOAF[1], [0, 1, 0], .0, sh(49.9, 51.3));
    LOAF[2].visible = sh(56.0, 57.6); if (LOAF[2].visible) LOAF[2].position.set(1.47, hC(1.47, 12.3) + .02, 12.3);
    stf(STAFF2[0], BLN, sh(31.4, 33.2)); stf(STAFF2[1], OLDM, sh(51.3, 53.4) || sh(57.6, 58.9));
    stoneP.visible = sh(28.1, 33.2);
    if (stoneP.visible) { if (t < 30.85) stoneP.position.set(STN[0], hC(STN[0], STN[1]), STN[1]); else if (t < 31.15) { const p = hand2(YNG); stoneP.position.set(p.x, p.y - .03, p.z); } else stoneP.position.set(STO[0], hC(STO[0], STO[1]), STO[1]); }
    JUG.visible = false;
  };
  const post109 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AAR.group.visible = false; SN.forEach(f => { f.group.visible = false; }); qDressAll.forEach(o => { o.gr.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [1, 2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    hold109(t);
  };
