  // ---- Exodus 25 (25:1-40): the gifts at the foot of the mountain, the place of the sanctuary, the ark with its rings and poles, the cover with the two cherubim, the table with the bread, the lampstand (cinematic interpretation: Scripture gives the instructions, not the pictures)
@@SH@@
  const MP = [6.2, 5.45], GP = [6.2, 6.0];                          // where Moses stands at the foot of the mountain; the pile of gifts in front of him
  const SAN = [8.0, 4.95], SAW = .85, SAD = .75;                    // the place of the sanctuary: centre, half width (x), half depth (z)
  const SANY = (() => { let m = -9; for (const dx of [-1, 0, 1]) for (const dz of [-1, 0, 1]) m = Math.max(m, hC(SAN[0] + dx * SAW, SAN[1] + dz * SAD)); return m; })() + .035;   // the floor is level
  const AK = [8.0, 4.55], TB = [8.5, 5.12], LS = [7.5, 5.12];        // the ark, the table, the lampstand
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const goldM = c => new THREE.MeshLambertMaterial({ color: c });
  // ---------------- the gifts (25:3-7): gold, silver, bronze, blue, purple and crimson yarn, fine linen, acacia wood, oil for the lamps, spices, gems
  const GIFT = {
    gold: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#e4b63e', p(0, .015, 0), c(.11, .03, .055), [0, .1, 0], .01); b.box('#d6a634', p(.01, .045, .005), c(.095, .03, .05), [0, -.15, 0], .01); b.add(G.cyl6, '#ecc44c', p(-.07, 0, .05), c(.028, .05, .028), [0, 0, 0], .008); },
    silver: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#d4d8e0', p(0, .015, 0), c(.11, .03, .055), [0, -.1, 0], .01); b.box('#bcc2cc', p(-.01, .045, .005), c(.095, .03, .05), [0, .15, 0], .01); b.add(G.cyl6, '#e4e8ee', p(.07, 0, .05), c(.026, .045, .026), [0, 0, 0], .008); },
    bronze: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.add(G.cyl6, '#b2743c', p(0, 0, 0), c(.045, .06, .045), [0, 0, 0], .01); b.add(G.cyl6, '#c88a50', p(0, .058, 0), c(.052, .012, .052), [0, 0, 0], .008); b.box('#9a6030', p(.05, .035, 0), c(.02, .012, .012), [0, 0, 0], .004); b.box('#9a6030', p(-.05, .035, 0), c(.02, .012, .012), [0, 0, 0], .004); },
    yarn: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.add(G.ico0, '#3a58b0', p(-.035, .026, 0), c(.038, .026, .038), [0, 0, 0], .012); b.add(G.ico0, '#7a3a96', p(.03, .026, .01), c(.038, .026, .038), [0, 1, 0], .012); b.add(G.ico0, '#b8301e', p(0, .07, -.005), c(.036, .025, .036), [0, 2, 0], .012); },
    linen: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#f2ead6', p(0, .012, 0), c(.1, .024, .07), [0, 0, 0], .006); b.box('#e6dcc4', p(0, .036, 0), c(.095, .024, .066), [0, .06, 0], .006); b.box('#f2ead6', p(0, .06, 0), c(.09, .024, .062), [0, -.05, 0], .006); b.box('#e6dcc4', p(0, .084, 0), c(.085, .024, .058), [0, .04, 0], .006); },
    acacia: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#9a6a38', p(-.03, .01, 0), c(.22, .02, .04), [0, .08, 0], .01); b.box('#8a5c30', p(.025, .01, .012), c(.22, .02, .04), [0, -.06, 0], .01); b.box('#a87440', p(0, .03, 0), c(.2, .02, .04), [0, .04, 0], .01); b.box('#8a5c30', p(0, .1, -.05), c(.02, .2, .04), [0, 0, .3], .01); },
    oil: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.add(G.cyl6, '#a8643a', p(-.035, 0, 0), c(.035, .07, .035), [0, 0, 0], .01); b.add(G.cyl6, '#98582e', p(-.035, .07, 0), c(.02, .03, .02), [0, 0, 0], .008); b.add(G.cyl6, '#a8643a', p(.04, 0, .012), c(.03, .06, .03), [0, 0, 0], .01); b.add(G.cyl6, '#98582e', p(.04, .06, .012), c(.017, .026, .017), [0, 0, 0], .008); b.add(G.cyl6, '#3a2a1c', p(.04, .086, .012), c(.02, .008, .02), [0, 0, 0], .004); },
    spice: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; [[-.045, 0, '#b8601e'], [.045, .01, '#c8a028'], [0, .05, '#8a2a1a']].forEach(([x, z, col]) => { b.add(G.cyl6, '#6a4a32', p(x, 0, z), c(.03, .02, .03), [0, 0, 0], .006); b.add(G.ico0, col, p(x, .02, z), c(.026, .014, .026), [0, 0, 0], .008); }); },
    stones: (b, s, yo) => { const p = (x, y, z) => [x * s, yo + y * s, z * s], c = (x, y, z) => [x * s, y * s, z * s]; b.box('#d8cba8', p(0, .004, 0), c(.1, .008, .08), [0, .1, 0], .004); [['#c8203a', -.03, .01], ['#2a58d0', 0, -.015], ['#2aa860', .03, .015], ['#8a3ac8', .012, .03], ['#e8f0ff', -.012, -.03]].forEach(([col, x, z]) => b.add(G.oct, col, p(x, .022, z), c(.016, .016, .016), [0, x * 30, 0], 0)); },
  };
  // the people bring them one after another: kind, the time it is put down (the narration words: gold 8.2, silver 8.7, bronze 9.3, yarns 10.0, linen 11.3, acacia 11.6, oil 12.7, spices 13.4, stones 14.2), where it lies on the pile
  const GIFTS = [['gold', 8.35, -.10, -.06, 0], ['silver', 8.85, .02, -.10, 0], ['bronze', 9.45, .12, -.04, 0], ['yarn', 10.15, -.17, .06, 0], ['linen', 11.2, .17, .07, 0], ['acacia', 11.95, -.02, .05, 0],
    ['oil', 12.95, -.08, .16, 0], ['spice', 13.7, .07, .15, 0], ['stones', 14.6, 0, .04, .05], ['gold', 15.2, -.10, -.06, .06], ['yarn', 15.9, .17, .07, .1], ['linen', 16.6, .02, -.10, .06]];
  const GPY = hC(GP[0], GP[1]);
  const GPILE = GIFTS.map(([k, t, dx, dz, dy], i) => { const m = mkM(7500 + i, b => GIFT[k](b, 1, 0)); m.userData = { t, dx, dz, dy, ry: .5 * Math.sin(i * 2.3) }; return m; });
  const GHELD = GIFTS.map(([k], i) => mkM(7520 + i, b => GIFT[k](b, .8, -.045), false));
  // ---------------- the place of the sanctuary (25:8): stakes and a cord, then a floor of pale stone
  const STK2 = []; { const nx = 5, nz = 4, pts = []; for (let i = 0; i < nx; i++) pts.push([-SAW + 2 * SAW * i / nx, -SAD]); for (let i = 0; i < nz; i++) pts.push([SAW, -SAD + 2 * SAD * i / nz]);
    for (let i = 0; i < nx; i++) pts.push([SAW - 2 * SAW * i / nx, SAD]); for (let i = 0; i < nz; i++) pts.push([-SAW, SAD - 2 * SAD * i / nz]);
    pts.forEach(([dx, dz], i) => { const x = SAN[0] + dx, z = SAN[1] + dz, m = mkM(7600 + i, b => { b.box('#8a6a44', [0, .07, 0], [.03, .14, .03], [0, i, 0], .01); b.add(G.ico0, '#6a4a2c', [0, .15, 0], [.026, .02, .026], [0, i, 0], .01); }); m.position.set(x, hC(x, z) - .01, z); STK2.push({ m, t: 0 }); }); STK2.forEach((o, i) => { o.t = 16.55 + 2.2 * i / STK2.length; }); }
  const CORD = []; { const c0 = [[-SAW, -SAD], [SAW, -SAD], [SAW, SAD], [-SAW, SAD], [-SAW, -SAD]];
    for (let q = 0; q < 4; q++) { const [x0, z0] = c0[q], [x1, z1] = c0[q + 1], L = Math.hypot(x1 - x0, z1 - z0), m = mkM(7650 + q, b => b.box('#efe6d0', [0, 0, 0], [L, .008, .008], [0, 0, 0], .002), false);
      m.userData = { x0: SAN[0] + x0, z0: SAN[1] + z0, x1: SAN[0] + x1, z1: SAN[1] + z1, L, a: Math.atan2(-(z1 - z0), x1 - x0) }; CORD.push(m); } }
  const floorM = mkM(7670, b => { for (let ix = 0; ix < 6; ix++) for (let iz = 0; iz < 5; iz++) b.box(['#b4a584', '#ab9c7c', '#bcad8c'][(ix * 3 + iz * 2) % 3], [(ix - 2.5) * (2 * SAW / 6), -.03, (iz - 2) * (2 * SAD / 5)], [2 * SAW / 6 - .012, .06, 2 * SAD / 5 - .012], [0, 0, 0], .01); }, false);
  floorM.position.set(SAN[0], SANY, SAN[1]);
  const floorG = pool(1.25, 0xffc060, 0); floorG.visible = false; floorG.position.set(SAN[0], SANY + .012, SAN[1]); g.add(floorG);
  // ---------------- the ark (25:10-16): acacia wood, gold inside and out, a molding of gold, four rings, two poles; the covenant goes inside
  const AL = .42, AW = .26, AH = .24, ATW = .02;
  const arkWood = mkM(7700, b => { b.box('#9c6a38', [0, ATW / 2, 0], [AL, ATW, AW], [0, 0, 0], .01);
    for (const s of [-1, 1]) { b.box('#9c6a38', [0, ATW + (AH - ATW) / 2, s * (AW / 2 - ATW / 2)], [AL, AH - ATW, ATW], [0, 0, 0], .01); b.box('#8e5e32', [s * (AL / 2 - ATW / 2), ATW + (AH - ATW) / 2, 0], [ATW, AH - ATW, AW - 2 * ATW], [0, 0, 0], .01); } });
  const arkOut = mkM(7701, b => { for (const s of [-1, 1]) { b.box('#e0b440', [0, AH / 2, s * (AW / 2 + .005)], [AL + .018, AH, .008], [0, 0, 0], .01); b.box('#d6a834', [s * (AL / 2 + .005), AH / 2, 0], [.008, AH, AW + .018], [0, 0, 0], .01); } b.box('#d6a834', [0, -.003, 0], [AL + .018, .008, AW + .018], [0, 0, 0], .01); });
  const arkIn = mkM(7702, b => { for (const s of [-1, 1]) { b.box('#ecc24a', [0, ATW + (AH - ATW) / 2, s * (AW / 2 - ATW - .004)], [AL - 2 * ATW, AH - ATW, .008], [0, 0, 0], .01); b.box('#e0b440', [s * (AL / 2 - ATW - .004), ATW + (AH - ATW) / 2, 0], [.008, AH - ATW, AW - 2 * ATW - .016], [0, 0, 0], .01); } b.box('#e4b83e', [0, ATW + .003, 0], [AL - 2 * ATW - .016, .006, AW - 2 * ATW - .016], [0, 0, 0], .01); });
  const arkMold = mkM(7703, b => { for (const s of [-1, 1]) { b.box('#f2cc58', [0, AH + .005, s * (AW / 2 + .002)], [AL + .03, .016, .014], [0, 0, 0], .008); b.box('#f2cc58', [s * (AL / 2 + .002), AH + .005, 0], [.014, .016, AW + .03], [0, 0, 0], .008); } });
  const ringM = [[-1, -1], [-1, 1], [1, -1], [1, 1]].map(([sx, sz], i) => { const m = mkM(7710 + i, b => { for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; b.box('#f0c850', [0, Math.cos(a) * .028, Math.sin(a) * .028], [.016, .012, .02], [a, 0, 0], .004); } }); m.userData = { x: sx * .14, z: sz * (AW / 2 + .03) }; return m; });
  const poleM = [-1, 1].map((s, i) => { const m = mkM(7720 + i, b => { b.box('#dcae3c', [0, 0, 0], [.82, .022, .022], [0, 0, 0], .008); b.box('#9c6a38', [.4, 0, 0], [.03, .018, .018], [0, 0, 0], .004); b.box('#9c6a38', [-.4, 0, 0], [.03, .018, .018], [0, 0, 0], .004); }); m.userData = { z: s * (AW / 2 + .03) }; return m; });
  const tabM = [-1, 1].map((s, i) => mkM(7730 + i, b => { b.box('#c4bcae', [0, 0, 0], [.07, .09, .016], [0, 0, 0], .006); b.add(G.ico0, '#c4bcae', [0, .045, 0], [.035, .022, .008], [0, 0, 0], .004); [.022, .005, -.012].forEach((y, k) => b.box('#7a7466', [0, y, .009], [.04 - k * .005, .004, .002], [0, 0, 0], 0)); }));
  const tabG = spriteGlow(0, 0, 0, .5, 0xfff0c8, 0); tabG.visible = false; g.add(tabG);
  const coverM = mkM(7740, b => { b.box('#ecc040', [0, .011, 0], [AL + .008, .022, AW + .008], [0, 0, 0], .008); b.box('#f4d060', [0, .023, 0], [AL - .03, .004, AW - .03], [0, 0, 0], .006); });
  const glintC = spriteGlow(0, 0, 0, .55, 0xfff0b0, 0); glintC.visible = false; g.add(glintC);
  // the two cherubim (25:18-20): golden winged figures at the two ends of the cover, their faces toward each other and toward the cover, their wings spread over it (cinematic interpretation: Scripture gives no shape)
  const cherubB = () => mkM(7750, b => { b.add(G.cyl6, '#e4b83e', [0, 0, 0], [.04, .1, .04], [0, 0, 0], .01); b.add(G.ico0, '#ecc44c', [0, .115, 0], [.04, .045, .04], [0, 0, 0], .01); b.add(G.ico0, '#f2cc58', [.014, .175, 0], [.026, .026, .026], [0, 0, 0], .01); b.box('#e4b83e', [.045, .115, 0], [.034, .016, .05], [0, 0, 0], .008); }, true);
  const CHMAT = new THREE.MeshLambertMaterial({ color: 0xe6ba40 }), CHF = Array.from({ length: 6 }, (_, i) => .1 + .2 * i);   // the feather angles of a wing (radians from upright, toward the other cherub)
  const CHER = [[-1, 7750], [1, 7751]].map(([s]) => { const grp = new THREE.Group(), body = cherubB(); g.remove(body); grp.add(body); body.visible = true; const wings = [];
    for (const z of [-1, 1]) { const w = new THREE.Group(); w.position.set(0, .13, z * .04); const fs = CHF.map((a, i) => { const L = .19 - .008 * i, gm = new THREE.BoxGeometry(.018, L, .008); gm.translate(0, L / 2, 0); const f = new THREE.Mesh(gm, i % 2 ? CHMAT : new THREE.MeshLambertMaterial({ color: 0xf0c850 })); f.castShadow = true; f.position.z = z * .004 * i; w.add(f); return f; }); grp.add(w); wings.push({ w, fs, z }); }
    grp.visible = false; grp.rotation.y = s > 0 ? Math.PI : 0; grp.userData = { s }; g.add(grp); return { grp, wings, s }; });
  // the light above the cover (25:22): a shape of light only, never a face and never a body
  const preS = shaft(1.5, .05, .15, [1, .9, .66], 1.0, .3); preS.visible = false; g.add(preS);
  const preG = spriteGlow(AK[0], SANY + .75, AK[1], 1.8, 0xfff0d0, 0); preG.visible = false; g.add(preG);
  const preG2 = spriteGlow(AK[0], SANY + .3, AK[1], .9, 0xffd890, 0); preG2.visible = false; g.add(preG2);
  // ---------------- the table (25:23-30): acacia overlaid with gold, a molding around it, and the bread before the LORD
  const TBLL = .30, TBW = .19, TBH = .17;
  const tblWood = mkM(7760, b => { b.box('#9c6a38', [0, TBH, 0], [TBLL, .024, TBW], [0, 0, 0], .01); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#8e5e32', [sx * (TBLL / 2 - .02), TBH / 2, sz * (TBW / 2 - .02)], [.022, TBH, .022], [0, 0, 0], .01); b.box('#8e5e32', [0, TBH - .03, 0], [TBLL - .06, .02, .014], [0, 0, 0], .01); });
  const tblGold = mkM(7761, b => { b.box('#e8bc44', [0, TBH + .015, 0], [TBLL + .004, .008, TBW + .004], [0, 0, 0], .008); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#dcae3c', [sx * (TBLL / 2 - .02), TBH / 2, sz * (TBW / 2 - .02)], [.028, TBH - .01, .028], [0, 0, 0], .008);
    for (const s of [-1, 1]) { b.box('#f2cc58', [0, TBH + .024, s * (TBW / 2 + .001)], [TBLL + .02, .014, .012], [0, 0, 0], .006); b.box('#f2cc58', [s * (TBLL / 2 + .001), TBH + .024, 0], [.012, .014, TBW + .02], [0, 0, 0], .006); } });
  const LOAF = Array.from({ length: 6 }, (_, k) => { const m = mkM(7770 + k, b => { b.add(G.cyl6, '#cf9a58', [0, 0, 0], [.036, .014, .036], [0, k, 0], .008); b.add(G.cyl6, '#dcaa68', [0, .013, 0], [.03, .004, .03], [0, k, 0], .006); }); m.userData = { x: (k % 2 ? .075 : -.075), z: 0, y: Math.floor(k / 2) * .018, t: 48.95 + .24 * k }; return m; });
  // ---------------- the lampstand (25:31-39): a stem and six branches of beaten gold, three on each side, seven lamps
  const LSH = .34, LST = .31;     // stem height; the height of the lamps on the branches
  const lsStem = mkM(7780, b => { b.add(G.cyl6, '#e4b83e', [0, 0, 0], [.058, .014, .058], [0, 0, 0], .008); b.add(G.cyl6, '#ecc44c', [0, .014, 0], [.034, .02, .034], [0, 0, 0], .008); b.box('#e4b83e', [0, LSH / 2, 0], [.014, LSH, .014], [0, 0, 0], .006);
    [.05, .1, .15, .2, .25].forEach((y, i) => b.add(G.ico0, '#f0c850', [0, y, 0], [.017, .012, .017], [0, i, 0], .006)); b.add(G.cyl6, '#ecc44c', [0, LSH, 0], [.02, .014, .02], [0, 0, 0], .006); });
  const LBR = [[.04, .13], [.07, .17], [.1, .21]].map(([d, ya], i) => mkM(7790 + i, b => { for (const s of [-1, 1]) { b.box('#e4b83e', [s * d / 2, ya, 0], [d, .012, .012], [0, 0, 0], .006); b.box('#e4b83e', [s * d, (ya + LST) / 2, 0], [.012, LST - ya, .012], [0, 0, 0], .006); b.add(G.ico0, '#f0c850', [s * d, ya, 0], [.014, .012, .014], [0, 0, 0], .006); b.add(G.ico0, '#f0c850', [s * d, ya + (LST - ya) * .5, 0], [.014, .011, .014], [0, 0, 0], .006); b.add(G.cyl6, '#ecc44c', [s * d, LST, 0], [.02, .014, .02], [0, 0, 0], .006); } }));
  const LAMPX = [-.1, -.07, -.04, 0, .04, .07, .1], LAMPY = [LST, LST, LST, LSH, LST, LST, LST];
  const LAMPT = [56.04, 56.2, 56.34, 55.94, 56.48, 56.62, 56.78];             // the seven lamps are lit one after the other (narration: seven lamps 55.94-56.85)
  const flameG = new THREE.ConeGeometry(.011, .036, 5); flameG.translate(0, .018, 0);
  const FLM = LAMPX.map((x, i) => { const m = new THREE.Mesh(flameG, new THREE.MeshBasicMaterial({ color: 0xffd070, toneMapped: false })); m.visible = false; g.add(m); const gl = spriteGlow(0, 0, 0, .12, 0xffa850, 0); gl.visible = false; g.add(gl); return { m, gl, x, y: LAMPY[i], t: LAMPT[i] }; });
  const lampL = new THREE.PointLight(0xffb060, 0, 2.2, 1.6); g.add(lampL); lampL.position.set(LS[0], SANY + .44, LS[1] + .14);
  // ---------------- the tent that covers the holy place when the lamps are lit (the chapter says sanctuary; the tent is Exodus 26 and is the series' picture for the reflection: cinematic interpretation)
  const tentW = new THREE.Group(), tentR = new THREE.Group();
  { const bw = mkM(7800, b => { b.box('#4a3a30', [0, .28, -SAD], [2 * SAW + .06, .56, .035], [0, 0, 0], .008); for (const s of [-1, 1]) b.box('#4e3e34', [s * SAW, .27, 0], [.035, .54, 2 * SAD], [0, 0, 0], .008); for (const s of [-1, 1]) b.box('#5a4838', [s * SAW, .29, SAD], [.05, .58, .05], [0, 0, 0], .006); }); g.remove(bw); bw.visible = true; tentW.add(bw);
    const rf = mkM(7801, b => { for (const s of [-1, 1]) b.box('#5a4638', [s * .45, .1, 0], [.98, .03, 2 * SAD + .14], [0, 0, -s * .2186], .008); b.box('#4a3a30', [0, .2, 0], [.07, .032, 2 * SAD + .14], [0, 0, 0], .008); }); g.remove(rf); rf.visible = true; tentR.add(rf);
    tentW.visible = tentR.visible = false; g.add(tentW, tentR); }
  const exo25 = t => {
    hold(MO, 1, stMo, [.04, 1, 0], true);
    // the gifts: carried in by the people (the acts), then put down on the pile
    GIFTS.forEach(([k, td], i) => { const o = GPILE[i], u = (t - td) / .3, ok = u > 0; o.visible = ok; if (ok) { const e = Math.min(1, u); o.position.set(GP[0] + o.userData.dx, GPY + o.userData.dy + .12 * (1 - e) * (1 - e), GP[1] + o.userData.dz); o.rotation.y = o.userData.ry; }
      hold(CROWD[CARR[i]], 1, GHELD[i], [0, 1, 0], t > CT0[i] && t < td + .02); });
    // the place of the sanctuary: the stakes go up one after another, the cord is drawn, the floor of pale stone is laid and a warm light rests on it (25:8)
    STK2.forEach(o => { const u = smooth(o.t, o.t + .35, t); o.m.visible = u > .01; o.m.scale.set(1, Math.max(.001, u), 1); });
    CORD.forEach((m, q) => { const d = m.userData, u = smooth(18.4 + .35 * q, 18.9 + .35 * q, t); m.visible = u > .01; const L = d.L * Math.max(.001, u); m.scale.set(Math.max(.001, u), 1, 1);
      const cx = d.x0 + (d.x1 - d.x0) * .5 * u, cz = d.z0 + (d.z1 - d.z0) * .5 * u; m.position.set(cx, Math.max(hC(d.x0, d.z0), hC(d.x1, d.z1)) + .11, cz); m.rotation.set(0, d.a, 0); });
    { const u = smooth(19.5, 20.6, t); floorM.visible = u > .01; floorM.scale.set(1, Math.max(.001, u), 1); const k = ON(t, 19.6, 20.8, 62.0, 64.0); floorG.visible = k > .01; floorG.material.opacity = (.17 + .05 * Math.sin(t * 1.3)) * k; }
    // the ark: wood first, then the gold outside, then the gold inside, the molding, the rings and the poles
    { const set = (m, u) => { m.visible = u > .01; m.scale.set(1, Math.max(.001, u), 1); m.position.set(AK[0], SANY, AK[1]); };
      set(arkWood, smooth(22.7, 24.2, t)); set(arkOut, smooth(24.85, 25.75, t)); set(arkIn, smooth(25.7, 26.5, t)); const um = smooth(26.1, 26.6, t); arkMold.visible = um > .01; arkMold.scale.set(1, Math.max(.001, um), 1); arkMold.position.set(AK[0], SANY, AK[1]);
      ringM.forEach((m, i) => { const u = smooth(26.85 + .1 * i, 27.2 + .1 * i, t); m.visible = u > .01; m.scale.setScalar(Math.max(.001, u)); m.position.set(AK[0] + m.userData.x, SANY + .06, AK[1] + m.userData.z); });
      poleM.forEach((m, i) => { const u = smooth(27.5 + .15 * i, 28.4 + .15 * i, t); m.visible = u > .01; m.position.set(AK[0] + (1 - u) * .65 * (i ? -1 : 1), SANY + .06, AK[1] + m.userData.z); }); }
    // the covenant goes inside (25:16): two tablets of stone lowered into the ark
    tabM.forEach((m, i) => { const u = smooth(29.3 + .15 * i, 30.5 + .15 * i, t), vis = t > 29.2; m.visible = vis; m.position.set(AK[0] + (i ? .05 : -.05), SANY + .026 + .05 + .5 * (1 - u) * (1 - u), AK[1]); m.rotation.y = 0; });
    { const k = ON(t, 29.4, 30.0, 30.9, 31.8); tabG.visible = k > .01; tabG.material.opacity = .5 * k; tabG.position.set(AK[0], SANY + .2, AK[1]); }
    // the cover of pure gold (25:17): lowered onto the ark, with a gleam
    { const u = smooth(32.35, 33.55, t); coverM.visible = u > .01; coverM.position.set(AK[0], SANY + AH + .0 + .55 * (1 - u) * (1 - u), AK[1]); const k = ON(t, 33.3, 33.7, 33.9, 34.5); glintC.visible = k > .01; glintC.material.opacity = .8 * k; glintC.position.set(AK[0], SANY + AH + .04, AK[1]); }
    // the two cherubim (25:18-20): they rise at the ends of the cover and their wings open over it
    CHER.forEach((o, i) => { const u = smooth(34.1 + .5 * i, 34.9 + .5 * i, t), wo = smooth(35.7 + .2 * i, 37.5 + .2 * i, t); o.grp.visible = u > .01; o.grp.scale.setScalar(Math.max(.001, u)); o.grp.position.set(AK[0] + o.s * .16, SANY + AH + .02, AK[1]);
      o.wings.forEach(({ w, fs, z }) => { w.rotation.x = z * .42 * wo; fs.forEach((f, j) => { f.rotation.z = -(CHF[j] * .93 * wo + .04 + .02 * j * (1 - wo)); f.rotation.x = 0; }); w.position.y = .13 + .003 * Math.sin(t * 1.7 + i); }); });
    // the light above the cover (25:22): it comes while the LORD says I will meet you and grows while he says I will speak to you
    { const k = ON(t, 39.5, 40.6, 62.0, 64.0), k2 = smooth(41.8, 43.6, t), fl = .94 + .06 * Math.sin(t * 2.3);
      preS.visible = k > .01; preS.position.set(AK[0], SANY + AH + .03, AK[1]); preS.material.opacity = (.14 + .16 * k2) * k * fl;
      preG.visible = k > .01; preG.material.opacity = (.08 + .12 * k2) * k * fl; preG2.visible = k > .01; preG2.material.opacity = (.16 + .2 * k2) * k * fl; preG.position.set(AK[0], SANY + .75, AK[1]); preG2.position.set(AK[0], SANY + AH + .12, AK[1]); }
    // the table: acacia, then the gold, then the bread, one round loaf after another
    { const u = smooth(45.8, 47.0, t); tblWood.visible = u > .01; tblWood.scale.set(1, Math.max(.001, u), 1); tblWood.position.set(TB[0], SANY, TB[1]);
      const ug = smooth(47.2, 48.0, t); tblGold.visible = ug > .01; tblGold.position.set(TB[0], SANY, TB[1]); tblGold.scale.set(1 + .06 * (1 - ug), 1, 1 + .06 * (1 - ug)); }
    LOAF.forEach(m => { const d = m.userData, u = (t - d.t) / .28; m.visible = u > 0; const e = Math.min(1, u); m.position.set(TB[0] + d.x, SANY + TBH + .02 + d.y + .14 * (1 - e) * (1 - e), TB[1] + d.z); });
    // the lampstand: the stem, then the six branches, then the seven lamps
    { const u = smooth(52.5, 53.7, t); lsStem.visible = u > .01; lsStem.scale.set(1, Math.max(.001, u), 1); lsStem.position.set(LS[0], SANY, LS[1]);
      LBR.forEach((m, i) => { const ub = smooth(54.35 + .4 * i, 54.95 + .4 * i, t); m.visible = ub > .01; m.scale.set(Math.max(.001, ub), 1, 1); m.position.set(LS[0], SANY, LS[1]); }); }
    { let lit = 0; FLM.forEach((o, i) => { const k = smooth(o.t, o.t + .25, t), fl = .86 + .08 * Math.sin(t * 11 + i * 2.1) + .06 * Math.sin(t * 19 + i); lit += k;
      o.m.visible = k > .01; o.m.position.set(LS[0] + o.x, SANY + o.y + .012, LS[1]); o.m.scale.set(k, k * fl, k); o.gl.visible = k > .01; o.gl.position.set(LS[0] + o.x, SANY + o.y + .045, LS[1]); o.gl.material.opacity = .85 * k * fl; });
      lampL.intensity = (.2 + .35 * lit) * (.92 + .08 * Math.sin(t * 13.3)); }
    // the tent: the walls rise and the roof settles on them (52.3-53.9)
    { const u = smooth(52.3, 53.9, t); tentW.visible = u > .01; tentW.scale.set(1, Math.max(.001, u), 1); tentW.position.set(SAN[0], SANY, SAN[1]); tentR.visible = u > .5; tentR.scale.set(1, Math.max(.001, u), 1); tentR.position.set(SAN[0], SANY + .56 * u, SAN[1]); }
  };
