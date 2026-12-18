  // ================================ the acts (Leviticus 11): the people and the animals of the camp. Moses and Aaron listen to the LORD (11:1); a family stands around its table and eats (11:2-23, 11:46-47); the flock, the camel, the hare and the pig;
  // a man who touches the carcass of an animal and stands apart until evening (11:24-28); (cinematic interpretation: who stands where, the walking and the gestures are not in the verses; no animal is hurt, no blood and no face of the LORD is shown.)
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

  const STAND = (f, x, z, tf, show, ph, ex) => { const wins = [[0, 100, [[x, z]]]]; CHK('st' + ph, wins); actU(f, pth(wins), { show, sp: 8, ph, face: (tt, p) => toP([p.x, p.z], tf), ex }); };
  // Moses and Aaron stand side by side before the dwelling and listen (11:1); they are shown while the LORD speaks (0-3.0 and 52.4-59.4)
  STAND(MO, 3.2, 10.95, [3.75, 11.05], t => (t >= 0 && t < 3.0) || (t >= 52.4 && t < 59.4), 9.2,
    tt => q9ex(tt, 9, aR(0.55 * ON(tt, 1.45, 1.7, 2.1, 2.4)), aF(0.3 * ON(tt, 54.6, 54.9, 56.1, 56.5)), aO(0.5 * ON(tt, 56.4, 56.8, 57.6, 58.0)), lbk(0.12 * ON(tt, 0.2, 0.6, 2.4, 2.9))));
  STAND(AAR, 3.75, 11.05, [3.2, 10.95], t => (t >= 0 && t < 3.0) || (t >= 52.4 && t < 59.4), 11.4,
    tt => q9ex(tt, 11, aF(0.35 * ON(tt, 2.3, 2.5, 2.9, 3.0)), aF(0.35 * ON(tt, 52.6, 52.9, 56.0, 56.5)), lean(0.1 * ON(tt, 54.6, 55.0, 55.8, 56.2)), lbk(0.1 * ON(tt, 0.2, 0.6, 2.2, 2.9))));
  // the family at the table: the mother, the father and a child (the child stands at the far side); they eat from the first picture of the table (4.9) to the end; at dusk they bow their heads
  STAND(WIV[0], FTB[0] - .62, FTB[1] + .02, [FTB[0], FTB[1]], t => t >= 3.0 && t < 62.95, 71.0,
    tt => q9ex(tt, 71, aF(0.55 * ON(tt, 5.0, 5.3, 5.9, 6.3)), aF(0.35 * ON(tt, 59.6, 60.0, 60.9, 61.2)), lean(0.12 * ON(tt, 61.3, 61.8, 62.6, 63.0)), aF(0.3 * ON(tt, 22.6, 23.0, 23.5, 23.8))));
  STAND(HB[0], FTB[0] + .62, FTB[1] - .02, [FTB[0], FTB[1]], t => t >= 3.0 && t < 62.95, 72.0,
    tt => q9ex(tt, 72, aF(0.4 * ON(tt, 5.3, 5.6, 5.9, 6.3)), aF(0.3 * ON(tt, 59.8, 60.2, 61.0, 61.4)), lean(0.1 * ON(tt, 61.4, 61.9, 62.6, 63.0))));
  STAND(KID[0], FTB[0] + .05, FTB[1] - .5, [FTB[0] + .05, FTB[1] + 1.0], t => t >= 3.0 && t < 62.95, 73.0,
    tt => q9ex(tt, 73, lean(0.2 * ON(tt, 5.4, 5.7, 5.9, 6.2)), aF(0.4 * ON(tt, 60.1, 60.4, 61.2, 61.5)), lean(0.15 * ON(tt, 61.5, 61.9, 62.6, 63.0))));
  // the man who touches the carcass (11:24): he walks to the animal (47.0-48.9), bends and reaches down (49.5-50.3), then goes apart and stands with his head bowed until evening (11:24-25)
  { const wins = [[47.0, 48.9, [[3.1, 11.05], [1.9, 11.0], [1.18, 11.0]]], [48.9, 50.6, [[1.18, 11.0]]], [50.6, 51.4, [[1.18, 11.0], [0.5, 11.7], [-0.2, 12.1]]], [51.4, 100, [[-0.2, 12.1]]]]; CHK('man', wins);
    actU(VQ[0], pth(wins), { show: t => t >= 47.0 && t < 52.5, sp: 8, ph: 41.0, face: (tt, p) => p.mv ? null : tt < 50.6 ? toP([p.x, p.z], [CARP[0], CARP[1]]) : toP([p.x, p.z], [-2.0, 12.6]),
      ex: tt => q9ex(tt, 40, lean(0.6 * ON(tt, 49.4, 49.8, 50.1, 50.6)), aR(0.9 * ON(tt, 49.4, 49.8, 50.1, 50.5)), lean(0.18 * ON(tt, 51.5, 51.9, 52.3, 52.6)), lbk(0.1 * ON(tt, 47.9, 48.3, 49.0, 49.3)))  }); }
  // ---- the people of the camp who walk in the picture of Egypt (11:45): five walk slowly near the table and the dwelling
  [[VQ[1], 74.0, [[1.6, 12.3], [2.5, 12.5], [3.4, 12.3]]], [WIV[1], 75.0, [[5.7, 12.55], [4.9, 12.85], [4.1, 12.75]]], [KID[1], 76.0, [[5.4, 12.3], [4.7, 12.6], [3.9, 12.5]]], [HB[7], 77.0, [[6.6, 10.8], [6.0, 10.6], [5.4, 10.9]]], [KID[2], 78.0, [[3.0, 10.1], [3.5, 10.3], [3.9, 10.2]]]].forEach(([f, ph, pts]) => {
    const wins = [[57.6, 62.95, pts]]; CHK('w' + ph, wins); actU(f, pth(wins), { show: t => t >= 57.6 && t < 62.95, sp: 8, ph }); });
  // ---- the animals
  const SHEEP = { 3: [[11703, .44, [0.7, 11.7], [1.5, 11.3]], [11704, .4, [1.9, 12.5], [2.6, 11.9]], [11705, .38, [0.3, 12.3], [1.1, 12.0]]] };
  const flk = [], keyz = (p0, p1, a = 6.0, b = 8.8) => pth([[0, a, [p0]], [a, b, [p0, [(p0[0] * 2 + p1[0]) / 3, (p0[1] * 2 + p1[1]) / 3 + .05], [(p0[0] + p1[0] * 2) / 3, (p0[1] + p1[1] * 2) / 3 - .05], p1]], [b, 100, [p1]]]);
  const FL = (kind, sd, sc, p0, p1, extra = {}) => { const s = mkAn(kind, sd); lvFoot(s, 'cloven'); const o = addAn(s, keyz(p0, p1), { sc, show: t => t >= 2.9 && t < 26.0, hd: null, ...extra }); flk.push(o); return o; };
  const ox1 = FL('ox', 11701, .42, [1.05, 12.15], [1.95, 11.55]), ox2 = FL('ox', 11702, .4, [1.5, 12.5], [2.4, 12.0]);
  const sh1 = FL('sh', 11703, .44, [0.7, 11.7], [1.5, 11.3]), sh2 = FL('sh', 11704, .4, [1.9, 12.6], [2.7, 11.95], { lie: t => smooth(9.0, 9.9, t) }), sh3 = FL('sh', 11705, .38, [0.3, 12.3], [1.1, 12.0]);
  const gt1 = FL('go', 11706, .42, [1.2, 11.1], [2.0, 11.7]), gt2 = FL('go', 11707, .38, [2.4, 12.3], [3.0, 11.9]);
  lvChew.push({ s: ox1.s, a0: 9.9, a1: 11.6, amp: .05, sp: 6.5, ph: 0 }, { s: sh2.s, a0: 9.9, a1: 11.6, amp: .06, sp: 7.5, ph: 1 }, { s: ox2.s, a0: 9.9, a1: 11.6, amp: .05, sp: 6.0, ph: 2 }, { s: sh1.s, a0: 9.9, a1: 11.6, amp: .05, sp: 7.0, ph: 3 });
  const cam1 = makeQuad({ rn: rng(11710), len: 1.05, h: .42, w: .3, legL: .72, legW: .07, col: '#a88458', col2: '#8a6a40', neck: [.62, .62, .12], head: [.26, .13, .12], hump: true, ears: false }); lvFoot(cam1, 'pad'); const camA = addAn(cam1, [[0, CAMLP[0], CAMLP[1], 'L']], { sc: .36, hd: Math.atan2(-1, -.25), show: t => t >= 10.8 && t < 24.0 });
  lvChew.push({ s: cam1, a0: 11.6, a1: 14.45, amp: .035, sp: 5.2, ph: 0 });
  const pig1 = mkPig(11800); lvFoot(pig1, 'cloven'); const pigA = addAn(pig1, [[0, PIGP[0], PIGP[1], 'L']], { sc: .55, hd: Math.atan2(1, -.1), show: t => t >= 17.6 && t < 24.0 });
  lvChew.push({ s: pig1, a0: 18.0, a1: 22.0, amp: .07, sp: 8.0, ph: 0 });
  const post101 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
  };
