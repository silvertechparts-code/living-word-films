  // ---------------- Leviticus 2 (2:1-16): the grain offering: the offering board with the bowl of fine flour, the oil and the frankincense; the handful taken as a token portion and laid on the altar; the oven, the griddle and the pan; the flat loaves; the leaven and the honey that are set aside;
  // the salt; the sheaf of the new grain, the roasted ears and the mortar (the firstfruits, 2:14-16). The dwelling stands finished with the cloud resting on it, as in Episode 91; nothing of this block is in the verses as a picture: the board, the bowl, the jug, the loaves, the oven,
  // the griddle, the pan, the mortar, the salt and the sheaf are cinematic interpretation (the verses give the flour, the oil, the frankincense, the forms of baking, the salt, the new grain and the token portion).
  const qAX = qALp[0], qAZ = qALp[1], qALtop = qALy + .1 * qALS + .004;                                // the top of the altar of burnt offering
  const qBPp = D92.BP, qOVp = D92.OVEN, qGRp = D92.GRID, qPNp = D92.PAN, qSHp = D92.SHEAF;
  const qBY = hC(qBPp[0], qBPp[1]), qBT = qBY + .205;                                                 // the board and its top
  const qBdM = qmk(9301, b => { b.box('#8a8272', [0, .185, 0], [.64, .04, .36], [0, 0, 0], .006); b.box('#efe6d0', [0, .209, 0], [.58, .008, .3], [0, 0, 0], .002);
    for (const x of [-.27, .27]) for (const z of [-.13, .13]) b.box('#7a7262', [x, .083, z], [.06, .166, .06], [0, 0, 0], .004); });
  qBdM.position.set(qBPp[0], qBY, qBPp[1]); qBdM.visible = false; g.add(qBdM);
  // the bowl of flour (2:1): a wooden bowl, the mound of fine flour, the oil on it, the frankincense on top
  const qBw = qG(g, 0, 0, 0); qBw.visible = false;
  qBw.add(qmk(9302, b => { b.add(G.cylT, '#8a6a3a', [0, .055, 0], [.085, .055, .085], [Math.PI, 0, 0], .004); b.add(G.cyl6, '#6a4a28', [0, .05, 0], [.078, .006, .078], [0, 0, 0], .002); }));
  const qMound = qP(qBw, 9303, b => b.add(G.ico1, '#f4ecd6', [0, 0, 0], [.07, .036, .07], [0, 0, 0], .004), false); qMound.position.y = .052;
  const qOilF = qP(qBw, 9304, b => { b.add(G.cyl6, '#e2b434', [0, 0, 0], [.05, .004, .05], [0, 0, 0], .002); b.add(G.ico0, '#e8c04c', [.02, .004, -.012], [.016, .008, .016], [0, 0, 0], .002); }, false); qOilF.position.y = .084;
  const qFrk = qP(qBw, 9305, b => { [[0, 0, 0, .018, '#efe2a8'], [.02, 0, .008, .014, '#e0cf8c'], [-.016, .002, .012, .013, '#f5ebbc'], [.004, .012, -.012, .014, '#e8d89a'], [-.012, .014, -.004, .012, '#efe2a8'], [.012, .016, .01, .011, '#f2e6b0']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .004)); }, false); qFrk.position.y = .09;
  // the dish of frankincense (2:1) on the board; the jug of oil; the sieve
  const qFrD = qG(g, 0, 0, 0); qFrD.visible = false;
  qFrD.add(qmk(9306, b => { b.add(G.cyl6, '#a8a090', [0, 0, 0], [.05, .014, .05], [0, 0, 0], .003); b.add(G.cyl6, '#8a8478', [0, .014, 0], [.04, .004, .04], [0, 0, 0], .002); }));
  const qFrDh = qP(qFrD, 9307, b => { [[0, 0, 0, .026, '#efe2a8'], [.022, 0, .01, .02, '#e0cf8c'], [-.018, 0, .012, .018, '#f5ebbc'], [.004, .016, -.012, .02, '#e8d89a'], [-.012, .018, 0, .016, '#efe2a8']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .004)); }, false); qFrDh.position.y = .028;
  const qJug = mkJarP(); qJug.scale.setScalar(.65);
  const qOilS = qmk(9308, b => b.box('#e8bc3c', [0, .5, 0], [.007, 1, .007], [0, 0, 0], .001), false); qOilS.visible = false; g.add(qOilS);
  const qFlS = qmk(9309, b => b.box('#f6f0e0', [0, .5, 0], [.006, 1, .006], [0, 0, 0], .001), false); qFlS.visible = false; g.add(qFlS);
  const qSv = qmk(9310, b => { b.add(G.cylT, '#8a6a3a', [0, .02, 0], [.07, .02, .07], [Math.PI, 0, 0], .003); b.add(G.cyl6, '#c8b890', [0, .01, 0], [.058, .004, .058], [0, 0, 0], .002); }, false); qSv.visible = false; g.add(qSv);
  // the token portion (2:2): a handful of the flour and the oil, the frankincense on it (carried in the hand of the priest, laid on the altar, burned)
  const qTk = qG(g, 0, 0, 0); qTk.visible = false;
  qTk.add(qmk(9311, b => { b.add(G.ico1, '#f0e6cc', [0, 0, 0], [.034, .02, .034], [0, 0, 0], .004); b.add(G.cyl6, '#e2b434', [0, .016, 0], [.022, .003, .022], [0, 0, 0], .001); }, false));
  const qTkF = qP(qTk, 9312, b => { [[0, 0, 0, .014, '#efe2a8'], [.014, 0, .006, .011, '#e0cf8c'], [-.012, .002, .008, .011, '#f5ebbc'], [.003, .01, -.008, .011, '#e8d89a']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .003)); }, false); qTkF.position.y = .022;
  const qTkG = qGlow(0, 0, 0, .16, '#ffe8b0');
  const qTkA = qmk(9313, b => { b.add(G.ico1, '#d8c8a0', [0, 0, 0], [.036, .02, .036], [0, 0, 0], .004); b.add(G.ico0, '#e8d890', [0, .016, 0], [.018, .012, .018], [0, 0, 0], .003); }, false); qTkA.position.set(qAX, qALtop + .014, qAZ); qTkA.visible = false; g.add(qTkA);
  const qTkE = qmk(9314, b => { b.add(G.ico1, '#4a3a2c', [0, 0, 0], [.03, .014, .03], [0, 0, 0], .004); }, false); qTkE.position.set(qAX, qALtop + .008, qAZ); qTkE.visible = false; g.add(qTkE);
  const qFSp = [0, 1, 2, 3, 4, 5, 6, 7].map(k => { const m = qmk(9330 + k, b => b.add(G.ico0, k % 2 ? '#f6e6a0' : '#ffd878', [0, 0, 0], [.009, .009, .009], [0, 0, 0], .001), false); m.visible = false; g.add(m); return m; });
  // the oven, the griddle and the pan (2:4-7) in a row east of the altar: the clay oven with its mouth to the camera, the iron griddle on stones, the shallow pan on stones; embers under each
  const qOvY = hC(qOVp[0], qOVp[1]), qGrY = hC(qGRp[0], qGRp[1]), qPnY = hC(qPNp[0], qPNp[1]);
  const qOvM = qmk(9315, b => { b.add(G.ico1, '#b8784a', [0, .06, 0], [.17, .15, .16], [0, 0, 0], .012); b.add(G.ico0, '#a8683c', [.08, .03, .09], [.07, .05, .06], [0, 0, 0], .01); b.add(G.ico0, '#a8683c', [-.09, .03, .08], [.07, .05, .06], [0, 0, 0], .01);
    b.box('#2a1a10', [0, .07, .14], [.1, .085, .05], [0, 0, 0], .003); b.box('#8a5a34', [0, .12, .15], [.13, .018, .06], [0, 0, 0], .003); b.box('#7a5028', [0, .026, .15], [.12, .014, .06], [0, 0, 0], .003); });
  qOvM.position.set(qOVp[0], qOvY, qOVp[1]); qOvM.visible = false; g.add(qOvM);
  const qGrM = qmk(9316, b => { for (const [x, z] of [[-.07, -.05], [.07, -.05], [0, .08]]) b.add(G.ico0, '#8a8478', [x, .03, z], [.045, .035, .045], [x * 30, 1, 0], .01);
    b.add(G.cyl6, '#4a4a50', [0, .06, 0], [.115, .01, .115], [0, 0, 0], .004); b.add(G.cyl6, '#5a5a62', [0, .07, 0], [.1, .004, .1], [0, 0, 0], .002); b.box('#3a3028', [.15, .075, .02], [.1, .014, .014], [0, 0, 0], .002); });
  qGrM.position.set(qGRp[0], qGrY, qGRp[1]); qGrM.visible = false; g.add(qGrM);
  const qPnM = qmk(9317, b => { for (const [x, z] of [[-.07, -.04], [.07, -.04], [0, .075]]) b.add(G.ico0, '#8a8478', [x, .028, z], [.04, .032, .04], [x * 30, 1, 0], .01);
    b.add(G.cylT, '#5a4a40', [0, .092, 0], [.1, .036, .1], [Math.PI, 0, 0], .004); b.add(G.cyl6, '#d8a830', [0, .086, 0], [.082, .004, .082], [0, 0, 0], .002); b.box('#4a3a30', [.15, .075, 0], [.1, .014, .016], [0, 0, 0], .002); });
  qPnM.position.set(qPNp[0], qPnY, qPNp[1]); qPnM.visible = false; g.add(qPnM);
  const qMoM = qmk(9318, b => { b.add(G.cylT, '#a8a090', [0, .1, 0], [.085, .1, .085], [Math.PI, 0, 0], .004); b.add(G.cyl6, '#6a645a', [0, .092, 0], [.07, .01, .07], [0, 0, 0], .002); b.add(G.cyl6, '#8a8478', [0, 0, 0], [.05, .02, .05], [0, 0, 0], .003); });
  qMoM.position.set(qPNp[0], qPnY, qPNp[1]); qMoM.visible = false; g.add(qMoM);
  const qMoG = qP(qMoM, 9319, b => { b.add(G.ico1, '#e0c070', [0, 0, 0], [.05, .016, .05], [0, 0, 0], .006); b.add(G.ico0, '#d8b45c', [.02, .008, .01], [.02, .01, .02], [0, 0, 0], .004); }, false); qMoG.position.y = .098;
  const qMoFr = qP(qMoM, 9320, b => { [[0, 0, 0, .014, '#efe2a8'], [.016, 0, .008, .011, '#e0cf8c'], [-.014, 0, .01, .011, '#f5ebbc'], [.004, .01, -.008, .012, '#e8d89a']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s, s * .8, s], [x * 30, y * 30, 0], .003)); }, false); qMoFr.position.y = .112;
  const qPst = qmk(9321, b => { b.add(G.cyl6, '#8a6a3a', [0, 0, 0], [.014, .2, .014], [0, 0, 0], .003); b.add(G.ico0, '#7a5a30', [0, .005, 0], [.026, .026, .026], [0, 0, 0], .002); }, false); qPst.visible = false; g.add(qPst);
  const qOvGl = qGlow(qOVp[0], qOvY + .075, qOVp[1] + .15, .34, '#ff8a40'), qGrGl = qGlow(qGRp[0], qGrY + .035, qGRp[1], .3, '#ff9a50'), qPnGl = qGlow(qPNp[0], qPnY + .03, qPNp[1], .28, '#ff9a50');
  // the flat loaves (2:4-5): seven discs: the oven, the griddle, the pan, and four on the board
  const qLf = [0, 1, 2, 3, 4, 5, 6].map(k => { const m = qmk(9340 + k, b => { b.add(G.cyl6, k % 2 ? '#d9b878' : '#d2ac6c', [0, 0, 0], [.056, .008, .056], [0, k, 0], .008); b.add(G.cyl6, '#c08c48', [0, .008, 0], [.044, .003, .044], [0, k * 2, 0], .005);
    b.add(G.ico0, '#b27c3a', [.018, .01, .01], [.01, .004, .01], [0, 0, 0], .002); b.add(G.ico0, '#b27c3a', [-.016, .01, -.012], [.009, .004, .009], [0, 0, 0], .002); }, false); m.visible = false; g.add(m); return m; });
  // the leaven (2:11): a bowl of risen dough; the honey: a jar with a golden drip; set aside at the east end of the board
  const qLev = qG(g, 0, 0, 0); qLev.visible = false;
  qLev.add(qmk(9322, b => { b.add(G.cylT, '#c9a878', [0, .06, 0], [.075, .06, .075], [Math.PI, 0, 0], .004); b.add(G.ico1, '#efe6d0', [0, .066, 0], [.074, .056, .074], [0, 0, 0], .006); b.add(G.ico0, '#e8dcc0', [.03, .1, .01], [.02, .016, .02], [0, 0, 0], .003); b.add(G.ico0, '#e8dcc0', [-.026, .098, -.018], [.018, .014, .018], [0, 0, 0], .003); }));
  const qHny = qG(g, 0, 0, 0); qHny.visible = false;
  qHny.add(qmk(9323, b => { b.add(G.cylT, '#b8702e', [0, 0, 0], [.05, .1, .05], [0, 0, 0], .008); b.add(G.cyl6, '#c8903a', [0, .1, 0], [.03, .022, .03], [0, 0, 0], .004); b.add(G.ico0, '#e0a020', [.026, .06, .03], [.012, .02, .008], [0, 0, 0], .002); b.add(G.cyl6, '#e0a020', [0, .124, 0], [.026, .004, .026], [0, 0, 0], .001); }));
  // the salt (2:13): a small stone dish with a white heap, the grains that fall
  const qSa = qG(g, 0, 0, 0); qSa.visible = false;
  qSa.add(qmk(9324, b => { b.add(G.cyl6, '#a8a090', [0, 0, 0], [.05, .014, .05], [0, 0, 0], .003); [[0, 0, 0, .03], [.02, 0, .01, .02], [-.016, 0, .012, .018], [.002, .014, -.01, .02]].forEach(([x, y, z, s]) => b.add(G.ico0, '#f6f7fb', [x, .02 + y, z], [s, s * .75, s], [x * 30, 0, 0], .004)); }));
  const qSG = [0, 1, 2, 3, 4, 5, 6, 7].map(k => { const m = qmk(9350 + k, b => b.add(G.ico0, '#ffffff', [0, 0, 0], [.006, .006, .006], [0, 0, 0], .001), false); m.visible = false; g.add(m); return m; });
  // the new grain (2:14): the sheaf standing east of the altar, the sheaf in the arms of the man, the ears on the griddle (fresh, then roasted), the smoke of the roasting
  const mkSheaf = sd => { const gr = new THREE.Group(), r = rng(sd), b = new GB(r);
    for (let k = 0; k < 15; k++) { const a = k * 2.4 + r() * .5, rr = .018 + .02 * r(), lean = .12 + .1 * r(), x = Math.cos(a) * rr, z = Math.sin(a) * rr, h = .3 + .08 * r();
      b.box(k % 2 ? '#d8b050' : '#c9a040', [x * 1.3, h / 2, z * 1.3], [.007, h, .007], [Math.sin(a) * lean, 0, -Math.cos(a) * lean], .004);
      b.add(G.ico0, k % 3 ? '#e0c068' : '#d4a850', [x * 2 + Math.cos(a) * lean * h * .8, h + .006, z * 2 + Math.sin(a) * lean * h * .8], [.011, .03, .011], [0, 0, 0], .005); }
    b.box('#8a6a3a', [0, .13, 0], [.06, .018, .06], [0, 0, 0], .002); b.add(G.ico0, '#c9a040', [0, .02, 0], [.04, .03, .04], [0, 0, 0], .004);
    gr.add(new THREE.Mesh(b.build(), lam)); gr.visible = false; g.add(gr); return gr; };
  const qSheaf = mkSheaf(9360); qSheaf.position.set(qSHp[0], hC(qSHp[0], qSHp[1]), qSHp[1]); qSheaf.rotation.z = .1;
  const qSheaf2 = mkSheaf(9361);
  const mkEars = (sd, c1, c2) => { const gr = new THREE.Group(), r = rng(sd), b = new GB(r); for (let k = 0; k < 6; k++) { const x = -.07 + .028 * k + .004 * r(), z = -.03 + .02 * (k % 3), a = .3 * (r() - .5);
      b.box('#c9a040', [x, 0, z], [.006, .006, .09], [0, a, 0], .003); b.add(G.ico0, k % 2 ? c1 : c2, [x, .004, z - .03], [.011, .008, .032], [0, a, 0], .004); }
    gr.add(new THREE.Mesh(b.build(), lam)); gr.visible = false; g.add(gr); return gr; };
  const qEaF = mkEars(9362, '#e0c068', '#d4b050'), qEaR = mkEars(9363, '#a8742a', '#98642a');
  qEaF.position.set(qGRp[0], qGrY + .082, qGRp[1]); qEaR.position.copy(qEaF.position);
  const qGS = Array.from({ length: 9 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#d8d0c4', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 9, a: k * 2.39 }; });
  const qHoly = qGlow(0, 0, 0, .5, '#fff0c8');
  // the flames of the altar (the fire is kept: 6:9-13 is told later): seven tongues, the glow, the pool of light, the smoke
  const qWood = qmk(9201, b => { const cols = ['#7a5a38', '#6a4a2c', '#8a6a42', '#5e4228'];
    for (let i = 0; i < 4; i++) b.box(cols[i], [0, .018, -.105 + .07 * i], [.3, .034, .04], [0, 0, 0], .01);
    for (let i = 0; i < 3; i++) b.box(cols[(i + 1) % 4], [-.085 + .085 * i, .05, 0], [.04, .034, .27], [0, 0, 0], .01);
    for (let i = 0; i < 3; i++) b.box(cols[(i + 2) % 4], [0, .082, -.07 + .07 * i], [.26, .032, .038], [0, 0, 0], .01);
    b.box(cols[0], [.03, .112, 0], [.04, .03, .22], [0, .2, 0], .01); });
  qWood.position.set(qAX, qALtop, qAZ); qWood.visible = false; g.add(qWood);
  const qFA = new THREE.Group(); qFA.visible = false; qFA.position.set(qAX, qALtop + .1, qAZ); g.add(qFA);
  const qFT = [[-.09, 0, .05, '#ff8a30'], [.08, 0, .05, '#ff9a40'], [0, .02, .068, '#ffa848'], [-.04, .06, .05, '#ffc060'], [.05, .07, .045, '#ffc868'], [0, .13, .04, '#ffe090'], [0, .03, .036, '#fff0b0']].map(([x, y, s, c], k) => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.userData = { x, y, s, k }; qFA.add(m); return m; });
  const qAFg = [qGlow(qAX, qALtop + .2, qAZ, .8, '#ff9a50'), qGlow(qAX, qALtop + .3, qAZ, .52, '#ffd890'), qGlow(qAX, qALtop + .1, qAZ + .02, 1.5, '#ff8a40')];
  const qAPool = pool(1.5, '#ff9a50', 0); qAPool.position.set(qAX, hC(qAX, qAZ) + .01, qAZ); qAPool.visible = false; g.add(qAPool);
  const qSmP = Array.from({ length: 22 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e0d2c0', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 22, a: k * 2.39 }; });
  const qAcc = qGlow(0, 0, 0, .5, '#ffe090');
  // the fire (the altar) and the glory (the tent) share one light: gold at the door of the tent before the token is burned, orange at the altar after it
  const qK1 = t => ON(t, 17.6, 18.5, 21.0, 25.0), qK2 = t => smooth(54.6, 55.8, t);                  // the first token portion on the altar (2:2) and the token portion of the new grain (2:16)
  const qFire = t => Math.min(1, .3 + .22 * qK1(t) + .36 * qK2(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo92 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets of the earlier episodes)
    const fl = qFl(t), fk = qFire(t), bf = .3 * qK1(t) + .6 * ON(t, 54.7, 55.6, 58.5, 62.0);
    // ---- the dwelling stands finished (Exodus 40:33) with its furnishings
    qFloor.visible = true; qFloor.scale.set(1, 1, 1); [qWallB, qWallW, qWallE].forEach(o => { o.visible = true; o.scale.y = 1; }); qRf.visible = true; qRf.scale.z = 1; qVP.visible = true; qVP.scale.y = 1; qVl.visible = true; qVl.scale.y = 1;
    qArk.visible = true; qArk.scale.setScalar(qAS); qLid.position.set(0, 0, 0); qTab.visible = false; qSet(qAkGl, .2 * fl);
    qTb.visible = true; qTb.scale.setScalar(1.5); qBrd.forEach(o => { o.m.visible = true; });
    qLp.visible = true; qLp.scale.setScalar(qLS); qFlm.forEach((o, k) => { o.m.visible = true; o.m.scale.set(1 + .12 * Math.sin(t * 17 + k * 2), 1 + .25 * Math.sin(t * 13 + k), 1); qSet(o.gl, .5 + .2 * Math.sin(t * 15 + k * 1.7)); }); qSet(qLmGl, .5 * fl);
    qIn.visible = true; qIn.scale.setScalar(qInS);
    qSmk.forEach((o, k) => { const q = ((t * .45 + o.ph) % 1 + 1) % 1, y = qB + .012 + (.17 + .3 * q) * qInS * .9; o.m.visible = true; o.m.position.set(qINp[0] + o.dx + .04 * q * Math.sin(k * 1.9 + t), y, qINp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .034 * q); o.m.material.opacity = .5 * Math.sin(Math.PI * q); });
    qSet(qInGl, .32 * fl);
    qAl.visible = true; qAl.scale.setScalar(qALS); qBs.visible = true; qBs.scale.setScalar(qBSS); qWt.visible = true; qWt.position.y = .107; qWt.scale.set(1, 1, 1);
    qSet(qBsGl, .12 * fl); qSet(qDwGl, (.3 + .5 * ON(t, .6, 1.2, 4.4, 5.6)) * fl);
    // ---- the wood and the fire of the altar (kept burning from the earlier offerings), the flames, the glow and the light of the fire
    { qWood.visible = true; qWood.scale.set(1, 1, 1); qFA.visible = fk > .01; const h = (.35 + .65 * fk) * (1 + .45 * bf);
      qFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * h * f2 * (d.y > .1 ? .8 : 1);
        m.scale.set(d.s * f1 * qn(fk), qn(sy * fk), d.s * f1 * qn(fk)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * fk * .8, k % 2 ? .04 : -.03); });
      qAFg.forEach((sp, k) => qSet(sp, fk * (.32 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .45 : 1) * (1 + .3 * bf)));
      qAPool.visible = fk > .01; qAPool.material.opacity = .3 * fk * fl * (1 + .3 * bf);
      qSet(qAlGl, (.1 + .35 * fk) * fl); }
    // ---- the smoke: a thin thread from the altar all through, thicker after each token portion; it rises to the cloud over the tent
    { const ks = .3 + .3 * qK1(t) + .45 * qK2(t), y0 = qALtop + .1, y1 = qB + qHT + .09, z0 = qAZ - .02, z1 = qDW.front - .1;
      qSmP.forEach((o, k) => { const q = qSmkP(t, k), e = .65 * q + .35 * q * q * (3 - 2 * q), sw = .05 * Math.sin(o.a + t * .7 + q * 4) * (.3 + q); o.m.visible = ks > .02;
        o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e)); o.m.scale.setScalar(.03 + .05 * q * (1 + ks)); o.m.material.opacity = .62 * ks * Math.sin(Math.PI * q); }); }
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at "the LORD told Moses" (2:1), at the token portion (2:2) and in the last picture (2:16)
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 17.4, 18.6, 21.0, 23.0) + .6 * ON(t, 54.8, 56.5, 63, 64) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) at first, the fire (orange at the altar) after the token portions
      const kf = Math.max(qK1(t), qK2(t)); fireL.color.setRGB(1, .55 + .3 * (1 - kf), .22 + .33 * (1 - kf)); fireL.position.set(qAX, qALtop + .5, qAZ + .1);
      fireL.intensity = (.55 * fk + 1.2 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * (1 - kf) * .5; }
  };
