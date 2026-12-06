  // ---- Exodus 26 (26:1-37): the tent. Ten sheets of fine linen with violet, purple and scarlet yarn and cherubim woven in (26:1-6); eleven sheets of goat hair over it (26:7-13); coverings of red-dyed rams' skins (26:14);
  // upright frames of acacia wood overlaid with gold on silver bases, joined by bars (26:15-29); set it up as it was shown you on the mountain (26:30); the veil on four gold-covered columns that divides the holy place from the holy of holies (26:31-33);
  // the ark of the covenant behind it with its cover; the table on the north side and the lampstand on the south (26:34-35); the screen of the entrance on five gold-covered columns (26:36-37).
  // Cinematic interpretation (Scripture gives measures, not pictures): the proportions and the colors of the tent, the pixel-woven cherubim, the lifting of the roof so that the inside can be seen (a cutaway), the workers, the terrace of pale stone (laid in Exodus 25), and the light.
@@SH@@
  const MP = [6.2, 5.45];                                              // where Moses stands, at the foot of the mountain
  const TC = [8.0, 4.95], HL = 1.2, THW = .475, WH = .8;                // the tent: centre, half length (east-west), half width (north-south), height of the walls; the entrance faces east
  const XW = TC[0] - HL, XE = TC[0] + HL, ZN = TC[1] - THW, ZS = TC[1] + THW, VX = XW + .9;   // west and east end, north and south side, the place of the veil
  const FY = TFY;                                  // the terrace of pale stone: half length, half width, and its level (the stage's gAt gives the same level to the people and the camera)
  const SANY = FY;
  const AK = [XW + .45, TC[1]], TB = [TC[0] + .45, ZN + .25], LS = [TC[0] + .45, ZS - .25];   // the ark (behind the veil), the table (north side), the lampstand (south side)
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };   // a mesh that goes into a group of its own
  const goldM = c => new THREE.MeshLambertMaterial({ color: c });
  // ---------------- the terrace of pale stone (Exodus 25)
  const slab = mkM(7600, b => { b.box('#8c8068', [0, -.29, 0], [2 * TPX, .54, 2 * TPZ], [0, 0, 0], .012);
    for (let ix = 0; ix < 10; ix++) for (let iz = 0; iz < 8; iz++) b.box(['#b4a584', '#ab9c7c', '#bcad8c'][(ix * 3 + iz * 2) % 3], [(ix - 4.5) * (2 * TPX / 10), -.015, (iz - 3.5) * (2 * TPZ / 8)], [2 * TPX / 10 - .014, .03, 2 * TPZ / 8 - .014], [0, 0, 0], .01); }, false);
  slab.position.set(TC[0], FY, TC[1]);
  // pixel-woven cherubim (a flat figure with a body, a head and two stepped wings), drawn in the plane of the cloth: m maps (across, up, thickness) to x y z, ms does the same for sizes
  const cherubPix = (b, m, ms, s, th, w0) => {
    const bx = (col, cu, cv, su, sv) => b.box(col, m(cu * s, cv * s, w0), ms(su * s, sv * s, th), [0, 0, 0], .012);
    bx('#e8bc44', 0, 0, .026, .09); bx('#f4d060', 0, .062, .034, .034);
    [[.03, .1], [.012, .085], [-.006, .065], [-.024, .045]].forEach(([cv, len], k) => [-1, 1].forEach(sg => bx(k % 2 ? '#dcae3c' : '#f0c850', sg * (.013 + len / 2), cv, len, .016)));
  };
  const mTop = (u, v, w) => [u, w, v], msTop = (su, sv, sw) => [su, sw, sv];          // on a sheet that lies flat: across = x, up = z, thickness = y
  const mVeil = (u, v, w) => [w, v, u], msVeil = (su, sv, sw) => [sw, sv, su];        // on the veil: across = z, up = y, thickness = x
  // ---------------- the sheets (26:1-14): linen, goat hair, red rams' skins. Each sheet is a top and two sides that hang down; it lies flat on the terrace while it is made, and it is lowered onto the frames at the setup
  const STR = [];
  const mkStrip = (layer, i, wd, x, cols, side, drop, wt, fy, roofOff, hov, tApp, l0, l1) => {
    const grp = new THREE.Group(), sd = 8000 + layer * 100 + i * 5;
    const top = mkG(sd, b => { b.box(cols[i % 2], [0, 0, 0], [wd - .006, .008, wt], [0, 0, 0], .02); }); grp.add(top);
    const mkSide = (s, k) => { const piv = new THREE.Group(); piv.position.set(0, 0, s * wt / 2); const m = mkG(sd + 1 + k, b => { b.box(side, [0, 0, s * drop / 2], [wd - .006, .008, drop], [0, 0, 0], .02); }); piv.add(m); grp.add(piv); return piv; };
    const pivN = mkSide(-1, 0), pivS = mkSide(1, 1);
    const o = { layer, i, grp, pivN, pivS, x, fy, roofOff, hov, tApp, l0, l1, bands: [], figs: [] };
    grp.visible = false; g.add(grp); STR.push(o); return o;
  };
  const LIN = [], GOA = [], SKN = [];
  for (let i = 0; i < 10; i++) { const o = mkStrip(0, i, .24, XW + .12 + .24 * i, ['#efe6d2', '#e9dfc8'], '#e2d8c0', .5, 2 * THW + .18, .014, .012, .35, 3.1 + .13 * i, 26.2 + .06 * i, 27.0 + .06 * i); LIN.push(o);
    // the yarns: violet, purple and scarlet run along the sheet and weave in as the words are spoken (5.13, 6.03, 6.63); the cherubim are woven in at 8.02
    [['#4a3fa6', -.05, 5.13 + .03 * i], ['#8a3a96', 0, 6.03 + .03 * i], ['#c0322c', .05, 6.63 + .03 * i]].forEach(([col, dx, ta], k) => { const m = mkG(8400 + i * 3 + k, b => { b.box(col, [dx, .006, 0], [.026, .006, 2 * THW + .1], [0, 0, 0], .02); }, false); m.userData = { ta }; o.grp.add(m); o.bands.push(m); });
    [-.27, .27].forEach((dz, k) => { const m = mkG(8500 + i * 2 + k, b => { cherubPix(b, mTop, msTop, 1, .008, .011); }, false); m.position.set(0, 0, dz); m.rotation.y = k ? Math.PI : 0; m.userData = { ta: 8.02 + .06 * i + .2 * k }; o.grp.add(m); o.figs.push(m); }); }
  for (let i = 0; i < 11; i++) GOA.push(mkStrip(1, i, .24, XW + .12 + .24 * i, ['#3a2e27', '#43362d'], '#33291f', .58, 2 * THW + .2, .034, .03, .5, 11.3 + .16 * i, 27.2 + .05 * i, 28.0 + .05 * i));
  for (let i = 0; i < 4; i++) SKN.push(mkStrip(2, i, .625, XW + .3125 + .625 * i, ['#a8321f', '#9a2a1a'], '#8c2416', .62, 2 * THW + .22, .054, .05, .65, 15.3 + .5 * i, 28.2 + .12 * i, 28.9 + .12 * i));
  // ---------------- the frames (26:15-25): acacia wood, overlaid with gold, on silver bases. 12 on each long side and 5 at the west end. They lie on the terrace, rise one after another (17.85-20.0), then the gold goes on (20.1-21.2) and the silver bases (21.6-23.2)
  const FR = [];
  const mkFrame = (wall, i, n) => {
    const fw = (wall === 'W' ? 2 * THW : 2 * HL) / n, hh = WH - .05, sd = 7900 + FR.length * 5;
    const pos = wall === 'N' ? [XW + fw * (i + .5), ZN] : wall === 'S' ? [XW + fw * (i + .5), ZS] : [XW, ZN + fw * (i + .5)];
    const root = new THREE.Group(), tilt = new THREE.Group(); root.add(tilt); tilt.position.y = .05; root.position.set(pos[0], FY, pos[1]); root.rotation.y = wall === 'N' ? 0 : wall === 'S' ? Math.PI : Math.PI / 2;
    const bdull = mkG(sd + 3, b => { b.box('#8a8272', [0, .018, 0], [fw - .02, .036, .066], [0, 0, 0], .008); }); root.add(bdull);
    const base = mkG(sd, b => { b.box('#d8dce4', [0, .014, 0], [fw + .01, .028, .08], [0, 0, 0], .01); b.box('#bcc2cc', [0, .039, 0], [fw - .012, .022, .07], [0, 0, 0], .01); }); base.scale.y = .001; root.add(base);
    const wood = mkG(sd + 1, b => { b.box(['#9a6a38', '#8c5e32', '#a6743f'][(i + FR.length) % 3], [0, hh / 2, 0], [fw - .014, hh, .04], [0, 0, 0], .02); }); tilt.add(wood);
    const gold = mkG(sd + 2, b => { b.box('#e4b63e', [0, hh / 2, 0], [fw + .002, hh, .054], [0, 0, 0], .014); for (const yy of [.15, .37, .59]) b.box('#f4d060', [0, yy, -.032], [.03, .022, .014], [0, 0, 0], .006); }); gold.scale.y = .001; tilt.add(gold);
    const o = { wall, i, root, tilt, base, bdull, wood, gold, fw, lie: wall === 'W' ? Math.PI / 2 : -Math.PI / 2 };
    o.t0 = wall === 'N' ? 17.85 + .1 * i : wall === 'S' ? 18.0 + .1 * i : 19.0 + .1 * i;          // the frame starts to rise
    o.tg = wall === 'W' ? 20.25 + .08 * i : 20.1 + .075 * (wall === 'N' ? i : 11 - i);                 // the gold goes on
    o.ts = wall === 'W' ? 22.6 + .1 * i : 21.6 + .09 * (wall === 'N' ? i : 11 - i);                    // the silver bases
    tilt.rotation.x = o.lie; root.visible = false; g.add(root); FR.push(o); return o;
  };
  for (let i = 0; i < 12; i++) mkFrame('N', i, 12);
  for (let i = 0; i < 12; i++) mkFrame('S', i, 12);
  for (let i = 0; i < 5; i++) mkFrame('W', i, 5);
  // the bars (26:26-29): three along each long side and two across the west end, through the gold rings on the outside of the frames, slid in from the end
  const BAR = [];
  [['N', .2], ['N', .42], ['N', .64], ['S', .2], ['S', .42], ['S', .64], ['W', .3], ['W', .55]].forEach(([wall, y], k) => {
    const long = wall !== 'W', m = mkM(8200 + k, b => { b.box('#e8bc44', [0, 0, 0], long ? [2 * HL + .06, .024, .024] : [.024, .024, 2 * THW + .04], [0, 0, 0], .014); });
    BAR.push({ m, wall, y: FY + .05 + y, t: 23.55 + .3 * k }); });
  // ---------------- the veil and its four columns (26:31-33), the screen of the entrance and its five columns (26:36-37)
  const clothTex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const tx = new THREE.CanvasTexture(c); tx.magFilter = THREE.NearestFilter; tx.minFilter = THREE.NearestFilter; tx.generateMipmaps = false; tx.colorSpace = THREE.SRGBColorSpace; return tx; };
  const weave = (x, w, h) => { for (let y = 0; y < h; y += 2) { x.fillStyle = 'rgba(0,0,0,.10)'; x.fillRect(0, y, w, 1); } for (let q = 0; q < w; q += 4) { x.fillStyle = 'rgba(255,255,255,.05)'; x.fillRect(q, 0, 1, h); } };
  const veilTex = clothTex(72, 96, (x, w, h) => { const C = ['#40399a', '#7a3a90', '#b3302a']; for (let q = 0; q < w; q += 8) { x.fillStyle = C[(q / 8) % 3]; x.fillRect(q, 0, 8, h); x.fillStyle = '#e8dcc0'; x.fillRect(q + 7, 0, 1, h); } weave(x, w, h); x.fillStyle = '#e4b63e'; x.fillRect(0, 0, w, 3); x.fillRect(0, h - 3, w, 3); });
  const screenTex = clothTex(120, 96, (x, w, h) => { const C = ['#40399a', '#ece2c8', '#7a3a90', '#ece2c8', '#b3302a', '#ece2c8']; for (let q = 0; q < w; q += 10) { x.fillStyle = C[(q / 10) % 6]; x.fillRect(q, 0, 10, h); } weave(x, w, h);
    x.fillStyle = '#e4b63e'; x.fillRect(0, 0, w, 3); for (const yy of [30, 62]) for (let q = 5; q < w; q += 12) { x.beginPath(); x.moveTo(q, yy - 5); x.lineTo(q + 5, yy); x.lineTo(q, yy + 5); x.lineTo(q - 5, yy); x.fill(); } });
  const cloth = (tex, wd, ht) => { const gm = new THREE.PlaneGeometry(wd, ht); gm.translate(0, -ht / 2, 0); gm.rotateY(Math.PI / 2); const m = new THREE.Mesh(gm, new THREE.MeshLambertMaterial({ map: tex, side: THREE.DoubleSide })); m.castShadow = true; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const VH = .66, VY0 = .74;                         // the veil hangs from a rail at this height above the floor, and is this tall
  const veilM = cloth(veilTex, 2 * THW - .06, VH);
  const scrM = cloth(screenTex, 2 * THW - .06, .62);
  const mkCol = (sd, x, z, h, baseCol, baseSz) => { const root = new THREE.Group(); root.position.set(x, FY, z);
    const base = mkG(sd, b => { b.box(baseCol[0], [0, .016, 0], [baseSz, .032, baseSz], [0, 0, 0], .01); b.box(baseCol[1], [0, .04, 0], [baseSz - .02, .016, baseSz - .02], [0, 0, 0], .01); }); root.add(base);
    const wood = mkG(sd + 1, b => { b.box('#8e5e32', [0, h / 2, 0], [.04, h, .04], [0, 0, 0], .02); }); wood.position.y = .048; wood.scale.y = .001; root.add(wood);
    const gold = mkG(sd + 2, b => { b.box('#e4b63e', [0, h / 2, 0], [.05, h, .05], [0, 0, 0], .014); b.box('#f4d060', [0, h - .006, 0], [.062, .02, .062], [0, 0, 0], .008); }); gold.position.y = .048; gold.scale.y = .001; root.add(gold);
    root.visible = false; g.add(root); return { root, base, wood, gold, h }; };
  const VCOL = [0, 1, 2, 3].map(k => mkCol(8600 + k * 4, VX, ZN + (2 * THW) * (k + .5) / 4, VY0 - .05, ['#d8dce4', '#bcc2cc'], .08));      // four columns on bases of silver
  const SCOL = [0, 1, 2, 3, 4].map(k => mkCol(8700 + k * 4, XE, ZN + (2 * THW) * k / 4, VY0 - .02, ['#b2743c', '#9a6030'], .085));          // five columns on bases of bronze (26:37)
  const vRail = mkM(8650, b => { b.box('#e4b63e', [0, 0, 0], [.022, .022, 2 * THW], [0, 0, 0], .01); }, false), sRail = mkM(8750, b => { b.box('#e4b63e', [0, 0, 0], [.022, .022, 2 * THW], [0, 0, 0], .01); }, false);
  const VFIG = [0, 1, 2].map(k => { const m = mkM(8660 + k, b => { cherubPix(b, mVeil, msVeil, 1.4, .012, .0); }); m.userData = { z: ZN + 2 * THW * (k + .5) / 3, ta: 35.2 + .4 * k }; return m; });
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
  // ---------------- the glow on the floor of the two rooms (26:33: the holy place and the holy of holies; cinematic interpretation: a soft warm light shows which is which)
  const holyG = pool(.62, 0xffc870, 0); holyG.visible = false; holyG.scale.set(1.25, 1, .75); holyG.position.set((VX + XE) / 2, SANY + .012, TC[1]); g.add(holyG);
  const hohG = pool(.42, 0xffd890, 0); hohG.visible = false; hohG.scale.set(1.05, 1, 1.1); hohG.position.set(XW + .45, SANY + .012, TC[1]); g.add(hohG);
  const exo26 = t => {
    const sid = SID, inter = INTER.includes(sid);
    hold(MO, 1, stMo, [.04, 1, 0], true);
    slab.visible = true;
    // ---- the sheets (26:1-14): they are laid on the terrace one after another (linen 3.1, goat hair 11.3, skins 15.3), taken away at the cut to the frames (17.7), and lowered over the standing frames at the setup (26.2-28.9)
    STR.forEach(o => {
      const flat = t >= o.tApp && t < 17.7, drape = t >= o.l0 && !inter;
      o.grp.visible = flat || drape; if (!o.grp.visible) return;
      if (flat) {
        const u = smooth(o.tApp, o.tApp + .55, t);
        o.grp.position.set(o.x, FY + o.fy + o.hov * (1 - u) * (1 - u), TC[1]); o.grp.scale.set(Math.max(.001, u), 1, 1); o.pivN.rotation.x = 0; o.pivS.rotation.x = 0;
        o.bands.forEach(m => { const k = smooth(m.userData.ta, m.userData.ta + .6, t); m.visible = k > .01; m.scale.set(1, 1, Math.max(.001, k)); });
        o.figs.forEach(m => { const k = smooth(m.userData.ta, m.userData.ta + .4, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
      } else {
        const u = smooth(o.l0, o.l1, t), k = smooth(o.l0 + .3, o.l1 + .15, t);
        o.grp.position.set(o.x, FY + WH + o.roofOff + .5 * (1 - u) * (1 - u), TC[1]); o.grp.scale.set(1, 1, 1); o.pivN.rotation.x = -k * Math.PI / 2; o.pivS.rotation.x = k * Math.PI / 2;
        o.bands.forEach(m => { m.visible = true; m.scale.set(1, 1, 1); }); o.figs.forEach(m => { m.visible = true; m.scale.setScalar(1); });
      } });
    // ---- the frames (26:15-25): each lies on the terrace, rises, takes its gold and its silver base
    FR.forEach(o => {
      const vis = t >= o.t0 - .4; o.root.visible = vis; if (!vis) return;
      const gs = smooth(o.t0 - .4, o.t0 - .05, t), e = smooth(o.t0, o.t0 + .8, t);
      o.root.scale.setScalar(Math.max(.001, gs)); o.tilt.rotation.x = o.lie * (1 - e);
      o.gold.scale.y = Math.max(.001, smooth(o.tg, o.tg + .45, t)); o.base.scale.y = Math.max(.001, smooth(o.ts, o.ts + .3, t));
    });
    // ---- the bars (26:26-29)
    BAR.forEach(o => { const u = smooth(o.t, o.t + .75, t); o.m.visible = t >= o.t - .01 && !(sid === 'mount');
      if (o.wall === 'W') o.m.position.set(XW - .035, o.y, TC[1] + (o.y > FY + .3 ? -1 : 1) * .9 * (1 - u)); else o.m.position.set(TC[0] + 1.3 * (1 - u), o.y, o.wall === 'N' ? ZN - .035 : ZS + .035); });
    // ---- the columns, the rail and the veil (26:31-33)
    VCOL.forEach((c, k) => { const tw = 31.55 + .12 * k, tg = 36.95 + .22 * k; c.root.visible = t >= tw; c.wood.visible = c.gold.visible = true;
      c.wood.scale.y = Math.max(.001, smooth(tw, tw + .6, t)); c.gold.scale.y = Math.max(.001, smooth(tg, tg + .5, t)); });
    { const u = smooth(32.0, 33.3, t); veilM.visible = u > .01; veilM.position.set(VX, FY + VY0, TC[1]); veilM.scale.set(1, Math.max(.001, u), 1); vRail.visible = t > 31.9; vRail.position.set(VX, FY + VY0 + .011, TC[1]); }
    VFIG.forEach((m, k) => { const q = smooth(m.userData.ta, m.userData.ta + .45, t); m.visible = q > .01 && smooth(32.0, 33.3, t) > .99; m.scale.setScalar(Math.max(.001, q)); m.position.set(VX + .006, FY + VY0 - VH * .52, m.userData.z); });
    { const k1 = ON(t, 40.9, 41.6, 42.0, 42.6), k2 = ON(t, 42.1, 42.8, 44.9, 45.6); holyG.visible = k1 > .01; holyG.material.opacity = .34 * k1; hohG.visible = k2 > .01; hohG.material.opacity = .42 * k2; }
    // ---- the ark of the covenant and its cover (26:34): it is lowered into the room behind the veil
    { const vis = t >= 45.55, u = smooth(45.6, 46.8, t), d = .5 * (1 - u) * (1 - u);
      [arkWood, arkOut, arkIn, arkMold].forEach(m => { m.visible = vis; m.scale.set(1, 1, 1); m.position.set(AK[0], SANY + d, AK[1]); });
      ringM.forEach(m => { m.visible = vis; m.scale.setScalar(1); m.position.set(AK[0] + m.userData.x, SANY + .06 + d, AK[1] + m.userData.z); });
      poleM.forEach(m => { m.visible = vis; m.position.set(AK[0], SANY + .06 + d, AK[1] + m.userData.z); });
      tabM.forEach((m, i) => { m.visible = vis; m.position.set(AK[0] + (i ? .05 : -.05), SANY + .076 + d, AK[1]); m.rotation.y = 0; });
      const uc = smooth(47.6, 48.5, t); coverM.visible = uc > .01; coverM.position.set(AK[0], SANY + AH + .55 * (1 - uc) * (1 - uc), AK[1]);
      { const k = ON(t, 48.3, 48.55, 48.7, 49.1); glintC.visible = k > .01; glintC.material.opacity = .8 * k; glintC.position.set(AK[0], SANY + AH + .04, AK[1]); }
      CHER.forEach((o, i) => { const uu = smooth(48.1 + .12 * i, 48.8 + .12 * i, t), wo = smooth(48.4 + .15 * i, 49.8 + .15 * i, t); o.grp.visible = uu > .01; o.grp.scale.setScalar(Math.max(.001, uu)); o.grp.position.set(AK[0] + o.s * .16, SANY + AH + .02, AK[1]);
        o.wings.forEach(({ w, fs, z }) => { w.rotation.x = z * .42 * wo; fs.forEach((f, j) => { f.rotation.z = -(CHF[j] * .93 * wo + .04 + .02 * j * (1 - wo)); f.rotation.x = 0; }); w.position.y = .13 + .003 * Math.sin(t * 1.7 + i); }); }); }
    // ---- the table on the north side (26:35): it is lowered, the bread is set on it
    { const u = smooth(49.3, 50.5, t), d = .5 * (1 - u) * (1 - u); tblWood.visible = tblGold.visible = t >= 49.25; tblWood.position.set(TB[0], SANY + d, TB[1]); tblGold.position.set(TB[0], SANY + d, TB[1]); }
    LOAF.forEach((m, k) => { const tt = 50.95 + .22 * k, uu = Math.min(1, Math.max(0, (t - tt) / .28)), d = m.userData; m.visible = t > tt; m.position.set(TB[0] + d.x, SANY + TBH + .02 + d.y + .14 * (1 - uu) * (1 - uu), TB[1] + d.z); });
    // ---- the lampstand on the south side (26:35): the stem, then the six branches
    { const u = smooth(52.2, 53.1, t); lsStem.visible = u > .01; lsStem.scale.set(1, Math.max(.001, u), 1); lsStem.position.set(LS[0], SANY, LS[1]);
      LBR.forEach((m, i) => { const ub = smooth(53.0 + .22 * i, 53.5 + .22 * i, t); m.visible = ub > .01; m.scale.set(Math.max(.001, ub), 1, 1); m.position.set(LS[0], SANY, LS[1]); }); }
    FLM.forEach(o => { o.m.visible = false; o.gl.visible = false; }); lampL.intensity = 0;
    // ---- the screen of the entrance and its five columns (26:36-37)
    SCOL.forEach((c, k) => { const tw = 54.4 + .12 * k, tg = 59.8 + .2 * k; c.root.visible = t >= tw; c.wood.scale.y = Math.max(.001, smooth(tw, tw + .6, t)); c.gold.scale.y = Math.max(.001, smooth(tg, tg + .5, t)); });
    { const u = smooth(55.4, 56.7, t); scrM.visible = u > .01; scrM.position.set(XE, FY + VY0 - .02, TC[1]); scrM.scale.set(1, Math.max(.001, u), 1); sRail.visible = t > 55.3; sRail.position.set(XE, FY + VY0 - .009, TC[1]); }
    preS.visible = preG.visible = preG2.visible = false; tabG.visible = false;
  };
