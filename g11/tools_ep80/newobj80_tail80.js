  // ================================ Exodus 30 (30:1-38): the altar of incense, the census and the half-shekel, the bronze basin, the anointing oil, the incense
  // Scripture: a small altar of acacia wood overlaid with gold, one cubit square and two cubits high, with its horns of one piece, in front of the veil that hangs before the ark; Aaron burns fragrant incense on it every morning and every evening (30:1-10).
  // The census (30:11-16): every one numbered, twenty years old or more, gives a half-shekel as a ransom for his life; the rich shall give no more and the poor no less; the money is for the service of the tent of meeting.
  // The bronze basin, between the tent of meeting and the altar, filled with water: Aaron and his sons wash their hands and their feet before they enter the tent or approach the altar (30:17-21).
  // The holy anointing oil of myrrh, cinnamon, fragrant cane and cassia with olive oil (30:22-25); with it the tent, the ark, the table, the lampstand, the altars, the basin and the priests are anointed, and whatever touches them becomes holy (30:26-33).
  // The incense of storax, onycha, galbanum and frankincense in equal parts; some of it ground fine and put before the covenant in the tent of meeting (30:34-38).
  // Cinematic interpretation (Scripture gives the recipes and the rules, not the pictures): how the altar, the table of the census, the basin and the bowls look; the queue of the men and the two coins that fall side by side; the water, the oil, the pale smoke; the warm glow of what is made holy;
  // the heaps of the four spices that become equal; the night at the end. The tent, the court and the altar of Exodus 26-27 and the garments of Exodus 28 are the finished pieces of the previous episodes.
  // ---------------- a thin soft column of smoke: a row of pale puffs that rise, widen and fade (a pure function of t)
  const mkSmoke8 = (n, col) => { const arr = []; for (let i = 0; i < n; i++) { const s = spriteGlow(0, 0, 0, .05, col, 0); s.visible = false; g.add(s); arr.push(s); }
    return { update(t, k, x, y, z, H, W0, seed = 0) { arr.forEach((s, i) => { const u = (((t * .22 + i / n + seed) % 1) + 1) % 1, on = k > .01; s.visible = on; if (!on) return;
        s.position.set(x + .022 * Math.sin(t * 1.3 + i * 2.1 + seed * 5) * u + .01 * Math.sin(u * 9 + i), y + u * H, z + .018 * Math.cos(t * 1.1 + i * 1.7) * u); const sc = W0 * (.5 + 1.6 * u); s.scale.set(sc, sc, 1); s.material.opacity = .42 * k * Math.sin(Math.PI * u) ** 1.2; }); } }; };
  // ---------------- the altar of incense (30:1-3): acacia wood, overlaid with gold, one cubit square, two cubits high, horns of one piece with it
  const INC8 = [VX + .27, TC[1]], IW8 = .12, IH8 = .25, IT8 = SANY + IH8;
  const incWood = mkM(9970, b => { b.box('#8a5a30', [0, IH8 / 2, 0], [IW8, IH8, IW8], [0, 0, 0], .012); b.box('#7a4c28', [0, .01, 0], [IW8 + .016, .02, IW8 + .016], [0, 0, 0], .012); }, true);
  incWood.position.set(INC8[0], SANY, INC8[1]);
  const incGold = mkM(9971, b => { const A = '#e8bc44', B = '#f4d060';
    for (const s of [-1, 1]) { b.box(A, [s * (IW8 / 2 + .003), IH8 / 2, 0], [.006, IH8 - .02, IW8 + .004], [0, 0, 0], .008); b.box(A, [0, IH8 / 2, s * (IW8 / 2 + .003)], [IW8 + .004, IH8 - .02, .006], [0, 0, 0], .008); }
    b.box(B, [0, IH8 + .004, 0], [IW8 + .034, .012, IW8 + .034], [0, 0, 0], .008);
    for (const s of [-1, 1]) { b.box(B, [s * (IW8 / 2 + .017), IH8 + .016, 0], [.008, .016, IW8 + .034], [0, 0, 0], .008); b.box(B, [0, IH8 + .016, s * (IW8 / 2 + .017)], [IW8 + .034, .016, .008], [0, 0, 0], .008); }
    for (const s of [-1, 1]) { b.box(B, [s * (IW8 / 2 + .007), IH8 * .78, 0], [.012, .014, IW8 + .02], [0, 0, 0], .008); b.box(B, [0, IH8 * .78, s * (IW8 / 2 + .007)], [IW8 + .02, .014, .012], [0, 0, 0], .008); }
    b.box(B, [0, .012, 0], [IW8 + .03, .024, IW8 + .03], [0, 0, 0], .008); }, true);
  incGold.position.set(INC8[0], SANY, INC8[1]);
  const incHorn = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sz], k) => { const m = mkM(9972 + k, b => { b.box('#f4d060', [0, .022, 0], [.022, .044, .022], [0, 0, 0], .008); b.box('#ffe27a', [0, .048, 0], [.014, .012, .014], [0, 0, 0], .006); }, true);
    m.position.set(INC8[0] + sx * (IW8 / 2 + .012), IT8 + .02, INC8[1] + sz * (IW8 / 2 + .012)); return m; });
  const incPan = mkM(9976, b => { b.add(G.cylT, '#c8963a', [0, 0, 0], [.036, .014, .036], [0, 0, 0], .008); b.add(G.cyl6, '#3a2a20', [0, .014, 0], [.03, .003, .03], [0, 0, 0], .006); }, true);
  incPan.position.set(INC8[0], IT8 + .03, INC8[1]);
  const incEm = spriteGlow(INC8[0], IT8 + .05, INC8[1], .12, '#ff9a48', 0); incEm.visible = false; g.add(incEm);
  const incEm2 = spriteGlow(INC8[0], IT8 + .045, INC8[1], .05, '#ffe090', 0); incEm2.visible = false; g.add(incEm2);
  const incGl = spriteGlow(INC8[0], IT8 - .04, INC8[1], .5, '#ffe2a8', 0); incGl.visible = false; g.add(incGl);       // the glow of the altar when it is made holy
  const incL = new THREE.PointLight(0xff9a48, 0, 1.6, 1.6); g.add(incL); incL.position.set(INC8[0] + .03, IT8 + .1, INC8[1]);
  const incSmoke = mkSmoke8(20, '#e6dccb'), nightSmoke = mkSmoke8(16, '#cfc6b8');
  const arkGl8 = spriteGlow(AK[0] + .02, SANY + .22, AK[1], 1.1, '#ffe2a8', 0); arkGl8.visible = false; g.add(arkGl8);    // the glow of the ark when it is anointed
  // ---------------- the census: a table west of the court where the half-shekel is received, a bowl with the silver, the coins
  const CT8 = [5.3, 6.25], CTY = hC(CT8[0], CT8[1]), CTT = CTY + .222;
  const ctTab = mkM(9980, b => { b.box('#8c6a42', [0, .21, 0], [.23, .024, .56], [0, 0, 0], .02); b.box('#9a7a4c', [0, .224, 0], [.2, .006, .52], [0, 0, 0], .015);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .095, .08, sz * .245], [.024, .27, .024], [0, 0, 0], .02); }, true);
  ctTab.position.set(CT8[0], CTY, CT8[1]);
  const ctBowl = mkM(9981, b => { b.add(G.cyl6, '#9a5a2c', [0, 0, 0], [.04, .012, .04], [0, 0, 0], .01); b.add(G.cyl6, '#b8763a', [0, .012, 0], [.056, .014, .056], [0, 0, 0], .01); b.add(G.cyl6, '#c4823e', [0, .026, 0], [.066, .012, .066], [0, 0, 0], .01); b.add(G.cyl6, '#2e2218', [0, .038, 0], [.056, .002, .056], [0, 0, 0], .006); }, true);
  ctBowl.position.set(CT8[0], CTT, CT8[1]);
  const ctPile = mkM(9982, b => { const r = rng(9983); for (let i = 0; i < 22; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * .042, y = .038 + .006 * (i % 4) + .01 * (1 - d / .042); b.add(G.cyl6, i % 3 ? '#dfe3ea' : '#c8ced8', [Math.cos(a) * d, y, Math.sin(a) * d], [.014, .0035, .014], [(r() - .5) * .7, r() * 3, (r() - .5) * .7], .004); } }, false);
  ctPile.position.set(CT8[0], CTT, CT8[1]);
  const mkCoin8 = sd => mkM(sd, b => { b.add(G.cyl6, '#e8ecf2', [0, 0, 0], [.012, .0035, .012], [0, 0, 0], .002); }, false);
  const coin8 = [mkCoin8(9984), mkCoin8(9985), mkCoin8(9986)];
  const ctGl = spriteGlow(CT8[0], CTT + .05, CT8[1], .2, '#e8f0ff', 0); ctGl.visible = false; g.add(ctGl);
  const ctGl2 = spriteGlow(CT8[0], CTT + .05, CT8[1], .13, '#ffffff', 0); ctGl2.visible = false; g.add(ctGl2);
  // ---------------- the bronze basin (30:17-18): on a stand of bronze, between the tent of meeting and the altar; water poured in; a cool glint
  const BSN = [9.72, TC[1]], BH8 = .2;
  const bsnM = mkM(9990, b => { b.add(G.cyl6, '#9a5c2e', [0, 0, 0], [.062, .012, .062], [0, 0, 0], .008); b.add(G.cyl6, '#b8763a', [0, .012, 0], [.026, .12, .026], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .13, 0], [.044, .012, .044], [0, 0, 0], .008);
    b.add(G.cyl6, '#b8763a', [0, .138, 0], [.075, .014, .075], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .152, 0], [.098, .016, .098], [0, 0, 0], .008); b.add(G.cyl6, '#d8924a', [0, .168, 0], [.112, .014, .112], [0, 0, 0], .008); b.add(G.cyl6, '#e0a058', [0, .182, 0], [.118, .008, .118], [0, 0, 0], .008);
    b.add(G.cyl6, '#2a1e14', [0, .186, 0], [.104, .003, .104], [0, 0, 0], .006); }, true);
  bsnM.position.set(BSN[0], FC, BSN[1]);
  const bsnW = new THREE.Mesh(new THREE.CylinderGeometry(.104, .104, .004, 18), new THREE.MeshBasicMaterial({ color: 0x8cc8ec, transparent: true, opacity: .88, toneMapped: false })); bsnW.visible = false; g.add(bsnW);
  const bsnGl = spriteGlow(BSN[0], FC + BH8 + .02, BSN[1], .3, '#c8ecff', 0); bsnGl.visible = false; g.add(bsnGl);
  // ---------------- the table of the perfumer (30:22-25, 30:34-36): in the court south of the altar; the bowls of the spices, the bowl for mixing, the jar of olive oil, the mortar
  const SPT8 = [10.55, 6.12], SPX = (k) => SPT8[0] + k;
  const spTab = mkM(9991, b => { b.box('#8c6a42', [0, .185, 0], [.66, .024, .24], [0, 0, 0], .02); b.box('#9a7a4c', [0, .199, 0], [.63, .006, .21], [0, 0, 0], .015);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .3, .085, sz * .095], [.026, .17, .026], [0, 0, 0], .02); }, true);
  spTab.position.set(SPT8[0], FC, SPT8[1]);
  const SPY = FC + .202;
  // a small bowl with a heap: spice kinds: myrrh (dark resin lumps), cinnamon (rolled bark), fragrant cane (green-brown reeds), cassia (red-brown bark); storax (amber lumps), onycha (cream shells), galbanum (olive gum), frankincense (pale tears)
  const bowlB = (b, col, rim) => { b.add(G.cyl6, col, [0, 0, 0], [.03, .01, .03], [0, 0, 0], .008); b.add(G.cyl6, rim, [0, .01, 0], [.042, .012, .042], [0, 0, 0], .008); b.add(G.cyl6, col, [0, .022, 0], [.05, .01, .05], [0, 0, 0], .008); b.add(G.cyl6, '#2a1e14', [0, .031, 0], [.042, .002, .042], [0, 0, 0], .006); };
  const heapB = (b, cols, sd, kind) => { const r = rng(sd); for (let i = 0; i < 14; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * .03, y = .034 + .02 * (1 - d / .03) * (.6 + .4 * r());
      if (kind === 'stick') b.box(cols[i % cols.length], [Math.cos(a) * d * .7, y + .006, Math.sin(a) * d * .7], [.05, .007, .007], [0, r() * 3, (r() - .5) * .5], .004);
      else b.add(G.ico0, cols[i % cols.length], [Math.cos(a) * d, y, Math.sin(a) * d], [.012 + .006 * r(), .01 + .005 * r(), .012 + .006 * r()], [r() * 3, r() * 3, 0], .006); } };
  const mkSpice = (sd, col, rim, cols, kind) => { const bw = mkM(sd, b => bowlB(b, col, rim), true), hp = mkM(sd + 1, b => heapB(b, cols, sd + 2, kind), false); return { bw, hp }; };
  const SPKX = [-.25, -.15, -.05, .05];       // the places of the four bowls along the table
  const SPICE1 = [mkSpice(9992, '#6a4a30', '#8a6244', ['#4a2a1a', '#5a3220', '#6a3a24'], 'lump'), mkSpice(9996, '#7a5030', '#9a6a40', ['#b8743c', '#c88448', '#a8642c'], 'stick'),
    mkSpice(10000, '#6a5a38', '#8a7648', ['#8a9a4a', '#a8a458', '#7a8a3c'], 'stick'), mkSpice(10004, '#6a4030', '#8a5640', ['#8a4a2a', '#9a5632', '#7a3a1e'], 'stick')];
  const SPICE2 = [mkSpice(10010, '#6a5030', '#8a6a40', ['#b8742a', '#c8842e', '#a8641e'], 'lump'), mkSpice(10014, '#7a6a50', '#9a8664', ['#efe6d0', '#e4d8bc', '#f4ecd8'], 'lump'),
    mkSpice(10018, '#5a5a34', '#7a7a48', ['#8a8a3c', '#9a9a4a', '#7a7a30'], 'lump'), mkSpice(10022, '#7a6a50', '#9a8664', ['#f4ecd0', '#fff6dc', '#ece2c0'], 'lump')];
  SPICE1.forEach((o, k) => { o.bw.position.set(SPX(SPKX[k]), SPY, SPT8[1]); o.hp.position.set(SPX(SPKX[k]), SPY, SPT8[1]); });
  SPICE2.forEach((o, k) => { o.bw.position.set(SPX(SPKX[k]), SPY, SPT8[1]); o.hp.position.set(SPX(SPKX[k]), SPY, SPT8[1]); });
  const spGl = [0, 1, 2, 3].map(k => { const s = spriteGlow(SPX(SPKX[k]), SPY + .05, SPT8[1], .16, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const MIXP = [SPX(.2), SPT8[1]];
  const mixBw = mkM(10030, b => { b.add(G.cyl6, '#7a5030', [0, 0, 0], [.04, .012, .04], [0, 0, 0], .008); b.add(G.cyl6, '#9a6a40', [0, .012, 0], [.062, .016, .062], [0, 0, 0], .008); b.add(G.cyl6, '#b08050', [0, .028, 0], [.075, .014, .075], [0, 0, 0], .008); b.add(G.cyl6, '#2a1e14', [0, .041, 0], [.064, .002, .064], [0, 0, 0], .006); }, true);
  mixBw.position.set(MIXP[0], SPY, MIXP[1]);
  const mixOil = new THREE.Mesh(new THREE.CylinderGeometry(.063, .06, .006, 16), new THREE.MeshBasicMaterial({ color: 0xe8b83c, toneMapped: false })); mixOil.visible = false; g.add(mixOil);
  const mixGl = spriteGlow(MIXP[0], SPY + .06, MIXP[1], .22, '#ffd070', 0); mixGl.visible = false; g.add(mixGl);
  const olJar = mkM(10031, b => { b.add(G.cylT, '#b8883a', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#a07030', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#f2c444', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  olJar.geometry.translate(0, -.23, 0); olJar.scale.setScalar(.65);
  const olStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false })); olStr.visible = false; g.add(olStr);
  const olGl = spriteGlow(0, 0, 0, .16, '#ffd070', 0); olGl.visible = false; g.add(olGl);
  const MOT = [SPX(.2), SPT8[1]];                  // the mortar of the incense stands where the bowl for the oil stood
  const fineDust = mkSmoke8(10, '#efe6d0');
  // ---------------- the little equal heaps (30:34): four heaps of different size that become the same size
  const HEAPK = [1.0, .72, 1.28, .84];            // the sizes the heaps start with
  // ---------------- the stage hook of the world (a pure function of t)
  const exo30 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    const ev = smooth(55.7, 57.5, t), night = smooth(58.5, 60.0, t);
    if (!inter) lampL.intensity = lampL.intensity / .45 * (.45 + .5 * ev);
    gateLt.intensity = (.3 + 1.1 * ev) * (.94 + .06 * Math.sin(t * 12.1));
    if (inter) { lampL.intensity *= .5; gateLt.intensity *= .45; }
    FLM.forEach(o => { if (o.gl.userData.s0 === undefined) o.gl.userData.s0 = o.gl.scale.x; o.gl.scale.setScalar(o.gl.userData.s0 * (inter ? .3 : 1)); });   // the lamp's glow is huge right next to the close cameras   // the roof is off in these shots and the camera is close to the veil: keep it from burning out
    // ---- the altar of incense: the wood (3.0), the gold (4.5-5.1), the horns (5.0-5.5)
    { const uW = smooth(2.9, 3.7, t), uG = smooth(4.5, 5.1, t); const on = t >= 2.9;
      incWood.visible = on; incWood.scale.set(1, nsm(uW), 1); incGold.visible = uG > .01; incGold.scale.set(1, nsm(uG), 1);
      incHorn.forEach((m, k) => { const u = smooth(5.0 + .12 * k, 5.35 + .12 * k, t); m.visible = u > .01; m.scale.setScalar(nsm(u)); m.position.y = IT8 + .02 + .05 * (1 - u); });
      { const u = Math.max(.55 * ON(t, 4.9, 5.2, 5.3, 5.6), .75 * ON(t, 40.25, 40.55, 40.85, 41.3)); incGl.visible = u > .01 && incWood.visible; incGl.material.opacity = u; incGl.position.set(INC8[0], IT8 - .06, INC8[1]); } }
    // ---- the incense burns on it (30:7-8): lit at 6.2; the light turns from morning to evening (7.6-8.5); once more before the covenant (56.4-)
    { const k1 = smooth(6.1, 6.6, t) * (1 - smooth(9.0, 9.1, t)), k3 = smooth(56.2, 57.0, t) * (1 - smooth(62.9, 63.0, t));
      const k = Math.max(k1, k3), fl = .86 + .08 * Math.sin(t * 11 + 1) + .06 * Math.sin(t * 19);
      const pan = t >= 5.6 && (t < 9.1 || (t >= 55.7 && t < 58.5)) && sid !== 'ark'; incPan.visible = pan && (sid === 'incense' || sid === 'covenant' || sid === 'altar');
      incEm.visible = incEm2.visible = incPan.visible && k > .01; incEm.material.opacity = .85 * k * fl; incEm2.material.opacity = .9 * k * fl; incL.intensity = .8 * k * fl;
      const sm = incPan.visible ? k : 0; incSmoke.update(t, sm, INC8[0], IT8 + .045, INC8[1], .75, .05, 0); }
    // ---- the glow of the ark (anointed, 39.6-40.4) and of the altar of incense (40.3-41.1)
    { const ua = Math.max(ON(t, 39.55, 39.85, 40.15, 40.8), .7 * ON(t, 56.9, 57.5, 58.3, 58.5));
      arkGl8.visible = ua > .01; arkGl8.material.opacity = .75 * ua * (.9 + .1 * Math.sin(t * 5)); }
    // ---- the census table (30:11-16): the bowl with the silver, the pile that grows with every coin
    { const on = t >= 9.0 && t < 23.2; ctTab.visible = on; ctBowl.visible = on; ctPile.visible = on;
      const n = 6 + (t >= 14.75 ? 1 : 0) + (t >= 18.85 ? 1 : 0) + (t >= 19.95 ? 1 : 0); ctPile.scale.set(1, .55 + .45 * n / 9, 1);
      const gl = ON(t, 14.4, 14.7, 14.95, 15.8) + ON(t, 18.5, 18.8, 19.0, 19.6) + ON(t, 19.6, 19.9, 20.1, 20.9);
      ctGl.visible = on && gl > .01; ctGl.material.opacity = .55 * Math.min(1, gl); ctGl2.visible = ctGl.visible; ctGl2.material.opacity = .8 * Math.min(1, gl) * (.8 + .2 * Math.sin(t * 17));
      const sh = ON(t, 15.4, 15.9, 16.6, 17.1); if (sh > .01) { ctGl.visible = true; ctGl.material.opacity = Math.max(ctGl.material.opacity, .4 * sh * (.85 + .15 * Math.sin(t * 9))); } }
    // ---- the bronze basin (30:17-18): it stands from the first shot of the water (23.2); the water rises while it is poured (24.9-26.1)
    { const on = t >= 23.2 && t < 31.2 || (t >= 37.8 && t < 41.2 && false); bsnM.visible = t >= 23.2; const fill = smooth(24.9, 26.1, t);
      bsnW.visible = t >= 23.2 && fill > .01; bsnW.position.set(BSN[0], FC + .176 + .01 * fill, BSN[1]); bsnW.scale.set(.2 + .8 * fill, 1, .2 + .8 * fill);
      const gl = ON(t, 25.5, 26.1, 30.8, 31.2) * .5 + ON(t, 28.6, 28.9, 29.1, 29.5) * .4 + ON(t, 29.25, 29.45, 29.6, 29.9) * .4; bsnGl.visible = bsnW.visible && gl > .01; bsnGl.material.opacity = .5 * Math.min(1, gl) * (.9 + .1 * Math.sin(t * 8)); }
    // ---- the table of the perfumer: the four spices of the oil (32.93, 33.79, 34.37, 35.52), the oil (36.28); the four of the incense (48.21, 49.23, 49.87, 50.64)
    { const on1 = t >= 31.2 && t < 37.8, on2 = t >= 44.9 && t < 55.7; spTab.visible = on1 || on2;
      const T1 = [32.93, 33.79, 34.37, 35.52], T2 = [48.21, 49.23, 49.87, 50.64];
      SPICE1.forEach((o, k) => { const u = smooth(T1[k], T1[k] + .35, t), v = on1 && u > .01; o.bw.visible = v; o.hp.visible = v; o.bw.scale.setScalar(nsm(.6 + .4 * u)); o.hp.scale.setScalar(nsm(.6 + .4 * u)); });
      const eq = smooth(51.9, 52.9, t);
      SPICE2.forEach((o, k) => { const u = smooth(T2[k], T2[k] + .35, t), v = on2 && t < 53.6 && u > .01; o.bw.visible = v; o.bw.scale.setScalar(nsm(.6 + .4 * u)); o.hp.visible = v; const hk = HEAPK[k] + (1 - HEAPK[k]) * eq; o.hp.scale.set(nsm((.6 + .4 * u) * hk), nsm((.6 + .4 * u) * hk), nsm((.6 + .4 * u) * hk)); });
      spGl.forEach((s, k) => { const a = on1 ? ON(t, T1[k] - .02, T1[k] + .15, T1[k] + .45, T1[k] + 1.0) : on2 ? ON(t, T2[k] - .02, T2[k] + .15, T2[k] + .45, T2[k] + 1.0) : 0; const e = on2 ? ON(t, 51.9, 52.3, 52.6, 53.4) : 0; const v = Math.min(1, a + e); s.visible = v > .01; s.material.opacity = .7 * v; s.position.y = SPY + .05; });
      mixBw.visible = on1; const fill = smooth(36.45, 37.3, t); mixOil.visible = on1 && fill > .01; mixOil.position.set(MIXP[0], SPY + .034 + .004 * fill, MIXP[1]); mixOil.scale.set(.3 + .7 * fill, 1, .3 + .7 * fill);
      mixGl.visible = on1 && fill > .01; mixGl.material.opacity = .6 * fill * (.9 + .1 * Math.sin(t * 9)); mixGl.position.set(MIXP[0], SPY + .06, MIXP[1]);
      // the mortar and the pestle: some of the incense ground fine (53.7-55.5)
      const gr = t >= 53.6 && t < 55.7; mortar.visible = gr; pestle.visible = gr; mortar.scale.setScalar(.62); pestle.scale.setScalar(.62); mortar.position.set(MOT[0], SPY, MOT[1]);
      const pp = Math.sin((t - 53.9) * 7.5), ph = .05 * Math.max(0, pp) * smooth(53.7, 54.1, t); pestle.position.set(MOT[0] + .004 * Math.sin(t * 7.5), SPY + .025 + ph, MOT[1]); pestle.rotation.set(.04 * Math.cos(t * 7.5), 0, .05 * Math.sin(t * 7.5));
      bowlOl.visible = false; glassM.visible = false; glassB.visible = false; oilCol.visible = false; oilGl.visible = false; oilStr.visible = false;
      fineDust.update(t, gr ? smooth(54.0, 54.6, t) * .7 : 0, MOT[0], SPY + .06, MOT[1], .22, .035, .3); }
    // ---- the anointing (30:26-29): the glow over the tent, as the oil touches it (38.5-39.9); then over the priests
    { const gk = ON(t, 38.45, 39.1, 39.3, 39.9);
      gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
      gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TC[0] + .3, FY + .1, TC[1]]); }
    // ---- the night (58.5-): a thin column of smoke rises from the tent; the lamps are lit
    nightSmoke.update(t, sid === 'night' ? .9 * smooth(58.7, 60.2, t) : 0, TC[0] + .1, FY + WH + .22, TC[1], 1.7, .07, .5);
  };
