  // ================================ the acts (Exodus 24)
  const WIN = (...ws) => t => ws.some(([a, b]) => t >= a && t < b);
  const IN = id => W_(SHW[id][0], SHW[id][1] + (id === 'forty' ? 1.6 : 0));   // the last shot stays populated through the reflection crossfade (62.1-63.7)
  const aUp = k => k > .001 ? { a0x: -2.7 * k, a1x: -2.7 * k, a0z: -.28 * k, a1z: .28 * k } : {};          // both arms raised
  const aEat = (tt, k) => k > .001 ? { a1x: (-1.0 + .4 * Math.sin(tt * 2.3)) * k, a0x: -.35 * k } : {};      // a hand now and then to the mouth
  const toP = (a, b) => faceTo(a, b);
  const slotA = (r, a) => [SINP[0] + r * Math.cos(a * Math.PI / 180) / .9, SINP[1] + r * Math.sin(a * Math.PI / 180)];
  // the people of the covenant: Joshua and Hur (the same as in Episode 67), Aaron's sons Nadab and Abihu, and the elders of Israel (24:1, 24:9); a few stand for the seventy
  const HUR = person(rng(5801), { pants: '#d8ccb0', top: '#4a6a68', skin: '#a8714a', hair: '#7a766c', beard: '#8a867c', cloth: '#d8c9a8', mantle: '#5a4a3a', sash: '#4a3a24', seed: 5801 }, .46);
  const JO = person(rng(5901), { pants: '#d0c4a4', top: '#8a4a38', skin: '#b98a62', hair: '#2a1a10', beard: '#2a1a10', sash: '#3a2a1c', seed: 5901 }, .47);
  const NAD = person(rng(7401), { pants: '#d8ccb0', top: '#5a6a8a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: '#e0d4b8', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 7401 }, .47);
  const ABI = person(rng(7402), { pants: '#d8ccb0', top: '#7a5a8a', skin: '#a8714a', hair: '#241610', beard: '#241610', cloth: '#e0d4b8', mantle: '#6a4a5a', sash: '#6a4a2a', seed: 7402 }, .46);
  const ELD = [[7410, '#6a5a48', '#a8714a'], [7411, '#4a5a68', '#b98a62'], [7412, '#7a6a5a', '#9a6a44'], [7413, '#5a6a58', '#c58c60'], [7414, '#6a4a4a', '#a8714a'], [7415, '#5a5a6a', '#b98a62']].map(([sd, top, skin], i) =>
    person(rng(sd), { pants: '#d8ccb0', top, skin, hair: i % 2 ? '#8a867c' : '#a09c92', beard: i % 3 === 1 ? '#8a867c' : '#a09c92', cloth: ['#e8dcc0', '#d8c9a8', '#efe6d0'][i % 3], mantle: ['#6a5a4a', '#5a6a6a', '#7a5a4a'][i % 3], sash: '#6a4a2a', seed: sd }, .44 + .01 * (i % 3)));
  g.add(HUR.group, JO.group, NAD.group, ABI.group, ...ELD.map(o => o.group));
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, ORD = CROWD.map((f, i) => (i * 7) % 31);
  // ---- the people stand at the foot of the mountain in three arcs, facing the altar and the mountain; after the meal they go to their tents
  const FOOT = []; [[7.0, 11], [7.5, 10], [8.0, 10]].forEach(([r, n], q) => { for (let j = 0; j < n; j++) { let p = slotA(r, 62 + 56 * j / (n - 1) + (q === 1 ? 2.2 : 0));
    for (let it = 0; it < 8; it++) for (const [tx, tz] of CTE) { const d = Math.hypot(p[0] - tx, p[1] - tz); if (d < .8) { const k = (.8 - d) / Math.max(d, .01); p = [p[0] + (p[0] - tx) * k, p[1] + (p[1] - tz) * k]; } }
    FOOT.push(p); } });
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const ALTF = [7.2, 4.95];                                                    // where they look: the altar
  const T_HOME = 45.2;                                                         // after the meal the people are at their tents
  CROWD.forEach((f, i) => { const fs = FOOT[ORD[i]], rt = route(0, fs).wait(T_HOME).go(1000, HOME[i]), r7 = i % 7;
    const fc = (tt, p) => p.mv ? null : tt < T_HOME ? toP([p.x, p.z], ALTF) + .05 * Math.sin(tt * .7 + i) : toP([p.x, p.z], SINP) + .05 * Math.sin(tt * .7 + i);
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) },
      aUp((i % 2 ? .85 : .7) * ON(tt, 13.85 + .05 * r7, 14.25 + .05 * r7, 16.0, 16.4)),                // 24:3 they answered: we will do everything
      aUp((i % 2 ? .85 : .7) * ON(tt, 26.85 + .05 * r7, 27.25 + .05 * r7, 28.8, 29.1)),                // 24:7 we will hear and do
      aO(.5 * ON(tt, 29.6, 30.0, 31.2, 31.6)), aF(.4 * ON(tt, 31.9, 32.5, 34.8, 35.3)),
      (i % 3 === 0) ? aF(.3 * ON(tt, 2.0 + .1 * (i % 5), 3.0, 9.0, 10.0)) : {}, (i % 3 === 1) ? aF(.3 * ON(tt, 18.5 + .1 * (i % 5), 19.5, 22.0, 23.0)) : {}, (i % 2 && tt > T_HOME) ? aF(.35 * ON(tt, 58.5, 59.3, 64.0, 65.0)) : {});
    act(f, rt.keys, { show: W_(0, 64.5), sp: KID.includes(f) ? 13.5 : 11, ph: i * 1.7, face: fc, ex: exf }); });
  // ---- 24:1-2 the LORD told Moses: come up with Aaron, Nadab, Abihu and seventy elders, worship from a distance; only Moses comes near
  const MP0 = [6.3, 4.65], CL0 = CLIMB[0];
  const FGP = { AA: [7.0, 5.0], NAD: [7.3, 4.75], ABI: [7.55, 5.1], E: [[6.85, 5.5], [7.15, 5.45], [7.45, 5.55], [7.75, 5.4], [7.0, 5.85], [7.4, 5.85]] };
  const walkIn = (f, p, tArr, from, show, ex, y) => act(f, route(tArr - Math.hypot(p[0] - from[0], p[1] - from[1]) / 1.0, from).go(1.0, p).keys, { show, sp: 8, face: (tt, q) => q.mv ? null : toP(p, MP0), ex, y });
  const FGW = W_(2.0, 10.0);
  const kneelA = (a, b) => tt => aD(.75 * ON(tt, a - .25, a + .3, b - .1, b + .3));
  [[AA, FGP.AA, 3.1], [NAD, FGP.NAD, 3.6], [ABI, FGP.ABI, 4.1]].forEach(([f, p, ta], i) => walkIn(f, p, ta, [p[0] + 1.3, p[1] + 1.1], FGW, tt => mixA({ lx: .06 }, kneelA(6.0, 9.2)(tt)), tt => -.15 * ON(tt, 5.9, 6.4, 9.2, 9.8)));
  ELD.forEach((f, i) => { const p = FGP.E[i]; walkIn(f, p, 4.6 + .12 * i, [p[0] + 1.5, p[1] + 1.0 + .1 * (i % 3)], FGW, tt => mixA({ lx: .06 }, kneelA(6.1 + .08 * i, 9.2)(tt)), tt => -.15 * ON(tt, 6.0 + .08 * i, 6.5, 9.2, 9.8)); });
  const MOR = route(0, MP0).wait(5.7).go(.6, CL0).wait(7.4).go(.95, CLIMB[1]).go(.95, CLIMB[2]).go(.95, CLIMB[3]);
  MOR.wait(10.0).go(1000, [7.2, 5.45]);                                         // 24:3 he came and told the people all the words of the LORD
  const WRP2 = [8.9, 5.3];                                                     // 24:4 Moses wrote down all the words of the LORD (at the lamp, at night)
  MOR.wait(16.4).go(1000, WRP2).wait(18.3).go(1000, [7.9, 5.5]).wait(23.3).go(1000, [7.2, 5.5]).wait(29.0).go(1000, [7.2, 5.62]).wait(35.4).go(1000, [5.95, 4.95]).go(2.1, CLIMB[0]);
  // 24:9 Moses, Aaron, Nadab, Abihu and seventy of the elders went up: one after the other along the zig-zag to the ledge (the ledge group stands facing north-east, where they saw)
  const LDP = (u, w) => [LEDP[0] + (u + w) * .707, LEDP[1] + (u - w) * .707];
  const LG = { MO: LDP(0, .32), AA: LDP(.22, .1), NAD: LDP(-.22, .1), ABI: LDP(.44, -.08), E: [LDP(-.44, -.08), LDP(.18, -.3), LDP(-.18, -.3), LDP(.4, -.5), LDP(-.4, -.5), LDP(0, -.55)], HUR: LDP(.12, -.78), JO: LDP(-.14, -.74) };
  const lfac = p => toP(p, [p[0] + 1, p[1] - 1]);
  const UPM = [[5.95, .1], [6.4, -.25], [6.85, -.5], [7.1, -.52]];                           // above the ledge: the last of the climb (24:13)
  const LED = [[AA, LG.AA], [NAD, LG.NAD], [ABI, LG.ABI], ...ELD.map((f, i) => [f, LG.E[i]])];
  const sitK = tt => ON(tt, 42.9, 43.4, 45.0, 45.3);                          // 24:11 they ate and drank
  MOR.go(2.1, CLIMB[1]).go(2.1, CLIMB[2]).go(2.1, CLIMB[3]).go(2.1, CLIMB[4]).go(2.1, CLIMB[5]).go(2.1, LG.MO).wait(48.6).go(.5, UPM[0]).go(.5, UPM[1]).go(.5, UPM[2]).go(.45, UPM[3]);
  LED.forEach(([f, p], i) => { const S = [6.0 + .2 * ((i + 1) % 4), 4.95 + .18 * Math.floor((i + 1) / 4)], rt = route(35.4, S).wait(35.6 + .09 * i).go(2.1, CL0);
    rt.go(2.1, CLIMB[1]).go(2.1, CLIMB[2]).go(2.1, CLIMB[3]).go(2.1, CLIMB[4]).go(2.1, CLIMB[5]).go(2.1, p);
    act(f, rt.keys, { show: W_(35.4, 64.5), sp: 8, ph: i * 1.7, face: (tt, q) => q.mv ? null : lfac(p) + .06 * Math.sin(tt * .6 + i),
      ex: tt => mixA({ lx: .03 }, aO(.6 * ON(tt, 40.9 + .06 * i, 41.4 + .06 * i, 42.6, 42.95)), aEat(tt, .9 * ON(tt, 43.4 + .12 * i, 43.8 + .12 * i, 44.9, 45.2)), aF(.3 * ON(tt, 45.6, 46.0, 53.0, 53.6))), y: tt => -.13 * sitK(tt) }); });
  act(MO, MOR.keys, { show: W_(0, 54.8), sp: 8, face: (tt, p) => { if (p.mv) return null; if (tt < 5.7) return toP([p.x, p.z], SINP); if (tt < 7.4) return toP([p.x, p.z], [5.0, 3.6]); if (tt < 10.0) return null;
      if (tt < 16.4) return toP([p.x, p.z], [7.2, 8.5]); if (tt < 18.3) return toP([p.x, p.z], [8.2, 5.7]); if (tt < 23.3) return toP([p.x, p.z], [7.2, 5.0]); if (tt < 35.4) return toP([p.x, p.z], [7.2, 8.5]); if (tt < 45.2) return lfac([p.x, p.z]); return lfac([p.x, p.z]); },
    y: tt => -.14 * ON(tt, 16.4, 16.5, 18.2, 18.3) - .13 * sitK(tt),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) },
      aF(.3 * ON(tt, 2.6, 3.0, 5.4, 5.7)), aO(.8 * ON(tt, 10.6, 11.0, 12.4, 12.8)), aF(.4 * ON(tt, 13.4, 13.8, 16.0, 16.3)), aF(.5 * ON(tt, 16.6, 16.9, 18.0, 18.2)), aO(.7 * ON(tt, 19.0, 19.4, 20.8, 21.2)), aO(.6 * ON(tt, 21.4, 21.8, 22.8, 23.1)),
      aF(.5 * ON(tt, 23.6, 23.9, 25.3, 25.6)), aF(.4 * ON(tt, 26.0, 26.4, 28.6, 28.9)), aOne(1.0 * ON(tt, 29.2, 29.6, 31.2, 31.6)), aOne(.6 * ON(tt, 31.9, 32.3, 34.9, 35.3)),
      aO(.6 * ON(tt, 40.9, 41.4, 42.6, 42.95)), aEat(tt, .9 * ON(tt, 43.4, 43.8, 44.9, 45.2)), aO(.85 * ON(tt, 45.8, 46.3, 48.0, 48.5)), aO(.5 * ON(tt, 50.4, 50.8, 53.2, 53.6))) });
  // ---- 24:13-14 Joshua and Hur: they come up to the ledge; Moses and Joshua go on up the mountain, Aaron and Hur wait with the elders
  const JOK = route(45.2, CLIMB[3]).go(1.7, CLIMB[4]).go(1.7, CLIMB[5]).go(1.7, LG.JO).wait(49.0).go(.5, UPM[0]).go(.5, UPM[1]).go(.5, UPM[2]).go(.45, [UPM[3][0] - .22, UPM[3][1] + .06]);
  act(JO, JOK.keys, { show: W_(45.2, 54.8), sp: 8, face: (tt, p) => p.mv ? null : lfac([p.x, p.z]), ex: tt => mixA({ lx: .03 }, aF(.3 * ON(tt, 47.6, 48.0, 48.5, 48.8))) });
  const HURK = route(45.5, CLIMB[3]).go(1.7, CLIMB[4]).go(1.7, CLIMB[5]).go(1.7, LG.HUR);
  act(HUR, HURK.keys, { show: W_(45.5, 64.5), sp: 8, face: (tt, p) => p.mv ? null : lfac([p.x, p.z]), ex: tt => mixA({ lx: .03 }, aF(.3 * ON(tt, 47.8, 48.2, 53.0, 53.6))) });
