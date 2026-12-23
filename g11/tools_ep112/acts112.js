  // ================================ the acts (Leviticus 22): the care of the sacred offerings, the unclean priest who waits for sunset, the daughter who comes home, the lamb without blemish, mother and young. (Cinematic interpretation: Scripture gives none of these pictures.)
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
  const aDn = k => k > .001 ? { a0x: -.7 * k, a1x: -.7 * k, a0z: .2 * k, a1z: -.2 * k } : {};
  const sitD = f => -.27 * f.sc;
  const HAx = 5.3, HAz = 11.0, KAf = 1.55, LMP = [HAx, HAz + .11 * KAf];
  const SAt = (lx, lz) => [HAx + lx * KAf, HAz + lz * KAf];
  const toL = q => toP([q.x, q.z], LMP);
  let PHC = 100;
  const P = (f, wins, show, ex, o = {}) => { CHK('p' + PHC, wins); actU(f, pth(wins), { show, sp: 8, ph: PHC++, ...o, ex }); };
  const S1 = (f, x, z, face, show, ex, o = {}) => P(f, [[0, 100, [[x, z]]]], show, ex, { face, ...o });
  const HD = deg => () => D(deg);
  const UN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const AT = (x, z) => (tt, p) => toP([p.x, p.z], [x, z]);
  const MP = [2.5, 10.8], AD = [4.0, 9.32], LV1 = [4.45, 9.7], ALT = [4.0, 10.15];
  const GM = PROPT(18202, { pants: '#e0d4b8', top: '#8a6a7a', skin: '#a8714a', hair: '#cfcac0', long: true, cloth: '#d8c8a8', sash: '#6a4a2a' }, .40);
  const SIS = WIV[1], OUT = HB[0], SHEP = HB[1];
  const SN0 = SN[0], SN1 = SN[1], SN2 = SN[2];
  // ---- Moses (0-6.1 and 49.4-54.2)
  S1(MO, MP[0], MP[1], HD(90), UN([0, 6.1], [49.4, 54.2]),
    tt => q9ex(tt, 9, aF(.3 * ON(tt, 0.4, 0.8, 1.6, 2.0)), aO(.5 * ON(tt, 2.3, 2.6, 3.3, 3.7)), aR(.4 * ON(tt, 4.4, 4.7, 5.6, 6.0)), aR(.45 * ON(tt, 49.6, 49.9, 50.5, 50.9)), aO(.45 * ON(tt, 51.1, 51.4, 52.6, 53.0))), { y: null });
  // ---- Aaron: before the altar (0-9.8), apart from the unclean priest (9.8-13.3), and with his sons (49.4-62.9)
  P(AAR, [[0, 9.8, [[3.75, 10.75]]], [9.8, 49.4, [[4.45, 10.7]]], [49.4, 100, [[3.75, 10.75]]]], UN([0, 14.6], [49.4, 62.9]),
    tt => q9ex(tt, 11, aF(.35 * ON(tt, 3.8, 4.2, 5.8, 6.1)), lbk(.1 * ON(tt, 7.4, 7.9, 9.2, 9.7)), lean(.08 * ON(tt, 52.0, 52.4, 53.4, 53.9)), aF(.3 * ON(tt, 54.5, 55.0, 56.4, 56.8)), lbk(.07 * ON(tt, 57.4, 57.8, 58.4, 58.8))),
    { face: (tt, p) => tt < 6.1 ? D(-90) : tt < 9.8 ? D(180) : tt < 14.6 ? toP([p.x, p.z], ALT) : tt < 54.2 ? D(-90) : D(0) });
  P(SN0, [[0, 9.8, [[3.15, 10.75]]], [9.8, 28.9, [[4.95, 10.75]]], [28.9, 36.4, [[4.05, 11.1]]], [36.4, 44.1, [[4.25, 10.85]]], [44.1, 100, [[3.1, 10.8]]]], UN([0, 14.6], [28.9, 36.4], [41.3, 44.1], [49.4, 62.9]),
    tt => q9ex(tt, 21, lbk(.1 * ON(tt, 7.5, 8.0, 9.2, 9.7)), aF(.5 * ON(tt, 30.4, 30.9, 31.6, 31.9)), lean(.2 * ON(tt, 32.3, 32.9, 34.6, 35.2)), aDn(.6 * ON(tt, 32.6, 33.1, 34.4, 35.0)), aF(.6 * ON(tt, 41.6, 42.1, 43.7, 44.0)), lean(.1 * ON(tt, 42.4, 42.9, 43.6, 44.0)), lbk(.07 * ON(tt, 57.4, 57.8, 58.4, 58.8))),
    { face: (tt, p) => tt < 6.1 ? D(-90) : tt < 9.8 ? D(180) : tt < 28.9 ? toP([p.x, p.z], ALT) : tt < 44.1 ? D(90) : tt < 54.2 ? D(-90) : D(0) });
  // ---- the priest who is unclean: apart (9.8-13.3), washes (13.3-16.2), eats after sunset (16.2-19.0)
  P(SN1, [[0, 9.8, [[4.35, 10.75]]], [9.8, 13.3, [[2.9, 10.6]]], [13.3, 16.2, [LV1]], [16.2, 19.0, [[5.3, 11.12]]], [19.0, 100, [[4.4, 10.75]]]], UN([0, 19.0], [49.4, 62.9]),
    tt => q9ex(tt, 22, lbk(.1 * ON(tt, 7.5, 8.0, 9.2, 9.7)), lbk(.12 * ON(tt, 10.2, 10.6, 12.8, 13.2)), aDn(.85 * ON(tt, 13.4, 13.7, 14.4, 14.6)), lean(.1 * ON(tt, 13.5, 13.8, 14.4, 14.6)), lbk(.06 * ON(tt, 14.8, 15.2, 16.0, 16.2)),
      sit(ON(tt, 16.2, 16.21, 18.99, 19.0)), aF(.6 * ON(tt, 16.5, 16.8, 18.0, 18.3)), lbk(.06 * ON(tt, 57.4, 57.8, 58.4, 58.8))),
    { face: (tt, p) => tt < 6.1 ? D(-90) : tt < 9.8 ? D(180) : tt < 13.3 ? D(90) : tt < 14.6 ? D(-90) : tt < 16.2 ? D(-60) : tt < 19.0 ? D(0) : D(0), y: tt => tt >= 16.2 && tt < 19.0 ? sitD(SN1) : 0 });
  // ---- the father of the daughter (24.4-28.9), otherwise with his brothers
  P(SN2, [[0, 24.4, [[4.9, 10.75]]], [24.4, 28.9, [[4.78, 10.9]]], [28.9, 100, [[4.45, 10.75]]]], UN([0, 9.8], [24.4, 28.9], [49.4, 62.9]),
    tt => q9ex(tt, 23, aO(.6 * ON(tt, 24.6, 25.1, 26.2, 26.4)), aF(.3 * ON(tt, 26.8, 27.2, 28.4, 28.8)), lbk(.06 * ON(tt, 57.4, 57.8, 58.4, 58.8))),
    { face: (tt, p) => tt < 6.1 ? D(-90) : tt < 9.8 ? D(180) : tt < 28.9 ? toP([p.x, p.z], [5.4, 11.3]) : D(0) });
  // ---- the mother (on the mat), the daughter who walks home and sits down to eat
  S1(GM, ...SAt(.4, -.05), (tt, q) => toL(q), UN([24.4, 28.9]), tt => q9ex(tt, 71, sit(1), aO(.4 * ON(tt, 24.8, 25.2, 26.0, 26.4))), { y: t => sitD(GM) });
  P(SIS, [[0, 21.3, [[6.9, 12.5]]], [21.3, 24.4, [[6.9, 12.5], [6.3, 12.2], [5.75, 11.75]]], [24.4, 26.4, [[5.75, 11.75], [5.35, 11.25]]], [26.4, 100, [[5.3, 11.18]]]], UN([21.3, 28.9]),
    tt => q9ex(tt, 76, lbk(.14 * ON(tt, 21.3, 21.8, 23.8, 24.4)), sit(ON(tt, 26.4, 26.41, 28.9, 29.0)), aF(.6 * ON(tt, 27.5, 27.9, 28.5, 28.8))), { face: (tt, p) => p.mv ? null : D(0), y: tt => tt >= 26.4 ? sitD(SIS) : 0 });
  // ---- the outsider behind the rope (19.0-21.3)
  S1(OUT, 3.6, 12.75, HD(180), UN([19.0, 21.3]), tt => q9ex(tt, 31, lbk(.12 * ON(tt, 19.6, 20.1, 21.0, 21.3))));
  // ---- the shepherd with the lamb
  P(SHEP, [[0, 28.9, [[3.2, 12.7]]], [28.9, 31.9, [[3.2, 12.7], [3.2, 12.0], [3.25, 11.5]]], [31.9, 41.3, [[3.25, 11.5]]], [41.3, 100, [[4.75, 10.75]]]], UN([28.9, 36.4], [41.3, 44.1]),
    tt => q9ex(tt, 32, aF(.3 * ON(tt, 32.2, 32.6, 33.6, 34.0)), aO(.5 * ON(tt, 41.6, 42.0, 43.0, 43.4))), { face: (tt, p) => p.mv ? null : D(-90) });
  // ---- all Israel behind the rope (54.2-62.9)
  const CR = [[HB[7], 2.55, 12.75], [HB[8], 3.2, 12.95], [HB[9], 3.95, 12.8], [HB[10], 4.6, 12.95], [VQ[0], 5.3, 12.8], [VQ[1], 5.95, 12.95], [WIV[0], 2.9, 13.3], [WIV[2], 4.25, 13.35], [VQ[2], 5.6, 13.35], [KID[2], 3.55, 13.3], [KID[3], 4.95, 13.3], [VQ[3], 2.2, 13.3]];
  CR.forEach(([f, x, z], k) => S1(f, x, z, HD(180), W_(54.2, 62.9), tt => q9ex(tt, 40 + k, aF(.35 * ON(tt, 57.0, 57.5, 60.0, 60.8)), lbk(.08 * ON(tt, 59.6 + .05 * (k % 4), 60.0, 61.0, 61.6)))));
  // ---- the animals (mother and young in the pen; the lamb that is brought; the goat that is not)
  const stl = (x, z) => [[0, x, z, 'L'], [100, x, z, 'L']];
  addAn(mkAn('ox', 11201), stl(1.42, 10.95), { sc: .36, hd: .5, show: t => t >= 0 });
  addAn(mkAn('ox', 11202), stl(1.78, 11.08), { sc: .19, hd: 2.4, show: t => t >= 0 });
  addAn(mkAn('sh', 11203), stl(2.05, 11.3), { sc: .36, hd: -2.6, show: t => t >= 0 });
  addAn(mkAn('sh', 11204), stl(1.82, 11.4), { sc: .19, hd: -.3, show: t => t >= 0 });
  addAn(mkAn('go', 11205), stl(1.3, 11.38), { sc: .34, hd: .3, show: t => t >= 0 });
  addAn(mkAn('go', 11206), stl(1.52, 11.47), { sc: .18, hd: 2.8, show: t => t >= 0 });
  addAn(mkAn('sh', 11207), [[0, 3.5, 12.6, 'L'], [28.9, 3.5, 12.6, 'L'], [30.4, 3.55, 11.85, 'L'], [31.9, 3.6, 11.3, 'L'], [100, 3.6, 11.3, 'L']], { sc: .36, hd: null, show: t => t >= 28.9 && t < 36.4 });
  addAn(mkAn('go', 11208), stl(2.95, 11.15), { sc: .34, hd: 2.9, show: t => t >= 31.9 && t < 36.4 });
  addAn(mkAn('sh', 11209), [[0, 4.6, 10.6, 'L'], [41.3, 4.6, 10.6, 'L'], [43.0, 4.3, 10.45, 'L'], [100, 4.3, 10.45, 'L']], { sc: .3, hd: null, show: t => t >= 41.3 && t < 44.1 });
  // ---- the little things: the loaves on the altar, the bread by those who eat, the water at the laver
  const hold112 = t => {
    const bk = (t >= 16.2 && t < 19.0) || (t >= 26.4 && t < 28.9);
    basketM.visible = bk; if (bk) { const x = t < 19.0 ? 5.55 : 5.55, z = t < 19.0 ? 11.3 : 11.35; basketM.position.set(x, hC(x, z) + .03, z); basketM.rotation.set(0, 0, 0); basketM.scale.setScalar(.7); }
    loafAlt.visible = t < 16.2;
    wat111.forEach((d, k) => { const t0 = 13.45 + .1 * k, u = ((t - t0) % .5) / .5, on = SN1.group.visible && t >= t0 && t < 14.6; d.visible = on; if (on) { const hd = midH(SN1, -.43); d.position.set(hd.x + .03 * Math.sin(k * 2.3), hd.y - .02 - .13 * u * u, hd.z + .02 * Math.cos(k * 1.9)); d.scale.setScalar(.008); } });
  };
  const post112 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    pha.group.visible = false;
    [1, 2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
    hold112(t);
  };
