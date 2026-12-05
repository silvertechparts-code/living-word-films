  // ================================ the acts (Exodus 25)
  const toP = (a, b) => faceTo(a, b);
  const aUp = k => k > .001 ? { a0x: -2.7 * k, a1x: -2.7 * k, a0z: -.28 * k, a1z: .28 * k } : {};          // both arms raised
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length;
  const CARR = [17, 5, 18, 9, 19, 6, 20, 10, 21, 7, 22, 11];                  // the twelve people who bring the gifts, one gift each (index into CROWD)
  const CT0 = [];                                                           // when each carrier first appears (set below)
  const STAND = CROWD.map((f, i) => i).filter(i => !CARR.includes(i));      // the other nineteen stand round the pile and watch
  const slotG = (r, a) => [GP[0] + r * 1.15 * Math.cos(a * Math.PI / 180), GP[1] + r * .8 * Math.sin(a * Math.PI / 180)];
  const STAND_P = []; [[1.95, 10], [2.45, 9]].forEach(([r, n], q) => { for (let j = 0; j < n; j++) { let p = slotG(r, 62 + 114 * j / (n - 1) + (q ? 6 : 0));
    for (let it = 0; it < 8; it++) for (const [tx, tz] of CTE) { const d = Math.hypot(p[0] - tx, p[1] - tz); if (d < .8) { const k = (.8 - d) / Math.max(d, .01); p = [p[0] + (p[0] - tx) * k, p[1] + (p[1] - tz) * k]; } }
    STAND_P.push(p); } });
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  const T_HOME = 52.0;                                                      // while the lampstand is made (a close shot) the people go back to their tents
  // ---- the people who watch: they face the pile and Moses, then the place of the sanctuary
  STAND.forEach((ci, j) => { const f = CROWD[ci], rt = route(0, STAND_P[j]).wait(T_HOME).go(1000, HOME[ci]), r7 = ci % 7;
    const fc = (tt, p) => p.mv ? null : tt < 19.0 ? toP([p.x, p.z], GP) + .05 * Math.sin(tt * .7 + ci) : tt < T_HOME ? toP([p.x, p.z], SAN) + .05 * Math.sin(tt * .7 + ci) : toP([p.x, p.z], CAMP) + .05 * Math.sin(tt * .7 + ci);
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + ci) }, (ci % 3 === 0) ? aF(.3 * ON(tt, 2.4 + .1 * r7, 3.2, 8.0, 9.0)) : {}, (ci % 3 === 1) ? aF(.3 * ON(tt, 19.5 + .1 * r7, 20.5, 31.0, 32.0)) : {}, (ci % 2 && tt > T_HOME) ? aF(.35 * ON(tt, 58.5, 59.3, 64.0, 65.0)) : {});
    act(f, rt.keys, { show: W_(0, 64.5), sp: KID.includes(f) ? 13.5 : 11, ph: ci * 1.7, face: fc, ex: exf }); });
  // ---- 25:2-7 the people bring the gifts: they walk in from the camp, put each down on the pile (the time is the word of the narration), and go back to their tents
  GIFTS.forEach(([kind, td], i) => { const ci = CARR[i], f = CROWD[ci], a = (36 + 108 * i / 11) * Math.PI / 180, DS = [GP[0] + .62 * Math.cos(a), GP[1] + .52 * Math.sin(a)];
    const ux = CAMP[0] - DS[0], uz = CAMP[1] - DS[1], ul = Math.hypot(ux, uz), vx = ux / ul, vz = uz / ul, lat = .18 * ((i % 3) - 1), at = (d) => [DS[0] + vx * d - vz * lat, DS[1] + vz * d + vx * lat];
    const v = .9, direct = i < 9; let rt;
    if (direct) { const tarr = td - .25, ts = tarr - 2.6 / v; CT0[i] = ts - .01; rt = route(ts, at(2.6)).go(v, DS); }
    else { const ts = 4.6 + .45 * (i - 9), qd = 1.5 + .35 * (i - 9); CT0[i] = ts - .01; rt = route(ts, at(2.8)).go(v, at(qd)).wait(td - qd / v - .15).go(v, DS); }
    rt.wait(td + .9).go(v, HOME[ci]);
    const ts0 = CT0[i];
    act(f, rt.keys, { show: W_(CT0[i], 64.5), sp: KID.includes(f) ? 13.5 : 10, ph: ci * 1.7, face: (tt, p) => p.mv ? null : tt < td + .9 ? toP([p.x, p.z], GP) : toP([p.x, p.z], CAMP),
      ex: tt => mixA({ lx: .02 }, aF(.55 * ON(tt, ts0, ts0 + .3, td - .22, td - .1)), aD(.8 * ON(tt, td - .18, td - .02, td + .35, td + .6))) }); });
  // ---- 25:1-2 Moses stands at the foot of the mountain and speaks to the people; then he looks toward the place where the sanctuary will stand (25:8) and goes to its entrance
  const ENT = [8.0, 5.95];
  const MOR = route(0, MP).wait(19.2).go(.8, ENT);
  act(MO, MOR.keys, { show: t => t < 22.4 || (t >= 38.2 && t < 45.6) || (t >= 57.9 && t < 64.5), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 16.3) return toP([p.x, p.z], [6.2, 8.6]); if (tt < 19.2) return toP([p.x, p.z], SAN); return toP([p.x, p.z], AK); },
    y: tt => -.12 * ON(tt, 39.4, 39.9, 44.4, 45.0),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 0.6, 1.0, 2.0, 2.3)), aO(.8 * ON(tt, 2.5, 2.9, 4.0, 4.4)), aF(.3 * ON(tt, 5.0, 5.4, 7.8, 8.2)), aOne(.9 * ON(tt, 16.7, 17.1, 18.8, 19.15)), aF(.3 * ON(tt, 21.8, 22.1, 22.3, 22.4)),
      aO(.6 * ON(tt, 39.8, 40.3, 41.4, 41.9)), aF(.5 * ON(tt, 42.3, 42.8, 44.8, 45.4)), aF(.4 * ON(tt, 58.5, 59.0, 64.0, 65.0))) });
