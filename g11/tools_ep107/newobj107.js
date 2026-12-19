  // ---------------- Leviticus 17 (NRSV-CE 17:1-16): the LORD tells Moses to speak to Aaron, his sons and all Israel (17:1-2); anyone who slaughters an ox, a lamb or a goat must bring it to the entrance of the tent of meeting as an offering (17:3-5);
  // the priest splashes the blood on the altar and burns the fat as a pleasing aroma (17:6); they must no longer sacrifice to the goat demons: a lasting law (17:7); anyone, Israelite or foreigner, who eats blood is cut off from his people (17:10);
  // the life of the flesh is in the blood, given on the altar to make atonement for their lives (17:11); a hunter must pour out the blood of the animal or bird and cover it with earth (17:13); the life of every creature is its blood (17:14).
  // Cinematic interpretation (Scripture gives none of the pictures): the givers and their animals, the post with the horned head, the lone man at his fire, the hunter, the child with the dove and the people are a picture, not a Bible quotation; no killing is shown, the blood is a few drops.
  const LS = t => Math.max(ON(t, 0.3, 0.7, 2.4, 3.0), ON(t, 25.7, 26.1, 27.1, 27.6), ON(t, 55.4, 55.8, 57.4, 58.2));   // the LORD speaks (17:1), the lasting law (17:7), the LORD says (17:14)
  // ---- the post of the goat demons on the plain (17:7): a rough post with a crude horned head and a heap of stones at its foot
  const postG = new THREE.Group(); postG.position.set(-1.9, hC(-1.9, 11.3), 11.3); postG.rotation.y = .6; g.add(postG);
  postG.add(qmk(17001, b => {
    b.box('#4a3624', [0, .2, 0], [.075, .4, .07], [0, 0, .03], .006); b.box('#3e2c1c', [0, .43, 0], [.12, .1, .1], [0, 0, 0], .005);
    b.add(G.ico0, '#5a4630', [0, .53, .02], [.08, .075, .075], [0, 0, 0], .006);
    b.add(G.cone5, '#2a2018', [-.07, .57, .02], [.02, .1, .02], [0, 0, .75], .003); b.add(G.cone5, '#2a2018', [.07, .57, .02], [.02, .1, .02], [0, 0, -.75], .003);
    b.box('#1a120a', [-.03, .54, .095], [.024, .014, .008], [0, 0, 0], .001); b.box('#1a120a', [.03, .54, .095], [.024, .014, .008], [0, 0, 0], .001);
    [[.1, .04, .04], [-.09, -.05, .045], [.02, .09, .04], [-.04, -.1, .035], [.08, -.08, .03]].forEach(([x, z, s], k) => b.add(G.ico0, ['#8a7e6c', '#7a6e5c', '#9a8e7a'][k % 3], [x, .02, z], [s, s * .7, s], [0, x * 9, 0], .004)); }));
  // ---- the small fire of the man who is cut off (17:10): a ring of stones, crossed sticks, three flames and a glow
  const sfG = new THREE.Group(); sfG.visible = false; g.add(sfG);
  sfG.add(qmk(17010, b => { for (let i = 0; i < 7; i++) { const a = i * .9; b.add(G.ico0, '#7a6e5c', [.07 * Math.cos(a), .02, .07 * Math.sin(a)], [.03, .022, .03], [0, a, 0], .004); }
    b.box('#3a2a1a', [0, .012, 0], [.09, .014, .014], [0, .5, 0], .002); b.box('#3a2a1a', [0, .014, 0], [.09, .014, .014], [0, -.6, 0], .002); }, false));
  const sfFl = [0, 1, 2].map(k => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: ['#ffb040', '#ff8a2a', '#ffd070'][k], toneMapped: false })); m.visible = false; sfG.add(m); return m; });
  const sfGl = spriteGlow(0, 0, 0, .55, 0xffa050, 0); sfGl.visible = false; g.add(sfGl);
  // ---- the hunter's bow and quiver (17:13), the gazelle and the partridge, the dark patch of blood, the heap of loose sand, the drops and the sand that is pushed over it
  const bowM = qmk(17020, b => { const N = 7; for (let i = 0; i < N; i++) { const u = i / (N - 1) * 2 - 1, y = u * .16, x = .05 * (1 - u * u); b.box('#5a3a1e', [x, y, 0], [.014, .06, .014], [0, 0, -u * .6], .001); } b.box('#d8cdb0', [-.002, 0, 0], [.003, .33, .003], [0, 0, 0], 0); }, false); bowM.visible = false; g.add(bowM);
  const qvM = qmk(17021, b => { b.add(G.cylT, '#6a4a2a', [0, 0, 0], [.035, .22, .035], [0, 0, 0], .003); [-.014, 0, .014].forEach(x => b.box('#c9b27c', [x, .25, 0], [.006, .09, .006], [0, 0, x * 8], .001)); }, false); qvM.visible = false; g.add(qvM);
  const mkGaz = sd => makeQuad({ rn: rng(sd), len: .46, h: .22, w: .17, legL: .26, legW: .03, col: '#c9a070', col2: '#e8d8b8', neck: [.15, .8, .07], head: [.16, .1, .08], horns: true, ears: true, legCol: '#8a6a44' });
  const mkBd17 = (sd, col, chest, neck, tail) => { const m = qmk(sd, b => { b.add(G.ico1, col, [0, .06, 0], [.09, .065, .06], [0, 0, 0], .003); b.add(G.ico1, chest, [.03, .05, 0], [.06, .05, .045], [0, 0, 0], .002); b.add(G.ico1, col, [.085, .1, 0], [.034, .034, .032], [0, 0, 0], .002); b.add(G.ico0, neck, [.06, .088, 0], [.03, .022, .035], [0, 0, 0], .002);
    b.add(G.cone5, '#2a2218', [.125, .098, 0], [.012, .03, .012], [0, 0, -Math.PI / 2], .001); b.add(G.tet, tail, [-.1, .055, 0], [.06, .02, .04], [0, 0, .25], .002); b.add(G.ico0, chest, [-.01, .082, 0], [.07, .02, .052], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const brdP = mkBd17(17031, '#a8886a', '#d8b894', '#5a4a3a', '#6a5440');
  const ptch = new THREE.Mesh(new THREE.CircleGeometry(1, 14), new THREE.MeshLambertMaterial({ color: '#4e1e16' })); ptch.rotation.x = -Math.PI / 2; ptch.visible = false; g.add(ptch);
  const mound = qmk(17040, b => { b.add(G.ico1, '#cdb88c', [0, .012, 0], [.12, .04, .1], [0, 0, 0], .02); b.add(G.ico0, '#d8c498', [.05, .02, .03], [.06, .03, .05], [0, .6, 0], .02); b.add(G.ico0, '#c2ad82', [-.06, .015, -.02], [.06, .025, .05], [0, -.4, 0], .02); }, false); mound.visible = false; g.add(mound);
  const hdr = Array.from({ length: 10 }, (_, k) => { const m = qmk(17050 + k, b => b.add(G.ico0, '#7a1e1a', [0, 0, 0], [.011, .011, .011], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  const snd = Array.from({ length: 12 }, (_, k) => { const m = qmk(17070 + k, b => b.add(G.ico0, ['#d8c498', '#cdb88c', '#c2ad82'][k % 3], [0, 0, 0], [.012, .009, .012], [0, 0, 0], .003), false); m.visible = false; g.add(m); return m; });
  // ---- the dove of the child (17:14): the white bird of the earlier episodes; its wings beat while it flies
  const dove = makeBird(rng(17030), '#f7f3ea'); dove.group.visible = false; g.add(dove.group);
  const crit107 = t => {
    postG.visible = t >= 22.0 && t < 28.0;   // (the post of the goat demons stands only in its own shots)
    // the glow of the ark stays low (the veil stays closed), the small fire of the lone man flickers while he sits (32.9-36.6)
    qSet(qAkGl, .2 * qFl(t));
    const on = t >= 32.9 && t < 36.6; sfG.visible = on; sfGl.visible = on;
    if (on) { const fx = 9.0, fz = 10.1, fy = hC(fx, fz); sfG.position.set(fx, fy, fz); sfFl.forEach((m, k) => { m.visible = true; const f = 1 + .25 * Math.sin(t * (13 + 3.1 * k) + k * 2) + .1 * Math.sin(t * 29 + k); m.scale.set(.016 - .003 * k, .04 * f * (1 - .25 * k), .016 - .003 * k); m.position.set(.012 * (k - 1) + .004 * Math.sin(t * 9 + k), .026 + .02 * f * (1 - .25 * k), .01 * (1 - k)); });
      sfGl.position.set(fx, fy + .08, fz); sfGl.scale.set(.55, .55, 1); sfGl.material.opacity = (.5 + .12 * Math.sin(t * 11) + .06 * Math.sin(t * 23)) * smooth(32.9, 33.4, t) * (1 - smooth(36.3, 36.6, t)); }
  };
