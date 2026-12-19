  // ---------------- Leviticus 21 (NRSV-CE 21:1-24): the LORD tells Moses to speak to the priests, the sons of Aaron (21:1); a priest must not make himself unclean for the dead except for his closest family: mother, father, son, daughter, brother, an unmarried sister (21:1-3);
  // they shall not shave their heads, trim the edges of their beards or cut their bodies (21:5); they shall be holy to their God and not profane his name, for they offer the LORD's offerings, the food of their God (21:6);
  // the high priest, who has been anointed with oil and consecrated, shall not go near any dead body, not even for his father or his mother (21:10-11); he shall not leave the sanctuary, for the consecration of the anointing oil of his God is upon him (21:12); "I am the LORD who sanctifies them" (21:15, 21:23); Moses told this to Aaron, his sons and all the Israelites (21:24).
  // Cinematic interpretation (Scripture gives none of the pictures): the priest with his family at their home, the priest's whole head, beard and arms, the washing at the laver, the basket of loaves, the gleam of the oil on the brow and the families who wait behind a low rope are pictures, not Bible quotations.
  // No dead person and no grief are shown. Left out of this episode: the rules on whom a priest may marry (21:7-9, 21:13-15) and the rule on a priest with a blemish (21:16-23).
  const LS = t => Math.max(ON(t, 0.3, 0.7, 1.9, 2.4), ON(t, 27.0, 27.4, 28.9, 29.3), ON(t, 53.5, 53.9, 55.6, 56.0));   // the LORD speaks: the dwelling glows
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

  // ---- the basket of loaves that a priest carries to the altar (21:6, "the food of their God"): a round basket of reeds with six flat loaves; the same loaves lie on the altar after the basket is set down
  const loafBits = (b, cx, cy, cz, s) => { [[-.04, 0, -.02, '#c8863c'], [.04, .004, -.02, '#d4923e'], [0, .01, .03, '#c07c34'], [-.035, .02, .035, '#d4923e'], [.035, .018, .03, '#c8863c'], [0, .03, 0, '#d89a44']].forEach(([x, y, z, c], k) => {
    b.add(G.ico1, c, [cx + x * s, cy + y * s, cz + z * s], [.056 * s, .02 * s, .046 * s], [0, k * .9, 0], .004); b.box('#a8662c', [cx + x * s, cy + (y + .014) * s, cz + z * s], [.04 * s, .003 * s, .006 * s], [0, k * .9 + .4, 0], .001); }); };
  const basketM = qmk(21301, b => { b.add(G.cyl6, '#9a7a44', [0, .012, 0], [.085, .035, .085], [0, 0, 0], .003); b.add(G.cylT, '#a88a52', [0, .03, 0], [.1, .05, .1], [0, 0, 0], .004);
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; b.box('#8a6a38', [Math.sin(a) * .096, .045, Math.cos(a) * .096], [.012, .05, .012], [0, a, 0], .001); }
    loafBits(b, 0, .06, 0, 1.2); });
  basketM.visible = false; g.add(basketM);
  const loafAlt = qmk(21302, b => { b.box('#6a4a2c', [0, .004, 0], [.17, .008, .13], [0, 0, 0], .002); loafBits(b, 0, .014, 0, 1.15); });
  loafAlt.position.set(qAX - .015, qALtop + .004, qAZ + .005); loafAlt.visible = false; g.add(loafAlt);
  // ---- the low rope on the south edge of the court where the families wait with their gifts: six short posts and a rope that sags between them; four baskets and two jars stand behind it
  const RP = [2.0, 6.2, 12.35];
  const ropeM = qmk(21310, b => { const n = 6, xs = Array.from({ length: n }, (_, k) => RP[0] + (RP[1] - RP[0]) * k / (n - 1));
    xs.forEach(x => { b.box('#6a4a2c', [x, hC(x, RP[2]) + .06, RP[2]], [.022, .12, .022], [0, 0, 0], .003); b.add(G.ico0, '#8a6a3c', [x, hC(x, RP[2]) + .125, RP[2]], [.03, .02, .03], [0, 0, 0], .002); });
    for (let k = 0; k < n - 1; k++) { for (let j = 0; j < 4; j++) { const u0 = j / 4, u1 = (j + 1) / 4, x0 = xs[k] + (xs[k + 1] - xs[k]) * u0, x1 = xs[k] + (xs[k + 1] - xs[k]) * u1, sag = u => .028 * 4 * (u - .5) * (u - .5) - .007, y0 = hC(x0, RP[2]) + .1 + sag(u0), y1 = hC(x1, RP[2]) + .1 + sag(u1), mx = (x0 + x1) / 2, ln = Math.hypot(x1 - x0, y1 - y0);
      b.box('#d8c8a0', [mx, (y0 + y1) / 2, RP[2]], [ln + .004, .009, .009], [0, 0, Math.atan2(y1 - y0, x1 - x0)], .001); } } });
  ropeM.visible = false; g.add(ropeM);
  const giftsM = qmk(21320, b => { [[2.85, 12.55, '#a8884e'], [3.6, 12.55, '#9a7a44'], [4.95, 12.55, '#a8884e'], [5.65, 12.55, '#9a7a44']].forEach(([x, z, c], k) => { const y = hC(x, z); b.add(G.cyl6, c, [x, y + .02, z], [.07, .04, .07], [0, 0, 0], .003); b.add(G.cylT, c, [x, y + .045, z], [.08, .04, .08], [0, 0, 0], .003); if (k % 2 === 0) b.add(G.ico1, '#d4923e', [x, y + .075, z], [.055, .02, .05], [0, k, 0], .003); else b.box('#e8dcc0', [x, y + .072, z], [.06, .01, .05], [0, 0, 0], .002); });
    [[4.3, 12.55], [2.3, 12.6]].forEach(([x, z]) => { const y = hC(x, z); b.add(G.cylT, '#a8683c', [x, y, z], [.05, .1, .05], [0, 0, 0], .003); b.add(G.cylT, '#a8683c', [x, y + .09, z], [.03, .04, .03], [0, 0, 0], .003); }); });
  giftsM.visible = false; g.add(giftsM);
  // ---- the water that falls from the hands at the laver
  const wat111 = Array.from({ length: 8 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#e2eef4', toneMapped: false })); m.visible = false; g.add(m); return m; });
  // ---- the oil: a few small gold motes that drift down from the brow of the high priest, and a soft glow on his brow
  const oilM = Array.from({ length: 12 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd878', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return m; });
  const oilGl = spriteGlow(0, 0, 0, .3, 0xffc860, 0); oilGl.visible = false; g.add(oilGl);
  // the town lights stay out in daylight; the glow of the dwelling is lit in its own shots
  const crit111 = t => {
    qSet(qAkGl, .2 * qFl(t));
    torchG.forEach(([s, s2]) => { s.visible = s2.visible = false; }); gateG.visible = false; gateL.intensity = 0; torchL.forEach(l => { l.intensity = 0; }); WINS.forEach(w => { w.s.visible = false; });
    homeL.intensity = 0;
    const sid = SID;
    ropeM.visible = giftsM.visible = t >= 53.2;
  };
