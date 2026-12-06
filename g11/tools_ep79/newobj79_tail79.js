  // ================================ Exodus 29 (29:1-46): the consecration of the priests and the daily offering
  // Scripture: the rite for making Aaron and his sons priests (29:1-37): they are brought to the entrance of the tent of meeting and washed with water (29:4); Aaron is dressed in the holy garments (29:5-6) and anointed with the oil poured on his head (29:7);
  // his sons are dressed in tunics, sashes and caps, and the priesthood is theirs by a perpetual statute (29:8-9); for seven days offerings are made to consecrate them (29:35-37). The daily offering (29:38-42): two yearling lambs a day, one in the morning and one at twilight,
  // each with a tenth of an ephah of fine flour mixed with a quarter of a hin of crushed olive oil and a quarter of a hin of wine as a drink offering, at the entrance of the tent of meeting. There the LORD will meet Israel and speak, and the place will be made holy by his glory (29:42-43);
  // he will dwell among the Israelites and be their God, and they will know that he brought them out of Egypt, to dwell among them (29:45-46).
  // Cinematic interpretation (Scripture gives the rite, not the pictures): how the washing, the dressing and the pouring of oil look, the lambs standing calmly (no killing, no blood is shown or described), the flour, the oil and the wine poured out, the seven gold sparks for the seven days,
  // the warm light of the glory gathering over the tent, the camp at dusk and at night. The tent of Exodus 26, the court and the altar of Exodus 27 and the garments of Exodus 28 are the finished pieces of the previous episodes.
  const WGOLD = 0xffe0a0;
  // ---------------- the water of the washing (29:4): a small jar in Moses' hand, a thin clear stream, a cool glint where it lands
  const waJar = mkM(9940, b => { b.add(G.cylT, '#a8845c', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#8a6a46', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#a8d8f0', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  waJar.geometry.translate(0, -.23, 0); waJar.scale.setScalar(.65);
  const waStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xb4e0f8, toneMapped: false })); waStr.visible = false; g.add(waStr);
  const waGl = spriteGlow(0, 0, 0, .15, '#c8ecff', 0); waGl.visible = false; g.add(waGl);
  // ---------------- the wine (29:40): a dark jug in Aaron's hand, a thin red stream
  const wiJar = mkM(9941, b => { b.add(G.cylT, '#5a2a2a', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#4a2222', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#a82a3a', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  wiJar.geometry.translate(0, -.23, 0); wiJar.scale.setScalar(.65);
  const wiStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xa82838, toneMapped: false })); wiStr.visible = false; g.add(wiStr);
  const wiGl = spriteGlow(0, 0, 0, .15, '#e06070', 0); wiGl.visible = false; g.add(wiGl);
  // ---------------- the flour (29:40): a low wooden stand north-west of the altar with a bowl of fine flour
  const FLP9 = [9.72, 4.2];
  const flStand = mkM(9942, b => { b.box('#8c6a42', [0, .13, 0], [.2, .018, .2], [0, 0, 0], .02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .08, .063, sz * .08], [.02, .126, .02], [0, 0, 0], .02);
    b.add(G.cylT, '#9a7a4a', [0, .139, 0], [.085, .035, .085], [0, 0, 0], .02); b.add(G.cylT, '#7a5a34', [0, .139, 0], [.088, .012, .088], [0, 0, 0], .02); }, true);
  flStand.position.set(FLP9[0], FC, FLP9[1]);
  const flFlour = mkM(9943, b => { b.add(G.ico1, '#f6efdc', [0, .172, 0], [.072, .03, .072], [0, 0, 0], .02); b.add(G.ico0, '#efe6d0', [.015, .19, -.01], [.04, .025, .04], [0, .4, 0], .03); }, false);
  flFlour.position.set(FLP9[0], FC, FLP9[1]);
  const flOil = spriteGlow(FLP9[0], FC + .2, FLP9[1], .16, '#ffd870', 0); flOil.visible = false; g.add(flOil);
  // ---------------- the fire on the altar: three small flames above the rim, a warm light, a thin column of smoke rising straight up
  const AFY = FC + QH - .05;
  const flameC = new THREE.ConeGeometry(.026, .1, 5); flameC.translate(0, .05, 0);
  const AFL = [[0, 0, 1], [.1, .07, .8], [-.09, -.06, .85], [.04, -.1, .7], [-.06, .09, .72]].map(([x, z, s], i) => {
    const m = new THREE.Mesh(flameC, new THREE.MeshBasicMaterial({ color: i % 2 ? 0xffc060 : 0xffa040, toneMapped: false })); m.visible = false; g.add(m); return { m, x, z, s, i }; });
  const altGl = spriteGlow(AX, AFY + .12, AZ, .46, '#ffa850', 0); altGl.visible = false; g.add(altGl);
  const altGl2 = spriteGlow(AX, AFY + .08, AZ, .22, '#ffe090', 0); altGl2.visible = false; g.add(altGl2);
  const altL = new THREE.PointLight(0xff9a48, 0, 2.6, 1.5); g.add(altL); altL.position.set(AX, AFY + .22, AZ);
  const smokeAlt = makeMotes({ n: 30, area: [.12, .85, .12], size: .05, v: .16, seed: 79, color: 0x8a8076 }); g.add(smokeAlt.mesh);
  const sparkAlt = makeMotes({ n: 26, area: [.26, .5, .26], size: .014, v: .22, seed: 80, color: 0xffc860 }); g.add(sparkAlt.mesh);
  // ---------------- seven days (29:35): seven gold sparks rise from the altar one after the other
  const SEVEN = [0, 1, 2, 3, 4, 5, 6].map(k => { const s = spriteGlow(AX, AFY, AZ, .1, '#ffd880', 0); s.visible = false; g.add(s); return { s, k, t0: 24.05 + .3 * k, dx: (k - 3) * .045, dz: ((k * 5) % 7 - 3) * .03 }; });
  // ---------------- the glory (29:43-45): a warm light gathers over the tent, gold motes drift down around it
  const TCX = TC[0], TCZ = TC[1];
  const gloA = spriteGlow(TCX + .4, FY + 1.0, TCZ, 2.6, '#ffe2a8', 0); gloA.visible = false; g.add(gloA);
  const gloB = spriteGlow(TCX + .6, FY + .55, TCZ, 1.5, '#ffd890', 0); gloB.visible = false; g.add(gloB);
  const gloC = spriteGlow(XE + .1, FY + .35, TCZ, .9, '#fff0cc', 0); gloC.visible = false; g.add(gloC);
  const gloL = new THREE.PointLight(0xffd890, 0, 4.2, 1.3); g.add(gloL); gloL.position.set(XE + .5, FY + .9, TCZ);
  const gloM = makeMotes({ n: 70, area: [2.4, 1.5, 1.7], size: .016, v: -.07, seed: 81, color: 0xffe0a0 }); g.add(gloM.mesh);
  // ---------------- the little pictures of the shot list: the priests wait, the lambs, the stand
  // the stage hooks of the world (one per shot; a pure function of t)
  const exo29 = t => {
    const sid = SID;
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    lampL.intensity = lampL.intensity / .45 * (.45 + .5 * smooth(35.5, 37.5, t));
    const dusk = smooth(35.5, 37.0, t), night = smooth(55.5, 57.0, t);
    gateLt.intensity = (.3 + 1.1 * dusk) * (.94 + .06 * Math.sin(t * 12.1));
    // ---- the stand with the flour, only in the shots of the flour and the wine
    const fl = sid === 'flour' || sid === 'wine' || sid === 'lambs' || sid === 'twilight' || sid === 'morning';
    flStand.visible = sid === 'flour'; flFlour.visible = sid === 'flour';
    // ---- the fire on the altar: it burns from the first offering (29:36) on, low in the morning, brighter at twilight, calm in the night
    const fk = smooth(23.5, 24.4, t) * (1 - .25 * smooth(33.0, 33.9, t)) * (1 + .3 * smooth(35.5, 36.7, t)) * (1 - .15 * night);
    AFL.forEach(o => { const f = (.8 + .12 * Math.sin(t * 11 + o.i * 2.3) + .08 * Math.sin(t * 19 + o.i)) * o.s * fk; o.m.visible = fk > .02; o.m.position.set(AX + o.x * .6, AFY + .03, AZ + o.z * .6); o.m.scale.set(.8 + .3 * fk, Math.max(.01, f * (.7 + .5 * fk)), .8 + .3 * fk); o.m.rotation.y = t * .7 + o.i; });
    altGl.visible = fk > .02; altGl.material.opacity = .55 * fk * (.92 + .08 * Math.sin(t * 9.1)); altGl2.visible = altGl.visible; altGl2.material.opacity = .7 * fk * (.9 + .1 * Math.sin(t * 13.3));
    altL.intensity = 1.5 * fk * (.92 + .08 * Math.sin(t * 12.7));
    smokeAlt.update(t, fk > .02 ? .85 * Math.min(1, fk) : 0, [AX, AFY + .08, AZ]); sparkAlt.update(t, .7 * fk * (1 - smooth(52.0, 54.0, t)), [AX, AFY + .06, AZ]);
    // ---- seven gold sparks
    SEVEN.forEach(o => { const u = (t - o.t0) / 1.4, on = u > 0 && u < 1; o.s.visible = on; if (!on) return; const e = u * u * (3 - 2 * u);
      o.s.position.set(AX + o.dx * (1 + e), AFY + .1 + .55 * e, AZ + o.dz * (1 + e)); o.s.material.opacity = .95 * Math.sin(Math.PI * Math.min(1, u * 1.15)); o.s.scale.setScalar(.1 + .05 * Math.sin(u * 3)); });
    // ---- the glory over the tent: from "I will meet you" (46.8) to the end, strongest at "my glory will make the place holy" (48.6-50.8)
    const gk = smooth(46.8, 49.2, t) * (.82 + .18 * smooth(50.8, 52.5, t));
    gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
    gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TCX + .3, FY + .1, TCZ]);
  };
  // ---------------- the dressing of the priests (a pure function of t): the garments of Exodus 28 on Aaron, tunics, sashes and caps on his sons
  const dressA9 = dressAaron, dressS9 = dressSon;
