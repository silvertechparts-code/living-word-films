  // ---- Exodus 39 (39:1-43). The skilled workers made the sacred garments for Aaron, as the LORD had commanded Moses (39:1): the ephod of gold, blue, purple and scarlet yarn and fine linen, with the two onyx stones engraved with the names of the sons of Israel (39:2-7);
  // the breastpiece with twelve stones in four rows, each engraved with a name (39:8-21); the robe of violet with pomegranates and golden bells at its hem (39:22-26); the tunics, the turban, the caps, the sashes (39:27-29); the plate of the holy diadem of pure gold, engraved "Sacred to the LORD" (39:30-31);
  // the work on the tent of meeting was finished, the Israelites had done it as the LORD had commanded Moses (39:32); they brought the tent, the ark, the table, the lampstand, the altars, the basin and the garments to Moses (39:33-41); Moses inspected the work and blessed them (39:42-43).
  // Cinematic interpretation (Scripture gives none of the pictures): the loom, the stand and the bench in the camp, the workers' hands, the order of the pieces, the display in a row before Moses; no face is given to God; the workers are unnamed.
  const D89 = __D89__;
  const e9n = x => Math.max(.001, x);
  const e9mk = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; return m; };   // a free mesh (not in the scene yet)
  const e9P = (par, sd, f, cast = true) => { const m = e9mk(sd, f, cast); m.visible = false; par.add(m); return m; };                                                        // a hidden mesh in a parent
  const e9G = (par, x = 0, y = 0, z = 0) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const VW = [];                                                       // (no light over the summit)
  const KF = t => .3, KFL = t => .3, KD = t => 0;
  const e9ST = D89.ST, e9RX = D89.ROWX, e9RZ = D89.ROWZ, e9T = D89.T;
  const e9Y = k => hC(e9ST[k][0], e9ST[k][1]);
  const e9WOOD = ['#8a6a3a', '#7e5e30', '#94743e'], e9GD = '#e2b444', e9GH = '#f0c850', e9GM = '#d9a62e', e9GB = '#e8bc4c', e9BR = '#b8743a', e9BRH = '#d98f48', e9BRD = '#8a5428', e9LIN = '#efe6d0', e9LIND = '#d8cdb0';
  const e9BL = '#3a5a9a', e9PU = '#6a3a8a', e9SC = '#b8362e', e9VI = '#5a3a9a';
  const e9Glow = (x, y, z, s, col = '#ffe08a') => { const sp = spriteGlow(x, y, z, s, col, 0); sp.visible = false; g.add(sp); return sp; };
  const e9Set = (sp, a) => { sp.visible = a > .012; sp.material.opacity = Math.max(0, a); };
  const e9Pop = (t, t0, d = .3) => 1 + .22 * Math.sin(Math.PI * clamp((t - t0) / d));
  const e9Fl = t => .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
  const e9Gs = (m, u) => { m.visible = u > .01; m.scale.setScalar(e9n(u)); };
  const e9Gr = (m, u) => { m.visible = u > .01; m.scale.set(1, e9n(u), 1); };
  const e9Show = (o, t, t0, t1, d = .35) => { const u = smooth(t0, t0 + d, t) * (t < t1 ? 1 : 0); o.visible = u > .01; if (o.visible) o.scale.setScalar(e9n(u * e9Pop(t, t0 + .08, d))); return u; };
  // ---------------- the tent of meeting (the larger dark tent of goat-hair cloth with a rug at its door), always there
  const e9TNp = e9ST.TNT, e9TNY = e9Y('TNT'), e9TS = .68, e9DR = [e9TNp[0], e9TNY + .2, e9TNp[1] + .6];
  const e9Tent = e9G(g, e9TNp[0], e9TNY - .02, e9TNp[1]);
  e9Tent.add(tentMesh(rng(8901), '#6a5442', e9TS));
  e9Tent.add(e9mk(8902, b => { b.box('#8a4a3a', [0, .014, .8], [.5, .012, .34], [0, 0, 0], .004); b.box('#d8c9a0', [0, .02, .8], [.36, .005, .2], [0, 0, 0], .002); for (const sx of [-1, 1]) b.box('#5a3a20', [sx * .26, .08, .66], [.026, .16, .026], [0, 0, 0], .004); }, false));
  e9Tent.visible = true;
  const e9TnGl = e9Glow(e9DR[0], e9DR[1] - .03, e9DR[2], .5, '#ffd890');
  // ---------------- the loom: two posts, two beams, a warp of fifteen threads; the rows of the weft appear one after the other (gold, linen, blue, scarlet); a shuttle with the gold thread from a spool
  const e9LMp = e9ST.LOM, e9LMY = e9Y('LOM'), e9LH0 = .036, e9LRH = .0075;
  const e9Lm = e9G(g, e9LMp[0], e9LMY, e9LMp[1]);
  e9Lm.add(e9mk(8910, b => { for (const sx of [-1, 1]) { b.box(e9WOOD[0], [sx * .105, .105, 0], [.014, .21, .014], [0, 0, 0], .03); b.box(e9WOOD[2], [sx * .105, .007, 0], [.04, .014, .11], [0, 0, 0], .03); }
    b.box(e9WOOD[1], [0, .213, 0], [.224, .016, .016], [0, 0, 0], .03); b.box(e9WOOD[1], [0, .026, 0], [.224, .014, .014], [0, 0, 0], .03);
    for (let i = 0; i < 15; i++) b.box('#e8dcc0', [-.091 + i * .013, .12, -.003], [.0022, .186, .0026], [0, 0, 0], .004); }));
  const e9WRn = 22, e9WRc = [e9GD, e9GH, e9GD, e9LIN, e9GD, e9SC, e9GD, e9BL];
  const e9WR = Array.from({ length: e9WRn }, (_, k) => ({ m: e9P(e9Lm, 8911 + k, b => b.box(e9WRc[k % 8], [0, e9LH0 + e9LRH * k, 0], [.184, .0068, .006], [0, 0, 0], .01)), t: k < 11 ? .15 + .27 * k : 3.5 + .5 * (k - 11) }));
  const e9Sh = e9P(e9Lm, 8940, b => { b.box('#7a5a38', [0, 0, 0], [.036, .009, .009], [0, 0, 0], .01); b.box(e9GH, [0, .005, 0], [.026, .003, .006], [0, 0, 0], .005); });
  const e9Sp = e9P(e9Lm, 8941, b => { b.add(G.cyl6, e9GD, [0, 0, 0], [.012, .03, .012], [0, 0, 0], .01); b.add(G.cyl6, '#7a5a38', [0, -.004, 0], [.016, .005, .016], [0, 0, 0], .005); b.add(G.cyl6, '#7a5a38', [0, .03, 0], [.016, .005, .016], [0, 0, 0], .005); });
  e9Sp.position.set(-.145, .02, .05);
  const e9Th = e9P(e9Lm, 8942, b => b.box(e9GH, [0, 0, 0], [1, .0028, .0028], [0, 0, 0], .003), false);
  const e9LmGl = e9Glow(e9LMp[0], e9LMY + .12, e9LMp[1] + .03, .2, '#ffd890');
  const e9X1 = new THREE.Vector3(1, 0, 0), e9D1 = new THREE.Vector3();
  // ---------------- the stand on which the garments hang (a pole and a crossbar), and the ephod (39:2-7)
  const e9SDp = e9ST.STD, e9SDY = e9Y('STD'), e9BAR = .215;
  const e9Sd = e9G(g, e9SDp[0], e9SDY, e9SDp[1]);
  const e9SdM = e9P(e9Sd, 8920, b => { b.box(e9WOOD[0], [0, .006, 0], [.17, .012, .1], [0, 0, 0], .03); b.box(e9WOOD[0], [0, .006, 0], [.08, .012, .14], [0, 0, 0], .03); b.box(e9WOOD[1], [0, .11, 0], [.014, .22, .014], [0, 0, 0], .03);
    b.box(e9WOOD[2], [0, e9BAR, 0], [.27, .012, .014], [0, 0, 0], .03); for (const sx of [-1, 1]) b.add(G.ico0, e9GD, [sx * .138, e9BAR, 0], [.011, .011, .011], [0, 0, 0], .01); });
  const e9Ep = e9G(e9Sd, 0, e9BAR - .006, .014);
  const e9Wp = e9P(e9Ep, 8921, b => { for (let i = 0; i < 13; i++) b.box('#e8dcc0', [-.06 + i * .01, -.079, -.005], [.002, .158, .0024], [0, 0, 0], .004); });
  const e9EBd = [[e9GD, .032, 8.79, 9.85], [e9BL, .017, 10.08, 10.5], [e9PU, .017, 10.4, 10.8], [e9SC, .017, 10.7, 11.1], [e9LIN, .076, 11.2, 12.15], [e9GD, .007, 12.0, 12.3]];
  let e9Ytop = 0;
  const e9EB = e9EBd.map(([col, h, t0, t1], k) => { const gr = e9G(e9Ep, 0, -e9Ytop, 0); gr.visible = false;
    const m = e9P(gr, 8922 + k, b => { b.box(col, [0, -h / 2, 0], [.134, h, .008], [0, 0, 0], .012);
      if (k === 0) for (let i = 0; i < 6; i++) b.add(G.ico0, e9GH, [-.055 + .022 * i, -h / 2, .005], [.0042, .0042, .002], [0, 0, 0], .01);
      if (k === 4) for (let i = 0; i < 8; i++) b.box(e9LIND, [-.058 + .0166 * i, -h / 2, .0045], [.0015, h - .004, .001], [0, 0, 0], .004); }); m.visible = true;
    e9Ytop += h; return { gr, t0, t1 }; });
  const e9OX = [-.056, .056], e9ONY = e9BAR + .012;
  const e9Str = e9OX.map((x, k) => e9P(e9Sd, 8930 + k, b => { b.box(e9GD, [x, e9BAR + .006, .006], [.036, .014, .028], [0, 0, 0], .015); b.box(e9GH, [x, e9BAR + .014, .006], [.03, .004, .022], [0, 0, 0], .01); }));
  const e9Onx = e9OX.map((x, k) => { const gr = e9G(e9Sd, x, e9BAR + .01, .026); gr.visible = false;
    gr.add(e9mk(8934 + k, b => { b.add(G.cyl6, e9GD, [0, 0, 0], [.0215, .006, .0215], [Math.PI / 2, 0, 0], .01); b.add(G.ico0, '#2e2a36', [0, 0, .004], [.0165, .0138, .0075], [0, 0, 0], .015); b.add(G.ico0, '#5a5470', [-.005, .005, .009], [.005, .003, .002], [0, 0, 0], .01); })); return gr; });
  const e9OMk = e9OX.map((x, k) => Array.from({ length: 6 }, (_, j) => e9P(e9Sd, 8940 + k * 6 + j, b => b.box('#fff2c0', [x - .008 + .016 * (j % 2), e9BAR + .016 - .0085 * Math.floor(j / 2), .0345], [.0075, .0017, .001], [0, 0, 0], .003), false)));
  const e9OMt = k => 14.95 + .17 * k;                                                                                                           // the time at which engraving mark k (0-11) is made
  const e9EpGl = e9Glow(e9SDp[0], e9SDY + .15, e9SDp[1] + .05, .36, '#ffe0a0');
  const e9OGl = e9OX.map(x => e9Glow(e9SDp[0] + x, e9SDY + e9BAR + .012, e9SDp[1] + .04, .05, '#fff0c8'));
  // the robe (39:22-26): ivory, then violet flows down it; pomegranates and golden bells along its hem
  const e9Rb = e9G(e9Sd, 0, e9BAR - .004, .018), e9RbH = .19;
  const e9RbBody = (col, sd, dz) => e9mk(sd, b => { b.box(col, [0, -.05, dz], [.14, .1, .008], [0, 0, 0], .012); b.box(col, [0, -.145, dz], [.164, .09, .008], [0, 0, 0], .012); for (const sx of [-1, 1]) b.box(col, [sx * .105, -.022, dz], [.07, .04, .01], [0, 0, sx * .22], .012); });
  const e9RbI = e9G(e9Rb, 0, 0, 0); e9RbI.add(e9RbBody('#e8dcc0', 8950, 0)); e9RbI.visible = false;
  const e9RbVg = e9G(e9Rb, 0, 0, .001); e9RbVg.visible = false; e9RbVg.add(e9RbBody(e9VI, 8951, .002));
  const e9RbCl = e9P(e9Rb, 8952, b => { b.box(e9GD, [0, -.004, .006], [.05, .009, .012], [0, 0, 0], .01); b.box(e9GH, [0, -.0085, .008], [.036, .004, .01], [0, 0, 0], .01); });
  const e9HC = [e9VI, e9PU, e9SC, e9BL, e9PU];
  const e9Pm = [0, 1, 2, 3, 4].map(k => ({ m: e9P(e9Rb, 8953 + k, b => { b.add(G.ico1, e9HC[k], [0, 0, 0], [.0092, .0092, .0092], [0, 0, 0], .015); b.add(G.cone5, e9GM, [0, .008, 0], [.004, .004, .004], [0, 0, 0], .01); }), x: -.08 + .04 * k, t: e9T.pom + .12 * k }));
  const e9Bl = [0, 1, 2, 3, 4].map(k => ({ m: e9P(e9Rb, 8960 + k, b => { b.add(G.cylT, e9GD, [0, -.014, 0], [.0105, .017, .0105], [0, 0, 0], .01); b.add(G.ico0, e9GH, [0, -.016, .003], [.0042, .0042, .0034], [0, 0, 0], .01); b.add(G.ico0, '#4a3014', [0, -.019, 0], [.002, .0022, .002], [0, 0, 0], .01); }), x: -.06 + .04 * k, t: e9T.bell + .12 * k }));
  const e9RbGl = e9Glow(e9SDp[0], e9SDY + .11, e9SDp[1] + .05, .34, '#e8d0ff');
  const e9HmGl = [0, 1, 2, 3, 4].map(k => e9Glow(e9SDp[0] - .06 + .04 * k, e9SDY + e9BAR - .004 - e9RbH + .005, e9SDp[1] + .05, .09, '#ffe08a'));
  // the tunic (39:27): fine linen with a blue line at its hem
  const e9Tn = e9G(e9Sd, 0, e9BAR - .004, .018); e9Tn.visible = false;
  e9Tn.add(e9mk(8966, b => { b.box(e9LIN, [0, -.1, 0], [.108, .2, .008], [0, 0, 0], .012); for (const sx of [-1, 1]) b.box(e9LIN, [sx * .082, -.026, 0], [.056, .036, .01], [0, 0, sx * .25], .012);
    for (let i = 0; i < 7; i++) b.box(e9LIND, [-.045 + .015 * i, -.1, .0045], [.0015, .19, .001], [0, 0, 0], .004); b.box(e9BL, [0, -.192, .0048], [.108, .005, .001], [0, 0, 0], .004); b.box(e9GD, [0, -.008, .005], [.04, .006, .001], [0, 0, 0], .004); }));
  const e9TnGlw = e9Glow(e9SDp[0], e9SDY + .11, e9SDp[1] + .05, .16, '#fff0d0');
  // ---------------- the bench: the breastpiece (39:8-21), the turbans, the sashes (39:28-29) and the plate (39:30-31)
  const e9BNp = e9ST.BCH, e9BNY = e9Y('BCH'), e9BT = .1;
  const e9Bn = e9G(g, e9BNp[0], e9BNY, e9BNp[1]);
  const e9BnM = e9P(e9Bn, 8970, b => { b.box(e9WOOD[1], [0, e9BT - .007, 0], [.34, .014, .14], [0, 0, 0], .03); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box(e9WOOD[0], [sx * .155, (e9BT - .014) / 2, sz * .055], [.016, e9BT - .014, .016], [0, 0, 0], .03); });
  const e9BPz = -.03, e9BP = e9G(e9Bn, 0, e9BT, e9BPz); e9BP.visible = false;
  e9BP.add(e9mk(8971, b => { b.box(e9GM, [0, .062, 0], [.124, .114, .008], [0, 0, 0], .015); b.box(e9GH, [0, .062, .0045], [.116, .106, .002], [0, 0, 0], .01); b.box('#c89a2a', [0, .062, .0065], [.108, .098, .002], [0, 0, 0], .01);
    b.box(e9WOOD[0], [0, .045, -.03], [.012, .09, .012], [0, .0, 0], .03); b.box(e9WOOD[0], [0, .004, -.015], [.08, .008, .06], [0, 0, 0], .03); }));
  const e9GC = [['#b8362e', '#d8c04a', '#3a8a4a'], ['#3aa0a8', '#2a4a9a', '#e8e4dc'], ['#d8782a', '#8a6aa0', '#7a3a9a'], ['#3a9a8a', '#2e2a34', '#a8483a']];
  const e9GX = [-.036, 0, .036], e9GY = [.101, .075, .049, .023];
  const e9Gm = [];
  e9GC.forEach((row, r) => row.forEach((col, c) => { const k = r * 3 + c, gr = e9G(e9BP, e9GX[c], e9GY[r], .0085); gr.visible = false;
    gr.add(e9mk(8972 + k, b => { b.add(G.cyl6, e9GD, [0, 0, 0], [.0155, .004, .0155], [Math.PI / 2, 0, 0], .01); b.add(G.ico0, col, [0, 0, .003], [.0125, .0125, .0066], [0, 0, 0], .02); b.add(G.ico0, '#ffffff', [-.0035, .004, .007], [.0034, .0022, .0014], [0, 0, 0], .01); }));
    const mk = e9P(e9BP, 8990 + k, b => b.box('#3a2a18', [e9GX[c], e9GY[r] - .0005, .0128], [.01, .0016, .001], [0, 0, 0], .003), false);
    const gl = e9Glow(e9BNp[0] + e9GX[c], e9BNY + e9BT + e9GY[r], e9BNp[1] + e9BPz + .02, .06, '#fff0c8');
    e9Gm.push({ gr, mk, gl, k, r, c, x: e9BNp[0] + e9GX[c], y: e9BNY + e9BT + e9GY[r], z: e9BNp[1] + e9BPz + .02 }); }));
  const e9BPGl = e9Glow(e9BNp[0], e9BNY + e9BT + .06, e9BNp[1] + e9BPz + .04, .2, '#ffe8b0');
  const e9TuX = [-.11, 0, .11], e9TuZ = -.035;
  const e9Tu = e9TuX.map((x, k) => { const gr = e9G(e9Bn, x, e9BT, e9TuZ); gr.visible = false;
    gr.add(e9mk(9000 + k, b => { b.add(G.cyl6, e9LIN, [0, 0, 0], [.03, .014, .03], [0, 0, 0], .015); b.add(G.cyl6, e9LIND, [0, .012, 0], [.0275, .012, .0275], [0, .4, 0], .015); b.add(G.cyl6, e9LIN, [0, .022, 0], [.022, .012, .022], [0, .8, 0], .015); b.add(G.cyl6, e9LIND, [0, .032, 0], [.014, .008, .014], [0, 0, 0], .015); b.box(e9BL, [0, .008, 0], [.062, .003, .062], [0, .5, 0], .004); }));
    return { gr, t: e9T.tur + .13 * k, x }; });
  const e9SaX = [-.11, .11], e9SaZ = .035;
  const e9Sa = e9SaX.map((x, k) => { const gr = e9G(e9Bn, x, e9BT, e9SaZ); gr.visible = false;
    gr.add(e9mk(9010 + k, b => { [e9BL, e9PU, e9SC, e9LIN, e9GD].forEach((c, q) => b.box(c, [.004 * Math.sin(q * 2 + k), .004 + .0062 * q, .002 * Math.cos(q)], [.09, .0056, .028], [0, .06 * Math.sin(q * 1.7 + k), 0], .012)); }));
    return { gr, t: e9T.sash + .17 * k, x }; });
  const e9PLx = 0, e9PLz = .042, e9PL = e9G(e9Bn, e9PLx, e9BT, e9PLz); e9PL.visible = false;
  e9PL.add(e9mk(9020, b => { b.box(e9GM, [0, .018, 0], [.066, .026, .005], [0, 0, 0], .012); b.box(e9GH, [0, .018, .003], [.06, .02, .002], [0, 0, 0], .01); b.box(e9WOOD[0], [0, .008, -.012], [.012, .016, .012], [0, 0, 0], .03); }));
  const e9PMk = Array.from({ length: 7 }, (_, k) => e9P(e9PL, 9021 + k, b => b.box('#4a3014', [-.024 + .008 * k, .018 + .003 * Math.sin(k * 2.1), .0046], [.0052, .0015, .001], [0, 0, 0], .003), false));
  const e9PGl = e9Glow(e9BNp[0], e9BNY + e9BT + .04, e9BNp[1] + e9PLz + .03, .12, '#ffe8a0');
  // the stylus of the engraver (held in his hand) and the sparks of the work
  const e9Sty = e9mk(9030, b => { b.box('#6a4a2a', [0, -.02, 0], [.006, .07, .006], [0, 0, 0], .004); b.box('#2a1c10', [0, .018, 0], [.004, .012, .004], [0, 0, 0], .002); }, false); e9Sty.visible = false; g.add(e9Sty);
  const e9Spk = e9Glow(0, 0, 0, .04, '#fff0c0');
  const e9Pulse = t => Math.sin(t * 26) > .15 ? 1 : .2;
  // ---------------- the finished work, shown in a row on a rug before Moses (39:33-41): the tent, the ark, the table, the lampstand, the altar of incense, the altar of burnt offering, the basin, the garments
  const e9RY = x => hC(x, e9RZ);
  const e9Rug = e9mk(9040, b => { b.box('#8a4a3a', [0, .004, 0], [3.0, .008, .26], [0, 0, 0], .006); b.box('#d8c9a0', [0, .0085, 0], [2.9, .003, .22], [0, 0, 0], .003); b.box('#3a5a6a', [0, .0095, 0], [2.86, .002, .02], [0, 0, 0], .002); }, false);
  e9Rug.position.set(4.15, e9RY(4.15) - .002, e9RZ); e9Rug.visible = false; g.add(e9Rug);
  const e9It = {};
  const e9MkIt = (nm, tt, f, glh = .1, glc = '#ffe0a0', gls = .4) => { const x = e9RX[nm], gr = e9G(g, x, e9RY(x), e9RZ); f(gr); gr.visible = false; e9It[nm] = { g: gr, gl: e9Glow(x, e9RY(x) + glh, e9RZ + .03, gls * .7, glc), t: tt, x }; return gr; };
  e9MkIt('tent', e9T.tent, gr => { gr.add(tentMesh(rng(9041), '#6a5442', .25)); gr.add(e9mk(9042, b => b.box('#8a4a3a', [0, .004, .2], [.16, .006, .1], [0, 0, 0], .004), false)); }, .1, '#ffd890', .44);
  e9MkIt('ark', e9T.ark, gr => { gr.add(e9mk(9043, b => { b.box(e9GD, [0, .052, 0], [.15, .09, .092], [0, 0, 0], .02); b.box(e9GH, [0, .056, .0465], [.138, .05, .002], [0, 0, 0], .01); b.box(e9GM, [0, .098, 0], [.162, .012, .104], [0, 0, 0], .02); b.box(e9GB, [0, .105, 0], [.15, .006, .092], [0, 0, 0], .015);
      for (const sz of [-1, 1]) b.box(e9GD, [0, .06, sz * .062], [.3, .008, .008], [0, 0, 0], .02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cyl6, e9GH, [sx * .06, .056, sz * .052], [.011, .006, .011], [Math.PI / 2, 0, 0], .01);
      for (const sx of [-1, 1]) { b.add(G.cylT, e9GB, [sx * .056, .108, 0], [.018, .046, .018], [0, 0, 0], .02); b.add(G.ico0, e9GH, [sx * .056, .158, 0], [.017, .017, .017], [0, 0, 0], .01); b.box(e9GD, [sx * .056, .146, -.03], [.034, .005, .03], [-.5, 0, sx * .3], .02); b.box(e9GD, [sx * .056, .146, .03], [.034, .005, .03], [.5, 0, sx * -.3], .02); } })); }, .1, '#ffe08a', .42);
  e9MkIt('table', e9T.table, gr => { gr.add(e9mk(9044, b => { b.box(e9GB, [0, .125, 0], [.2, .012, .11], [0, 0, 0], .02); b.box(e9GH, [0, .1325, 0], [.18, .004, .09], [0, 0, 0], .01); b.box(e9GM, [0, .119, .058], [.206, .014, .006], [0, 0, 0], .02);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box(e9GD, [sx * .088, .0625, sz * .045], [.014, .125, .014], [0, 0, 0], .02);
      for (const [x, z] of [[-.06, -.02], [-.02, -.02], [.02, -.02]]) { b.add(G.cyl6, e9LIN, [x, .135, z], [.017, .006, .017], [0, 0, 0], .01); b.add(G.cyl6, '#c8a860', [x, .141, z], [.012, .004, .012], [0, 0, 0], .01); }
      for (const [x, z] of [[-.06, .025], [-.03, .025]]) b.add(G.cylT, e9GD, [x, .135, z], [.01, .02, .01], [0, 0, 0], .01); for (const [x, z] of [[.03, .022], [.062, .022]]) b.add(G.ico0, e9GD, [x, .15, z], [.015, .018, .015], [0, 0, 0], .01); })); }, .1, '#ffe0a0', .42);
  const e9LFl = [];
  e9MkIt('lamp', e9T.lamp, gr => { gr.add(e9mk(9045, b => { b.add(G.cyl6, e9GD, [0, 0, 0], [.04, .01, .04], [0, 0, 0], .01); b.add(G.cylT, e9GH, [0, .01, 0], [.03, .02, .03], [0, 0, 0], .01); b.add(G.cyl6, e9GD, [0, .03, 0], [.0085, .17, .0085], [0, 0, 0], .01);
      for (const [y, w] of [[.085, .07], [.1, .14], [.115, .21]]) { b.box(e9GD, [0, y, 0], [w, .008, .008], [0, 0, 0], .01); for (const s of [-1, 1]) b.box(e9GD, [s * w / 2, (y + .2) / 2, 0], [.007, .2 - y, .007], [0, 0, 0], .01); }
      for (const x of [-.105, -.07, -.035, 0, .035, .07, .105]) { b.add(G.cyl6, e9GB, [x, .2, 0], [.011, .008, .011], [0, 0, 0], .01); b.add(G.ico0, '#f6dcdc', [x, .192, 0], [.008, .006, .008], [0, 0, 0], .02); } })); }, .12, '#ffe08a', .46);
  e9MkIt('inc', e9T.altar, gr => { gr.add(e9mk(9046, b => { b.box(e9GD, [0, .07, 0], [.07, .14, .07], [0, 0, 0], .02); b.box(e9GH, [0, .1, .0355], [.064, .028, .001], [0, 0, 0], .01); b.box(e9GM, [0, .146, 0], [.086, .012, .086], [0, 0, 0], .02); b.box(e9GB, [0, .154, 0], [.062, .006, .062], [0, 0, 0], .01);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cone5, e9GB, [sx * .036, .152, sz * .036], [.012, .042, .012], [0, 0, 0], .02); for (const sx of [-1, 1]) b.add(G.cyl6, e9GH, [sx * .037, .1, 0], [.012, .005, .012], [0, 0, Math.PI / 2], .01); })); }, .1, '#ffe08a', .36);
  e9MkIt('altar', e9T.altar + .28, gr => { gr.add(e9mk(9047, b => { b.box(e9WOOD[0], [0, .045, 0], [.14, .09, .14], [0, 0, 0], .03); for (const [x, z, sx, sz] of [[0, .0725, .146, .005], [0, -.0725, .146, .005], [.0725, 0, .005, .146], [-.0725, 0, .005, .146]]) b.box(e9BRH, [x, .045, z], [sx, .06, sz], [0, 0, 0], .02);
      b.box(e9BR, [0, .092, 0], [.15, .01, .15], [0, 0, 0], .02); b.box('#3a2a1c', [0, .098, 0], [.12, .004, .12], [0, 0, 0], .01); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cone5, e9BRH, [sx * .072, .092, sz * .072], [.014, .04, .014], [sz * .12, 0, -sx * .12], .02); })); }, .1, '#ffb878', .4);
  e9MkIt('basin', e9T.basin, gr => { gr.add(e9mk(9048, b => { b.add(G.cylT, e9BR, [0, 0, 0], [.056, .014, .056], [0, .2, 0], .02); b.add(G.cyl6, e9BRD, [0, .012, 0], [.03, .07, .03], [0, 0, 0], .015); b.add(G.cylT, e9BRH, [0, .078, 0], [.1, .042, .1], [0, 0, 0], .02); b.add(G.cyl6, e9BR, [0, .116, 0], [.108, .008, .108], [0, 0, 0], .01); b.add(G.cyl6, '#7fb4c4', [0, .115, 0], [.09, .004, .09], [0, 0, 0], .01); })); }, .1, '#ffc080', .4);
  e9MkIt('gar', e9T.gar, gr => { gr.add(e9mk(9049, b => { b.box(e9WOOD[0], [0, .006, 0], [.16, .012, .1], [0, 0, 0], .03); b.box(e9WOOD[1], [0, .11, 0], [.014, .22, .014], [0, 0, 0], .03); b.box(e9WOOD[2], [0, .215, 0], [.27, .012, .014], [0, 0, 0], .03);
      b.box(e9VI, [0, .162, .012], [.14, .1, .008], [0, 0, 0], .012); b.box(e9VI, [0, .066, .012], [.164, .09, .008], [0, 0, 0], .012); for (const sx of [-1, 1]) b.box(e9VI, [sx * .105, .19, .012], [.07, .04, .01], [0, 0, sx * .22], .012);
      for (let i = 0; i < 5; i++) { b.add(G.ico1, e9HC[i], [-.08 + .04 * i, .03, .022], [.0085, .0085, .0085], [0, 0, 0], .015); b.add(G.cylT, e9GD, [-.06 + .04 * i - (i === 4 ? .08 : 0) * 0, .024, .022], [.0085, .014, .0085], [0, 0, 0], .01); }
      b.box(e9GM, [0, .15, .02], [.074, .074, .006], [0, 0, 0], .015); e9GC.forEach((row, r) => row.forEach((col, c) => b.add(G.ico0, col, [-.022 + .022 * c, .178 - .0185 * r, .0245], [.0066, .0066, .0034], [0, 0, 0], .02)));
      b.add(G.cyl6, e9LIN, [0, .222, 0], [.03, .014, .03], [0, 0, 0], .015); b.add(G.cyl6, e9LIND, [0, .234, 0], [.026, .012, .026], [0, .4, 0], .015); b.add(G.cyl6, e9LIN, [0, .244, 0], [.02, .01, .02], [0, .8, 0], .015); b.box(e9GM, [0, .234, .026], [.04, .018, .004], [0, 0, 0], .012); })); }, .14, '#ffe8b0', .5);
  for (const nm of ['lamp']) for (let k = 0; k < 7; k++) { const x = e9RX[nm] + (k - 3) * .035; e9LFl.push(e9Glow(x, e9RY(x) + .21, e9RZ + .02, .06, '#ffd890')); }
  const e9Bun = [0, 1, 2, 3].map(k => { const m = e9mk(9060 + k, b => { b.box(k % 2 ? '#a8564a' : e9LIN, [0, 0, 0], [.07, .05, .06], [0, .3 * k, 0], .02); b.box(e9GD, [0, .026, 0], [.072, .006, .01], [0, .3 * k, 0], .01); }, false); m.visible = false; g.add(m); return m; });
  const e9BlGl = e9Glow(4.4, e9RY(4.4) + .3, 9.55, 1.4, '#fff0c0');
  const e9ItList = ['tent', 'ark', 'table', 'lamp', 'inc', 'altar', 'basin', 'gar'];
  // the path of Moses while he inspects (53.77-55.6), the time at which he is by each piece
  const e9MsX = u => lerp(3.3, 4.7, clamp(u)), e9MsAt = nm => 53.77 + 1.83 * (e9RX[nm] - 3.3) / 1.4;
  const e9Hit = (x, y, z, a) => { e9Spk.position.set(x, y, z); e9Set(e9Spk, a); };
  const exo89 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets)
    const fl = e9Fl(t);
    e9Set(e9TnGl, .22 + .38 * ON(t, 37.9, 38.6, 41.2, 42.6) + .25 * ON(t, 42.9, 43.4, 45.0, 46.0) + .2 * ON(t, 47.0, 47.4, 53.0, 54.0));
    // ---- the loom: the weft rows (the hook), the shuttle and the gold thread
    { const on = t < 37.75; e9Lm.visible = on; let n = 0;
      e9WR.forEach(o => { const u = smooth(o.t, o.t + .16, t); o.m.visible = on && u > .01; o.m.scale.set(e9n(u), 1, 1); if (u > .5) n++; });
      const yt = e9LH0 + e9LRH * n + .008, mv = t < 9.7, sx = mv ? .082 * Math.sin(t * 6.2) : .1;
      e9Sh.visible = on; e9Sh.position.set(sx, yt, .009); e9Sp.visible = on;
      e9D1.set(sx + .145, yt - .052, .009 - .05); const L = e9D1.length(); e9Th.visible = on; e9Th.position.set(-.145 + e9D1.x / 2, .052 + e9D1.y / 2, .05 + e9D1.z / 2); e9Th.scale.set(L, 1, 1); e9Th.quaternion.setFromUnitVectors(e9X1, e9D1.normalize());
      e9Set(e9LmGl, on ? (.3 + .1 * Math.sin(t * 5) + .3 * ON(t, .05, .5, 2.8, 3.5) + .2 * ON(t, 8.7, 9.0, 9.7, 10.4)) * fl : 0); }
    // ---- the stand and the ephod (39:2-7)
    { const on = t >= 7.45 && t < 32.12, ep = t >= 7.45 && t < 25.15; e9SdM.visible = on;
      e9Wp.visible = ep; e9Wp.scale.set(1, e9n(smooth(7.45, 8.5, t)), 1);
      e9EB.forEach(o => { const u = smooth(o.t0, o.t1, t); o.gr.visible = ep && u > .01; o.gr.scale.set(1, e9n(u), 1); });
      e9Str.forEach((m, k) => { const u = smooth(e9T.strap + .15 * k, e9T.strap + .15 * k + .6, t); m.visible = ep && u > .01; m.scale.set(e9n(u), 1, 1); });
      e9Onx.forEach((gr, k) => { e9Show(gr, t, e9T.onyx + .2 * k, 25.15); gr.visible = gr.visible && ep; });
      e9OMk.forEach((arr, k) => arr.forEach((m, j) => { const q = j * 2 + k; m.visible = ep && t >= e9OMt(q); }));
      e9Set(e9EpGl, ep ? (.18 + .25 * ON(t, 8.8, 9.3, 10.0, 10.8) + .2 * ON(t, 10.1, 10.6, 11.0, 11.6) + .2 * ON(t, 11.2, 11.8, 12.2, 12.9) + .15 * ON(t, 16.4, 17.0, 17.8, 18.4)) * fl : 0);
      e9OGl.forEach((sp, k) => e9Set(sp, ep ? (.3 * ON(t, e9T.onyx + .2 * k, e9T.onyx + .35 + .2 * k, 14.7, 15.2) + .4 * ON(t, e9T.sons + .1 * k, e9T.sons + .5, 17.9, 18.4) + .2 * e9Pulse(t) * ON(t, 14.95, 15.2, 16.4, 16.7)) * fl : 0));
      // the robe (39:22-26)
      const rb = t >= 25.15 && t < 31.05, rv = smooth(e9T.violet, e9T.violet + .9, t);
      e9Rb.visible = rb || (t >= 31.05 && t < 32.12); e9RbI.visible = rb && t >= e9T.robe - .05; e9RbI.scale.set(1, e9n(smooth(e9T.robe, e9T.robe + .8, t)), 1);
      e9RbVg.visible = rb && rv > .01; e9RbVg.scale.set(1, e9n(rv), 1); e9RbCl.visible = rb && t >= e9T.violet + .5;
      e9Pm.forEach(o => { const u = smooth(o.t, o.t + .22, t); o.m.visible = rb && u > .01; o.m.position.set(o.x, -e9RbH + .004, .008); o.m.scale.setScalar(e9n(u * e9Pop(t, o.t + .05, .25))); });
      e9Bl.forEach((o, k) => { const u = smooth(o.t, o.t + .22, t), sw = ON(t, o.t, o.t + .12, 29.9, 31.0); o.m.visible = rb && u > .01; o.m.position.set(o.x, -e9RbH + .006, .008); o.m.rotation.z = (.28 * sw + .06) * Math.sin(t * 10 + k * 1.3); o.m.scale.setScalar(e9n(u * e9Pop(t, o.t + .05, .25))); });
      e9Set(e9RbGl, rb ? (.14 + .3 * ON(t, e9T.violet, e9T.violet + .5, 27.3, 27.9)) * fl : 0);
      e9HmGl.forEach((sp, k) => e9Set(sp, rb ? (.7 * ON(t, e9T.bell + .12 * k, e9T.bell + .26 + .12 * k, 29.5 + .1 * k, 29.9 + .1 * k) + .55 * ON(t, 30.1 + .15 * k, 30.3 + .15 * k, 30.55 + .15 * k, 30.9 + .15 * k)) : 0));
      // the tunic (39:27)
      const tn = t >= 31.05 && t < 32.12; e9Tn.visible = tn; { const u = smooth(e9T.tun - .35, e9T.tun + .25, t); e9Tn.scale.set(1, e9n(u * e9Pop(t, e9T.tun, .3)), 1); } e9Set(e9TnGlw, tn ? .18 * ON(t, 31.4, 31.8, 31.95, 32.12) : 0); }
    // ---- the bench: the breastpiece (39:8-21)
    { const on = t >= 7.45 && t < 37.75; e9BnM.visible = on; const bp = t >= e9T.brk && t < 31.05;
      { const u = smooth(e9T.brk, e9T.brk + .5, t); e9BP.visible = bp && u > .01; e9BP.scale.set(e9n(u), e9n(u * e9Pop(t, e9T.brk + .1, .35)), e9n(u)); }
      e9Gm.forEach(o => { const tg = e9T.gem + .07 * o.k; e9Show(o.gr, t, tg, 99, .3); o.gr.visible = o.gr.visible && bp; o.mk.visible = bp && t >= 23.5 + .1 * o.k;
        const rg = .5 * ON(t, e9T.row + .25 * o.r, e9T.row + .35 + .25 * o.r, e9T.row + .6 + .25 * o.r, e9T.row + .95 + .25 * o.r), tr = .85 * ON(t, e9T.tribe + .1 * o.k, e9T.tribe + .2 + .1 * o.k, e9T.tribe + .32 + .1 * o.k, e9T.tribe + .6 + .1 * o.k),
          sk = .8 * ON(t, 23.5 + .1 * o.k, 23.6 + .1 * o.k, 23.7 + .1 * o.k, 24.0 + .1 * o.k), pl = .3 * ON(t, tg, tg + .1, tg + .25, tg + .6);
        e9Set(o.gl, bp ? Math.min(1, rg + tr + pl + (t > 24.6 ? .35 * ON(t, 24.6, 25.0, 30.0, 31.0) : 0)) * fl : 0); });
      e9Set(e9BPGl, bp ? (.2 + .22 * ON(t, e9T.brk, e9T.brk + .5, 19.0, 19.6) + .2 * ON(t, 20.0, 20.5, 25.0, 25.6)) * fl : 0);
      // the turbans, the sashes and the plate (39:28-31)
      const tu = t >= 32.12 && t < 37.75; e9Tu.forEach(o => { e9Show(o.gr, t, o.t, 37.75, .3); o.gr.visible = o.gr.visible && tu; });
      e9Sa.forEach(o => { e9Show(o.gr, t, o.t, 37.75, .3); o.gr.visible = o.gr.visible && tu; });
      const pl = t >= e9T.plate && t < 37.75; { const u = smooth(e9T.plate, e9T.plate + .4, t); e9PL.visible = pl && u > .01; const mvp = smooth(35.2, 35.75, t), q = mvp * mvp * (3 - 2 * mvp);
        e9PL.position.set(e9PLx, e9BT + .006 * q + .018 * Math.sin(Math.PI * q), lerp(e9PLz, e9TuZ + .033, q)); e9PL.scale.setScalar(e9n(u * e9Pop(t, e9T.plate + .1, .3))); e9PL.rotation.x = -.35 * q; }
      e9PMk.forEach((m, k) => { m.visible = pl && t >= e9T.pengr + .13 * k; });
      e9Set(e9PGl, pl ? (.2 + .2 * ON(t, e9T.plate, e9T.plate + .4, 34.4, 35.0) + .45 * ON(t, 35.7, 36.0, 36.9, 37.7)) * fl : 0);
      // the engraver's sparks: the stones (14.95-16.9), the gems (23.44-24.7) and the plate (34.73-35.7)
      let sp = 0, sx = 0, sy = 0, sz = 0;
      if (t >= 14.95 && t < 16.95) { const q = Math.min(11, Math.floor((t - 14.95) / .17)), k = q % 2; sp = e9Pulse(t) * .6; sx = e9SDp[0] + e9OX[k]; sy = e9SDY + e9BAR + .012; sz = e9SDp[1] + .05; }
      else if (t >= 23.44 && t < 24.75) { const o = e9Gm[Math.min(11, Math.floor((t - 23.5) / .1))] || e9Gm[0]; sp = e9Pulse(t) * .55; sx = o.x; sy = o.y; sz = o.z + .01; }
      else if (t >= e9T.pengr && t < 35.75) { const k = Math.min(6, Math.floor((t - e9T.pengr) / .13)); sp = e9Pulse(t) * .55; sx = e9BNp[0] - .024 + .008 * k; sy = e9BNY + e9BT + .02; sz = e9BNp[1] + e9PLz + .02; }
      e9Hit(sx, sy, sz, sp); }
    // ---- the row of the finished work before Moses (46.1-): each piece comes when it is named, with a flash
    { const on = t >= 46.1; e9Rug.visible = on;
      e9ItList.forEach(nm => { const o = e9It[nm]; e9Show(o.g, t, o.t, 99, .4); o.g.visible = o.g.visible && on;
        const fa = .65 * ON(t, o.t, o.t + .15, o.t + .5, o.t + 1.2), pa = t >= 53.77 && t < 56.2 ? .38 * ON(t, e9MsAt(nm) - .25, e9MsAt(nm), e9MsAt(nm) + .2, e9MsAt(nm) + .7) : 0, ba = t >= 59.2 ? .35 * smooth(59.3, 60.4, t) : 0;
        e9Set(o.gl, o.g.visible ? Math.min(.6, .08 + .8 * fa + pa + ba) * fl : 0); });
      e9LFl.forEach((sp, k) => e9Set(sp, e9It.lamp.g.visible ? (.75 + .15 * Math.sin(t * 9 + k * 2.1)) * smooth(e9T.lamp + .1, e9T.lamp + .4, t) : 0));
      e9Set(e9BlGl, t >= 59.25 ? .5 * smooth(59.3, 60.6, t) * (1 - .0 * smooth(62.0, 62.9, t)) : 0);
      e9Bun.forEach(m => { m.visible = false; }); }
  };
