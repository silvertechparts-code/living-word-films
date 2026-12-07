  // ================================ the acts (Exodus 36)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31: all the people of the camp (0-4 children, 5-8 women, 9-16 men, 17-30 Hebrews)
  // a path through windows: [t0, t1, [p, q, ...], 'eq'?]: the points are reached at equal distances (at equal times with 'eq'); a window with a single place is a stay; the jump to the next window falls in the millisecond before the cut
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const within8 = wins => t => wins.some(([a, b]) => t >= a && t < b);
  const DOORP = (i) => { const ti = i % 10, sl = Math.floor(i / 10), [cx, cz, d] = CTE[ti], dd = d * Math.PI / 180, dx = Math.cos(dd), dz = -Math.sin(dd), px = -dz, pz = dx, r = .78 + .15 * (sl % 2), lat = (sl - 1) * .24 + (ti % 2 ? .05 : -.05); return [cx + dx * r + px * lat, cz + dz * r + pz * lat]; };
  const MCp = D86.MC, dist2 = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]), CPC = [4.0, 8.9], WALK = 1.05, lp = (a, b, f) => [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
  const CHK = (nm, w) => { for (let q = 1; q < w.length; q++) if (!(w[q][0] >= w[q - 1][0] - 1e-9 && w[q][0] < w[q][1])) throw new Error('window ' + nm + ' ' + q + ' ' + JSON.stringify(w[q - 1].slice(0, 2)) + JSON.stringify(w[q].slice(0, 2))); if (!(w[0][0] < w[0][1])) throw new Error('window ' + nm + ' 0'); };
  // ---- Moses stands at the east end of the work table (36:1-38); he passes three bundles to the craftsmen (8.7-12.0), listens to them (18.4-20), sends the herald (22.8-25)
  const MOSEG = [[0, 62.9, [MCp]]];
  const MBT = [8.65, 9.95, 11.2];                       // when Moses holds the bundle j in his hand (for .75 s), then it goes to the table
  act(MO, pth(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => toP([p.x, p.z], tt >= 22.6 && tt < 33 ? [5.0, 8.8] : [4.5, 8.4]),
    ex: tt => mixA({ lx: .012 * Math.sin(tt * 1.2) }, { s: 1 + .006 * Math.sin(tt * 1.4) },
      aOne(.85 * ON(tt, MBT[0] - .1, MBT[0] + .25, MBT[0] + .8, MBT[0] + 1.1)), aOne(.85 * ON(tt, MBT[1] - .1, MBT[1] + .25, MBT[1] + .8, MBT[1] + 1.1)), aOne(.85 * ON(tt, MBT[2] - .1, MBT[2] + .25, MBT[2] + .8, MBT[2] + 1.1)),
      aO(.5 * ON(tt, 18.5, 19.0, 20.0, 20.8)), aP(.5 * ON(tt, 23.2, 23.7, 24.6, 25.1)), aO(.4 * ON(tt, 28.2, 28.8, 30.0, 30.8)), aF(.3 * ON(tt, 33.0, 34.0, 52.0, 53.0)), aO(.35 * ON(tt, 57.0, 57.6, 60.0, 61.0))) });
  // ---- the six workers stand north of the table, facing the camera: 17, 19, Bezalel, Oholiab, 21, 23. Bezalel and Oholiab are at the table from the first frame; the four others come out of their tents (2.4-4.3: "every skilled worker").
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel: a tan tunic, a blue sash, bare head, dark curls and beard
  const OHO = PROPT(5832, { pants: '#e0d4b8', top: '#5a7a5a', skin: '#a8714a', hair: '#241610', beard: '#2a1a10', cloth: '#efe6d0', sash: '#7a3a90' }, .43);       // Oholiab: a green tunic, a purple sash, a pale head cloth
  const WRK = D86.WORKERS.map((ci, k) => ({ f: CROWD[ci], ci, x: D86.WORKX[[0, 1, 4, 5][k]], key: [0, 1, 4, 5][k] }));
  const WKP = i => [D86.WORKX[i], D86.WORKZ];                                              // the place at the table of the worker i (0-5)
  const MSP = [[4.8, 8.62], [5.05, 8.7], [4.55, 8.64], [5.3, 8.78]];                       // where four craftsmen stand when they come to Moses
  const RKP = [[2.42, 9.55], [2.42, 9.28], [3.0, 9.2], [3.4, 9.2], [4.0, 9.28], [4.0, 9.55]]; // at the rack of the curtains, per worker (0-5)
  const FRP = [[4.15, 9.4], [4.15, 9.9], [5.35, 9.35], [5.35, 9.85], [4.15, 10.3], [5.35, 10.3]];   // at the frames, per worker (0-5)
  const WWIN = (i, home) => { const T = WKP(i), M = (i === 0 ? null : i === 1 ? MSP[2] : i === 2 ? MSP[0] : i === 3 ? MSP[1] : i === 4 ? MSP[3] : null), w = [];
    if (home) w.push([0, 2.4 + .08 * i, [home]], [2.4 + .08 * i, 4.2 + .05 * i, [home, T]]); else w.push([0, 4.2, [T]]);
    let at = T;
    if (M) { w.push([w[w.length - 1][1], 16.6 + .06 * i, [T]], [16.6 + .06 * i, 18.3 + .05 * i, [T, M]], [18.3 + .05 * i, 30.5 + .05 * i, [M]], [30.5 + .05 * i, 32.9 + .05 * i, [M, T]], [32.9 + .05 * i, 35.6 + .05 * i, [T]]); }
    else w.push([w[w.length - 1][1], 35.6 + .05 * i, [T]]);
    w.push([35.6 + .05 * i, 37.0 + .05 * i, [T, RKP[i]]], [37.0 + .05 * i, 43.0 + .05 * i, [RKP[i]]], [43.0 + .05 * i, 44.4 + .05 * i, [RKP[i], FRP[i]]], [44.4 + .05 * i, 62.9, [FRP[i]]]);
    CHK('w' + i, w); return w; };
  const WORKACT = (f, i, wins) => act(f, pth(wins), { show: within8(wins), sp: 8, ph: i * 1.1 + .3,
    face: (tt, p) => { if (p.mv) return null; if (tt < 36.0) { const nearM = dist2([p.x, p.z], MCp) < .9; return nearM ? toP([p.x, p.z], MCp) : toP([p.x, p.z], [p.x + .1 * Math.sin(tt * .5 + i), p.z + 1.0]); } if (tt < 43.0) return toP([p.x, p.z], [D86.LR[0], D86.LR[1] + .1]); return toP([p.x, p.z], [D86.TS[0], D86.TS[1] - .1]) + .03 * Math.sin(tt * .6 + i); },
    ex: tt => { const wk = ON(tt, 4.6, 5.2, 16.2, 16.8) * .8 + ON(tt, 33.4, 34.0, 35.8, 36.4) * .6 + ON(tt, 37.4, 38.0, 42.6, 43.2) * .9 + ON(tt, 44.8, 45.4, 59.0, 60.0) * .9, hr = ON(tt, 4.4, 4.9, 5.7, 6.2) * (i === 1 ? 1 : 0), ob = ON(tt, 18.5, 19.0, 20.4, 21.0) * (i === 2 ? 1 : 0);
      return mixA({ lx: .012 + .008 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + i) }, aF(.75 * wk), wk > .01 ? { a0x: .12 * wk * Math.sin(tt * 7 + i * 2), a1x: .1 * wk * Math.sin(tt * 6 + i) } : {}, aF(.35 * hr), aOne(.8 * ob)); } });
  WRK.forEach(o => WORKACT(o.f, o.key, WWIN(o.key, DOORP(o.ci))));
  WORKACT(BEZ, 2, WWIN(2, null)); WORKACT(OHO, 3, WWIN(3, null));
  // ---- the herald (36:6): Moses has it proclaimed through the camp; he takes the message at 24.8 and walks the round of the camp (25.0-32.6) with his staff
  const HF = CROWD[D86.HERALD], HH = DOORP(D86.HERALD), HPT = D86.HERALD_PATH, HM = [5.0, 8.75];
  const HWINS = [[0, 22.5, [HH]], [22.5, 24.8, [HH, HM]], [24.8, 25.1, [HM]], [25.1, 32.6, HPT], [32.6, 35.2, [HPT[HPT.length - 1], HH]], [35.2, 62.9, [HH]]]; CHK('herald', HWINS);
  act(HF, pth(HWINS), { show: within8(HWINS), sp: 11, ph: 2.2,
    face: (tt, p) => { if (p.mv) return null; if (tt >= 24.0 && tt < 25.2) return toP([p.x, p.z], MCp); return toP([p.x, p.z], CPC) + .04 * Math.sin(tt * .7); },
    ex: tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + 2) }, { s: 1 + .006 * Math.sin(tt * 1.4 + 2) }, aP(.75 * ON(tt, 25.5, 25.9, 31.5, 32.2))) });
  // ---- the people carry the gifts to the two heaps again and again (36:3: "morning after morning"): a trip lasts a few seconds; the last trip is stopped by the call of the herald and the bundles are set down where they stand (36:6-7)
  const BP = new Map(), BMESH = [];
  D86.BEARERS.forEach((ci, n) => { const rank = D86.RANK[n], home = DOORP(ci), isW = ci % 2 === 0, hp = isW ? D86.HW : D86.HE, kid = KID.includes(CROWD[ci]);
    const stand = [hp[0] + (((ci * .618) % 1) - .5) * .6 + (isW ? -.08 : .08), hp[1] + .5 + ((ci * .37) % 1) * .18], d = dist2(home, stand), tw = d / WALK, trips = []; let t = 9.0 + .11 * rank;
    while (t + tw < 24.6 && trips.length < 3) { const ta = t + tw, tr = ta + .35 + tw; trips.push({ ts: t, ta, tr, mesh: null }); t = tr + .25; }
    const tl = 28.2 + .035 * rank, tsF = Math.max(t, tl - .8 * d / WALK), low = tsF < tl - .3 ? { ts: tsF, tl, P: lp(home, stand, clamp((tl - tsF) * WALK / d, .2, .8)), mesh: null } : null;
    const w = []; let tc = 0; trips.forEach(tp => { w.push([tc, tp.ts, [home]], [tp.ts, tp.ta, [home, stand]], [tp.ta, tp.ta + .35, [stand]], [tp.ta + .35, tp.tr, [stand, home]]); tc = tp.tr; });
    let tEnd;
    if (low) { w.push([tc, low.ts, [home]], [low.ts, low.tl, [home, low.P]], [low.tl, low.tl + 2.4 + .03 * rank, [low.P]]); const t1 = low.tl + 2.4 + .03 * rank, t2 = t1 + dist2(low.P, home) / WALK; w.push([t1, t2, [low.P, home]]); tEnd = t2; }
    else tEnd = tc;
    w.push([tEnd, 62.9, [home]]); const ww = w.filter(x => x[1] > x[0]); CHK('b' + ci, ww);
    trips.forEach((tp, j) => { tp.mesh = mkBun(ci + j); BMESH.push(tp.mesh); const a = ci * 2.1 + j * 1.3, r = .22 + .2 * (((ci + j * 3) % 5) / 5); tp.L = [hp[0] + Math.cos(a) * r, hC(hp[0], hp[1]) + .035 + .03 * ((ci + j) % 2), hp[1] + Math.sin(a) * r * .8]; });
    if (low) { low.mesh = mkBun(ci + 3); BMESH.push(low.mesh); }
    BP.set(ci, { ci, home, stand, trips, low, kid, ww, isW, hp }); });
  D86.BEARERS.forEach(ci => { const b = BP.get(ci), f = CROWD[ci], ph = ci * 1.7;
    act(f, pth(b.ww), { show: within8(b.ww), sp: b.kid ? 13.5 : 11, ph,
      face: (tt, p) => { if (p.mv) return null; if (dist2([p.x, p.z], b.stand) < .15) return toP([p.x, p.z], b.hp); if (b.low && tt >= b.low.tl && tt < b.low.tl + 2.4 && dist2([p.x, p.z], b.low.P) < .15) return toP([p.x, p.z], HM) + .03 * Math.sin(tt * .7 + ci); return toP([p.x, p.z], CPC) + .04 * Math.sin(tt * .7 + ci); },
      ex: tt => { let car = 0; b.trips.forEach(tp => { car = Math.max(car, ON(tt, tp.ts + .1, tp.ts + .4, tp.ta - .05, tp.ta + .15)); }); if (b.low) car = Math.max(car, ON(tt, b.low.ts + .1, b.low.ts + .4, b.low.tl - .05, b.low.tl + .25));
        return mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + ci) }, { s: 1 + .006 * Math.sin(tt * 1.4 + ph) }, aF(.9 * car)); } }); });
  // ---- the glow on the heart of the worker whose heart moved him (36:2): fixed to the chest of worker 19
  CROWD[HRT].group.add(hrtG); hrtG.position.set(0, .68, .2); hrtG.scale.set(.5, .5, 1);
  // ---- what is added to the figures: the bundles (carried, landed at the heaps, set down), the bundles Moses passes on, the staff of the herald
  const post86 = t => {
    TP.forEach(f => { f.group.visible = false; }); ofc.group.visible = false;
    BP.forEach(b => { const f = CROWD[b.ci], ks = b.kid ? .7 : 1, s = f.group.scale.y, ry = f.group.rotation.y, px = f.group.position.x, py = f.group.position.y, pz = f.group.position.z, sx = px + Math.sin(ry) * .26 * s, sy = py + .6 * s, sz = pz + Math.cos(ry) * .26 * s;
      b.trips.forEach(tp => { const m = tp.mesh;
        if (t < tp.ts + .1) { m.visible = false; return; }
        m.visible = true;
        if (t < tp.ta + .1) { m.rotation.set(0, ry, 0); m.position.set(sx, sy, sz); m.scale.setScalar(nsm(ks * smooth(tp.ts + .1, tp.ts + .35, t))); }
        else { const q = clamp((t - tp.ta - .1) / .45), e = q * q * (3 - 2 * q); if (!tp.S) tp.S = [sx, sy, sz, ry]; m.position.set(lerp(tp.S[0], tp.L[0], e), lerp(tp.S[1], tp.L[1], e) + .16 * Math.sin(Math.PI * q), lerp(tp.S[2], tp.L[2], e)); m.rotation.y = lerp(tp.S[3], b.ci * 1.3, e); m.scale.setScalar(ks * lerp(1, .8, e)); } });
      if (b.low) { const m = b.low.mesh, tl = b.low.tl;
        if (t < b.low.ts + .1) { m.visible = false; }
        else { m.visible = true;
          if (t < tl + .1) { m.rotation.set(0, ry, 0); m.position.set(sx, sy, sz); m.scale.setScalar(nsm(ks * smooth(b.low.ts + .1, b.low.ts + .35, t))); b.low.S = [sx, sy, sz, ry]; }
          else { const q = clamp((t - tl - .1) / .5), e = q * q * (3 - 2 * q), S = b.low.S || [sx, sy, sz, ry], G2 = [S[0] + Math.sin(S[3]) * .06, hC(S[0], S[2]) + .03, S[2] + Math.cos(S[3]) * .06]; m.position.set(lerp(S[0], G2[0], e), lerp(S[1], G2[1], e), lerp(S[2], G2[2], e)); m.rotation.y = lerp(S[3], b.ci * .7, e); m.scale.setScalar(ks * lerp(1, .9, e)); } } } });
    // Moses passes three bundles over to the table
    MBUN.forEach((m, j) => { const t0 = MBT[j], tgt = [D86.WT[0] + (TBUN[j][0] - D86.WT[0]), WTY + WTH + .045, D86.WT[1] + TBUN[j][1]], hand = [MCp[0] - .22, hC(MCp[0], MCp[1]) + .22, MCp[1] + .1];
      if (t < t0 + .05) m.visible = false; else if (t < t0 + .8) hold(MO, 1, m, [-.3, 1, .2], true), m.scale.setScalar(nsm(smooth(t0 + .05, t0 + .3, t)));
      else { const q = clamp((t - t0 - .8) / .45), e = q * q * (3 - 2 * q); m.visible = true; m.scale.setScalar(1); m.position.set(lerp(hand[0], tgt[0], e), lerp(hand[1], tgt[1], e) + .12 * Math.sin(Math.PI * q), lerp(hand[2], tgt[2], e)); m.rotation.y = .4 * j; } });
    hold(HF, 1, stH, [0, 1, .06], t > 24.3 && HF.group.visible);
  };
