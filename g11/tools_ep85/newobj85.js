  // ---- Exodus 35 (35:1-35; the NRSV-CE verse numbers). Moses gathers the whole Israelite community and tells them what the LORD has commanded (35:1): six days work may be done, but the seventh is a holy day, a sabbath of complete rest to the LORD (35:2-3);
  // take up a contribution for the LORD, from everyone whose heart prompts them (35:4-5): gold, silver and bronze, blue, purple and scarlet yarns, linen, goat hair, tanned skins, acacia wood, oil, spices and gems (35:5-9); let every skilled person come and make what the LORD has commanded (35:10-19);
  // the community leaves Moses (35:20); then everyone whose heart and spirit moved them comes and brings a contribution (35:21-22): men and women bring brooches, earrings, rings and necklaces of gold (35:22); skilled women spin yarn and linen by hand and goat hair (35:25-26);
  // Moses tells them that the LORD has singled out Bezalel and Oholiab, filled them with skill and given them the gift to teach (35:30-35).
  // Cinematic interpretation (Scripture gives none of the pictures): the ring of the people round the spread cloth of the offering, the seven stones of the sabbath, the heaps on the cloth, the light on Bezalel and Oholiab; no figure and no face of God.
  const D85 = __D85__;
  const nsm = x => Math.max(.001, x);
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };
  const VW = [];                                                       // (no light over the summit: Moses speaks to the people)
  const TOR = new THREE.TorusGeometry(1, .34, 5, 10);
  const OCX = D85.OC[0], OCZ = D85.OC[1], MCX = D85.MC[0], MCZ = D85.MC[1];
  const MATY = hC(OCX, OCZ) + .012, MATL = 2.3, MATW = .62, IY = MATY + .013;
  const BZP = [3.5, 8.15], OHP = [4.5, 8.15], KDP = [3.3, 8.42];        // Bezalel and Oholiab beside Moses; the child that is taught
  // ---------------- the spread cloth of the offering (a woven mat with stripes): it is unrolled before Moses at "take up a contribution"
  const matM = mkM(8601, b => { b.box('#e6dabc', [0, 0, 0], [MATL, .014, MATW], [0, 0, 0], .01);
    for (let k = 0; k < 7; k++) b.box(['#a8564a', '#3a5a8a', '#b8944a'][k % 3], [0, .008, -MATW / 2 + .06 + k * (MATW - .12) / 6], [MATL * .98, .003, .03], [0, 0, 0], .004);
    for (const sx of [-1, 1]) b.box('#8a6a3a', [sx * (MATL / 2 - .02), .009, 0], [.034, .004, MATW], [0, 0, 0], .004); }, false);
  matM.position.set(OCX, MATY + .006, OCZ);
  // ---------------- the seven stones of the sabbath (35:2-3): six are lit one after another, the seventh stands in a column of light
  const SBX = [-.9, -.6, -.3, 0, .3, .6, .9], ST = [8.30, 8.55, 8.78, 9.0, 9.2, 9.4, 9.85];
  const stones = SBX.map((dx, k) => { const mt = lam.clone(); mt.emissive = new THREE.Color(0); const b = new GB(rng(8620 + k)); b.add(G.ico0, ['#a39b8e', '#9a9286', '#aaa296'][k % 3], [0, .03, 0], [.1 + .012 * (k % 2), .045, .08], [0, k * 1.3, 0], .02);
    const m = new THREE.Mesh(b.build(), mt); m.castShadow = true; m.receiveShadow = true; m.visible = false; m.position.set(OCX + dx, MATY - .004, OCZ); g.add(m); return m; });
  const stGl = SBX.map((dx, k) => { const s = spriteGlow(OCX + dx, MATY + .09, OCZ, k < 6 ? .16 : .3, '#ffd890', 0); s.visible = false; g.add(s); return s; });
  const stSh = shaft(1.5, .05, .13, [1, .84, .5], .9, .2); stSh.position.set(OCX + .9, MATY, OCZ); stSh.visible = false; g.add(stSh);
  const stL = new THREE.PointLight(0xffd890, 0, 2.4, 1.4); stL.position.set(OCX, MATY + .35, OCZ + .25); g.add(stL);
  // ---------------- the offerings on the cloth, in the order of the words (35:5-9), and the jewellery (35:22)
  const mkTor = (b, col, p, sc, rot, jit = .01) => b.add(TOR, col, p, [sc, sc, sc], rot, jit);
  const ITB = {
    gold: b => { b.box('#d9a62e', [-.04, .015, 0], [.07, .03, .04], [0, .1, 0], .02); b.box('#d9a62e', [.04, .015, 0], [.07, .03, .04], [0, -.08, 0], .02); b.box('#f0c850', [0, .045, 0], [.07, .03, .04], [0, .05, 0], .02); },
    silver: b => { b.box('#c4c9d2', [-.04, .015, 0], [.07, .03, .04], [0, .1, 0], .02); b.box('#c4c9d2', [.04, .015, 0], [.07, .03, .04], [0, -.08, 0], .02); b.box('#e4e8ee', [0, .045, 0], [.07, .03, .04], [0, .05, 0], .02); },
    bronze: b => { for (let k = 0; k < 3; k++) b.add(G.cyl6, k % 2 ? '#c8804a' : '#b4703c', [(k - 1) * .012, k * .022, (k % 2 ? .01 : -.01)], [.042, .022, .042], [0, k, 0], .02); },
    yarns: b => { mkTor(b, '#3a5aa0', [-.04, .016, 0], .034, [Math.PI / 2, 0, 0]); mkTor(b, '#7a3a90', [.04, .016, 0], .034, [Math.PI / 2, 0, 0]); mkTor(b, '#b8362e', [0, .044, 0], .034, [Math.PI / 2, 0, 0]); },
    linen: b => { for (let k = 0; k < 3; k++) b.box(k % 2 ? '#e8e0c8' : '#f2ecd8', [0, .008 + k * .017, 0], [.09, .016, .065], [0, .12 * (k - 1), 0], .01); },
    goathair: b => { for (const [x, y, z, s, c] of [[-.03, .02, 0, .045, '#3a2c22'], [.03, .018, .01, .04, '#4a382c'], [0, .04, -.01, .038, '#2e231c']]) b.add(G.ico1, c, [x, y, z], [s, s * .75, s * .9], [x * 9, 0, 0], .06); },
    skins: b => { for (let k = 0; k < 3; k++) b.box(['#9a5a3a', '#b06a44', '#80482c'][k], [0, .007 + k * .013, 0], [.1, .012, .07], [0, .2 * (k - 1), 0], .02); },
    wood: b => { for (const [y, z, c] of [[.02, -.026, '#8a6a3a'], [.02, .026, '#7a5a30'], [.054, 0, '#8e6e3c']]) b.add(G.cyl6, c, [.09, y, z], [.022, .16, .022], [0, 0, Math.PI / 2], .02); },
    oil: b => { for (const [x, z, s] of [[-.03, 0, 1], [.04, .03, .8]]) { b.add(G.cylT, '#b8763a', [x, 0, z], [.04 * s, .075 * s, .04 * s], [0, 0, 0], .02); b.add(G.cyl6, '#a8683c', [x, .075 * s, z], [.018 * s, .03 * s, .018 * s], [0, 0, 0], .01); } },
    spices: b => { for (const [x, z, c] of [[-.05, 0, '#c85a2a'], [.05, .03, '#d8a030'], [0, -.05, '#7a4a2a']]) { b.add(G.cyl6, '#8a6a3a', [x, 0, z], [.032, .014, .032], [0, 0, 0], .01); b.add(G.ico0, c, [x, .018, z], [.03, .018, .03], [0, 0, 0], .02); } },
    gems: b => { [['#3aa0d0', -.04, -.02], ['#d03a60', .0, .03], ['#40c070', .04, -.015], ['#e0c040', -.01, -.045], ['#7a5ad0', .05, .035], ['#f08a3a', -.05, .035]].forEach(([c, x, z], k) => b.add(G.oct, c, [x, .014, z], [.016 + .003 * (k % 3), .02, .016], [0, k, 0], .02)); },
    brooches: b => { for (const [x, z] of [[-.045, 0], [.04, .02], [0, -.045]]) { b.add(G.cyl6, '#e0b040', [x, 0, z], [.026, .006, .026], [0, 0, 0], .02); b.add(G.ico0, '#c8322a', [x, .008, z], [.01, .008, .01], [0, 0, 0], .02); } },
    earrings: b => { for (const [x, z] of [[-.05, -.01], [0, .03], [.05, -.02]]) for (const s of [-1, 1]) mkTor(b, '#e8b848', [x + s * .014, .012, z], .012, [Math.PI / 2, 0, 0]); },
    rings: b => { for (const [x, z] of [[-.05, .0], [-.015, .03], [.02, -.02], [.055, .02]]) mkTor(b, '#f0c850', [x, .008, z], .016, [Math.PI / 2, 0, 0]); },
    necklaces: b => { for (let k = 0; k < 12; k++) { const a = Math.PI * (k / 11); b.add(G.ico0, '#e8b848', [Math.cos(a) * .07, .008, Math.sin(a) * .045 - .02], [.009, .009, .009], [0, 0, 0], .02); } b.add(G.ico0, '#c8322a', [0, .01, .03], [.014, .012, .014], [0, 0, 0], .02); },
    goldj: b => { const R = rng(8730); for (let k = 0; k < 9; k++) b.add(G.ico0, k % 3 ? '#e8b848' : '#f0c850', [(R() - .5) * .09, .012 + .014 * (k % 3), (R() - .5) * .06], [.022 + .008 * R(), .016, .022], [k, k * 2, 0], .03); },
  };
  const GLC = { gold: '#ffe08a', silver: '#e8f0ff', gems: '#fff0d0', brooches: '#ffe08a', earrings: '#ffe08a', rings: '#ffe08a', necklaces: '#ffe08a', goldj: '#ffe08a', oil: '#ffd890', bronze: '#ffc890' };
  const ITM = D85.ITEMS.map(([name, tA, dx, dz], k) => { const m = mkM(8800 + k, ITB[name], true); const gl = GLC[name] ? spriteGlow(OCX + dx, IY + .045, OCZ + dz, .17, GLC[name], 0) : null; if (gl) { gl.visible = false; g.add(gl); } return { name, tA, x: OCX + dx, z: OCZ + dz, m, gl }; });
  // ---------------- the bundles the people bring (35:21-22): one for each person, carried in the arms, then laid on the cloth
  const BCOL = ['#a8564a', '#d8c9a8', '#4a7a8a', '#8a6a9a', '#b8944a', '#efe6d0'];
  const BUNG = BCOL.map((c, k) => mkG(8900 + k, b => { b.box(c, [0, .03, 0], [.09, .06, .07], [0, .1, 0], .03); b.box('#6a4a2a', [0, .03, 0], [.094, .012, .074], [0, .1, 0], .01); b.box(c, [0, .066, 0], [.05, .02, .05], [0, .3, 0], .03); }, true));
  const BUN = Array.from({ length: 31 }, (_, i) => { const m = new THREE.Mesh(BUNG[i % 6].geometry, lam); m.castShadow = true; m.visible = false; g.add(m); return m; });
    const LAND = i => { const k = D85.RANK[i]; return [OCX - .95 + 1.9 * ((k * .618) % 1), OCZ - .03 + .06 * ((k * .37) % 1), IY + (k % 3) * .012]; };   // where a bundle comes to rest on the cloth
  // ---------------- the spindles and the yarn of the spinning women (35:25-26), the goat hair at their side
  const SPD = [0, 1, 2, 3].map(k => mkG(9000 + k, b => { b.box('#6a4a2a', [0, 0, 0], [.008, .17, .008], [0, 0, 0], .005); b.add(G.cyl6, '#8a6a3a', [0, -.045, 0], [.02, .01, .02], [0, 0, 0], .004); b.add(G.ico0, k % 2 ? '#efe6d0' : '#e8dcc0', [0, -.07, 0], [.016, .02, .016], [0, 0, 0], .01); }, true));
  SPD.forEach(m => { m.visible = false; g.add(m); });
  const YB = D85.SPN.map(([x, z], k) => { const m = mkM(9010 + k, b => { b.add(G.ico1, k === 1 ? '#3a2c22' : '#efe6d0', [0, .03, 0], [.035, .03, .035], [0, 0, 0], .03); }, true); m.position.set(x + .09, hC(x, z) - .02, z + .05); return m; });
  const GHP = mkM(9020, b => { for (const [x, y, z, s, c] of [[-.04, .03, 0, .06, '#3a2c22'], [.04, .028, .01, .055, '#4a382c'], [0, .06, -.01, .05, '#2e231c'], [.0, .026, .05, .045, '#3a2c22']]) b.add(G.ico1, c, [x, y, z], [s, s * .7, s * .9], [x * 9, 0, 0], .06); }, true);
  GHP.position.set(D85.SPN[1][0] - .16, hC(D85.SPN[1][0], D85.SPN[1][1]) - .02, D85.SPN[1][1] + .1);
  // ---------------- the light on Bezalel and Oholiab (35:30-35): a column of gold light, motes that fall into them
  const mkLight = P => { const gy = hC(P[0], P[1]); return { P, gy, beam: [0, 1, 2, 3, 4, 5, 6].map(q => { const s = spriteGlow(P[0], gy + .12 + .14 * q, P[1], .2 + .02 * q, '#ffe2a8', 0); s.visible = false; g.add(s); return s; }),
    pool: (() => { const s = spriteGlow(P[0], gy + .03, P[1], .5, '#ffd890', 0); s.visible = false; g.add(s); return s; })(), L: (() => { const l = new THREE.PointLight(0xffd890, 0, 2.0, 1.4); l.position.set(P[0], gy + .75, P[1] + .25); g.add(l); return l; })(),
    motes: Array.from({ length: 10 }, () => { const s = spriteGlow(P[0], gy, P[1], .035, '#fff0c0', 0); s.visible = false; g.add(s); return s; }) }; };
  const LZ = [mkLight(BZP), mkLight(OHP)];
  const LZT = [[53.9, 54.4, 59.3, 60.3], [54.75, 55.2, 59.3, 60.3]], LZF = [[56.1, 56.5, 57.9, 58.5], [56.4, 56.8, 58.0, 58.6]];
  // ---------------- the warm glow on the heart of the man who gives willingly (35:5, 35:21)
  const HRT = 19, hrtG = spriteGlow(0, 0, 0, .34, '#ffc878', 0); hrtG.visible = false; g.add(hrtG);
  // the cloud and the fire of the mountain stay calm and dim in this episode (it is only the backdrop of the camp)
  const KF = t => .3, KFL = t => .3, KD = t => 0;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo85 = t => {
    stMo.visible = false; tblG.visible = false;                                           // (no staff in this episode)
    const fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
    // ---- the stones: they rise at 7.7, are lit at the words "six days you shall work" and the seventh at "the seventh", they glow until the cloth is spread
    { const up = smooth(7.55, 8.05, t) * (1 - smooth(13.9, 14.3, t)); let gsum = 0;
      stones.forEach((m, k) => { const u = smooth(ST[k], ST[k] + .3, t), lit = k < 6 ? u * (.6 + .4 * ON(t, ST[k] - .02, ST[k] + .08, ST[k] + .4, ST[k] + .9)) : u * (1.0 + .6 * ON(t, 9.8, 10.1, 10.7, 11.4)), sc = nsm(up * (1 + .1 * Math.sin(Math.PI * clamp((t - 7.55 - .05 * k) / .5))));
        m.visible = up > .01; m.scale.setScalar(sc); m.position.y = MATY - .004 + (1 - up) * .05; m.material.emissive.setRGB(.5 * lit * fl, .34 * lit * fl, .1 * lit * fl); const gl = stGl[k]; gl.visible = up > .01 && lit > .01; gl.material.opacity = (k < 6 ? .25 : .3) * lit * up * (.9 + .1 * Math.sin(t * 6 + k)); gsum += lit * up; });
      stL.intensity = .12 * gsum * fl; const sk = ON(t, 9.8, 10.3, 13.7, 14.2); stSh.visible = sk > .01; stSh.material.opacity = .55 * sk * fl; }
    // ---- the cloth of the offering: spread at "take up a contribution" (14.3-15.3)
    { const u = smooth(14.3, 15.3, t); matM.visible = t >= 14.25; matM.scale.set(nsm(u), 1, 1); }
    // ---- the offerings appear one after another in the order of the words
    ITM.forEach(o => { const u = smooth(o.tA, o.tA + .3, t), pop = 1 + .14 * Math.sin(Math.PI * clamp((t - o.tA) / .3)); o.m.visible = u > .01 && t >= 14.25; o.m.scale.setScalar(1.5 * nsm(u * pop)); o.m.position.set(o.x, IY + (1 - u) * .1, o.z); o.m.rotation.y = .3 * Math.sin(o.x * 7);
      if (o.gl) { const a = ON(t, o.tA + .05, o.tA + .3, o.tA + .8, o.tA + 1.6) * .8 + .22 * u * (.5 + .5 * Math.sin(t * 5 + o.x * 9)); o.gl.visible = a > .01; o.gl.material.opacity = a; o.gl.position.set(o.x, IY + .05 + (1 - u) * .1, o.z); } });
    // ---- the goat hair beside the spinner
    { const u = smooth(47.7, 48.1, t); GHP.visible = u > .01; GHP.scale.setScalar(nsm(u)); YB.forEach((m, k) => { const w = k === 1 ? smooth(49.3, 50.5, t) : smooth(46.0, 50.0, t); m.visible = k === 1 ? w > .01 : t > 46.0; m.scale.setScalar(nsm(.35 + .85 * w)); }); }
    // ---- the light on Bezalel and Oholiab: a column from the names (53.97, 54.77); the motes fall into them at "filled them with skill"
    LZ.forEach((z, q) => { const a = ON(t, ...LZT[q]), f = ON(t, ...LZF[q]), v = a > .01; z.beam.forEach((s, j) => { s.visible = v; s.material.opacity = .26 * a * fl * (.8 + .2 * Math.sin(t * 4 + j)); });
      z.pool.visible = v; z.pool.material.opacity = .6 * a * fl; z.L.intensity = (1.0 * a + .9 * f) * fl;
      z.motes.forEach((s, j) => { const ph = ((t * .55 + j / 10) % 1 + 1) % 1, ang = j * 2.4 + t * .6; s.visible = f > .01; s.position.set(z.P[0] + .09 * (1 - ph) * Math.cos(ang), z.gy + .12 + .95 * (1 - ph), z.P[1] + .09 * (1 - ph) * Math.sin(ang)); s.material.opacity = .9 * f * Math.sin(Math.PI * ph); }); });
  };
