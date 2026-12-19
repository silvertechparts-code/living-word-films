  // ================================ the acts (Leviticus 20): Moses hears the LORD at the dwelling and speaks to the people who gather in the yard; the family keeps its children close; the people look steadily toward the idol; a man stands apart and goes away; a man goes alone to the idol;
  // the people are called to be holy, they listen to the laws and bow their heads; they look toward the town in the haze and walk back toward the camp; the elder points west; the people stand before the dwelling; the family rests at its lamp, the child asleep. (Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs or of the penalties is shown.)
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
  // ---- the places: the home of the family (centre HA, scale KA), the lamp on its mat, the seats around it; the yard, the road and the idol
  const HAx = 5.3, HAz = 11.0, KAf = 1.55, LMP = [HAx, HAz + .11 * KAf];
  const SAt = (lx, lz) => [HAx + lx * KAf, HAz + lz * KAf];
  const toL = q => toP([q.x, q.z], LMP);
  let PHC = 100;
  const P = (f, wins, show, ex, o = {}) => { CHK('p' + PHC, wins); actU(f, pth(wins), { show, sp: 8, ph: PHC++, ...o, ex }); };
  const S1 = (f, x, z, face, show, ex, o = {}) => P(f, [[0, 100, [[x, z]]]], show, ex, { face, ...o });
  const HD = deg => () => D(deg);
  const UN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const IDX = 7.0, IDZ = 9.7;
  // ---- the people of the new pictures (nobody is a person of the Bible): the elder of the camp, the grandfather and the grandmother of the earlier chapters (the same family)
  const OLDM = PROPT(19414, { pants: '#e0d4b8', top: '#a8884a', skin: '#a8714a', hair: '#e8e4dc', beard: '#ece8e0', cloth: '#f0e8d4', sash: '#6a4a2a' }, .44);
  const GF = PROPT(18201, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);
  const GM = PROPT(18202, { pants: '#e0d4b8', top: '#8a6a7a', skin: '#a8714a', hair: '#cfcac0', long: true, cloth: '#d8c8a8', sash: '#6a4a2a' }, .40);
  const SON = HB[0], LONE = VQ[6], MEDM = VQ[5], YNG = VQ[7];
  const MOF = FH([0, 180], [1.5, 150, .5], [2.3, 175, .4], [7.9, 25, .5], [43.6, 170, .6], [51.9, 25, .6]);
  // ---- (1) the LORD told Moses: Moses stands before the dwelling and listens (0-7.9), then he speaks to the people who gather in the yard (7.9-52 and again at the end)
  S1(MO, 3.25, 9.85, MOF, W_(0, 62.9),
    tt => q9ex(tt, 9, aF(.3 * ON(tt, 0.4, 0.8, 1.6, 2.0)), lbk(.12 * ON(tt, .3, .8, 2.0, 2.4)), aO(.5 * ON(tt, 8.2, 8.6, 10.0, 10.4)), aO(.5 * ON(tt, 12.8, 13.2, 14.4, 14.9)), aO(.5 * ON(tt, 20.3, 20.7, 22.4, 22.8)), aF(.3 * ON(tt, 23.4, 23.8, 25.0, 25.4)),
      aO(.4 * ON(tt, 28.9, 29.3, 30.4, 30.9)), aO(.4 * ON(tt, 32.2, 32.6, 33.4, 33.8)), aF(.35 * ON(tt, 34.2, 34.6, 36.0, 36.4)), aO(.5 * ON(tt, 52.4, 52.8, 53.4, 53.8)), aO(.4 * ON(tt, 56.7, 57.1, 58.4, 58.8))), { y: null });
  // ---- the people gather (0.05-3.3): they walk in from the west along the road and stand in the yard facing Moses; they look east at the idol (5.65-7.9); they listen; they bow their heads at the dusk (38.8-40.7)
  const CRDS = [[HB[7], 2.75, 11.0], [HB[8], 3.4, 11.7], [HB[9], 2.45, 11.85], [HB[10], 4.0, 11.15], [VQ[0], 3.15, 12.2], [VQ[1], 3.9, 12.1], [VQ[2], 2.7, 10.55], [VQ[3], 3.55, 10.75], [VQ[4], 4.55, 12.5], [VQ[5], 2.15, 12.4], [WIV[0], 3.0, 12.6], [WIV[2], 3.8, 12.75], [KID[2], 3.3, 11.2], [KID[3], 3.7, 11.4]];
  const CWF = FH([0, 180], [5.65, 90, .6], [7.9, 180, .6]);
  const CSHOW = UN([0, 2.4], [5.65, 15.2], [19.9, 36.4], [38.6, 40.7], [52.0, 58.8]);
  CRDS.forEach(([f, x, z], k) => { const sx = x - 2.4 - .25 * (k % 3), sz = 12.95 + .12 * (k % 2), wx = x - .5, wz = Math.max(z + .4, 12.5), t0 = .05 + .04 * (k % 5), t1 = 3.3 + .05 * (k % 4);
    P(f, [[0, t0, [[sx, sz]]], [t0, t1, [[sx, sz], [wx, wz], [x, z]]], [t1, 100, [[x, z]]]], CSHOW,
      tt => q9ex(tt, 50 + k, aF(.35 * ON(tt, 4.0, 4.5, 7.6, 8.0)), aF(.3 * ON(tt, 20.5, 21.0, 31.0, 31.6)), lean(.12 * ON(tt, 38.8, 39.2, 40.3, 40.7)), aF(.35 * ON(tt, 52.3, 52.8, 58.0, 58.8)), lbk(.04 * ON(tt, 6.0, 6.4, 7.4, 7.8))), { face: (tt, p) => p.mv ? null : CWF(tt, p) }); });
  // ---- (2) no one among you may give his children (2.4-4.4): the family keeps its children close under the awning of the home; the mother holds her child
  { const PGF = SAt(-.42, -.08), PGM = SAt(.42, -.08), PBO = SAt(-.23, .14), PFA = [HAx, HAz - .31 * KAf], PMO = SAt(.26, .24), PCH = SAt(.26, .44), sh = UN([2.4, 4.4], [58.8, 62.9]);
    S1(GF, PGF[0], PGF[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 71, sit(.9), aF(.3 * ON(tt, 2.6, 3.0, 4.0, 4.4)), lbk(.05 * ON(tt, 60.0, 60.5, 62.5, 62.9))));
    S1(GM, PGM[0], PGM[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 72, sit(1), aF(.3 * ON(tt, 2.6, 3.0, 4.0, 4.4)), lean(.04 * ON(tt, 59.3, 59.8, 62.5, 62.9))), { y: t => sitD(GM) });
    S1(SON, PFA[0], PFA[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 75, sit(.9), aF(.3 * ON(tt, 2.6, 3.0, 4.0, 4.4)), aCar(.4 * ON(tt, 58.9, 59.4, 62.5, 62.9))));
    S1(KID[1], PBO[0], PBO[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 76, sit(.9), lean(.05 * ON(tt, 2.8, 3.2, 3.9, 4.3)), lean(.04 * ON(tt, 59.5, 60.0, 62.4, 62.9))));
    S1(WIV[1], PMO[0], PMO[1], (tt, q) => toL(q), sh, tt => q9ex(tt, 78, sit(1), aCar(.55 * ON(tt, 2.5, 2.9, 4.0, 4.4)), lean(.05 * ON(tt, 59.4, 59.9, 62.5, 62.9))), { y: t => sitD(WIV[1]) });
    // the child: close to its mother in the first picture, asleep against its father's side in the last one
    P(KID[0], [[0, 58.8, [[PCH[0], PCH[1]]]], [58.8, 100, [[PFA[0] - .13, PFA[1] + .02]]]], sh, tt => q9ex(tt, 77, sit(.9), lean(.1 * ON(tt, 2.8, 3.2, 3.9, 4.3)), lean(.5 * ON(tt, 59.0, 59.5, 62.4, 62.9))), { face: (tt, q) => tt < 58.8 ? toL(q) : D(60), y: t => 0 }); }
  // ---- (3-4) to Molech (4.4-5.65): the idol stands alone; the community must not look away (5.65-7.9): a man who stands apart from the people at the east edge; the people look at him steadily
  P(LONE, [[0, 5.65, [[8.7, 10.7]]], [5.65, 12.9, [[8.7, 10.7]]], [12.9, 15.2, [[8.7, 10.7], [8.95, 10.65], [9.4, 10.4]]], [15.2, 100, [[9.4, 10.4]]]], W_(5.65, 15.2),
    tt => q9ex(tt, 79, lean(.12 * ON(tt, 5.8, 6.3, 12.3, 12.9)), aF(.2 * ON(tt, 6.0, 6.4, 12.3, 12.9))), { face: (tt, p) => p.mv ? null : D(-90) });
  // ---- (8-9) he would turn against anyone who consults mediums and spirits: a man walks alone along the road to the idol and stands before it with a hand raised
  P(MEDM, [[0, 15.2, [[3.9, 12.95]]], [15.2, 17.5, [[3.9, 12.95], [5.4, 12.8], [6.3, 12.0], [6.5, 10.9], [6.35, 10.1]]], [17.5, 100, [[6.35, 10.1]]]], W_(15.2, 19.9),
    tt => q9ex(tt, 80, aRU(.6 * ON(tt, 18.2, 18.6, 19.3, 19.7)), lean(.08 * ON(tt, 18.0, 18.4, 19.3, 19.7))), { face: (tt, p) => p.mv ? null : toP([p.x, p.z], [IDX, IDZ]) });
  // ---- (12) keep my statutes and follow them (25.6-28.5): the elder walks along the road with his staff and the young man follows him step by step
  P(OLDM, [[0, 25.6, [[-2.2, 12.25]]], [25.6, 28.5, [[-2.2, 12.25], [-.3, 12.3]]], [28.5, 100, [[-.3, 12.3]]]], W_(25.6, 28.5), tt => q9ex(tt, 81, aR(.2 * ON(tt, 25.6, 25.9, 28.2, 28.5))), { face: (tt, p) => p.mv ? null : D(90) });
  P(YNG, [[0, 25.6, [[-3.0, 12.2]]], [25.6, 28.5, [[-3.0, 12.2], [-1.1, 12.35]]], [28.5, 100, [[-1.1, 12.35]]]], W_(25.6, 28.5), tt => q9ex(tt, 82), { face: (tt, p) => p.mv ? null : D(90) });
  // ---- (16) here each carries a penalty (36.4-38.6): the elder stands in the yard and listens to Moses, grave
  S1(OLDM, 3.45, 11.8, HD(75), W_(36.4, 38.6), tt => q9ex(tt, 83, lbk(.03 * ON(tt, 36.6, 37.0, 38.0, 38.4)), aF(.2 * ON(tt, 36.6, 37.0, 38.0, 38.4))));
  // ---- (18-19) do not follow the customs of the nations (40.7-43.6): a group on the road looks toward the town in the haze; I am driving out before you (43.6-46.2): they turn and walk back east toward the camp
  const GRP = [[OLDM, -2.2, 12.25], [HB[7], -2.8, 12.5], [HB[8], -1.65, 12.55], [VQ[0], -3.25, 12.0], [WIV[0], -1.2, 12.05], [KID[2], -2.15, 11.8]];
  GRP.forEach(([f, x, z], k) => P(f, [[0, 40.7, [[x, z]]], [40.7, 43.6, [[x, z]]], [43.6, 46.2, [[x, z], [x + 3.3 + .08 * k, z + .05 * (k % 2)]]], [46.2, 100, [[x + 3.3 + .08 * k, z + .05 * (k % 2)]]]], W_(40.7, 46.2),
    tt => q9ex(tt, 84 + k, aF(.3 * ON(tt, 41.0, 41.4, 43.0, 43.5)), lbk(.06 * ON(tt, 41.2, 41.6, 43.0, 43.5))), { face: (tt, p) => p.mv ? null : tt < 43.7 ? toP([p.x, p.z], [-8.2, -.2]) : D(90) }));
  // ---- (20) you shall possess their land (46.2-48.8): the elder stops, with his staff, and points toward the west; two of the people stand beside him
  P(OLDM, [[0, 46.2, [[.9, 12.55]]], [46.2, 100, [[.9, 12.55]]]], W_(46.2, 48.8), tt => q9ex(tt, 91, aOne(.9 * ON(tt, 46.6, 47.1, 48.2, 48.7)), lbk(.05 * ON(tt, 46.6, 47.1, 48.2, 48.7))), { face: HD(-80) });
  S1(HB[7], 1.55, 12.7, HD(-80), W_(46.2, 48.8), tt => q9ex(tt, 92, aF(.3 * ON(tt, 46.4, 46.8, 48.2, 48.7))));
  S1(WIV[0], .25, 12.6, HD(-80), W_(46.2, 48.8), tt => q9ex(tt, 93, aF(.3 * ON(tt, 46.4, 46.8, 48.2, 48.7))));
  S1(KID[2], 1.1, 12.95, HD(-80), W_(46.2, 48.8), tt => q9ex(tt, 94));
  const V3b = (x, y, z) => new THREE.Vector3(x, y, z);
  // ---- what the people hold (the staff of the elder)
  const stf = (m, f, on) => { m.visible = !!on && f.group.visible; if (!m.visible) return; const hd = handW(f, 0), gy = hC(hd.x, hd.z), hdg = f.group.rotation.y, bx = hd.x + Math.sin(hdg) * .11, bz = hd.z + Math.cos(hdg) * .11, dx = hd.x - bx, dy = hd.y + .05 - gy, dz = hd.z - bz, L = Math.hypot(dx, dy, dz);
    dirV.set(dx / L, dy / L, dz / L); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(bx, gy, bz); m.scale.setScalar(L / .52); };
  const hold110 = t => {
    const sh = (a, b) => t >= a && t < b;
    stf(STAFF2[1], OLDM, sh(25.6, 28.5) || sh(36.4, 38.6) || sh(40.7, 48.8));
    STAFF2[0].visible = false;
  };
  const post110 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AAR.group.visible = false; SN.forEach(f => { f.group.visible = false; }); qDressAll.forEach(o => { o.gr.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [1, 2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    hold110(t);
  };
