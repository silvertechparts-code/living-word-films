  // ================================ the acts (Leviticus 7): the people of the camp. Moses at the door of the tent, to whom the LORD gave the laws (7:1, 7:38); Aaron the priest and his sons, who eat the guilt offering in a holy place (7:6) and receive the breast and the right thigh (7:31-34);
  // the giver of the thanksgiving, his wife and his child, with the loaves and the flat cakes mixed with oil (7:12-15); a second family with a vow offering and a freewill offering, what is left on the third day is burned (7:16-18); the Israelites who bring their offerings (7:38). (Cinematic interpretation: who does what, the cloths, the platters, the loaves, the oil, the meat, the fire and the way they move are not in the verses; the slaughter and the blood are not shown.)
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
  const Z7BURN = [-1.15, 10.65];   // the clean place outside the camp (data97.py)
  const aUp = k => k > .001 ? { a1x: -2.45 * k, a1z: -.2 * k } : {};      // one hand raised
  const aUpB = k => k > .001 ? { a0x: -2.4 * k, a1x: -2.4 * k, a0z: -.3 * k, a1z: .3 * k } : {};      // both hands raised
  const aLift = k => k > .001 ? { a0x: -2.0 * k, a1x: -2.0 * k, a0z: -.05 * k, a1z: .05 * k } : {};   // both arms lifted high (the platter)
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const aEat = k => k > .001 ? { a1x: -1.95 * k, a1z: .25 * k, a0x: -.5 * k } : {};   // one hand up to the mouth
  const sit = k => k > .001 ? { s: -.36 * k, lx: .05 * k } : {};          // sits down at the cloth (the figure shortens toward its feet)
  const z7G = PROPT(7001, { pants: '#e0d4b8', top: '#b08a52', skin: '#b8855a', hair: '#3a2a1a', beard: '#4a3a2a', cloth: '#d8c9a8', sash: '#6a4a2a' }, .44);          // the giver of the thanksgiving
  const z7M = PROPT(7002, { pants: '#d8d0bc', top: '#5e7e8e', skin: '#a8714a', hair: '#6a6a66', beard: '#7a7a76', cloth: '#c8d0d0', sash: '#4a5a6a' }, .44);          // the man of the vow offering and the freewill offering
  const z7WA = WIV[0], z7CA = KID[0], z7WB = WIV[1], z7CB = KID[1], z7HC = KID[2];
  const CR7 = [VQ[0], VQ[1], VQ[2], VQ[3], VQ[4], VQ[5], WIV[2], WIV[3], KID[3], KID[4], HB[0], HB[1], HB[2], HB[3]];
  // ---- the animals: the flock (east) stays; the herd is not drawn in this episode
  const AN_F = [[6.3, 11.0, 'sh', 9171, 4.2], [6.8, 11.45, 'sh', 9172, 5.0], [7.25, 10.9, 'sh', 9173, 3.4], [6.9, 11.95, 'sh', 9175, 3.9], [7.4, 11.55, 'sh', 9176, 5.4], [5.85, 11.25, 'go', 9177, 4.4], [7.3, 11.25, 'go', 9178, 3.0]];
  AN_F.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: k === 'go' ? .5 : .46, show: t => t < 62.95, hd }));
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => (t >= 1.25 && t < 2.65) || (t >= 50.85 && t < 57.1), sp: 8, ph: 9.2, face: (tt, p) => p.mv ? null : tt < 55.2 ? toP([p.x, p.z], [4.0, 8.7]) : toP([p.x, p.z], [3.8, 12.5]),
      ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, 1.7, 2.0, 2.4, 2.6)), aF(.3 * ON(tt, 51.0, 51.4, 52.8, 53.4)), aF(.3 * ON(tt, 53.5, 54.0, 55.0, 55.2)), aOne(.8 * ON(tt, 55.6, 56.0, 56.8, 57.1))) }); }
  { const wins = [[0, 100, [[3.9, 11.15]]]]; CHK('hc', wins);
    actU(z7HC, pth(wins), { show: t => (t >= 0 && t < 1.3), sp: 8, ph: 4.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [3.7, 13.4]),
      ex: tt => q9ex(tt, 4, aUp(1.0 * ON(tt, .1, .5, 1.1, 1.3))) }); }
  { const wins = [[0, 8.6, [[5.2, 12.2]]], [8.6, 10.5, [[4.6, 11.95], [3.6, 11.85]]], [10.5, 12.5, [[2.95, 11.8]]], [12.5, 13.7, [[2.3, 12.0], [2.93, 11.82]]], [13.7, 22.9, [[2.95, 11.8]]], [22.9, 24.7, [[2.5, 11.95], [1.45, 12.15]]], [24.7, 40.2, [[1.45, 12.15]]], [40.2, 42.4, [[2.95, 11.8]]], [42.4, 43.2, [[3.4, 11.55], [3.9, 11.12]]], [43.2, 100, [[3.9, 11.12]]]]; CHK('gm', wins);
    actU(z7G, pth(wins), { show: t => (t >= 8.55 && t < 24.75) || (t >= 40.15 && t < 43.85), sp: 8, ph: 7.7, face: (tt, p) => p.mv ? null : tt < 12.5 ? toP([p.x, p.z], [3.6, 13.2]) : tt < 17.0 ? toP([p.x, p.z], [3.35, 11.85]) : tt < 22.9 ? toP([p.x, p.z], [3.4, 11.9]) : tt < 42.4 ? toP([p.x, p.z], [4.0, 13.3]) : toP([p.x, p.z], [4.0, 10.58]),
      ex: tt => q9ex(tt, 7, aUpB(1.0 * ON(tt, 11.0, 11.4, 12.0, 12.4)), aE(.9 * ON(tt, 12.55, 12.8, 13.8, 14.0)), lean(.14 * ON(tt, 13.7, 13.9, 14.0, 14.3)), aF(.3 * ON(tt, 14.4, 14.8, 16.8, 17.1)), sit(ON(tt, 17.0, 17.4, 22.5, 22.9)),
        aEat(.9 * ON(tt, 19.3, 19.55, 19.9, 20.15)), aEat(.9 * ON(tt, 20.4, 20.65, 20.95, 21.2)), aEat(.9 * ON(tt, 21.0, 21.2, 21.3, 21.45)), aE(.95 * ON(tt, 42.7, 43.0, 43.6, 43.9))) }); }
  { const wins = [[0, 8.6, [[5.6, 12.3]]], [8.6, 10.5, [[5.1, 12.05], [4.1, 11.95]]], [10.5, 22.9, [[3.75, 11.8]]], [22.9, 24.7, [[3.0, 12.0], [1.95, 12.2]]], [24.7, 100, [[1.95, 12.2]]]]; CHK('wa', wins);
    actU(z7WA, pth(wins), { show: t => (t >= 8.55 && t < 24.75), sp: 8, ph: 2.2, face: (tt, p) => p.mv ? null : tt < 12.5 ? toP([p.x, p.z], [3.7, 13.2]) : tt < 22.9 ? toP([p.x, p.z], [3.4, 11.9]) : toP([p.x, p.z], [3.0, 13.2]),
      ex: tt => q9ex(tt, 2, aF(.5 * ON(tt, 10.6, 11.0, 12.1, 12.4)), aF(.3 * ON(tt, 12.6, 12.9, 14.9, 15.2)), aOne(.9 * ON(tt, 15.3, 15.6, 16.9, 17.1)), lean(.14 * ON(tt, 15.3, 15.6, 16.9, 17.1)), sit(ON(tt, 17.1, 17.5, 22.5, 22.9)),
        aEat(.9 * ON(tt, 19.45, 19.7, 20.0, 20.25)), aEat(.9 * ON(tt, 20.55, 20.8, 21.05, 21.3)), aEat(.9 * ON(tt, 21.05, 21.2, 21.3, 21.45))) }); }
  { const wins = [[0, 8.6, [[5.4, 12.5]]], [8.6, 10.5, [[4.85, 12.15], [3.85, 12.05]]], [10.5, 22.9, [[3.35, 11.47]]], [22.9, 24.7, [[2.75, 12.25], [1.7, 12.3]]], [24.7, 100, [[1.7, 12.3]]]]; CHK('ca', wins);
    actU(z7CA, pth(wins), { show: t => (t >= 8.55 && t < 24.75), sp: 8, ph: 6.1, face: (tt, p) => p.mv ? null : tt < 12.5 ? toP([p.x, p.z], [3.4, 13.2]) : tt < 22.9 ? toP([p.x, p.z], [3.4, 11.9]) : toP([p.x, p.z], [2.9, 13.2]),
      ex: tt => q9ex(tt, 6, aF(.4 * ON(tt, 10.8, 11.1, 12.1, 12.4)), aUp(.7 * ON(tt, 14.2, 14.5, 14.9, 15.2)), sit(ON(tt, 17.2, 17.6, 22.5, 22.9)), aEat(.9 * ON(tt, 19.8, 20.05, 20.3, 20.55)), aEat(.9 * ON(tt, 20.8, 21.0, 21.2, 21.4))) }); }
  { const wins = [[0, 5.35, [[4.0, 10.58]]], [5.35, 24.6, [[3.15, 9.95]]], [24.6, 38.7, [[4.0, 10.58]]], [38.7, 40.4, [[3.5, 10.4]]], [40.4, 47.5, [[4.0, 10.58]]], [47.5, 48.9, [[3.7, 10.6]]], [48.9, 100, [[4.0, 10.58]]]]; CHK('aa', wins);
    actU(AA, pth(wins), { show: t => (t >= 2.55 && t < 4.0) || (t >= 5.4 && t < 8.7) || (t >= 24.65 && t < 26.4) || (t >= 37.3 && t < 40.3) || (t >= 42.3 && t < 50.9) || (t >= 57.1 && t < 62.95), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : tt < 5 ? toP([p.x, p.z], [3.5, 13.0]) : tt < 9 ? toP([p.x, p.z], [4.0, 10.0]) : tt < 26.4 ? toP([p.x, p.z], [4.45, 10.95]) : tt < 38.7 ? toP([p.x, p.z], [3.0, 13.0]) : tt < 40.4 ? toP([p.x, p.z], [4.0, 10.15]) : tt < 47.5 ? toP([p.x, p.z], [3.9, 11.1]) : tt < 48.9 ? toP([p.x, p.z], [1.5, 10.85]) : tt < 57 ? toP([p.x, p.z], [3.4, 11.5]) : toP([p.x, p.z], [4.0, 12.5]),
      ex: tt => q9ex(tt, 31, aE(.8 * ON(tt, 2.7, 3.0, 3.8, 4.0)), aEat(.9 * ON(tt, 6.3, 6.55, 6.9, 7.15)), aEat(.9 * ON(tt, 7.55, 7.8, 8.2, 8.45)), aF(.3 * ON(tt, 24.8, 25.1, 26.0, 26.4)), aUp(1.0 * ON(tt, 37.5, 37.9, 38.5, 38.8)), aF(.5 * ON(tt, 39.0, 39.4, 40.0, 40.3)),
        aE(.95 * ON(tt, 42.7, 43.0, 45.6, 45.7)), aLift(.95 * ON(tt, 45.7, 46.2, 47.2, 47.5)), aE(.8 * ON(tt, 47.7, 47.95, 48.6, 48.9)), aF(.3 * ON(tt, 49.4, 49.8, 50.5, 50.9)), aOne(.5 * ON(tt, 57.6, 58.0, 58.6, 59.0)), aF(.3 * ON(tt, 59.3, 59.8, 62.4, 62.9))) }); }
  { const wins = [[0, 45.5, [[4.85, 9.95]]], [45.5, 57.0, [[3.6, 10.58]]], [57.0, 100, [[3.55, 10.5]]]]; CHK('sn0', wins);
    actU(SN[0], pth(wins), { show: t => (t >= 5.4 && t < 8.7) || (t >= 45.55 && t < 47.6) || (t >= 57.1 && t < 62.95), sp: 8, ph: 33.0, face: (tt, p) => p.mv ? null : tt < 9 ? toP([p.x, p.z], [4.0, 10.0]) : tt < 50 ? toP([p.x, p.z], [4.0, 9.0]) : toP([p.x, p.z], [4.0, 12.5]),
      ex: tt => q9ex(tt, 33, aEat(.9 * ON(tt, 6.5, 6.7, 7.0, 7.25)), aEat(.9 * ON(tt, 7.7, 7.95, 8.2, 8.45)), aUpB(.4 * ON(tt, 45.8, 46.2, 47.2, 47.5)), aF(.3 * ON(tt, 57.4, 57.9, 62.4, 62.9))) }); }
  { const wins = [[0, 45.5, [[4.55, 10.6]]], [45.5, 57.0, [[4.4, 10.58]]], [57.0, 100, [[4.45, 10.5]]]]; CHK('sn1', wins);
    actU(SN[1], pth(wins), { show: t => (t >= 5.4 && t < 8.7) || (t >= 45.55 && t < 47.6) || (t >= 57.1 && t < 62.95), sp: 8, ph: 34.7, face: (tt, p) => p.mv ? null : tt < 9 ? toP([p.x, p.z], [4.0, 10.0]) : tt < 50 ? toP([p.x, p.z], [4.0, 9.0]) : toP([p.x, p.z], [4.0, 12.5]),
      ex: tt => q9ex(tt, 34, aEat(.9 * ON(tt, 6.75, 6.95, 7.25, 7.5)), aEat(.9 * ON(tt, 7.95, 8.2, 8.45, 8.7)), aUpB(.4 * ON(tt, 45.8, 46.2, 47.2, 47.5)), aF(.3 * ON(tt, 57.4, 57.9, 62.4, 62.9))) }); }
  { const wins = [[0, 24.6, [[4.9, 11.35]]], [24.6, 25.2, [[4.85, 11.3], [4.45, 10.95]]], [25.2, 26.4, [[4.45, 10.95]]], [26.4, 34.3, [[0.8, 11.8]]], [34.3, 35.5, [[0.45, 11.25], [-0.65, 10.85]]], [35.5, 36.0, [[-0.65, 10.85]]], [36.0, 36.6, [[-0.65, 10.85], [-0.4, 11.0]]], [36.6, 100, [[-0.4, 11.0]]]]; CHK('m2', wins);
    actU(z7M, pth(wins), { show: t => (t >= 24.55 && t < 37.35), sp: 8, ph: 5.1, face: (tt, p) => p.mv ? null : tt < 26.4 ? toP([p.x, p.z], [4.0, 10.58]) : tt < 27.0 ? toP([p.x, p.z], [1.2, 11.5]) : tt < 34.3 ? toP([p.x, p.z], [1.25, 11.8]) : toP([p.x, p.z], [-1.15, 10.65]),
      ex: tt => q9ex(tt, 5, aUp(1.0 * ON(tt, 25.2, 25.5, 26.1, 26.4)), aE(.8 * ON(tt, 26.5, 26.7, 27.0, 27.2)), sit(ON(tt, 27.65, 28.0, 28.7, 29.0)), aEat(.9 * ON(tt, 28.05, 28.3, 28.55, 28.75)), lean(.3 * ON(tt, 29.35, 29.6, 29.9, 30.15)), aOne(.8 * ON(tt, 29.35, 29.6, 29.9, 30.15)),
        sit(ON(tt, 30.6, 30.9, 32.0, 32.3)), lean(.25 * ON(tt, 30.9, 31.05, 31.2, 31.4)), aOne(.7 * ON(tt, 30.9, 31.05, 31.2, 31.4)), aEat(.9 * ON(tt, 31.55, 31.8, 32.05, 32.25)), lean(.18 * ON(tt, 32.6, 33.0, 33.8, 34.2)), aOne(.6 * ON(tt, 32.6, 33.0, 33.8, 34.2)),
        aE(.7 * ON(tt, 34.35, 34.5, 35.0, 35.2)), lean(.2 * ON(tt, 35.05, 35.25, 35.5, 35.8)), aOne(.9 * ON(tt, 35.05, 35.25, 35.5, 35.8)), aO(.75 * ON(tt, 35.9, 36.3, 37.0, 37.3))) }); }
  { const wins = [[0, 100, [[1.6, 11.8]]]]; CHK('wb', wins);
    actU(z7WB, pth(wins), { show: t => (t >= 26.3 && t < 34.3), sp: 8, ph: 2.9, face: (tt, p) => p.mv ? null : tt < 27.0 ? toP([p.x, p.z], [1.2, 11.5]) : toP([p.x, p.z], [1.15, 11.8]),
      ex: tt => q9ex(tt, 8, aF(.4 * ON(tt, 26.5, 26.8, 27.4, 27.6)), sit(ON(tt, 27.65, 28.0, 28.7, 29.0)), aEat(.9 * ON(tt, 28.2, 28.4, 28.65, 28.8)), sit(ON(tt, 30.6, 30.9, 32.0, 32.3)), aEat(.9 * ON(tt, 31.9, 32.0, 32.1, 32.25))) }); }
  { const wins = [[0, 100, [[1.2, 11.47]]]]; CHK('cb', wins);
    actU(z7CB, pth(wins), { show: t => (t >= 26.3 && t < 34.3), sp: 8, ph: 6.6, face: (tt, p) => p.mv ? null : tt < 27.0 ? toP([p.x, p.z], [.9, 11.8]) : toP([p.x, p.z], [1.2, 12.2]),
      ex: tt => q9ex(tt, 3, aOne(.8 * ON(tt, 26.9, 27.1, 27.5, 27.6)), sit(ON(tt, 27.7, 28.0, 28.7, 29.0)), aEat(.9 * ON(tt, 28.3, 28.5, 28.7, 28.85)), sit(ON(tt, 30.6, 30.9, 32.0, 32.3))) }); }
  { const wins = [[0, 47.5, [[2.9, 10.85]]], [47.5, 48.9, [[2.9, 10.85]]], [48.9, 53.4, [[2.5, 11.25]]], [53.4, 55.2, [[0.8999999999999999, 11.45], [2.5, 11.25]]], [55.2, 57.1, [[2.5, 11.25]]], [57.1, 57.4, [[2.5, 11.25]]], [57.4, 58.7, [[2.5, 11.25], [2.75, 11.35]]], [58.7, 100, [[2.75, 11.35]]]]; CHK('cr0', wins);
    actU(VQ[0], pth(wins), { show: t => (t >= 47.5 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 41.0, face: (tt, p) => p.mv ? null : tt < 49 ? toP([p.x, p.z], [3.7, 10.6]) : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 40, aE(.8 * ON(tt, 47.55, 47.85, 48.6, 48.9)), aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.1, 57.4, 100, 101))) }); }
  { const wins = [[0, 47.5, [[2.5, 10.85]]], [47.5, 48.9, [[2.5, 10.85]]], [48.9, 53.4, [[3.0, 11.25]]], [53.4, 55.2, [[1.4, 11.45], [3.0, 11.25]]], [55.2, 57.1, [[3.0, 11.25]]], [57.1, 57.42, [[3.0, 11.25]]], [57.42, 58.7, [[3.0, 11.25], [3.0, 10.95]]], [58.7, 100, [[3.0, 10.95]]]]; CHK('cr1', wins);
    actU(VQ[1], pth(wins), { show: t => (t >= 47.5 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 41.9, face: (tt, p) => p.mv ? null : tt < 49 ? toP([p.x, p.z], [3.7, 10.6]) : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 41, aE(.8 * ON(tt, 47.55, 47.85, 48.6, 48.9)), aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.120000000000005, 57.42, 100, 101))) }); }
  { const wins = [[0, 47.5, [[2.1, 10.85]]], [47.5, 48.9, [[2.1, 10.85]]], [48.9, 53.4, [[3.5, 11.25]]], [53.4, 55.2, [[1.9, 11.45], [3.5, 11.25]]], [55.2, 57.1, [[3.5, 11.25]]], [57.1, 57.44, [[3.5, 11.25]]], [57.44, 58.7, [[3.5, 11.25], [3.5, 11.0]]], [58.7, 100, [[3.5, 11.0]]]]; CHK('cr2', wins);
    actU(VQ[2], pth(wins), { show: t => (t >= 47.5 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 42.8, face: (tt, p) => p.mv ? null : tt < 49 ? toP([p.x, p.z], [3.7, 10.6]) : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 42, aE(.8 * ON(tt, 47.55, 47.85, 48.6, 48.9)), aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.14, 57.44, 100, 101))) }); }
  { const wins = [[0, 47.5, [[1.7, 10.85]]], [47.5, 48.9, [[1.7, 10.85]]], [48.9, 53.4, [[4.0, 11.25]]], [53.4, 55.2, [[2.4, 11.45], [4.0, 11.25]]], [55.2, 57.1, [[4.0, 11.25]]], [57.1, 57.46, [[4.0, 11.25]]], [57.46, 58.7, [[4.0, 11.25], [4.5, 11.0]]], [58.7, 100, [[4.5, 11.0]]]]; CHK('cr3', wins);
    actU(VQ[3], pth(wins), { show: t => (t >= 47.5 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 43.7, face: (tt, p) => p.mv ? null : tt < 49 ? toP([p.x, p.z], [3.7, 10.6]) : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 43, aE(.8 * ON(tt, 47.55, 47.85, 48.6, 48.9)), aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.160000000000004, 57.46, 100, 101))) }); }
  { const wins = [[0, 47.5, [[1.3, 10.85]]], [47.5, 48.9, [[1.3, 10.85]]], [48.9, 53.4, [[4.5, 11.25]]], [53.4, 55.2, [[2.9, 11.45], [4.5, 11.25]]], [55.2, 57.1, [[4.5, 11.25]]], [57.1, 57.48, [[4.5, 11.25]]], [57.48, 58.7, [[4.5, 11.25], [5.0, 10.95]]], [58.7, 100, [[5.0, 10.95]]]]; CHK('cr4', wins);
    actU(VQ[4], pth(wins), { show: t => (t >= 47.5 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 44.6, face: (tt, p) => p.mv ? null : tt < 49 ? toP([p.x, p.z], [3.7, 10.6]) : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 44, aE(.8 * ON(tt, 47.55, 47.85, 48.6, 48.9)), aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.18, 57.48, 100, 101))) }); }
  { const wins = [[0, 47.5, [[0.9, 10.85]]], [47.5, 48.9, [[0.9, 10.85]]], [48.9, 53.4, [[5.0, 11.25]]], [53.4, 55.2, [[3.4, 11.45], [5.0, 11.25]]], [55.2, 57.1, [[5.0, 11.25]]], [57.1, 57.5, [[5.0, 11.25]]], [57.5, 58.7, [[5.0, 11.25], [5.25, 11.3]]], [58.7, 100, [[5.25, 11.3]]]]; CHK('cr5', wins);
    actU(VQ[5], pth(wins), { show: t => (t >= 47.5 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 45.5, face: (tt, p) => p.mv ? null : tt < 49 ? toP([p.x, p.z], [3.7, 10.6]) : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 45, aE(.8 * ON(tt, 47.55, 47.85, 48.6, 48.9)), aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.2, 57.5, 100, 101))) }); }
  { const wins = [[0, 53.4, [[2.75, 11.7]]], [53.4, 55.2, [[1.15, 11.899999999999999], [2.75, 11.7]]], [55.2, 57.1, [[2.75, 11.7]]], [57.1, 57.519999999999996, [[2.75, 11.7]]], [57.519999999999996, 58.7, [[2.75, 11.7], [3.25, 11.4]]], [58.7, 100, [[3.25, 11.4]]]]; CHK('cr6', wins);
    actU(WIV[2], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 46.4, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 46, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.22, 57.519999999999996, 100, 101))) }); }
  { const wins = [[0, 53.4, [[3.65, 11.7]]], [53.4, 55.2, [[2.05, 11.899999999999999], [3.65, 11.7]]], [55.2, 57.1, [[3.65, 11.7]]], [57.1, 57.54, [[3.65, 11.7]]], [57.54, 58.7, [[3.65, 11.7], [4.75, 11.4]]], [58.7, 100, [[4.75, 11.4]]]]; CHK('cr7', wins);
    actU(WIV[3], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 47.3, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 47, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aE(.8 * ON(tt, 57.24, 57.54, 100, 101))) }); }
  { const wins = [[0, 53.4, [[3.2, 11.7]]], [53.4, 55.2, [[1.6, 11.899999999999999], [3.2, 11.7]]], [55.2, 57.1, [[3.2, 11.7]]], [57.1, 58.9, [[3.2, 11.7], [2.4, 11.9]]], [58.9, 100, [[2.4, 11.9]]]]; CHK('cr8', wins);
    actU(KID[3], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 48.2, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 48, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aF(.3 * ON(tt, 59.2, 59.8, 62.4, 62.9))) }); }
  { const wins = [[0, 53.4, [[4.1, 11.7]]], [53.4, 55.2, [[2.4999999999999996, 11.899999999999999], [4.1, 11.7]]], [55.2, 57.1, [[4.1, 11.7]]], [57.1, 58.9, [[4.1, 11.7], [5.3, 11.85]]], [58.9, 100, [[5.3, 11.85]]]]; CHK('cr9', wins);
    actU(KID[4], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 49.1, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 49, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aF(.3 * ON(tt, 59.2, 59.8, 62.4, 62.9))) }); }
  { const wins = [[0, 53.4, [[5.45, 11.25]]], [53.4, 55.2, [[3.85, 11.45], [5.45, 11.25]]], [55.2, 57.1, [[5.45, 11.25]]], [57.1, 58.9, [[5.45, 11.25], [3.1, 12.0]]], [58.9, 100, [[3.1, 12.0]]]]; CHK('cr10', wins);
    actU(HB[0], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 50.0, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 50, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aF(.3 * ON(tt, 59.2, 59.8, 62.4, 62.9))) }); }
  { const wins = [[0, 53.4, [[4.55, 11.7]]], [53.4, 55.2, [[2.9499999999999997, 11.899999999999999], [4.55, 11.7]]], [55.2, 57.1, [[4.55, 11.7]]], [57.1, 58.9, [[4.55, 11.7], [3.75, 12.05]]], [58.9, 100, [[3.75, 12.05]]]]; CHK('cr11', wins);
    actU(HB[1], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 50.9, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 51, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aF(.3 * ON(tt, 59.2, 59.8, 62.4, 62.9))) }); }
  { const wins = [[0, 53.4, [[5.0, 11.7]]], [53.4, 55.2, [[3.4, 11.899999999999999], [5.0, 11.7]]], [55.2, 57.1, [[5.0, 11.7]]], [57.1, 58.9, [[5.0, 11.7], [4.4, 12.05]]], [58.9, 100, [[4.4, 12.05]]]]; CHK('cr12', wins);
    actU(HB[2], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 51.8, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 52, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aF(.3 * ON(tt, 59.2, 59.8, 62.4, 62.9))) }); }
  { const wins = [[0, 53.4, [[5.4, 11.7]]], [53.4, 55.2, [[3.8000000000000003, 11.899999999999999], [5.4, 11.7]]], [55.2, 57.1, [[5.4, 11.7]]], [57.1, 58.9, [[5.4, 11.7], [4.95, 11.95]]], [58.9, 100, [[4.95, 11.95]]]]; CHK('cr13', wins);
    actU(HB[3], pth(wins), { show: t => (t >= 48.95 && t < 50.9) || (t >= 53.45 && t < 62.95), sp: 8, ph: 52.7, face: (tt, p) => p.mv ? null : tt < 53.4 ? toP([p.x, p.z], [4.0, 10.4]) : tt < 57.1 ? toP([p.x, p.z], [3.8, 9.4]) : toP([p.x, p.z], [4.0, 10.3]),
      ex: tt => q9ex(tt, 53, aF(.25 * ON(tt, 49.3, 49.7, 50.5, 50.9)), aF(.25 * ON(tt, 55.4, 55.8, 56.8, 57.1)), aF(.3 * ON(tt, 59.2, 59.8, 62.4, 62.9))) }); }
  const hpos = (m, f, i, dy = 0, dx = 0) => { const h = handW(f, i); m.position.set(h.x + dx, h.y + dy, h.z); m.quaternion.identity(); m.visible = true; };
  const CLA = [3.35, 11.8], CLB = [1.2, 11.8], CLH = .006;      // the cloths: the platters and the loaves stand on them
  const post97 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qBw3.forEach(m => { m.visible = false; }); qDrp.forEach(d => { d.visible = false; }); qPl.visible = false;
    qRope.forEach(m => { m.visible = false; });
    const cy = (c) => gAt(c[0], c[1]) + CLH;
    // the loaf of the hook: held up by the child (0-1.3)
    { const on = z7HC.group.visible && t < 1.3; qHK.visible = on; if (on) hpos(qHK, z7HC, 1, .03); }
    // the cloths: the first family (12.4-22.95 and 40.2-42.45), the second family (26.3-34.3)
    { const a = (t >= 12.4 && t < 22.95) || (t >= 40.2 && t < 42.45), b = t >= 26.3 && t < 34.3; qClo[0].visible = a; qClo[1].visible = b;
      if (a) qClo[0].position.set(CLA[0], cy(CLA) - .0, CLA[1]); if (b) qClo[1].position.set(CLB[0], cy(CLB) - .0, CLB[1]); }
    // the tray of the loaves: in the hands of the giver (12.55-13.95), on the cloth (13.95-22.95, 40.2-42.45)
    { const hand = z7G.group.visible && t >= 12.55 && t < 13.95, cl = (t >= 13.95 && t < 22.95) || (t >= 40.2 && t < 42.45); qTr.visible = hand || cl;
      if (hand) { const m = midH(z7G); qTr.position.set(m.x, m.y - .0, m.z); qTr.rotation.set(0, 0, 0); qTr.scale.setScalar(1); }
      else if (cl) { qTr.position.set(CLA[0] - .23, cy(CLA), CLA[1]); qTr.rotation.set(0, 0, 0); qTr.scale.setScalar(t < 14.2 ? qn(smooth(13.95, 14.15, t) * qPop(t, 13.95, .25)) : 1); } }
    // the flat cakes on the cloth (14.1-22.95, 40.2-42.45) and the jar of oil: in the hand of the wife while she pours (15.3-17.0), on the cloth after
    { const on = (t >= 14.1 && t < 22.95) || (t >= 40.2 && t < 42.45); qCk.visible = on; if (on) { qCk.position.set(CLA[0] + .2, cy(CLA), CLA[1] + .02); qCk.scale.setScalar(t < 14.4 ? qn(smooth(14.1, 14.3, t) * qPop(t, 14.1, .25)) : 1); }
      const pour = z7WA.group.visible && t >= 15.3 && t < 17.0, rest = t >= 17.0 && t < 22.95; qOil.visible = pour || rest; qOil.rotation.set(0, 0, 0);
      if (pour) { hpos(qOil, z7WA, 1, .02); qOil.rotation.set(0, 0, .75 * ON(t, 15.3, 15.65, 16.8, 17.0)); } else if (rest) qOil.position.set(CLA[0] + .32, cy(CLA), CLA[1] - .12);
      const sp = new THREE.Vector3(qOil.position.x - .02, qOil.position.y + .045, qOil.position.z), ep = new THREE.Vector3(CLA[0] + .2, cy(CLA) + .01, CLA[1] + .02);
      ropeTo(qOS, sp, ep, pour && t >= 15.6 && t < 16.9); }
    // the platter of the first family: the meat (17.1-22.95); the pieces are taken one by one (7:15), the platter is empty at the end
    { const on = t >= 17.1 && t < 22.95, g0 = qMP[0], tk = [17.9, 18.3, 18.7, 20.4, 21.0];
      const aa = AA.group.visible && t >= 2.7 && t < 4.0;      // the portions of the guilt offering in Aaron's hands (2.7-4.0)
      g0.visible = on || aa;
      if (on) { g0.position.set(CLA[0] - .03, cy(CLA), CLA[1] + .07); g0.scale.setScalar(qn(smooth(17.1, 17.35, t) * qPop(t, 17.1, .3))); g0.userData.pc.forEach((m, k) => { m.visible = t < tk[k]; }); }
      else if (aa) { const m = midH(AA); g0.position.set(m.x, m.y, m.z); g0.scale.setScalar(qn(smooth(2.7, 2.95, t))); g0.userData.pc.forEach(p => { p.visible = true; }); } }
    // the pieces of meat in the hands: the priests (5.7-8.55), the first family (17.9-21.45), the second family (27.95-28.85, 31.4-32.25), the man who carries the last piece (34.3-35.2)
    { qMt.forEach(m => { m.visible = false; m.scale.setScalar(1); });
      [[0, AA, 5.7, 8.55], [1, SN[0], 5.9, 8.55], [2, SN[1], 6.1, 8.55], [0, z7G, 17.9, 21.45], [1, z7WA, 18.3, 21.45], [2, z7CA, 18.7, 21.45], [0, z7M, 27.95, 28.85], [1, z7WB, 28.25, 28.85], [2, z7CB, 28.55, 28.85], [0, z7M, 31.4, 32.25], [0, z7M, 34.3, 35.2]]
        .forEach(([k, f, a, b]) => { if (f.group.visible && t >= a && t < b) hpos(qMt[k], f, 1, .0); });
      if (t >= 35.2 && t < 36.2) { const y = gAt(Z7BURN[0], Z7BURN[1]); qMt[0].visible = true; qMt[0].position.set(Z7BURN[0] + .01, y + .06, Z7BURN[1]); qMt[0].scale.setScalar(qn(1 - smooth(35.7, 36.2, t))); } }
    // the platter of the second family on its cloth (27.55-29.65, 31.05-34.3); the small piece left on the third day is the last one; the cover over it at dusk and in the night (29.65-31.05)
    { const pc = t >= 27.55 && t < 34.3, cov = t >= 29.65 && t < 31.05, g1 = qMP[1], tk = [27.95, 28.25, 28.55, 31.3, 9999], py = cy(CLB), px = CLB[0] - .02, pz = CLB[1] + .08;
      g1.visible = pc && !cov; qCv.visible = cov;
      if (g1.visible) { g1.position.set(px, py, pz); g1.scale.setScalar(qn(smooth(27.55, 27.8, t) * qPop(t, 27.55, .3))); g1.userData.pc.forEach((m, k) => { m.visible = t < tk[k]; if (k === 4) m.scale.setScalar(.8); }); }
      if (cov) { qCv.position.set(px, py, pz); qCvD.visible = true; qCvD.scale.setScalar(qn(smooth(29.65, 29.95, t) * qPop(t, 29.65, .3))); }
      // the two loaves on the cloth until they are eaten
      [10, 11].forEach((k, j) => { const on = t >= 27.55 && t < 32.3; qHL[k].visible = on; if (on) qHL[k].position.set(CLB[0] - .26 + .5 * j, py + .012, CLB[1] - .1); }); }
    // the loaf that the man gives to his child: in his hands (26.5-27.05), in the hands of the child (27.05-28.85)
    { const a = z7M.group.visible && t >= 26.5 && t < 27.05, b = z7CB.group.visible && t >= 27.05 && t < 28.85; qHL[0].visible = a || b; if (a) { const m = midH(z7M); qHL[0].position.set(m.x, m.y, m.z); } else if (b) hpos(qHL[0], z7CB, 1, .01); }
    // the platters of the breast and the right thigh: Aaron's (42.4-47.4; first in the hands of the giver), the six of the line (47.55-48.9)
    { const g = z7G.group.visible && t >= 42.4 && t < 43.5, a = AA.group.visible && t >= 43.5 && t < 47.4; qBTs[0].visible = g || a;
      if (g || a) { const m = midH(g ? z7G : AA); qBTs[0].position.set(m.x, m.y - .0, m.z); qBTs[0].scale.setScalar(t >= 47.0 ? qn(1 - smooth(47.0, 47.4, t)) : 1); }
      for (let k = 0; k < 6; k++) { const f = CR7[k], on = f.group.visible && t >= 47.55 && t < 48.9; qBTs[k + 1].visible = on; if (on) { const m = midH(f); qBTs[k + 1].position.set(m.x, m.y, m.z); } }
      qBTs[7].visible = false; }
    // the loaves that the Israelites bring (57.2-62.9): eight, in the hands of the first eight
    for (let k = 0; k < 8; k++) { const f = CR7[k], on = f.group.visible && t >= 57.2; qHL[2 + k].visible = on; if (on) { const m = midH(f); qHL[2 + k].position.set(m.x, m.y + .0, m.z); } }
    [12, 13].forEach(k => { qHL[k].visible = false; });
    // the fire at the clean place (7:17): the pit, the flames, the glow, the smoke (34.2-37.8)
    { const on = t >= 34.2 && t < 37.5, y = gAt(Z7BURN[0], Z7BURN[1]), u = smooth(34.5, 35.2, t) * (1 - smooth(37.0, 37.8, t));
      qPit.visible = on; if (on) qPit.position.set(Z7BURN[0], y, Z7BURN[1]);
      qBF.visible = u > .01; qBPool.visible = u > .01; qBFg.forEach(sp => qSet(sp, 0));
      if (u > .01) { qBF.position.set(Z7BURN[0], y + .03, Z7BURN[1]);
        qBFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * f2 * (d.y > .1 ? .8 : 1);
          m.scale.set(d.s * f1 * qn(u), qn(sy * u), d.s * f1 * qn(u)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * u * .8, k % 2 ? .04 : -.03); });
        qBFg.forEach((sp, k) => { sp.position.set(Z7BURN[0], y + .12 + .05 * k, Z7BURN[1]); qSet(sp, u * (.34 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .5 : 1)); });
        qBPool.position.set(Z7BURN[0], y + .012, Z7BURN[1]); qBPool.material.opacity = .3 * u;
        fireL.position.set(Z7BURN[0] + .1, y + .5, Z7BURN[1] + .2); fireL.color.setRGB(1, .62, .3); fireL.intensity = Math.max(fireL.intensity, 1.6 * u * (.94 + .06 * Math.sin(t * 7.3))); }
      qBSm.forEach((o, k) => { const q = ((t * .25 + o.ph) % 1 + 1) % 1; o.m.visible = u > .02; o.m.position.set(Z7BURN[0] + .05 * q + .04 * Math.sin(o.a + t * .7 + q * 4), y + .12 + .9 * q, Z7BURN[1]); o.m.scale.setScalar(.03 + .06 * q); o.m.material.opacity = .5 * u * Math.sin(Math.PI * q); }); }
    // the moon over the family that goes home in the night (22.9-24.7)
    { const mk = ON(t, 22.6, 22.95, 24.5, 24.9), cam = CAMREF, cp = cam && cam.position, on = !!cp && mk > .01 && SID in MOOND; moonM.visible = moonG.visible = on; crescM.visible = crescG.visible = false;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[SID], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
    // the fat on the altar fire (7:23-25): three pieces (38.95-40.4)
    { qAFp.forEach((m, k) => { const u = smooth(38.95 + .15 * k, 39.4 + .15 * k, t) * (1 - smooth(40.2 + .1 * k, 41.0 + .1 * k, t)); m.visible = u > .01; m.scale.setScalar(qn(u * qPop(t, 38.95 + .15 * k, .4))); }); }
  };
