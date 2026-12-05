  // ---- Exodus 23: the places and the objects of the laws (cinematic interpretation: Scripture gives none of the shapes). The meeting ground at the mountain (the seat of Moses, the tents of the camp, the open ground east of the camp), the mud-brick houses of the lane (the settled life the laws look ahead to; the court of the elders, the neighbors, the rest of the seventh day), the field of grain (six years of sowing and harvest, the seventh year fallow, the gleaning of the poor), a bench and a pouch (the bribe), sacks on a donkey, the three offerings of the pilgrim feasts and a pillar of light on the way (the angel before them).
  const CAMP = [4.0, 8.9];
@@OCC@@
  const SEAT = [8.6, 6.3], GRF = [-5.6, 9.6], STEP = [-4.4, 3.82], LIGHTP = [9.5, 6.7], FALLP = [-2.55, 4.6];
  for (const [cx, cz, cr] of [[CAMP[0], CAMP[1], 4.4], [SEAT[0], SEAT[1], 3.0], [-4.4, 4.2, 3.4], [GRF[0], GRF[1], 4.2], [9.0, 9.4, 1.8]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
@@CRACKS@@
@@TENTS@@
@@SEAT@@
  // ---- the field of grain (23:10-11): twelve cells. Ripe grain (six years of sowing and harvest), stubble where the reaper has cut, and the wild growth of the seventh year (the land lies fallow; the poor may eat from it)
  const FCOLS = 4, FROWS = 3, FX0 = -7.8, FZ0 = 8.0, FDX = 1.1, FDZ = 1.07;
  const fieldG = new THREE.Group(); g.add(fieldG);
  const CELLS = [];
  for (let j = 0; j < FROWS; j++) for (let i = 0; i < FCOLS; i++) {
    const cx = FX0 + (i + .5) * FDX, cz = FZ0 + (j + .5) * FDZ, y0 = hC(cx, cz), rr = rng(7300 + j * 10 + i), bg = new GB(rr), bs = new GB(rr), bw = new GB(rr);
    for (let a = 0; a < 8; a++) for (let c = 0; c < 8; c++) {
      const x = (a - 3.5) * .125 + (rr() - .5) * .07, z = (c - 3.5) * .125 + (rr() - .5) * .07, y = hC(cx + x, cz + z) - y0, h = .3 + .1 * rr(), tx = (rr() - .5) * .2, tz = (rr() - .5) * .2;
      bg.box(rr() < .5 ? '#c8a448' : '#d2b052', [x, y + h / 2, z], [.014, h, .014], [tx, 0, tz], .004);
      bg.box(rr() < .5 ? '#e0bc58' : '#d8b050', [x + tz * .1, y + h + .02, z - tx * .1], [.03, .08, .03], [tx, rr() * 3, tz], .004);
      bs.box(rr() < .5 ? '#a8884a' : '#b8964e', [x, y + .045, z], [.016, .09, .016], [tx * .5, 0, tz * .5], .004);
      // the wild growth: sparse green blades, a few flowers, a few tall ears the poor can pick
      const q = rr();
      if (q < .34) bw.box(rr() < .5 ? '#7a9a4c' : '#8aa858', [x, y + .08 + .06 * rr(), z], [.016, .16 + .12 * rr(), .016], [tx, 0, tz], .004);
      else if (q < .44) { const h2 = .12 + .1 * rr(); bw.box('#6a8a42', [x, y + h2 / 2, z], [.012, h2, .012], [tx * .5, 0, tz * .5], .003); bw.box(rr() < .5 ? '#f0e8c0' : '#e8c860', [x, y + h2 + .02, z], [.04, .03, .04], [0, rr() * 3, 0], .004); }
      else if (q < .54) { const h2 = .3 + .08 * rr(); bw.box('#c8a448', [x, y + h2 / 2, z], [.012, h2, .012], [tx, 0, tz], .004); bw.box('#e0bc58', [x + tz * .1, y + h2 + .02, z - tx * .1], [.028, .075, .028], [tx, rr() * 3, tz], .004); }
    }
    const grain = new THREE.Mesh(bg.build(), lam), stub = new THREE.Mesh(bs.build(), lam), wild = new THREE.Mesh(bw.build(), lam); stub.visible = false; wild.visible = false;
    for (const m of [grain, stub, wild]) { m.position.set(cx, y0, cz); fieldG.add(m); }
    CELLS.push({ i, j, cx, cz, grain, stub, wild, y: y0, tc: 32.0 + .6 * i + .05 * j });   // the reaper cuts the first three columns, one after the other (31.9-33.4)
  }
  // ---- the sheaves the reaper leaves behind him (23:10): they stand where the grain was cut
  const mkSheaf = (x, z, sd) => { const rr = rng(sd), b = new GB(rr);
    for (let k = 0; k < 16; k++) { const an = k / 16 * TAU + rr() * .2, lean = .16 + .06 * rr(), h = .26 + .03 * rr(), r0 = .02 + .5 * h * lean;
      b.box(k % 3 ? '#d2b052' : '#c8a448', [Math.cos(an) * r0, h / 2, Math.sin(an) * r0], [.015, h, .015], [Math.sin(an) * lean, 0, -Math.cos(an) * lean], .004);
      b.box('#e0bc58', [Math.cos(an) * (r0 * 2.1), h + .012, Math.sin(an) * (r0 * 2.1)], [.028, .06, .028], [Math.sin(an) * lean, rr() * 3, -Math.cos(an) * lean], .004); }
    b.box('#8a6a3a', [0, .11, 0], [.1, .025, .1], [0, .4, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z), z); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const SHEAF = [[-7.25, 8.75], [-6.7, 10.35], [-6.15, 8.8], [-5.6, 10.4], [-5.05, 8.8]].map(([x, z], k) => ({ m: mkSheaf(x, z, 7350 + k), t0: 32.3 + .3 * k }));
  // ---- the three offerings of the feasts (23:14-17), on woven mats in a row at the meeting ground: flat loaves of unleavened bread, the sheaves of the harvest, jars and grapes of the ingathering
  const FEA = [[6.0, 7.55], [6.95, 7.55], [7.9, 7.55]];
  const feastG = new THREE.Group(); g.add(feastG);
  { const b = new GB(rng(7360));
    for (const [x, z] of FEA) { const y = hC(x, z) + .006; b.box('#6a3a2a', [x, y, z], [.62, .008, .4], [0, 0, 0], .001); b.box('#a8564a', [x, y + .006, z], [.57, .008, .35], [0, 0, 0], .001);
      for (const q of [-.3, -.1, .1, .3]) b.box('#6a3a2a', [x + q * .55, y + .011, z], [.03, .004, .33], [0, 0, 0], .0005); }
    // unleavened bread: flat round loaves, a stack and a few beside it
    { const [x, z] = FEA[0], y = hC(x, z) + .02; for (let k = 0; k < 5; k++) b.add(G.cyl6, k % 2 ? '#e2cc94' : '#d8c088', [x - .1, y + .012 * k, z], [.075, .01, .075], [0, k * .6, 0], .002);
      for (const [dx, dz] of [[.1, .08], [.14, -.07], [.02, -.12]]) b.add(G.cyl6, '#dcc68c', [x + dx, y - .005, z + dz], [.07, .008, .07], [0, dx * 9, 0], .002); }
    // the jars and the grapes
    { const [x, z] = FEA[2], y = hC(x, z) + .02; for (const [dx, dz, sc] of [[-.14, .02, 1], [.14, -.04, .85]]) { b.add(G.cylT, '#a8683c', [x + dx, y, z + dz], [.06 * sc, .13 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#8a4a28', [x + dx, y + .13 * sc, z + dz], [.032 * sc, .035 * sc, .032 * sc], [0, 0, 0], .005); }
      for (let k = 0; k < 14; k++) { const a2 = k * 2.4, r2 = .02 + .035 * (k % 4) / 3; b.add(G.ico0, k % 3 ? '#5a3a6a' : '#6a4a7a', [x + .01 + Math.cos(a2) * r2, y + .025 + .02 * (k % 4), z + .06 + Math.sin(a2) * r2], [.022, .022, .022], [k, a2, 0], .003); } }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; feastG.add(m); }
  const harvestS = mkSheaf(FEA[1][0] - .08, FEA[1][1] + .02, 7370), harvestS2 = mkSheaf(FEA[1][0] + .1, FEA[1][1] - .06, 7371), harvestS3 = mkSheaf(FEA[1][0] + .02, FEA[1][1] + .12, 7372);
  // ---- the bench of the elder at the court (23:2-3, 23:6-8) and the pouch of the bribe (23:8): a low stone seat before the door, a leather pouch with a tie
  const BENCHP = [-4.3, 3.92];
  const benchM = (() => { const b = new GB(rng(7380)), x = BENCHP[0], z = BENCHP[1], y = hC(x, z); b.box('#8a7a68', [x, y + .045, z], [.3, .09, .2], [0, 0, 0], .01); b.box('#a09080', [x, y + .095, z], [.32, .018, .22], [0, 0, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const pouchM = (() => { const b = new GB(rng(7381)); b.add(G.ico0, '#7a4a2a', [0, -.115, 0], [.045, .05, .04], [0, 0, 0], .008); b.box('#d8c090', [0, -.075, 0], [.03, .012, .03], [0, 0, 0], .002); b.add(G.cyl6, '#e0c060', [.03, -.095, .02], [.014, .004, .014], [0, 0, .6], .001);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  // ---- the load of the donkey (23:5): two sacks on a wooden frame, which ride on its back (they are children of the donkey, added where the donkey is made)
  const mkSacksM = () => { const b = new GB(rng(7382)); b.box('#7a5a38', [0, .26, 0], [.32, .035, .12], [0, 0, 0], .004);
    for (const s of [-1, 1]) { b.box('#c4a878', [.06 * s, .33, .0], [.12, .15, .1], [0, 0, 0], .02); b.box('#b89868', [.06 * s, .42, .0], [.08, .03, .07], [0, 0, 0], .01); b.box('#8a6a3a', [.06 * s, .405, .0], [.09, .012, .075], [0, 0, 0], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; return m; };
  // ---- the pillar of light on the way (23:20, cinematic interpretation of the angel who goes before them): a wide soft shaft, a narrow bright core, a pool of light on the ground, a glow at its top, and a few motes of gold that rise in it
  const pillarW = new THREE.Mesh(new THREE.CylinderGeometry(.5, 1.05, 5.0, 20, 1, true), new THREE.MeshBasicMaterial({ color: 0xffe0a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
  const pillarC = new THREE.Mesh(new THREE.CylinderGeometry(.16, .34, 5.0, 16, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff4d0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false }));
  for (const m of [pillarW, pillarC]) { m.renderOrder = 5; m.frustumCulled = false; m.visible = false; g.add(m); }
  const pillarP = spriteGlow(0, 0, 0, 2.8, 0xffe0a8, 0), pillarT = spriteGlow(0, 0, 0, 3.0, 0xfff0c8, 0); g.add(pillarP, pillarT);
  const pillarL = new THREE.PointLight(0xffd890, 0, 6.0, 1.3); g.add(pillarL);
  const moteL = makeMotes({ n: 70, area: [1.6, 3.4, 1.6], size: .05, v: .45, seed: 7390, color: 0xffe8b0 }); g.add(moteL.mesh);
  // ---- the rumor (23:1, cinematic interpretation of a false report): a small cool light that passes from head to head along the whispering row and grows as it goes
  const RUM = [[5.45, 7.5], [6.0, 7.5], [6.55, 7.5], [7.1, 7.5]];
  const rumorG = spriteGlow(0, 0, 0, .3, 0xb8a0d8, 0); g.add(rumorG);
  // ---- the cloak of the poor man (the poor man of Episode 72, the one whose cloak was returned before sunset): he wears it on his shoulders
  const cloakD = (() => { const b = new GB(rng(7281));
    b.box('#8a6a4a', [0, .5, -.1], [.4, .72, .05], [.05, 0, 0], .05); b.box('#8a6a4a', [0, .89, 0], [.46, .09, .25], [0, 0, 0], .04);
    b.box('#c8b080', [0, .86, 0], [.47, .03, .26], [0, 0, 0], .01); b.box('#c8b080', [0, .3, -.115], [.41, .03, .05], [.05, 0, 0], .01);
    for (const s of [-1, 1]) b.box('#8a6a4a', [.2 * s, .6, .04], [.06, .5, .2], [0, 0, .08 * s], .03);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; return m; })();
  // ---- the exoProps hook: which of these stand in the shot
  const exoProps = t => {
@@HEAD@@
    // ---- Exodus 23: which places stand in the shot
    const LANE = ['court', 'bribe', 'stray', 'return', 'fallen', 'work', 'rest'], FIELD = ['harvest', 'fallow', 'gleaning'];
    const inLane = LANE.includes(sid) || FIELD.includes(sid);
    HOUSES.forEach((h, k) => { h.grp.visible = inLane && !(k >= 3); h.door.rotation.y = 1.45; h.mL.visible = h.mR.visible = h.mT.visible = false; });
    CMT.forEach(m => { m.visible = !inLane && !['report', 'crowd', 'pilgrims', 'feasts', 'angel'].includes(sid); });   // the tents of the camp are not in the lane of the houses, and they stand away from the open ground where the people gather
    seatM.visible = sid === 'hall'; seatM.position.set(SEAT[0], hC(SEAT[0], SEAT[1]), SEAT[1]); seatM.rotation.y = faceTo(SEAT, [SEAT[0] - 1, SEAT[1]]);
    // the field: ripe, cut, then wild
    { fieldG.visible = FIELD.includes(sid);
      CELLS.forEach(c => { const cut = sid === 'harvest' ? smooth(c.tc, c.tc + .5, t) : 0, wl = sid === 'harvest' ? 0 : 1;
        c.grain.visible = sid === 'harvest' && cut < .85; c.grain.scale.y = Math.max(.05, 1 - cut * .95); c.stub.visible = sid === 'harvest' && cut > .5; c.wild.visible = wl > .5 && fieldG.visible; });
      SHEAF.forEach(o => { o.m.visible = sid === 'harvest' && t >= o.t0; if (o.m.visible) o.m.scale.setScalar(Math.max(.01, smooth(o.t0, o.t0 + .25, t))); }); }
    // the court: the bench, the pouch
    benchM.visible = sid === 'court' || sid === 'bribe';
    // the feasts: the mats and the offerings
    feastG.visible = sid === 'feasts'; harvestS.visible = harvestS2.visible = harvestS3.visible = sid === 'feasts';
    // the pillar of light (the angel before them), and the motes that rise in it
    { const k = (sid === 'angel' ? ON(t, 55.6, 56.9, 59.7, 59.9) : sid === 'follow' ? ON(t, 59.8, 60.0, 62.4, 62.9) : 0) * (sid === 'follow' ? .85 : 1), y = hC(LIGHTP[0], LIGHTP[1]), fl = .94 + .06 * Math.sin(t * 5.1);
      pillarW.visible = pillarC.visible = k > .01; pillarW.position.set(LIGHTP[0], y + 2.5, LIGHTP[1]); pillarC.position.set(LIGHTP[0], y + 2.5, LIGHTP[1]); pillarW.material.opacity = .13 * k * fl; pillarC.material.opacity = .2 * k * fl;
      pillarP.visible = pillarT.visible = k > .01; pillarP.position.set(LIGHTP[0], y + .1, LIGHTP[1]); pillarP.material.opacity = .42 * k * fl; pillarT.position.set(LIGHTP[0], y + 4.4, LIGHTP[1]); pillarT.material.opacity = .22 * k;
      pillarL.position.set(LIGHTP[0] - .8, y + 1.2, LIGHTP[1] + .2); pillarL.intensity = 1.9 * k * fl;
      moteL.update(t, k > .01 ? .9 * k : 0, [LIGHTP[0], y + 1.6, LIGHTP[1]]); }
    // the rumor: from head to head while the four whisper (report 1.95-3.7), a little larger at every step
    { const on = sid === 'report' && t > 1.9 && t < 3.9; rumorG.visible = on;
      if (on) { const u = clamp((t - 2.05) / 1.5, 0, .9999) * 3, i0 = Math.floor(u), f0 = smooth(0, 1, u - i0), a0 = RUM[i0], a1 = RUM[Math.min(3, i0 + 1)], x = lerp(a0[0], a1[0], f0), z = lerp(a0[1], a1[1], f0), sz = .2 + .09 * u + .03 * Math.sin(t * 9);
        rumorG.position.set(x, hC(x, z) + .56 + .06 * Math.sin(f0 * Math.PI), z); rumorG.scale.set(sz, sz, 1); rumorG.material.opacity = .85 * smooth(1.9, 2.2, t) * (1 - smooth(3.5, 3.9, t)); } }
    // what is held in the hands: the pouch of the bribe, the staffs of the pilgrims, the bundles of the foreigner and of the worker; the cloak on the shoulders of the poor man
    hold(RICH, 1, pouchM, [0, 1, 0], sid === 'bribe' && t >= 11.7 && t < 13.9);
    STP.forEach((o, k) => hold(o.f, 1, o.m, [.04, 1, 0], sid === 'pilgrims' || sid === 'feasts' || sid === 'follow'));
    hold(SHEP, 1, stSh, [.04, 1, 0], sid === 'harvest' || sid === 'fallow' || sid === 'gleaning');
    bundleF.visible = ['stranger', 'egypt'].includes(sid); bundleW.visible = sid === 'work';
    cloakD.visible = ['court', 'gleaning', 'fallow'].includes(sid);
    // the load rides on the donkey until it is lifted off (21.7)
    { const on = sid === 'fallen' && t < 22.0, up = smooth(21.0, 21.8, t); loadD.visible = on; loadD.position.set(FALLP[0] + .06 + .12 * up, hC(FALLP[0], FALLP[1] - .22) + .02 + .38 * up, FALLP[1] - .22); loadD.rotation.set(0, .5 + .4 * up, 0); loadD.scale.setScalar(.55 * (1 - .55 * smooth(21.7, 22.0, t))); }
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = @@LF@@;
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
  };
  const exoDust = t => { const k = ON(t, 0.3, 1.2, 60.0, 62.0); dust.update(t, .55 * k, [5.4, .3, 6.6]); dustR.update(t, .45 * k, [8.0, .2, 6.5]); };
