  // ================================ the acts (Exodus 16)
  const HS_ = 0;
  const K = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  // ---- the people of the camp: the same thirty-one as in Episodes 60 to 65
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, TST = 17, PF = 18, POTID = [18, 12, 9, 22, 6, 25];
  const ORD = CROWD.map((f, i) => (i * 7) % 31);
  const WEST = CROWD.map((f, i) => [-3.4 + ((i * 5) % 7) * .22, 8.2 + ((i * 3) % 6) * .26]);
  // ---- the assembly in front of Moses and Aaron (16:2-3): four arcs facing north
  const ROW0 = [2, 5, PF, 0, 19, 3], REST = CROWD.map((f, i) => i).filter(i => !ROW0.includes(i)), ROWS = [ROW0, REST.slice(0, 8), REST.slice(8, 17), REST.slice(17)];
  const AS = []; ROWS.forEach((row, r) => { const R = [1.1, 1.55, 2.0, 2.45][r], n = row.length, sp = [100, 112, 116, 116][r] / (n - 1); row.forEach((i, k) => { const a = ((k - (n - 1) / 2) * sp + (r % 2 ? 0 : 0)) * Math.PI / 180; AS[i] = [MOSP[0] + R * Math.sin(a) + ((i * 5) % 3 - 1) * .04, MOSP[1] + R * Math.cos(a) + ((i * 3) % 4 - 1.5) * .03]; }); });
  // the column that arrives along the shore of the sea (16:1)
  const PL = [[12.0, 5.7], [11.0, 6.5], [9.4, 7.0], [7.6, 7.6]], PLL = [0]; for (let q = 1; q < PL.length; q++) PLL.push(PLL[q - 1] + Math.hypot(PL[q][0] - PL[q - 1][0], PL[q][1] - PL[q - 1][1]));
  const plAt = d => { d = clamp(d, 0, PLL[PLL.length - 1]); let q = 1; while (q < PL.length - 1 && d > PLL[q]) q++; const u = (d - PLL[q - 1]) / (PLL[q] - PLL[q - 1]); return [lerp(PL[q - 1][0], PL[q][0], u), lerp(PL[q - 1][1], PL[q][1], u), q]; };
  const ordC = CROWD.map((f, i) => i).sort((a, b) => Math.hypot(AS[a][0] - 7.6, AS[a][1] - 7.6) - Math.hypot(AS[b][0] - 7.6, AS[b][1] - 7.6)), RK = []; ordC.forEach((i, k) => { RK[i] = k; });
  // the places at the tents, in the evening
  const HOME = CROWD.map((f, i) => { const [tx, tz] = CTE[i % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, o = .95 + .2 * Math.floor(i / 10), p = ((i * 5) % 7 - 3) * .15; return [tx + ux * o - uz * p, tz + uz * o + ux * p]; });
  // the places on the field: the dew, the flakes and the gatherers (16:14-16)
  const GP = [], G6 = [], TSTAND = [2.15, 7.95];
  { const rr = rng(7010), cands = []; for (let tr = 0; tr < 6000 && cands.length < 1500; tr++) { const x = CAMP[0] + (rr() * 2 - 1) * 5.4, z = CAMP[1] + (rr() * 2 - 1) * 2.9; if (inField(x, z) && Math.hypot(x - MOSP[0], z - MOSP[1]) > .55 && Math.hypot(x - TSTAND[0], z - TSTAND[1]) > .5 && Math.hypot(x - SPB[0], z - SPB[1]) > .5 && Math.hypot(x - SLAB[0], z - SLAB[1]) > .6) cands.push([x, z]); }
    const spots = [[2.55, 8.3]]; while (spots.length < NC) { let best = null, bd = -1; for (const c of cands) { let md = 1e9; for (const s of spots) md = Math.min(md, Math.hypot(c[0] - s[0], c[1] - s[1])); if (md > bd) { bd = md; best = c; } } spots.push(best); }
    const free = spots.slice(1), mine = []; mine[TST] = spots[0];
    CROWD.map((f, i) => i).filter(i => i !== TST).sort((a, b) => ORD[a] - ORD[b]).forEach(i => { let bj = 0, bd = 1e9; free.forEach((s, j) => { const d = Math.hypot(s[0] - HOME[i][0], s[1] - HOME[i][1]); if (d < bd) { bd = d; bj = j; } }); mine[i] = free[bj]; free.splice(bj, 1); });
    for (let i = 0; i < NC; i++) GP[i] = mine[i];
    const used = []; for (let i = 0; i < NC; i++) { let ok = null; for (let k = 0; k < 16 && !ok; k++) { const a = i * 1.1 + k * .8, r = .5 + .1 * (k % 3), x = GP[i][0] + r * Math.cos(a), z = GP[i][1] + r * Math.sin(a); if (inField(x, z) && !used.some(u => Math.hypot(u[0] - x, u[1] - z) < .32)) ok = [x, z]; } G6[i] = ok || [GP[i][0] + .4, GP[i][1] + .2]; used.push(G6[i]); } }
  const SABP = [[3.0, 7.85], [5.5, 8.1], [4.4, 9.35]], SABW = [3, 21, 26];                   // the three who go out on the sabbath and find nothing (16:27)
  const HERO = [3.25, 8.02], HPOS = { 5: [3.25, 7.68], 0: [3.68, 8.02], 1: [2.85, 8.1] };      // the woman, the child and the basket of manna in the close shot
  const HOME2 = CROWD.map((f, i) => { const [tx, tz] = CTE[(i + 4) % 10], dx = CAMP[0] - tx, dz = CAMP[1] - tz, dl = Math.hypot(dx, dz), ux = dx / dl, uz = dz / dl, p = ((i * 3) % 5 - 2) * .16; return [tx + ux * 1.1 - uz * p, tz + uz * 1.1 + ux * p]; });
  // ---- Moses (16:2-12, 16:15-19) and Aaron (16:33-34)
  const tkA = [], tk6 = [], CROWD_KEYS = [];
  const mFace = tt => faceTo(MOSP, [CAMP[0], CAMP[1] + .5]);
  const MOR = route(0, MOSP); MOR.wait(57.9).go(1.4, [.8, 7.7]);
  act(MO, MOR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : mFace(tt), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) },
    aO(.45 * ON(tt, 2.8, 3.8, 11.4, 12.4)), aU(.72 * ON(tt, 13.2, 14.2, 18.6, 19.6)), aF(.3 * ON(tt, 20.0, 21.0, 25.0, 26.0)), aP(.6 * ON(tt, 33.0, 33.8, 35.4, 36.2)), aO(.5 * ON(tt, 36.9, 37.6, 40.0, 40.8)), aF(.3 * ON(tt, 41.2, 42.0, 46.0, 46.8)), aO(.4 * ON(tt, 47.2, 48.0, 51.0, 52.0)), aF(.3 * ON(tt, 53.0, 54.0, 58.0, 58.6))) });
  const AAR = route(0, AARP); AAR.wait(52.8).go(1.2, [3.95, 6.85]).wait(58.0).go(1.4, [1.4, 8.0]);
  act(AA, AAR.keys, { show: W_(0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : (tt < 53.0 ? faceTo(AARP, [CAMP[0], CAMP[1] + .5]) : faceTo([3.95, 6.85], SLAB)), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 1) },
    aO(.35 * ON(tt, 3.2, 4.2, 11.4, 12.4)), aF(.3 * ON(tt, 13.0, 14.0, 19.0, 20.0)), aE(.6 * ON(tt, 52.6, 53.2, 55.8, 56.4)), aF(.3 * ON(tt, 56.6, 57.4, 58.0, 58.6))) });
  // ---- every one of the people has a route: the column, the assembly, the tents, the field, the second gathering, the sabbath, the road
  CROWD.forEach((f, i) => {
    const kid = KID.includes(f), v = (kid ? 1.0 : .95) + ((i * 3) % 5) * .02, sd = Math.max(0, (NC - 1 - RK[i]) * .165), p0 = plAt(sd), rt = route(0, [p0[0], p0[1]]);
    for (let q = p0[2]; q < PL.length; q++) rt.go(v, PL[q]); rt.go(v, AS[i]); const tAr = rt.keys[rt.keys.length - 1][0];
    rt.wait(19.9 + ORD[i] * .05).go(1.2, HOME[i]);
    rt.wait(30.2 + ORD[i] * .06).go(kid ? 1.1 : 1.3, GP[i]); tkA[i] = Math.max(37.6 + ORD[i] * .07, rt.keys[rt.keys.length - 1][0] + .3);
    if (i === TST) { rt.wait(39.4).go(1.3, TSTAND); rt.wait(44.0).go(1.2, G6[i]); }
    else rt.wait(43.5 + ORD[i] * .04).go(1.1, G6[i]);
    tk6[i] = Math.max(44.8 + ORD[i] * .04, rt.keys[rt.keys.length - 1][0] + .3);
    const sab = SABW.indexOf(i);
    if (sab >= 0) rt.wait(48.9).go(1.1, SABP[sab]);
    else if (i in HPOS) rt.wait(49.0 + .2 * i).go(1.1, HPOS[i]);
    else rt.wait(tk6[i] + 2.5).go(1.3, HOME2[i]);
    rt.wait(57.8 + ORD[i] * .04).go(1.4, WEST[i]);
    CROWD_KEYS[i] = rt.keys;
    const kneelF = tt => Math.max(ON(tt, tkA[i], tkA[i] + .6, tkA[i] + 3.4, tkA[i] + 4.0) * (i === TST ? ON(tt, 0, 0, 39.0, 39.6) : 1), ON(tt, tk6[i], tk6[i] + .5, tk6[i] + 1.9, tk6[i] + 2.4), i in HPOS ? ON(tt, 50.6 + .15 * i, 51.2 + .15 * i, 99, 100) * (i === 1 ? .0 : 1) : 0);
    const fc = (tt, p) => { if (p.mv) return null;
      if (tt < 19.9) return tt > tAr + .2 ? faceTo([p.x, p.z], MOSP) + .04 * Math.sin(tt * .8 + i) : null;
      if (tt >= 33.0 && tt < 36.9 && tt > tkA[i] - 5) return faceTo([p.x, p.z], MOSP) + .05 * Math.sin(tt + i);
      if (i === TST && tt >= 40.0 && tt < 44.0) return faceTo([p.x, p.z], SPB) + .5 * ON(tt, 40.6, 41.1, 43.4, 44.0);
      if (i === 5 && tt >= 50.6 && tt < 58.0) return 0;
      if (i === 0 && tt >= 50.6 && tt < 58.0) return -Math.PI / 2;
      if (i === 1 && tt >= 50.6 && tt < 58.0) return Math.PI / 2;
      if (sab >= 0 && tt >= 49.5) return faceTo([p.x, p.z], [p.x + .2, p.z + 1.0]) + .5 * Math.sin(tt * .9 + i);
      return null; };
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) },
      (i % 3 === 0) ? aU(.5 * ON(tt, 3.4 + .1 * (RK[i] % 6), 4.2 + .1 * (RK[i] % 6), 6.8, 7.8)) : {},
      (i % 2) ? aO(.55 * ON(tt, 4.6 + .06 * (RK[i] % 5), 5.4 + .06 * (RK[i] % 5), 11.0, 12.0)) : aP(.5 * ON(tt, 6.4 + .06 * (RK[i] % 7), 7.2, 11.2, 12.2)),
      aF(.35 * ON(tt, 13.0 + .05 * (i % 5), 14.0, 19.0, 19.8)),
      (i % 3 === 1) ? aE(.5 * ON(tt, 23.0 + .06 * (i % 6), 23.8, 25.0, 25.8)) : {},
      (i % 2) ? aO(.5 * ON(tt, 33.2 + .05 * (i % 6), 33.9, 36.0, 36.8)) : ((i % 5 === 0) ? aP(.5 * ON(tt, 33.4, 34.0, 36.0, 36.8)) : {}),
      (i === TST) ? { a1x: -2.0 * ON(tt, 40.8, 41.3, 43.3, 43.9), a1z: -.1 * ON(tt, 40.8, 41.3, 43.3, 43.9) } : {},
      aD(.5 * Math.max(ON(tt, tkA[i] + .2, tkA[i] + .7, tkA[i] + 3.2, tkA[i] + 3.8), ON(tt, tk6[i] + .2, tk6[i] + .6, tk6[i] + 1.8, tk6[i] + 2.3))),
      (sab >= 0) ? aO(.55 * ON(tt, 50.0, 50.8, 52.0, 52.8)) : {},
      (i === 5) ? aD(.55 * ON(tt, 51.4, 52.0, 55.0, 55.8)) : {},
      (i === 0) ? aOne(.7 * ON(tt, 52.6, 53.2, 55.0, 55.8)) : {},
      aF(.3 * ON(tt, 56.2, 57.0, 58.0, 58.6)));
    act(f, rt.keys, { show: W_(0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: fc, y: tt => -.1 * kneelF(tt), ex: tt => { const e = exf(tt), k = kneelF(tt); return k > .001 ? { ...e, lx: (e.lx || 0) + .95 * k } : e; } });
  });
  // ---- the hero basket of manna and the baskets of the gatherers (16:16-18, 16:22)
  { let n = 0;
    for (let i = 0; i < NC; i++) { const kid = KID.includes(CROWD[i]), s = kid ? 1.2 : 1.5;
      BK[n++] = { x: GP[i][0] + .26, z: GP[i][1] + .1, r: i * 1.3, s, t0: tkA[i] + .5, h0: tkA[i] + 1.0, h1: tkA[i] + 3.2, tv: 44.1 + (i % 7) * .05 };
      BK[n++] = { x: G6[i][0] + .26, z: G6[i][1] + .1, r: i * 1.7, s, t0: tk6[i] + .4, h0: tk6[i] + .7, h1: tk6[i] + 1.9, tv: tk6[i] + 2.4 + (i % 7) * .03 };
      BK[n++] = { x: G6[i][0] - .28, z: G6[i][1] + .16, r: i * 2.1, s, t0: tk6[i] + .5, h0: tk6[i] + .8, h1: tk6[i] + 2.0, tv: tk6[i] + 2.4 + (i % 5) * .03 }; }
    SABP.forEach((p, j) => { BK[n++] = { x: p[0] + .2, z: p[1] + .06, r: j, s: 1.5, t0: 49.0, h0: 1e9, h1: 1e9 + 1, tv: 59.0 }; });
    BK[n++] = { x: HERO[0], z: HERO[1], r: .4, s: 2.1, t0: 49.8, h0: 50.3, h1: 51.4, tv: 1e9 }; }
  const mannaG = spriteGlow(HERO[0], hC(HERO[0], HERO[1]) + .14, HERO[1], 1.1, 0xffe8b0, 0); mannaG.visible = false; g.add(mannaG);
  // ---- the dew and the flakes
  { const rr = rng(6990); let n = 0; for (let tr = 0; tr < 8000 && n < DEWN; tr++) { const x = CAMP[0] + (rr() * 2 - 1) * 5.4, z = CAMP[1] + (rr() * 2 - 1) * 2.9; if (!inField(x, z)) continue; DEWP.push({ x, y: hC(x, z) + .012, z, s: .013 + .014 * rr(), f: rr(), ph: rr() * 6.28 }); n++; } }
  { const rr = rng(6991); let n = 0;
    for (let tr = 0; tr < 40000 && n < FLN; tr++) { const x = CAMP[0] + (rr() * 2 - 1) * 5.4, z = CAMP[1] + (rr() * 2 - 1) * 2.9; if (!inField(x, z)) continue;
      const setB = n >= 400, S = setB ? G6 : GP; let bi = 0, bd = 1e9; S.forEach((p, j) => { const d = Math.hypot(x - p[0], z - p[1]); if (d < bd) { bd = d; bi = j; } }); if (bd > 1.25) continue;
      const tkk = setB ? tk6[bi] : tkA[bi];
      FLS.push({ x, y: hC(x, z) + .004, z, r: rr() * 3.14, s: .04 + .03 * rr(), ts: setB ? 44.2 + rr() * 1.1 : 28.6 + rr() * 1.3, tv: tkk + .5 + 2.2 * Math.min(1, bd / 1.0) }); n++; }
    if (n < FLN) throw new Error('flakes: ' + n); }
