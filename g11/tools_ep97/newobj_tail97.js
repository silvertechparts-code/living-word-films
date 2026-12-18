  // ---------------- Leviticus 7 (NRSV-CE 7:1-38): the law of the guilt offering is most holy and the priests eat it in a holy place (7:1-6); the communion sacrifice, for a thanksgiving the giver brings loaves and flat cakes mixed with oil (7:11-12); the meat of the thanksgiving offering is eaten on the day it is offered, none left until morning (7:15);
  // a vow offering or a freewill offering may be eaten that day and what is left over the next day (7:16), but what is left on the third day must be burned (7:17-18); the fat and the blood are forbidden (7:22-27); the breast and the right thigh of the communion sacrifices are the priests' lasting due from the Israelites (7:28-36); these are the laws the LORD gave Moses on Mount Sinai on the day he commanded Israel to bring their offerings (7:37-38).
  // Cinematic interpretation (Scripture gives none of the pictures): the two families, the cloths, the loaves, the flat cakes, the oil, the platters and the pieces of meat, the covered platter, the fire at the clean place, the people who bring their offerings; the slaughter and the blood are not shown.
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
  // the props of Leviticus 7: the small loaves in the hands (14), the large loaf of the first picture, the pieces of meat in the hands (8), the platters (the breast and the right thigh, 8), the two platters of the meals, the covered platter, the two cloths,
  // the flat cakes with their oil, the jar and the thread of oil (7:12), and the fire pit at the clean place outside the camp with its flames, its glow and its smoke (7:17)
  const qHL = Array.from({ length: 14 }, (_, k) => { const m = qmk(9700 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .011, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c8a064', [0, .011, 0], [.026, .003, .026], [0, 0, 0], .006); b.add(G.ico0, '#e8cc8e', [.004, .015, -.003], [.012, .004, .012], [0, 0, 0], .004); }, false); m.visible = false; g.add(m); return m; });
  const qHK = qmk(9720, b => { b.add(G.ico1, '#d6a860', [0, 0, 0], [.052, .034, .052], [0, .3, 0], .014); b.add(G.ico0, '#e8c07c', [0, .02, 0], [.034, .012, .034], [0, 0, 0], .008); b.box('#a4742e', [-.012, .03, 0], [.006, .004, .05], [0, .6, 0], .002); b.box('#a4742e', [.014, .03, 0], [.006, .004, .05], [0, -.4, 0], .002); }, false); qHK.visible = false; g.add(qHK);
  const qMt = Array.from({ length: 8 }, (_, k) => { const m = qmk(9730 + k, b => { b.add(G.ico1, '#8a5430', [0, 0, 0], [.02, .013, .015], [0, k * .8, 0], .008); b.add(G.ico0, '#b0703c', [0, .008, 0], [.013, .005, .01], [0, k * .8, 0], .005); }, false); m.visible = false; g.add(m); return m; });
  const mkPlt = (sd, kind) => qmk(sd, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.075, .014, .075], [0, 0, 0], .004); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.062, .005, .062], [0, 0, 0], .003);
    if (kind === 'bt') { b.add(G.ico1, '#8a5430', [-.022, .02, .004], [.036, .015, .026], [0, .3, 0], .01); b.add(G.ico0, '#b0703c', [-.022, .03, .004], [.026, .006, .019], [0, .3, 0], .006);
      b.add(G.ico1, '#7a4824', [.028, .018, -.006], [.032, .014, .018], [0, -.55, 0], .01); b.box('#ecdfc2', [.055, .02, -.016], [.02, .006, .006], [0, -.55, 0], .003); b.add(G.ico0, '#ecdfc2', [.066, .02, -.02], [.007, .006, .007], [0, 0, 0], .003); } }, false);
  const qBTs = Array.from({ length: 8 }, (_, k) => { const m = mkPlt(9740 + k, 'bt'); m.visible = false; g.add(m); return m; });
  const qMP = [0, 1].map(k => { const grp = qG(g, 0, 0, 0); grp.visible = false; grp.add(mkPlt(9750 + k, ''));
    grp.userData.pc = [[-.03, .016, .01], [.03, .016, .014], [0, .02, -.032], [-.02, .016, -.02], [.034, .016, -.016]].map(([x, y, z], j) => { const m = qP(grp, 9752 + 10 * k + j, b => { b.add(G.ico1, '#8a5430', [0, 0, 0], [.022, .013, .016], [0, j * .7, 0], .008); b.add(G.ico0, '#b0703c', [0, .008, 0], [.015, .005, .011], [0, j * .7, 0], .005); }, false); m.position.set(x, y, z); m.visible = true; return m; });
    return grp; });
  const qCv = qG(g, 0, 0, 0); qCv.visible = false; qCv.add(mkPlt(9770, ''));
  const qCvD = qP(qCv, 9771, b => { b.add(G.cone7, '#efe6d0', [0, 0, 0], [.07, .05, .07], [0, .3, 0], .02); b.box('#d8c9a8', [0, .004, 0], [.14, .006, .14], [0, .4, 0], .004); b.box('#c8b898', [.02, .02, .03], [.04, .004, .02], [0, .8, .3], .003); }, false); qCvD.visible = true; qCvD.position.y = .012;
  const qClo = [0, 1].map(k => { const m = qmk(9780 + k, b => { const c = k ? '#5e8696' : '#b0583a'; b.box('#b8a888', [0, -.0125, 0], [.8, .035, .5], [0, 0, 0], .003); b.box(c, [0, .0062, .215], [.8, .002, .036], [0, 0, 0], .001); b.box(c, [0, .0062, -.215], [.8, .002, .036], [0, 0, 0], .001); b.box(c, [.372, .0062, 0], [.036, .002, .5], [0, 0, 0], .001); b.box(c, [-.372, .0062, 0], [.036, .002, .5], [0, 0, 0], .001); }, false); m.visible = false; g.add(m); return m; });
  const qCk = qmk(9790, b => { [[0, 0, 0, .036, '#dcb26c'], [.075, 0, .01, .033, '#d6aa62'], [.03, .0065, .005, .03, '#e0b870'], [-.04, 0, .06, .028, '#d8b068']].forEach(([x, y, z, r, c], i) => { b.add(G.cyl6, c, [x, y, z], [r, .0065, r], [0, i, 0], .004); b.add(G.cyl6, '#f0d48c', [x, y + .0065, z], [r * .82, .0016, r * .82], [0, 0, 0], .002); }); }, false); qCk.visible = false; g.add(qCk);
  const qOil = qmk(9791, b => { b.add(G.cylT, '#a8723a', [0, 0, 0], [.022, .056, .022], [0, 0, 0], .008); b.add(G.cyl6, '#8a5a2c', [0, .056, 0], [.011, .018, .011], [0, 0, 0], .004); b.box('#8a5a2c', [.012, .07, 0], [.016, .005, .007], [0, 0, 0], .002); }, false); qOil.visible = false; g.add(qOil);
  const qOS = qmk(9792, b => b.box('#f2d878', [0, .5, 0], [.0045, 1, .0045], [0, 0, 0], .0008), false); qOS.visible = false; g.add(qOS);
  const qPit = qmk(9793, b => { for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; b.add(G.ico0, i % 2 ? '#8a867a' : '#9a968a', [Math.cos(a) * .13, .012, Math.sin(a) * .13], [.036, .024, .03], [0, a, 0], .01); }
    b.add(G.cyl6, '#4a423a', [0, 0, 0], [.105, .006, .105], [0, 0, 0], .004); b.box('#6a4a2c', [0, .014, -.03], [.15, .026, .03], [0, .2, 0], .008); b.box('#5e4228', [0, .014, .03], [.15, .026, .03], [0, -.25, 0], .008); b.box('#7a5a38', [0, .036, 0], [.04, .03, .13], [0, .5, 0], .008); }); qPit.visible = false; g.add(qPit);
  const qTr = qG(g, 0, 0, 0); qTr.visible = false; qTr.add(qmk(9795, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.11, .014, .11], [0, 0, 0], .008); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.1, .004, .1], [0, 0, 0], .004); }, false));
  [[-.04, .02, -.03], [.045, .02, -.025], [0, .02, .045], [-.05, .02, .042], [.05, .02, .04], [.002, .036, -.002]].forEach(([x, y, z], k) => { const m = qP(qTr, 9796 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .008, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c09858', [0, .008, 0], [.026, .002, .026], [0, 0, 0], .006); }, false); m.position.set(x, y, z); m.visible = true; });
  const qBF = new THREE.Group(); qBF.visible = false; g.add(qBF);
  const qBFT = [[-.06, 0, .035, '#ff8a30'], [.06, 0, .035, '#ff9a40'], [0, .02, .05, '#ffa848'], [-.03, .05, .035, '#ffc060'], [.035, .055, .032, '#ffc868'], [0, .1, .03, '#ffe090']].map(([x, y, s, c], k) => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.userData = { x, y, s, k }; qBF.add(m); return m; });
  const qBFg = [qGlow(0, 0, 0, .55, '#ff9a50'), qGlow(0, 0, 0, .34, '#ffd890'), qGlow(0, 0, 0, 1.0, '#ff8a40')];
  const qBPool = pool(.95, '#ff9a50', 0); qBPool.visible = false; g.add(qBPool);
  const qBSm = Array.from({ length: 12 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#d8ccbc', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 12, a: k * 2.39 }; });
  // the glow (the altar) and the glory (the tent) share one light: gold at the door of the tent, orange at the altar while the fat burns
  const qK1 = t => ON(t, 38.7, 39.2, 40.0, 40.9), qK2 = t => ON(t, 2.7, 3.2, 3.8, 4.4), qK3 = t => ON(t, 57.2, 57.8, 58.6, 59.4);   // the glow of the altar fire: at the fat (7:23-25), at the law of the guilt offering (7:1-5) and when the offerings are brought (7:38)
  const qFire = t => Math.min(1, .3 + .24 * qK1(t) + .24 * qK2(t) + .24 * qK3(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo97 = t => {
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
    qSet(qBsGl, .12 * fl); qSet(qDwGl, (.3 + .5 * ON(t, .6, 1.2, 4.4, 5.6)) * fl);
    // ---- the wood and the fire of the altar (kept burning from the earlier offerings), the flames, the glow and the light of the fire
    { qWood.visible = true; qWood.scale.set(1, 1, 1); qFA.visible = fk > .01; const h = (.35 + .65 * fk) * (1 + .45 * bf);
      qFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * h * f2 * (d.y > .1 ? .8 : 1);
        m.scale.set(d.s * f1 * qn(fk), qn(sy * fk), d.s * f1 * qn(fk)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * fk * .8, k % 2 ? .04 : -.03); });
      qAFg.forEach((sp, k) => qSet(sp, fk * (.32 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .45 : 1) * (1 + .3 * bf)));
      qAPool.visible = fk > .01; qAPool.material.opacity = .3 * fk * fl * (1 + .3 * bf);
      qSet(qAlGl, (.1 + .35 * fk) * fl); }
    // ---- (no fat is laid on the altar and no blood is shown in this chapter's story)
    { const SE = [[], [], [], []];   // (no blood is shown on the altar in this episode)
      qSt.forEach((m, k) => { const s = SE[k].reduce((a, e) => a + smooth(e, e + .4, t), 0); m.visible = s > .01; m.scale.set(1, qn((.5 + .42 * s) * (.6 + .4 * Math.min(1, s))), qn(.5 + .42 * s)); });
      [9999, 9999, 9999].forEach((tp, k) => { const m = qAFp[k], u = smooth(tp, tp + .45, t) * (1 - .4 * smooth(tp + 3, tp + 15, t)); m.visible = u > .01; m.scale.setScalar(qn(u * qPop(t, tp, .4))); }); }
    // ---- the smoke: a thin thread from the altar all through, thicker after each burning of the fat; it rises to the cloud over the tent
    { const ks = .3 + .25 * (qK1(t) + qK2(t) + qK3(t)), y0 = qALtop + .1, y1 = qB + qHT + .09, z0 = qAZ - .02, z1 = qDW.front - .1;
      qSmP.forEach((o, k) => { const q = qSmkP(t, k), e = .65 * q + .35 * q * q * (3 - 2 * q), sw = .05 * Math.sin(o.a + t * .7 + q * 4) * (.3 + q); o.m.visible = ks > .02;
        o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e)); o.m.scale.setScalar(.03 + .05 * q * (1 + ks)); o.m.material.opacity = .62 * ks * Math.sin(Math.PI * q); }); }
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at "the LORD gave Moses" (7:1), at "most holy" (7:1), when the LORD forbids (7:23), when the LORD gave Moses the laws (7:38) and in the last picture
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 2.4, 3.4) + .6 * ON(t, 4.0, 4.4, 5.2, 5.8) + .5 * ON(t, 37.4, 38.0, 38.6, 39.2) + .6 * ON(t, 51.4, 52.0, 53.4, 54.2) + .6 * ON(t, 57.6, 58.3, 61.0, 62.5) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.4, 3.3) + .8 * ON(t, 52.0, 52.5, 53.2, 53.8);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) at first, the fire (orange at the altar) after the burnings of the fat
      const kf = Math.max(qK1(t), qK2(t), qK3(t)); fireL.color.setRGB(1, .55 + .3 * (1 - kf), .22 + .33 * (1 - kf)); fireL.position.set(qAX, qALtop + .5, qAZ + .1);
      fireL.intensity = (.55 * fk + 1.2 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * (1 - kf) * .5; }
  };
