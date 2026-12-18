  // ---------------- Leviticus 11 (NRSV-CE 11:1-47): the LORD tells Moses and Aaron which living creatures may be eaten: land animals with a divided hoof that chew the cud (11:1-3), the camel, the hare and the pig are unclean (11:4-7), water creatures with fins and scales may be eaten (11:9-12),
  // some birds are unclean (the vulture, the kite, the crow, the owl: 11:13-19), winged insects with jointed legs for hopping (locusts, crickets) may be eaten (11:20-22), touching the carcass of an unclean animal makes a person unclean until evening (11:24-28), and the call: I am the LORD your God; make yourselves holy, for I am holy; I brought you up from Egypt (11:44-45).
  // Cinematic interpretation (Scripture gives none of the pictures): the family at a table, the places of the animals, the walking and the gestures are a picture, not a Bible quotation; no animal is hurt, no blood and no wound is shown.
  const FTB = [4.7, 11.5], FTBY = hC(FTB[0], FTB[1]), TY = .26;                       // the family's table in the yard south of the dwelling (waist-high; the family stands around it)
  const PENP = [1.5, 11.9];                                                            // the flock grazes west of the family
  const PIGP = [3.25, 12.45];                                                          // the pig (a trough in front of it)
  const BARP = [2.0, 10.5];                                                            // a patch of barley (locusts and crickets)
  const CAMLP = [6.3, 11.25], HAREP = [5.5, 12.0];                                     // the camel under a palm and the hare in the grass
  const DTP = [0.25, 11.45];                                                           // the dead branch where the birds sit
  const CARP = [0.75, 10.8];                                                           // where the animal lies (the carcass)
  const lvFh = (dx, dz) => Math.atan2(-dz, dx);                                        // rotation.y that turns a +x-facing creature along (dx, dz)
  const lvTable = new THREE.Group(); lvTable.position.set(FTB[0], FTBY, FTB[1]); g.add(lvTable);
  { const b = new GB(rng(11101));
    for (const [dx, dz] of [[-.38, -.15], [.38, -.15], [-.38, .15], [.38, .15]]) b.box('#5a3a22', [dx, TY / 2, dz], [.035, TY, .035], [0, 0, 0], .003);
    b.box('#7a5a38', [0, TY + .015, 0], [.92, .03, .42], [0, 0, 0], .004);
    b.box('#b8683a', [0, TY + .033, 0], [.74, .006, .32], [0, 0, 0], .002);
    b.box('#e8dcc0', [0, TY + .036, .02], [.07, .004, .32], [0, 0, 0], .002);
    // the flatbreads on a plate, a loaf, the bowl of olives, the grilled fish on a platter, a jug, two cups, a plate of roasted locusts
    b.add(G.cyl6, '#8a6a3a', [-.29, TY + .038, .07], [.1, .012, .1], [0, 0, 0], .003);
    for (let q = 0; q < 3; q++) b.add(G.cyl6, '#e6d2a0', [-.29, TY + .05 + q * .014, .07], [.085, .01, .085], [0, q, 0], .003);
    b.add(G.cyl6, '#e0cc9c', [-.18, TY + .05, -.07], [.06, .008, .06], [0, 1, 0], .003);
    b.add(G.cylT, '#8a5a34', [.3, TY + .038, .07], [.08, .034, .08], [0, 0, 0], .003);
    for (let q = 0; q < 7; q++) b.add(G.ico0, ['#5f6f3a', '#4a5a2c', '#6a7a40'][q % 3], [.3 + Math.cos(q * 1.1) * .03, TY + .07 + (q % 2) * .008, .07 + Math.sin(q * 1.1) * .026], [.017, .012, .014], [0, q, 0], .002);
    b.add(G.cyl6, '#a8683c', [.1, TY + .038, -.07], [.15, .012, .085], [0, 0, 0], .003);
    b.add(G.ico1, '#a06a3a', [.1, TY + .062, -.07], [.11, .024, .04], [0, 0, 0], .004);
    b.add(G.tet, '#8a5a30', [-.015, TY + .062, -.07], [.03, .034, .016], [0, 0, 1.2], .002);
    for (let q = 0; q < 4; q++) b.box('#5a3a22', [.05 + q * .03, TY + .08, -.07], [.006, .005, .05], [0, 0, 0], .001);
    b.add(G.cylT, '#a8683c', [-.1, TY + .038, -.14], [.034, .075, .034], [0, 0, 0], .004);
    for (const dx of [.0, .1]) b.add(G.cylT, '#b87a4a', [dx, TY + .038, .14], [.028, .038, .028], [0, 0, 0], .003);
    b.add(G.cyl6, '#8a6a3a', [.37, TY + .038, -.1], [.05, .01, .05], [0, 0, 0], .003);
    for (let q = 0; q < 5; q++) b.add(G.ico0, '#b8883a', [.37 + Math.cos(q * 1.3) * .02, TY + .05, -.1 + Math.sin(q * 1.3) * .02], [.016, .006, .007], [0, q * 1.3, 0], .002);
    // the mats around the table
    for (const [dx, dz, w, d, c] of [[-.72, 0, .46, .62, '#7a4a38'], [.72, 0, .46, .62, '#5a6a4a'], [0, -.52, .7, .4, '#8a6a48']]) b.box(c, [dx, .006, dz], [w, .012, d], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; lvTable.add(m); }
  // the clay lamp on the table, its small flame and the glow (lit at dusk)
  const FLP = [FTB[0] + .05, FTBY + TY + .078, FTB[1] + .14];
  { const b = new GB(rng(11102)); b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(FLP[0] - .0, FLP[1] - .035, FLP[2]); g.add(m); }
  const lvFlame = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); lvFlame.position.set(FLP[0] + .03, FLP[1] - .01, FLP[2]); lvFlame.visible = false; g.add(lvFlame);
  const lvLg1 = spriteGlow(FLP[0] + .03, FLP[1], FLP[2], .55, 0xffb060, 0), lvLg2 = spriteGlow(FLP[0] + .03, FLP[1], FLP[2], .15, 0xfff0c0, 0); lvLg1.visible = lvLg2.visible = false; g.add(lvLg1, lvLg2);
  // a palm by the camel and a palm by the table
  palm(7.05, 10.35, .85, 11111); palm(6.05, 12.15, .7, 11112);
  // the dead branch (perches for the birds, rocks beside it)
  const lvPerch = new THREE.Group(); lvPerch.position.set(DTP[0], hC(DTP[0], DTP[1]) - .01, DTP[1]); g.add(lvPerch);
  { const b = new GB(rng(11103));
    b.box('#5e4a38', [0, .17, 0], [.06, .34, .06], [0, 0, .06], .006); b.box('#54422f', [0, .44, 0], [.045, .22, .045], [0, 0, -.1], .006);
    b.box('#54422f', [-.12, .36, .04], [.3, .026, .026], [0, .1, .32], .004); b.box('#54422f', [.13, .3, -.04], [.26, .026, .026], [0, -.2, -.34], .004); b.box('#54422f', [.03, .54, .03], [.2, .022, .022], [0, .6, .5], .004);
    b.add(G.ico0, '#8f8b82', [.42, .045, .05], [.12, .08, .1], [0, 1, 0], .01); b.add(G.ico0, '#a39f95', [-.4, .04, -.1], [.1, .07, .09], [0, 2, 0], .01);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; lvPerch.add(m); }
  // the barley patch
  { const b = new GB(rng(11104)), rr = rng(11105);
    for (let k = 0; k < 46; k++) { const x = BARP[0] + (rr() - .5) * 1.3, z = BARP[1] + (rr() - .5) * .9, y = hC(x, z), h = .16 + rr() * .07, lx = (rr() - .5) * .22, lz = (rr() - .5) * .22;
      b.box(['#c4b060', '#b8a458', '#d0bc68'][k % 3], [x, y + h / 2, z], [.012, h, .012], [lz, rr() * 3, -lx], .002);
      b.add(G.ico0, ['#e0cc7a', '#d8c070'][k % 2], [x + lx * h * .5, y + h + .015, z + lz * h * .5], [.014, .045, .014], [lz, 0, -lx], .003); }
    b.box('#c4b060', [BARP[0] + .1, hC(BARP[0] + .1, BARP[1] - .05) + .135, BARP[1] - .05], [.016, .27, .016], [0, 0, .04], .002); b.add(G.ico0, '#e0cc7a', [BARP[0] + .1, hC(BARP[0] + .1, BARP[1] - .05) + .29, BARP[1] - .05], [.018, .055, .018], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; g.add(m); }
  // a trough for the pig
  { const b = new GB(rng(11106)); b.box('#6a4a2a', [0, .03, 0], [.3, .05, .12], [0, 0, 0], .004); b.box('#a88a4a', [0, .058, 0], [.26, .01, .08], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(PIGP[0] + .5, hC(PIGP[0] + .5, PIGP[1]), PIGP[1] + .0); g.add(m); }
  // ---- the creatures: every builder faces +x with its feet on y = 0
  const lvMk = (sd, f) => { const grp = new THREE.Group(); grp.add(qmk(sd, f)); grp.visible = false; g.add(grp); return grp; };
  // the carcass of an unclean animal (11:24-28): a goat lying on its side, legs stretched out; no wound and no blood (cinematic interpretation)
  const lvCarc = lvMk(11900, b => {
    b.add(G.ico1, '#8c7a64', [0, .1, 0], [.3, .105, .165], [0, 0, 0], .012); b.add(G.ico1, '#b09c82', [0, .075, .07], [.27, .07, .1], [0, 0, 0], .008); b.add(G.ico0, '#6a5a48', [.0, .165, -.03], [.24, .045, .09], [0, 0, 0], .006);
    b.add(G.ico1, '#8c7a64', [.33, .1, .02], [.1, .08, .07], [0, 0, -.25], .006); b.add(G.ico0, '#6a5a48', [.4, .08, .03], [.05, .04, .04], [0, 0, 0], .004); b.add(G.tet, '#6a5a48', [.3, .165, -.03], [.04, .05, .02], [0, .3, 0], .003); b.add(G.ico0, '#16100c', [.36, .115, .075], [.008, .003, .008], [0, 0, 0], .001);
    for (const [x, rz] of [[-.17, .1], [-.11, -.05], [.15, .1], [.2, -.1]]) { b.box('#7a6a56', [x, .075, .21], [.035, .035, .19], [rz, 0, 0], .003); b.box('#2e2018', [x + rz * .1, .073, .32], [.04, .04, .035], [rz, 0, 0], .002); }
    b.box('#6a5a48', [-.3, .12, -.02], [.1, .03, .03], [0, .3, .3], .002); });
  // the divided hoof (ox, sheep, goat, pig) and the broad pad of the camel, put on the legs of a makeQuad animal
  const lvFoot = (s, kind) => s.legs.forEach(l => { l.geometry.computeBoundingBox(); const bb = l.geometry.boundingBox, L = -bb.min.y, W = bb.max.x - bb.min.x;
    if (kind === 'pad') { const m = new THREE.Mesh(G.ico0, lamC('#b98a5a')); m.position.set(.006, -L + .012, 0); m.scale.set(W * .85, .022, W * .8); l.add(m); }
    else for (const sz of [-1, 1]) { const m = new THREE.Mesh(G.box, lamC('#2e2018')); m.position.set(.004, -L + .014, sz * W * .28); m.scale.set(W * 1.08, .03, W * .4); m.castShadow = true; l.add(m); } });
  const mkPig = sd => { const s = makeQuad({ rn: rng(sd), len: .5, h: .25, w: .24, legL: .13, legW: .05, col: '#d9a58c', col2: '#c48e74', neck: [.05, .9, .15], head: [.2, .15, .14], ears: false, legCol: '#b8806a' });
    const b = new GB(rng(sd + 1)); b.add(G.cyl6, '#e8b0a8', [.435, .355, 0], [.055, .03, .055], [0, 0, Math.PI / 2], .004);
    for (const z of [-1, 1]) b.box('#c48e74', [.3, .47, .065 * z], [.05, .07, .03], [.3 * z, 0, .5], .004);
    b.add(G.ico0, '#c48e74', [-.27, .27, 0], [.03, .03, .03], [0, 0, 0], .004);
    s.body.add(new THREE.Mesh(b.build(), lam)); return s; };
  const lvHare = lvMk(11110, b => {
    b.add(G.ico1, '#b99a74', [0, .09, 0], [.12, .075, .06], [0, 0, .15], .01); b.add(G.ico0, '#a98a64', [-.07, .085, 0], [.075, .08, .065], [0, 0, 0], .01); b.add(G.ico0, '#b99a74', [.12, .15, 0], [.05, .045, .04], [0, 0, -.3], .01);
    for (const z of [-1, 1]) { b.box('#a98a64', [.11, .245, .022 * z], [.018, .13, .012], [.12 * z, 0, -.2], .003); b.box('#e8b8a8', [.114, .245, .022 * z], [.008, .1, .006], [.12 * z, 0, -.2], .002);
      b.box('#a98a64', [-.045, .016, .038 * z], [.13, .018, .02], [0, 0, 0], .003); b.box('#a98a64', [.075, .035, .025 * z], [.015, .07, .015], [0, 0, .1], .003); b.add(G.ico0, '#16100c', [.148, .162, .024 * z], [.007, .007, .007], [0, 0, 0], .001); }
    b.add(G.ico0, '#f0e8d8', [-.135, .1, 0], [.025, .025, .025], [0, 0, 0], .003); b.add(G.ico0, '#e8b8a8', [.165, .15, 0], [.008, .008, .008], [0, 0, 0], .001); });
  const lvFishS = sd => lvMk(sd, b => {                                                  // a fish with scales and fins
    b.add(G.oct, '#b8c8d0', [0, 0, 0], [.21, .085, .055], [0, 0, 0], .01); b.add(G.oct, '#d8e2e4', [-.02, -.03, 0], [.17, .04, .052], [0, 0, 0], .008);
    for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) for (const z of [-1, 1]) b.add(G.ico0, c % 2 ? '#e4ecee' : '#9fb4be', [-.12 + .05 * c, .03 - .03 * r, .048 * z], [.02, .017, .008], [0, 0, 0], .003);
    b.add(G.oct, '#d8782a', [-.25, 0, 0], [.08, .1, .014], [0, 0, .5], .006); b.add(G.tet, '#d8782a', [-.02, .095, 0], [.07, .06, .012], [0, 0, 0], .004);
    for (const z of [-1, 1]) { b.box('#d8782a', [.07, -.045, .06 * z], [.06, .012, .035], [0, 0, -.5], .003); b.add(G.ico0, '#16100c', [.17, .02, .04 * z], [.01, .01, .01], [0, 0, 0], .001); } });
  const lvFishN = sd => lvMk(sd, b => {                                                  // a fish without scales or fins (smooth skin, whiskers): a catfish
    b.add(G.oct, '#4a463e', [0, 0, 0], [.27, .055, .06], [0, 0, 0], .008); b.add(G.oct, '#7a7468', [-.02, -.025, 0], [.2, .03, .056], [0, 0, 0], .006); b.box('#4a463e', [.22, -.005, 0], [.1, .035, .11], [0, 0, 0], .004);
    for (const z of [-1, 1]) { b.box('#3a362e', [.29, -.01, .07 * z], [.1, .006, .006], [0, .5 * z, 0], .001); b.box('#3a362e', [.27, -.03, .05 * z], [.07, .006, .006], [0, .4 * z, 0], .001); b.add(G.ico0, '#16100c', [.2, .02, .045 * z], [.008, .008, .008], [0, 0, 0], .001); }
    b.add(G.oct, '#4a463e', [-.29, 0, 0], [.07, .05, .012], [0, 0, .2], .004); });
  const lvVul = lvMk(11120, b => {                                                       // a vulture: dark, hunched, bare head, hooked beak, a ruff
    b.add(G.ico1, '#3a2c22', [0, .17, 0], [.1, .14, .09], [0, 0, .1], .01); b.add(G.ico0, '#e8e0d0', [.045, .275, 0], [.062, .04, .075], [0, 0, 0], .004); b.add(G.ico0, '#8a6a58', [.065, .32, 0], [.03, .05, .03], [0, 0, 0], .004); b.add(G.ico0, '#d8a090', [.095, .345, 0], [.042, .036, .036], [0, 0, 0], .004);
    b.add(G.cone5, '#c8b080', [.14, .33, 0], [.02, .06, .02], [0, 0, -Math.PI / 2 - .5], .002); b.add(G.ico0, '#16100c', [.115, .355, .028], [.008, .008, .008], [0, 0, 0], .001); b.add(G.ico0, '#16100c', [.115, .355, -.028], [.008, .008, .008], [0, 0, 0], .001);
    for (const z of [-1, 1]) { b.box('#2a2018', [-.02, .17, .085 * z], [.17, .23, .02], [0, 0, .15], .004); b.box('#c8b8a0', [.0, .045, .035 * z], [.016, .09, .016], [0, 0, 0], .002); } b.box('#2a2018', [-.13, .075, 0], [.12, .02, .07], [0, 0, -.5], .004); });
  const lvKite = lvMk(11121, b => {                                                      // a kite: reddish-brown, pale head, forked tail
    b.add(G.ico1, '#8a4a2a', [0, .12, 0], [.12, .07, .06], [0, 0, .2], .01); b.add(G.ico0, '#d8c8a8', [.12, .17, 0], [.04, .04, .035], [0, 0, 0], .004); b.add(G.cone5, '#e0b040', [.165, .165, 0], [.016, .045, .016], [0, 0, -Math.PI / 2 - .3], .002);
    b.add(G.ico0, '#16100c', [.14, .185, .026], [.008, .008, .008], [0, 0, 0], .001); b.add(G.ico0, '#16100c', [.14, .185, -.026], [.008, .008, .008], [0, 0, 0], .001);
    for (const z of [-1, 1]) { b.box('#6a3a22', [-.02, .125, .06 * z], [.2, .035, .04], [0, 0, .2], .004); b.box('#8a4a2a', [-.2, .1, .03 * z], [.17, .012, .03], [0, .25 * z, -.25], .004); b.box('#c8b8a0', [.0, .04, .03 * z], [.014, .08, .014], [0, 0, 0], .002); } });
  const lvCrow = lvMk(11122, b => {                                                      // a crow: all black, a thick beak
    b.add(G.ico1, '#16161a', [0, .13, 0], [.1, .065, .055], [0, 0, .25], .008); b.add(G.ico0, '#16161a', [.1, .185, 0], [.045, .045, .04], [0, 0, 0], .004); b.add(G.cone5, '#2a2a2e', [.155, .18, 0], [.025, .07, .025], [0, 0, -Math.PI / 2 - .15], .002);
    b.add(G.ico0, '#e8e8e0', [.125, .2, .028], [.007, .007, .007], [0, 0, 0], .001); b.add(G.ico0, '#e8e8e0', [.125, .2, -.028], [.007, .007, .007], [0, 0, 0], .001); b.box('#2a2e3a', [-.01, .17, 0], [.14, .01, .06], [0, 0, .25], .002);
    for (const z of [-1, 1]) { b.box('#101014', [-.02, .13, .05 * z], [.16, .05, .02], [0, 0, .3], .003); b.box('#3a3a40', [.0, .04, .025 * z], [.012, .08, .012], [0, 0, 0], .002); } b.box('#101014', [-.15, .1, 0], [.13, .014, .06], [0, 0, -.5], .003); });
  const lvOwl = lvMk(11123, b => {                                                       // an owl: round, a facial disc, large yellow eyes
    b.add(G.ico1, '#a88a5a', [0, .13, 0], [.085, .115, .085], [0, 0, 0], .008); b.add(G.ico1, '#b89a68', [.01, .27, 0], [.08, .065, .08], [0, 0, 0], .006);
    for (const z of [-1, 1]) { b.add(G.ico0, '#e8d8b8', [.07, .275, .034 * z], [.034, .036, .012], [0, 0, 0], .003); b.add(G.ico0, '#f0c020', [.088, .28, .034 * z], [.018, .02, .01], [0, 0, 0], .002); b.add(G.ico0, '#16100c', [.098, .28, .034 * z], [.009, .011, .006], [0, 0, 0], .001);
      b.add(G.tet, '#8a6a44', [-.01, .335, .05 * z], [.02, .03, .015], [0, 0, 0], .002); b.box('#8a6a44', [-.03, .13, .085 * z], [.1, .16, .016], [0, 0, .08], .003); b.box('#c8a868', [.0, .03, .03 * z], [.02, .06, .02], [0, 0, 0], .002); }
    b.add(G.cone5, '#a88040', [.108, .262, 0], [.014, .035, .014], [0, 0, -Math.PI / 2 - .6], .002); b.box('#8a6a44', [-.09, .07, 0], [.07, .02, .06], [0, 0, -.4], .003); });
  const lvLoc = sd => { const grp = new THREE.Group(), body = qmk(sd, b => {                // a locust: long hind legs with a thick thigh and a jointed shin
      b.box('#a8b448', [0, .03, 0], [.1, .022, .026], [0, 0, 0], .003); b.add(G.ico0, '#b8c258', [.062, .034, 0], [.02, .018, .018], [0, 0, 0], .003); b.add(G.ico0, '#98a43c', [.015, .046, 0], [.03, .018, .02], [0, 0, 0], .003);
      for (const z of [-1, 1]) { b.add(G.ico0, '#16100c', [.074, .04, .012 * z], [.005, .005, .005], [0, 0, 0], .001); b.box('#3a3a20', [.1, .05, .012 * z], [.07, .003, .003], [0, .15 * z, .45], .001);
        b.box('#7a8a30', [-.045, .048, .017 * z], [.085, .016, .012], [0, 0, .55], .002); b.box('#5a6a24', [-.095, .052, .02 * z], [.09, .006, .006], [0, 0, -.95], .001); b.box('#3a3a20', [-.14, .012, .02 * z], [.03, .004, .006], [0, 0, 0], .001);
        b.box('#7a8a30', [.025, .015, .014 * z], [.04, .004, .004], [0, 0, 1.0], .001); b.box('#7a8a30', [.07, .012, .014 * z], [.04, .004, .004], [0, 0, -.9], .001); b.box('#7a8a30', [.01, .015, .014 * z], [.04, .004, .004], [0, 0, .6], .001); } }); grp.add(body);
    const wings = [-1, 1].map(z => { const w = new THREE.Group(); w.position.set(.0, .05, .013 * z); const m = new THREE.Mesh(G.box, lamC('#d8b858')); m.scale.set(.1, .003, .045); m.position.set(-.03, 0, .02 * z); w.add(m); grp.add(w); return w; }); grp.visible = false; g.add(grp); return { g: grp, wings, body }; };
  const lvCri = sd => { const grp = new THREE.Group(), body = qmk(sd, b => {                // a cricket: dark brown, round-backed, long feelers, thick hind legs
      b.add(G.ico1, '#3a2a1c', [0, .028, 0], [.05, .026, .03], [0, 0, 0], .003); b.add(G.ico0, '#4a3624', [.05, .035, 0], [.022, .022, .022], [0, 0, 0], .003); b.box('#5a3a22', [-.01, .05, 0], [.07, .006, .04], [0, 0, .1], .002);
      for (const z of [-1, 1]) { b.box('#2a2014', [.12, .06, .01 * z], [.11, .003, .003], [0, .3 * z, .5], .001); b.box('#2a2014', [-.075, .03, .014 * z], [.06, .003, .003], [0, .25 * z, 0], .001); b.box('#3a2a1c', [-.025, .03, .02 * z], [.06, .014, .012], [0, 0, .5], .002); b.box('#2a2014', [-.065, .018, .022 * z], [.06, .005, .005], [0, 0, -.9], .001); b.add(G.ico0, '#e8e0c8', [.065, .04, .014 * z], [.004, .004, .004], [0, 0, 0], .001); } }); grp.add(body); grp.visible = false; g.add(grp); return { g: grp, body }; };
  // ---- the walkers: each one has a rest place and keyframed segments [t0, t1, x0, y0, z0, x1, y1, z1, arc, fly]; it stays at the end of the last segment that has begun
  const lvW = [];
  const lvAdd = (o) => { lvW.push({ ...o, segs: o.segs || [] }); return o; };
  const lvWalk = (c, t) => { let x = c.x, y = c.y || 0, z = c.z, ry = c.ry || 0, fly = 0;
    for (const [t0, t1, x0, y0, z0, x1, y1, z1, arc, fl] of c.segs) { if (t < t0) break; if (t >= t1) { x = x1; y = y1; z = z1; if (Math.hypot(x1 - x0, z1 - z0) > .001) ry = lvFh(x1 - x0, z1 - z0); continue; }
      const u = (t - t0) / (t1 - t0), e = u * u * (3 - 2 * u); x = lerp(x0, x1, e); z = lerp(z0, z1, e); y = lerp(y0, y1, e) + (arc || 0) * Math.sin(Math.PI * u); if (Math.hypot(x1 - x0, z1 - z0) > .001) ry = lvFh(x1 - x0, z1 - z0); fly = fl ? 1 : 0; break; }
    return { x, y, z, ry, fly }; };
  // the barley: locusts clinging to the stalks (the hero locust sits on the tallest stalk), a few that fly or hop; the crickets at the foot of the barley
  const LOCR = rng(11200), LOCS = [];
  for (let k = 0; k < 10; k++) { const x = BARP[0] + (LOCR() - .5) * 1.1, z = BARP[1] + (LOCR() - .5) * .7, y = .1 + LOCR() * .08, ry = LOCR() * 6.28; LOCS.push({ x, z, y, ry }); }
  const lvLocs = LOCS.map((p, k) => { const m = lvLoc(11300 + k); const c = lvAdd({ ...m, x: p.x, z: p.z, y: p.y + hC(p.x, p.z) - hC(p.x, p.z), ry: p.ry, sc: 1.4 + .4 * LOCR(), kind: 'loc', segs: [] }); return c; });
  const lvHero = lvAdd({ ...lvLoc(11399), x: BARP[0] + .1, z: BARP[1] - .05, y: .24, ry: 0, sc: 1.9, kind: 'loc', segs: [] });
  const lvCris = [[1.55, 10.95, 1.0], [2.35, 10.2, 3.9], [1.85, 10.0, 2.2], [2.5, 10.85, 5.1]].map(([x, z, ry], k) => lvAdd({ ...lvCri(11400 + k), x, z, y: 0, ry, sc: 1.6, kind: 'cri', segs: [] }));
  // the hops: the hero locust leaves its stalk at 41.95 (after the shot of its legs); four locusts hop in the shot of the locusts; three fly across the barley while the field is shown; two crickets hop
  { const H = (c, t0, dx, dz, y1, d = .3, ar = .12) => { const l = c.segs.length ? c.segs[c.segs.length - 1] : null, x0 = l ? l[5] : c.x, y0 = l ? l[6] : c.y, z0 = l ? l[7] : c.z; c.segs.push([t0, t0 + d, x0, y0, z0, x0 + dx, y1, z0 + dz, ar, true]); };
    H(lvHero, 41.95, .38, -.22, .14, .34, .16); H(lvHero, 43.15, -.22, .2, .3, .3, .1);
    [[42.25, .3, -.1], [42.4, -.25, .2], [42.55, .35, .18], [42.7, -.2, -.25]].forEach(([t0, dx, dz], k) => H(lvLocs[k], t0, dx, dz, .06 + .04 * k, .28, .1));
    [[38.65, .8, -.4], [38.95, .7, .5], [39.3, -.9, -.3]].forEach(([t0, dx, dz], k) => { const c = lvLocs[4 + k]; H(c, t0, dx, dz, .55, .55, .14); H(c, t0 + .62, -dx * .5, -dz * .5, .2, .45, .05); });
    H(lvCris[0], 43.6, .22, .1, 0, .25, .06); H(lvCris[2], 44.1, -.2, .08, 0, .25, .06); }
  // birds that fly (the unclean birds, 11:13-19): four dark birds circling over the camp
  const lvFly = [0, 1, 2, 3].map(k => { const b = makeBird(rng(11500 + k), ['#2a2420', '#3a2a22', '#1e1c1c', '#4a3a2c'][k]); b.group.visible = false; g.add(b.group); return { ...b, k }; });
  // the fish of the pool (the pool at the washing place): five with scales and fins, two without
  const lvFish = [[0, 1, .27, .9, 0], [1, 1, .36, -.75, 1.1], [2, 1, .42, .8, 2.3], [3, 1, .3, -.95, 3.4], [4, 1, .46, .7, 4.5], [5, 0, .34, .55, 5.4], [6, 0, .44, -.5, 2.9]].map(([k, sc, r, w, ph]) => { const m = sc ? lvFishS(11600 + k) : lvFishN(11600 + k); return { g: m, r, w, ph, sc: sc ? .36 : .34, scaled: !!sc }; });
  const lvJump = lvFishS(11699);                                                                // the fish that leaps (11:9)
  // the pose of the people at the table, the chewing and the idle motion of the animals
  const lvChew = [];                                                                            // [{ s, ph, a0, a1 }]: the body of a quad rocks a little (chewing the cud, rooting)
  const crit101 = t => {
    // the lamp on the table: lit at dusk
    { const k = smooth(59.4, 61.6, t), fl = .9 + .08 * Math.sin(t * 11) + .05 * Math.sin(t * 19 + 1);
      lvFlame.visible = k > .02; lvFlame.scale.set(.012 * k * (1 + .1 * Math.sin(t * 13)), .022 * k * fl, .012 * k); lvFlame.position.set(FLP[0] + .03, FLP[1] - .01 + .01 * k, FLP[2]);
      lvLg1.visible = lvLg2.visible = k > .02; lvLg1.material.opacity = .5 * k * fl; lvLg2.material.opacity = .7 * k * fl;
      homeL.position.set(FLP[0] + .03, FLP[1] + .1, FLP[2] + .0); homeL.color.setRGB(1, .66, .38); homeL.intensity = 1.25 * k * fl; }
    // the pool: the fish swim round; the fish that leaps
    { const on = t > 23.3 && t < 31.0; lvFish.forEach(o => { o.g.visible = on; if (!on) return; const a = o.ph + t * o.w * .9, x = WASH[0] + Math.cos(a) * o.r, z = WASH[1] + Math.sin(a) * o.r, dx = -Math.sin(a) * Math.sign(o.w), dz = Math.cos(a) * Math.sign(o.w);
        o.g.position.set(x, .325 + (o.scaled ? .0 : -.012), z); o.g.rotation.set(0, lvFh(dx, dz) + .12 * Math.sin(t * 7 + o.ph), 0); o.g.scale.setScalar(o.sc); });
      const u = (t - 26.9) / .95, j = u > 0 && u < 1; lvJump.visible = j; if (j) { const x = WASH[0] - .1 + .5 * u, z = WASH[1] + .22, y = .31 + .3 * Math.sin(Math.PI * u); lvJump.position.set(x, y, z); lvJump.rotation.set(0, lvFh(.5, 0), 0, 'YXZ'); lvJump.rotation.z = (.5 - u) * 1.3; lvJump.scale.setScalar(.7); } }
    // the walkers (locusts, crickets)
    lvW.forEach(c => { const on = c.kind === 'loc' ? (c === lvHero ? t > 38.0 && t < 44.6 : t > 38.0 && t < 44.6) : t > 42.8 && t < 45.0; c.g.visible = on; if (!on) return; const q = lvWalk(c, t), gy = hC(q.x, q.z);
      c.g.position.set(q.x, gy + q.y, q.z); c.g.rotation.set(0, q.ry, 0); c.g.scale.setScalar(c.sc);
      if (c.kind === 'loc') { const fl = q.fly ? Math.sin(t * 52 + c.x * 9) * .9 : 0, rest = q.fly ? 0 : .06 + .04 * Math.sin(t * 2.2 + c.x * 7); c.wings[0].rotation.x = -(rest + Math.abs(fl)) * 1.0 - (q.fly ? .2 : 0); c.wings[1].rotation.x = (rest + Math.abs(fl)) * 1.0 + (q.fly ? .2 : 0); c.body.rotation.z = q.fly ? .3 : .02 * Math.sin(t * 3 + c.x * 5); }
      else { c.body.rotation.z = .02 * Math.sin(t * 40 + c.x * 5); c.g.position.y += .0; } });
    // the hare sits in the grass, its nose twitching; it hops a little at the end of its shot
    { const on = t > 12.4 && t < 24.5; lvHare.visible = on; if (on) { const hp = t < 14.05 ? 0 : Math.min(1, (t - 14.05) / .32), hx = lerp(HAREP[0], HAREP[0] + .3, hp), hz = lerp(HAREP[1], HAREP[1] - .1, hp), y = hC(hx, hz) + (hp > 0 && hp < 1 ? .1 * Math.sin(Math.PI * hp) : 0);
        lvHare.position.set(hx, y, hz); lvHare.rotation.set(0, lvFh(-.5, -.3) + 0, 0); lvHare.scale.setScalar(1.25 * (1 + .02 * Math.sin(t * 9))); lvHare.rotation.z = hp > 0 && hp < 1 ? -.35 * Math.sin(Math.PI * hp) : .0; } }
    // the birds: four dark ones circle over the camp (30.4-34.6); each one then sits in its shot on the dead branch
    lvFly.forEach(o => { const on = t > 30.2 && t < 34.7; o.group.visible = on; if (!on) return; const a = t * (.42 + .05 * o.k) + o.k * 1.57, rr = .55 + .2 * o.k, x = 3.4 + Math.cos(a) * rr, z = 8.1 + Math.sin(a) * rr * .6, y = hC(x, z) + 1.5 + .12 * Math.sin(t * .7 + o.k * 2) + .1 * o.k;
      o.group.position.set(x, y, z); o.group.rotation.set(0, lvFh(-Math.sin(a), Math.cos(a) * .7), -.2, 'YXZ'); o.group.scale.setScalar(1.1); const f = .5 * Math.sin(t * (5.5 + o.k * .4) + o.k); o.wings[0].rotation.x = f; o.wings[1].rotation.x = -f; });
    [[lvVul, 34.25, 35.25, [-.0, .54, .0], .8], [lvKite, 35.1, 36.05, [-.23, .33, .04], .95], [lvCrow, 35.9, 36.95, [.2, .27, -.04], 1.0], [lvOwl, 36.8, 38.3, [-.4, .09, -.1], .95]].forEach(([m, a, b, p, s], k) => { const on = t > a && t < b; m.visible = on; if (!on) return;
      m.position.set(lvPerch.position.x + p[0], lvPerch.position.y + p[1], lvPerch.position.z + p[2]); m.rotation.set(0, [.35, -.5, .55, -1.3][k] + .03 * Math.sin(t * 1.3 + k), 0); m.scale.setScalar(s * (1 + .012 * Math.sin(t * 2.3 + k))); m.children[0].rotation.z = (k === 1 ? -.07 : 0) + (k === 3 ? .04 * Math.sin(t * 1.1) : 0); });
    { const on = t >= 45.5 && t < 53.0; lvCarc.visible = on; if (on) { lvCarc.position.set(CARP[0], hC(CARP[0], CARP[1]) - .005, CARP[1]); lvCarc.rotation.set(0, -.35, 0); lvCarc.scale.setScalar(1.0); } }
    // the quads that chew: a small rocking of the body
    lvChew.forEach(o => { const on = t >= o.a0 && t < o.a1; o.s.body.rotation.z = on ? o.amp * Math.sin(t * o.sp + o.ph) : 0; });
  };
