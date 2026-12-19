  // ---------------- Leviticus 16 (NRSV-CE 16:1-34): after the death of Aaron's sons the LORD says that Aaron must not enter behind the veil whenever he pleases (16:1-2); once a year, bathed, in sacred linen, with a bull as a sin offering for himself (16:3-6, 16:23-24);
  // he takes two goats from the community and casts lots, one for the LORD, one for Azazel (16:5-10); incense and coals inside the veil, and the blood sprinkled before the cover (16:12-15); the LORD's goat is offered for the people and the sanctuary is purified (16:15-20);
  // Aaron lays both hands on the live goat and confesses all Israel's sins over it, and a man leads it into the wilderness (16:21-22); a lasting law on the tenth day of the seventh month: humble yourselves and do no work; on this day you are cleansed from all your sins before the LORD (16:29-30).
  // Cinematic interpretation (Scripture gives none of the pictures): the censer, the bag of lots, the scarlet cord on the goat, the people standing in the court and the plain are a picture, not a Bible quotation; the live goat is not called by any other name; the ram, the burning of the bull and the washing of the man are not shown.
  const pop16 = (t, t0, d = .22) => { const u = (t - t0) / d; return u <= 0 ? 0 : u >= 1 ? 1 : (1 - Math.pow(1 - u, 3)) + .16 * Math.sin(Math.PI * u); };
  // ---- the censer (a small bronze pan with three coals and a short handle), the bag of lots with the two lots, and the red cord of the goat for Azazel
  const cens = new THREE.Group(); cens.visible = false; g.add(cens);
  cens.add(qmk(16001, b => { b.add(G.cylT, '#a8803e', [0, 0, 0], [.045, .03, .045], [0, 0, 0], .003); b.add(G.cyl6, '#8a6830', [0, .03, 0], [.05, .007, .05], [0, 0, 0], .002); b.box('#8a6830', [.075, .014, 0], [.08, .01, .012], [0, 0, 0], .002); b.add(G.cyl6, '#6a4a22', [0, -.004, 0], [.02, .008, .02], [0, 0, 0], .002); }, false));
  const cCoal = [[0, 0], [.018, .012], [-.016, -.012]].map(([x, z], k) => { const c = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k ? '#ff9a3a' : '#ffb85a', toneMapped: false })); c.position.set(x, .037, z); c.scale.set(.015, .009, .015); cens.add(c); return c; });
  const censGl = spriteGlow(0, 0, 0, .34, 0xffa050, 0); censGl.visible = false; g.add(censGl);
  const SMK16 = Array.from({ length: 16 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#ece4d8', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return m; });
  const lotBag = qmk(16010, b => { b.add(G.ico1, '#8a6a3a', [0, .03, 0], [.042, .036, .042], [0, 0, 0], .003); b.add(G.cone5, '#7a5a2e', [0, .068, 0], [.02, .03, .02], [0, 0, 0], .002); b.box('#5a3a1a', [0, .056, 0], [.034, .006, .034], [0, 0, 0], .001); }, false); lotBag.visible = false; g.add(lotBag);
  const lotA = qmk(16011, b => b.box('#efe6d0', [0, 0, 0], [.034, .007, .022], [0, .3, 0], .001), false), lotB = qmk(16012, b => b.box('#2e2218', [0, 0, 0], [.034, .007, .022], [0, -.3, 0], .001), false);
  lotA.visible = lotB.visible = false; g.add(lotA, lotB);
  const cordG = new THREE.Group(); { const m = new THREE.Mesh(new THREE.TorusGeometry(.058, .017, 5, 9), lamC('#c02a2a')); m.rotation.y = Math.PI / 2; cordG.add(m);
    const tl = new THREE.Mesh(new THREE.BoxGeometry(.016, .07, .016), lamC('#c02a2a')); tl.position.set(0, -.04, .05); tl.rotation.x = .3; cordG.add(tl); cordG.rotation.z = .82; cordG.position.set(.255, .515, 0); cordG.visible = false; }
  // the goat for Azazel has a darker coat than the goat for the LORD
  const mkGoatB = sd => { const s = makeQuad({ rn: rng(sd), len: .5, h: .24, w: .2, legL: .26, legW: .04, col: '#a09078', col2: '#5a4430', neck: [.15, .75, .08], head: [.17, .1, .09], horns: true, ears: false, legCol: '#3e2e20' });
    for (const [x, z] of [[.07, .3], [-.1, -.3]]) { const sp = new THREE.Mesh(new THREE.BoxGeometry(.11, .08, .206), lamC('#3a2a1e')); sp.position.set(x, .42, z * .08); s.group.add(sp); } return s; };
  // the water that falls from the hands at the laver
  const wat16 = Array.from({ length: 8 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#e2eef4', toneMapped: false })); m.visible = false; g.add(m); return m; });
  const crit106 = t => {
    // the veil is drawn aside when Aaron goes in (26.3-26.9) and falls closed again after the cut (30.2-30.5); the ark shines when the blood is sprinkled
    const vo = smooth(26.3, 26.9, t) * (1 - smooth(30.2, 30.5, t)), vs = 1 - .8 * vo;
    qVl.scale.x = vs; qVl.position.x = qDW.x - .465 * (1 - vs);
    qSet(qAkGl, (.2 + .6 * ON(t, 26.8, 27.6, 30.0, 30.5)) * qFl(t));
  };
