  // ---- Exodus 37 (37:1-29; the NRSV-CE verse numbers). Bezalel made the ark of acacia wood, covered inside and out with pure gold, with a molding of gold (37:1-2); four gold rings were cast and poles of acacia, covered in gold, were made to carry it (37:3-5);
  // a cover of pure gold with two cherubim of beaten gold at its ends, from the same piece, facing each other, wings spread upward, shielding the cover (37:6-9); the table of acacia and pure gold with its dishes, cups, pitchers and bowls (37:10-16);
  // the lampstand of one piece of beaten gold, six branches, almond blossoms, seven lamps (37:17-24); the altar of incense of acacia, covered in gold, with horns and rings for poles (37:25-28); the holy anointing oil and the pure, fragrant incense prepared by a perfumer (37:29).
  // Cinematic interpretation (Scripture gives none of the pictures): the workshop in the camp (the anvil, the forge, the bench, the stations of the pieces), the craftsmen and the order of the picture; the chapter's passive verbs ("was made") are shown with anonymous craftsmen; no figure and no face of God.
  const D87 = __D87__;
  const e7n = x => Math.max(.001, x);
  const e7mk = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; return m; };   // a free mesh (not in the scene yet)
  const e7P = (par, sd, f, cast = true) => { const m = e7mk(sd, f, cast); m.visible = false; par.add(m); return m; };                                                        // a hidden mesh in a parent
  const e7G = (par, x = 0, y = 0, z = 0) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const VW = [];                                                       // (no light over the summit)
  const KF = t => .3, KFL = t => .3, KD = t => 0;
  const e7ST = D87.ST, e7AL = D87.AL, e7AW = D87.AW, e7AH = D87.AH, e7BH = D87.BH, e7T = D87.T;
  const e7Y = k => hC(e7ST[k][0], e7ST[k][1]);
  const e7WOOD = ['#8a6a3a', '#7e5e30', '#94743e'], e7GD = '#e2b444', e7GH = '#f0c850', e7GM = '#d9a62e', e7GB = '#e8bc4c', e7STONE = '#8a857a', e7CLAY = '#a8683c';
  const e7Glow = (x, y, z, s, col = '#ffe08a') => { const sp = spriteGlow(x, y, z, s, col, 0); sp.visible = false; g.add(sp); return sp; };
  const e7Set = (sp, a) => { sp.visible = a > .012; sp.material.opacity = Math.max(0, a); };
  const e7Pop = (t, t0, d = .3) => 1 + .25 * Math.sin(Math.PI * clamp((t - t0) / d));
  const e7Fl = t => .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
  // a ring of eight small bars, its axis along x (radius R, thickness th)
  const e7Ring = (b, col, R, th) => { for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; b.box(col, [0, R * Math.cos(a), R * Math.sin(a)], [th * 1.4, th, 2 * R * Math.sin(Math.PI / 8) * 1.12], [a, 0, 0], .03); } };
  // ---------------- the anvil (a stump with a flat stone) and the sheet of gold that is beaten on it: it is there from the first frame (the hook)
  const e7ANp = e7ST.ANV, e7ANY = e7Y('ANV');
  const e7Anv = e7mk(8701, b => { b.add(G.cyl6, '#6a4a2a', [0, 0, 0], [.075, .19, .075], [0, .3, 0], .03); b.box(e7STONE, [0, .205, 0], [.17, .03, .13], [0, .1, 0], .04); b.box('#756f64', [.02, .225, .01], [.05, .01, .05], [0, .5, 0], .04); });
  e7Anv.position.set(e7ANp[0], e7ANY, e7ANp[1]); g.add(e7Anv);
  const e7Sheet = e7mk(8702, b => { b.box(e7GH, [0, 0, 0], [.13, .004, .095], [0, .1, 0], .02); b.box(e7GD, [.04, .002, .03], [.05, .003, .04], [0, .5, 0], .03); });
  e7Sheet.position.set(e7ANp[0], e7ANY + .222, e7ANp[1]); g.add(e7Sheet);
  const e7AnvGl = e7Glow(e7ANp[0], e7ANY + .24, e7ANp[1], .24, '#ffd890'), e7AnvGl2 = e7Glow(e7ANp[0], e7ANY + .24, e7ANp[1], .1, '#fff2c8');
  // the mallet (held by the worker at the anvil; the grip is at the origin's -.12)
  const e7Mal = e7mk(8703, b => { b.box('#6a4a2a', [0, -.04, 0], [.012, .16, .012], [0, 0, 0], .01); b.box('#7a5a38', [0, .05, 0], [.05, .03, .028], [0, 0, 0], .01); }); e7Mal.visible = false; g.add(e7Mal);
  // ---------------- the forge: a clay furnace with glowing coals, a crucible of molten gold, and the stone mould for the four rings
  const e7FGp = e7ST.FG, e7FGY = e7Y('FG'), e7MLp = [e7FGp[0] + .15, e7FGp[1] + .03], e7MLY = hC(e7MLp[0], e7MLp[1]);
  const e7Forge = e7mk(8704, b => { b.add(G.cylT, e7CLAY, [0, 0, 0], [.065, .13, .065], [0, .2, 0], .04); b.add(G.cyl6, '#2a1a10', [0, .125, 0], [.045, .012, .045], [0, 0, 0], .01);
    for (let k = 0; k < 6; k++) b.add(G.ico0, ['#ff7a30', '#ffb040', '#e85a20'][k % 3], [Math.cos(k * 1.1) * .024, .14, Math.sin(k * 1.1) * .022], [.012, .01, .012], [k, k, 0], .02);
    b.box('#6a4a2a', [-.1, .025, .03], [.07, .05, .04], [0, .3, 0], .03); b.box('#3a2a1c', [-.14, .04, .03], [.05, .012, .012], [0, .3, .1], .02);
    b.box(e7STONE, [e7MLp[0] - e7FGp[0], .02, e7MLp[1] - e7FGp[1]], [.13, .03, .1], [0, 0, 0], .04);
    for (const [dx, dz] of [[-.03, -.025], [.03, -.025], [-.03, .025], [.03, .025]]) b.add(G.cyl6, '#3a342c', [e7MLp[0] - e7FGp[0] + dx, .033, e7MLp[1] - e7FGp[1] + dz], [.017, .004, .017], [0, 0, 0], .01); });
  e7Forge.position.set(e7FGp[0], e7FGY, e7FGp[1]); g.add(e7Forge);
  const e7Cru = e7mk(8705, b => { b.add(G.cylT, '#7a5a42', [0, 0, 0], [.03, .036, .03], [0, 0, 0], .03); b.add(G.cyl6, '#ffd060', [0, .034, 0], [.024, .004, .024], [0, 0, 0], .01); }); g.add(e7Cru);
  const e7Pour = e7mk(8706, b => { b.box('#ffc860', [0, -.5, 0], [.007, 1, .007], [0, 0, 0], 0); }, false); e7Pour.visible = false; g.add(e7Pour);
  const e7FgGl = e7Glow(e7FGp[0], e7FGY + .16, e7FGp[1], .36, '#ff9a40'), e7FgGl2 = e7Glow(e7FGp[0], e7FGY + .16, e7FGp[1], .15, '#ffd080'), e7MlGl = e7Glow(e7MLp[0], e7MLY + .06, e7MLp[1], .2, '#ffcc60');
  // ---------------- the bench with the tools, the pile of planks beside it
  const e7BNp = e7ST.BEN, e7BNY = e7Y('BEN');
  const e7Bench = e7mk(8710, b => { b.box('#7e5e30', [0, e7BH - .01, 0], [.52, .02, .27], [0, 0, 0], .03); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .23, (e7BH - .02) / 2, sz * .1], [.03, e7BH - .02, .03], [0, 0, 0], .03);
    b.box('#6a4a2a', [0, .03, 0], [.44, .014, .02], [0, 0, 0], .03);
    b.box('#6a4a2a', [.215, e7BH + .006, -.1], [.08, .012, .012], [0, .5, 0], .03); b.box('#b8bcc4', [-.2, e7BH + .004, -.105], [.06, .004, .012], [0, -.3, 0], .02);
    for (let k = 0; k < 5; k++) b.add(G.ico0, '#d8c090', [.19 + .02 * k, e7BH + .004, .1 - .02 * (k % 3)], [.012, .004, .008], [k, k, 0], .03); });
  e7Bench.position.set(e7BNp[0], e7BNY, e7BNp[1]); g.add(e7Bench);
  const e7Planks = e7mk(8711, b => { for (let k = 0; k < 4; k++) b.box(e7WOOD[k % 3], [0, .014 + .028 * k, 0], [.26, .026, .06], [0, .08 * (k - 1.5), 0], .04); });
  e7Planks.position.set(e7BNp[0] - .5, e7BNY, e7BNp[1] + .12); g.add(e7Planks);
  // ---------------- the ark (37:1-9): everything is a child of one group, so that it can be lifted by the poles
  const e7Ark = e7G(g, e7BNp[0], e7BNY + e7BH, e7BNp[1]);
  const ark2world = m => [e7Ark.position.x + m.position.x, e7Ark.position.y + m.position.y, e7Ark.position.z + m.position.z];
  const e7Fl0 = e7P(e7Ark, 8720, b => b.box(e7WOOD[0], [0, .007, 0], [e7AL, .014, e7AW], [0, 0, 0], .03));
  const e7Wl = [['N', 0, -(e7AW / 2 - .007), e7AL, .014], ['S', 0, e7AW / 2 - .007, e7AL, .014], ['W', -(e7AL / 2 - .007), 0, .014, e7AW], ['E', e7AL / 2 - .007, 0, .014, e7AW]].map(([nm, x, z, sx, sz], k) => ({ nm, m: e7P(e7Ark, 8721 + k, b => b.box(e7WOOD[k % 3], [x, e7AH / 2, z], [sx, e7AH, sz], [0, 0, 0], .03)), t: 2.0 + .3 * k }));
  const e7Out = [['N', 0, -(e7AW / 2 + .004), e7AL + .016, .008], ['S', 0, e7AW / 2 + .004, e7AL + .016, .008], ['W', -(e7AL / 2 + .004), 0, .008, e7AW + .016], ['E', e7AL / 2 + .004, 0, .008, e7AW + .016]].map(([nm, x, z, sx, sz], k) => ({ m: e7P(e7Ark, 8730 + k, b => { b.box(e7GD, [x, e7AH / 2, z], [sx, e7AH, sz], [0, 0, 0], .03); b.box(e7GH, [x, e7AH * .8, z * 1.02], [sx * .96, e7AH * .25, sz * .96], [0, 0, 0], .02); }), t: 3.1 + .4 * k, gl: e7Glow(e7BNp[0] + x * 1.1, e7BNY + e7BH + e7AH * .5, e7BNp[1] + z * 1.3, .22) }));
  const e7InF = e7P(e7Ark, 8740, b => { b.box(e7GH, [0, .018, 0], [e7AL - .034, .008, e7AW - .034], [0, 0, 0], .02); });
  const e7Inn = [['N', 0, -(e7AW / 2 - .021), e7AL - .04, .008], ['S', 0, e7AW / 2 - .021, e7AL - .04, .008], ['W', -(e7AL / 2 - .021), 0, .008, e7AW - .04], ['E', e7AL / 2 - .021, 0, .008, e7AW - .04]].map(([nm, x, z, sx, sz], k) => ({ m: e7P(e7Ark, 8741 + k, b => b.box(e7GB, [x, e7AH / 2 + .004, z], [sx, e7AH - .02, sz], [0, 0, 0], .02)), t: 5.4 + .35 * k }));
  const e7InGl = e7Glow(e7BNp[0], e7BNY + e7BH + e7AH + .02, e7BNp[1], .3, '#ffe08a');
  const e7Mo = [['N', 0, -(e7AW / 2 - .001), e7AL + .02, .024], ['S', 0, e7AW / 2 - .001, e7AL + .02, .024], ['W', -(e7AL / 2 - .001), 0, .024, e7AW + .02], ['E', e7AL / 2 - .001, 0, .024, e7AW + .02]].map(([nm, x, z, sx, sz], k) => ({ m: e7P(e7Ark, 8750 + k, b => { b.box(e7GM, [x, 0, z], [sx, .014, sz], [0, 0, 0], .02); b.box(e7GH, [x, .006, z], [sx * .98, .006, sz * .98], [0, 0, 0], .01); }), t: 6.94 + .41 * k, gl: e7Glow(e7BNp[0] + x, e7BNY + e7BH + e7AH + .02, e7BNp[1] + z, .18) }));
  // the four rings: cast in the mould (9.6-10.2), cooled (to 10.4), carried to the ark (10.4-11.2)
  const e7RT = [[-.095, -(e7AW / 2 + .016)], [.095, -(e7AW / 2 + .016)], [-.095, e7AW / 2 + .016], [.095, e7AW / 2 + .016]];
  const e7Rg = [0, 1, 2, 3].map(k => { const m = e7P(e7Ark, 8760 + k, b => e7Ring(b, e7GD, .018, .007)); const dx = k % 2 ? .03 : -.03, dz = k < 2 ? -.025 : .025; m.userData = { s: [e7MLp[0] + dx - e7BNp[0], e7MLY + .045 - (e7BNY + e7BH), e7MLp[1] + dz - e7BNp[1]], t0: 9.6 + .2 * k, tl: 10.4 + .08 * k, ta: 10.95 + .08 * k }; return m; });
  const e7RgGl = e7Rg.map(m => e7Glow(e7MLp[0], e7MLY + .06, e7MLp[1], .11, '#ff9a40'));
  // the poles of acacia (slid through the rings on the long sides, 11.5-12.6) and their gold (13.03-13.85)
  const e7PL = e7AL + .36, e7Pl = [0, 1].map(k => { const z = (k ? 1 : -1) * (e7AW / 2 + .016);
    const w = e7P(e7Ark, 8770 + k, b => b.box('#8a6a3a', [0, 0, 0], [e7PL, .016, .016], [0, 0, 0], .03)), gd = e7P(e7Ark, 8772 + k, b => { b.box(e7GD, [0, 0, 0], [e7PL, .022, .022], [0, 0, 0], .03); b.box(e7GH, [0, .006, 0], [e7PL * .96, .008, .02], [0, 0, 0], .01); });
    return { w, gd, z, t: 11.5 + .5 * k, tg: 13.03 + .3 * k, gl: e7Glow(e7BNp[0], e7BNY + e7BH + .045, e7BNp[1] + z, .34) }; });
  // the cover (the mercy seat) of pure gold and its two cherubim
  const e7Cov = e7P(e7Ark, 8780, b => { b.box(e7GB, [0, 0, 0], [e7AL + .02, .012, e7AW + .02], [0, 0, 0], .02); b.box(e7GH, [0, .004, 0], [e7AL, .005, e7AW - .02], [0, 0, 0], .01); });
  const e7CovGl = e7Glow(e7BNp[0], e7BNY + e7BH + e7AH + .03, e7BNp[1], .4, '#ffe08a');
  const e7CovY = e7AH + .02;
  const e7Ch = [-1, 1].map((sg, k) => { const grp = e7G(e7Ark, sg * (e7AL / 2 - .045), e7CovY + .006, 0); grp.visible = false;
    const body = e7P(grp, 8790 + k, b => { b.box(e7GM, [0, .005, 0], [.056, .01, .05], [0, 0, 0], .02); b.add(G.cylT, e7GB, [0, .01, 0], [.022, .075, .022], [0, 0, 0], .03); b.box(e7GD, [0, .082, 0], [.05, .014, .026], [0, 0, 0], .02); b.box(e7GH, [0, .052, .018], [.03, .03, .006], [0, 0, 0], .01); }); body.visible = true;
    const head = e7G(grp, 0, .094, 0); const hm = e7P(head, 8792 + k, b => { b.add(G.ico0, e7GH, [0, .018, 0], [.02, .02, .02], [0, 0, 0], .01); b.add(G.ico0, e7GM, [0, .026, -.003], [.021, .014, .021], [0, 0, 0], .01); b.box(e7GM, [0, .015, .02], [.008, .008, .012], [0, 0, 0], .01); b.box('#4a3014', [-.007, .021, .0185], [.004, .004, .004], [0, 0, 0], 0); b.box('#4a3014', [.007, .021, .0185], [.004, .004, .004], [0, 0, 0], 0); }); hm.visible = true;
    const mkW = s => { const pv = e7G(grp, s * .024, .082, 0), wz = e7G(pv, 0, 0, 0); const fm = e7P(wz, 8794 + k * 2 + (s > 0 ? 1 : 0), b => { [[.07, 0, .03], [.088, -.011, .032], [.105, -.022, .034], [.12, -.033, .034]].forEach(([L, y, w], q) => b.box(q % 2 ? e7GH : e7GD, [s * L / 2, y, 0], [L, .008, w], [0, 0, 0], .02)); }); fm.visible = true; return { pv, wz, s }; };
    return { grp, head, wR: mkW(1), wL: mkW(-1), sg, t0: 18.68 + .22 * k }; });
  const e7ChGl = e7Ch.map(c => e7Glow(e7BNp[0] + c.sg * (e7AL / 2 - .045), e7BNY + e7BH + e7CovY + .02, e7BNp[1], .16, '#ffe08a'));
  // ---------------- the table (37:10-16): a board on four legs (wood), then gold over it, then the vessels
  const e7TBp = e7ST.TBS, e7TBY = e7Y('TBS'), e7TL = .24, e7TW = .12, e7TH = .13;
  const e7Tb = e7G(g, e7TBp[0], e7TBY, e7TBp[1]);
  const e7TT = e7P(e7Tb, 8800, b => b.box(e7WOOD[1], [0, e7TH - .007, 0], [e7TL, .014, e7TW], [0, 0, 0], .03));
  const e7TLg = [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz], k) => ({ m: e7P(e7Tb, 8801 + k, b => b.box(e7WOOD[k % 3], [sx * (e7TL / 2 - .012), (e7TH - .014) / 2, sz * (e7TW / 2 - .012)], [.016, e7TH - .014, .016], [0, 0, 0], .03)), t: 31.0 + .25 * k,
    gd: e7P(e7Tb, 8805 + k, b => b.box(e7GD, [sx * (e7TL / 2 - .012), (e7TH - .014) / 2, sz * (e7TW / 2 - .012)], [.021, e7TH - .014, .021], [0, 0, 0], .03)), tg: 32.4 + .17 * k }));
  const e7TPl = e7P(e7Tb, 8810, b => { b.box(e7GB, [0, e7TH + .0035, 0], [e7TL + .006, .007, e7TW + .006], [0, 0, 0], .02); b.box(e7GH, [0, e7TH + .008, 0], [e7TL - .02, .004, e7TW - .02], [0, 0, 0], .01); });
  const e7TMo = [['N', 0, -(e7TW / 2 + .001), e7TL + .014, .012], ['S', 0, e7TW / 2 + .001, e7TL + .014, .012], ['W', -(e7TL / 2 + .001), 0, .012, e7TW + .014], ['E', e7TL / 2 + .001, 0, .012, e7TW + .014]].map(([nm, x, z, sx, sz], k) => ({ m: e7P(e7Tb, 8811 + k, b => b.box(e7GM, [x, e7TH + .01, z], [sx, .012, sz], [0, 0, 0], .02)), t: 32.6 + .1 * k }));
  const e7Vs = [];
  for (const [x, z] of [[-.09, -.028], [-.052, -.028], [-.014, -.028]]) e7Vs.push({ k: 'dish', t: e7T.dish, m: e7P(e7Tb, 8820 + e7Vs.length, b => { b.add(G.cyl6, e7GB, [x, e7TH + .006, z], [.019, .005, .019], [0, 0, 0], .01); b.add(G.cyl6, e7GH, [x, e7TH + .009, z], [.013, .003, .013], [0, 0, 0], .01); }), x, z });
  for (const [x, z] of [[-.09, .03], [-.058, .03], [-.026, .03]]) e7Vs.push({ k: 'cup', t: e7T.cup + .12 * e7Vs.length % .36, m: e7P(e7Tb, 8830 + e7Vs.length, b => { b.add(G.cylT, e7GD, [x, e7TH + .006, z], [.011, .021, .011], [0, 0, 0], .01); b.add(G.cyl6, e7GH, [x, e7TH + .026, z], [.009, .002, .009], [0, 0, 0], .01); }), x, z });
  for (const [x, z] of [[.05, -.024], [.092, -.024]]) e7Vs.push({ k: 'pitch', t: e7T.pitcher + .22 * (e7Vs.length - 6), m: e7P(e7Tb, 8840 + e7Vs.length, b => { b.add(G.ico0, e7GD, [x, e7TH + .024, z], [.016, .02, .016], [0, 0, 0], .01); b.add(G.cylT, e7GM, [x, e7TH + .036, z], [.01, .02, .01], [0, 0, 0], .01); b.box(e7GM, [x + .018, e7TH + .03, z], [.005, .024, .006], [0, 0, 0], .01); b.box(e7GH, [x - .011, e7TH + .05, z], [.008, .004, .008], [0, 0, 0], .01); }), x, z });
  for (const [x, z] of [[.04, .03], [.074, .03], [.108, .03]]) e7Vs.push({ k: 'bowl', t: e7T.bowl + .14 * (e7Vs.length - 8), m: e7P(e7Tb, 8850 + e7Vs.length, b => { b.add(G.ico1, e7GD, [x, e7TH + .013, z], [.017, .011, .017], [0, 0, 0], .01); b.add(G.ico0, '#c8801c', [x, e7TH + .018, z], [.012, .004, .012], [0, 0, 0], .01); }), x, z });
  const e7TbGl = e7Glow(e7TBp[0], e7TBY + e7TH + .05, e7TBp[1], .5, '#ffe0a0');
  // ---------------- the lampstand (37:17-24): one piece of beaten gold: base, stem, six branches (three on each side), almond blossoms, seven lamps
  const e7LPp = e7ST.LPS, e7LPY = e7Y('LPS'), e7LHt = .25;
  const e7Lp = e7G(g, e7LPp[0], e7LPY, e7LPp[1]);
  const e7LBase = e7P(e7Lp, 8860, b => { b.add(G.cyl6, e7GD, [0, 0, 0], [.04, .012, .04], [0, 0, 0], .01); b.add(G.cylT, e7GH, [0, .012, 0], [.032, .022, .032], [0, 0, 0], .01); b.add(G.ico0, e7GB, [0, .04, 0], [.02, .014, .02], [0, 0, 0], .01); });
  const e7LStem = e7P(e7Lp, 8861, b => { b.add(G.cyl6, e7GD, [0, .04, 0], [.0085, e7LHt - .04, .0085], [0, 0, 0], .01); for (const y of [.09, .15, .21]) b.add(G.ico0, e7GH, [0, y, 0], [.014, .008, .014], [0, 0, 0], .01); b.add(G.cylT, e7GB, [0, e7LHt - .005, 0], [.016, .012, .016], [0, 0, 0], .01); });
  const e7LRad = [.035, .07, .105], e7LA = [];
  for (const s of [-1, 1]) e7LRad.forEach((r, q) => { const k = e7LA.length, y0 = e7LHt - r - .004;
    const gr = e7G(e7Lp, 0, y0, 0); gr.visible = false;
    const seg = e7P(gr, 8870 + k, b => { const N = 7; for (let i = 0; i < N; i++) { const a0 = -Math.PI / 2 + (i / N) * Math.PI / 2, a1 = -Math.PI / 2 + ((i + 1) / N) * Math.PI / 2, p0 = [s * r * Math.cos(a0), r + r * Math.sin(a0)], p1 = [s * r * Math.cos(a1), r + r * Math.sin(a1)], mx = (p0[0] + p1[0]) / 2, my = (p0[1] + p1[1]) / 2, L = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) * 1.12, ang = Math.atan2(p1[1] - p0[1], p1[0] - p0[0]); b.box(i % 2 ? e7GH : e7GD, [mx, my, 0], [L, .008, .008], [0, 0, ang], .01); }
      b.add(G.cylT, e7GB, [s * r, r - .004, 0], [.011, .012, .011], [0, 0, 0], .01); }); seg.visible = true;
    const blo = [0, 1].map(j => { const ang = -Math.PI / 2 + (j ? .72 : .26) * Math.PI / 2, bx = s * r * Math.cos(ang), by = y0 + r + r * Math.sin(ang); return { m: e7P(e7Lp, 8890 + k * 2 + j, b => { b.add(G.ico0, '#f6dcdc', [0, 0, 0], [.012, .01, .012], [k, j, 0], .02); b.add(G.ico0, '#e8b4b8', [0, .002, 0], [.006, .006, .006], [0, 0, 0], .01); }), x: bx, y: by, t: 43.19 + .17 * k + .09 * j }; });
    e7LA.push({ gr, s, r, y0, t: 41.82 + .17 * k, blo }); });
  const e7LFl = [{ x: 0, t: 44.68 }].concat(...e7LRad.map((r, q) => [-1, 1].map(s => ({ x: s * r, t: 44.68 + .15 * (q + 1) + (s > 0 ? .03 : 0) })))).map((o, k) => ({ ...o, fl: e7Glow(e7LPp[0] + o.x, e7LPY + e7LHt + .03, e7LPp[1], .08, '#ffd890'), gl: e7Glow(e7LPp[0] + o.x, e7LPY + e7LHt + .035, e7LPp[1], .1, '#ffb860') }));
  const e7LGl = e7Glow(e7LPp[0], e7LPY + e7LHt * .7, e7LPp[1], .5, '#ffe08a');
  // ---------------- the altar of incense (37:25-28): a square body of acacia, gold over it, horns at its corners, rings and poles
  const e7ALp = e7ST.ALT, e7ALY = e7Y('ALT'), e7AB = .09, e7AHt = .18;
  const e7Al = e7G(g, e7ALp[0], e7ALY, e7ALp[1]);
  const e7AWd = e7P(e7Al, 8900, b => { b.box(e7WOOD[2], [0, e7AHt / 2, 0], [e7AB, e7AHt, e7AB], [0, 0, 0], .03); });
  const e7AGd = e7P(e7Al, 8901, b => { b.box(e7GD, [0, e7AHt / 2, 0], [e7AB + .012, e7AHt, e7AB + .012], [0, 0, 0], .03); b.box(e7GH, [0, e7AHt * .75, .0005], [e7AB + .014, e7AHt * .2, e7AB + .014], [0, 0, 0], .01); b.box(e7GM, [0, e7AHt + .005, 0], [e7AB + .022, .012, e7AB + .022], [0, 0, 0], .02); b.box(e7GB, [0, e7AHt + .014, 0], [e7AB - .004, .006, e7AB - .004], [0, 0, 0], .01); });
  const e7AHn = [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz], k) => ({ m: e7P(e7Al, 8902 + k, b => b.add(G.cone5, e7GB, [sx * (e7AB / 2 + .002), e7AHt + .01, sz * (e7AB / 2 + .002)], [.014, .045, .014], [0, 0, 0], .02)), t: e7T.horn + .38 * k }));
  const e7ARg = [-1, 1].map((sx, k) => ({ m: e7P(e7Al, 8910 + k, b => e7Ring(b, e7GD, .018, .007)), sx, t: e7T.arings + .12 * k }));
  const e7APl = [-1, 1].map((sx, k) => ({ m: e7P(e7Al, 8920 + k, b => b.box(e7GD, [0, 0, 0], [.012, .015, .3], [0, 0, 0], .02)), sx, t: e7T.apole + .3 * k }));
  const e7AlGl = e7Glow(e7ALp[0], e7ALY + e7AHt * .6, e7ALp[1], .42, '#ffe08a');
  // ---------------- the perfumer's place (37:29): a stool, a stone mortar with the spices, the oil jar, and the censer with its smoke
  const e7PFp = e7ST.PRF, e7PFY = e7Y('PRF');
  const e7Pf = e7G(g, e7PFp[0], e7PFY, e7PFp[1]);
  const e7PfS = e7P(e7Pf, 8930, b => { b.add(G.cyl6, '#7a5a38', [-.12, 0, .02], [.045, .06, .045], [0, .2, 0], .03); b.box('#6a4a2a', [0, .028, .03], [.3, .012, .12], [0, 0, 0], .03); for (const sx of [-1, 1]) b.box('#5a3e22', [sx * .12, .014, .03], [.02, .028, .1], [0, 0, 0], .03); });
  const e7PfM = e7P(e7Pf, 8931, b => { b.add(G.cylT, e7STONE, [.0, .034, .03], [.04, .035, .04], [0, 0, 0], .03); b.add(G.cyl6, '#4a4540', [0, .068, .03], [.03, .003, .03], [0, 0, 0], .01); b.box('#9a8e7c', [.055, .09, .03], [.012, .08, .012], [0, 0, .5], .02); });
  const e7PfJ = e7P(e7Pf, 8932, b => { b.add(G.cylT, '#a8683c', [0, 0, 0], [.026, .045, .026], [0, 0, 0], .03); b.add(G.cyl6, '#8a5030', [0, .045, 0], [.011, .015, .011], [0, 0, 0], .02); });
  const e7PfO = e7P(e7Pf, 8933, b => { b.box('#c9a838', [0, -.5, 0], [.006, 1, .006], [0, 0, 0], 0); }, false);
  const e7PfSp = [0, 1, 2, 3].map(k => e7P(e7Pf, 8934 + k, b => { b.add(G.ico0, ['#c0402e', '#e0a838', '#8a6a3a', '#a89a5a'][k], [-.075 + .02 * k, .037 + .002 * (k % 2), .07 - .012 * (k % 3)], [.011, .006, .011], [k, k, 0], .03); }));
  const e7PfC = e7P(e7Pf, 8940, b => { b.add(G.cyl6, '#8a6a3a', [-.06, .03, .02], [.012, .05, .012], [0, 0, 0], .02); b.add(G.cylT, e7GD, [-.06, .076, .02], [.03, .026, .03], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a1c', [-.06, .099, .02], [.02, .003, .02], [0, 0, 0], .01); });
  const e7PfEm = e7Glow(e7PFp[0] - .06, e7PFY + .105, e7PFp[1] + .02, .16, '#ff8a3a');
  const e7Sm = Array.from({ length: 7 }, (_, k) => e7Glow(e7PFp[0] - .06, e7PFY + .11, e7PFp[1] + .02, .1, k % 2 ? '#d8d0c4' : '#c8bfb0'));
  // ---------------- the finale: the finished ark in a pool of light on its bench
  const e7Pool = new THREE.Mesh(new THREE.CircleGeometry(.5, 32), new THREE.MeshBasicMaterial({ color: 0xffe2a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); e7Pool.rotation.x = -Math.PI / 2; e7Pool.position.set(e7BNp[0], e7BNY + .075, e7BNp[1]); e7Pool.renderOrder = 6; e7Pool.visible = false; g.add(e7Pool);
  const e7PoolGl = e7Glow(e7BNp[0], e7BNY + e7BH + e7AH + .12, e7BNp[1], 1.0, '#ffe2a0');
  // ---------------- the strike of the mallet: one blow every .55 s
  const e7Hit = t => (t / .55) % 1;
  const e7Strike = t => { const p = e7Hit(t); return smooth(0, .6, p) * (1 - smooth(.62, .7, p)); };       // 0 low, 1 raised
  const e7Flash = t => { const p = e7Hit(t); return ON(p, .66, .7, .74, .9); };
  const e7HAMMER = [[0, 13.15], [16.85, 30.0]];                                                     // the worker at the anvil beats the gold while he is at the anvil
  const e7Hamm = t => e7HAMMER.some(([a, b]) => t >= a && t < b);
  // ---------------- the stage hook of the world (a pure function of t)
  const exo87 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets)
    const fl = e7Fl(t);
    // ---- the anvil, the sheet, the flash of every blow (the hook at 0-1.4 and the beating of gold for the cherubim)
    { const hm = e7Hamm(t), fa = hm ? e7Flash(t) : 0; e7Set(e7AnvGl, .8 * fa); e7Set(e7AnvGl2, .9 * fa); e7Sheet.scale.set(1 + .004 * Math.sin(t * 3) + .06 * smooth(0, 13, t), 1, 1 + .06 * smooth(0, 13, t)); }
    // ---- the forge: the coals breathe; the crucible waits on the coals (to 9.2), goes to the mould (9.2-9.5), pours (9.5-10.3) and returns (10.3-10.7)
    { const base = [e7FGp[0], e7FGY + .17, e7FGp[1]], mp = [e7MLp[0], e7MLY + .15, e7MLp[1]], u = smooth(9.2, 9.55, t) * (1 - smooth(10.3, 10.7, t)), tilt = ON(t, 9.5, 9.75, 10.15, 10.4);
      e7Cru.position.set(lerp(base[0], mp[0], u), lerp(base[1], mp[1], u) + .03 * Math.sin(Math.PI * u), lerp(base[2], mp[2], u)); e7Cru.rotation.set(0, 0, -.9 * tilt);
      e7Set(e7FgGl, .55 * fl * (1 - .35 * tilt)); e7Set(e7FgGl2, .6 * fl);
      const pr = ON(t, 9.55, 9.7, 10.2, 10.4); e7Pour.visible = pr > .01; if (pr > .01) { const top = [e7Cru.position.x + .02, e7Cru.position.y + .02, e7Cru.position.z], bot = [e7MLp[0], e7MLY + .05, e7MLp[1]], h = Math.max(.02, top[1] - bot[1]); e7Pour.position.set(bot[0], bot[1] + h, bot[2]); e7Pour.scale.set(1, h, 1); }
      e7Set(e7MlGl, .5 * ON(t, 9.55, 9.7, 10.4, 10.9) * fl); }
    // ---- the ark: wood (1.41-2.9), outer gold (3.1-4.9), inner gold (5.08-6.9), the molding (6.94-8.8)
    e7Ark.visible = t >= e7T.ark;
    { const lift = .075 * ON(t, 14.36, 14.95, 15.2, 15.75) * 1; e7Ark.position.y = e7BNY + e7BH + lift;
      e7Fl0.visible = t >= e7T.wood; e7Fl0.scale.set(1, e7n(smooth(e7T.wood, e7T.wood + .3, t)), 1);
      e7Wl.forEach(o => { const u = smooth(o.t, o.t + .38, t); o.m.visible = u > .01; o.m.scale.set(1, e7n(u), 1); });
      e7Out.forEach(o => { const u = smooth(o.t, o.t + .5, t); o.m.visible = u > .01; o.m.scale.set(1, e7n(u), 1); e7Set(o.gl, .9 * ON(t, o.t, o.t + .3, o.t + .6, o.t + 1.3)); });
      { const u = smooth(5.08, 5.5, t); e7InF.visible = u > .01; e7InF.scale.set(e7n(u), 1, e7n(u)); }
      e7Inn.forEach(o => { const u = smooth(o.t, o.t + .45, t); o.m.visible = u > .01; o.m.scale.set(1, e7n(u), 1); });
      e7Set(e7InGl, .42 * ON(t, 5.08, 5.5, 6.5, 7.2) + .06 * ON(t, 5.4, 6.0, 6.8, 7.0));
      e7Mo.forEach(o => { const u = smooth(o.t, o.t + .38, t); o.m.visible = u > .01; const q = clamp((t - o.t) / .38); o.m.position.y = e7AH + .006 + .12 * (1 - q) * (1 - q); o.m.scale.setScalar(e7n(e7Pop(t, o.t + .3, .3))); e7Set(o.gl, .8 * ON(t, o.t + .3, o.t + .45, o.t + .7, o.t + 1.4)); });
      // the rings: cast in the mould, cooled, carried over to the ark (an arc)
      e7Rg.forEach((m, k) => { const d = m.userData, tgt = [e7RT[k][0], .045, e7RT[k][1]], vis = t >= d.t0; m.visible = vis;
        const born = smooth(d.t0, d.t0 + .3, t), fly = clamp((t - d.tl) / (d.ta - d.tl)), e = fly * fly * (3 - 2 * fly);
        m.position.set(lerp(d.s[0], tgt[0], e), lerp(d.s[1], tgt[1], e) + .26 * Math.sin(Math.PI * fly), lerp(d.s[2], tgt[2], e));
        m.rotation.set(0, 0, lerp(Math.PI / 2, 0, e)); m.scale.setScalar(e7n(born * (t < d.tl ? e7Pop(t, d.t0, .3) : 1)));
        const w = ark2world(m); const hot = ON(t, d.t0, d.t0 + .2, d.tl - .15, d.tl + .35); e7Set(e7RgGl[k], .9 * hot); if (hot > .01) e7RgGl[k].position.set(w[0], w[1] + .005, w[2]); });
      // the poles: slid through the rings (11.5-12.6), then covered in gold (13.03-13.85)
      e7Pl.forEach((o, k) => { const u = smooth(o.t, o.t + .6, t), gd = smooth(o.tg, o.tg + .5, t); o.w.visible = u > .01 && gd < .99; o.w.position.set(.35 * (1 - u), .045, o.z); o.gd.visible = gd > .01; o.gd.position.set(0, .045, o.z); o.gd.scale.set(e7n(gd), 1, 1); e7Set(o.gl, .8 * ON(t, o.tg, o.tg + .3, o.tg + .8, o.tg + 1.6) * (t < 20 ? 1 : 0)); o.gl.position.y = e7Ark.position.y + .045; });
      // the cover lowers (15.96-17.5), then touches the molding with a flash
      { const u = smooth(15.96, 16.3, t), q = clamp((t - 16.1) / 1.4), e = 1 - (1 - q) * (1 - q), y = lerp(e7CovY + .4, e7CovY, e) + .012 * Math.sin(Math.PI * clamp((t - 17.4) / .4)); e7Cov.visible = u > .01; e7Cov.position.y = y; e7Cov.scale.setScalar(e7n(u)); e7Set(e7CovGl, .9 * ON(t, 17.4, 17.6, 18.0, 18.9) + .35 * ON(t, 15.96, 16.3, 16.6, 17.2)); }
    }
    // ---- the cherubim (18.68-29.5): they grow out of the ends of the cover, the seam glows (21.49-22.74), they turn to face each other (23.48-24.9), the wings spread (25.35-26.8) and shield (26.84-28.0), the heads bow (28.2-29.5)
    e7Ch.forEach((c, k) => { const u = smooth(c.t0, c.t0 + 1.7, t), turn = smooth(23.48, 24.9, t), sp = smooth(25.35, 26.8, t), sh = smooth(26.84, 28.0, t), nod = smooth(28.2, 29.3, t);
      c.grp.visible = u > .01; c.grp.scale.set(e7n(u), e7n(u), e7n(u)); c.grp.rotation.y = -c.sg * Math.PI / 2 * turn;
      const th = lerp(-1.25, .85, sp) - .18 * sh + .03 * Math.sin(t * 2.2 + k) * sp, ph = .95 * sh;
      for (const w of [c.wR, c.wL]) { w.wz.rotation.z = w.s * th; w.pv.rotation.y = -w.s * ph; }
      c.head.rotation.x = .5 * nod + .03 * Math.sin(t * 1.6 + k); c.grp.position.y = e7CovY + .006 + .04 * (1 - u) * (1 - u) - .0; });
    e7ChGl.forEach((gl, k) => { const sn = ON(t, 21.49, 21.8, 22.5, 22.95), pulse = .8 + .2 * Math.sin(t * 7 + k * 2); e7Set(gl, .85 * sn * pulse); const w = ark2world(e7Ch[k].grp); gl.position.set(w[0], w[1] + .01, w[2]); });
    // ---- the table: board (30.26-31.2), legs (31.0-31.97), gold over the board (32.13-32.7), legs and molding (32.4-33.04), the vessels (33.79-36.2)
    { const tb = smooth(e7T.table, e7T.table + .8, t); e7TT.visible = tb > .01; e7TT.scale.set(e7n(tb), 1, e7n(tb)); e7TT.position.y = .06 * (1 - tb);
      e7TLg.forEach(o => { const u = smooth(o.t, o.t + .4, t), gd = smooth(o.tg, o.tg + .35, t); o.m.visible = u > .01 && gd < .99; o.m.scale.set(1, e7n(u), 1); o.gd.visible = gd > .01; o.gd.scale.set(1, e7n(gd), 1); });
      { const u = smooth(32.13, 32.7, t); e7TPl.visible = u > .01; e7TPl.scale.set(e7n(u), 1, e7n(u)); }
      e7TMo.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.m.visible = u > .01; o.m.scale.setScalar(e7n(u * e7Pop(t, o.t + .2, .25))); });
      e7Vs.forEach(o => { const u = smooth(o.t, o.t + .25, t); o.m.visible = u > .01; o.m.scale.setScalar(e7n(u * e7Pop(t, o.t, .3))); });
      e7Set(e7TbGl, .55 * ON(t, 32.13, 32.7, 33.2, 33.8) + .3 * ON(t, 36.0, 36.5, 37.9, 38.5) + .25 * ON(t, 33.79, 34.0, 36.5, 37.2)); }
    // ---- the lampstand: base and stem (38.36-40.2), the flash of the gold (40.22-41.2), six branches (41.82-42.9), almond blossoms (43.19-44.5), seven lamps lit (44.68-45.59)
    { const bs = smooth(e7T.lamp, e7T.lamp + .5, t), st = smooth(e7T.stem, e7T.stem + 1.7, t); e7LBase.visible = bs > .01; e7LBase.scale.set(e7n(bs), e7n(bs), e7n(bs)); e7LStem.visible = st > .01; e7LStem.scale.set(1, e7n(st), 1);
      e7LA.forEach(o => { const u = smooth(o.t, o.t + .55, t); o.gr.visible = u > .01; o.gr.scale.setScalar(e7n(u)); o.blo.forEach(b => { const q = smooth(b.t, b.t + .3, t); b.m.visible = q > .01; b.m.position.set(b.x, b.y, 0); b.m.scale.setScalar(e7n(q * e7Pop(t, b.t, .3))); }); });
      e7Set(e7LGl, .55 * ON(t, e7T.lgold, e7T.lgold + .3, 41.1, 41.8) + .1 * ON(t, 44.68, 45.2, 62.0, 62.9));
      e7LFl.forEach((o, k) => { const u = smooth(o.t, o.t + .25, t), f2 = .88 + .1 * Math.sin(t * 13 + k * 1.9) + .05 * Math.sin(t * 23 + k); e7Set(o.fl, .85 * u * f2); e7Set(o.gl, .15 * u * f2); o.fl.scale.set(.05 + .035 * u * f2, .07 + .05 * u * f2, 1); }); }
    // ---- the altar of incense: the body of wood (46.3-48.1), the gold (48.81-49.9), the horns (50.93-52.4), the rings (52.65) and the poles (53.17-53.86)
    { const bd = smooth(e7T.altar, e7T.altar + 1.8, t), gd = smooth(e7T.agold, e7T.agold + 1.0, t); e7AWd.visible = bd > .01 && gd < .99; e7AWd.scale.set(1, e7n(bd), 1); e7AGd.visible = gd > .01; e7AGd.scale.set(1, e7n(gd), 1);
      e7AHn.forEach(o => { const u = smooth(o.t, o.t + .4, t); o.m.visible = u > .01; o.m.scale.setScalar(e7n(u * e7Pop(t, o.t + .15, .3))); });
      e7ARg.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.m.visible = u > .01; o.m.rotation.y = Math.PI / 2; o.m.position.set(o.sx * (e7AB / 2 + .016), e7AHt - .035, 0); o.m.scale.setScalar(e7n(u * e7Pop(t, o.t, .3))); });
      e7APl.forEach(o => { const u = smooth(o.t, o.t + .55, t); o.m.visible = u > .01; o.m.position.set(o.sx * (e7AB / 2 + .016), e7AHt - .035, .35 * (1 - u)); });
      e7Set(e7AlGl, .6 * ON(t, e7T.agold, e7T.agold + .5, 49.6, 50.3) + .4 * ON(t, e7T.horn, e7T.horn + .4, 52.2, 52.8) + .5 * ON(t, e7T.apole, e7T.apole + .3, 53.7, 54.4) + .2 * smooth(55, 57, t)); }
    // ---- the perfumer's place (54.4-62.9)
    { const u = smooth(54.4, 54.9, t); [e7PfS, e7PfM, e7PfJ, e7PfC].forEach(m => { m.visible = u > .01; m.scale.setScalar(e7n(u)); }); { const pr = ON(t, 55.75, 56.05, 56.75, 57.1), tl = .95 * pr; e7PfJ.position.set(.07, .034, .03); e7PfJ.rotation.z = tl; }
      e7PfSp.forEach((m, k) => { const q = smooth(56.4 + .18 * k, 56.7 + .18 * k, t); m.visible = q > .01; m.scale.setScalar(e7n(q)); });
      const oil = ON(t, 55.95, 56.1, 56.75, 56.95), tl = .95 * ON(t, 55.75, 56.05, 56.75, 57.1), mx = .07 - .06 * Math.sin(tl), my = .034 + .06 * Math.cos(tl), hh = Math.max(.004, my - .069); e7PfO.visible = oil > .01; e7PfO.position.set(mx - .004, my, .03); e7PfO.scale.set(1, e7n(oil * hh), 1);
      const em = smooth(57.46, 58.0, t); e7Set(e7PfEm, .75 * em * (.85 + .15 * Math.sin(t * 9)));
      e7Sm.forEach((s, k) => { const ph = ((t - 58.0 - k * .42) / 3.0), q = ph - Math.floor(ph), act = t > 58.0 + k * .42 ? 1 : 0; const rise = q, a = act * em * Math.sin(Math.PI * Math.min(1, q * 1.15)) * .45; s.position.set(e7PFp[0] - .06 + .05 * Math.sin(q * 5 + k * 1.7) * rise + .02 * rise, e7PFY + .11 + .45 * rise, e7PFp[1] + .02 + .03 * Math.sin(q * 3 + k)); s.scale.set(.09 + .22 * rise, .09 + .22 * rise, 1); e7Set(s, a); }); }
    // ---- the finale (60-62.9): the finished ark in a pool of light (cinematic interpretation: a light, no figure, no face)
    { const fin = t >= 60.0; [e7Tb, e7Lp, e7Al, e7Pf].forEach(gr => { gr.visible = !fin; }); if (fin) { e7LFl.forEach(o => { o.fl.visible = false; o.gl.visible = false; }); [e7LGl, e7AlGl, e7TbGl, e7PfEm].concat(e7Sm).forEach(sp => { sp.visible = false; }); } }
    { const a = smooth(60.0, 61.2, t); e7Pool.visible = a > .01; e7Pool.material.opacity = .42 * a * (.94 + .06 * Math.sin(t * 2.2)); e7Pool.scale.setScalar(1 + .06 * a); e7Set(e7PoolGl, .5 * a); }
  };
