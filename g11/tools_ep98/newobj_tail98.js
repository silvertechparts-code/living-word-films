  // ---------------- Leviticus 8 (NRSV-CE 8:1-36): the LORD tells Moses to gather the community at the tent of meeting and to bring Aaron and his sons, their garments, the anointing oil, a bull, two rams and a basket of bread (8:1-3); Moses washes Aaron and his sons with water (8:6);
  // he puts on Aaron the tunic, the sash, the robe, the ephod and the breastpiece (8:7-8), sets the turban on his head with the gold plate in front (8:9), anoints the dwelling and all that is in it (8:10-11) and pours the anointing oil on Aaron's head (8:12); he clothes Aaron's sons in tunics, sashes and headbands (8:13);
  // the offerings are made and with blood from the ram of ordination Moses touches Aaron's right ear, right thumb and right big toe (8:14-24); he sprinkles Aaron, his sons and their garments with the anointing oil and blood (8:30); they stay at the entrance of the tent of meeting for seven days and do all the LORD commanded (8:33-36).
  // Cinematic interpretation (Scripture gives none of the pictures): who stands where, the cloth with the garments, the jars, the thread of water and of oil, the glow, the marks, the drops, the seven lights; no animal is killed and no blood is poured in the picture, the marks and the drops are small and restrained.
  const qAX = qALp[0], qAZ = qALp[1], qALtop = qALy + .1 * qALS + .004;                                // the top of the altar of burnt offering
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
  // the bowls of the blood (3:2, 3:8, 3:13), one for each of Aaron's sons; the drops that go against the altar and the stains that stay on its four sides
  const qBw3 = [0, 1, 2].map(k => { const m = qmk(9204 + k, b => { b.add(G.cylT, qBR, [0, 0, 0], [.05, .03, .05], [0, 0, 0], .01); b.add(G.cyl6, '#7a2a24', [0, .029, 0], [.043, .004, .043], [0, 0, 0], .005); b.add(G.cyl6, qBRH, [0, -.016, 0], [.026, .008, .026], [0, 0, 0], .005); }, false); m.visible = false; g.add(m); return m; });
  const qDrp = Array.from({ length: 28 }, (_, k) => { const m = qmk(9230 + k, b => b.add(G.ico0, '#7a1e1a', [0, 0, 0], [.012, .012, .012], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  const qSt = [[-.178, 0, 0], [.178, 0, 0], [0, -.178, Math.PI / 2], [0, .178, Math.PI / 2]].map(([dx, dz, ry], k) => { const m = qmk(9400 + k, b => { b.box('#5e1612', [0, 0, 0], [.006, .07, .11], [0, 0, 0], .004); b.box('#6a1c16', [0, -.058, -.03], [.006, .05, .025], [0, 0, 0], .003); b.box('#6a1c16', [0, -.045, .035], [.006, .04, .02], [0, 0, 0], .003); b.box('#7a2a22', [0, .03, .04], [.007, .025, .04], [0, 0, 0], .003); }, false);
    m.position.set(qAX + dx, qALy + .11, qAZ + dz); m.rotation.y = ry; m.visible = false; g.add(m); return m; });
  // the platter of Aaron's first son with the fat around the inner parts and the kidneys (3:3-4); the same platter carries the fat of the lamb (3:9) and of the goat (3:14)
  const qPl = qG(g, 0, 0, 0); qPl.visible = false;
  qPl.add(qmk(9410, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.075, .014, .075], [0, 0, 0], .004); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.062, .005, .062], [0, 0, 0], .003); }, false));
  const qPFt = qP(qPl, 9411, b => { [[-.03, .026, .01, .026, '#f2e6c2'], [.025, .028, -.015, .03, '#ece0b8'], [0, .036, .03, .024, '#f4eac8'], [-.01, .034, -.03, .022, '#e8dcb0'], [.04, .024, .03, .02, '#f0e4bc']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.3, s * .8, s * 1.1], [x * 20, 0, 0], .008)); }, false);
  const qPKd = qP(qPl, 9412, b => { [[-.048, .026, -.012, .018, '#6a2622'], [.048, .026, .012, .018, '#5e2020']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.5, s * .9, s * 1.0], [0, x * 30, 0], .006)); }, false);
  // the fat and the kidneys laid on the wood of the altar (3:5, 3:11, 3:16): three times
  const qAFp = [0, 1, 2].map(k => { const m = qmk(9420 + k, b => { [[-.07, 0, .03, .045, '#f0e2b4'], [.05, .005, -.04, .05, '#e8d8a4'], [0, .02, .05, .04, '#f4e8c0'], [-.03, .03, -.05, .042, '#ecdcae'], [.06, .035, .035, .036, '#f0e0b0']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.3, s * .8, s * 1.1], [x * 20, 0, 0], .015));
      [[-.02, .01, -.02, .026, '#6a2622'], [.035, .012, .02, .026, '#5a1e1c']].forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.5, s * .9, s * 1.0], [0, x * 30, 0], .01)); }, false);
    m.position.set(qAX + (k - 1) * .02, qALtop + .15 + .012 * k, qAZ + (k === 1 ? -.02 : .015)); m.visible = false; g.add(m); return m; });
  // the ropes of the calf, the lamb and the goat
  const qRope = [9220, 9221, 9222].map(sd => { const m = qmk(sd, b => b.box('#a8884e', [0, .5, 0], [.008, 1, .008], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  // the props of Leviticus 8: the cloth with the garments, the garments put on Aaron and his sons, the jars and the threads of water and of oil, the glow of the anointing, the basket of bread, the marks of the ordination offering, the drops, the seven lights
  const qGEM = [['#b8362e', '#d8c04a', '#3a8a4a'], ['#3aa0a8', '#2a4a9a', '#e8e4dc'], ['#d8782a', '#8a6aa0', '#7a3a9a'], ['#3a9a8a', '#2e2a34', '#a8483a']];
  // the garments of the priests as they are put on (8:7-9, 8:13): Aaron: tunic, sash, robe, ephod, breastpiece, turban, gold plate; a son: tunic, sash, headband. TM = the start of each piece
  const qDress = (fig, kind, k, TM) => { const out = []; const add = (sd, f, t) => { const m = qmk(sd, f, false); const gr = new THREE.Group(); gr.add(m); gr.visible = false; fig.group.add(gr); out.push({ gr, t }); };
    if (kind === 'aaron') {
      add(9800, b => { b.add(G.cylT, qLIN, [0, 0, 0], [.222, .66, .222], [0, 0, 0], .01); b.add(G.cyl6, qGD, [0, 0, 0], [.226, .016, .226], [0, 0, 0], .005); }, TM[0]);
      add(9801, b => { b.add(G.cyl6, qSC, [0, .46, 0], [.192, .024, .192], [0, 0, 0], .004); b.add(G.cyl6, qBL, [0, .484, 0], [.194, .024, .194], [0, 0, 0], .004); b.add(G.cyl6, qPU, [0, .508, 0], [.192, .024, .192], [0, 0, 0], .004); b.box(qSC, [.05, .32, .19], [.05, .2, .012], [0, 0, 0], .004); b.box(qBL, [.0, .32, .192], [.05, .2, .012], [0, 0, 0], .004); }, TM[1]);
      add(9802, b => { b.add(G.cylT, qBL, [0, 0, 0], [.236, .6, .236], [0, 0, 0], .01); b.add(G.cyl6, qGD, [0, 0, 0], [.24, .016, .24], [0, 0, 0], .005); b.add(G.cyl6, qGD, [0, .06, 0], [.232, .008, .232], [0, 0, 0], .004); for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; b.add(G.ico0, qGH, [Math.sin(a) * .234, .035, Math.cos(a) * .234], [.014, .014, .014], [0, 0, 0], .004); } }, TM[2]);
      add(9803, b => { b.box(qBL, [0, .66, .165], [.29, .34, .05], [0, 0, 0], .01); for (const sx of [-1, 1]) { b.box(qGD, [sx * .11, .86, .03], [.05, .12, .22], [0, 0, 0], .01); b.add(G.ico0, '#2e2a36', [sx * .15, .93, .06], [.034, .034, .034], [0, 0, 0], .01); b.add(G.cyl6, qGH, [sx * .15, .93, .06], [.038, .01, .038], [Math.PI / 2, 0, 0], .005); } b.box(qGH, [0, .49, .17], [.3, .035, .06], [0, 0, 0], .01); }, TM[3]);
      add(9804, b => { b.box(qGM, [0, .73, .2], [.21, .19, .022], [0, 0, 0], .01); b.box(qGH, [0, .73, .212], [.2, .18, .008], [0, 0, 0], .01); qGEM.forEach((row, r) => row.forEach((col, c) => b.add(G.ico0, col, [-.058 + .058 * c, .79 - .045 * r, .222], [.018, .018, .012], [0, 0, 0], .02))); }, TM[4]);
      add(9805, b => { b.add(G.cyl6, qLIN, [0, 1.025, 0], [.128, .09, .128], [0, 0, 0], .01); b.add(G.ico1, qLIND, [0, 1.11, -.004], [.116, .062, .116], [0, .5, 0], .01); b.add(G.cyl6, qBL, [0, 1.035, 0], [.131, .02, .131], [0, 0, 0], .005); }, TM[5]);
      add(9806, b => { b.box(qGM, [0, 1.065, .128], [.075, .04, .014], [0, 0, 0], .01); b.box(qGH, [0, 1.065, .136], [.066, .03, .006], [0, 0, 0], .004); }, TM[6]);
    } else {
      add(9810 + k, b => { b.add(G.cylT, '#f8f0dc', [0, 0, 0], [.222, .66, .222], [0, 0, 0], .01); b.add(G.cyl6, qGD, [0, 0, 0], [.226, .016, .226], [0, 0, 0], .005); b.add(G.cyl6, qGD, [0, .64, 0], [.14, .012, .14], [0, 0, 0], .004); }, TM[0] + .26 * k);
      add(9812 + k, b => { b.add(G.cyl6, [qBL, qPU, qSC][k], [0, .47, 0], [.192, .04, .192], [0, 0, 0], .005); b.add(G.cyl6, qGD, [0, .51, 0], [.194, .008, .194], [0, 0, 0], .003); b.box([qBL, qPU, qSC][k], [.04, .32, .19], [.05, .2, .012], [0, 0, 0], .004); }, TM[1] + .26 * k);
      add(9814 + k, b => { b.add(G.cyl6, qLIN, [0, 1.05, 0], [.12, .07, .12], [0, 0, 0], .01); b.add(G.cyl6, [qBL, qPU, qSC][k], [0, 1.06, 0], [.123, .016, .123], [0, 0, 0], .004); }, TM[2] + .26 * k);
    }
    return out; };
  // the cloth with the garments laid out in the first light (8:2): robe, ephod, breastpiece with its twelve gems, turban with the gold plate, Aaron's tunic and sash, the tunics, sashes and headbands of the sons
  const qClo = qmk(9780, b => { b.box('#b8a888', [0, -.0125, 0], [.8, .035, .5], [0, 0, 0], .003); const c = '#b0583a'; b.box(c, [0, .0062, .215], [.8, .002, .036], [0, 0, 0], .001); b.box(c, [0, .0062, -.215], [.8, .002, .036], [0, 0, 0], .001); b.box(c, [.372, .0062, 0], [.036, .002, .5], [0, 0, 0], .001); b.box(c, [-.372, .0062, 0], [.036, .002, .5], [0, 0, 0], .001); }, false); qClo.visible = false; g.add(qClo);
  const qGBp = qG(g, 0, 0, 0); qGBp.visible = true;
  // [mesh, x, z, the time it is taken from the cloth] (the list order is the order of the dressing)
  const qGBi = [
    [qP(qGBp, 9820, b => { b.box(qLIN, [0, .011, 0], [.17, .022, .13], [0, .1, 0], .004); b.box(qLIND, [0, .023, 0], [.16, .004, .12], [0, .1, 0], .002); b.box(qGD, [0, .016, .066], [.17, .01, .008], [0, .1, 0], .002); }, false), -.27, .1, null],
    [qP(qGBp, 9821, b => { b.add(G.cyl6, qSC, [0, .0, 0], [.05, .012, .05], [0, 0, 0], .003); b.add(G.cyl6, qBL, [0, .012, 0], [.046, .012, .046], [0, 0, 0], .003); b.add(G.cyl6, qPU, [0, .024, 0], [.04, .012, .04], [0, 0, 0], .003); b.add(G.cyl6, qGD, [0, .036, 0], [.034, .006, .034], [0, 0, 0], .002); }, false), -.1, .15, null],
    [qP(qGBp, 9822, b => { b.box(qBL, [0, .014, 0], [.2, .028, .14], [0, -.15, 0], .004); b.box(qGD, [0, .03, 0], [.2, .006, .02], [0, -.15, 0], .002); b.box(qGH, [0, .029, .06], [.2, .008, .01], [0, -.15, 0], .002); }, false), -.25, -.1, null],
    [qP(qGBp, 9823, b => { b.box(qBL, [0, .011, 0], [.15, .022, .13], [0, .15, 0], .004); b.box(qGD, [-.05, .025, 0], [.03, .01, .1], [0, .15, 0], .002); b.box(qGD, [.05, .025, 0], [.03, .01, .1], [0, .15, 0], .002); b.add(G.ico0, '#2e2a36', [-.055, .032, 0], [.014, .014, .014], [0, 0, 0], .002); b.add(G.ico0, '#2e2a36', [.055, .032, 0], [.014, .014, .014], [0, 0, 0], .002); b.box(qGH, [0, .023, .05], [.15, .008, .014], [0, .15, 0], .002); }, false), -.04, -.12, null],
    [qP(qGBp, 9824, b => { b.box(qGM, [0, .007, 0], [.14, .014, .14], [0, .1, 0], .003); b.box(qGH, [0, .015, 0], [.13, .004, .13], [0, .1, 0], .002); qGEM.forEach((row, r) => row.forEach((col, c) => b.add(G.ico0, col, [-.045 + .045 * c, .02, -.052 + .035 * r], [.014, .008, .014], [0, 0, 0], .008))); }, false), .08, .04, null],
    [qP(qGBp, 9825, b => { b.add(G.cyl6, qLIN, [0, 0, 0], [.065, .05, .065], [0, 0, 0], .005); b.add(G.cyl6, qLIND, [0, .05, 0], [.052, .02, .052], [0, .5, 0], .005); b.add(G.cyl6, qBL, [0, .005, 0], [.067, .01, .067], [0, 0, 0], .003); b.box(qGM, [0, .03, .062], [.05, .022, .006], [0, 0, 0], .003); }, false), .27, .06, null],
    [qP(qGBp, 9826, b => { b.box(qLIN, [0, .011, 0], [.12, .022, .1], [0, -.2, 0], .004); b.box(qGD, [0, .017, .05], [.12, .008, .008], [0, -.2, 0], .002); }, false), .2, -.14, 'tuA'],
    [qP(qGBp, 9827, b => { b.box(qLIN, [0, .011, 0], [.12, .022, .1], [0, .2, 0], .004); b.box(qGD, [0, .017, .05], [.12, .008, .008], [0, .2, 0], .002); }, false), .31, -.1, 'tuB'],
    [qP(qGBp, 9828, b => { b.add(G.cyl6, qPU, [0, 0, 0], [.04, .016, .04], [0, 0, 0], .003); b.add(G.cyl6, qGD, [0, .016, 0], [.034, .006, .034], [0, 0, 0], .002); }, false), .33, .02, 'saA'],
    [qP(qGBp, 9829, b => { b.add(G.cyl6, qSC, [0, 0, 0], [.04, .016, .04], [0, 0, 0], .003); b.add(G.cyl6, qGD, [0, .016, 0], [.034, .006, .034], [0, 0, 0], .002); }, false), .27, .15, 'saB'],
    [qP(qGBp, 9830, b => { b.add(G.cyl6, qLIN, [0, 0, 0], [.05, .026, .05], [0, 0, 0], .004); b.add(G.cyl6, qPU, [0, .026, 0], [.052, .008, .052], [0, 0, 0], .002); }, false), .12, .14, 'caA'],
    [qP(qGBp, 9831, b => { b.add(G.cyl6, qLIN, [0, 0, 0], [.05, .026, .05], [0, 0, 0], .004); b.add(G.cyl6, qSC, [0, .026, 0], [.052, .008, .052], [0, 0, 0], .002); }, false), .0, .17, 'caB']];
  const qGBg = qGlow(0, 0, 0, .3, '#ffe4a8');      // the glint on the gems of the breastpiece in the first light
  // the jar of water (8:6) and its thread, the jar of oil (8:10-12) and its thread, the glow of the anointing that runs over the dwelling, the altar and the basin, the glows over the heads
  const qWJ = qmk(9840, b => { b.add(G.cylT, '#7a8a8e', [0, 0, 0], [.024, .06, .024], [0, 0, 0], .008); b.add(G.cyl6, '#5e6e72', [0, .06, 0], [.012, .02, .012], [0, 0, 0], .004); b.box('#5e6e72', [.013, .075, 0], [.016, .005, .007], [0, 0, 0], .002); }, false); qWJ.visible = false; g.add(qWJ);
  const qWS = qmk(9841, b => b.box('#a8d8ee', [0, .5, 0], [.0045, 1, .0045], [0, 0, 0], .0008), false); qWS.visible = false; g.add(qWS);
  const qOil = qmk(9791, b => { b.add(G.cylT, '#a8723a', [0, 0, 0], [.022, .056, .022], [0, 0, 0], .008); b.add(G.cyl6, '#8a5a2c', [0, .056, 0], [.011, .018, .011], [0, 0, 0], .004); b.box('#8a5a2c', [.012, .07, 0], [.016, .005, .007], [0, 0, 0], .002); }, false); qOil.visible = false; g.add(qOil);
  const qOS = qmk(9792, b => b.box('#f2d878', [0, .5, 0], [.0045, 1, .0045], [0, 0, 0], .0008), false); qOS.visible = false; g.add(qOS);
  const qOilGl = qGlow(0, 0, 0, .22, '#ffe090'), qOilGl2 = qGlow(0, 0, 0, .34, '#ffe090');
  const qHd = [0, 1, 2, 3].map(() => qGlow(0, 0, 0, .2, '#ffe090'));
  // the basket of bread (8:2): flat loaves in a basket
  const qTr = qG(g, 0, 0, 0); qTr.visible = false; qTr.add(qmk(9795, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.11, .02, .11], [0, 0, 0], .008); b.add(G.cyl6, '#a8824a', [0, .018, 0], [.1, .004, .1], [0, 0, 0], .004); }, false));
  [[-.04, .02, -.03], [.045, .02, -.025], [0, .02, .045], [-.05, .02, .042], [.05, .02, .04], [.002, .036, -.002]].forEach(([x, y, z], k) => { const m = qP(qTr, 9796 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .008, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c09858', [0, .008, 0], [.026, .002, .026], [0, 0, 0], .006); }, false); m.position.set(x, y, z); m.visible = true; });
  // the bowl in the hand of Moses (8:23-24) and the small marks (the right ear, the right thumb, the right big toe): small, dark red, restrained
  const qBw = qmk(9850, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.03, .018, .03], [0, 0, 0], .005); b.add(G.cyl6, '#7a2822', [0, .017, 0], [.027, .003, .027], [0, 0, 0], .002); }, false); qBw.visible = false; g.add(qBw);
  const mkMark = (par, x, y, z, r) => { const m = qmk(9860 + par.id % 7, b => b.add(G.ico0, '#a32a24', [0, 0, 0], [r, r, r], [0, 0, 0], .01), false); m.position.set(x, y, z); m.visible = false; par.add(m); return m; };
  // the drops of the sprinkling (8:30): ten small drops, oil and blood
  const qDr8 = Array.from({ length: 10 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k % 3 === 2 ? '#a32a24' : '#f2d878', toneMapped: false })); m.visible = false; g.add(m); return m; });
  // the seven lights of the seven days (8:33-35): small gold lights in an arc before the entrance, lit one by one
  const qDays = Array.from({ length: 7 }, (_, k) => { const m = qmk(9870 + k, b => { b.add(G.cyl6, '#8a867a', [0, 0, 0], [.03, .014, .03], [0, 0, 0], .006); b.add(G.cylT, '#efe6d0', [0, .014, 0], [.012, .024, .012], [0, 0, 0], .004); }, false); m.visible = false; g.add(m);
    const fl = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffc860', toneMapped: false })); fl.visible = false; g.add(fl); return { m, fl, gl: qGlow(0, 0, 0, .26, '#ffd890') }; });
  // the glow (the altar) and the glory (the tent) share one light: gold at the door of the tent, orange at the altar while the offerings are made
  const qK1 = t => ON(t, 37.6, 38.2, 40.0, 41.2), qK2 = t => ON(t, 50.6, 51.2, 52.4, 53.4), qK3 = t => ON(t, 59.8, 60.3, 61.3, 62.4);   // the glow of the altar fire: when the offerings are made (8:14-21), at the sprinkling (8:30) and at the end (8:36)
  const qFire = t => Math.min(1, .3 + .24 * qK1(t) + .24 * qK2(t) + .24 * qK3(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo98 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets of the earlier episodes)
    const fl = qFl(t), fk = qFire(t), bf = .3 * (qK1(t) + qK2(t) + qK3(t));
    // ---- the dwelling stands finished (Exodus 40:33) with its furnishings
    qFloor.visible = true; qFloor.scale.set(1, 1, 1); [qWallB, qWallW, qWallE].forEach(o => { o.visible = true; o.scale.y = 1; }); qRf.visible = true; qRf.scale.z = 1; qVP.visible = true; qVP.scale.y = 1; qVl.visible = true; qVl.scale.y = 1;
    qArk.visible = true; qArk.scale.setScalar(qAS); qLid.position.set(0, 0, 0); qTab.visible = false; qSet(qAkGl, .2 * fl);
    qTb.visible = true; qTb.scale.setScalar(1.5); qBrd.forEach(o => { o.m.visible = true; });
    qLp.visible = true; qLp.scale.setScalar(qLS); qFlm.forEach((o, k) => { o.m.visible = true; o.m.scale.set(1 + .12 * Math.sin(t * 17 + k * 2), 1 + .25 * Math.sin(t * 13 + k), 1); qSet(o.gl, .5 + .2 * Math.sin(t * 15 + k * 1.7)); }); qSet(qLmGl, .5 * fl);
    qIn.visible = true; qIn.scale.setScalar(qInS);
    qSmk.forEach((o, k) => { const q = ((t * .45 + o.ph) % 1 + 1) % 1, y = qB + .012 + (.17 + .3 * q) * qInS * .9; o.m.visible = true; o.m.position.set(qINp[0] + o.dx + .04 * q * Math.sin(k * 1.9 + t), y, qINp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .034 * q); o.m.material.opacity = .5 * Math.sin(Math.PI * q); });
    qSet(qInGl, .32 * fl);
    qAl.visible = true; qAl.scale.setScalar(qALS); qBs.visible = true; qBs.scale.setScalar(qBSS); qWt.visible = true; qWt.position.y = .107; qWt.scale.set(1, 1, 1);
    qSet(qBsGl, (.12 + .5 * ON(t, 27.6, 27.95, 28.6, 29.1)) * fl); qSet(qDwGl, (.3 + .5 * ON(t, .6, 1.2, 2.4, 3.4) + .6 * ON(t, 25.6, 26.0, 27.3, 27.9)) * fl);
    // ---- the wood and the fire of the altar (kept burning from the earlier offerings), the flames, the glow and the light of the fire
    { qWood.visible = true; qWood.scale.set(1, 1, 1); qFA.visible = fk > .01; const h = (.35 + .65 * fk) * (1 + .45 * bf);
      qFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * h * f2 * (d.y > .1 ? .8 : 1);
        m.scale.set(d.s * f1 * qn(fk), qn(sy * fk), d.s * f1 * qn(fk)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * fk * .8, k % 2 ? .04 : -.03); });
      qAFg.forEach((sp, k) => qSet(sp, fk * (.32 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .45 : 1) * (1 + .3 * bf)));
      qAPool.visible = fk > .01; qAPool.material.opacity = .3 * fk * fl * (1 + .3 * bf);
      qSet(qAlGl, (.1 + .35 * fk + .55 * ON(t, 27.3, 27.6, 28.5, 29.0)) * fl); }
    // ---- (no fat is laid on the altar and no blood is shown in this chapter's story)
    { const SE = [[], [], [], []];   // (no blood is shown on the altar in this episode)
      qSt.forEach((m, k) => { const s = SE[k].reduce((a, e) => a + smooth(e, e + .4, t), 0); m.visible = s > .01; m.scale.set(1, qn((.5 + .42 * s) * (.6 + .4 * Math.min(1, s))), qn(.5 + .42 * s)); });
      [9999, 9999, 9999].forEach((tp, k) => { const m = qAFp[k], u = smooth(tp, tp + .45, t) * (1 - .4 * smooth(tp + 3, tp + 15, t)); m.visible = u > .01; m.scale.setScalar(qn(u * qPop(t, tp, .4))); }); }
    // ---- the smoke: a thin thread from the altar all through, thicker after each burning of the fat; it rises to the cloud over the tent
    { const ks = .3 + .25 * (qK1(t) + qK2(t) + qK3(t)), y0 = qALtop + .1, y1 = qB + qHT + .09, z0 = qAZ - .02, z1 = qDW.front - .1;
      qSmP.forEach((o, k) => { const q = qSmkP(t, k), e = .65 * q + .35 * q * q * (3 - 2 * q), sw = .05 * Math.sin(o.a + t * .7 + q * 4) * (.3 + q); o.m.visible = ks > .02;
        o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e)); o.m.scale.setScalar(.03 + .05 * q * (1 + ks)); o.m.material.opacity = .62 * ks * Math.sin(Math.PI * q); }); }
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at "the LORD told Moses" (8:1), at "to consecrate him" (8:12), at "consecrated them" (8:30) and in the last picture
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 2.4, 3.4) + .5 * ON(t, 31.3, 31.7, 32.8, 33.3) + .6 * ON(t, 52.3, 52.8, 53.9, 54.5) + .6 * ON(t, 60.5, 61.0, 62.0, 62.9) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.4, 3.3) + .8 * ON(t, 52.6, 53.0, 53.6, 54.2);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) at first, the fire (orange at the altar) after the burnings of the fat
      const kf = Math.max(qK1(t), qK2(t), qK3(t)); fireL.color.setRGB(1, .55 + .3 * (1 - kf), .22 + .33 * (1 - kf)); fireL.position.set(qAX, qALtop + .5, qAZ + .1);
      fireL.intensity = (.55 * fk + 1.2 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * (1 - kf) * .5; }
  };
