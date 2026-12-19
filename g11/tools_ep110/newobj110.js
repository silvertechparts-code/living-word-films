  // ---------------- Leviticus 20 (NRSV-CE 20:1-27): the LORD tells Moses that no one is to give his children to Molech and that the community must not look away (20:1-5); he will turn against those who consult mediums and spirits and cut them off from their people (20:5-6);
  // consecrate yourselves and be holy, for I am the LORD your God; keep my statutes and follow them; I am the LORD who sanctifies you (20:7-8); the laws on family and sexual wrongs are repeated with their penalties, some of them death (20:9-21);
  // do not follow the customs of the nations that the LORD is driving out (20:22-23); you shall possess their land, a land flowing with milk and honey (20:24); you shall be holy to me, for I, the LORD, am holy, and I have set you apart from the other peoples to be my own (20:26).
  // Cinematic interpretation (Scripture gives none of the pictures): the family that keeps its children close, the idol on its stones with nobody near it, the man who stands apart, the people who look toward the town in the haze, the elder who points west, the barley field and the bowls of milk and honey are pictures, not Bible quotations.
  // Nothing of the penalties or of the wrongs is shown, and nobody is shown giving a child to the idol.
  // Left out of this episode: the individual penalties (20:9-21), the clean and the unclean animals (20:25) and the penalty for the mediums (20:27).
  const LS = t => Math.max(ON(t, 0.3, 0.7, 1.9, 2.4), ON(t, 9.0, 9.4, 12.2, 12.7), ON(t, 20.9, 21.3, 30.6, 31.0), ON(t, 52.1, 52.5, 59.6, 60.2));   // the LORD speaks: the dwelling glows
  const HA = [5.3, 11.0], KA = 1.55, HBN = [1.5, 11.0], KB = 1.2;                                  // the home of the family and the home of the neighbours (centre, scale)
  const KEEP = o => { o.userData.keep = true; return o; };
  // ---- a home: a mat, a lean-to awning of undyed cloth on four poles, a back cloth, cushions, a water jug and a bowl (the home of Episode 108; the front toward the south is open)
  const mkHome = (cx, cz, sd, band, k) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); gr.scale.set(k, k, k); g.add(gr); const b = new GB(rng(sd));
    b.box('#6a4a30', [0, .005, .1], [1.2, .01, .86], [0, 0, 0], .002); b.box('#b88a58', [0, .011, .1], [1.06, .012, .72], [0, 0, 0], .002); b.box('#efe6d0', [0, .018, .12], [1.06, .004, .05], [0, 0, 0], .001); b.box(band, [0, .018, .3], [1.06, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.58, -.3, .56], [.58, -.3, .56], [-.58, .44, .82], [.58, .44, .82]]) b.box('#5a3a22', [px, h / 2, pz], [.03, h, .03], [0, 0, 0], .004);
    b.box('#e6dac0', [0, .69, .07], [1.34, .02, 1.0], [-.27, 0, 0], .004); b.box(band, [-.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002); b.box(band, [.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002);
    b.box('#d8c9a8', [0, .31, -.31], [1.2, .52, .02], [0, 0, 0], .004); b.box('#c4b490', [0, .31, -.3], [1.14, .04, .015], [0, 0, 0], .002); b.box(band, [0, .2, -.298], [1.2, .03, .012], [0, 0, 0], .001); b.box('#b8a47c', [0, .4, -.298], [1.2, .014, .01], [0, 0, 0], .001); b.box('#b8a47c', [-.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001); b.box('#b8a47c', [.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001);
    b.add(G.ico1, '#c8b890', [-.5, .05, -.2], [.24, .07, .1], [0, .3, 0], .006); b.add(G.ico1, '#b8a47c', [.5, .045, -.2], [.2, .06, .09], [0, -.2, 0], .006); b.add(G.ico1, band, [-.2, .04, .1], [.14, .05, .1], [0, .5, 0], .005);
    b.add(G.cylT, '#a8683c', [.7, 0, .0], [.075, .17, .075], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [.7, .15, .0], [.045, .06, .045], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.52, .012, .3], [.1, .03, .1], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  KEEP(mkHome(HA[0], HA[1], 19101, '#a8564a', KA)); KEEP(mkHome(HBN[0], HBN[1], 19102, '#4a7a8a', KB));
  // ---- the clay lamp of the family on the mat (a small flame and a glow): lit for the sabbath (19:3)
  const LPA = [HA[0], hC(HA[0], HA[1] + .11) + .07, HA[1] + .11];
  { const b = new GB(rng(19110)); b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(LPA[0], LPA[1] - .035, LPA[2]); KEEP(m); g.add(m); }
  const flA = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); flA.visible = false; g.add(flA);
  const glA1 = spriteGlow(LPA[0] + .03, LPA[1], LPA[2], .62, 0xffb060, 0), glA2 = spriteGlow(LPA[0] + .03, LPA[1], LPA[2], .16, 0xfff0c0, 0);
  [glA1, glA2].forEach(s => { s.visible = false; g.add(s); });
  const LITA = t => smooth(57.6, 58.8, t);
  const lampsOn = t => {
    const k = LITA(t), on = k > .01, f = 1 + .22 * Math.sin(t * 13) + .1 * Math.sin(t * 29);
    flA.visible = on; glA1.visible = glA2.visible = on;
    if (on) { flA.position.set(LPA[0] + .03, LPA[1] - .005, LPA[2]); flA.scale.set(.011, .03 * f * k, .011); glA1.material.opacity = (.5 + .06 * Math.sin(t * 11)) * k; glA2.material.opacity = .7 * k * f; glA1.scale.set(.62, .62, 1); glA2.scale.set(.16 * f, .16 * f, 1); }
    homeL.position.set(LPA[0], LPA[1] + .42, LPA[2] + .1); homeL.intensity = 1.5 * k * (.93 + .07 * Math.sin(t * 9)); };
  // ---- the barley field on the plain south-west of the camp (the land of 20:24): the whole field stands, golden
  const FLD10 = { x0: -8.8, x1: -3.2, z0: 5.8, z1: 9.9 };
  const stalkCols = ['#d2b052', '#c8a448', '#dcbc5c', '#c4a040'], earCols = ['#e0bc58', '#d8b450', '#e8c864'];
  const mkStand = (sd, x0, x1, z0, z1, step) => { const b = new GB(rng(sd)), rr = rng(sd + 1); let n = 0;
    for (let x = x0; x < x1; x += step) for (let z = z0; z < z1; z += step) { const px = x + (rr() - .5) * step * .95, pz = z + (rr() - .5) * step * .95, y = hC(px, pz), h = .27 + rr() * .07, lx = (rr() - .5) * .16, lz = (rr() - .5) * .16;
      b.box(stalkCols[n % 4], [px, y + h / 2, pz], [.011, h, .011], [lz, rr() * 3, -lx], .003);
      b.add(G.ico0, earCols[n % 3], [px + lx * h * .5, y + h + .02, pz + lz * h * .5], [.013, .042, .013], [lz, 0, -lx], .003); n++; }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; KEEP(m); g.add(m); return m; };
  mkStand(20201, FLD10.x0, FLD10.x1, FLD10.z0, FLD10.z1, .1);
  // ---- the crude idol of wood on stones (a post with a round head, stub arms and a painted band): the chapter does not describe the idol of Molech; this is the idol of the earlier chapters, standing alone
  const IDP = [7.0, 9.7];
  const idolM = qmk(19250, b => { b.add(G.ico0, '#8f8b82', [-.05, .03, .02], [.1, .05, .09], [0, .4, 0], .012); b.add(G.ico0, '#a39f95', [.06, .028, -.02], [.09, .045, .08], [0, 1.1, 0], .012);
    b.box('#6a4a2c', [0, .17, 0], [.085, .28, .075], [0, .1, 0], .008); b.box('#a8564a', [0, .2, .04], [.09, .03, .01], [0, .1, 0], .003); b.add(G.ico1, '#7a5a38', [0, .35, 0], [.065, .07, .06], [0, 0, 0], .008);
    b.box('#2a1a10', [-.022, .355, .055], [.014, .012, .008], [0, 0, 0], .002); b.box('#2a1a10', [.022, .355, .055], [.014, .012, .008], [0, 0, 0], .002); b.box('#2a1a10', [0, .32, .058], [.04, .008, .008], [0, 0, 0], .002);
    b.box('#6a4a2c', [-.075, .24, 0], [.07, .022, .022], [0, 0, .5], .004); b.box('#6a4a2c', [.075, .24, 0], [.07, .022, .022], [0, 0, -.5], .004); });
  idolM.position.set(IDP[0], hC(IDP[0], IDP[1]), IDP[1]); idolM.rotation.y = -.5; idolM.scale.setScalar(1.15); idolM.visible = false; g.add(idolM);
  // ---- the staff of the elder (he points with it toward the west, 20:24)
  const mkStaff2 = sd => { const m = qmk(sd, b => { b.box('#6b4a2c', [0, .26, 0], [.016, .52, .016], [0, 0, 0], .003); b.add(G.ico0, '#5a3a20', [0, .52, 0], [.024, .024, .024], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const STAFF2 = [mkStaff2(20285), mkStaff2(20286)];
  // ---- the mat with the jug of milk, the bowl of milk, the bowl of honey and a loaf (20:24): a picture of "a land flowing with milk and honey"
  const FEASTP = [1.45, 12.75];
  const feastM = qmk(20300, b => {
    b.box('#b88a58', [0, .006, 0], [.46, .012, .32], [0, 0, 0], .004); b.box('#efe6d0', [0, .013, .12], [.46, .003, .03], [0, 0, 0], .001); b.box('#6a4a30', [0, .013, -.12], [.46, .003, .03], [0, 0, 0], .001);
    b.add(G.cylT, '#a8683c', [-.15, .012, -.02], [.032, .08, .032], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [-.15, .068, -.02], [.021, .036, .021], [0, 0, 0], .003); b.box('#f4efe4', [-.15, .106, -.02], [.026, .004, .026], [0, 0, 0], .001);
    b.add(G.cyl6, '#8a5a2a', [-.01, .012, .06], [.05, .03, .05], [0, 0, 0], .003); b.add(G.cyl6, '#f4efe4', [-.01, .04, .06], [.043, .006, .043], [0, 0, 0], .002);
    b.add(G.cyl6, '#8a5a2a', [.12, .012, .06], [.05, .03, .05], [0, 0, 0], .003); b.add(G.cyl6, '#e0a030', [.12, .04, .06], [.043, .006, .043], [0, 0, 0], .002); b.box('#f0b84a', [.1, .046, .05], [.012, .004, .012], [0, .5, 0], .001);
    b.add(G.ico1, '#c8863c', [.05, .03, -.09], [.05, .03, .04], [0, .3, 0], .008); b.box('#a8662c', [.05, .054, -.09], [.05, .004, .006], [0, .5, 0], .002); });
  feastM.position.set(FEASTP[0], hC(FEASTP[0], FEASTP[1]), FEASTP[1]); feastM.visible = false; g.add(feastM);
  // the town lights stay out in daylight; the glow of the dwelling and the lamp are lit in their own shots
  const crit110 = t => {
    qSet(qAkGl, .2 * qFl(t));
    torchG.forEach(([s, s2]) => { s.visible = s2.visible = false; }); gateG.visible = false; gateL.intensity = 0; torchL.forEach(l => { l.intensity = 0; }); WINS.forEach(w => { w.s.visible = false; });
    lampsOn(t);
    const sid = SID;
    idolM.visible = ['idol', 'look', 'cutoff', 'walk', 'medium'].includes(sid); feastM.visible = sid === 'milk';
  };
