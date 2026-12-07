  // ---- Exodus 36 (36:1-38; the NRSV-CE verse numbers). Bezalel, Oholiab and every skilled person whose heart moved them begin the work the LORD has commanded (36:1-2); Moses gives them all the contributions the Israelites had brought, and the people bring more, morning after morning (36:3);
  // the artisans come to Moses and say that the people are bringing much more than is needed (36:4-5); Moses has it proclaimed through the camp that no one, man or woman, is to make any more contributions for the sanctuary, and the people stop, because what they had was more than enough (36:6-7);
  // the workers make ten curtains of fine linen with cherubim woven in and a tent of goat hair over them (36:8-19); the frames of acacia wood on silver bases, with bars, overlaid with gold (36:20-34); the veil with cherubim and the screen for the entrance, hung on gold-covered columns (36:35-38).
  // Cinematic interpretation (Scripture gives none of the pictures): the work table, the two heaps of gifts, the rack of the ten curtains and the frames set up in the camp are a model of the dwelling in diorama scale; no figure and no face of God.
  const D86 = __D86__;
  const nsm = x => Math.max(.001, x);
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };
  const VW = [];                                                       // (no light over the summit: Moses speaks to the people)
  const WTp = D86.WT, WTL = D86.WTL, WTW = D86.WTW, WTH = D86.WTH, WTY = hC(WTp[0], WTp[1]);
  const HWp = D86.HW, HEp = D86.HE, LRp = D86.LR, LRW = D86.LRW, LRH = D86.LRH, LRY = hC(LRp[0], LRp[1]), TSp = D86.TS, TSW = D86.TSW, TSL = D86.TSL, TSH = D86.TSH, TSY = hC(TSp[0], TSp[1]);
  // ---------------- the work table: a long board on trestles with cloth, yarn and tools on it; it stands from the first frame
  const tableM = mkM(8601, b => {
    b.box('#8e6e3c', [0, WTH, 0], [WTL, .03, WTW], [0, 0, 0], .03);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * (WTL / 2 - .09), WTH / 2, sz * (WTW / 2 - .035)], [.04, WTH, .04], [0, 0, 0], .03);
    b.box('#6a4a2a', [0, .06, 0], [WTL - .2, .018, .022], [0, 0, 0], .03);
    [[-.8, '#efe6d0'], [-.66, '#a8564a'], [-.52, '#3a5aa0']].forEach(([x, c], k) => b.add(G.cyl6, c, [x, WTH + .03, .02 * (k - 1)], [.03, .13, .03], [0, 0, Math.PI / 2], .02));
    b.add(G.ico1, '#efe6d0', [.62, WTH + .05, .03], [.05, .04, .05], [0, 0, 0], .04); b.add(G.ico1, '#7a3a90', [.72, WTH + .045, -.02], [.04, .035, .04], [0, 0, 0], .04);
    b.box('#6a4a2a', [.3, WTH + .02, -.07], [.1, .01, .012], [0, .4, 0], .02); b.box('#b8bcc4', [.12, WTH + .018, .06], [.07, .006, .012], [0, -.3, 0], .02);
    b.box('#d9a62e', [-.2, WTH + .03, .02], [.07, .03, .04], [0, .2, 0], .02); b.box('#f0c850', [-.2, WTH + .058, .02], [.06, .026, .036], [0, -.1, 0], .02); }, true);
  tableM.position.set(WTp[0], WTY, WTp[1]);
  // ---------------- the two heaps of gifts: bales of wool, linen, skins and logs in the west; gold, silver, bronze, jars and gems in the east; they grow while the people bring (36:3) and overflow at "much more than is needed" (36:5)
  const mkMound = (sd, kind) => mkM(sd, b => { const R = rng(sd + 7);
    const cw = ['#3a2c22', '#4a382c', '#efe6d0', '#e8dcc0', '#9a5a3a', '#b06a44', '#8a6a3a'], ce = ['#d9a62e', '#f0c850', '#c4c9d2', '#e4e8ee', '#c8804a', '#b8763a', '#a8564a', '#3aa0d0'];
    for (let k = 0; k < 40; k++) { const a = k * 2.399, r = .32 * Math.sqrt((k + .5) / 40), h = .13 * (1 - (r / .36) ** 2), s = .05 + .035 * R(), y = .02 + h * (.45 + .55 * R()), p = [Math.cos(a) * r, y, Math.sin(a) * r];
      if (kind === 'W') { const c = cw[k % cw.length]; if (k % 3 === 0) b.add(G.ico1, c, p, [s * 1.2, s, s * 1.1], [a, k, 0], .06); else if (k % 3 === 1) b.box(c, p, [s * 1.8, s * .5, s * 1.2], [0, a, 0], .03); else b.add(G.cyl6, c, p, [s * .45, s * 3, s * .45], [0, 0, Math.PI / 2 + .3 * Math.sin(k)], .02); }
      else { const c = ce[k % ce.length]; if (k % 3 === 0) b.box(c, p, [s * 1.7, s * .6, s * .8], [0, a, 0], .03); else if (k % 3 === 1) b.add(G.cylT, c, [p[0], p[1] - .02, p[2]], [s * .8, s * 1.5, s * .8], [0, 0, 0], .03); else b.add(G.oct, c, p, [s * .6, s * .8, s * .6], [0, k, 0], .03); } } }, true);
  const MND = [{ m: mkMound(8620, 'W'), p: HWp }, { m: mkMound(8621, 'E'), p: HEp }];
  MND.forEach(o => { o.m.position.set(o.p[0], hC(o.p[0], o.p[1]) - .005, o.p[1]); });
  const GLH = MND.map(o => { const s = spriteGlow(o.p[0], hC(o.p[0], o.p[1]) + .2, o.p[1], .55, '#ffe0a0', 0); s.visible = false; g.add(s); return s; });
  // ---------------- the bundles the people carry (one mesh for each trip), laid at the foot of the heaps or set down on the ground
  const BCOL = ['#a8564a', '#d8c9a8', '#4a7a8a', '#8a6a9a', '#b8944a', '#efe6d0'];
  const BUNG = BCOL.map((c, k) => mkG(8900 + k, b => { b.box(c, [0, .03, 0], [.09, .06, .07], [0, .1, 0], .03); b.box('#6a4a2a', [0, .03, 0], [.094, .012, .074], [0, .1, 0], .01); b.box(c, [0, .066, 0], [.05, .02, .05], [0, .3, 0], .03); }, true));
  const mkBun = k => { const m = new THREE.Mesh(BUNG[k % 6].geometry, lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  // ---------------- the rack of the ten linen curtains (36:8-13): ten cloths hang side by side from a pole, two sets of five; the cherubim are woven in one after another (36:8)
  const BW = LRW / 10 * .92, BH = LRH - .05, BXs = k => -LRW / 2 + (k + .5) * LRW / 10 + (k >= 5 ? .02 : -.02);
  const rackM = mkM(8630, b => { for (const sx of [-1, 1]) b.box('#6a4a2a', [sx * (LRW / 2 + .07), LRH / 2 + .03, 0], [.028, LRH + .06, .028], [0, 0, 0], .03);
    b.box('#6a4a2a', [0, LRH + .04, 0], [LRW + .18, .022, .022], [0, 0, 0], .03); b.box('#d9a62e', [0, LRH + .04, .014], [.05, .026, .01], [0, 0, 0], .02); }, true);
  rackM.position.set(LRp[0], LRY, LRp[1]);
  const BAN = Array.from({ length: 10 }, (_, k) => { const m = mkM(8640 + k, b => { b.box('#efe6d0', [0, -BH / 2, 0], [BW, BH, .008], [0, 0, 0], .02);
      b.box('#3a5aa0', [0, -.035, .002], [BW, .024, .01], [0, 0, 0], .01); b.box('#7a3a90', [0, -.07, .002], [BW, .024, .01], [0, 0, 0], .01); b.box('#b8362e', [0, -.105, .002], [BW, .024, .01], [0, 0, 0], .01);
      b.box('#3a5aa0', [0, -BH + .02, .002], [BW, .024, .01], [0, 0, 0], .01); b.box('#b8362e', [0, -BH + .05, .002], [BW, .024, .01], [0, 0, 0], .01); }, true);
    m.position.set(LRp[0] + BXs(k), LRY + LRH, LRp[1] + .004); return m; });
  const CHB = Array.from({ length: 10 }, (_, k) => { const m = mkM(8660 + k, b => { b.add(G.cyl6, '#e0b040', [0, 0, 0], [.012, .05, .008], [0, 0, 0], .03); b.add(G.ico0, '#e8c050', [0, .033, 0], [.012, .012, .01], [0, 0, 0], .03);
      for (const s of [-1, 1]) { b.box('#d9a62e', [s * .028, .01, 0], [.05, .014, .008], [0, 0, s * .5], .03); b.box('#f0c850', [s * .052, .026, 0], [.03, .012, .008], [0, 0, s * .9], .03); } }, true);
    m.position.set(LRp[0] + BXs(k), LRY + LRH - BH * .56, LRp[1] + .014); return m; });
  const CHG = CHB.map((m, k) => { const s = spriteGlow(m.position.x, m.position.y + .02, m.position.z + .01, .1, '#ffe08a', 0); s.visible = false; g.add(s); return s; });
  // the tent of goat hair over them (36:14-19): eleven cloths, a low dark roof with a ridge
  const goatM = mkM(8680, b => { const cs = ['#3a2c22', '#4a382c', '#2e231c', '#4a382c'];
    for (let k = 0; k < 11; k++) for (const s of [-1, 1]) b.box(cs[k % 4], [-.78 + k * .156, -.02, s * .13], [.15, .012, .27], [s * .26, 0, 0], .05);
    b.box('#2e231c', [0, .025, 0], [1.72, .012, .02], [0, 0, 0], .02); }, true);
  const GOAT0 = [LRp[0], LRY + LRH + .09, LRp[1]];
  // the same two roofs on the finished frames (the curtains are lifted over them at the end)
  const roofM = mkM(8685, b => { for (let k = 0; k < 10; k++) { b.box('#efe6d0', [0, 0, -.7 + (k + .5) * .14], [TSW + .14, .012, .136], [0, 0, 0], .02); b.box(['#3a5aa0', '#7a3a90', '#b8362e'][k % 3], [0, .008, -.7 + (k + .5) * .14], [TSW + .16, .006, .03], [0, 0, 0], .01); } }, true);
  // ---------------- the frames of acacia wood (36:20-34): a U open to the south, seven boards each on the east and west, three at the back, on silver bases, with bars and rings, overlaid with gold
  const z0 = TSp[1] - TSL / 2, FB = [];
  for (let k = 0; k < 7; k++) { FB.push({ x: TSp[0] + TSW / 2 - .015, z: z0 + .1 + .2 * k, rx: true, tR: 44.06 + .1 * [3, 4, 2, 5, 1, 6, 0][k] }); FB.push({ x: TSp[0] - TSW / 2 + .015, z: z0 + .1 + .2 * k, rx: true, tR: 44.06 + .1 * [4, 3, 5, 2, 6, 1, 0][k] + .05 }); }
  for (let k = 0; k < 3; k++) FB.push({ x: TSp[0] + (k - 1) * .2, z: z0 + .015, rx: false, tR: 44.06 + .1 * [0, 1, 2][k] + .02 });
  FB.forEach((o, k) => { o.tB = 46.2 + .09 * k; o.tG = 50.1 + .1 * ((k * 5) % 17); o.y = hC(o.x, o.z); o.sx = o.rx ? .03 : .185; o.sz = o.rx ? .185 : .03; });
  FB.forEach((o, k) => {
    o.wood = mkM(8700 + k, b => { b.box(['#8a6a3a', '#7e5e30', '#94743e'][k % 3], [0, TSH / 2, 0], [o.sx, TSH, o.sz], [0, 0, 0], .04); for (const h of [.13, .27, .41]) b.add(G.ico0, '#c8a040', [o.rx ? (o.x > TSp[0] ? .02 : -.02) : 0, h, o.rx ? 0 : -.02], [.012, .012, .012], [0, 0, 0], .03); }, true);
    o.base = mkM(8730 + k, b => { for (const s of [-1, 1]) b.box('#dfe3ec', [o.rx ? 0 : s * .07, .026, o.rx ? s * .07 : 0], [o.rx ? .095 : .08, .052, o.rx ? .08 : .095], [0, 0, 0], .03); }, true);
    o.plate = mkM(8760 + k, b => { b.box('#e2b444', [0, TSH / 2, 0], [o.sx + .008, TSH + .004, o.sz + .008], [0, 0, 0], .04); }, true);
    [o.wood, o.base, o.plate].forEach(m => m.position.set(o.x, o.y, o.z));
    o.gl = spriteGlow(o.x, o.y + TSH * .55, o.z, .26, '#ffe08a', 0); o.gl.visible = false; g.add(o.gl); });
  // the bars that hold the frames together: three on each of the three walls, slid through the rings
  const BARS = []; for (const [wall, k] of [['E', 0], ['W', 1], ['N', 2]]) for (let q = 0; q < 3; q++) { const e = wall === 'N', len = e ? .62 : 1.42, x = wall === 'E' ? TSp[0] + TSW / 2 + .012 : wall === 'W' ? TSp[0] - TSW / 2 - .012 : TSp[0], z = e ? z0 - .01 : TSp[1];
    const m = mkM(8790 + k * 3 + q, b => { b.box('#d8b040', [0, 0, 0], e ? [len, .02, .02] : [.02, .02, len], [0, 0, 0], .03); }, true); m.position.set(x, TSY + [.13, .27, .41][q], z); BARS.push({ m, e, len, t0: 47.95 + .16 * (k * 3 + q) * .8 + .05 * q, z0: z, x0: x, dirS: wall === 'N' ? 1 : 1 }); }
  // the columns of the veil (four, inside) and of the screen (five, at the entrance) with their silver bases; the gold is laid over them at "gold-covered columns"; the veil and the screen hang between them
  const VZ = TSp[1] - .25, SZ = TSp[1] + TSL / 2 - .05, VXS = [-.225, -.075, .075, .225], SXS = [-.28, -.14, 0, .14, .28], VH = .5, SCH = .44;
  const COL = [...VXS.map((dx, k) => ({ x: TSp[0] + dx, z: VZ, h: VH, tR: 52.55 + .07 * k, tG: 56.75 + .14 * k })), ...SXS.map((dx, k) => ({ x: TSp[0] + dx, z: SZ, h: SCH, tR: 54.55 + .07 * k, tG: 57.1 + .14 * k }))];
  COL.forEach((o, k) => { o.y = hC(o.x, o.z);
    o.wood = mkM(8800 + k, b => { b.add(G.cyl6, '#8a6a3a', [0, .03, 0], [.018, o.h - .03, .018], [0, 0, 0], .04); b.add(G.cyl6, '#c4c9d2', [0, 0, 0], [.034, .034, .034], [0, 0, 0], .03); b.add(G.ico0, '#8a6a3a', [0, o.h + .005, 0], [.02, .02, .02], [0, 0, 0], .03); }, true);
    o.gold = mkM(8830 + k, b => { b.add(G.cyl6, '#e2b444', [0, .03, 0], [.022, o.h - .03, .022], [0, 0, 0], .04); b.add(G.ico0, '#f0c850', [0, o.h + .008, 0], [.024, .024, .024], [0, 0, 0], .03); }, true);
    [o.wood, o.gold].forEach(m => m.position.set(o.x, o.y, o.z));
    o.gl = spriteGlow(o.x, o.y + o.h * .6, o.z, .22, '#ffe08a', 0); o.gl.visible = false; g.add(o.gl); });
  const mkCloth = (sd, w, h, vertical) => mkM(sd, b => { const n = vertical ? 6 : 5, cs = ['#3a5aa0', '#7a3a90', '#b8362e', '#efe6d0'];
    for (let k = 0; k < n; k++) b.box(vertical ? cs[k % 3] : cs[k % 4], [-w / 2 + (k + .5) * w / n, -h / 2, 0], [w / n, h, .008], [0, 0, 0], .02);
    if (vertical) for (const sx of [-1, 1]) { const x = sx * w * .18, y = -h * .42; b.add(G.cyl6, '#e0b040', [x, y - .05, .01], [.012, .06, .008], [0, 0, 0], .03); for (const s of [-1, 1]) { b.box('#d9a62e', [x + s * .026, y - .035, .01], [.045, .013, .008], [0, 0, s * .5], .03); b.box('#f0c850', [x + s * .048, y - .018, .01], [.028, .011, .008], [0, 0, s * .9], .03); } b.add(G.ico0, '#e8c050', [x, y - .012, .01], [.012, .012, .01], [0, 0, 0], .03); }
    b.box('#d9a62e', [0, .006, 0], [w + .02, .014, .012], [0, 0, 0], .02); }, true);
  const veilM = mkCloth(8860, VXS[3] - VXS[0], VH - .04, true), screenM = mkCloth(8861, SXS[4] - SXS[0], SCH - .04, false);
  veilM.position.set(TSp[0], TSY + VH - .01, VZ); screenM.position.set(TSp[0], TSY + SCH - .01, SZ + .004);
  // ---------------- the staff of the herald, and the bundles Moses passes to the craftsmen (36:3)
  const stH = mkG(8870, b => { b.box('#6b4a2c', [0, 0, 0], [.02, .5, .02], [0, 0, 0], .003); b.add(G.ico0, '#d9a62e', [0, .26, 0], [.03, .03, .03], [0, 0, 0], .002); }, true); stH.visible = false; g.add(stH);
  const MBUN = [0, 1, 2].map(k => mkBun(k + 1));
  const TBUN = [[3.55, .03], [3.95, -.03], [4.35, .03]];
  // ---------------- the warm glow on the heart of the worker whose heart moved him (36:2): fixed to his chest
  const HRT = 19, hrtG = spriteGlow(0, 0, 0, .34, '#ffc878', 0); hrtG.visible = false; g.add(hrtG);
  const KF = t => .3, KFL = t => .3, KD = t => 0;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo86 = t => {
    stMo.visible = false; tblG.visible = false;                                           // (no staff for Moses in this episode)
    const fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
    tableM.visible = true;
    // ---- the heaps grow while the gifts arrive (8.5-22.6) and swell at "much more than is needed" (19.9-22.7)
    MND.forEach((o, k) => { const s = .18 + .82 * smooth(9.5, 20.0, t) + .34 * smooth(19.9, 22.7, t) + .05 * k * smooth(30, 31, t), a = ON(t, 19.9, 20.6, 22.0, 23.0) * .5; o.m.visible = t > 9.0; o.m.scale.setScalar(nsm(o.m.visible ? s : 0)); const gl = GLH[k]; gl.visible = a > .01; gl.material.opacity = .5 * a * (.9 + .1 * Math.sin(t * 5 + k)); });
    // ---- the rack of the ten curtains: the poles rise at 35.6, the cloths unroll at "ten curtains" (36.87-37.71), the cherubim are woven in at "cherubim woven in" (38.79-40.06)
    { const ur = smooth(35.55, 36.1, t), vis = t >= 35.5; rackM.visible = vis; rackM.scale.set(1, nsm(ur), 1);
      BAN.forEach((m, k) => { const u = smooth(36.87 + .085 * k, 37.2 + .085 * k, t), fade = 1 - smooth(59.55, 60.15, t); m.visible = u > .01 && fade > .01; m.scale.set(1, nsm(u * fade), 1); });
      CHB.forEach((m, k) => { const tA = 38.79 + .12 * k, u = smooth(tA, tA + .25, t), pop = 1 + .3 * Math.sin(Math.PI * clamp((t - tA) / .4)), fade = 1 - smooth(59.55, 60.15, t); m.visible = u > .01 && fade > .01; m.scale.setScalar(nsm(u * pop * fade)); const a = ON(t, tA + .02, tA + .2, tA + .5, tA + 1.0); CHG[k].visible = a > .01; CHG[k].material.opacity = .8 * a; }); }
    // ---- the goat hair tent: it comes down over the rack at "a tent of goat hair" (40.7-42.3); at the end it is lifted over the frames (60.2-62.1)
    { const u = smooth(40.7, 42.3, t), q = smooth(60.2, 62.1, t), ee = q * q * (3 - 2 * q);
      goatM.visible = u > .01; const X = lerp(GOAT0[0], TSp[0], ee), Z = lerp(GOAT0[2], TSp[1], ee), Y = lerp(GOAT0[1] + (1 - u) * .45, TSY + TSH + .06, ee) + .22 * Math.sin(Math.PI * q);
      goatM.position.set(X, Y, Z); goatM.rotation.y = lerp(0, Math.PI / 2, ee); goatM.scale.setScalar(nsm(lerp(1, .88, ee))); }
    // ---- the linen roof is lifted from the rack onto the frames (59.6-61.4)
    { const q = smooth(59.6, 61.4, t), ee = q * q * (3 - 2 * q); roofM.visible = q > .001;
      roofM.position.set(lerp(LRp[0], TSp[0], ee), lerp(LRY + LRH * .6, TSY + TSH + .02, ee) + .25 * Math.sin(Math.PI * q), lerp(LRp[1], TSp[1], ee)); roofM.scale.setScalar(nsm(lerp(.9, 1, ee))); }
    // ---- the frames: the boards rise (44.06-45.8), the silver bases appear (46.2-47.8), the bars are slid through (47.95-49.9), the gold is laid over them (50.1-51.8)
    FB.forEach(o => { const r = smooth(o.tR, o.tR + .4, t), b = smooth(o.tB, o.tB + .25, t), p = smooth(o.tG, o.tG + .3, t), pop = 1 + .25 * Math.sin(Math.PI * clamp((t - o.tB) / .3));
      o.wood.visible = r > .01; o.wood.position.y = o.y - (1 - r) * TSH;
      o.base.visible = b > .01; o.base.scale.set(nsm(b * pop), nsm(b * pop), nsm(b * pop)); o.base.position.y = o.y + (1 - b) * .04;
      o.plate.visible = p > .01 && r >= .99; o.plate.scale.set(1, nsm(p), 1); o.plate.position.y = o.y + (1 - p) * TSH * .5 - 0;
      const a = ON(t, o.tG, o.tG + .25, o.tG + .6, o.tG + 1.3) * .9 + .12 * p * (.5 + .5 * Math.sin(t * 4 + o.x * 11)); o.gl.visible = a > .02 && p > .01; o.gl.material.opacity = a * .75 * (t < 54 ? 1 : .6); });
    BARS.forEach(o => { const u = smooth(o.t0, o.t0 + .55, t); o.m.visible = u > .01; o.m.scale.set(o.e ? nsm(u) : 1, 1, o.e ? 1 : nsm(u));
      if (o.e) o.m.position.x = o.x0 + o.len / 2 - o.len * u / 2; else o.m.position.z = o.z0 + o.len / 2 - o.len * u / 2; });
    // ---- the columns and the cloths: the veil and its four columns (52.55-54.3), the screen and its five columns (54.55-56.4), the gold on all nine (56.75-58.6)
    COL.forEach((o, k) => { const r = smooth(o.tR, o.tR + .35, t), gd = smooth(o.tG, o.tG + .3, t); o.wood.visible = r > .01 && gd < .99; o.wood.scale.set(1, nsm(r), 1); o.gold.visible = gd > .01; o.gold.scale.set(1, nsm(gd), 1);
      const a = ON(t, o.tG, o.tG + .25, o.tG + .7, o.tG + 1.5) * .9 + .15 * gd * (.5 + .5 * Math.sin(t * 4 + k * 2)); o.gl.visible = a > .02; o.gl.material.opacity = .7 * a; });
    { const u = smooth(53.03, 54.2, t); veilM.visible = u > .01; veilM.scale.set(1, nsm(u), 1); const s = smooth(54.95, 56.2, t); screenM.visible = s > .01; screenM.scale.set(1, nsm(s), 1); }
    // ---- the glow on the heart (36:2): at "whose heart moved him" (4.54-5.26)
    { const a = ON(t, 4.35, 4.7, 5.5, 6.0); hrtG.visible = a > .01; hrtG.material.opacity = .62 * a * (.9 + .1 * Math.sin(t * 6)); }
  };
