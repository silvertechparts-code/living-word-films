  // ================================ the acts (Leviticus 18): Moses hears the LORD at the dwelling and speaks to the people of the camp; a family sits at its lamp under an awning (the grandfather, the grandmother, the father, the mother with the baby, the boy and the girl);
  // the neighbours stand at their own lamp; at dusk the father rises and stands at the front of his home and looks out over the land. (Cinematic interpretation: Scripture gives none of these pictures; nothing of the wrongs is shown.)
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
  // ---- the places: the home of the family (centre HA, scale KA), the lamp on its mat, the seats around it
  const HAx = 5.3, HAz = 11.0, KAf = 1.55, LMP = [HAx, HAz + .11 * KAf];
  const SAt = (lx, lz) => [HAx + lx * KAf, HAz + lz * KAf];
  const toL = (q) => toP([q.x, q.z], LMP);
  // ---- Moses stands before the dwelling and listens to the LORD (0-3.5), then he speaks to the people of the camp (3.6-13.3); he speaks again at the dwelling (38.0-47.0) and (53.8-56.2)
  ST2(MO, 3.25, 9.85, FH([0, 180], [1.5, 150, .5], [2.3, 175, .4], [3.55, 25, .5], [38.0, 15], [53.8, 10]), t => t < 13.4 || (t >= 38.0 && t < 47.0) || (t >= 53.8 && t < 56.3), 9.2,
    tt => q9ex(tt, 9, aF(.3 * ON(tt, 0.4, 0.8, 1.6, 2.0)), lbk(.12 * ON(tt, .3, .8, 3.0, 3.5)), aO(.55 * ON(tt, 3.7, 4.0, 5.0, 5.5)), aO(.55 * ON(tt, 9.5, 9.9, 10.9, 11.4)), aR(.5 * ON(tt, 11.6, 11.9, 12.7, 13.0)), aO(.5 * ON(tt, 39.0, 39.3, 40.4, 40.7)), aO(.5 * ON(tt, 54.2, 54.5, 55.4, 55.8))));
  // ---- the people of the camp listen (to 13.3): they stand in the yard between the two homes and face Moses
  const CRDS = [[HB[7], 2.75, 11.0], [HB[8], 3.4, 11.7], [HB[9], 2.45, 11.85], [HB[10], 4.0, 11.15], [VQ[0], 3.15, 12.2], [VQ[1], 3.9, 12.1], [VQ[2], 2.7, 10.55], [VQ[3], 3.55, 10.75]];
  CRDS.forEach(([f, x, z], k) => ST2(f, x, z, (tt, q) => toP([q.x, q.z], [3.3, 9.9]), W_(0, 13.3), 50.0 + k, tt => q9ex(tt, 50 + k, aF(.35 * ON(tt, 4.0, 4.5, 12.8, 13.3)), lean(.06 * ON(tt, 9.6, 10.2, 11.2, 11.6)))));
  // ---- the father walks home (11.8-14.3) and sits at the back of his home; at dusk he rises (54.1-55.4) and stands at the front of his home (55.4-62.9)
  const FHF = (tt, p) => toL(p), FHE = FH([54.1, 0], [55.6, 0], [57.7, 12, .6], [59.8, -8, .8]);
  { const w = [[0, 11.8, [[3.55, 11.65]]], [11.8, 13.2, [[3.55, 11.65], [4.4, 12.25], [5.0, 12.05]]], [13.2, 14.4, [[5.0, 12.05], [5.3, 11.45], [HAx, HAz - .31 * KAf]]], [14.4, 54.1, [[HAx, HAz - .31 * KAf]]], [54.1, 55.5, [[HAx, HAz - .31 * KAf], [5.3, 11.35], [5.3, 11.95]]], [55.5, 100, [[5.3, 11.95]]]]; CHK('fa8', w);
    actU(HB[0], pth(w), { show: W_(0, 100), sp: 8, ph: 70.0, face: (tt, p) => p.mv ? null : tt < 11.8 ? toP([p.x, p.z], [3.3, 9.9]) : tt < 54.1 ? FHF(tt, p) : FHE(tt, p),
      ex: tt => q9ex(tt, 70, sit(.9 * smooth(14.1, 14.8, tt) * (1 - smooth(54.2, 54.9, tt))), aF(.3 * ON(tt, 3.9, 4.4, 11.4, 11.8)), aR(.45 * ON(tt, 19.3, 19.7, 20.3, 20.9)), aOne(.4 * ON(tt, 21.3, 21.7, 22.3, 22.8)), aF(.3 * ON(tt, 30.0, 30.4, 33.0, 33.4)), aCar(.4 * ON(tt, 34.4, 34.9, 36.6, 37.2)), aF(.35 * ON(tt, 55.9, 56.3, 62.0, 62.9)), lbk(.08 * ON(tt, 56.0, 56.5, 62.0, 62.9))) }); }
  // ---- the family at its lamp (seated from 12.9): the grandfather and the grandmother at the sides, the boy and the girl at the front, the mother with the baby
  const GF = PROPT(18201, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);
  const GM = PROPT(18202, { pants: '#e0d4b8', top: '#8a6a7a', skin: '#a8714a', hair: '#cfcac0', long: true, cloth: '#d8c8a8', sash: '#6a4a2a' }, .40);
  const sh12 = W_(12.9, 100);
  const PGF = SAt(-.42, -.08), PGM = SAt(.42, -.08), PBO = SAt(-.23, .14), PGI = SAt(-.27, .34), PMO = SAt(.26, .24);
  ST2(GF, PGF[0], PGF[1], (tt, q) => toL(q), sh12, 71.0, tt => q9ex(tt, 71, sit(.9), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lean(.06 * ON(tt, 24.9, 25.3, 25.7, 26.0))));
  ST2(GM, PGM[0], PGM[1], (tt, q) => toL(q), sh12, 72.0, tt => q9ex(tt, 72, sit(1), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lean(.07 * ON(tt, 25.9, 26.4, 27.0, 27.3))), t => sitD(GM));
  ST2(KID[1], PBO[0], PBO[1], (tt, q) => toL(q), sh12, 73.0, tt => q9ex(tt, 73, sit(.9), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lean(.05 * ON(tt, 19.8, 20.2, 20.6, 21.0))));
  ST2(KID[0], PGI[0], PGI[1], (tt, q) => toL(q), sh12, 74.0, tt => q9ex(tt, 74, sit(.9), aF(.3 * ON(tt, 13.5, 14.0, 62.0, 62.9)), lbk(.08 * ON(tt, 24.0, 24.4, 24.7, 25.0))));
  ST2(WIV[1], PMO[0], PMO[1], (tt, q) => toL(q), sh12, 75.0, tt => q9ex(tt, 75, sit(1), aCar(1), lean(.07 * ON(tt, 23.0, 23.4, 23.8, 24.1))), t => sitD(WIV[1]));
  // ---- the neighbours (26.0-): a man and his wife stand at the front of their home at their own lamp
  ST2(HB[3], 1.28, 12.2, FH([0, 18], [29.8, 55, .5], [32.5, 18, .4]), W_(26.0, 33.8), 76.0, tt => q9ex(tt, 76, aF(.35 * ON(tt, 26.4, 26.9, 33.0, 33.8)), lean(.04 * ON(tt, 30.0, 30.6, 32.4, 32.8))));
  ST2(WIV[3], 1.82, 12.2, FH([0, -18], [29.8, -55, .5], [32.5, -18, .4]), W_(26.0, 33.8), 77.0, tt => q9ex(tt, 77, aF(.35 * ON(tt, 26.4, 26.9, 33.0, 33.8)), lbk(.06 * ON(tt, 30.0, 30.6, 32.4, 32.8))));
  // ---- the baby in the arms of the mother (from 12.9)
  const V3b = (x, y, z) => new THREE.Vector3(x, y, z);
  const hand2 = f => { const a = handW(f, 0), b2 = handW(f, 1); return V3b((a.x + b2.x) / 2, (a.y + b2.y) / 2, (a.z + b2.z) / 2); };
  const hold108 = t => {
    baby.visible = false; if (t >= 12.9 && WIV[1].group.visible) { const p = hand2(WIV[1]); baby.visible = true; baby.position.set(p.x, p.y + .012, p.z); baby.rotation.set(0, WIV[1].group.rotation.y + .03 * Math.sin(t * 1.7), .08); }
  };
  const post108 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    AAR.group.visible = false; SN.forEach(f => { f.group.visible = false; }); qDressAll.forEach(o => { o.gr.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [1, 2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    hold108(t);
  };
