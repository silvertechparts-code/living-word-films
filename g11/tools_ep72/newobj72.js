  // ---- Exodus 22: the places and the objects of the laws (cinematic interpretation: Scripture gives none of the shapes). The meeting ground at the mountain (the seat of Moses, the tents of the camp), the mud-brick houses of the lane (the settled life the laws look ahead to), the field of grain of a neighbor with a small fire and sheaves, a jar left in care, a mat with coins, a cloak, a shaft of light.
  const CAMP = [4.0, 8.9];
@@OCC@@
  const SEAT = [8.6, 6.3], GRF = [-5.6, 9.6], MATL = [-3.45, 4.33], JARP72 = [-4.0, 3.93], BGP = [-3.95, 4.25], FIRE0 = [-3.1, 9.3], WIDP = [4.62, 10.45];
  for (const [cx, cz, cr] of [[CAMP[0], CAMP[1], 4.4], [SEAT[0], SEAT[1], 3.0], [-4.4, 4.2, 3.4], [GRF[0], GRF[1], 4.2], [9.0, 9.4, 1.8]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
@@CRACKS@@
@@TENTS@@
@@SEAT@@
  // ---- the field of grain of the neighbor (22:5-6): twelve cells of standing grain; a cell burns when the fire reaches it and leaves charred stubble
  const FCOLS = 4, FROWS = 3, FX0 = -7.8, FZ0 = 8.0, FDX = 1.1, FDZ = 1.07;
  const fieldG = new THREE.Group(); g.add(fieldG);
  const mkFlame = (c, r, h, op) => { const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, 5), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: op, toneMapped: false, depthWrite: false })); m.visible = false; m.renderOrder = 6; m.frustumCulled = false; g.add(m); return m; };
  const CELLS = [];
  for (let j = 0; j < FROWS; j++) for (let i = 0; i < FCOLS; i++) {
    const cx = FX0 + (i + .5) * FDX, cz = FZ0 + (j + .5) * FDZ, y0 = hC(cx, cz), rr = rng(7200 + j * 10 + i), bg = new GB(rr), bc = new GB(rr);
    for (let a = 0; a < 8; a++) for (let c = 0; c < 8; c++) {
      const x = (a - 3.5) * .125 + (rr() - .5) * .07, z = (c - 3.5) * .125 + (rr() - .5) * .07, y = hC(cx + x, cz + z) - y0, h = .3 + .1 * rr(), tx = (rr() - .5) * .2, tz = (rr() - .5) * .2;
      bg.box(rr() < .5 ? '#c8a448' : '#d2b052', [x, y + h / 2, z], [.014, h, .014], [tx, 0, tz], .004);
      bg.box(rr() < .5 ? '#e0bc58' : '#d8b050', [x + tz * .1, y + h + .02, z - tx * .1], [.03, .08, .03], [tx, rr() * 3, tz], .004);
      bc.box(rr() < .5 ? '#2a2018' : '#3a2c20', [x, y + .03, z], [.02, .06, .02], [tx, 0, tz], .004);
    }
    const grain = new THREE.Mesh(bg.build(), lam), ash = new THREE.Mesh(bc.build(), lam); ash.visible = false; grain.position.set(cx, y0, cz); ash.position.set(cx, y0, cz); fieldG.add(grain, ash);
    const ti = 11.0 + .3 * Math.hypot(i - 3, (j - 1) * .9);   // the fire starts at the east edge, in the middle row, and goes west
    const fl = [[-.25, .1, .13, .55], [.22, -.22, .15, .62], [.04, .3, .12, .5]].map(([dx, dz, r, h]) => ({ dx, dz, o: mkFlame(0xff7a22, r, h, .92), i2: mkFlame(0xffd060, r * .55, h * .62, .95) }));
    const gl = spriteGlow(cx, hC(cx, cz) + .4, cz, 1.5, 0xff9a48, 0); g.add(gl);
    CELLS.push({ i, j, cx, cz, ti, grain, ash, fl, gl, y: y0 });
  }
  const smokeM = makeMotes({ n: 70, area: [4.6, 1.8, 3.4], size: .065, v: .32, seed: 7272, color: 0x4a3c34 }); g.add(smokeM.mesh);
  const fireL = new THREE.PointLight(0xff8a40, 0, 5.5, 1.5); fireL.position.set(GRF[0] + .4, hC(GRF[0], GRF[1]) + .9, GRF[1]);
  g.add(fireL);
  // ---- the small fire at the edge of the field (22:6, a fire that spreads): a ring of stones, two flames and a glow
  const fire0G = new THREE.Group(); g.add(fire0G);
  { const y = hC(FIRE0[0], FIRE0[1]), b = new GB(rng(7240)); for (let k = 0; k < 7; k++) { const an = k * .897 + .3; b.add(G.ico0, '#6a5e52', [FIRE0[0] + Math.cos(an) * .14, y + .02, FIRE0[1] + Math.sin(an) * .14], [.045, .035, .045], [k, an, 0], .03); }
    fire0G.add(new THREE.Mesh(b.build(), lam)); }
  const f0a = mkFlame(0xff7a22, .1, .34, .92), f0b = mkFlame(0xffd060, .06, .2, .95), f0c = mkFlame(0xff7a22, .07, .22, .9), f0g = spriteGlow(FIRE0[0], hC(FIRE0[0], FIRE0[1]) + .22, FIRE0[1], .8, 0xff9a48, 0); g.add(f0g);
  // ---- the sheaves the offender brings to make good the loss (22:5-6)
  const mkSheaf = (x, z, sd) => { const rr = rng(sd), b = new GB(rr);
    for (let k = 0; k < 16; k++) { const an = k / 16 * TAU + rr() * .2, lean = .16 + .06 * rr(), h = .26 + .03 * rr(), r0 = .02 + .5 * h * lean;
      b.box(k % 3 ? '#d2b052' : '#c8a448', [Math.cos(an) * r0, h / 2, Math.sin(an) * r0], [.015, h, .015], [Math.sin(an) * lean, 0, -Math.cos(an) * lean], .004);
      b.box('#e0bc58', [Math.cos(an) * (r0 * 2.1), h + .012, Math.sin(an) * (r0 * 2.1)], [.028, .06, .028], [Math.sin(an) * lean, rr() * 3, -Math.cos(an) * lean], .004); }
    b.box('#8a6a3a', [0, .11, 0], [.1, .025, .1], [0, .4, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z), z); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const SHEAF = [[-3.95, 9.1], [-3.8, 9.5], [-4.15, 9.45], [-3.7, 8.8]].map(([x, z], k) => ({ m: mkSheaf(x, z, 7250 + k), t0: 14.15 + .38 * k }));
  // ---- the bundle the thief puts down before its owner (22:1-4); the same bundle as on the road of the exodus
  const bundleG = mkBundle(7202); bundleG.scale.setScalar(.42); bundleG.position.set(BGP[0], hC(BGP[0], BGP[1]) + .07, BGP[1]); bundleG.rotation.y = .5; g.add(bundleG);
  // ---- the jar left in care (22:7): it stands on the step between the owner and his neighbor, and is gone when the owner asks
  const jarC = (() => { const b = new GB(rng(7260)); b.add(G.cylT, '#a8683c', [0, 0, 0], [.06, .13, .06], [0, 0, 0], .01); b.add(G.cyl6, '#8a4a28', [0, .13, 0], [.032, .035, .032], [0, 0, 0], .005);
    const m = new THREE.Mesh(b.build(), lam); m.position.set(JARP72[0], hC(JARP72[0], JARP72[1]), JARP72[1]); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  // ---- a woven mat with coins (22:25: a loan without interest): the coins lie first on the side of the lender, then on the side of the neighbor
  const matL = (() => { const b = new GB(rng(7270)), x = MATL[0], z = MATL[1], y = hC(x, z) + .006;
    b.box('#6a3a2a', [x, y, z], [.6, .008, .4], [0, 0, 0], .001); b.box('#a8564a', [x, y + .006, z], [.55, .008, .35], [0, 0, 0], .001);
    for (const q of [-.3, -.1, .1, .3]) b.box('#6a3a2a', [x + q * .55, y + .011, z], [.03, .004, .33], [0, 0, 0], .0005);
    const m = new THREE.Mesh(b.build(), lam); m.visible = false; g.add(m); return m; })();
  const mkCoinsL = (x, z, n, sd) => { const rr = rng(sd), b = new GB(rr); for (let q = 0; q < n; q++) b.add(G.cyl6, q % 3 ? '#e0c060' : '#c8aa4a', [(rr() - .5) * .12, .02 + .008 * Math.floor(q / 3), (rr() - .5) * .1], [.02, .006, .02], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z), z); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const coinsL1 = mkCoinsL(MATL[0] - .12, MATL[1], 8, 7271), coinsL2 = mkCoinsL(MATL[0] + .12, MATL[1], 8, 7272);
  // ---- the cloak of the poor man (22:26-27): folded when it is handed over, spread over his shoulders when he sleeps
  const mkCloakFold = () => { const b = new GB(rng(7280)); b.box('#8a6a4a', [0, -.12, 0], [.11, .04, .08], [0, 0, 0], .006); b.box('#c8b080', [0, -.12, 0], [.115, .012, .085], [0, 0, 0], .003); b.box('#c8b080', [0, -.12, .01], [.1, .042, .012], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const cloakH1 = mkCloakFold(), cloakH2 = mkCloakFold();
  const cloakD = (() => { const b = new GB(rng(7281));
    b.box('#8a6a4a', [0, .5, -.1], [.4, .72, .05], [.05, 0, 0], .05); b.box('#8a6a4a', [0, .89, 0], [.46, .09, .25], [0, 0, 0], .04);
    b.box('#c8b080', [0, .86, 0], [.47, .03, .26], [0, 0, 0], .01); b.box('#c8b080', [0, .3, -.115], [.41, .03, .05], [.05, 0, 0], .01);
    for (const s of [-1, 1]) b.box('#8a6a4a', [.2 * s, .6, .04], [.06, .5, .2], [0, 0, .08 * s], .03);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; return m; })();
  // ---- the shaft of warm light from above (cinematic interpretation: where the LORD listens, 22:23 and 22:27) and a pool of light on the ground
  const shaftM = new THREE.Mesh(new THREE.CylinderGeometry(.35, .95, 4.2, 18, 1, true), new THREE.MeshBasicMaterial({ color: 0xffe0a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
  shaftM.renderOrder = 5; shaftM.frustumCulled = false; shaftM.visible = false; g.add(shaftM);
  const shaftP = spriteGlow(0, 0, 0, 2.2, 0xffe0a8, 0); g.add(shaftP);
  const shaftL = new THREE.PointLight(0xffd890, 0, 3.6, 1.4); g.add(shaftL);
  // ---- the exoProps hook: which of these stand in the shot
  const exoProps = t => {
@@HEAD@@
    // ---- Exodus 22: which places stand in the shot
    const LANE = ['thief', 'care', 'swear', 'lend', 'pledge', 'sunset', 'sleep', 'cry2'], FIELD = ['graze', 'fire', 'good'], FRONTAL = ['thief', 'care', 'swear', 'lend', 'pledge', 'sleep', 'cry2', 'graze', 'fire', 'good'];
    const inLane = LANE.includes(sid) || FIELD.includes(sid);
    HOUSES.forEach((h, k) => { h.grp.visible = inLane && !(k >= 3 && FRONTAL.includes(sid)); h.door.rotation.y = 1.45; h.mL.visible = h.mR.visible = h.mT.visible = false; });
    CMT.forEach(m => { m.visible = !inLane; });   // the tents of the camp are not in the lane of the houses
    seatM.visible = sid === 'hall'; seatM.position.set(SEAT[0], hC(SEAT[0], SEAT[1]), SEAT[1]); seatM.rotation.y = faceTo(SEAT, [SEAT[0] - 1, SEAT[1]]);
    // the field, its fire and its sheaves
    { fieldG.visible = FIELD.includes(sid);
      let burn = 0, fl = 0;
      CELLS.forEach(c => { const on = ON(t, c.ti, c.ti + .45, c.ti + 1.7, c.ti + 2.6) * (sid === 'fire' || sid === 'good' ? 1 : 0), gone = smooth(c.ti + .3, c.ti + 1.1, t) * (sid === 'fire' || sid === 'good' ? 1 : 0);
        c.grain.scale.y = 1 - .9 * gone; c.grain.position.y = c.y; c.grain.visible = c.grain.scale.y > .12; c.ash.visible = gone > .6; burn += on;
        c.fl.forEach((f, k) => { const flk = .8 + .25 * Math.sin(t * 11 + k * 2 + c.cx * 3) + .12 * Math.sin(t * 17 + k), s = on * flk; f.o.visible = f.i2.visible = on > .02 && fieldG.visible;
          if (f.o.visible) { const x = c.cx + f.dx, z = c.cz + f.dz, y = c.y + .1; f.o.position.set(x, y + .27 * s, z); f.o.scale.set(.8 + .3 * flk, 1.1 * s, .8 + .3 * flk); f.i2.position.set(x, y + .16 * s, z); f.i2.scale.set(.9, 1.0 * s, .9); f.o.rotation.y = f.i2.rotation.y = t * 2 + k; } });
        c.gl.material.opacity = .55 * on * (.85 + .15 * Math.sin(t * 13 + c.cx)); c.gl.visible = on > .02 && fieldG.visible; });
      fl = Math.min(1, burn / 3);
      fireL.intensity = 2.6 * fl * (.9 + .1 * Math.sin(t * 15)); smokeM.update(t, fieldG.visible && sid !== 'graze' ? .9 * smooth(11.3, 12.3, t) * (1 - smooth(15.2, 15.8, t)) : 0, [GRF[0], hC(GRF[0], GRF[1]) + .3, GRF[1]]);
      const vis0 = sid === 'graze' || (sid === 'fire' && t < 12.6), fk = vis0 ? .85 + .15 * Math.sin(t * 12) : 0;
      fire0G.visible = sid === 'graze' || sid === 'fire'; f0a.visible = f0b.visible = f0c.visible = vis0; f0g.visible = vis0; f0g.material.opacity = .5 * fk;
      { const y = hC(FIRE0[0], FIRE0[1]); f0a.position.set(FIRE0[0], y + .2 * fk, FIRE0[1]); f0a.scale.set(1, fk, 1); f0b.position.set(FIRE0[0] + .01, y + .12 * fk, FIRE0[1]); f0b.scale.set(1, fk, 1); f0c.position.set(FIRE0[0] + .07, y + .13 * fk, FIRE0[1] - .05); f0c.scale.set(1, .9 * fk, 1); }
      SHEAF.forEach(o => { o.m.visible = sid === 'good' && t >= o.t0; if (o.m.visible) o.m.scale.setScalar(Math.max(.01, smooth(o.t0, o.t0 + .25, t))); }); }
    // the bundle, the jar, the mat with the coins
    bundleG.visible = sid === 'thief' && t >= 6.15;
    jarC.visible = sid === 'care' && t >= 16.35 && t < 17.9; if (jarC.visible) jarC.scale.setScalar(Math.max(.01, smooth(16.35, 16.55, t)) * (1 - smooth(17.7, 17.9, t)));
    matL.visible = sid === 'lend' || sid === 'pledge'; coinsL1.visible = sid === 'lend' && t >= 41.85 && t < 42.9; coinsL2.visible = sid === 'lend' && t >= 42.9;
    if (coinsL1.visible) coinsL1.scale.setScalar(Math.max(.01, smooth(41.85, 42.1, t))); if (coinsL2.visible) coinsL2.scale.setScalar(Math.max(.01, smooth(42.9, 43.1, t)));
    // the shaft of light: on the one who swears (soft), on the widow and the child (22:23), on the poor man (22:27), on all of them at the end
    { const SH = { swear: [-4.4, 4.1, 0.28, 19.5, 20.2, 22.6, 23.4], cry: [4.7, 10.45, .6, 35.9, 36.6, 37.9, 38.0], listen: [4.7, 10.45, .95, 38.0, 38.3, 40.4, 40.9], cry2: [-4.4, 3.95, .8, 55.2, 55.9, 57.8, 58.0], equal: [5.6, 10.0, .75, 58.2, 59.2, 62.0, 62.9] };
      const o = SH[sid]; if (o) { const k = o[2] * ON(t, o[3], o[4], o[5], o[6]), y = hC(o[0], o[1]); shaftM.visible = k > .01; shaftM.position.set(o[0], y + 2.1, o[1]); shaftM.material.opacity = .085 * k; shaftP.visible = k > .01; shaftP.position.set(o[0], y + .08, o[1]); shaftP.material.opacity = .2 * k; shaftL.position.set(o[0] + .05, y + 1.05, o[1] + .35); shaftL.intensity = (sid === 'cry2' ? .3 : .6) * k; }
      else { shaftM.visible = false; shaftP.visible = false; shaftL.intensity = 0; } }
    // the cloak: in the hand of the poor man, then of the lender, then over the shoulders of the poor man
    hold(POOR, 1, cloakH1, [0, 1, 0], sid === 'pledge' && t >= 46.5 && t < 48.1);
    hold(LEND, 1, cloakH2, [0, 1, 0], (sid === 'pledge' && t >= 48.1) || sid === 'sunset');
    cloakD.visible = ((sid === 'sleep' && t >= 52.0) || sid === 'cry2' || sid === 'equal');
    bundleT.visible = sid === 'thief' && t < 6.15; bundleF.visible = ['turn', 'stranger', 'egypt'].includes(sid);
    hold(SHEP, 1, stSh, [.04, 1, 0], sid === 'graze' || sid === 'fire');
    shaftM.scale.set(sid === 'equal' ? 2.0 : 1, 1, sid === 'equal' ? 2.0 : 1);
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = @@LF@@;
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
  };
  const exoDust = t => { const k = ON(t, 0.3, 1.2, 60.0, 62.0); dust.update(t, .55 * k, [5.4, .3, 6.6]); dustR.update(t, .45 * k, [8.0, .2, 6.5]); };
