  // ---------------- Leviticus 10 (NRSV-CE 10:1-20): Nadab and Abihu, the sons of Aaron, each take a censer, put fire and incense on it and offer unholy fire before the LORD, which he had not commanded (10:1); fire comes out from the LORD and consumes them and they die before the LORD (10:2);
  // Moses tells Aaron what the LORD meant: among those who are near me I will be shown holy (10:3); Aaron is silent (10:3); the cousins of Aaron carry the bodies out of the camp (10:4-5); Aaron and his sons are not to show mourning, but the whole house of Israel may mourn (10:6);
  // the LORD speaks to Aaron: no wine or strong drink when you enter the tent of meeting, to tell the holy from the common and the clean from the unclean and to teach the Israelites all the laws the LORD has given through Moses (10:8-11); Moses questions how the sin offering was handled and accepts Aaron's answer (10:16-20).
  // Cinematic interpretation (Scripture gives none of the pictures): who stands where, the censers, the two lines of light from the tent (the fire), the cloth over the bodies (no body, no wound and no face of the LORD is shown), the walking; the places and the light are a picture, not a Bible quotation.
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
  // the props of Leviticus 9: the garments of Aaron and his sons (put on in Leviticus 8), the parts of the offerings on the altar, the fire from before the LORD (a light that runs from the door of the tent to the altar) with its flash and its sparks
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
  // the censers of Nadab and Abihu (10:1): a bronze pan hanging on a chain from the hand (the chain runs along the prop's +y: it hangs down when the prop is turned to point down), the coals, a glow and a thread of smoke
  const qCen = [0, 1].map(k => { const m = qmk(10001 + k, b => { b.box('#8a8272', [0, .06, 0], [.006, .12, .006], [0, 0, 0], .002); b.add(G.cylT, '#9a7438', [0, .125, 0], [.052, .03, .052], [0, 0, 0], .008); b.add(G.cyl6, '#ff7a28', [0, .122, 0], [.04, .008, .04], [0, 0, 0], .002); }, false); m.visible = false; g.add(m); return m; });
  const qCenG = [0, 1].map(() => qGlow(0, 0, 0, .34, '#ff9a50'));
  const qCS = Array.from({ length: 14 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e8e0d4', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, c: k & 1, ph: (k >> 1) / 7, a: k * 2.1 }; });
  const qNP = [[3.62, 9.52], [3.22, 9.62]], qBD = [[3.62, 9.44], [3.22, 9.54]], qCP = [[3.8, 9.6], [3.04, 9.7]];
  // the fire from before the LORD (10:2): two thin lines of light from the door of the tent, each with a head of light that runs to one of the two; a trail of glows, the flash on them, the sparks that rise
  const qFSb = [0, 1].map(() => { const geo = new THREE.BoxGeometry(.016, 1, .016); geo.translate(0, .5, 0); const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#fff0b8', transparent: true, opacity: 0, toneMapped: false })); m.visible = false; g.add(m); return m; });
  const qFSg = [0, 1].map(() => [0, 1, 2, 3, 4, 5].map(k => qGlow(0, 0, 0, .34 - .03 * k, k < 2 ? '#fff6d0' : '#ffd890')));
  const qFlA = [0, 1].map(() => qGlow(0, 0, 0, 1.1, '#ffe8b0'));
  const qSpk = Array.from({ length: 16 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k % 3 ? '#ffd070' : '#fff0b8', toneMapped: false })); m.visible = false; g.add(m); return { m, ph: (k * .618) % 1, dx: .1 * Math.sin(k * 2.1), dz: .1 * Math.cos(k * 1.7), c: k & 1 }; });
  // the two bodies under cloth (10:4-5): a long bundle of linen with a darker fold; first it lies before the door of the tent, then the cousins carry it west
  const qBun = [0, 1].map(k => { const m = qmk(10010 + k, b => { b.box('#ece4d0', [0, 0, 0], [.12, .52, .1], [0, 0, 0], .035); b.box('#d6ccb2', [.018, 0, .004], [.03, .46, .09], [0, 0, 0], .01); b.box('#e4dcc6', [-.02, .12, .001], [.04, .2, .09], [0, 0, 0], .012); }, true); m.visible = false; g.add(m); return m; });
  // a clay jar and a cup for the wine (10:9)
  const qCup = qmk(10030, b => { b.add(G.cylT, '#b87a4a', [0, 0, 0], [.03, .045, .03], [0, 0, 0], .006); b.add(G.cyl6, '#8a5a2a', [0, .003, 0], [.036, .006, .036], [0, 0, 0], .002); }, false); qCup.visible = false; g.add(qCup);
  // the glow (the altar) and the glory (the tent) share one light: gold at the door of the tent, orange at the altar; a white-gold light at the door of the tent when the fire from the LORD comes out
  const qK1 = t => ON(t, 55.0, 55.7, 58.2, 59.2), qK2 = t => ON(t, 10.9, 11.4, 12.4, 13.4), qK3 = t => 0;   // the glow of the altar fire: the smoke at the sin offering (10:16-18) and a flicker when the fire from the LORD comes out (10:2)
  const qFire = t => Math.min(1, .3 + .3 * qK1(t) + .2 * qK2(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo100 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets of the earlier episodes)
    const fl = qFl(t), fk = qFire(t), bf = .3 * (qK1(t) + qK2(t));
    // ---- the dwelling stands finished (Exodus 40:33) with its furnishings
    qFloor.visible = true; qFloor.scale.set(1, 1, 1); [qWallB, qWallW, qWallE].forEach(o => { o.visible = true; o.scale.y = 1; }); qRf.visible = true; qRf.scale.z = 1; qVP.visible = true; qVP.scale.y = 1; qVl.visible = true; qVl.scale.y = 1;
    qArk.visible = true; qArk.scale.setScalar(qAS); qLid.position.set(0, 0, 0); qTab.visible = false; qSet(qAkGl, .2 * fl);
    qTb.visible = true; qTb.scale.setScalar(1.5); qBrd.forEach(o => { o.m.visible = true; });
    qLp.visible = true; qLp.scale.setScalar(qLS); qFlm.forEach((o, k) => { o.m.visible = true; o.m.scale.set(1 + .12 * Math.sin(t * 17 + k * 2), 1 + .25 * Math.sin(t * 13 + k), 1); qSet(o.gl, .5 + .2 * Math.sin(t * 15 + k * 1.7)); }); qSet(qLmGl, .5 * fl);
    qIn.visible = true; qIn.scale.setScalar(qInS);
    qSmk.forEach((o, k) => { const q = ((t * .45 + o.ph) % 1 + 1) % 1, y = qB + .012 + (.17 + .3 * q) * qInS * .9; o.m.visible = true; o.m.position.set(qINp[0] + o.dx + .04 * q * Math.sin(k * 1.9 + t), y, qINp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .034 * q); o.m.material.opacity = .5 * Math.sin(Math.PI * q); });
    qSet(qInGl, .32 * fl);
    qAl.visible = true; qAl.scale.setScalar(qALS); qBs.visible = true; qBs.scale.setScalar(qBSS); qWt.visible = true; qWt.position.y = .107; qWt.scale.set(1, 1, 1);
    qSet(qBsGl, (.12 + .3 * ON(t, 45.6, 46.2, 47.0, 47.6)) * fl); qSet(qDwGl, (.3 + .5 * ON(t, 10.3, 10.7, 12.8, 14.0) + .3 * ON(t, 21.9, 22.5, 23.5, 24.4) + .3 * ON(t, 36.3, 36.9, 39.0, 40.4) + .3 * ON(t, 43.6, 44.1, 45.0, 45.6) + .2 * ON(t, 50.5, 51.0, 52.0, 52.7)) * fl);
    // ---- the wood and the fire of the altar (kept burning from the earlier offerings), the flames, the glow and the light of the fire
    { qWood.visible = true; qWood.scale.set(1, 1, 1); qFA.visible = fk > .01; const h = (.35 + .65 * fk) * (1 + .45 * bf);
      qFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * h * f2 * (d.y > .1 ? .8 : 1);
        m.scale.set(d.s * f1 * qn(fk), qn(sy * fk), d.s * f1 * qn(fk)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * fk * .8, k % 2 ? .04 : -.03); });
      qAFg.forEach((sp, k) => qSet(sp, fk * (.32 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .45 : 1) * (1 + .3 * bf)));
      qAPool.visible = fk > .01; qAPool.material.opacity = .3 * fk * fl * (1 + .3 * bf);
      qSet(qAlGl, (.1 + .35 * fk + .3 * qK1(t)) * fl); }
    // ---- (no fat is laid on the altar and no blood is shown in this chapter's story)
    { const SE = [[], [], [], []];   // (no blood is shown on the altar in this episode)
      qSt.forEach((m, k) => { const s = SE[k].reduce((a, e) => a + smooth(e, e + .4, t), 0); m.visible = s > .01; m.scale.set(1, qn((.5 + .42 * s) * (.6 + .4 * Math.min(1, s))), qn(.5 + .42 * s)); });
      [9999, 9999, 9999].forEach((tp, k) => { const m = qAFp[k], u = smooth(tp, tp + .45, t) * (1 - .4 * smooth(tp + 3, tp + 15, t)); m.visible = u > .01; m.scale.setScalar(qn(u * qPop(t, tp, .4))); }); }
    // ---- the censers (10:1): the coals and the incense: held in the right hand of Nadab and Abihu from "took" (3.55) to the fall (12.75), then they lie before the bodies until the cousins have gone (33.0)
    { const heldO = [], cp = [];
      [0, 1].forEach(k => { const m = qCen[k], f = SN[k], held = t >= 3.5 && t < 12.75 && f.group.visible, lying = t >= 12.75 && t < 33.0;
        if (held) { const hd = handW(f, 0); dirV.set(0, -1, 0); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hd.x, hd.y + .015, hd.z); m.visible = true; m.scale.setScalar(qn(smooth(3.5, 3.8, t) * qPop(t, 3.5, .3))); }
        else if (lying) { dirV.set(k ? -.92 : .95, .06, k ? .4 : -.3).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(qCP[k][0], hC(qCP[k][0], qCP[k][1]) + .03, qCP[k][1]); m.visible = true; m.scale.setScalar(1); }
        else m.visible = false;
        const on = m.visible; cp.push(m.position.clone());
        qSet(qCenG[k], (held ? .5 * smooth(4.2, 4.9, t) + .25 * smooth(5.3, 6.0, t) : lying ? .3 * (1 - smooth(13.0, 26.0, t)) : 0) * fl);
        if (on) qCenG[k].position.set(cp[k].x, cp[k].y + (held ? -.03 : .03), cp[k].z); });
      const sm = t < 5.4 ? .2 * smooth(4.6, 5.3, t) : t < 12.75 ? .2 + .8 * smooth(5.4, 6.1, t) : t < 33.0 ? .5 * (1 - smooth(13.0, 30.0, t)) + .05 : 0;
      qCS.forEach((o, k) => { const q = (((t * .55 + o.ph) % 1) + 1) % 1, on = qCen[o.c].visible && sm > .02; o.m.visible = on; if (!on) return; const p = cp[o.c];
        o.m.position.set(p.x + .03 * Math.sin(o.a + t * .9 + q * 4) * (.3 + q), p.y + .03 + .34 * q, p.z + .02 * Math.cos(o.a + t * .7)); o.m.scale.setScalar(.012 + .03 * q * (.6 + sm)); o.m.material.opacity = .6 * sm * Math.sin(Math.PI * q); }); }
    // ---- the fire from before the LORD (10:2, 10.55-13.5): two thin lines of light from the door of the tent run to the two sons; the flash on them; the sparks that rise (11.4-14.2)
    { const A = ON(t, 10.55, 10.85, 11.7, 12.3), ud = smooth(10.6, 11.25, t), P0 = [qDW.x, qB + .26, qDW.front - .2];
      [0, 1].forEach(k => { const Pk = [qNP[k][0], hC(qNP[k][0], qNP[k][1]) + .3, qNP[k][1]];
        const at = u => new THREE.Vector3(lerp(P0[0], Pk[0], u), lerp(P0[1], Pk[1], u) + .1 * Math.sin(Math.PI * u), lerp(P0[2], Pk[2], u));
        qFSb[k].material.opacity = A; ropeTo(qFSb[k], new THREE.Vector3(P0[0], P0[1], P0[2]), at(ud), A > .02 && ud > .005);
        qFSg[k].forEach((sp, j) => { const q = at(Math.max(0, ud - .07 * j)); sp.position.copy(q); qSet(sp, A * (1 - j / 6) * .95); });
        qFlA[k].position.set(Pk[0], Pk[1], Pk[2]); qSet(qFlA[k], .75 * ON(t, 11.1, 11.45, 12.4, 13.4) * fl); });
      const sk = ON(t, 11.4, 11.8, 13.4, 14.2);
      qSpk.forEach((o, k) => { const q = (((t * .6 + o.ph) % 1) + 1) % 1, Pk = qNP[o.c]; o.m.visible = sk > .02; o.m.position.set(Pk[0] + o.dx * (.3 + q), hC(Pk[0], Pk[1]) + .12 + .7 * q, Pk[1] + o.dz * (.3 + q)); o.m.scale.setScalar(.007 * (1 - q) * sk + .0001); }); }
    // ---- the two bodies under cloth (10:4-5): the bundles lie before the door of the tent from 14.45 and are lifted by the bearers at 29.4; carried west (29.6-33.4) they are held in front of the two cousins
    { [0, 1].forEach(k => { const m = qBun[k], f = BRF[k], tOn = 14.45 + .12 * k, lifted = smooth(29.3, 29.6, t), carry = t >= 29.3 && t < 33.5 && f.group.visible;
        if (t < tOn || t >= 33.5) { m.visible = false; return; }
        if (carry) { const a = handW(f, 0), b = handW(f, 1); const mid = a.add(b).multiplyScalar(.5); const p0 = qBD[k]; const gy = hC(p0[0], p0[1]) + .045;
          const hx = lerp(p0[0], mid.x, lifted), hy = lerp(gy, mid.y + .02, lifted), hz = lerp(p0[1], mid.z, lifted);
          dirV.set(lerp(0, -.95, lifted), lerp(0, .05, lifted), lerp(-1, .1, lifted)).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(hx, hy, hz); m.visible = true; m.scale.setScalar(1); }
        else { dirV.set(0, .05, -1).normalize(); m.quaternion.setFromUnitVectors(UPV, dirV); m.position.set(qBD[k][0], hC(qBD[k][0], qBD[k][1]) + .045, qBD[k][1]); m.visible = true; m.scale.setScalar(qn(smooth(tOn, tOn + .3, t) * qPop(t, tOn, .35))); } }); }
    // ---- the jar and the cup of wine (10:9): on the ground beside Aaron while the LORD tells him what to avoid
    { const u = smooth(39.5, 39.8, t) * (1 - smooth(42.9, 43.2, t)); JARP.visible = u > .01; qCup.visible = u > .01;
      if (u > .01) { JARP.position.set(3.3, hC(3.3, 10.25), 10.25); JARP.scale.setScalar(qn(1.2 * u)); JARP.rotation.y = .6; qCup.position.set(3.3 + .16, hC(3.3 + .16, 10.25 + .05), 10.25 + .05); qCup.scale.setScalar(qn(u)); } }
    // ---- the smoke: a thin thread from the altar all through, thicker after each burning of the fat; it rises to the cloud over the tent
    { const ks = .3 + .25 * (qK1(t) + qK2(t) + qK3(t)), y0 = qALtop + .1, y1 = qB + qHT + .09, z0 = qAZ - .02, z1 = qDW.front - .1;
      qSmP.forEach((o, k) => { const q = qSmkP(t, k), e = .65 * q + .35 * q * q * (3 - 2 * q), sw = .05 * Math.sin(o.a + t * .7 + q * 4) * (.3 + q); o.m.visible = ks > .02;
        o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e)); o.m.scale.setScalar(.03 + .05 * q * (1 + ks)); o.m.material.opacity = .62 * ks * Math.sin(Math.PI * q); }); }
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows faintly all through, strongly when the fire comes out (10:2), at "I will be shown holy" (10:3), when the LORD speaks to Aaron (10:8), at "the holy" and at the laws (10:11)
    { const rest = qB + qHT + .05, gk = Math.min(1, .3 + .4 * ON(t, 10.3, 10.7, 12.8, 14.0) + .35 * ON(t, 21.9, 22.5, 23.5, 24.4) + .4 * ON(t, 36.3, 36.9, 39.0, 40.4) + .3 * ON(t, 43.6, 44.1, 45.0, 45.6) + .25 * ON(t, 50.5, 51.0, 52.0, 52.7)), gp = .6 * ON(t, 10.4, 10.9, 12.2, 13.4) + .5 * ON(t, 22.0, 22.6, 23.3, 24.2) + .6 * ON(t, 37.0, 37.6, 38.8, 39.6) + .5 * ON(t, 43.8, 44.3, 44.9, 45.5) + .35 * ON(t, 50.6, 51.1, 51.9, 52.6);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) at first, the fire (orange at the altar) after the burnings of the fat
      const ks = ON(t, 10.5, 10.8, 12.6, 13.6), kf = qK1(t);
      fireL.color.setRGB(1, .72 + .16 * (1 - ks) * (1 - kf), .4 + .35 * (1 - ks) * (1 - kf)); fireL.position.set(lerp(qAX, 3.45, ks), qALtop + .5, lerp(qAZ + .1, 9.9, ks));
      fireL.intensity = (.55 * fk + .9 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * .5 + 1.9 * ks * fl; }
  };
