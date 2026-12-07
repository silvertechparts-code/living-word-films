  // ---------------- Leviticus 1 (1:1-17): the altar of burnt offering with its wood, its fire and its smoke; the bowl of the blood and the torch of the priests; the ropes of the animals; the birds (the turtledove and the young pigeon, 1:14)
  // The dwelling stands finished (as in Exodus 40) with the cloud resting on it; nothing of this block is in the verses as a picture: the form of the fire and of the smoke, the bowl, the torch, the ropes and the ram are cinematic interpretation.
  const qAX = qALp[0], qAZ = qALp[1], qALtop = qALy + .1 * qALS + .004;                                // the top of the altar of burnt offering
  const mkRam = rn => { const r = makeSheep(rn); r.body.material = lam;
    for (const s of [-1, 1]) { const b = new GB(rn); b.box('#e8dcc0', [0, 0, 0], [.04, .09, .04], [0, 0, 0], .01); b.box('#d8cca8', [.025 * s, .07, -.02], [.04, .06, .035], [0, 0, .5 * s], .01); b.box('#cdbf9c', [.06 * s, .1, -.05], [.035, .05, .03], [0, 0, 1.0 * s], .01);
      const m = new THREE.Mesh(b.build(), lam); m.position.set(.3, .52, .06 * s); m.rotation.y = s * .25; r.group.add(m); }
    return r; };
  // the wood laid on the altar (1:7-8): three layers of split logs
  const qWood = qmk(9201, b => { const cols = ['#7a5a38', '#6a4a2c', '#8a6a42', '#5e4228'];
    for (let i = 0; i < 4; i++) b.box(cols[i], [0, .018, -.105 + .07 * i], [.3, .034, .04], [0, 0, 0], .01);
    for (let i = 0; i < 3; i++) b.box(cols[(i + 1) % 4], [-.085 + .085 * i, .05, 0], [.04, .034, .27], [0, 0, 0], .01);
    for (let i = 0; i < 3; i++) b.box(cols[(i + 2) % 4], [0, .082, -.07 + .07 * i], [.26, .032, .038], [0, 0, 0], .01);
    b.box(cols[0], [.03, .112, 0], [.04, .03, .22], [0, .2, 0], .01); });
  qWood.position.set(qAX, qALtop, qAZ); qWood.visible = false; g.add(qWood);
  // the pieces laid on the wood (1:8-9): dark, rounded shapes (not shown as flesh)
  const qPcs = qmk(9202, b => { [[-.06, 0, .03, .05, '#7a3a2c'], [.05, .01, -.04, .055, '#6a3226'], [0, .02, .05, .045, '#8a4a34'], [-.03, .035, -.05, .05, '#5a2a20'], [.06, .045, .04, .04, '#7a3a2c'], [-.01, .055, 0, .045, '#6a3226']]
    .forEach(([x, y, z, s, c]) => b.add(G.ico0, c, [x, y, z], [s * 1.3, s * .8, s * 1.1], [x * 20, 0, 0], .02)); });
  qPcs.position.set(qAX, qALtop + .125, qAZ); qPcs.visible = false; g.add(qPcs);
  // the flames: seven tongues that flicker on their own
  const qFA = new THREE.Group(); qFA.visible = false; qFA.position.set(qAX, qALtop + .1, qAZ); g.add(qFA);
  const qFT = [[-.09, 0, .05, '#ff8a30'], [.08, 0, .05, '#ff9a40'], [0, .02, .068, '#ffa848'], [-.04, .06, .05, '#ffc060'], [.05, .07, .045, '#ffc868'], [0, .13, .04, '#ffe090'], [0, .03, .036, '#fff0b0']].map(([x, y, s, c], k) => {
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); m.userData = { x, y, s, k }; qFA.add(m); return m; });
  const qAFg = [qGlow(qAX, qALtop + .2, qAZ, .8, '#ff9a50'), qGlow(qAX, qALtop + .3, qAZ, .52, '#ffd890'), qGlow(qAX, qALtop + .1, qAZ + .02, 1.5, '#ff8a40')];
  const qAPool = pool(1.5, '#ff9a50', 0); qAPool.position.set(qAX, hC(qAX, qAZ) + .01, qAZ); qAPool.visible = false; g.add(qAPool);
  // the smoke: a column of soft puffs that rises from the altar and bends to the cloud over the tent
  const qSmP = Array.from({ length: 22 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e0d2c0', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 22, a: k * 2.39 }; });
  // the bowl of the blood (1:5), the torch (1:7), the ropes (the animals are led by the hand), the drops of the blood against the altar, the glow of the acceptance (1:4)
  const qBowl = qmk(9204, b => { b.add(G.cylT, qBR, [0, 0, 0], [.05, .03, .05], [0, 0, 0], .01); b.add(G.cyl6, '#7a2a24', [0, .029, 0], [.043, .004, .043], [0, 0, 0], .005); b.add(G.cyl6, qBRH, [0, -.016, 0], [.026, .008, .026], [0, 0, 0], .005); }, false); qBowl.visible = false; g.add(qBowl);
  const qTorch = qmk(9203, b => { b.add(G.cyl6, '#6a4a2c', [0, .08, 0], [.012, .16, .012], [0, 0, 0], .005); b.add(G.cyl6, '#3a2a1c', [0, .165, 0], [.02, .03, .02], [0, 0, 0], .005); }, false); qTorch.visible = false; g.add(qTorch);
  const qTG = qGlow(0, 0, 0, .12, '#ffb860'), qTG2 = qGlow(0, 0, 0, .3, '#ff9a50');
  const qRope = [9220, 9221].map(sd => { const m = qmk(sd, b => b.box('#a8884e', [0, .5, 0], [.008, 1, .008], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  const qDrp = [0, 1, 2, 3].map(k => { const m = qmk(9230 + k, b => b.add(G.ico0, '#7a1e1a', [0, 0, 0], [.012, .012, .012], [0, 0, 0], .002), false); m.visible = false; g.add(m); return m; });
  const qAcc = qGlow(0, 0, 0, .5, '#ffe090');
  // the birds (1:14-17): a turtledove, a young pigeon and the birds of those who come later: wings folded
  const qBdC = ['#f2efe8', '#b0aca4', '#ece8e0', '#a8a49c', '#f0ece4'];
  const qBD = qBdC.map((c, k) => { const b = makeBird(rng(9240 + k), c); b.group.scale.setScalar(.4); b.group.visible = false; g.add(b.group); b.wings.forEach((w, i) => { w.rotation.y = (i ? -1 : 1) * 1.32; w.position.y = .05; }); return b; });
  // the fire (the altar) and the glory (the tent) share one light: gold at the door of the tent before the fire, orange at the altar after it
  const qFire = t => smooth(35.04, 36.5, t) * (.5 + .5 * smooth(46.8, 48.4, t));
  const qSmkP = (t, k) => ((t * .2 + qSmP[k].ph) % 1 + 1) % 1;
  const exo91 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets of the earlier episodes)
    const fl = qFl(t), fk = qFire(t), bf = smooth(46.8, 48.6, t);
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
    // ---- the wood (1:7), the pieces (1:8-9), the flames, the glow and the light of the fire (1:7-9)
    { const u = smooth(34.3, 34.85, t); qWood.visible = u > .01; qWood.scale.set(qn(u), qn(u * qPop(t, 34.35, .5)), qn(u));
      const pu = smooth(35.4, 35.9, t), pg = 1 + .22 * smooth(40.9, 41.3, t) + .22 * smooth(46.6, 47.0, t) - .3 * smooth(52.0, 62.0, t); qPcs.visible = pu > .01; qPcs.scale.setScalar(qn(pu * pg)); }
    { qFA.visible = fk > .01; const h = (.35 + .65 * fk) * (1 + .45 * bf);
      qFT.forEach((m, k) => { const d = m.userData, f1 = 1 + .16 * Math.sin(t * (9 + 1.9 * k) + k * 2), f2 = 1 + .22 * Math.sin(t * (11 + 2.3 * k) + k) + .1 * Math.sin(t * 23 + k * 3), sy = d.s * 2.6 * h * f2 * (d.y > .1 ? .8 : 1);
        m.scale.set(d.s * f1 * qn(fk), qn(sy * fk), d.s * f1 * qn(fk)); m.position.set(d.x + .012 * Math.sin(t * 6 + k), d.y + sy * fk * .8, k % 2 ? .04 : -.03); });
      qAFg.forEach((sp, k) => qSet(sp, fk * (.32 + .08 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 2 ? .45 : 1) * (1 + .3 * bf)));
      qAPool.visible = fk > .01; qAPool.material.opacity = .3 * fk * fl * (1 + .3 * bf);
      qSet(qAlGl, (.1 + .35 * fk) * fl); }
    // ---- the smoke (1:9): thin from the fire, thick from the burning of the offering (47.9), it rises to the cloud over the tent
    { const ks = .45 * smooth(35.3, 37.0, t) + .55 * smooth(47.6, 49.0, t), y0 = qALtop + .1, y1 = qB + qHT + .09, z0 = qAZ - .02, z1 = qDW.front - .1;
      qSmP.forEach((o, k) => { const q = qSmkP(t, k), e = .65 * q + .35 * q * q * (3 - 2 * q), sw = .05 * Math.sin(o.a + t * .7 + q * 4) * (.3 + q); o.m.visible = ks > .02;
        o.m.position.set(qAX + sw, lerp(y0, y1, e), lerp(z0, z1, e)); o.m.scale.setScalar(.03 + .05 * q * (1 + ks)); o.m.material.opacity = .66 * ks * Math.sin(Math.PI * q); }); }
    // ---- the cloud rests over the tent (Exodus 40:34-38); the glory shows at the call (1:1), at the acceptance (1:4), at the burning (1:9) and in the last picture (1:17)
    { const rest = qB + qHT + .05, gk = Math.min(1, ON(t, .5, 1.1, 4.6, 6.2) + .5 * ON(t, 19.3, 19.9, 21.2, 22.2) + .45 * ON(t, 24.3, 24.9, 25.7, 26.6) + .6 * ON(t, 47.8, 49.5, 53.5, 55.0) + ON(t, 58.6, 59.6, 64, 65)), gp = ON(t, .7, 1.4, 2.8, 4.0);
      qCl.visible = true; qCl.position.set(qDW.x + .04 * Math.sin(t * .4), rest, qDWc[1]); const sc = 1.15 * (1 + .03 * Math.sin(t * .9)); qCl.scale.set(sc, sc, sc); qCl.rotation.y = t * .05; qCm.opacity = 1;
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl; qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], gl * .8); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01 || gp > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1);
      // ---- the light: the glory (gold-white at the door of the tent) before the fire, the fire (orange at the altar) after it
      if (fk > .01) { fireL.color.setRGB(1, .55, .22); fireL.position.set(qAX, qALtop + .5, qAZ + .1); fireL.intensity = (1.5 * fk + .6 * bf) * fl * (.94 + .06 * Math.sin(t * 7.3)) * (1 - .55 * ON(t, 39.0, 39.15, 41.0, 41.3)); }
      else { fireL.color.setRGB(1, .86, .55); fireL.position.set(qDW.x, qB + .5, qDW.front - .1); fireL.intensity = (.8 * gk + 1.6 * gp) * fl; } }
  };
