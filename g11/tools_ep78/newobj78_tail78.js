  // ================================ Exodus 28 (28:1-43): the garments of the priests
  // Scripture: Aaron and his sons Nadab, Abihu, Eleazar and Ithamar are brought near to serve as priests (28:1); holy garments for glory and for beauty, made by skilled workers (28:2-5): gold, violet, purple, scarlet yarn and fine twisted linen;
  // the ephod with two onyx stones on its shoulder pieces, six names of the sons of Israel on each (28:6-14); the breastplate of judgment with twelve stones in four rows, one for each tribe, each engraved with its name (28:15-21), worn over the heart (28:29-30);
  // the robe of the ephod with golden bells and pomegranates of violet, purple and scarlet yarn on its hem, whose sound is heard when he enters and leaves (28:31-35); the turban with a plate of pure gold engraved "Sacred to the LORD" (28:36-38);
  // tunics, sashes and caps for his sons, for glory and beauty, and the anointing and ordaining of them (28:39-43).
  // Cinematic interpretation (Scripture gives the pieces, not the pictures): the workshop and the workers, the loom, the table, the spools of yarn, the way the pieces are laid out, how Aaron enters the holy place and walks, the little engraved marks (no letters are shown),
  // the colors of the twelve stones (the identification of the stones is uncertain), the oil poured at the anointing, the court at night. The tent and the court of Exodus 26 and 27 stand finished.
  const COLS8 = ['#40399a', '#e8dcc0', '#7a3a90', '#e8dcc0', '#b3302a', '#e8dcc0'];   // violet, linen, purple, linen, scarlet, linen (the colors of the screens of Exodus 26-27)
  const GOLD8 = '#e4b63e', GOLDH8 = '#f4d060';
  const TH8 = .2, TY8 = WKY + TH8;                                                  // the table: height; its top
  // ---------------- the workshop: a floor of beaten earth south of the court, the long table, the cloth wall behind it, the loom
  let WMIN = 9; for (let i = 0; i <= 12; i++) for (let j = 0; j <= 8; j++) WMIN = Math.min(WMIN, hC(WKP[0] - 1.3 + 2.6 * i / 12, WKP[1] - .95 + 1.9 * j / 8));
  const wkMat = mkM(9801, b => { const dp = Math.max(.3, WKY - WMIN + .16); b.box('#d0b782', [0, -dp / 2, 0], [2.6, dp, 1.9], [0, 0, 0], .012);
    const r = rng(9802); for (let k = 0; k < 46; k++) b.box(['#c6ac76', '#d8c28e', '#bfa670', '#dac898'][k % 4], [(r() - .5) * 2.4, .003, (r() - .5) * 1.7], [.1 + .22 * r(), .006, .08 + .16 * r()], [0, r() * 3, 0], .02); }, false);
  const wkTable = mkM(9803, b => { b.box('#8c6a42', [0, TH8 - .01, 0], [1.7, .02, .5], [0, 0, 0], .02); for (let q = -2; q <= 2; q++) b.box('#7a5a36', [0, TH8 + .0005, q * .1], [1.69, .002, .006], [0, 0, 0], .01);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .78, TH8 / 2 - .01, sz * .2], [.03, TH8 - .02, .03], [0, 0, 0], .02);
    for (const sz of [-1, 1]) b.box('#6a4a2a', [0, .05, sz * .2], [1.56, .02, .02], [0, 0, 0], .02); }, true);
  const wkBack = mkM(9804, b => { for (const s of [-1, 1]) b.box('#7a5a38', [s * 1.12, .3, 0], [.035, .6, .035], [0, 0, 0], .02); b.box('#7a5a38', [0, .6, 0], [2.3, .03, .03], [0, 0, 0], .02);
    for (let k = 0; k < 9; k++) b.box(k % 2 ? '#d4c6a0' : '#dccfac', [-1.0 + k * .25, .42, 0], [.25, .36, .008], [0, 0, 0], .012); }, true);
  const LMX = 1.02;                                                                  // the loom, east of the table: its centre
  const wkLoom = mkM(9805, b => { for (const s of [-1, 1]) b.box('#7a5a38', [LMX + s * .2, .24, 0], [.03, .48, .03], [0, 0, 0], .02); for (const yy of [.08, .44]) b.box('#6a4a2a', [LMX, yy, 0], [.46, .03, .03], [0, 0, 0], .02);
    for (let k = 0; k < 13; k++) b.box('#efe6d0', [LMX - .18 + k * .03, .26, 0], [.004, .34, .004], [0, 0, 0], .01); b.box('#8a6a3a', [LMX, .3, .03], [.4, .012, .012], [0, 0, 0], .02); }, true);
  const wkWeave = mkM(9806, b => { const C = ['#40399a', '#e8dcc0', '#7a3a90', '#e8dcc0', '#b3302a', '#e8bc44']; for (let k = 0; k < 14; k++) b.box(C[k % 6], [LMX, .006 + .012 * k, 0], [.37, .012, .014], [0, 0, 0], .03); }, true);
  [wkMat, wkBack].forEach(m => m.position.set(WKP[0], WKY, WKP[1])); wkBack.position.z = WKP[1] - .66; wkMat.position.y = WKY - .004; wkTable.position.set(WKP[0], WKY, WKP[1]); wkLoom.position.set(WKP[0], WKY, WKP[1] - .12); wkWeave.position.set(WKP[0], WKY + .09, WKP[1] - .12);
  // the cloth on the table, the needle and the cutting knife
  const wkBits = mkM(9807, b => { b.box('#efe6d0', [-.28, .012, .16], [.2, .024, .14], [0, .2, 0], .03); b.box('#e4dcc4', [-.28, .026, .16], [.2, .006, .14], [0, .2, 0], .03); b.box('#40399a', [-.28, .03, .16], [.2, .003, .014], [0, .2, 0], .02);
    b.box('#9a9a98', [.3, .005, .19], [.1, .004, .008], [0, .5, 0], .02); b.box('#7a5a38', [.34, .005, .2], [.04, .008, .012], [0, .5, 0], .02); b.box('#d8d0b0', [.12, .004, -.16], [.12, .004, .004], [0, .1, 0], .02); }, true);
  wkBits.position.set(WKP[0], TY8 - .004, WKP[1]);
  // five spools of yarn, in the order of the narration: gold, violet, purple, scarlet, fine linen (28:5)
  const SPL8 = [['#e8bc44', 12.09], ['#40399a', 13.03], ['#7a3a90', 13.89], ['#b3302a', 14.49], ['#efe6d0', 15.22]].map(([col, tw], i) => {
    const m = mkM(9810 + i, b => { b.add(G.cyl6, '#8a6a3a', [0, 0, 0], [.05, .008, .05], [0, 0, 0], .01); b.add(G.cyl6, col, [0, .008, 0], [.038, .05, .038], [0, 0, 0], .04); b.add(G.cyl6, '#8a6a3a', [0, .058, 0], [.05, .008, .05], [0, 0, 0], .01);
      b.add(G.cyl6, col, [0, .066, 0], [.04, .012, .04], [0, 0, 0], .04); b.box(col, [.06, .008, .018], [.06, .008, .008], [0, .3, 0], .03); b.box(col, [.1, .005, .04], [.04, .006, .006], [0, .9, 0], .03); }, true);
    m.position.set(WKP[0] - .8 + .1 * i, TY8, WKP[1] + (i % 2 ? .06 : -.06));
    const gl = spriteGlow(m.position.x, TY8 + .05, m.position.z, .26, i === 4 ? '#fff0d0' : col, 0); gl.visible = false; g.add(gl);
    return { m, tw, gl }; });
  // ---------------- the ephod (28:6-12): body of gold, violet, purple, scarlet yarn and fine linen, two shoulder pieces, on each an onyx stone in a setting of gold (28:9-11)
  const E0 = [WKP[0] - .02, WKP[1] + .02];
  const ephM = mkM(9830, b => { b.box('#efe6d0', [0, -.002, .08], [.46, .006, .52], [0, 0, 0], .02);
    for (let k = 0; k < 12; k++) b.box(COLS8[k % 6], [-.165 + k * .03, .004, .12], [.03, .008, .3], [0, 0, 0], .03);
    b.box(GOLD8, [0, .0085, -.03], [.36, .006, .016], [0, 0, 0], .01); b.box(GOLD8, [0, .0085, .27], [.36, .006, .016], [0, 0, 0], .01);
    for (const s of [-1, 1]) { b.box(GOLD8, [s * .18, .0085, .12], [.012, .006, .3], [0, 0, 0], .01); b.box('#40399a', [s * .1, .004, -.15], [.07, .008, .22], [0, 0, 0], .03); b.box(GOLD8, [s * .1, .0085, -.15], [.012, .006, .22], [0, 0, 0], .01); }
    b.box('#c9a040', [0, .01, .2], [.38, .008, .05], [0, 0, 0], .03); for (let k = 0; k < 7; k++) b.box(GOLDH8, [-.15 + k * .05, .0145, .2], [.02, .004, .03], [0, 0, 0], .02); }, true);
  ephM.position.set(E0[0], TY8, E0[1]);
  const onyxB = (b, s) => { b.box(GOLD8, [0, .006 * s, 0], [.088 * s, .012 * s, .088 * s], [0, 0, 0], .015); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; b.add(G.ico0, GOLDH8, [Math.cos(a) * .046 * s, .013 * s, Math.sin(a) * .046 * s], [.008 * s, .008 * s, .008 * s], [0, 0, 0], .02); }
    b.add(G.ico0, '#2c2428', [0, .02 * s, 0], [.032 * s, .016 * s, .038 * s], [0, 0, 0], .05); b.box('#d8d0c0', [0, .0345 * s, 0], [.026 * s, .002 * s, .008 * s], [0, 0, 0], .02); };
  const ONX = [-1, 1].map((s, i) => { const m = mkM(9832 + i, b => onyxB(b, 1), true); m.position.set(E0[0] + s * .1, TY8 + .006, E0[1] - .24);
    const mk = [0, 1, 2, 3, 4, 5].map(k => { const q = mkM(9834 + i * 6 + k, b => b.box('#ffe08a', [0, 0, 0], [.014, .0025, .007], [0, .12 * (k % 3), 0], .01), false); q.position.set(m.position.x + (k % 2 ? .011 : -.011), m.position.y + .0335, m.position.z - .022 + .022 * (k >> 1)); return q; });
    return { m, mk, t0: 18.5 + .45 * i, tm: [20.25, 21.85][i], dm: [.27, .22][i] }; });
  // ---------------- the breastpiece (28:15-21): twelve stones in four rows of three, one for each tribe, each engraved with its name; gold settings (28:20); gold rings at the corners (28:23-26)
  const BPC = [['#c4402c', '#e8b43c', '#3a9a5a'], ['#3ab0a8', '#2c4aa8', '#e8e8ec'], ['#d8742c', '#8a8a9a', '#7a3a9a'], ['#6ac0b0', '#2a2428', '#7a8a3a']];   // (the identification of the stones is uncertain: the colors are a cinematic choice)
  const bpPlate = (b, s) => { b.box('#40399a', [0, .004 * s, 0], [.27 * s, .008 * s, .27 * s], [0, 0, 0], .02);
    for (const sg of [-1, 1]) { b.box(GOLD8, [0, .0095 * s, sg * .13 * s], [.27 * s, .005 * s, .012 * s], [0, 0, 0], .01); b.box(GOLD8, [sg * .13 * s, .0095 * s, 0], [.012 * s, .005 * s, .27 * s], [0, 0, 0], .01); b.box(GOLDH8, [sg * .12 * s, .012 * s, -.14 * s], [.022 * s, .008 * s, .022 * s], [0, 0, 0], .01); }
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) b.box(GOLD8, [(c - 1) * .075 * s, .0105 * s, (r - 1.5) * .062 * s], [.062 * s, .007 * s, .052 * s], [0, 0, 0], .015); };
  const bpGems = (b, s, r) => { for (let c = 0; c < 3; c++) b.add(G.ico0, BPC[r][c], [(c - 1) * .075 * s, .0185 * s, (r - 1.5) * .062 * s], [.022 * s, .0105 * s, .019 * s], [0, .3 * c, 0], .05); };
  const bpMark = (b, s) => b.box('#fff0b0', [0, 0, 0], [.016 * s, .0016 * s, .0045 * s], [0, .35, 0], .01);
  const BP0 = [WKP[0] + .55, WKP[1] + .04];
  const bpTP = mkM(9840, b => bpPlate(b, 1), true); bpTP.position.set(BP0[0], TY8, BP0[1]);
  const bpTR = [0, 1, 2, 3].map(r => { const m = mkM(9841 + r, b => bpGems(b, 1, r), true); m.position.set(BP0[0], TY8, BP0[1]); return m; });
  const bpTM = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, m = mkM(9850 + k, b => bpMark(b, 1), false); m.position.set(BP0[0] + (c - 1) * .075, TY8 + .0295, BP0[1] + (r - 1.5) * .062); return m; });
  const bpGlT = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, s = spriteGlow(BP0[0] + (c - 1) * .075, TY8 + .03, BP0[1] + (r - 1.5) * .062, .09, BPC[r][c], 0); s.visible = false; g.add(s); return s; });
  const bpTime = { plate: 23.6, rows: [25.2, 25.6, 26.0, 26.4], glow: 27.05, mark: 28.35 };   // the plate, the four rows ("twelve gems in four rows"), the stones lit one by one ("one for each tribe"), the names engraved ("each engraved with its name")
  // ---------------- what Aaron wears (28:4-5, 28:6-14, 28:15-30, 28:31-38): built on his figure f; the sons get tunic, sash and cap (28:40)
  const BPWS = .577;
  const mkBPW = parent => { const grp = new THREE.Group(); grp.position.set(0, .70, .134); grp.rotation.x = Math.PI / 2; parent.add(grp);
    const plate = mkG(9870, b => bpPlate(b, BPWS), false); grp.add(plate);
    const rows = [0, 1, 2, 3].map(r => { const m = mkG(9871 + r, b => bpGems(b, BPWS, r), false); grp.add(m); return m; });
    const marks = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, m = mkG(9880 + k, b => bpMark(b, BPWS), false); m.position.set((c - 1) * .075 * BPWS, .0295 * BPWS, (r - 1.5) * .062 * BPWS); m.visible = false; grp.add(m); return m; });
    const glows = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, s = spriteGlow((c - 1) * .075 * BPWS, .05 * BPWS, (r - 1.5) * .062 * BPWS, .075, BPC[r][c], 0); grp.add(s); return s; });
    const halo = spriteGlow(0, .09 * BPWS, 0, .5, '#ffd27a', 0); grp.add(halo);
    return { grp, plate, rows, marks, glows, halo }; };
  const dressAaron = f => { const grp = new THREE.Group(); f.group.add(grp); const R = '#34408a';
    const robe = mkG(9860, b => { b.add(G.cylT, R, [0, -.004, 0], [.222, .69, .222], [0, 0, 0], .05); b.add(G.cylT, R, [0, .496, 0], [.18, .43, .15], [0, 0, 0], .05); b.box(R, [0, .86, 0], [.4, .105, .2], [0, 0, 0], .04); b.add(G.cyl6, '#d0a844', [0, .475, 0], [.186, .075, .186], [0, 0, 0], .03); b.add(G.cyl6, '#40399a', [0, .5, 0], [.19, .02, .19], [0, 0, 0], .03); }, true);
    const eph = mkG(9861, b => { for (const [z0, a] of [[.139, -.14], [-.139, .14]]) { const zA = y => z0 + (y - .66) * Math.tan(a);
        for (let k = 0; k < 8; k++) b.box(COLS8[k % 6], [-.096 + k * .0275, .66, z0], [.0275, .3, .02], [a, 0, 0], .03);
        b.box(GOLD8, [0, .815, zA(.815)], [.22, .02, .026], [a, 0, 0], .01); b.box(GOLD8, [0, .515, zA(.515)], [.22, .02, .026], [a, 0, 0], .01); }
      for (const s of [-1, 1]) { b.box('#40399a', [s * .13, .925, 0], [.075, .02, .16], [0, 0, 0], .03); b.box(GOLD8, [s * .13, .938, 0], [.012, .005, .16], [0, 0, 0], .01); } }, true);
    const sleeves = [-1, 1].map(s => { const m = mkG(9863 + (s > 0), b => b.box(R, [0, -.19, 0], [.082, .34, .082], [0, 0, 0], .04), true); f.arms[s > 0 ? 1 : 0].add(m); return m; });
    const onyx = [-1, 1].map((s, i) => { const m = mkG(9865 + i, b => onyxB(b, 1.3), true); m.position.set(s * .15, .936, 0); return m; });
    const hem = mkG(9862, b => { b.add(G.cyl6, '#e4b63e', [0, -.002, 0], [.232, .03, .232], [0, 0, 0], .03);
      for (let k = 0; k < 14; k++) { const a = k * Math.PI * 2 / 14, x = Math.sin(a) * .236, z = Math.cos(a) * .236;
        if (k % 2 === 0) { b.add(G.ico0, '#f0c450', [x, .016, z], [.022, .022, .022], [0, 0, 0], .03); b.box('#8a5a1a', [x, .0, z], [.012, .005, .012], [0, 0, 0], .01); }
        else { b.add(G.ico0, ['#40399a', '#7a3a90', '#b3302a'][(k >> 1) % 3], [x, .02, z], [.026, .03, .026], [0, 0, 0], .05); b.box('#e8c84a', [x, .05, z], [.013, .006, .013], [0, 0, 0], .01); } } }, true);
    const bellGl = [0, 2, 4, 6, 8, 10, 12].map(k => { const a = k * Math.PI * 2 / 14, s = spriteGlow(Math.sin(a) * .25, .105, Math.cos(a) * .25, .1, '#ffd060', 0); grp.add(s); return s; });
    hem.position.y = .075;   // the figure's feet sit a little below the floor: lift the golden hem and its bells above it
    const tur = mkG(9868, b => { b.add(G.ico1, '#f2ead8', [0, 1.1, -.004], [.125, .072, .125], [0, 0, 0], .04); b.add(G.cyl6, '#e0d4b4', [0, 1.062, -.004], [.118, .022, .118], [0, 0, 0], .03); b.add(G.ico0, '#f6efdc', [0, 1.17, -.01], [.085, .045, .085], [0, .4, 0], .04);
      b.add(G.cyl6, '#40399a', [0, 1.085, -.004], [.123, .008, .123], [0, 0, 0], .02); }, true);
    const plate = mkG(9869, b => { b.box('#f4c850', [0, 1.1, .13], [.115, .034, .012], [0, 0, 0], .01); for (const yy of [1.113, 1.1, 1.087]) b.box('#6a4a12', [0, yy, .1365], [.088, .003, .002], [0, 0, 0], .01); }, true);
    const plGl = spriteGlow(0, 1.1, .15, .3, '#ffd870', 0);
    const bp = mkBPW(grp);
    [robe, eph, ...onyx, hem, tur, plate, plGl].forEach(m => grp.add(m));
    return { grp, robe, eph, sleeves, onyx, hem, bellGl, tur, plate, plGl, bp }; };
  const dressSon = (f, sash, k) => { const grp = new THREE.Group(); f.group.add(grp); const T = '#f4ecd8';
    const tunic = mkG(9890 + k * 4, b => { b.add(G.cylT, T, [0, -.004, 0], [.222, .69, .222], [0, 0, 0], .05); b.add(G.cylT, T, [0, .496, 0], [.18, .43, .15], [0, 0, 0], .05); b.box(T, [0, .86, 0], [.4, .105, .2], [0, 0, 0], .04); }, true);
    const sl = [-1, 1].map(s => { const m = mkG(9891 + k * 4 + (s > 0), b => b.box(T, [0, -.19, 0], [.082, .34, .082], [0, 0, 0], .04), true); f.arms[s > 0 ? 1 : 0].add(m); return m; });
    const sh = mkG(9893 + k * 4, b => { b.add(G.cyl6, sash, [0, .475, 0], [.186, .075, .186], [0, 0, 0], .03); b.add(G.cyl6, GOLD8, [0, .5, 0], [.19, .014, .19], [0, 0, 0], .02); b.box(sash, [.09, .34, .19], [.05, .3, .02], [0, 0, 0], .03); }, true);
    const cap = mkG(9894 + k * 4, b => { b.add(G.cone5, '#f2ead8', [0, 1.07, -.005], [.112, .1, .112], [0, .3, 0], .04); b.add(G.cyl6, '#e0d4b4', [0, 1.062, -.005], [.112, .02, .112], [0, 0, 0], .03); }, true);
    [tunic, sh, cap].forEach(m => grp.add(m)); return { grp, tunic, sl, sh, cap }; };
  // ---------------- the anointing (28:41): a small jar of oil in Moses' hand, a thin stream of gold, a glow on Aaron's head
  const anJar = mkM(9930, b => { b.add(G.cylT, '#c08650', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#f2c444', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  anJar.geometry.translate(0, -.23, 0); anJar.scale.setScalar(.65);   // a small jar whose body sits in Moses' hand (held() puts the mesh origin .12 beyond the hand)
  const anoStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false })); anoStr.visible = false; g.add(anoStr);
  const anoGl = spriteGlow(0, 0, 0, .16, '#ffd070', 0); anoGl.visible = false; g.add(anoGl);
  // ---------------- the state of the world at time t (the tent and the court of Exodus 26-27 stand finished)
  const exo28 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo27(99);
    // the lamp burns all the time; the light in the court rises at evening
    lampL.intensity *= inter ? 1 : (t > 56 ? .8 : .45);
    gateLt.intensity = 1.1 * smooth(56.0, 58.8, t) * (.94 + .06 * Math.sin(t * 12.1));
    // the screen of the entrance is drawn aside to the south while Aaron enters and leaves (30.2-46.6)
    { const gz = 1 - .74 * smooth(30.0, 30.6, t) * (1 - smooth(46.4, 47.0, t)); scrM.scale.set(1, 1, gz); scrM.position.set(XE, FY + VY0 - .02, TC[1] + (1 - gz) * (2 * THW - .06) / 2); }
    if (t >= 56.7 && t < 59.8) scrM.visible = false;   // the anointing camera stands in the court south of the door: the closed screen would hang in front of it
    // ---- the workshop (8.6-30.4)
    const wk = t >= 8.6 && t < 30.4;
    [wkMat, wkTable, wkBack, wkLoom, wkWeave, wkBits, ephM, bpTP, ...bpTR].forEach(m => { m.visible = wk; });
    SPL8.forEach(o => { o.m.visible = wk; const u = smooth(o.tw - .05, o.tw + .2, t) * (1 - smooth(o.tw + .8, o.tw + 1.2, t)); o.m.scale.setScalar(1 + .14 * u); o.gl.visible = wk && u > .01; o.gl.material.opacity = .85 * u; });
    { const u = smooth(8.9, 15.9, t); wkWeave.scale.set(1, .2 + .8 * u, 1); }
    // the ephod unfolds (16.2) and the onyx stones are set (18.5, 18.95), the names are engraved (20.25-21.6 and 21.85-22.95)
    { const u = smooth(16.2, 16.8, t); ephM.scale.set(Math.max(.001, u), 1, 1); ephM.visible = wk && u > .01; }
    ONX.forEach(o => { const u = smooth(o.t0, o.t0 + .35, t); o.m.visible = wk && u > .01; o.m.scale.setScalar(Math.max(.001, u)); o.mk.forEach((q, k) => { const w = smooth(o.tm + o.dm * k, o.tm + o.dm * k + .2, t); q.visible = wk && w > .01; q.scale.set(Math.max(.001, w), 1, Math.max(.001, w)); }); });
    // the breastpiece (23.6), its four rows (25.2-26.4), the stones lit one by one (27.05-), the engraved names (28.35-)
    { const u = smooth(bpTime.plate, bpTime.plate + .5, t); bpTP.visible = wk && u > .01; bpTP.scale.set(Math.max(.001, u), 1, Math.max(.001, u)); }
    bpTR.forEach((m, r) => { const u = smooth(bpTime.rows[r], bpTime.rows[r] + .3, t); m.visible = wk && u > .01; m.scale.setScalar(Math.max(.001, u)); });
    bpTM.forEach((m, k) => { const u = smooth(bpTime.mark + .11 * k, bpTime.mark + .11 * k + .2, t); m.visible = wk && u > .01; m.scale.set(Math.max(.001, u), 1, Math.max(.001, u)); });
    bpGlT.forEach((s, k) => { const u = ON(t, bpTime.glow + .11 * k, bpTime.glow + .11 * k + .2, 29.2, 30.2); s.visible = wk && u > .01; s.material.opacity = .8 * u * (.85 + .15 * Math.sin(t * 7 + k)); });
  };
