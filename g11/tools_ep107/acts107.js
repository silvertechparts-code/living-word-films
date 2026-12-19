  // ================================ the acts (Leviticus 17): Moses and Aaron listen to the LORD, the sons of Aaron wait at the tent, the gifts of an ox, a lamb and a goat are brought to the altar, the blood is splashed and the fat is burned, the man who leads a goat away from the post of the goat demons,
  // the three generations, the Israelite and the foreigner, the lone man at his fire, the lamb whose blood makes atonement, the hunter who pours out the blood and covers it with earth, the child who lets a dove go. (Cinematic interpretation: Scripture gives none of the pictures.)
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
  // the darker goat (the goat of the man at the post)
  const mkGoatB = sd => { const s = makeQuad({ rn: rng(sd), len: .5, h: .24, w: .2, legL: .26, legW: .04, col: '#a09078', col2: '#5a4430', neck: [.15, .75, .08], head: [.17, .1, .09], horns: true, ears: false, legCol: '#3e2e20' });
    for (const [x, z] of [[.07, .3], [-.1, -.3]]) { const sp = new THREE.Mesh(new THREE.BoxGeometry(.11, .08, .206), lamC('#3a2a1e')); sp.position.set(x, .42, z * .08); s.group.add(sp); } return s; };
  // ---- the places (the altar is at 4.0, 10.15; the dwelling stands north of it; the plain lies to the west; the camp to the south and east)
  const ALT = [qAX, qAZ];
  const SPP = [[3.78, 9.12], [4.0, 9.1], [4.22, 9.12]], STP = [[3.52, 10.3], [4.52, 10.3], [4.0, 9.9]], PSP = [3.74, 10.44], GP7 = [[5.45, 10.75], [5.85, 10.95], [5.5, 11.2]];
  // ---- Moses comes out of the tent to the altar and listens (0.3-2.3); then he speaks to Aaron (2.4-3.9)
  { const w = [[0, .5, [[3.55, 9.05]]], [.5, 1.9, [[3.55, 9.05], [3.45, 10.3], [3.7, 10.9]]], [1.9, 100, [[3.7, 10.9]]]]; CHK('mo7', w);
    actU(MO, pth(w), { show: t => t < 4.0, sp: 8, ph: 9.2, face: (tt, p) => p.mv ? null : tt < 1.0 ? toP([p.x, p.z], [3.55, 10.6]) : toP([p.x, p.z], [4.8, 10.9]),
      ex: tt => q9ex(tt, 9, aF(.3 * ON(tt, .9, 1.3, 1.9, 2.3)), aOne(.7 * ON(tt, 2.4, 2.7, 3.5, 3.85))) }); }
  // ---- Aaron (in his priestly garments) comes from the camp to Moses (1.1-2.1), listens (-4.0), goes to the east side of the altar (4.0-6.2) and stands there with his hands together
  { const w = [[1.1, 2.1, [[6.4, 11.35], [4.8, 10.9]]], [2.1, 4.0, [[4.8, 10.9]]], [4.0, 6.2, [[4.8, 10.9], [5.25, 10.65], [5.6, 10.15]]], [6.2, 100, [[5.6, 10.15]]]]; CHK('aa7', w);
    actU(AAR, pth(w), { show: t => t >= 1.1, sp: 8, ph: 11.4, face: (tt, p) => p.mv ? null : tt < 4.0 ? toP([p.x, p.z], [3.7, 10.9]) : toP([p.x, p.z], ALT),
      ex: tt => q9ex(tt, 11, aF(.3 * ON(tt, 2.2, 2.6, 3.7, 4.0)), aF(.35 * ON(tt, 6.4, 6.9, 56.8, 57.4)), lean(.1 * ON(tt, 57.2, 57.8, 59.0, 59.5))) }); }
  // ---- Aaron's three sons (3.1-): they stand east of Aaron (-6.2), go to the tent door (6.2-8.2), come to the altar with a bowl of blood each (14.3-15.0), splash the blood on four sides (15.25-16.0),
  // the first takes the platter with the fat (16.5-18.2) and lays it on the wood (17.95); the second and the third bring the blood of the lamb (38.0-41.9) and throw it (41.35, 41.6)
  const BW7 = [[[14.0, 16.3]], [[14.0, 16.4], [38.0, 41.9]], [[14.0, 16.4], [38.3, 41.9]]];
  const THR7 = [[0, 0, 15.25], [1, 1, 15.5], [2, 2, 15.75], [0, 3, 16.0], [1, 1, 41.35], [2, 2, 41.6]];
  const PL7 = [[16.5, 18.2]], PLP7 = [17.95];
  const armsP7 = (k, tt) => { const a = [aF(.3 * ON(tt, 3.3, 3.8, 6.0, 6.4))];
    BW7[k].forEach(([s, e]) => a.push(aF(.4 * ON(tt, s, s + .5, e - .4, e))));
    THR7.forEach(([p, , t0]) => { if (p === k) a.push(aOne(.6 * ON(tt, t0 - .12, t0 + .05, t0 + .2, t0 + .45))); });
    if (k === 0) { PL7.forEach(([s, e]) => { a.push(aF(.4 * ON(tt, s, s + .4, e - .5, e - .2))); a.push(aOne(.9 * ON(tt, e - .6, e - .35, e - .1, e + .25))); }); a.push(aF(.3 * ON(tt, 19.0, 19.5, 56.8, 57.4))); }
    else { a.push(aF(.3 * ON(tt, 17.0, 17.5, 37.4, 38.0))); a.push(aF(.3 * ON(tt, 42.4, 43.0, 56.8, 57.4))); }
    a.push(lean(.1 * ON(tt, 57.2, 57.8, 59.0, 59.5)));
    return a; };
  SN.forEach((f, k) => { const g0 = GP7[k], mid = [5.05 + .08 * k, 9.85];
    const w = k === 0 ? [[0, 6.2, [g0]], [6.2, 8.2, [g0, mid, SPP[0]]], [8.2, 14.3, [SPP[0]]], [14.3, 15.0, [SPP[0], STP[0]]], [15.0, 15.65, [STP[0]]], [15.65, 15.95, [STP[0], PSP]], [15.95, 18.3, [PSP]], [18.3, 18.7, [PSP, STP[0]]], [18.7, 100, [STP[0]]]]
      : [[0, 6.2, [g0]], [6.2, 8.2, [g0, mid, SPP[k]]], [8.2, 14.3, [SPP[k]]], [14.3, 15.0, [SPP[k], STP[k]]], [15.0, 100, [STP[k]]]]; CHK('sn7' + k, w);
    actU(f, pth(w), { show: t => t >= 3.1, sp: 8, ph: 12.1 + k * .9, face: (tt, p) => p.mv ? null : tt < 6.2 ? toP([p.x, p.z], [4.8, 10.9]) : toP([p.x, p.z], ALT), ex: tt => q9ex(tt, 12 + k, ...armsP7(k, tt)) }); });
  // ---- the people of Israel (4.0-): the south row and the east group face the altar; three of them come in from the east (4.0-5.6); they bow at dusk (57.2-59.5)
  const CRDS = [[VQ[0], 4.6, 12.5], [VQ[1], 5.15, 12.5], [HB[7], 5.7, 12.4], [WIV[1], 6.2, 12.2], [HB[8], 3.45, 12.45], [VQ[4], 4.05, 12.55], [WIV[0], 7.1, 11.65], [KID[0], 6.3, 10.75]];
  const CRDW = [[VQ[2], 6.75, 11.65], [VQ[3], 7.0, 11.1], [HB[10], 6.5, 11.3]];
  const crdEx = (tt, i) => q9ex(tt, i, aF(.35 * ON(tt, 56.8, 57.4, 61.8, 62.9)), lean(.12 * ON(tt, 57.2, 57.8, 59.0, 59.5)));
  CRDS.forEach(([f, x, z], k) => ST2(f, x, z, (tt, q) => toP([q.x, q.z], [4.0, 10.4]), W_(4.0, 100), 50.0 + k, tt => crdEx(tt, 50 + k)));
  CRDW.forEach(([f, x, z], k) => { const w = [[0, 4.0, [[7.9, 11.3]]], [4.0, 5.6, [[7.9, 11.3], [x, z]]], [5.6, 100, [[x, z]]]]; CHK('cw7' + k, w);
    actU(f, pth(w), { show: W_(4.0, 100), sp: 8, ph: 54.0 + k, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.4]), ex: tt => crdEx(tt, 54 + k) }); });
  // ---- the three gifts that are brought to the tent of meeting (17:3-5): the ox from the far west, the lamb from the west, the goat from the east; each giver leads it by a rope (-12.5) and lays a hand on its head (12.7-14.2); at 14.5 the gifts are taken away
  const gift = (gf, kind, sd, asc, a0, am, a1, g0, gm, g1, face1, ph) => {
    const an = addAn(mkAn(kind, sd), [[0, a0[0], a0[1], 'L'], [10.3, a0[0], a0[1], 'L'], [11.4, am[0], am[1], 'L'], [12.5, a1[0], a1[1], 'L'], [100, a1[0], a1[1], 'L']], { sc: asc, show: W_(4.0, 14.5) });
    const w = [[0, 10.3, [g0]], [10.3, 12.5, [g0, gm, g1]], [12.5, 100, [g1]]]; CHK('gf' + ph, w);
    actU(gf, pth(w), { show: W_(4.0, 14.5), sp: 8, ph, face: (tt, p) => p.mv ? null : tt < 10.3 ? toP([p.x, p.z], a0) : toP([p.x, p.z], face1),
      ex: tt => q9ex(tt, ph, aOne(.5 * ON(tt, 4.3, 4.8, 12.2, 12.5)), aOne(1.0 * ON(tt, 12.7, 13.1, 13.9, 14.2))) });
    return an; };
  const OXG = HB[0], LMG = WIV[2], GTG = HB[1];
  const OXA = gift(OXG, 'ox', 17201, .5, [1.25, 11.2], [2.2, 10.9], [3.2, 10.5], [1.72, 11.05], [2.7, 10.95], [3.55, 10.66], [3.48, 10.4], 40.1);
  const LMA = gift(LMG, 'sh', 17202, .42, [2.45, 11.6], [3.2, 11.4], [3.85, 11.1], [2.9, 11.45], [3.5, 11.35], [4.0, 11.28], [4.05, 11.0], 40.8);
  const GTA = gift(GTG, 'go', 17203, .46, [5.95, 11.65], [5.4, 11.1], [4.9, 10.6], [5.5, 11.55], [5.05, 11.0], [4.72, 10.7], [4.73, 10.43], 41.5);
  // ---- the man who leads a goat to the post of the goat demons and turns back (22.2-25.6)
  const MAN2 = PROPT(17101, { pants: '#d4c8a8', top: '#7a6a4a', skin: '#a8714a', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#6a4a2a' }, .45);
  { const w = [[0, 22.2, [[.8, 11.55]]], [22.2, 23.7, [[.8, 11.55], [-1.25, 11.15]]], [23.7, 24.3, [[-1.25, 11.15]]], [24.3, 25.6, [[-1.25, 11.15], [-.2, 11.35]]], [25.6, 100, [[-.2, 11.35]]]]; CHK('m27', w);
    actU(MAN2, pth(w), { show: W_(22.2, 25.6), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [-1.9, 11.3]), ex: tt => q9ex(tt, 31, aOne(.6 * ON(tt, 22.3, 22.6, 25.2, 25.55)), lbk(.1 * ON(tt, 23.8, 24.1, 24.4, 24.7))) }); }
  const GT2 = addAn(mkGoatB(17102), [[0, 1.25, 11.5, 'L'], [22.2, 1.25, 11.5, 'L'], [23.7, -.8, 11.2, 'L'], [24.3, -.8, 11.2, 'L'], [25.6, .3, 11.4, 'L'], [100, .3, 11.4, 'L']], { sc: .55, show: W_(22.2, 25.6) });
  // ---- three generations walk to the altar (27.5-30.0): the grandfather, the father and the child
  const GF = PROPT(17110, { pants: '#d8ccb0', top: '#8a7a64', skin: '#a8714a', hair: '#cfcac0', beard: '#d8d4cc', cloth: '#d8c8a8', sash: '#6a4a2a' }, .43);
  { const A3 = [6.4, 12.15], B3 = [5.05, 11.1], of = (p, dx, dz) => [p[0] + dx, p[1] + dz];
    [[GF, 0, 0, 36.1], [HB[6], .32, .1, 36.2], [KID[4], .16, .3, 36.3]].forEach(([f, dx, dz, ph]) => { const a = of(A3, dx, dz), b = of(B3, dx, dz), w = [[0, 27.5, [a]], [27.5, 29.3, [a, b]], [29.3, 100, [b]]]; CHK('gen' + ph, w);
      actU(f, pth(w), { show: W_(27.5, 30.0), sp: 8, ph, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.0, 10.4]), ex: tt => q9ex(tt, ph, aF(.3 * ON(tt, 29.4, 29.8, 30.0, 30.1))) }); }); }
  // ---- the Israelite and the foreigner stand together (30.0-32.9)
  const FRG = PROPT(17111, { pants: '#d0c4a4', top: '#5a6a7a', skin: '#8a5a3a', hair: '#1a1008', beard: '#1a1008', cloth: '#9a5a3a', sash: '#3a2a1a' }, .44);
  ST2(HB[2], 5.6, 11.8, (tt, q) => toP([q.x, q.z], [4.0, 10.4]), W_(30.0, 32.9), 32.1, tt => q9ex(tt, 32, aF(.35 * ON(tt, 30.2, 30.7, 32.5, 32.9))));
  ST2(FRG, 6.1, 11.8, (tt, q) => toP([q.x, q.z], [4.0, 10.4]), W_(30.0, 32.9), 32.4, tt => q9ex(tt, 32.4, aF(.35 * ON(tt, 31.0, 31.5, 32.5, 32.9))));
  // ---- the lone man sits apart at his small fire (32.9-36.6), his face to the fire; the people of the camp stand far from him
  ST2(HB[4], 9.4, 10.05, (tt, q) => toP([q.x, q.z], [9.0, 10.1]), W_(32.9, 36.6), 34.1, tt => q9ex(tt, 34, sit(.9), lean(.08 * ON(tt, 34.0, 34.6, 35.6, 36.3))));
  // ---- the second lamb (36.6-41.1): its giver lays his hand on its head (37.0-40.9); the blood of the lamb is thrown by the second and the third son (41.35, 41.6)
  const LAMB2 = addAn(mkAn('sh', 17140), [[0, 4.62, 10.55, 'L'], [100, 4.62, 10.55, 'L']], { sc: .42, hd: -2.26, show: W_(36.6, 41.1) });
  { const w = [[0, 43.0, [[4.82, 10.3]]], [43.0, 44.4, [[4.95, 10.9], [5.45, 11.7], [5.75, 12.25]]], [44.4, 100, [[5.75, 12.25]]]]; CHK('l2g', w);
    actU(HB[5], pth(w), { show: t => (t >= 36.6 && t < 41.1) || (t >= 43.0 && t < 44.4), sp: 8, ph: 22.4, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [4.47, 10.4]), ex: tt => q9ex(tt, 22, aOne(1.0 * ON(tt, 37.0, 37.4, 40.5, 40.9)), aF(.3 * ON(tt, 43.2, 43.6, 44.2, 44.4))) }); }
  { const w = [[0, 43.0, [[5.25, 10.7]]], [43.0, 44.4, [[5.25, 10.7], [5.8, 11.6], [6.05, 12.1]]], [44.4, 100, [[6.05, 12.1]]]]; CHK('l2w', w);
    actU(WIV[3], pth(w), { show: W_(43.0, 44.4), sp: 8, ph: 23.1, face: (tt, p) => p.mv ? null : toP([p.x, p.z], ALT), ex: tt => q9ex(tt, 23) }); }
  { const w = [[0, 43.0, [[5.15, 11.05]]], [43.0, 44.4, [[5.15, 11.05], [5.6, 11.9], [5.85, 12.4]]], [44.4, 100, [[5.85, 12.4]]]]; CHK('l2c', w);
    actU(KID[2], pth(w), { show: W_(43.0, 44.4), sp: 8, ph: 24.2, face: (tt, p) => p.mv ? null : toP([p.x, p.z], ALT), ex: tt => q9ex(tt, 24) }); }
  // ---- the hunter (44.4-51.4): he walks to the gazelle he has caught (44.4-46.0), lifts a partridge (46.4-49.4), kneels and pours out the blood (47.9-49.4), covers it with earth (49.6-51.0); no killing is shown
  const HUN = PROPT(17120, { pants: '#a8946a', top: '#6a4a2e', skin: '#9a6a44', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#4a3220' }, .45);
  HUN.group.add(qvM); qvM.visible = true; qvM.position.set(.02, 1.0, -.2); qvM.rotation.set(.2, 0, .55); qvM.scale.setScalar(1.6);
  { const w = [[0, 44.4, [[-.4, 10.9]]], [44.4, 46.0, [[-.4, 10.9], [-1.6, 10.75], [-2.6, 10.55]]], [46.0, 100, [[-2.6, 10.55]]]]; CHK('hun', w);
    actU(HUN, pth(w), { show: W_(44.4, 51.4), sp: 8, ph: 33.0, face: (tt, p) => p.mv ? null : toP([p.x, p.z], [-3.05, 10.4]),
      ex: tt => q9ex(tt, 33, aR(.9 * ON(tt, 46.4, 46.7, 49.3, 49.6)), aL(.8 * ON(tt, 48.1, 48.35, 49.4, 49.7)), sit(.8 * ON(tt, 47.9, 48.3, 50.8, 51.2)), lean(.25 * ON(tt, 48.1, 48.5, 50.6, 51.0)), aCar(.7 * ON(tt, 49.8, 50.0, 50.8, 51.1))) }); }
  const GAZ = addAn(mkGaz(17121), [[0, -3.15, 10.35, 'L'], [100, -3.15, 10.35, 'L']], { sc: .6, hd: .5, lie: () => 1, show: W_(44.4, 51.4) });
  // ---- the child lets a dove go (51.4-): the child holds it in cupped hands (51.4-54.0), it is let go at 54.0 and circles over the camp until the end; the child looks up
  ST2(KID[3], .7, 11.2, (tt, q) => -.3, W_(51.4, 100), 35.2, tt => q9ex(tt, 35, aF(.9 * ON(tt, 51.5, 51.9, 53.7, 54.1)), aUpB(.5 * ON(tt, 53.85, 54.1, 54.4, 54.9)), lbk(.5 * ON(tt, 54.3, 54.8, 62.0, 62.9))));
  const dvY0 = hC(.7, 11.2) + .3;
  const hold107 = t => {
    // the bowls of the blood in the hands of Aaron's sons
    BW7.forEach((iv, k) => { const on = iv.some(([s, e]) => t >= s && t < e) && SN[k].group.visible; if (on) { const m = midH(SN[k]); qBw3[k].position.set(m.x, m.y + .02, m.z); } qBw3[k].visible = on; });
    // the drops of the blood from the bowl to the side of the altar (west, east, north, south), four drops for each throwing
    THR7.forEach(([p, fc, t0], e) => { const FT = [[-.19, 0], [.19, 0], [0, -.19], [0, .19]][fc], ax = fc < 2;
      for (let k = 0; k < 4; k++) { const d = qDrp[e * 4 + k], u = (t - (t0 + .07 * k)) / .32, ok = u > 0 && u < 1 && SN[p].group.visible; d.visible = ok; if (!ok) continue; const m = midH(SN[p]), sp = (k - 1.5) * .06;
        d.position.set(lerp(m.x, qAX + FT[0] + (ax ? 0 : sp), u), lerp(m.y, qALy + .14 + .02 * k, u) + .16 * Math.sin(Math.PI * u), lerp(m.z, qAZ + FT[1] + (ax ? sp : 0), u)); } });
    // the platter of the first son with the fat (17:6)
    { const iv = PL7.findIndex(([s, e]) => t >= s && t < e), on = iv >= 0 && SN[0].group.visible; qPl.visible = on; qPKd.visible = false;
      if (on) { const m = midH(SN[0]), s = PL7[iv][0]; qPl.position.set(m.x, m.y + .02, m.z); qPFt.visible = t >= s + .5 && t < PLP7[iv]; qPFt.scale.setScalar(qn(smooth(s + .5, s + .9, t) * qPop(t, s + .5, .35))); } }
    // the ropes of the three gifts (-12.6) and of the goat of the man at the post (22.2-25.6): the rope runs from the hand of the leader to the head of the animal
    { const rp = [[0, OXG, OXA, .3, .26, t < 12.6], [0, MAN2, GT2, .24, .24, t >= 22.2 && t < 25.6], [1, LMG, LMA, .22, .2, t < 12.6], [2, GTG, GTA, .24, .22, t < 12.6]];
      [0, 1, 2].forEach(k => { const e = rp.find(r => r[0] === k && r[5] && r[1].group.visible && r[2].s.group.visible); if (e) ropeTo(qRope[k], handW(e[1], 1), anPos(e[2], t, e[3], e[4]), true); else qRope[k].visible = false; }); }
    // the bow of the hunter in his hand (44.4-47.9), then on the ground; the partridge in his hand (46.4-49.4), then on the ground
    carry(HUN, 1, bowM, t >= 44.4 && t < 47.9, 0, .02, 0, 0, 1.4);
    if (HUN.group.visible && t >= 47.9) { bowM.position.set(-2.3, hC(-2.3, 10.8) + .012, 10.8); bowM.rotation.set(0, .4, Math.PI / 2); bowM.scale.setScalar(1.0); bowM.visible = true; }
    carry(HUN, 0, brdP, t >= 46.4 && t < 49.4, 0, .02, 0, 0, .85);
    if (HUN.group.visible && t >= 49.4) { brdP.position.set(-2.8, hC(-2.8, 10.65) + .03, 10.65); brdP.rotation.set(0, .8, 0); brdP.scale.setScalar(.85); brdP.visible = true; }
    // the drops of blood from the hunter's hand (48.3-49.3) fall on the ground and make a dark patch; the earth is pushed over it (49.8-50.9)
    { const hp = V3(-2.95, hC(-2.95, 10.42) + .008, 10.42), hv = HUN.group.visible;
      for (let i = 0; i < 6; i++) { const m = hdr[i], u = (t - (48.3 + .13 * i)) / .3, on = hv && u > 0 && u < 1; m.visible = on; if (on) { const h = handW(HUN, 1, -.43); m.position.set(lerp(h.x, hp.x + .02 * (i % 3 - 1), u), lerp(h.y, hp.y + .01, u * u), lerp(h.z, hp.z + .02 * (i % 2 - .5), u)); } }
      const pk = smooth(48.55, 49.4, t); ptch.visible = hv && t >= 48.55 && t < 50.9; ptch.position.copy(hp); ptch.scale.set(.02 + .05 * pk, .02 + .05 * pk, 1);
      const ms = hv && t >= 49.3 && t < 51.4, sl = smooth(50.0, 50.9, t); mound.visible = ms;
      if (ms) { mound.position.set(lerp(-2.75, -2.95, sl), hC(-2.8, 10.35) + .004, lerp(10.3, 10.42, sl)); mound.scale.setScalar(smooth(49.3, 49.7, t) * (1 - .3 * sl)); }
      for (let i = 0; i < 12; i++) { const m = snd[i], u = (t - (49.85 + .07 * i)) / .3, on = hv && u > 0 && u < 1; m.visible = on; if (on) m.position.set(lerp(-2.75, hp.x + .04 * Math.cos(i * 2.1), u), hp.y + .02 + .07 * Math.sin(Math.PI * u), lerp(10.3, hp.z + .04 * Math.sin(i * 2.1), u)); } }
    // the dove: held in the cupped hands of the child (51.4-54.0), then it climbs and circles over the camp (54.0-62.9)
    { const kv = KID[3].group.visible, held = kv && t >= 51.4 && t < 54.0, fly = kv && t >= 54.0; dove.group.visible = held || fly;
      if (held) { const m = midH(KID[3]); dove.group.position.set(m.x, m.y + .06, m.z); dove.group.rotation.set(0, KID[3].group.rotation.y - Math.PI / 2 + .4, 0); dove.group.scale.setScalar(.36); dove.wings[0].rotation.x = .5 + .05 * Math.sin(t * 3); dove.wings[1].rotation.x = -.5 - .05 * Math.sin(t * 3); }
      if (fly) { const u = t - 54.0, a = 2.54 + .55 * u, R = 1.94 - .24 * smooth(0, 6, u), cx = 2.3, cz = 10.1, x = cx + R * Math.cos(a), z = cz + R * Math.sin(a), y = lerp(dvY0, hC(x, z) + 1.35, smooth(0, 1.6, u)) + .05 * Math.sin(2.1 * u);
        dove.group.position.set(x, y, z); dove.group.rotation.set(0, Math.atan2(-Math.cos(a), -Math.sin(a)), -.2, 'YXZ'); dove.group.scale.setScalar(.5); const f = .65 * Math.sin(t * 44); dove.wings[0].rotation.x = f; dove.wings[1].rotation.x = -f; } }
  };
  const post107 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    pha.group.visible = false;   // (the old Pharaoh figure stands at the island centre, which is the trench in this episode)
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });   // (Aaron and his sons wear the garments of the priests)
    hold107(t);
  };
