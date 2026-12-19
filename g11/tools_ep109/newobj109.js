  // ---------------- Leviticus 19 (NRSV-CE 19:1-37): the LORD tells Moses to speak to the whole congregation: be holy, for I, the LORD your God, am holy (19:1-2); revere your mother and father, keep my sabbaths, do not turn to idols (19:3-4);
  // when you harvest, do not reap to the very edges of your field and do not gather the gleanings; leave them for the poor and the alien (19:9-10); do not steal, deal falsely or lie (19:11); do not keep the wages of a laborer until morning (19:13);
  // do not curse the deaf or put a stumbling block before the blind (19:14); do not render an unjust judgment, be partial to the poor or defer to the great, judge your neighbor fairly (19:15); do not profit by the blood of your neighbor (19:16);
  // do not hate in your heart, do not take vengeance or bear a grudge, love your neighbor as yourself (19:17-18); rise before the aged (19:32); do not oppress the alien, love him as yourself, for you were aliens in Egypt (19:33-34).
  // Cinematic interpretation (Scripture gives none of the pictures): the barley field with the reapers and the gleaners, the wages in the evening, the old man and the blind man on the road, the judge at the gate, the wall between two neighbours and the loaf over it are pictures, not Bible quotations.
  // Left out of this episode: the rules of the communion sacrifice (19:5-8), the mixed seeds and cloth and the slave woman (19:19-22), the fruit of the first years (19:23-25), mediums and tattoos (19:26-31), the weights and measures (19:35-37).
  const LS = t => Math.max(ON(t, 0.3, 0.7, 8.0, 8.6), ON(t, 11.5, 11.9, 13.0, 13.4));   // the LORD speaks (19:1-2): be holy, for I am holy; the dwelling glows toward the man who passes the idol (19:4)
  const HA = [5.3, 11.0], KA = 1.55, HBN = [1.5, 11.0], KB = 1.2;                                  // the home of the family and the home of the neighbours (centre, scale)
  const KEEP = o => { o.userData.keep = true; return o; };
  // ---- a home: a mat, a lean-to awning of undyed cloth on four poles, a back cloth, cushions, a water jug and a bowl (the home of Episode 108; the front toward the south is open)
  const mkHome = (cx, cz, sd, band, k) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); gr.scale.set(k, k, k); g.add(gr); const b = new GB(rng(sd));
    b.box('#6a4a30', [0, .005, .1], [1.2, .01, .86], [0, 0, 0], .002); b.box('#b88a58', [0, .011, .1], [1.06, .012, .72], [0, 0, 0], .002); b.box('#efe6d0', [0, .018, .12], [1.06, .004, .05], [0, 0, 0], .001); b.box(band, [0, .018, .3], [1.06, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.58, -.3, .56], [.58, -.3, .56], [-.58, .44, .82], [.58, .44, .82]]) b.box('#5a3a22', [px, h / 2, pz], [.03, h, .03], [0, 0, 0], .004);
    b.box('#e6dac0', [0, .69, .07], [1.34, .02, 1.0], [-.27, 0, 0], .004); b.box(band, [-.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002); b.box(band, [.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002);
    b.box('#d8c9a8', [0, .31, -.31], [1.2, .52, .02], [0, 0, 0], .004); b.box('#c4b490', [0, .31, -.3], [1.14, .04, .015], [0, 0, 0], .002); b.box(band, [0, .2, -.298], [1.2, .03, .012], [0, 0, 0], .001); b.box('#b8a47c', [0, .4, -.298], [1.2, .014, .01], [0, 0, 0], .001); b.box('#b8a47c', [-.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001); b.box('#b8a47c', [.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001);
    b.add(G.ico1, '#c8b890', [-.5, .05, -.2], [.24, .07, .1], [0, .3, 0], .006); b.add(G.ico1, '#b8a47c', [.5, .045, -.2], [.2, .06, .09], [0, -.2, 0], .006); b.add(G.ico1, band, [-.2, .04, .1], [.14, .05, .1], [0, .5, 0], .005);
    b.add(G.cylT, '#a8683c', [.7, 0, .0], [.075, .17, .075], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [.7, .15, .0], [.045, .06, .045], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.52, .012, .3], [.1, .03, .1], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  KEEP(mkHome(HA[0], HA[1], 19101, '#a8564a', KA)); KEEP(mkHome(HBN[0], HBN[1], 19102, '#4a7a8a', KB));
  // ---- the clay lamp of the family on the mat (a small flame and a glow): lit for the sabbath (19:3)
  const LPA = [HA[0], hC(HA[0], HA[1] + .11) + .07, HA[1] + .11];
  { const b = new GB(rng(19110)); b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(LPA[0], LPA[1] - .035, LPA[2]); KEEP(m); g.add(m); }
  const flA = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); flA.visible = false; g.add(flA);
  const glA1 = spriteGlow(LPA[0] + .03, LPA[1], LPA[2], .62, 0xffb060, 0), glA2 = spriteGlow(LPA[0] + .03, LPA[1], LPA[2], .16, 0xfff0c0, 0);
  [glA1, glA2].forEach(s => { s.visible = false; g.add(s); });
  const LITA = t => smooth(9.9, 10.7, t) * (1 - smooth(12.7, 13.2, t));
  const lampsOn = t => {
    const k = LITA(t), on = k > .01, f = 1 + .22 * Math.sin(t * 13) + .1 * Math.sin(t * 29);
    flA.visible = on; glA1.visible = glA2.visible = on;
    if (on) { flA.position.set(LPA[0] + .03, LPA[1] - .005, LPA[2]); flA.scale.set(.011, .03 * f * k, .011); glA1.material.opacity = (.5 + .06 * Math.sin(t * 11)) * k; glA2.material.opacity = .7 * k * f; glA1.scale.set(.62, .62, 1); glA2.scale.set(.16 * f, .16 * f, 1); }
    homeL.position.set(LPA[0], LPA[1] + .42, LPA[2] + .1); homeL.intensity = 1.5 * k * (.93 + .07 * Math.sin(t * 9)); };
  // ---- the barley field on the plain south-west of the camp (19:9-10): the west part still stands, the east part is reaped (stubble, sheaves, ears that fell), and the south edge (z 8.75 to 9.9) is left standing for the poor and the alien
  const FLD9 = { x0: -8.8, x1: -3.2, z0: 5.8, z1: 9.9, sz: 8.75, sx: -6.6 };
  const stalkCols = ['#d2b052', '#c8a448', '#dcbc5c', '#c4a040'], earCols = ['#e0bc58', '#d8b450', '#e8c864'];
  const mkStand = (sd, x0, x1, z0, z1, step) => { const b = new GB(rng(sd)), rr = rng(sd + 1); let n = 0;
    for (let x = x0; x < x1; x += step) for (let z = z0; z < z1; z += step) { const px = x + (rr() - .5) * step * .95, pz = z + (rr() - .5) * step * .95, y = hC(px, pz), h = .27 + rr() * .07, lx = (rr() - .5) * .16, lz = (rr() - .5) * .16;
      b.box(stalkCols[n % 4], [px, y + h / 2, pz], [.011, h, .011], [lz, rr() * 3, -lx], .003);
      b.add(G.ico0, earCols[n % 3], [px + lx * h * .5, y + h + .02, pz + lz * h * .5], [.013, .042, .013], [lz, 0, -lx], .003); n++; }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; KEEP(m); g.add(m); return m; };
  mkStand(19201, FLD9.x0, FLD9.sx, FLD9.z0, FLD9.sz, .1);       // the part not yet reaped
  mkStand(19203, FLD9.x0, FLD9.x1, FLD9.sz, FLD9.z1, .095);     // the strip along the south edge: left standing
  { const b = new GB(rng(19205)), rr = rng(19206);         // the stubble and the ears that fell (the gleanings) in the reaped part
    for (let x = FLD9.sx; x < FLD9.x1; x += .15) for (let z = FLD9.z0; z < FLD9.sz; z += .15) { const px = x + (rr() - .5) * .13, pz = z + (rr() - .5) * .13, y = hC(px, pz), h = .035 + rr() * .02; b.box('#b89a4c', [px, y + h / 2, pz], [.009, h, .009], [0, rr() * 3, 0], .004); }
    for (let k = 0; k < 70; k++) { const px = FLD9.sx + .1 + rr() * (FLD9.x1 - FLD9.sx - .2), pz = FLD9.z0 + .1 + rr() * (FLD9.sz - FLD9.z0 - .15), y = hC(px, pz); b.box('#e0bc58', [px, y + .008, pz], [.034, .008, .009], [0, rr() * 3, 0], .004); }
    const m = new THREE.Mesh(b.build(), lam); m.receiveShadow = true; KEEP(m); g.add(m); }
  const mkSheaf = (x, z, sd) => { const rr = rng(sd), b = new GB(rr);   // a sheaf of cut barley, tied
    for (let k = 0; k < 16; k++) { const an = k / 16 * TAU + rr() * .2, lean = .16 + .06 * rr(), h = .26 + .03 * rr(), r0 = .02 + .5 * h * lean;
      b.box(k % 3 ? '#d2b052' : '#c8a448', [Math.cos(an) * r0, h / 2, Math.sin(an) * r0], [.015, h, .015], [Math.sin(an) * lean, 0, -Math.cos(an) * lean], .004);
      b.box('#e0bc58', [Math.cos(an) * (r0 * 2.1), h + .012, Math.sin(an) * (r0 * 2.1)], [.028, .06, .028], [Math.sin(an) * lean, rr() * 3, -Math.cos(an) * lean], .004); }
    b.box('#8a6a3a', [0, .11, 0], [.1, .025, .1], [0, .4, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.position.set(x, hC(x, z), z); m.castShadow = true; KEEP(m); g.add(m); return m; };
  [[-5.7, 6.35], [-5.1, 7.15], [-4.5, 6.3], [-4.0, 7.3], [-3.55, 6.6], [-5.95, 8.1], [-4.85, 8.2], [-3.9, 8.05]].forEach(([x, z], k) => mkSheaf(x, z, 19210 + k));
  // the boundary stone at the east edge of the field (a small cairn, 19:11)
  { const b = new GB(rng(19220)); b.add(G.ico0, '#8f8b82', [0, .05, 0], [.11, .07, .1], [0, .5, 0], .012); b.add(G.ico0, '#a39f95', [.02, .11, .01], [.08, .06, .075], [0, 1.2, 0], .012); b.add(G.ico0, '#8f8b82', [0, .165, 0], [.055, .045, .05], [0, 2.1, 0], .012);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(-3.05, hC(-3.05, 7.4), 7.4); KEEP(m); g.add(m); }
  // ---- the sickles of the reapers (and the one that hangs on the pole of the home on the sabbath): a handle along +y with a curved blade
  const mkSickle = sd => qmk(sd, b => { b.box('#6b4a2c', [0, .03, 0], [.014, .07, .014], [0, 0, 0], .003);
    for (let k = 0; k < 5; k++) { const th = .15 + k * .38, cx = -.012 + .06 * Math.sin(th), cy = .07 + .06 * (1 - Math.cos(th)); b.box('#b8bcc4', [cx, cy, 0], [.026, .008, .006], [0, 0, -th - .35], .003); } });
  const SICK = [0, 1, 2, 3, 4].map(k => { const m = mkSickle(19230 + k); m.visible = false; g.add(m); return m; });
  const sickHung = mkSickle(19236); sickHung.position.set(HA[0] + .58 * KA, hC(HA[0], HA[1]) + .55, HA[1] + .44 * KA); sickHung.rotation.set(0, .2, .25); sickHung.scale.setScalar(1.5); sickHung.visible = false; g.add(sickHung);
  // ---- the baskets of the gleaners (19:10): woven, with ears on top
  const mkBasket = (sd, x, z) => { const m = qmk(sd, b => { b.add(G.cylT, '#b8864a', [0, 0, 0], [.055, .05, .055], [0, 0, 0], .01); b.add(G.cyl6, '#a07238', [0, .045, 0], [.06, .008, .06], [0, 0, 0], .006);
      for (let k = 0; k < 9; k++) b.box(k % 2 ? '#e0bc58' : '#d2b052', [(Math.sin(k * 2.1)) * .028, .06 + (k % 3) * .006, Math.cos(k * 2.1) * .028], [.035, .008, .009], [0, k * 1.3, .25 * Math.sin(k)], .004); });
    m.position.set(x, hC(x, z), z); m.visible = false; g.add(m); return m; };
  const BASK = [mkBasket(19240, -5.75, 10.2), mkBasket(19241, -4.7, 10.2), mkBasket(19242, -3.5, 10.2)];
  // ---- the crude idol of wood on stones (19:4): a post with a round head, stub arms and a painted band; seen only in the shot of the idols
  const IDP = [7.0, 9.7];
  const idolM = qmk(19250, b => { b.add(G.ico0, '#8f8b82', [-.05, .03, .02], [.1, .05, .09], [0, .4, 0], .012); b.add(G.ico0, '#a39f95', [.06, .028, -.02], [.09, .045, .08], [0, 1.1, 0], .012);
    b.box('#6a4a2c', [0, .17, 0], [.085, .28, .075], [0, .1, 0], .008); b.box('#a8564a', [0, .2, .04], [.09, .03, .01], [0, .1, 0], .003); b.add(G.ico1, '#7a5a38', [0, .35, 0], [.065, .07, .06], [0, 0, 0], .008);
    b.box('#2a1a10', [-.022, .355, .055], [.014, .012, .008], [0, 0, 0], .002); b.box('#2a1a10', [.022, .355, .055], [.014, .012, .008], [0, 0, 0], .002); b.box('#2a1a10', [0, .32, .058], [.04, .008, .008], [0, 0, 0], .002);
    b.box('#6a4a2c', [-.075, .24, 0], [.07, .022, .022], [0, 0, .5], .004); b.box('#6a4a2c', [.075, .24, 0], [.07, .022, .022], [0, 0, -.5], .004); });
  idolM.position.set(IDP[0], hC(IDP[0], IDP[1]), IDP[1]); idolM.rotation.y = -.5; idolM.scale.setScalar(1.15); idolM.visible = false; g.add(idolM);
  // ---- the wages: a small pouch of leather (one in the hand of the employer, one in the hand of the worker, 19:13)
  const mkPouch = sd => { const m = qmk(sd, b => { b.add(G.ico1, '#7a4a2a', [0, .028, 0], [.03, .032, .026], [0, 0, 0], .008); b.box('#c8a458', [0, .06, 0], [.02, .008, .02], [0, 0, 0], .002); b.box('#6a3a1e', [0, .07, 0], [.012, .014, .012], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const POUCH = [mkPouch(19260), mkPouch(19261)];
  // ---- the stone on the road (the stumbling block, 19:14): lifted by the young man and put aside
  const stoneP = qmk(19270, b => { b.add(G.ico0, '#8f8b82', [0, .03, 0], [.055, .04, .05], [0, .4, 0], .012); b.add(G.ico0, '#a39f95', [.04, .02, .02], [.028, .022, .026], [0, 1, 0], .012); }); stoneP.scale.setScalar(1.9); stoneP.visible = false; g.add(stoneP);
  { const b = new GB(rng(19271)); for (const [x, z, s] of [[-2.1, 11.5, .03], [-0.5, 12.3, .026], [-1.8, 12.6, .02], [-0.9, 11.35, .022]]) b.add(G.ico0, '#8f8b82', [x, hC(x, z) + s * .6, z], [s * 1.3, s * .8, s * 1.1], [0, x * 3, 0], .012);
    const m = new THREE.Mesh(b.build(), lam); KEEP(m); g.add(m); }
  // ---- the stone seat of the judge at the gate (19:15) with a folded cloth on it, and the staff of the blind man and of the old man
  const JSEAT = [-11.85, -0.2];
  const judgeSeat = qmk(19280, b => { b.box('#8f8b82', [0, .06, 0], [.24, .12, .2], [0, 0, 0], .01); b.box('#a39f95', [-.1, .17, 0], [.05, .14, .2], [0, 0, 0], .01); b.box('#8a3a3a', [.01, .125, 0], [.2, .012, .17], [0, 0, 0], .004); });
  judgeSeat.position.set(JSEAT[0], hC(JSEAT[0], JSEAT[1]), JSEAT[1]); judgeSeat.visible = false; g.add(judgeSeat);
  const mkStaff2 = sd => { const m = qmk(sd, b => { b.box('#6b4a2c', [0, .26, 0], [.016, .52, .016], [0, 0, 0], .003); b.add(G.ico0, '#5a3a20', [0, .52, 0], [.024, .024, .024], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const STAFF2 = [mkStaff2(19285), mkStaff2(19286)];
  // ---- the low wall between the two homes (19:17-18): two courses of stones; the loaf that is held out over it
  const WLP = [3.4, 10.5, 12.5];
  const wallG = (() => { const b = new GB(rng(19290)), rr = rng(19291);
    for (let z = WLP[1]; z < WLP[2]; z += .17) { const zz = z + .02 * (rr() - .5), x = WLP[0] + (rr() - .5) * .02, y = hC(x, zz); b.add(G.ico0, ['#9a9488', '#8f8b82', '#a39f95'][Math.floor(rr() * 3)], [x, y + .05, zz], [.07, .05, .085 + .02 * rr()], [0, rr() * 3, 0], .014); }
    for (let z = WLP[1] + .08; z < WLP[2] - .1; z += .2) { const zz = z + .02 * (rr() - .5), x = WLP[0], y = hC(x, zz); b.add(G.ico0, ['#a39f95', '#9a9488'][Math.floor(rr() * 2)], [x, y + .11, zz], [.06, .04, .08], [0, rr() * 3, 0], .014); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; m.visible = false; g.add(m); return m; })();
  const mkLoaf = sd => { const m = qmk(sd, b => { b.add(G.ico1, '#c8863c', [0, .02, 0], [.045, .028, .036], [0, 0, 0], .008); b.box('#a8662c', [0, .042, 0], [.05, .004, .006], [0, .5, 0], .002); b.box('#a8662c', [.012, .041, .008], [.04, .004, .006], [0, -.3, 0], .002); }); m.visible = false; g.add(m); return m; };
  const LOAF = [mkLoaf(19300), mkLoaf(19301), mkLoaf(19302)];
  const mkJug = sd => { const m = qmk(sd, b => { b.add(G.cylT, '#a8683c', [0, 0, 0], [.03, .07, .03], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [0, .06, 0], [.02, .035, .02], [0, 0, 0], .003); }); m.visible = false; g.add(m); return m; };
  const JUG = mkJug(19310);
  // ---- the mats (the old man is given a seat, 19:32; the neighbour and the foreigner sit together, 19:34): a woven mat on the ground
  const mkMat = (sd, x, z, ry, col) => { const m = qmk(sd, b => { b.box(col, [0, .006, 0], [.36, .012, .27], [0, 0, 0], .004); b.box('#efe6d0', [0, .013, .1], [.36, .003, .03], [0, 0, 0], .001); b.box('#6a4a30', [0, .013, -.1], [.36, .003, .03], [0, 0, 0], .001); }); m.position.set(x, hC(x, z), z); m.rotation.y = ry; m.visible = false; g.add(m); return m; };
  const MAT_AGED = [mkMat(19320, 4.75, 12.35, 0, '#b88a58'), mkMat(19321, 5.2, 12.4, 0, '#a8706a'), mkMat(19322, 5.65, 12.35, 0, '#b88a58')];
  const MAT_SHARE = [mkMat(19325, 1.15, 12.3, .0, '#b88a58'), mkMat(19326, 1.8, 12.3, .0, '#a8706a')];
  // the town lights stay out in daylight; the glow of the dwelling and the lamp are lit in their own shots
  const crit109 = t => {
    qSet(qAkGl, .2 * qFl(t));
    torchG.forEach(([s, s2]) => { s.visible = s2.visible = false; }); gateG.visible = false; gateL.intensity = 0; torchL.forEach(l => { l.intensity = 0; }); WINS.forEach(w => { w.s.visible = false; });
    lampsOn(t);
    const sid = SID;
    idolM.visible = sid === 'idols'; judgeSeat.visible = ['judge', 'poor', 'great'].includes(sid); wallG.visible = ['hate', 'revenge', 'love', 'neighbor'].includes(sid);
    sickHung.visible = sid === 'sabbath'; BASK.forEach((m, i) => { m.visible = ['gleanings', 'foreigner', 'end'].includes(sid) || (sid === 'steal' && i === 1); });
    MAT_AGED.forEach(m => { m.visible = sid === 'aged'; }); MAT_SHARE.forEach(m => { m.visible = sid === 'lovehim' || sid === 'foreigner2'; });
  };
