  // ---------------- Leviticus 18 (NRSV-CE 18:1-30): the LORD tells Moses to speak to the Israelites: I am the LORD your God; do not live as they do in Egypt, where you lived, or in Canaan, where I am taking you (18:1-3); keep my statutes and my ordinances: the one who keeps them shall live by them (18:4-5);
  // no one is to have sexual relations with a close relative (18:6-18; a mother, a sister, a granddaughter and an aunt are named in 18:7, 18:9, 18:10 and 18:12); nor with a neighbour's wife (18:20); no child is to be given to Molech (18:21), which profanes the name of God;
  // the chapter names other sexual wrongs (18:22-23) and says that such practices defile a person and the land (18:24-25); the nations before them defiled themselves and the land vomited out its inhabitants (18:24-28); keep my laws so that the land will not vomit you out as it vomited out the nations before you (18:26-28).
  // Cinematic interpretation (Scripture gives none of the pictures): the family at its lamp under an awning, the neighbours, the father at the front of his home and the dusk are a picture, not a Bible quotation; nothing of the wrongs themselves is shown, the other sexual wrongs are told in one line only,
  // the full list of the relatives (18:7-17) and the penalty of being cut off (18:29) are not told.
  const LS = t => Math.max(ON(t, 0.3, 0.7, 3.3, 3.9), ON(t, 10.3, 10.7, 12.9, 13.5), ON(t, 54.0, 54.4, 55.2, 55.9));   // the LORD speaks (18:1-2), the laws (18:4), keep my laws (18:26)
  const HA = [5.3, 11.0], KA = 1.55, HBN = [1.5, 11.0], KB = 1.2;                                  // the home of the family and the home of the neighbours (centre, scale)
  // ---- a home: a mat, a lean-to awning of undyed cloth on four poles, a back cloth, cushions, a water jug and a bowl (the home of Episode 102, larger; the front toward the south is open)
  const mkHome = (cx, cz, sd, band, k) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); gr.scale.set(k, k, k); g.add(gr); const b = new GB(rng(sd));
    b.box('#6a4a30', [0, .005, .1], [1.2, .01, .86], [0, 0, 0], .002); b.box('#b88a58', [0, .011, .1], [1.06, .012, .72], [0, 0, 0], .002); b.box('#efe6d0', [0, .018, .12], [1.06, .004, .05], [0, 0, 0], .001); b.box(band, [0, .018, .3], [1.06, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.58, -.3, .56], [.58, -.3, .56], [-.58, .44, .82], [.58, .44, .82]]) b.box('#5a3a22', [px, h / 2, pz], [.03, h, .03], [0, 0, 0], .004);
    b.box('#e6dac0', [0, .69, .07], [1.34, .02, 1.0], [-.27, 0, 0], .004); b.box(band, [-.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002); b.box(band, [.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002);
    b.box('#d8c9a8', [0, .31, -.31], [1.2, .52, .02], [0, 0, 0], .004); b.box('#c4b490', [0, .31, -.3], [1.14, .04, .015], [0, 0, 0], .002); b.box(band, [0, .2, -.298], [1.2, .03, .012], [0, 0, 0], .001); b.box('#b8a47c', [0, .4, -.298], [1.2, .014, .01], [0, 0, 0], .001); b.box('#b8a47c', [-.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001); b.box('#b8a47c', [.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001);
    b.add(G.ico1, '#c8b890', [-.5, .05, -.2], [.24, .07, .1], [0, .3, 0], .006); b.add(G.ico1, '#b8a47c', [.5, .045, -.2], [.2, .06, .09], [0, -.2, 0], .006); b.add(G.ico1, band, [-.2, .04, .1], [.14, .05, .1], [0, .5, 0], .005);
    b.add(G.cylT, '#a8683c', [.7, 0, .0], [.075, .17, .075], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [.7, .15, .0], [.045, .06, .045], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.52, .012, .3], [.1, .03, .1], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  mkHome(HA[0], HA[1], 18101, '#a8564a', KA); mkHome(HBN[0], HBN[1], 18102, '#4a7a8a', KB);
  // ---- the clay lamp of the family on the mat (a small flame and a glow), and a small lamp at the front of the home of the neighbours
  const LPA = [HA[0], hC(HA[0], HA[1] + .11) + .07, HA[1] + .11], LPB = [HBN[0] + .35, hC(HBN[0] + .35, HBN[1] + .62) + .07, HBN[1] + .62];
  [LPA, LPB].forEach((L, i) => { const b = new GB(rng(18110 + i)); b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(L[0], L[1] - .035, L[2]); g.add(m); });
  const mkFlame = () => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); m.visible = false; g.add(m); return m; };
  const flA = mkFlame(), flB = mkFlame();
  const glA1 = spriteGlow(LPA[0] + .03, LPA[1], LPA[2], .62, 0xffb060, 0), glA2 = spriteGlow(LPA[0] + .03, LPA[1], LPA[2], .16, 0xfff0c0, 0), glB1 = spriteGlow(LPB[0] + .03, LPB[1], LPB[2], .5, 0xffb060, 0), glB2 = spriteGlow(LPB[0] + .03, LPB[1], LPB[2], .14, 0xfff0c0, 0);
  [glA1, glA2, glB1, glB2].forEach(s => { s.visible = false; g.add(s); });
  const LITA = t => smooth(12.4, 13.4, t), LITB = t => smooth(24.5, 26.5, t);             // the lamp of the family is lit when the father comes home; the lamp of the neighbours before dusk
  const lampsOn = t => {
    [[flA, glA1, glA2, LPA, LITA(t), 0], [flB, glB1, glB2, LPB, LITB(t), 2]].forEach(([fl, g1, g2, L, k, ph]) => { const on = k > .01, f = 1 + .22 * Math.sin(t * (13 + ph) + ph) + .1 * Math.sin(t * 29 + ph);
      fl.visible = on; g1.visible = g2.visible = on; if (!on) return; fl.position.set(L[0] + .03, L[1] - .005, L[2]); fl.scale.set(.011, .03 * f * k, .011); g1.material.opacity = (.5 + .06 * Math.sin(t * 11 + ph)) * k; g2.material.opacity = .7 * k * f; g1.scale.set(.62, .62, 1); g2.scale.set(.16 * f, .16 * f, 1); });
    homeL.position.set(LPA[0], LPA[1] + .42, LPA[2] + .1); homeL.intensity = 1.5 * LITA(t) * (.93 + .07 * Math.sin(t * 9)); };
  // ---- the baby in its cloth (as in Episode 102): a bundle and a small round head, carried in the arms of the mother
  const mkBaby = (sd, band) => { const m = qmk(sd, b => { b.add(G.ico1, '#efe6d0', [0, 0, 0], [.1, .04, .055], [0, 0, 0], .004); b.add(G.ico0, band, [-.01, .012, 0], [.075, .036, .058], [0, 0, 0], .003); b.add(G.ico1, '#c58c60', [.095, .018, 0], [.032, .032, .032], [0, 0, 0], .002); b.add(G.ico0, '#efe6d0', [.088, .034, 0], [.034, .02, .034], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const baby = mkBaby(18120, '#7a8fa8');
  // ---- the lights of the walled town (Canaan, 18:3 and the nations before them, 18:24-28): the torches of the gate and the windows are lit while the nations live there and go out when the land casts them out (50.6-52.6)
  const TOWNK = t => (t >= 6.9 && t < 9.4 ? 1 : t >= 46.9 && t < 50.6 ? 1 : t >= 50.6 && t < 54.1 ? 1 - smooth(50.8, 52.6, t) : 0);
  const crit108 = t => {
    qSet(qAkGl, .2 * qFl(t));
    const k = TOWNK(t), fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    torchG.forEach(([s, s2], i) => { s.visible = s2.visible = k > .01; s.material.opacity = .8 * k * fl; s2.material.opacity = .9 * k * fl; });
    gateG.visible = k > .01; gateG.material.opacity = .5 * k * fl; gateL.intensity = 1.6 * k * fl; torchL.forEach(l => { l.intensity = 1.2 * k * fl; });
    WINS.forEach(w => { const o = k * (w.ord < .7 ? 1 : 0); w.s.visible = o > .01; w.s.material.opacity = .6 * o * (.85 + .15 * Math.sin(t * 3 + w.ph)); });
    lampsOn(t);
  };
