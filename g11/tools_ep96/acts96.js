  // ================================ the acts (Leviticus 6): the people of the camp. Moses, to whom the LORD speaks (6:1); the man who wrongs his neighbor (6:2-3) and the neighbor; Aaron the priest, who makes atonement (6:7) and who eats the grain offering with his sons (6:16);
  // the priest in linen garments who takes up the ashes (6:10), the same priest in plain garments who carries them out of the camp (6:11), the priest who adds wood every morning (6:12). (Cinematic interpretation: who does what, the purse, the bundle, the sack, the coins, the stone, the pan, the mound, the logs and the loaves and the way they move are not in the verses; the slaughter is not shown.)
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
  const Z6PU1 = [5.0, 12.4], Z6PU2 = [2.78, 12.52], Z6STONE = [5.05, 10.55], Z6CLEAN = [-1.15, 10.65];   // the stations of the yard (data96.py)
  const HIDE_H = false;
  const aUp = k => k > .001 ? { a1x: -2.45 * k, a1z: -.2 * k } : {};      // one hand raised
  const lean = k => k > .001 ? { lx: k } : {};                           // the body bows forward
  const aEat = k => k > .001 ? { a1x: -1.95 * k, a1z: .25 * k, a0x: -.5 * k } : {};   // one hand up to the mouth
  const z6X = PROPT(6001, { pants: '#e0d4b8', top: '#9a7a52', skin: '#b8855a', hair: '#3a2a1a', beard: '#4a3a2a', cloth: '#d8c9a8', sash: '#6a4a2a' }, .44);          // the man who wrongs his neighbor, who gives back and brings the ram
  const z6N = PROPT(6002, { pants: '#d8d0bc', top: '#5e7e8e', skin: '#a8714a', hair: '#8a8a86', beard: '#9a9892', cloth: '#c8d0d0', sash: '#4a5a6a' }, .44);            // the neighbor
  const z6PL = PROPT(6003, { pants: '#f4efe2', top: '#f6f1e4', skin: '#b08058', hair: '#2a2018', beard: '#3a2c20', cloth: null, sash: '#d8cfb4' }, .44);                 // the priest in linen garments (6:10, 6:12)
  const z6PC = PROPT(6004, { pants: '#7a6a52', top: '#8a7a60', skin: '#b08058', hair: '#2a2018', beard: '#3a2c20', cloth: null, sash: '#5a4a32' }, .44);                 // the priest in plain garments who carries the ashes out (6:11)
  const z6Ram = sd => { const s = makeQuad({ rn: rng(sd), len: .54, h: .27, w: .21, legL: .2, legW: .045, col: '#eee7d6', col2: '#d6ccb4', neck: [.13, .9, .095], head: [.17, .11, .1], ears: false, legCol: '#3a2e26' });
    const hx = .314, hy = .5, b = new GB(rng(sd + 1)), N = 9;
    for (const sg of [-1, 1]) for (let i = 0; i < N; i++) { const f = k => { const u = k / N, ph = u * 4.2, r = .05 * (1 - .22 * u); return [hx - .02 - r * Math.sin(ph), hy + .03 + r * (1 - Math.cos(ph)), sg * (.07 + .02 * u)]; }; const p = f(i), q = f(i + 1);
      const L = Math.hypot(q[0] - p[0], q[1] - p[1]) * 1.15, w = .03 * (1 - .5 * i / N); b.box(i > N - 3 ? '#8a7a58' : '#c8b88c', [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, p[2]], [L, w, w], [0, 0, Math.atan2(q[1] - p[1], q[0] - p[0])], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; s.group.add(m); return s; };
  // ---- the animals: the herd (west), the flock (east); the ram of the guilt offering (6:6)
  const AN_H = [[1.55, 11.05, 'ox', 9161, 2.2], [2.0, 11.75, 'ox', 9162, 1.1], [1.3, 10.45, 'ox', 9163, 3.6], [1.2, 11.55, 'ox', 9164, .4]];
  AN_H.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: .55, show: t => t < 62.95 && !HIDE_H, hd }));
  const AN_F = [[6.3, 11.0, 'sh', 9171, 4.2], [6.8, 11.45, 'sh', 9172, 5.0], [7.25, 10.9, 'sh', 9173, 3.4], [6.9, 11.95, 'sh', 9175, 3.9], [7.4, 11.55, 'sh', 9176, 5.4], [5.85, 11.25, 'go', 9177, 4.4], [7.3, 11.25, 'go', 9178, 3.0]];
  AN_F.forEach(([x, z, k, sd, hd]) => addAn(mkAn(k, sd), [[0, x, z, 'L']], { sc: k === 'go' ? .5 : .46, show: t => t < 62.95, hd }));
  const z6R = addAn(z6Ram(9151), [[0, 7.4, 12.9, 'L'], [19.1, 6.55, 12.55, 'L'], [21.0, 5.25, 11.25, 'L'], [22.5, 5.25, 11.25, 'L'], [24.0, 4.95, 10.8, 'L'], [100, 4.95, 10.8, 'L']], { sc: .56, show: t => t >= 19.0 && t < 28.2 });
  // ---- Moses: at the door of the tent while the LORD speaks to him (0-2.8)
  { const wins = [[0, 100, [[3.78, 9.42]]]]; CHK('mo', wins);
    actU(MO, pth(wins), { show: t => t < 2.8, sp: 8, ph: 9.2, face: (tt, p) => toP([p.x, p.z], [4.0, 8.7]), ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.4, 2.2, 2.7))) }); }
  // ---- the man who wrongs his neighbor (6:2-5): he crosses the yard with a bundle (0-2.5), stands before the neighbor and turns away (2.5-4.4), keeps what was left in his care (4.4-6.0), takes a purse from the ground (6.0-7.2), pulls at a sack (7.2-9.0),
  // swears with a raised hand while the other hand holds a found purse behind his back (9.0-10.9), picks up the purse (10.9-12.4), stands alone with it (12.4-14.2), gives back what he took (14.2-16.0), adds a fifth (16.0-17.4), bows (17.4-19.1),
  // leads the ram to the altar (19.1-24.0) and bows while the priest makes atonement (24.2-26.6)
  { const wins = [[0, 1.3, [[6.9, 12.6], [5.7, 12.3]]], [1.3, 2.5, [[5.1, 12.2], [4.4, 11.9]]], [2.5, 6.0, [[4.4, 11.9]]], [6.0, 7.2, [[4.3, 12.5], [4.85, 12.45]]], [7.2, 9.0, [[4.25, 12.4]]], [9.0, 10.9, [[4.4, 11.9]]], [10.9, 12.4, [[3.35, 12.3], [2.82, 12.5]]], [12.4, 14.2, [[2.85, 12.5]]],
      [14.2, 16.0, [[4.3, 11.9], [4.1, 11.9]]], [16.0, 19.1, [[4.1, 11.9]]], [19.1, 21.0, [[5.95, 12.25], [4.7, 11.0]]], [21.0, 22.5, [[4.7, 11.0], [4.65, 10.98]]], [22.5, 24.0, [[4.65, 10.98], [4.45, 10.95]]], [24.0, 100, [[4.45, 10.95]]]]; CHK('x', wins);
    actU(z6X, pth(wins), { show: t => t < 28.2, sp: 8, ph: 3.3, face: (tt, p) => p.mv ? null : tt < 3.0 ? toP([p.x, p.z], [3.5, 11.9]) : tt < 6.0 ? toP([p.x, p.z], [5.4, 13.6]) : tt < 7.2 ? toP([p.x, p.z], Z6PU1) : tt < 9.0 ? toP([p.x, p.z], [3.6, 12.4]) : tt < 10.9 ? toP([p.x, p.z], [3.5, 11.9]) : tt < 12.4 ? toP([p.x, p.z], Z6PU2) : tt < 14.2 ? toP([p.x, p.z], [2.9, 13.8]) : tt < 19.1 ? toP([p.x, p.z], [3.5, 11.9]) : tt < 24.0 ? toP([p.x, p.z], [4.95, 10.8]) : toP([p.x, p.z], [4.0, 10.58]),
      ex: tt => q9ex(tt, 3, aE(.55 * ON(tt, -.5, .2, 2.3, 2.6)), aF(.7 * ON(tt, 2.5, 3.0, 4.3, 4.6)), aF(.8 * ON(tt, 4.4, 4.7, 5.9, 6.0)), lean(.32 * ON(tt, 6.3, 6.7, 6.95, 7.15)), aD(.8 * ON(tt, 6.45, 6.75, 6.95, 7.1)), aE(.95 * ON(tt, 7.1, 7.4, 8.8, 9.0)), lean(.1 * ON(tt, 7.6, 7.9, 8.1, 8.4)) , aUp(1.0 * ON(tt, 9.45, 9.85, 10.55, 10.9)),
        lean(.36 * ON(tt, 11.0, 11.4, 11.85, 12.3)), aD(.75 * ON(tt, 11.1, 11.45, 11.75, 12.1)), lean(.3 * ON(tt, 12.5, 13.0, 14.0, 14.3)), lean(.14 * ON(tt, 14.3, 14.6, 15.0, 15.4)), aE(.95 * ON(tt, 14.3, 14.7, 15.1, 15.4)), aOne(.7 * ON(tt, 16.2, 16.5, 16.9, 17.2)), lean(.42 * ON(tt, 17.6, 18.2, 18.9, 19.2)), aF(.7 * ON(tt, 17.6, 18.2, 18.9, 19.2)),
        aOne(.4 * ON(tt, 19.3, 19.7, 23.6, 24.0)), lean(.36 * ON(tt, 24.3, 24.8, 26.2, 26.9)), aF(.5 * ON(tt, 24.3, 24.8, 26.2, 26.9))) }); }
  // ---- the neighbor: he stands before the man (2.5-6.0), has his back turned to the purse (6.0-7.2), pulls at the sack (7.2-9.0), hears the oath (9.0-10.9), takes back what was his (14.2-19.1) and comes to stand beside the man who is forgiven (26.0-28.2)
  { const wins = [[0, 2.5, [[3.5, 11.9]]], [2.5, 6.0, [[3.5, 11.9]]], [6.0, 7.2, [[5.55, 12.3]]], [7.2, 9.0, [[3.65, 12.4]]], [9.0, 14.2, [[3.5, 11.9]]], [14.2, 19.1, [[3.5, 11.9]]], [19.1, 26.0, [[5.6, 11.7]]], [26.0, 26.9, [[5.6, 11.7], [4.95, 11.35]]], [26.9, 100, [[4.95, 11.35]]]]; CHK('n', wins);
    actU(z6N, pth(wins), { show: t => (t >= 2.4 && t < 10.95) || (t >= 14.1 && t < 19.2) || (t >= 26.0 && t < 28.2), sp: 8, ph: 5.1, face: (tt, p) => p.mv ? null : tt < 6.0 ? toP([p.x, p.z], [4.4, 11.9]) : tt < 7.2 ? toP([p.x, p.z], [7.0, 12.3]) : tt < 9.0 ? toP([p.x, p.z], [4.25, 12.4]) : tt < 19.2 ? toP([p.x, p.z], [4.3, 11.9]) : toP([p.x, p.z], [4.45, 10.95]),
      ex: tt => q9ex(tt, 5, aO(.7 * ON(tt, 4.5, 4.9, 5.9, 6.0)), aE(.95 * ON(tt, 7.1, 7.4, 8.8, 9.0)), aO(.35 * ON(tt, 9.5, 9.9, 10.6, 10.9)), aE(.8 * ON(tt, 14.6, 14.9, 15.8, 16.0)), aE(.6 * ON(tt, 15.95, 16.15, 18.9, 19.2)), aOne(.5 * ON(tt, 26.9, 27.2, 27.9, 28.2))) }); }
  // ---- Aaron the priest: he stands at the altar (22.4-28.2), his hand is raised over the man who bows (24.3-26.3); in the holy place he eats the grain offering with his sons (57.3-62.95)
  { const wins = [[0, 57.2, [[4.0, 10.58]]], [57.2, 57.25, [[4.0, 10.58], [3.15, 9.95]]], [57.25, 100, [[3.15, 9.95]]]]; CHK('aa', wins);
    actU(AA, pth(wins), { show: t => (t >= 22.4 && t < 28.2) || (t >= 57.2 && t < 62.95), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : tt < 30 ? toP([p.x, p.z], [4.45, 10.95]) : toP([p.x, p.z], [4.0, 9.8]),
      ex: tt => q9ex(tt, 31, aF(.3 * ON(tt, 22.5, 23.0, 24.2, 24.4)), aUp(1.0 * ON(tt, 24.3, 24.7, 25.9, 26.3)), aEat(.9 * ON(tt, 57.6, 58.0, 58.5, 58.9)), aF(.3 * ON(tt, 59.0, 59.6, 62.4, 62.9))) }); }
  // ---- the sons of Aaron, who eat with him (57.3-62.95)
  [[SN[0], 5838, [4.85, 9.95]], [SN[1], 5839, [4.55, 10.6]]].forEach(([f, sd, p], k) => { const wins = [[0, 100, [p]]]; CHK('sn' + k, wins);
    actU(f, pth(wins), { show: t => t >= 57.2 && t < 62.95, sp: 8, ph: 33.0 + k * 1.7, face: (tt, q) => toP([q.x, q.z], k ? [3.15, 9.95] : [3.15, 9.95]), ex: tt => q9ex(tt, 33 + k, aEat(.9 * ON(tt, 57.9 + .25 * k, 58.3 + .25 * k, 58.7 + .25 * k, 59.1 + .25 * k)), aF(.3 * ON(tt, 59.1, 59.6, 62.4, 62.9))) }); });
  // ---- the priest in linen garments (6:10, 6:12): he comes to the altar at first light (35.6-36.8), takes up the ashes into the pan (38.3-40.3), lays the linen on the stone (40.3-41.4); the next morning he carries the wood to the altar (45.7-47.9),
  // adds it to the fire (47.9-48.4), steps back (48.5-50.3), and sets the tray of loaves on the stone (52.4-55.5)
  { const wins = [[0, 35.6, [[5.3, 11.4]]], [35.6, 36.8, [[5.3, 11.4], [4.55, 10.5]]], [36.8, 40.3, [[4.55, 10.5]]], [40.3, 41.0, [[4.55, 10.5], [4.78, 10.55]]], [41.0, 45.5, [[4.78, 10.55]]], [45.5, 47.0, [[5.3, 11.5], [4.55, 10.55]]], [47.0, 48.5, [[4.55, 10.55]]], [48.5, 50.3, [[4.55, 10.55], [4.95, 10.85]]], [50.3, 52.4, [[4.95, 10.85]]], [52.4, 55.6, [[4.95, 10.85], [4.72, 10.55]]], [55.6, 100, [[4.72, 10.55]]]]; CHK('pl', wins);
    actU(z6PL, pth(wins), { show: t => (t >= 35.6 && t < 41.85) || (t >= 45.5 && t < 55.6), sp: 8, ph: 12.4, face: (tt, p) => p.mv ? null : tt < 41.85 ? toP([p.x, p.z], tt < 40.3 ? [4.0, 10.15] : Z6STONE) : tt < 52.4 ? toP([p.x, p.z], [4.0, 10.15]) : toP([p.x, p.z], Z6STONE),
      ex: tt => q9ex(tt, 12, aF(.3 * ON(tt, 36.5, 37.0, 38.0, 38.3)), aOne(.9 * ON(tt, 38.6, 39.0, 39.5, 39.95)), lean(.14 * ON(tt, 38.8, 39.2, 39.5, 39.9)), aD(.7 * ON(tt, 40.4, 40.7, 41.0, 41.3)), lean(.2 * ON(tt, 40.4, 40.7, 41.0, 41.3)),
        aE(.8 * ON(tt, 45.6, 46.0, 47.5, 47.9)), aOne(.6 * ON(tt, 47.7, 48.0, 48.3, 48.6)), lean(.16 * ON(tt, 47.7, 48.0, 48.3, 48.6)), aF(.3 * ON(tt, 49.0, 49.6, 52.2, 52.6)), aF(.4 * ON(tt, 53.3, 53.8, 55.0, 55.5))) }); }
  // ---- the same priest in plain garments (6:11): he carries the ashes out of the yard (41.9-43.4) and to the clean place outside the camp (43.4-45.0), where he sets them down (45.0-45.6)
  { const wins = [[0, 41.9, [[4.3, 10.75]]], [41.9, 43.4, [[4.3, 10.75], [2.6, 11.25]]], [43.4, 45.0, [[0.8, 11.1], [-0.8, 10.75]]], [45.0, 100, [[-0.8, 10.75]]]]; CHK('pc', wins);
    actU(z6PC, pth(wins), { show: t => t >= 41.85 && t < 45.65, sp: 8, ph: 14.6, face: (tt, p) => p.mv ? null : toP([p.x, p.z], Z6CLEAN), ex: tt => q9ex(tt, 14, aOne(.5 * ON(tt, 41.9, 42.2, 45.0, 45.2)), lean(.2 * ON(tt, 44.95, 45.2, 45.4, 45.65))) }); }
  // ---- what is added to the figures: the rope of the ram, the bundle, the purse, the sack, the coins, the stone with the linen and the garment, the pan with the ashes, the mound at the clean place, the logs, the tray and the loaves; the moon and the stars of the night of the burnt offering;
  // the figures and tents that this episode does not use are not drawn
  const hpos = (m, f, i, dy = 0, dx = 0) => { const h = handW(f, i); m.position.set(h.x + dx, h.y + dy, h.z); m.quaternion.identity(); m.visible = true; };
  const post96 = t => {
    [...CROWD, ...TP, ofc, MO].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qBw3.forEach(m => { m.visible = false; }); qDrp.forEach(d => { d.visible = false; }); qPl.visible = false;
    qRope[0].visible = false; qRope[1].visible = false;
    { const on = z6X.group.visible && z6R.s.group.visible && t >= 19.2 && t < 24.1; ropeTo(qRope[2], handW(z6X, 1), anPos(z6R, t, .22, .2), on); }
    // the bundle left in his care: in the arms of the man (0-6.0), in his hands (14.2-15.1), in the hands of the neighbor (15.1-15.95)
    { const a = z6X.group.visible && (t < 6.0 || (t >= 14.2 && t < 15.1)), b = z6N.group.visible && t >= 15.1 && t < 15.95; qBn.visible = a || b; if (a || b) { const m = midH(a ? z6X : z6N); qBn.position.set(m.x, m.y - .05, m.z); qBn.rotation.set(0, a ? 0 : .4, 0); } }
    // the purse: on the ground before the theft (6.0-6.7), in the hand of the man (6.7-7.2), in his hand behind his back (9.0-10.9), on the ground where it is found (10.9-11.4), in his hand (11.4-14.2), on the bundle (14.2-15.95)
    { qPu.visible = false; qPu.rotation.set(0, 0, 0);
      if (t >= 6.0 && t < 6.7) { qPu.position.set(Z6PU1[0], gAt(Z6PU1[0], Z6PU1[1]), Z6PU1[1]); qPu.visible = true; }
      else if (t >= 6.7 && t < 7.2 && z6X.group.visible) hpos(qPu, z6X, 1, -.02);
      else if (t >= 9.0 && t < 10.9 && z6X.group.visible) hpos(qPu, z6X, 0, -.02);
      else if (t >= 10.9 && t < 11.4) { qPu.position.set(Z6PU2[0], gAt(Z6PU2[0], Z6PU2[1]), Z6PU2[1]); qPu.visible = true; }
      else if (t >= 11.4 && t < 14.2 && z6X.group.visible) hpos(qPu, z6X, 1, -.02);
      else if (t >= 14.2 && t < 15.95 && (z6X.group.visible || z6N.group.visible)) { const m = midH(t < 15.1 ? z6X : z6N); qPu.position.set(m.x + .015, m.y + .028, m.z); qPu.visible = true; } }
    // the sack: between the hands of the two men while they pull at it (7.2-9.0)
    { const on = z6X.group.visible && z6N.group.visible && t >= 7.2 && t < 9.0; qSk.visible = on; if (on) { const a = midH(z6X), b = midH(z6N); qSk.position.set((a.x + b.x) / 2, (a.y + b.y) / 2 - .1, (a.z + b.z) / 2); qSk.rotation.set(0, 0, .1 * Math.sin(t * 5)); } }
    // the coins in the open hands of the neighbor: five (16.15-16.55), and one more, a fifth of the five, with a glow of gold (16.68)
    { const n = z6N.group.visible && t >= 16.1 && t < 19.1; qCoGl.visible = false;
      qCo.forEach((m, k) => { const tk = k < 5 ? 16.15 + .09 * k : 16.68; m.visible = n && t >= tk; if (!m.visible) return; const h = midH(z6N), u = qn(smooth(tk, tk + .12, t) * qPop(t, tk, .2));
        m.position.set(h.x + (k < 5 ? 0 : .05), h.y - .03 + (k < 5 ? .008 * k : 0), h.z); m.scale.setScalar(u); m.rotation.y = k * .7; });
      if (n && t >= 16.68) { const h = midH(z6N); qCoGl.position.set(h.x + .05, h.y + .0, h.z); qSet(qCoGl, .55 * ON(t, 16.68, 16.9, 17.8, 18.8)); } }
    // the flat stone by the altar (from first light), the folded linen (40.6) and the plain garment (41.1) laid on it
    { const on = t >= 35.4, y = gAt(Z6STONE[0], Z6STONE[1]); qStone.visible = on; qStone.position.set(Z6STONE[0], y, Z6STONE[1]);
      const w = t >= 40.6 && t < 45.5, b = t >= 41.1 && t < 45.5; qLnW.visible = w; qLnB.visible = b;
      if (w) { qLnW.position.set(Z6STONE[0] - .025, y + .042, Z6STONE[1] - .012); qLnW.rotation.y = .25; qLnW.scale.setScalar(qn(smooth(40.6, 40.85, t) * qPop(t, 40.6, .25))); }
      if (b) { qLnB.position.set(Z6STONE[0] + .05, y + .042, Z6STONE[1] + .035); qLnB.rotation.y = -.35; qLnB.scale.setScalar(qn(smooth(41.1, 41.35, t) * qPop(t, 41.1, .25))); } }
    // the bronze pan: in the hand of the priest in linen (38.3-40.4), in the hand of the priest in plain garments (41.9-45.65); the ashes in it
    { const a = z6PL.group.visible && t >= 38.3 && t < 40.4, b = z6PC.group.visible && t >= 41.85 && t < 45.65; qPan.visible = a || b;
      if (a || b) { hpos(qPan, a ? z6PL : z6PC, 1, .005); qPan.visible = true; qPanA.visible = true; qPanA.scale.setScalar(qn(a ? smooth(38.9, 39.6, t) : 1 - smooth(45.0, 45.45, t))); } }
    // the mound of ashes at the clean place outside the camp (6:11)
    { const on = t >= 43.0 && t < 62.95; qAshM.visible = on; if (on) { qAshM.position.set(Z6CLEAN[0], gAt(Z6CLEAN[0], Z6CLEAN[1]), Z6CLEAN[1]); qAshM.scale.setScalar(.82 + .18 * smooth(45.0, 45.5, t)); } }
    // the split logs: carried in both hands (45.7-47.9), laid on the fire (47.9): the pile of wood on the altar grows
    { const on = z6PL.group.visible && t >= 45.6 && t < 47.95; qLg.forEach((m, k) => { m.visible = on; if (on) { const h = midH(z6PL); m.position.set(h.x, h.y - .02 + .035 * k, h.z + (k ? .02 : -.02)); m.rotation.set(0, .5 + k * .4, 0); } });
      qWood.scale.set(1, 1 + .3 * smooth(47.9, 48.4, t), 1); }
    // the tray with the flat unleavened loaves on the stone (52.4-): three of the six are taken by the priests (57.4)
    { const on = t >= 52.4 && t < 62.95, y = gAt(Z6STONE[0], Z6STONE[1]) + .045; qTray.visible = on; if (on) { qTray.position.set(Z6STONE[0], y, Z6STONE[1]); qTray.scale.setScalar(qn(smooth(52.4, 52.7, t) * qPop(t, 52.4, .3)));
      qLfT.forEach((m, k) => { m.visible = k >= 3 || t < 57.4 + .15 * k; }); }
      [[z6PL, 0], [AA, 1], [SN[0], 2]].forEach(([f, k]) => { const o = qEat[k], hh = k === 0 ? AA : k === 1 ? SN[0] : SN[1]; o.visible = false; });
      [AA, SN[0], SN[1]].forEach((f, k) => { const o = qEat[k], e = f.group.visible && t >= 57.5 + .15 * k; o.visible = e; if (e) hpos(o, f, 1, .0); }); }
    // the moon over the camp in the night of the burnt offering (6:9)
    { const mk = ON(t, 28.4, 29.4, 35.0, 35.6), cam = CAMREF, cp = cam && cam.position, on = !!cp && mk > .01 && SID in MOOND; moonM.visible = moonG.visible = on; crescM.visible = crescG.visible = false;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[SID], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
    // the burnt offering lying on the altar all night (6:9): the three pieces on the wood from "burnt" (30.0) until the first light
    { qAFp.forEach((m, k) => { const u = smooth(30.0 + .15 * k, 30.5 + .15 * k, t) * (1 - smooth(35.6, 36.4, t)); m.visible = u > .01; m.scale.setScalar(qn(u * qPop(t, 30.0 + .15 * k, .4))); }); }
  };
