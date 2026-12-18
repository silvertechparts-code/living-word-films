  // ---------------- Leviticus 6 (6:1-16, NRSV-CE 6:1-7 and 6:8-23): restitution (cheating a neighbor by keeping what was left in his care, by theft, by force, or by lying under oath about something found, 6:2-3), what he took given back with a fifth added on the day he admits his guilt (6:4-5),
  // the ram without blemish as a guilt offering and the priest makes atonement (6:6-7); the burnt offering stays on the altar all night until the morning and the fire is kept burning (6:9); in linen garments the priest takes up the ashes, then changes clothes and carries them to a clean place outside the camp (6:10-11);
  // every morning he adds wood, the fire shall not go out (6:12-13); the grain offering is most holy, baked without leaven, and the priests eat it in a holy place (6:14-16). Cinematic interpretation (Scripture gives none of the pictures): the two men, the purse, the bundle, the sack, the coins, the stone, the pan, the mound, the logs, the loaves; the slaughter is not shown.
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
  // the props of Leviticus 6: the purse (6:2-4), the bundle left in his care (6:2), the sack (6:2), the six coins (6:5: what he took and a fifth), the flat stone with the folded linen and the plain garment (6:10-11), the bronze pan with the ashes (6:10-11),
  // the mound of ashes at the clean place outside the camp (6:11), the two split logs (6:12), the tray with the six flat unleavened loaves (6:16) and the three loaves of the priests (6:16)
  const qPu = qmk(9600, b => { b.add(G.ico1, '#8a5a34', [0, .026, 0], [.036, .03, .03], [0, 0, 0], .02); b.add(G.cylT, '#7a4c2a', [0, .05, 0], [.02, .016, .02], [0, 0, 0], .012); b.box('#c8a050', [0, .062, 0], [.034, .006, .006], [0, 0, 0], .004); b.add(G.ico0, '#c8a050', [.03, .02, .012], [.008, .008, .008], [0, 0, 0], .004); }, false); qPu.visible = false; g.add(qPu);
  const qBn = qmk(9601, b => { b.box('#e8dcc0', [0, .04, 0], [.1, .08, .074], [0, 0, 0], .012); b.box('#a8884e', [0, .04, 0], [.104, .012, .078], [0, 0, 0], .004); b.box('#a8884e', [0, .04, 0], [.012, .084, .078], [0, 0, 0], .004); b.add(G.ico0, '#e0d4b4', [0, .082, 0], [.046, .02, .036], [0, 0, 0], .01); }, false); qBn.visible = false; g.add(qBn);
  const qSk = qmk(9602, b => { b.add(G.ico1, '#b09a72', [0, .062, 0], [.07, .062, .056], [0, 0, 0], .02); b.add(G.cylT, '#a08a62', [0, .112, 0], [.038, .03, .038], [0, 0, 0], .012); b.add(G.cyl6, '#6a4c28', [0, .138, 0], [.032, .006, .032], [0, 0, 0], .006); b.add(G.ico0, '#c8b890', [.0, .08, .052], [.02, .026, .008], [0, 0, 0], .008); }, false); qSk.visible = false; g.add(qSk);
  const qCo = Array.from({ length: 6 }, (_, k) => { const m = qmk(9610 + k, b => { b.add(G.cyl6, k === 5 ? '#ffd870' : '#e8b848', [0, 0, 0], [.03, .007, .03], [0, 0, 0], .01); b.add(G.cyl6, k === 5 ? '#fff0b0' : '#f6d070', [0, .007, 0], [.021, .0026, .021], [0, 0, 0], .004); }, false); m.visible = false; g.add(m); return m; });
  const qCoGl = qGlow(0, 0, 0, .13, '#ffe090'); qCoGl.visible = false;
  const qStone = qmk(9620, b => { b.add(G.ico1, '#9a968a', [0, .02, 0], [.13, .026, .1], [0, .4, 0], .03); b.add(G.ico0, '#aaa69a', [.02, .04, .01], [.1, .014, .08], [0, .3, 0], .02); }, false); qStone.visible = false; g.add(qStone);
  const qLnW = qmk(9621, b => { b.box('#f2ecda', [0, .012, 0], [.11, .022, .08], [0, 0, 0], .008); b.box('#e4dcc4', [0, .026, 0], [.1, .012, .074], [0, 0, 0], .006); b.box('#d8c9a0', [0, .03, 0], [.1, .004, .014], [0, 0, 0], .003); }, false); qLnW.visible = false; g.add(qLnW);
  const qLnB = qmk(9622, b => { b.box('#8a7458', [0, .012, 0], [.1, .022, .075], [0, 0, 0], .008); b.box('#7a6448', [0, .026, 0], [.09, .012, .068], [0, 0, 0], .006); b.box('#5e4a32', [0, .03, 0], [.09, .004, .012], [0, 0, 0], .003); }, false); qLnB.visible = false; g.add(qLnB);
  const qPan = qG(g, 0, 0, 0); qPan.visible = false;
  qPan.add(qmk(9630, b => { b.add(G.cylT, '#a8782e', [0, 0, 0], [.05, .02, .05], [0, 0, 0], .012); b.add(G.cyl6, '#8a5e22', [0, .018, 0], [.046, .004, .046], [0, 0, 0], .006); b.box('#8a5e22', [.075, .012, 0], [.07, .008, .012], [0, 0, 0], .005); }, false));
  const qPanA = qP(qPan, 9631, b => { b.add(G.ico1, '#b8b4aa', [0, .022, 0], [.044, .018, .042], [0, .3, 0], .02); b.add(G.ico0, '#9a968c', [.016, .03, .008], [.022, .014, .02], [0, .8, 0], .015); b.add(G.ico0, '#d0ccc0', [-.014, .034, -.008], [.016, .01, .016], [0, .2, 0], .01); }, false);
  const qAshM = qmk(9632, b => { b.add(G.cone7, '#a8a498', [0, 0, 0], [.2, .13, .2], [0, .3, 0], .03); b.add(G.cone7, '#c4c0b4', [.02, .05, .01], [.12, .1, .12], [0, 1.0, 0], .03); b.add(G.ico0, '#8a867a', [.18, .015, .08], [.04, .03, .035], [0, .4, 0], .02); b.add(G.ico0, '#9a968a', [-.16, .012, -.1], [.035, .026, .03], [0, .9, 0], .02); b.add(G.ico0, '#8a867a', [-.06, .012, .2], [.04, .028, .036], [0, .2, 0], .02); b.add(G.ico0, '#9a968a', [.1, .012, -.2], [.036, .026, .03], [0, 1.2, 0], .02); }); qAshM.visible = false; g.add(qAshM);
  const qLg = [0, 1].map(k => { const m = qmk(9640 + k, b => { b.box(k ? '#8a6a42' : '#7a5a38', [0, 0, 0], [.2, .034, .036], [0, 0, 0], .01); b.box('#c8a468', [.1, 0, 0], [.006, .03, .032], [0, 0, 0], .004); b.box('#5e4228', [-.03, .018, 0], [.1, .008, .03], [0, 0, 0], .004); }, true); m.visible = false; g.add(m); return m; });
  const qTray = qG(g, 0, 0, 0); qTray.visible = false;
  qTray.add(qmk(9650, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.11, .014, .11], [0, 0, 0], .008); b.add(G.cyl6, '#a8824a', [0, .012, 0], [.1, .004, .1], [0, 0, 0], .004); }, false));
  const qLfT = [[-.04, .02, -.03], [.045, .02, -.025], [0, .02, .045], [-.05, .02, .042], [.05, .02, .04], [.002, .02, -.002]].map(([x, y, z], k) => { const m = qP(qTray, 9651 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .008, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c09858', [0, .008, 0], [.026, .002, .026], [0, 0, 0], .006); [[-.01, .0, .006], [.008, .0, -.01], [.0, .0, .012]].forEach(([dx, , dz]) => b.add(G.ico0, '#8a6a38', [dx, .01, dz], [.003, .001, .003], [0, 0, 0], .002)); }, false); m.position.set(x, y, z); m.visible = true; return m; });
  const qEat = [0, 1, 2].map(k => { const m = qmk(9660 + k, b => { b.add(G.cyl6, '#d8b878', [0, 0, 0], [.03, .008, .03], [0, k * .5, 0], .012); b.add(G.cyl6, '#c09858', [0, .008, 0], [.026, .002, .026], [0, 0, 0], .006); }, false); m.visible = false; g.add(m); return m; });
  // the glow (the altar) and the glory (the tent) share one light: gold at the door of the tent, orange at the altar while the priest makes atonement and through the night
  const qK1 = t => ON(t, 24.4, 24.9, 26.4, 27.6), qK2 = t => ON(t, 29.6, 30.3, 35.0, 35.6), qK3 = t => ON(t, 47.4, 48.0, 51.9, 52.6);   // the glow of the altar fire: at the atonement (6:7), through the night of the burnt offering (6:9) and when the wood is added (6:12-13)
  const qFire = t => Math.min(1, .3 + .24 * qK1(t) + .24 * qK2(t) + .24 * qK3(t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo96 = t => {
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
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at "the LORD told Moses" (6:1), at the forgiveness (6:7), when the fire is kept burning (6:9), when it shall not go out (6:13) and in the last picture
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 2.4, 3.4) + .5 * ON(t, 26.4, 26.9, 27.8, 28.4) + .4 * ON(t, 34.0, 34.6, 35.3, 36.0) + .5 * ON(t, 50.9, 51.4, 52.0, 52.8) + .6 * ON(t, 57.6, 58.3, 61.0, 62.5) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.4, 3.3);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) at first, the fire (orange at the altar) after the burnings of the fat
      const kf = Math.max(qK1(t), qK2(t), qK3(t)); fireL.color.setRGB(1, .55 + .3 * (1 - kf), .22 + .33 * (1 - kf)); fireL.position.set(qAX, qALtop + .5, qAZ + .1);
      fireL.intensity = (.55 * fk + 1.2 * kf + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) + (.8 * gk + 1.2 * gp) * fl * (1 - kf) * .5; }
  };
