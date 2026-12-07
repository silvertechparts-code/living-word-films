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
  // ================================ Exodus 27 (27:1-21): the altar of burnt offering, the court of the tent, the oil for the lamp
  // The tent of Exodus 26 stands finished (exo26 at its last moment); the court, the altar and the lamp are new. Cinematic interpretation (Scripture gives measures, not pictures): the proportions,
  // the sand of the court, the place of the altar between the gate and the tent, the way the pieces rise, the people who bring the oil, the little priests of the cutaway.
  const CHT = .5, FC = FY - .02;                       // the hangings: five cubits, half the walls of the tent; the floor of the court (a little below the terrace of pale stone)
  const CCX = (CX0 + CX1) / 2, CCZ = (CZ0 + CZ1) / 2;
  const AX = 10.35, AZ = TC[1], QW = .62, QH = .38, QT = .04;       // the altar: centre, side (five cubits), height (three cubits), thickness of the planks
  const BRZ = ['#b8763a', '#c4823e', '#aa6a32'], BRH = '#d8924a', SLV = ['#d8dce4', '#c2c8d2'];
  const nsm = x => Math.max(.001, x);
  const rodB = (b, col, p0, p1, th) => { const dx = p1[0] - p0[0], dy = p1[1] - p0[1], dz = p1[2] - p0[2], L = Math.hypot(dx, dy, dz); b.box(col, [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2], [th, th, L], [-Math.asin(dy / L), Math.atan2(dx, dz), 0], .006); };
  // ---------------- the floor of the court: beaten earth, level with the terrace; a deep skirt hides the ground under it
  let CMIN = 9; for (let i = 0; i <= 14; i++) for (let j = 0; j <= 8; j++) CMIN = Math.min(CMIN, hC(CX0 - .35 + (CX1 + .9 - CX0 + .35) * i / 14, CZ0 - .35 + (CZ1 - CZ0 + .7) * j / 8));
  const cfloor = mkM(9101, b => { const dp = Math.max(.3, FC - CMIN + .16), x0 = CX0 - .35, x1 = CX1 + .9; b.box('#d0b782', [(x0 + x1) / 2, -dp / 2, CCZ], [x1 - x0, dp, CZ1 - CZ0 + .7], [0, 0, 0], .012);
    const r = rng(9102); for (let k = 0; k < 110; k++) { const x = CX0 + .1 + (CX1 + .8 - CX0 - .2) * r(), z = CZ0 + .1 + (CZ1 - CZ0 - .2) * r(); if (Math.abs(x - TC[0]) < TPX + .06 && Math.abs(z - TC[1]) < TPZ + .06) continue;
      b.box(['#c6ac76', '#d8c28e', '#bfa670', '#dac898'][k % 4], [x, .003, z], [.12 + .26 * r(), .006, .08 + .2 * r()], [0, r() * 3, 0], .02); } }, false);
  cfloor.position.y = FC; cfloor.receiveShadow = true;
  // ---------------- the posts of the court (27:9-19): twenty on each long side, ten at the west end, fifteen cubits of hangings and three posts on each side of the gate, four posts at the gate; bases of bronze, hooks and fillets of silver
  const PERI = [], GATEZ = [4.25, 4.7167, 5.1833, 5.65];
  for (let i = 0; i <= 20; i++) PERI.push([CX0 + (CX1 - CX0) * i / 20, CZ0, 'N']);
  for (const z of [3.55, 3.9, 4.25, 4.7167, 5.1833, 5.65, 6.0, 6.35]) PERI.push([CX1, z, 'E']);
  for (let i = 20; i >= 0; i--) PERI.push([CX0 + (CX1 - CX0) * i / 20, CZ1, 'S']);
  for (let i = 9; i >= 1; i--) PERI.push([CX0, CZ0 + (CZ1 - CZ0) * i / 10, 'W']);
  const NP = PERI.length;
  const POSTS = PERI.map(([x, z, side], k) => { const al = (side === 'N' || side === 'S'), sd = 9200 + k * 4;
    const shaft = mkM(sd, b => { b.add(G.cyl6, '#e2cfa4', [0, .045, 0], [.021, CHT - .045, .021], [0, 0, 0], .01); }, true);
    const base = mkM(sd + 1, b => { b.add(G.cylT, BRZ[k % 3], [0, 0, 0], [.056, .036, .056], [0, 0, 0], .01); b.add(G.cyl6, BRH, [0, .036, 0], [.036, .012, .036], [0, 0, 0], .008); }, false);
    const top = mkM(sd + 2, b => { b.add(G.cyl6, SLV[0], [0, CHT - .075, 0], [.03, .024, .03], [0, 0, 0], .008); b.add(G.ico0, SLV[1], [0, CHT + .004, 0], [.026, .026, .026], [0, 0, 0], .008);
      for (const s of [-1, 1]) b.box(SLV[0], al ? [s * .028, CHT - .03, 0] : [0, CHT - .03, s * .028], al ? [.026, .014, .014] : [.014, .014, .026], [0, 0, 0], .008); }, false);
    const o = { x, z, side, k, shaft, base, top, gate: side === 'E' && GATEZ.some(q => Math.abs(q - z) < .01) };
    o.t0 = 27.8 + 1.6 * k / (NP - 1); o.tb = 32.55 + 1.05 * k / (NP - 1); o.tt = 33.95 + 1.15 * k / (NP - 1);
    for (const m of [shaft, base, top]) m.position.set(x, FC, z); return o; });
  // ---------------- the hangings of fine linen (27:9-15), five cubits high: they unroll downward from the hooks
  const HANGS = [];
  for (let k = 0; k < NP; k++) { const a = POSTS[k], c = POSTS[(k + 1) % NP]; if (a.gate && c.gate) continue;
    const dx = c.x - a.x, dz = c.z - a.z, w = Math.hypot(dx, dz), ry = Math.abs(dx) > Math.abs(dz) ? 0 : Math.PI / 2, hh = CHT - .06;
    const m = mkM(9500 + k, b => { b.box('#f2ead8', [0, -hh / 2, 0], [w - .014, hh, .012], [0, 0, 0], .012); for (let q = -1; q <= 1; q++) b.box('#e6dcc4', [q * w * .27, -hh / 2, 0], [.022, hh - .012, .016], [0, 0, 0], .01); b.box('#e0d6bc', [0, -hh + .008, 0], [w - .014, .016, .016], [0, 0, 0], .01); }, false);
    m.position.set((a.x + c.x) / 2, FC + CHT - .03, (a.z + c.z) / 2); m.rotation.y = ry; HANGS.push({ m, t0: 29.9 + 2.0 * k / (NP - 1), k }); }
  // ---------------- the screen of the gate (27:16): twenty cubits of violet, purple and scarlet yarn and fine linen, embroidered, on four posts
  const gateM = cloth(screenTex, GATEZ[3] - GATEZ[0] - .04, CHT - .06);
  // ---------------- the tent pegs of bronze (27:19) with their cords to the posts
  const PEGS = []; { const pts = [[CX0, CZ0, -1, -1], [CX1, CZ0, 1, -1], [CX0, CZ1, -1, 1], [CX1, CZ1, 1, 1]];
    const pk2 = []; pts.forEach(([x, z, sx, sz]) => pk2.push([x + sx * .13, z + sz * .15, x, z]));
    for (const i of [5, 10, 15]) { const x = CX0 + (CX1 - CX0) * i / 20; pk2.push([x, CZ0 - .22, x, CZ0]); pk2.push([x, CZ1 + .22, x, CZ1]); }
    pk2.push([CX0 - .22, CCZ, CX0, CCZ - .035]); pk2.push([CX1 + .22, 3.55 - .12, CX1, 3.55]); pk2.push([CX1 + .22, 6.35 + .12, CX1, 6.35]);
    pk2.forEach(([px, pz, qx, qz], k) => { const dxz = Math.hypot(px - qx, pz - qz), ux = (px - qx) / dxz, uz = (pz - qz) / dxz;
      const m = mkM(9700 + k, b => { b.box(BRZ[k % 3], [0, .07, 0], [.026, .14, .026], [0, 0, 0], .01); b.box(BRH, [0, .15, 0], [.046, .02, .046], [0, 0, 0], .008); rodB(b, '#7a5a38', [0, .15, 0], [qx - px, CHT - .03 - 0, qz - pz], .01); }, false);
      m.position.set(px, FC, pz); PEGS.push({ m, t0: 41.55 + .17 * k, k }); }); }
  // ---------------- the altar of burnt offering (27:1-8): acacia planks, hollow, a horn at each corner, covered in bronze
  const mkWall = (k, side) => { const al = side === 'N' || side === 'S', L = al ? QW : QW - 2 * QT, s = (side === 'N' || side === 'W') ? -1 : 1;
    return mkM(9300 + k, b => { for (let q = 0; q < 3; q++) b.box(['#9a6a38', '#8c5e32', '#a6743f'][(q + k) % 3], [0, QH * (q + .5) / 3, 0], al ? [L, QH / 3 - .004, QT] : [QT, QH / 3 - .004, L], [0, 0, 0], .02); }, true); };
  const ALTW = ['N', 'E', 'S', 'W'].map((sd, k) => { const m = mkWall(k, sd), al = sd === 'N' || sd === 'S', s = (sd === 'N' || sd === 'W') ? -1 : 1; m.position.set(AX + (al ? 0 : s * (QW / 2 - QT / 2)), FC, AZ + (al ? s * (QW / 2 - QT / 2) : 0)); return { m, t0: 2.65 + .22 * k, sd }; });
  const altIn = mkM(9310, b => { b.box('#2e2620', [0, .045, 0], [QW - 2 * QT - .004, .02, QW - 2 * QT - .004], [0, 0, 0], .02); b.box('#4a403a', [-.08, .058, .06], [.14, .008, .1], [0, .4, 0], .02); b.box('#3a322c', [.1, .058, -.07], [.12, .008, .12], [0, -.3, 0], .02); }, false);
  altIn.position.set(AX, FC, AZ);
  const mkSheet = (k, sd) => { const al = sd === 'N' || sd === 'S', s = (sd === 'N' || sd === 'W') ? -1 : 1;
    const m = mkM(9320 + k, b => { b.box(BRZ[k % 3], [0, QH / 2, 0], al ? [QW + .032, QH, .012] : [.012, QH, QW + .032], [0, 0, 0], .02); for (const yy of [QH / 3, 2 * QH / 3]) b.box(BRH, [0, yy, 0], al ? [QW + .034, .006, .014] : [.014, .006, QW + .034], [0, 0, 0], .01);
      b.box(BRH, [0, QH - .004, 0], al ? [QW + .034, .012, .016] : [.016, .012, QW + .034], [0, 0, 0], .01); }, false);
    m.position.set(AX + (al ? 0 : s * (QW / 2 + .006)), FC, AZ + (al ? s * (QW / 2 + .006) : 0)); return { m, t0: 7.3 + .16 * k }; };
  const ALTB = ['N', 'E', 'S', 'W'].map((sd, k) => mkSheet(k, sd));
  const rimM = mkM(9330, b => { for (const s of [-1, 1]) { b.box(BRH, [0, QH + .005, s * (QW / 2 + .005)], [QW + .05, .012, .03], [0, 0, 0], .01); b.box(BRH, [s * (QW / 2 + .005), QH + .005, 0], [.03, .012, QW - .02], [0, 0, 0], .01); } }, false);
  rimM.position.set(AX, FC, AZ);
  const hornB = (b, col, sx, sz, f) => { b.box(col, [sx * .004 * f, .03 * f, sz * .004 * f], [.05 * f, .06 * f, .05 * f], [0, 0, 0], .012); b.box(col, [sx * .012 * f, .075 * f, sz * .012 * f], [.04 * f, .05 * f, .04 * f], [sz * .22, 0, -sx * .22], .012); b.box(col, [sx * .028 * f, .115 * f, sz * .028 * f], [.027 * f, .04 * f, .027 * f], [sz * .5, 0, -sx * .5], .012); };
  const HORN = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sz], k) => { const cx = AX + sx * (QW / 2 - .035), cz = AZ + sz * (QW / 2 - .035);
    const wd = mkM(9340 + k, b => hornB(b, '#9a6a38', sx, sz, 1), true), br = mkM(9350 + k, b => hornB(b, BRZ[k % 3], sx, sz, 1.16), false);
    wd.position.set(cx, FC + QH, cz); br.position.set(cx, FC + QH - .004, cz); return { wd, br, tw: 5.95 + .3 * k, tb: 7.75 + .12 * k }; });
  // the grating (27:4-5): a ledge round the altar and a net of bronze under it, reaching half way up; the four rings at its corners (27:4) and the poles (27:6-7)
  const GOFF = QW / 2 + .04, GL = .2;
  const ledgeM = mkM(9360, b => { for (const s of [-1, 1]) { b.box(BRH, [0, 0, s * (GOFF + .01)], [2 * GOFF + .08, .014, .06], [0, 0, 0], .01); b.box(BRH, [s * (GOFF + .01), 0, 0], [.06, .014, 2 * GOFF - .04], [0, 0, 0], .01); } }, false);
  const netM = mkM(9361, b => { const n = 13; for (let i = 0; i <= n; i++) { const u = -GOFF + 2 * GOFF * i / n; for (const s of [-1, 1]) { b.box(BRZ[i % 3], [u, -.06, s * GOFF], [.01, .12, .01], [0, 0, 0], .01); b.box(BRZ[i % 3], [s * GOFF, -.06, u], [.01, .12, .01], [0, 0, 0], .01); } }
    for (const yy of [-.03, -.07, -.11]) for (const s of [-1, 1]) { b.box(BRH, [0, yy, s * GOFF], [2 * GOFF, .008, .008], [0, 0, 0], .008); b.box(BRH, [s * GOFF, yy, 0], [.008, .008, 2 * GOFF], [0, 0, 0], .008); } }, false);
  ledgeM.position.set(AX, FC + GL, AZ); netM.position.set(AX, FC + GL, AZ);
  const RGY = GL - .05, RGX = QW / 2 + .075, RGZ = QW / 2 + .03;
  const RINGS27 = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sz], k) => { const m = mkM(9370 + k, b => { for (const s of [-1, 1]) { b.box(BRH, [0, s * .031, 0], [.076, .014, .02], [0, 0, 0], .008); b.box(BRH, [s * .031, 0, 0], [.014, .076, .02], [0, 0, 0], .008); } }, false); m.position.set(AX + sx * RGX, FC + RGY, AZ + sz * RGZ); return { m, t0: 18.3 + .13 * k }; });
  const POLES = [-1, 1].map((sx, k) => { const m = mkM(9380 + k, b => { b.box(BRZ[k], [0, 0, 0], [.03, .03, 1.34], [0, 0, 0], .01); for (const s of [-1, 1]) b.box('#8c5e32', [0, 0, s * .68], [.034, .034, .03], [0, 0, 0], .01); b.box(BRH, [0, .016, 0], [.012, .004, 1.3], [0, 0, 0], .006); }, true); m.position.set(AX + sx * RGX, FC + RGY, AZ); return { m, t0: 19.0 + .12 * k }; });
  // the utensils (27:3): ash pots, shovels, basins, forks and fire pans, all of bronze, laid on a mat of reeds south of the altar
  const UZ = AZ + .56;
  const matM = mkM(9400, b => { b.box('#e0d0a4', [0, .005, 0], [1.02, .01, .5], [0, 0, 0], .014); for (let i = 0; i < 12; i++) b.box(i % 2 ? '#d4c294' : '#e8d8ae', [-.47 + i * .085, .011, 0], [.04, .003, .48], [0, 0, 0], .01); }, false); matM.position.set(AX, FC, UZ + .02);
  const utB = (k, f, t0, x, z, ry) => { const m = mkM(9410 + k, f, true); m.position.set(AX + x, FC + .01, UZ + z); m.rotation.y = ry; return { m, t0, x, z }; };
  const UT = [
    utB(0, b => { b.add(G.cylT, BRZ[0], [0, 0, 0], [.044, .07, .044], [0, 0, 0], .01); b.add(G.cyl6, BRH, [0, .07, 0], [.03, .014, .03], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .082, 0], [.022, .004, .022], [0, 0, 0], .01); }, 9.85, -.4, -.08, 0),
    utB(1, b => { b.add(G.cylT, BRZ[1], [0, 0, 0], [.044, .07, .044], [0, 0, 0], .01); b.add(G.cyl6, BRH, [0, .07, 0], [.03, .014, .03], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .082, 0], [.022, .004, .022], [0, 0, 0], .01); }, 10.45, -.26, -.08, 0),
    utB(2, b => { b.box(BRZ[2], [0, .004, .03], [.012, .008, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.08], [.07, .01, .08], [0, 0, 0], .01); }, 11.6, -.12, .06, .35),
    utB(3, b => { b.box(BRZ[0], [0, .004, .03], [.012, .008, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.08], [.07, .01, .08], [0, 0, 0], .01); }, 11.8, -.02, .06, -.2),
    utB(4, b => { b.add(G.cylT, BRZ[1], [0, 0, 0], [.062, .034, .062], [0, 0, 0], .01); b.add(G.cyl6, '#7a4a28', [0, .034, 0], [.048, .004, .048], [0, 0, 0], .01); }, 12.25, .12, -.08, 0),
    utB(5, b => { b.add(G.cylT, BRZ[2], [0, 0, 0], [.062, .034, .062], [0, 0, 0], .01); b.add(G.cyl6, '#7a4a28', [0, .034, 0], [.048, .004, .048], [0, 0, 0], .01); }, 12.5, .27, -.08, 0),
    utB(6, b => { b.box(BRZ[0], [0, .006, .05], [.012, .012, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.06], [.07, .012, .014], [0, 0, 0], .01); for (const s of [-1, 1, 0]) b.box(BRH, [s * .03, .006, -.1], [.008, .01, .07], [0, 0, 0], .01); }, 13.0, .4, .08, .25),
    utB(7, b => { b.box(BRZ[1], [0, .006, .05], [.012, .012, .2], [0, 0, 0], .01); b.box(BRH, [0, .006, -.06], [.07, .012, .014], [0, 0, 0], .01); for (const s of [-1, 1, 0]) b.box(BRH, [s * .03, .006, -.1], [.008, .01, .07], [0, 0, 0], .01); }, 13.2, .3, .1, -.3),
    utB(8, b => { b.add(G.cylT, BRZ[2], [0, 0, 0], [.05, .02, .05], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .02, 0], [.04, .003, .04], [0, 0, 0], .01); b.box(BRZ[1], [0, .012, .1], [.014, .014, .12], [0, 0, 0], .01); }, 13.7, -.34, .12, 0),
    utB(9, b => { b.add(G.cylT, BRZ[0], [0, 0, 0], [.05, .02, .05], [0, 0, 0], .01); b.add(G.cyl6, '#3a2a20', [0, .02, 0], [.04, .003, .04], [0, 0, 0], .01); b.box(BRZ[1], [0, .012, .1], [.014, .014, .12], [0, 0, 0], .01); }, 13.95, -.2, .12, .2)];
  const glintU = spriteGlow(0, 0, 0, .34, 0xffc070, 0); glintU.visible = false; g.add(glintU);
  const glintA = spriteGlow(0, 0, 0, .5, 0xffc070, 0); glintA.visible = false; g.add(glintA);
  // ---------------- the oil (27:20): olives crushed in a stone mortar, the clear oil in a jar of glass; the jars the Israelites bring
  const OX = 11.35, OZ = 5.82;
  const mortar = mkM(9450, b => { b.add(G.cylT, '#a29a8c', [0, 0, 0], [.1, .1, .1], [0, 0, 0], .012); b.add(G.cyl6, '#3a342c', [0, .1, 0], [.074, .004, .074], [0, 0, 0], .01); const r = rng(9451); for (let i = 0; i < 9; i++) b.add(G.ico0, ['#4a3a5a', '#5a6a3a', '#3a2a40'][i % 3], [(r() - .5) * .1, .108, (r() - .5) * .1], [.014, .012, .014], [0, 0, 0], .01); }, true); mortar.position.set(OX, FC, OZ);
  const pestle = mkM(9452, b => { b.add(G.cyl6, '#9a9284', [0, 0, 0], [.02, .17, .02], [0, 0, 0], .01); b.add(G.ico0, '#a8a090', [0, .175, 0], [.03, .026, .03], [0, 0, 0], .01); }, true);
  const bowlOl = mkM(9453, b => { b.add(G.cylT, '#b88a54', [0, 0, 0], [.07, .05, .07], [0, 0, 0], .01); const r = rng(9454); for (let i = 0; i < 12; i++) b.add(G.ico0, ['#4a3a5a', '#5a6a3a', '#3a2a40', '#6a7a40'][i % 4], [(r() - .5) * .08, .052 + .01 * r(), (r() - .5) * .08], [.014, .012, .014], [0, 0, 0], .01); }, true); bowlOl.position.set(OX - .22, FC, OZ + .05);
  const glassM = new THREE.Mesh(new THREE.CylinderGeometry(.052, .046, .17, 8, 1, true), new THREE.MeshLambertMaterial({ color: 0xf0ead0, transparent: true, opacity: .32, depthWrite: false, side: THREE.DoubleSide })); glassM.visible = false; g.add(glassM);
  const glassB = mkM(9455, b => { b.add(G.cyl6, '#e8e0c4', [0, 0, 0], [.05, .006, .05], [0, 0, 0], .01); b.add(G.cyl6, '#e8e0c4', [0, .17, 0], [.054, .01, .054], [0, 0, 0], .01); }, false);
  const oilBasic = new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false });
  const oilCol = new THREE.Mesh(new THREE.CylinderGeometry(.044, .042, .15, 8), oilBasic); oilCol.visible = false; g.add(oilCol);
  const oilStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), oilBasic); oilStr.visible = false; g.add(oilStr);
  const oilGl = spriteGlow(0, 0, 0, .3, 0xffd070, 0); oilGl.visible = false; g.add(oilGl);
  const JARS27 = [0, 1, 2].map(k => mkM(9460 + k, b => { b.add(G.cylT, ['#b87a4a', '#a8683c', '#c08650'][k], [0, 0, 0], [.07, .17, .07], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [0, .17, 0], [.036, .04, .036], [0, 0, 0], .01); b.add(G.cyl6, '#e8c864', [0, .207, 0], [.028, .003, .028], [0, 0, 0], .01); }, true));
  // ---------------- the lamp (27:20-21): the seven lamps of the lampstand burn through the night; the little priests of the cutaway
  const LIT27 = [49.25, 49.45, 49.65, 49.05, 49.85, 50.05, 50.25];
  const gateLt = new THREE.PointLight(0xffb060, 0, 5, 1.4); g.add(gateLt); gateLt.position.set(XE + .4, SANY + .5, TC[1]);
  const exo27 = t => {
    const sid = SID;
    exo26(62.5);                                  // the tent stands finished
    cfloor.visible = true;
    // ---- the posts, the hangings, the gate (27:9-19)
    POSTS.forEach(o => { const u = smooth(o.t0, o.t0 + .5, t), ub = smooth(o.tb, o.tb + .35, t), ut = smooth(o.tt, o.tt + .3, t);
      o.shaft.visible = u > .01; o.shaft.scale.set(1, nsm(u), 1); o.base.visible = ub > .01; o.base.scale.set(.6 + .4 * ub, nsm(ub), .6 + .4 * ub); o.top.visible = ut > .01 && u > .99; o.top.scale.setScalar(nsm(ut)); o.top.position.y = FC + CHT * (1 - nsm(ut)); });
    HANGS.forEach(o => { const u = smooth(o.t0, o.t0 + .55, t), ps = POSTS[o.k]; o.m.visible = u > .01 && ps.shaft.visible; o.m.scale.set(1, nsm(u), 1); });
    { const u = smooth(37.7, 38.9, t); gateM.visible = u > .01; const gz = 1 - .7 * smooth(43.6, 44.5, t); gateM.position.set(CX1, FC + CHT - .03, CCZ + (1 - gz) * (GATEZ[3] - GATEZ[0] - .04) / 2); gateM.scale.set(1, nsm(u), gz); }   // the curtain is drawn aside to the south post when the oil is brought in
    PEGS.forEach(o => { const u = smooth(o.t0, o.t0 + .35, t); o.m.visible = u > .01; o.m.position.y = FC + .26 * (1 - u) * (1 - u); o.m.scale.setScalar(nsm(.4 + .6 * u)); });
    // ---- the altar (27:1-8)
    ALTW.forEach(o => { const u = smooth(o.t0, o.t0 + .9, t); o.m.visible = u > .01; o.m.scale.set(1, nsm(u), 1); });
    altIn.visible = t > 2.9;
    ALTB.forEach(o => { const u = smooth(o.t0, o.t0 + .7, t); o.m.visible = u > .01; o.m.scale.set(1, nsm(u), 1); });
    { const u = smooth(8.0, 8.45, t); rimM.visible = u > .01; rimM.scale.set(nsm(.9 + .1 * u), nsm(u), nsm(.9 + .1 * u)); }
    HORN.forEach(o => { const u = smooth(o.tw, o.tw + .7, t), ub = smooth(o.tb, o.tb + .5, t); o.wd.visible = u > .01 && ub < .99; o.wd.scale.set(1, nsm(u), 1); o.br.visible = ub > .01; o.br.scale.set(nsm(ub), nsm(ub), nsm(ub)); });
    { const u = smooth(8.1, 8.35, t) * (1 - smooth(8.4, 8.9, t)); glintA.visible = u > .01; glintA.material.opacity = .8 * u; glintA.position.set(AX + .2, FC + QH + .1, AZ + .2); }
    // ---- the grating, the rings, the poles (27:4-7)
    { const u = smooth(17.05, 17.45, t), un = smooth(17.4, 18.1, t); ledgeM.visible = u > .01; ledgeM.scale.set(nsm(1.2 - .2 * u), nsm(u), nsm(1.2 - .2 * u)); netM.visible = un > .01; netM.scale.set(1, nsm(un), 1); }
    RINGS27.forEach(o => { const u = smooth(o.t0, o.t0 + .3, t); o.m.visible = u > .01; o.m.scale.setScalar(nsm(u)); });
    POLES.forEach(o => { const u = smooth(o.t0, o.t0 + .9, t); o.m.visible = u > .01; o.m.position.z = AZ + 1.25 * (1 - u) * (1 - u); });
    // ---- the utensils (27:3)
    { const u = smooth(9.6, 10.0, t); matM.visible = u > .01; matM.scale.set(nsm(u), 1, nsm(u)); }
    UT.forEach(o => { const u = Math.min(1, Math.max(0, (t - o.t0) / .42)); o.m.visible = u > 0; o.m.position.y = FC + .01 + .3 * (1 - u) * (1 - u) + (u >= 1 ? 0 : 0); o.m.scale.setScalar(nsm(.5 + .5 * smooth(0, .3, u))); });
    { const u = ON(t, 14.45, 14.9, 15.3, 15.9), f = smooth(14.45, 15.7, t); glintU.visible = u > .01; glintU.material.opacity = .75 * u; glintU.position.set(AX - .45 + .9 * f, FC + .12, UZ); }
    // ---- the oil (27:20)
    { const sh = sid === 'olives'; const on = t >= 46.2 && t < 49.0; mortar.visible = on; pestle.visible = on; bowlOl.visible = on;
      const pp = Math.sin((t - 46.8) * 7.5), ph = .09 + .06 * Math.max(0, pp) * smooth(46.6, 47.0, t); pestle.position.set(OX + .006 * Math.sin(t * 7.5), FC + (.095 + ph * .9) , OZ); pestle.rotation.z = .05 * Math.sin(t * 7.5); pestle.rotation.x = .04 * Math.cos(t * 7.5);
      const kj = smooth(47.0, 47.4, t), fill = smooth(47.2, 48.6, t);
      glassM.visible = on; glassB.visible = on; oilCol.visible = on && fill > .02; oilGl.visible = on && fill > .02; oilStr.visible = false;
      glassM.position.set(OX + .22, FC + .085, OZ - .03); glassB.position.set(OX + .22, FC, OZ - .03);
      oilCol.scale.set(1, nsm(fill), 1); oilCol.position.set(OX + .22, FC + .004 + .075 * fill, OZ - .03);
      oilStr.scale.set(.007, .2, .007); oilStr.position.set(OX + .22, FC + .17 + .1 - .0, OZ - .03); oilStr.scale.set(.007, .2 + .0, .007);
      oilGl.material.opacity = (.35 + .5 * fill) * (.9 + .1 * Math.sin(t * 9)); oilGl.position.set(OX + .22, FC + .06 + .12 * fill, OZ - .03); }
    // ---- the lamps (27:20-21): the flames, lit one after the other
    { let lit = 0; FLM.forEach((o, i) => { const k = smooth(LIT27[i], LIT27[i] + .25, t), fl = .86 + .08 * Math.sin(t * 11 + i * 2.1) + .06 * Math.sin(t * 19 + i); lit += k;
      o.m.visible = k > .01; o.m.position.set(LS[0] + o.x, SANY + o.y + .012, LS[1]); o.m.scale.set(k, k * fl, k); o.gl.visible = k > .01; o.gl.position.set(LS[0] + o.x, SANY + o.y + .045, LS[1]); o.gl.material.opacity = .85 * k * fl; });
      lampL.intensity = (.2 + .4 * lit) * (.92 + .08 * Math.sin(t * 13.3)); }
    { const k = smooth(55.0, 58.5, t); gateLt.intensity = 1.1 * k * (.94 + .06 * Math.sin(t * 12.1)); }
  };
  // ================================ Exodus 28 (28:1-43): the garments of the priests
  // Scripture: Aaron and his sons Nadab, Abihu, Eleazar and Ithamar are brought near to serve as priests (28:1); holy garments for glory and for beauty, made by skilled workers (28:2-5): gold, violet, purple, scarlet yarn and fine twisted linen;
  // the ephod with two onyx stones on its shoulder pieces, six names of the sons of Israel on each (28:6-14); the breastplate of judgment with twelve stones in four rows, one for each tribe, each engraved with its name (28:15-21), worn over the heart (28:29-30);
  // the robe of the ephod with golden bells and pomegranates of violet, purple and scarlet yarn on its hem, whose sound is heard when he enters and leaves (28:31-35); the turban with a plate of pure gold engraved "Sacred to the LORD" (28:36-38);
  // tunics, sashes and caps for his sons, for glory and beauty, and the anointing and ordaining of them (28:39-43).
  // Cinematic interpretation (Scripture gives the pieces, not the pictures): the workshop and the workers, the loom, the table, the spools of yarn, the way the pieces are laid out, how Aaron enters the holy place and walks, the little engraved marks (no letters are shown),
  // the colors of the twelve stones (the identification of the stones is uncertain), the oil poured at the anointing, the court at night. The tent and the court of Exodus 26 and 27 stand finished.
  const COLS8 = ['#40399a', '#e8dcc0', '#7a3a90', '#e8dcc0', '#b3302a', '#e8dcc0'];   // violet, linen, purple, linen, scarlet, linen (the colors of the screens of Exodus 26-27)
  const GOLD8 = '#e4b63e', GOLDH8 = '#f4d060';
  const TH8 = .2, TY8 = WKY + TH8;                                                  // the table: height; its top
  // ---------------- the workshop: a floor of beaten earth south of the court, the long table, the cloth wall behind it, the loom
  let WMIN = 9; for (let i = 0; i <= 12; i++) for (let j = 0; j <= 8; j++) WMIN = Math.min(WMIN, hC(WKP[0] - 1.3 + 2.6 * i / 12, WKP[1] - .95 + 1.9 * j / 8));
  const wkMat = mkM(9801, b => { const dp = Math.max(.3, WKY - WMIN + .16); b.box('#d0b782', [0, -dp / 2, 0], [2.6, dp, 1.9], [0, 0, 0], .012);
    const r = rng(9802); for (let k = 0; k < 46; k++) b.box(['#c6ac76', '#d8c28e', '#bfa670', '#dac898'][k % 4], [(r() - .5) * 2.4, .003, (r() - .5) * 1.7], [.1 + .22 * r(), .006, .08 + .16 * r()], [0, r() * 3, 0], .02); }, false);
  const wkTable = mkM(9803, b => { b.box('#8c6a42', [0, TH8 - .01, 0], [1.7, .02, .5], [0, 0, 0], .02); for (let q = -2; q <= 2; q++) b.box('#7a5a36', [0, TH8 + .0005, q * .1], [1.69, .002, .006], [0, 0, 0], .01);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .78, TH8 / 2 - .01, sz * .2], [.03, TH8 - .02, .03], [0, 0, 0], .02);
    for (const sz of [-1, 1]) b.box('#6a4a2a', [0, .05, sz * .2], [1.56, .02, .02], [0, 0, 0], .02); }, true);
  const wkBack = mkM(9804, b => { for (const s of [-1, 1]) b.box('#7a5a38', [s * 1.12, .3, 0], [.035, .6, .035], [0, 0, 0], .02); b.box('#7a5a38', [0, .6, 0], [2.3, .03, .03], [0, 0, 0], .02);
    for (let k = 0; k < 9; k++) b.box(k % 2 ? '#d4c6a0' : '#dccfac', [-1.0 + k * .25, .42, 0], [.25, .36, .008], [0, 0, 0], .012); }, true);
  const LMX = 1.02;                                                                  // the loom, east of the table: its centre
  const wkLoom = mkM(9805, b => { for (const s of [-1, 1]) b.box('#7a5a38', [LMX + s * .2, .24, 0], [.03, .48, .03], [0, 0, 0], .02); for (const yy of [.08, .44]) b.box('#6a4a2a', [LMX, yy, 0], [.46, .03, .03], [0, 0, 0], .02);
    for (let k = 0; k < 13; k++) b.box('#efe6d0', [LMX - .18 + k * .03, .26, 0], [.004, .34, .004], [0, 0, 0], .01); b.box('#8a6a3a', [LMX, .3, .03], [.4, .012, .012], [0, 0, 0], .02); }, true);
  const wkWeave = mkM(9806, b => { const C = ['#40399a', '#e8dcc0', '#7a3a90', '#e8dcc0', '#b3302a', '#e8bc44']; for (let k = 0; k < 14; k++) b.box(C[k % 6], [LMX, .006 + .012 * k, 0], [.37, .012, .014], [0, 0, 0], .03); }, true);
  [wkMat, wkBack].forEach(m => m.position.set(WKP[0], WKY, WKP[1])); wkBack.position.z = WKP[1] - .66; wkMat.position.y = WKY - .004; wkTable.position.set(WKP[0], WKY, WKP[1]); wkLoom.position.set(WKP[0], WKY, WKP[1] - .12); wkWeave.position.set(WKP[0], WKY + .09, WKP[1] - .12);
  // the cloth on the table, the needle and the cutting knife
  const wkBits = mkM(9807, b => { b.box('#efe6d0', [-.28, .012, .16], [.2, .024, .14], [0, .2, 0], .03); b.box('#e4dcc4', [-.28, .026, .16], [.2, .006, .14], [0, .2, 0], .03); b.box('#40399a', [-.28, .03, .16], [.2, .003, .014], [0, .2, 0], .02);
    b.box('#9a9a98', [.3, .005, .19], [.1, .004, .008], [0, .5, 0], .02); b.box('#7a5a38', [.34, .005, .2], [.04, .008, .012], [0, .5, 0], .02); b.box('#d8d0b0', [.12, .004, -.16], [.12, .004, .004], [0, .1, 0], .02); }, true);
  wkBits.position.set(WKP[0], TY8 - .004, WKP[1]);
  // five spools of yarn, in the order of the narration: gold, violet, purple, scarlet, fine linen (28:5)
  const SPL8 = [['#e8bc44', 12.09], ['#40399a', 13.03], ['#7a3a90', 13.89], ['#b3302a', 14.49], ['#efe6d0', 15.22]].map(([col, tw], i) => {
    const m = mkM(9810 + i, b => { b.add(G.cyl6, '#8a6a3a', [0, 0, 0], [.05, .008, .05], [0, 0, 0], .01); b.add(G.cyl6, col, [0, .008, 0], [.038, .05, .038], [0, 0, 0], .04); b.add(G.cyl6, '#8a6a3a', [0, .058, 0], [.05, .008, .05], [0, 0, 0], .01);
      b.add(G.cyl6, col, [0, .066, 0], [.04, .012, .04], [0, 0, 0], .04); b.box(col, [.06, .008, .018], [.06, .008, .008], [0, .3, 0], .03); b.box(col, [.1, .005, .04], [.04, .006, .006], [0, .9, 0], .03); }, true);
    m.position.set(WKP[0] - .8 + .1 * i, TY8, WKP[1] + (i % 2 ? .06 : -.06));
    const gl = spriteGlow(m.position.x, TY8 + .05, m.position.z, .26, i === 4 ? '#fff0d0' : col, 0); gl.visible = false; g.add(gl);
    return { m, tw, gl }; });
  // ---------------- the ephod (28:6-12): body of gold, violet, purple, scarlet yarn and fine linen, two shoulder pieces, on each an onyx stone in a setting of gold (28:9-11)
  const E0 = [WKP[0] - .02, WKP[1] + .02];
  const ephM = mkM(9830, b => { b.box('#efe6d0', [0, -.002, .08], [.46, .006, .52], [0, 0, 0], .02);
    for (let k = 0; k < 12; k++) b.box(COLS8[k % 6], [-.165 + k * .03, .004, .12], [.03, .008, .3], [0, 0, 0], .03);
    b.box(GOLD8, [0, .0085, -.03], [.36, .006, .016], [0, 0, 0], .01); b.box(GOLD8, [0, .0085, .27], [.36, .006, .016], [0, 0, 0], .01);
    for (const s of [-1, 1]) { b.box(GOLD8, [s * .18, .0085, .12], [.012, .006, .3], [0, 0, 0], .01); b.box('#40399a', [s * .1, .004, -.15], [.07, .008, .22], [0, 0, 0], .03); b.box(GOLD8, [s * .1, .0085, -.15], [.012, .006, .22], [0, 0, 0], .01); }
    b.box('#c9a040', [0, .01, .2], [.38, .008, .05], [0, 0, 0], .03); for (let k = 0; k < 7; k++) b.box(GOLDH8, [-.15 + k * .05, .0145, .2], [.02, .004, .03], [0, 0, 0], .02); }, true);
  ephM.position.set(E0[0], TY8, E0[1]);
  const onyxB = (b, s) => { b.box(GOLD8, [0, .006 * s, 0], [.088 * s, .012 * s, .088 * s], [0, 0, 0], .015); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; b.add(G.ico0, GOLDH8, [Math.cos(a) * .046 * s, .013 * s, Math.sin(a) * .046 * s], [.008 * s, .008 * s, .008 * s], [0, 0, 0], .02); }
    b.add(G.ico0, '#2c2428', [0, .02 * s, 0], [.032 * s, .016 * s, .038 * s], [0, 0, 0], .05); b.box('#d8d0c0', [0, .0345 * s, 0], [.026 * s, .002 * s, .008 * s], [0, 0, 0], .02); };
  const ONX = [-1, 1].map((s, i) => { const m = mkM(9832 + i, b => onyxB(b, 1), true); m.position.set(E0[0] + s * .1, TY8 + .006, E0[1] - .24);
    const mk = [0, 1, 2, 3, 4, 5].map(k => { const q = mkM(9834 + i * 6 + k, b => b.box('#ffe08a', [0, 0, 0], [.014, .0025, .007], [0, .12 * (k % 3), 0], .01), false); q.position.set(m.position.x + (k % 2 ? .011 : -.011), m.position.y + .0335, m.position.z - .022 + .022 * (k >> 1)); return q; });
    return { m, mk, t0: 18.5 + .45 * i, tm: [20.25, 21.85][i], dm: [.27, .22][i] }; });
  // ---------------- the breastpiece (28:15-21): twelve stones in four rows of three, one for each tribe, each engraved with its name; gold settings (28:20); gold rings at the corners (28:23-26)
  const BPC = [['#c4402c', '#e8b43c', '#3a9a5a'], ['#3ab0a8', '#2c4aa8', '#e8e8ec'], ['#d8742c', '#8a8a9a', '#7a3a9a'], ['#6ac0b0', '#2a2428', '#7a8a3a']];   // (the identification of the stones is uncertain: the colors are a cinematic choice)
  const bpPlate = (b, s) => { b.box('#40399a', [0, .004 * s, 0], [.27 * s, .008 * s, .27 * s], [0, 0, 0], .02);
    for (const sg of [-1, 1]) { b.box(GOLD8, [0, .0095 * s, sg * .13 * s], [.27 * s, .005 * s, .012 * s], [0, 0, 0], .01); b.box(GOLD8, [sg * .13 * s, .0095 * s, 0], [.012 * s, .005 * s, .27 * s], [0, 0, 0], .01); b.box(GOLDH8, [sg * .12 * s, .012 * s, -.14 * s], [.022 * s, .008 * s, .022 * s], [0, 0, 0], .01); }
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) b.box(GOLD8, [(c - 1) * .075 * s, .0105 * s, (r - 1.5) * .062 * s], [.062 * s, .007 * s, .052 * s], [0, 0, 0], .015); };
  const bpGems = (b, s, r) => { for (let c = 0; c < 3; c++) b.add(G.ico0, BPC[r][c], [(c - 1) * .075 * s, .0185 * s, (r - 1.5) * .062 * s], [.022 * s, .0105 * s, .019 * s], [0, .3 * c, 0], .05); };
  const bpMark = (b, s) => b.box('#fff0b0', [0, 0, 0], [.016 * s, .0016 * s, .0045 * s], [0, .35, 0], .01);
  const BP0 = [WKP[0] + .55, WKP[1] + .04];
  const bpTP = mkM(9840, b => bpPlate(b, 1), true); bpTP.position.set(BP0[0], TY8, BP0[1]);
  const bpTR = [0, 1, 2, 3].map(r => { const m = mkM(9841 + r, b => bpGems(b, 1, r), true); m.position.set(BP0[0], TY8, BP0[1]); return m; });
  const bpTM = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, m = mkM(9850 + k, b => bpMark(b, 1), false); m.position.set(BP0[0] + (c - 1) * .075, TY8 + .0295, BP0[1] + (r - 1.5) * .062); return m; });
  const bpGlT = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, s = spriteGlow(BP0[0] + (c - 1) * .075, TY8 + .03, BP0[1] + (r - 1.5) * .062, .09, BPC[r][c], 0); s.visible = false; g.add(s); return s; });
  const bpTime = { plate: 23.6, rows: [25.2, 25.6, 26.0, 26.4], glow: 27.05, mark: 28.35 };   // the plate, the four rows ("twelve gems in four rows"), the stones lit one by one ("one for each tribe"), the names engraved ("each engraved with its name")
  // ---------------- what Aaron wears (28:4-5, 28:6-14, 28:15-30, 28:31-38): built on his figure f; the sons get tunic, sash and cap (28:40)
  const BPWS = .577;
  const mkBPW = parent => { const grp = new THREE.Group(); grp.position.set(0, .70, .134); grp.rotation.x = Math.PI / 2; parent.add(grp);
    const plate = mkG(9870, b => bpPlate(b, BPWS), false); grp.add(plate);
    const rows = [0, 1, 2, 3].map(r => { const m = mkG(9871 + r, b => bpGems(b, BPWS, r), false); grp.add(m); return m; });
    const marks = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, m = mkG(9880 + k, b => bpMark(b, BPWS), false); m.position.set((c - 1) * .075 * BPWS, .0295 * BPWS, (r - 1.5) * .062 * BPWS); m.visible = false; grp.add(m); return m; });
    const glows = [...Array(12).keys()].map(k => { const r = k / 3 | 0, c = k % 3, s = spriteGlow((c - 1) * .075 * BPWS, .05 * BPWS, (r - 1.5) * .062 * BPWS, .075, BPC[r][c], 0); grp.add(s); return s; });
    const halo = spriteGlow(0, .09 * BPWS, 0, .5, '#ffd27a', 0); grp.add(halo);
    return { grp, plate, rows, marks, glows, halo }; };
  const dressAaron = f => { const grp = new THREE.Group(); f.group.add(grp); const R = '#34408a';
    const robe = mkG(9860, b => { b.add(G.cylT, R, [0, -.004, 0], [.222, .69, .222], [0, 0, 0], .05); b.add(G.cylT, R, [0, .496, 0], [.18, .43, .15], [0, 0, 0], .05); b.box(R, [0, .86, 0], [.4, .105, .2], [0, 0, 0], .04); b.add(G.cyl6, '#d0a844', [0, .475, 0], [.186, .075, .186], [0, 0, 0], .03); b.add(G.cyl6, '#40399a', [0, .5, 0], [.19, .02, .19], [0, 0, 0], .03); }, true);
    const eph = mkG(9861, b => { for (const [z0, a] of [[.139, -.14], [-.139, .14]]) { const zA = y => z0 + (y - .66) * Math.tan(a);
        for (let k = 0; k < 8; k++) b.box(COLS8[k % 6], [-.096 + k * .0275, .66, z0], [.0275, .3, .02], [a, 0, 0], .03);
        b.box(GOLD8, [0, .815, zA(.815)], [.22, .02, .026], [a, 0, 0], .01); b.box(GOLD8, [0, .515, zA(.515)], [.22, .02, .026], [a, 0, 0], .01); }
      for (const s of [-1, 1]) { b.box('#40399a', [s * .13, .925, 0], [.075, .02, .16], [0, 0, 0], .03); b.box(GOLD8, [s * .13, .938, 0], [.012, .005, .16], [0, 0, 0], .01); } }, true);
    const sleeves = [-1, 1].map(s => { const m = mkG(9863 + (s > 0), b => b.box(R, [0, -.19, 0], [.082, .34, .082], [0, 0, 0], .04), true); f.arms[s > 0 ? 1 : 0].add(m); return m; });
    const onyx = [-1, 1].map((s, i) => { const m = mkG(9865 + i, b => onyxB(b, 1.3), true); m.position.set(s * .15, .936, 0); return m; });
    const hem = mkG(9862, b => { b.add(G.cyl6, '#e4b63e', [0, -.002, 0], [.232, .03, .232], [0, 0, 0], .03);
      for (let k = 0; k < 14; k++) { const a = k * Math.PI * 2 / 14, x = Math.sin(a) * .236, z = Math.cos(a) * .236;
        if (k % 2 === 0) { b.add(G.ico0, '#f0c450', [x, .016, z], [.022, .022, .022], [0, 0, 0], .03); b.box('#8a5a1a', [x, .0, z], [.012, .005, .012], [0, 0, 0], .01); }
        else { b.add(G.ico0, ['#40399a', '#7a3a90', '#b3302a'][(k >> 1) % 3], [x, .02, z], [.026, .03, .026], [0, 0, 0], .05); b.box('#e8c84a', [x, .05, z], [.013, .006, .013], [0, 0, 0], .01); } } }, true);
    const bellGl = [0, 2, 4, 6, 8, 10, 12].map(k => { const a = k * Math.PI * 2 / 14, s = spriteGlow(Math.sin(a) * .25, .105, Math.cos(a) * .25, .1, '#ffd060', 0); grp.add(s); return s; });
    hem.position.y = .075;   // the figure's feet sit a little below the floor: lift the golden hem and its bells above it
    const tur = mkG(9868, b => { b.add(G.ico1, '#f2ead8', [0, 1.1, -.004], [.125, .072, .125], [0, 0, 0], .04); b.add(G.cyl6, '#e0d4b4', [0, 1.062, -.004], [.118, .022, .118], [0, 0, 0], .03); b.add(G.ico0, '#f6efdc', [0, 1.17, -.01], [.085, .045, .085], [0, .4, 0], .04);
      b.add(G.cyl6, '#40399a', [0, 1.085, -.004], [.123, .008, .123], [0, 0, 0], .02); }, true);
    const plate = mkG(9869, b => { b.box('#f4c850', [0, 1.1, .13], [.115, .034, .012], [0, 0, 0], .01); for (const yy of [1.113, 1.1, 1.087]) b.box('#6a4a12', [0, yy, .1365], [.088, .003, .002], [0, 0, 0], .01); }, true);
    const plGl = spriteGlow(0, 1.1, .15, .3, '#ffd870', 0);
    const bp = mkBPW(grp);
    [robe, eph, ...onyx, hem, tur, plate, plGl].forEach(m => grp.add(m));
    return { grp, robe, eph, sleeves, onyx, hem, bellGl, tur, plate, plGl, bp }; };
  const dressSon = (f, sash, k) => { const grp = new THREE.Group(); f.group.add(grp); const T = '#f4ecd8';
    const tunic = mkG(9890 + k * 4, b => { b.add(G.cylT, T, [0, -.004, 0], [.222, .69, .222], [0, 0, 0], .05); b.add(G.cylT, T, [0, .496, 0], [.18, .43, .15], [0, 0, 0], .05); b.box(T, [0, .86, 0], [.4, .105, .2], [0, 0, 0], .04); }, true);
    const sl = [-1, 1].map(s => { const m = mkG(9891 + k * 4 + (s > 0), b => b.box(T, [0, -.19, 0], [.082, .34, .082], [0, 0, 0], .04), true); f.arms[s > 0 ? 1 : 0].add(m); return m; });
    const sh = mkG(9893 + k * 4, b => { b.add(G.cyl6, sash, [0, .475, 0], [.186, .075, .186], [0, 0, 0], .03); b.add(G.cyl6, GOLD8, [0, .5, 0], [.19, .014, .19], [0, 0, 0], .02); b.box(sash, [.09, .34, .19], [.05, .3, .02], [0, 0, 0], .03); }, true);
    const cap = mkG(9894 + k * 4, b => { b.add(G.cone5, '#f2ead8', [0, 1.07, -.005], [.112, .1, .112], [0, .3, 0], .04); b.add(G.cyl6, '#e0d4b4', [0, 1.062, -.005], [.112, .02, .112], [0, 0, 0], .03); }, true);
    [tunic, sh, cap].forEach(m => grp.add(m)); return { grp, tunic, sl, sh, cap }; };
  // ---------------- the anointing (28:41): a small jar of oil in Moses' hand, a thin stream of gold, a glow on Aaron's head
  const anJar = mkM(9930, b => { b.add(G.cylT, '#c08650', [0, 0, 0], [.04, .095, .04], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [0, .095, 0], [.022, .035, .022], [0, 0, 0], .01); b.add(G.cyl6, '#f2c444', [0, .13, 0], [.017, .003, .017], [0, 0, 0], .01); }, true);
  anJar.geometry.translate(0, -.23, 0); anJar.scale.setScalar(.65);   // a small jar whose body sits in Moses' hand (held() puts the mesh origin .12 beyond the hand)
  const anoStr = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xf2c444, toneMapped: false })); anoStr.visible = false; g.add(anoStr);
  const anoGl = spriteGlow(0, 0, 0, .16, '#ffd070', 0); anoGl.visible = false; g.add(anoGl);
  // ---------------- the state of the world at time t (the tent and the court of Exodus 26-27 stand finished)
  const exo28 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo27(99);
    // the lamp burns all the time; the light in the court rises at evening
    lampL.intensity *= inter ? 1 : (t > 56 ? .8 : .45);
    gateLt.intensity = 1.1 * smooth(56.0, 58.8, t) * (.94 + .06 * Math.sin(t * 12.1));
    // the screen of the entrance is drawn aside to the south while Aaron enters and leaves (30.2-46.6)
    { const gz = 1 - .74 * smooth(30.0, 30.6, t) * (1 - smooth(46.4, 47.0, t)); scrM.scale.set(1, 1, gz); scrM.position.set(XE, FY + VY0 - .02, TC[1] + (1 - gz) * (2 * THW - .06) / 2); }
    if (t >= 56.7 && t < 59.8) scrM.visible = false;   // the anointing camera stands in the court south of the door: the closed screen would hang in front of it
    // ---- the workshop (8.6-30.4)
    const wk = t >= 8.6 && t < 30.4;
    [wkMat, wkTable, wkBack, wkLoom, wkWeave, wkBits, ephM, bpTP, ...bpTR].forEach(m => { m.visible = wk; });
    SPL8.forEach(o => { o.m.visible = wk; const u = smooth(o.tw - .05, o.tw + .2, t) * (1 - smooth(o.tw + .8, o.tw + 1.2, t)); o.m.scale.setScalar(1 + .14 * u); o.gl.visible = wk && u > .01; o.gl.material.opacity = .85 * u; });
    { const u = smooth(8.9, 15.9, t); wkWeave.scale.set(1, .2 + .8 * u, 1); }
    // the ephod unfolds (16.2) and the onyx stones are set (18.5, 18.95), the names are engraved (20.25-21.6 and 21.85-22.95)
    { const u = smooth(16.2, 16.8, t); ephM.scale.set(Math.max(.001, u), 1, 1); ephM.visible = wk && u > .01; }
    ONX.forEach(o => { const u = smooth(o.t0, o.t0 + .35, t); o.m.visible = wk && u > .01; o.m.scale.setScalar(Math.max(.001, u)); o.mk.forEach((q, k) => { const w = smooth(o.tm + o.dm * k, o.tm + o.dm * k + .2, t); q.visible = wk && w > .01; q.scale.set(Math.max(.001, w), 1, Math.max(.001, w)); }); });
    // the breastpiece (23.6), its four rows (25.2-26.4), the stones lit one by one (27.05-), the engraved names (28.35-)
    { const u = smooth(bpTime.plate, bpTime.plate + .5, t); bpTP.visible = wk && u > .01; bpTP.scale.set(Math.max(.001, u), 1, Math.max(.001, u)); }
    bpTR.forEach((m, r) => { const u = smooth(bpTime.rows[r], bpTime.rows[r] + .3, t); m.visible = wk && u > .01; m.scale.setScalar(Math.max(.001, u)); });
    bpTM.forEach((m, k) => { const u = smooth(bpTime.mark + .11 * k, bpTime.mark + .11 * k + .2, t); m.visible = wk && u > .01; m.scale.set(Math.max(.001, u), 1, Math.max(.001, u)); });
    bpGlT.forEach((s, k) => { const u = ON(t, bpTime.glow + .11 * k, bpTime.glow + .11 * k + .2, 29.2, 30.2); s.visible = wk && u > .01; s.material.opacity = .8 * u * (.85 + .15 * Math.sin(t * 7 + k)); });
  };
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
  // ================================ Exodus 31 (31:1-18): Bezalel and Oholiab, the sabbath, the two tablets
  // Scripture: the LORD told Moses: I have singled out Bezalel son of Uri, son of Hur, of the tribe of Judah (31:1-2); I have filled him with a divine spirit of skill, understanding and knowledge in every kind of craft: to design in gold, silver and bronze, to cut and set stones, to carve wood (31:3-5);
  // I have appointed with him Oholiab son of Ahisamach, of the tribe of Dan, and I have given skill to all the skilled workers (31:6): they shall make the tent of meeting, the ark of the covenant, the table, the lampstand, the altars, the garments for the priests and the rest (31:7-11).
  // Then he spoke of the sabbath: keep it, for it is a sign between me and you throughout your generations (31:12-17); for in six days the LORD made heaven and earth, and on the seventh day he rested (31:17).
  // When he finished speaking with Moses on Mount Sinai, he gave him the two tablets of the covenant, tablets of stone, written with the finger of God (31:18).
  // Cinematic interpretation (Scripture names the craftsmen and the crafts, not the pictures): the workshop table and the pieces of work on it, the light that gathers on the chosen craftsman, the way the other craftsmen are lit one after another, the lamps of the camp, the six sparks and the seventh,
  // the stone tablets and the light that writes on them (no letters are shown, no hand and no body of God is shown). The tent, the court and the altar of Exodus 26-27, the garments of Exodus 28, the altar of incense of Exodus 30 and the workshop of Exodus 28 are the finished pieces of the previous episodes.
  // ---------------- the workshop of the craftsmen: the table of Exodus 28 with the pieces of work laid out along its north edge, from west to east: the gem bench, the gold, the silver, the bronze, the board that will be carved
  const WKX = WKP[0], WKZ = WKP[1], ZT = WKZ - .1, ZB = WKZ - .42;             // the middle of the table, the line of the work along its north edge, the line where the craftsmen stand north of it
  const GEMX = WKX - .68, GLDX = WKX - .33, SLVX = WKX + .02, BRZX = WKX + .37, BRDX = WKX + .66;
  const wkOn = t => (t >= 2.3 && t < 29.4) || (t >= 37.7 && t < 40.3) || t >= 58.7;   // the shots that are in the workshop
  const gdSheet = mkM(10100, b => { for (let k = 0; k < 3; k++) b.box(k % 2 ? '#f0c850' : '#e4b63e', [0, .004 + .0075 * k, 0], [.15 - .012 * k, .007, .1 - .008 * k], [0, .12 * k, 0], .012); b.box('#f8dc70', [0, .0265, 0], [.1, .004, .07], [0, .1, 0], .008);
    b.box('#d8a830', [.1, .006, .02], [.07, .012, .026], [0, .4, 0], .01); b.box('#f4d060', [.1, .0125, .02], [.058, .003, .02], [0, .4, 0], .008); }, true);
  gdSheet.position.set(GLDX, TY8, ZT);
  const slIng = mkM(10101, b => { [[-.045, 0, -.01], [.045, 0, .005], [0, .014, 0]].forEach(([x, y, z], i) => { b.box(i % 2 ? '#c2c8d2' : '#d8dce4', [x, .007 + y, z], [.075, .014, .036], [0, i * .18, 0], .01); b.box('#eef2f8', [x, .0145 + y, z], [.06, .003, .026], [0, i * .18, 0], .008); }); }, true);
  slIng.position.set(SLVX, TY8, ZT);
  const brzSet = mkM(10102, b => { b.add(G.cyl6, '#9a5c2e', [0, 0, 0], [.04, .01, .04], [0, 0, 0], .008); b.add(G.cyl6, '#b8763a', [0, .01, 0], [.056, .016, .056], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .026, 0], [.066, .012, .066], [0, 0, 0], .008); b.add(G.cyl6, '#e0a058', [0, .038, 0], [.058, .003, .058], [0, 0, 0], .006);
    b.box('#b8763a', [.11, .008, .03], [.07, .016, .035], [0, .3, 0], .01); b.box('#d8924a', [.11, .0165, .03], [.056, .003, .026], [0, .3, 0], .008); }, true);
  brzSet.position.set(BRZX, TY8, ZT);
  // the gem bench: a setting of gold with an empty socket, a rough stone, and the cut stone that takes its place
  const gmSet = mkM(10103, b => { b.add(G.cyl6, '#e8bc44', [0, 0, 0], [.032, .006, .032], [0, 0, 0], .006); b.add(G.cyl6, '#f4d060', [0, .006, 0], [.024, .006, .024], [0, 0, 0], .006);
    for (let k = 0; k < 6; k++) { const a = k * 1.047; b.box('#f4d060', [Math.cos(a) * .022, .016, Math.sin(a) * .022], [.006, .014, .006], [0, a, 0], .004); } b.add(G.cyl6, '#2a1e14', [0, .0125, 0], [.017, .001, .017], [0, 0, 0], .004); }, true);
  gmSet.position.set(GEMX + .09, TY8, ZT);
  const gmRough = mkM(10104, b => { b.add(G.ico0, '#6e6a70', [0, .015, 0], [.03, .024, .028], [.4, .7, .2], .008); b.add(G.ico0, '#85808a', [.014, .022, .004], [.015, .012, .013], [.2, .1, .5], .006); }, true);
  gmRough.position.set(GEMX - .06, TY8, ZT + .02);
  const gmCut = mkM(10105, b => { b.add(G.ico0, '#2a62d0', [0, .016, 0], [.028, .028, .028], [0, .6, 0], .004); b.add(G.ico0, '#6a9af4', [0, .031, 0], [.015, .013, .015], [0, .3, 0], .003); }, false);
  const gmGl = spriteGlow(GEMX, TY8 + .05, ZT, .22, '#bcd4ff', 0); gmGl.visible = false; g.add(gmGl);
  const gmGl2 = spriteGlow(GEMX, TY8 + .05, ZT, .1, '#ffffff', 0); gmGl2.visible = false; g.add(gmGl2);
  // the board of acacia wood, and the carving that grows along it
  const cvBoard = mkM(10106, b => { b.box('#a8703c', [.15, .01, 0], [.32, .02, .2], [0, 0, 0], .012); b.box('#966034', [.15, .0205, 0], [.3, .002, .18], [0, 0, 0], .01);
    for (const s of [-1, 1]) b.box('#7a4c28', [.15, .022, s * .095], [.32, .006, .012], [0, 0, 0], .006); b.box('#7a4c28', [-.005, .022, 0], [.012, .006, .2], [0, 0, 0], .006); b.box('#7a4c28', [.305, .022, 0], [.012, .006, .2], [0, 0, 0], .006); }, true);
  cvBoard.position.set(BRDX - .15, TY8, ZT + .02);
  const cvCuts = mkM(10107, b => { for (let k = 0; k < 6; k++) b.box('#4a2c14', [.035 + .048 * k, .0235, 0], [.012, .003, .12 - .018 * Math.abs(k - 2.5)], [0, 0, 0], .002);
    for (const s of [-1, 1]) b.box('#4a2c14', [.155, .0235, s * .06], [.26, .003, .008], [0, 0, 0], .002); for (let k = 0; k < 5; k++) b.box('#5a3418', [.06 + .048 * k, .0238, 0], [.02, .003, .02], [0, .785, 0], .002); }, false);
  cvCuts.position.set(BRDX - .15, TY8, ZT + .02);
  // the tools: a hammer, a chisel and a mallet (the three lie on the table when they are not in a hand), a file, an awl, a saw
  const mkHam = (b, flat) => { const R = flat ? ([x, y, z]) => [y, x, z] : (p => p);   // (not used: the flat tools are built apart)
    b.box('#7a5a38', [0, -.05, 0], [.012, .14, .012], [0, 0, 0], .004); b.box('#8e8e94', [0, .03, 0], [.044, .022, .022], [0, 0, 0], .004); b.box('#a8a8ae', [.024, .03, 0], [.008, .026, .026], [0, 0, 0], .003); };
  const hamH = mkM(10110, b => mkHam(b), true);
  const chiH = mkM(10111, b => { b.box('#7a5a38', [0, -.075, 0], [.012, .09, .012], [0, 0, 0], .004); b.box('#c8c8cc', [0, 0, 0], [.009, .06, .004], [0, 0, 0], .003); b.box('#e4e4e8', [0, .032, 0], [.009, .006, .004], [0, 0, 0], .002); }, true);
  const malH = mkM(10112, b => { b.box('#7a5a38', [0, -.045, 0], [.012, .15, .012], [0, 0, 0], .004); b.box('#8a5a30', [0, .04, 0], [.05, .032, .032], [0, 0, 0], .005); }, true);
  const restHam = mkM(10113, b => { b.box('#7a5a38', [0, .006, 0], [.14, .012, .012], [0, 0, 0], .004); b.box('#8e8e94', [.075, .011, 0], [.022, .022, .044], [0, 0, 0], .004); }, true);
  const restChi = mkM(10114, b => { b.box('#7a5a38', [-.03, .005, 0], [.09, .01, .012], [0, 0, 0], .004); b.box('#c8c8cc', [.038, .004, 0], [.06, .008, .009], [0, 0, 0], .003); }, true);
  const restMal = mkM(10115, b => { b.box('#7a5a38', [0, .006, 0], [.15, .012, .012], [0, 0, 0], .004); b.box('#8a5a30', [.08, .016, 0], [.032, .03, .05], [0, 0, 0], .005); }, true);
  restHam.position.set(GLDX + .14, TY8, ZT + .09); restHam.rotation.y = .3; restChi.position.set(BRDX + .02, TY8, ZT + .15); restChi.rotation.y = -.1; restMal.position.set(BRDX - .17, TY8, ZT + .16); restMal.rotation.y = .15;
  const toolsM = mkM(10116, b => { b.box('#9a9a98', [0, .004, 0], [.11, .006, .012], [0, 0, 0], .003); b.box('#6a4a2a', [-.07, .005, 0], [.04, .01, .014], [0, 0, 0], .003);                // a file
    b.box('#9a9a98', [.04, .004, .05], [.08, .004, .004], [0, .4, 0], .003); b.box('#7a5a38', [-.01, .006, .06], [.03, .01, .012], [0, .4, 0], .003);                                                                  // an awl
    b.box('#b8b8bc', [-.02, .004, -.06], [.12, .01, .03], [0, -.2, 0], .003); for (let k = 0; k < 8; k++) b.box('#b8b8bc', [-.075 + .02 * k, .01, -.062 + .004 * k], [.006, .008, .006], [0, -.2, 0], .002); b.box('#7a5a38', [.065, .008, -.07], [.04, .014, .018], [0, -.2, 0], .003); }, true);   // a saw
  toolsM.position.set(WKX + .17, TY8, WKZ + .12);
  const wkSh = [[gdSheet, 0], [slIng, 0], [brzSet, 0], [gmSet, 0], [cvBoard, 0], [restHam, 0], [restChi, 0], [restMal, 0], [toolsM, 0]];
  // the glints of the metals, the stones and the cutting
  const metGl = [[GLDX, '#ffe27a'], [SLVX, '#e8f0ff'], [BRZX, '#ffb070']].map(([x, col]) => { const s = spriteGlow(x, TY8 + .045, ZT, .3, col, 0); s.visible = false; g.add(s); const s2 = spriteGlow(x, TY8 + .05, ZT, .13, '#ffffff', 0); s2.visible = false; g.add(s2); return [s, s2]; });
  // a little lamp on the table for the evening of the sabbath and for the night
  const wkLampM = mkM(10117, b => { b.add(G.cylT, '#b8763a', [0, 0, 0], [.03, .022, .03], [0, 0, 0], .006); b.add(G.cyl6, '#a8683c', [0, .022, 0], [.022, .008, .022], [0, 0, 0], .005); b.box('#a8683c', [.03, .02, 0], [.022, .008, .01], [0, 0, 0], .004); }, true);
  const LMP = [WKX - .12, WKZ + .17];
  wkLampM.position.set(LMP[0], TY8, LMP[1]);
  const wkLampGl = spriteGlow(LMP[0] + .03, TY8 + .04, LMP[1], .26, '#ffb060', 0); wkLampGl.visible = false; g.add(wkLampGl);
  const wkLampG2 = spriteGlow(LMP[0] + .03, TY8 + .04, LMP[1], .09, '#fff0c0', 0); wkLampG2.visible = false; g.add(wkLampG2);
  const wkLamp = new THREE.PointLight(0xffb060, 0, 2.4, 1.5); g.add(wkLamp); wkLamp.position.set(LMP[0] + .03, TY8 + .3, LMP[1] - .05);
  // ---------------- the light that gathers on Bezalel (31:3): a column of gold light, motes that fall into it
  const BZP = [WKX - .05, ZB];
  const bzBeam = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(k => { const s = spriteGlow(BZP[0], .3 + .2 * k, BZP[1], .3 + .035 * k, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const bzPool = spriteGlow(BZP[0], WKY + .03, BZP[1], .55, '#ffd890', 0); bzPool.visible = false; g.add(bzPool);
  const bzMotes = mkSmoke8(16, '#ffe29a');
  const bzL = new THREE.PointLight(0xffd890, 0, 2.2, 1.4); g.add(bzL); bzL.position.set(BZP[0], WKY + .7, BZP[1] + .25);
  // ---------------- the sparks of the days (31:17): six, and then the seventh that stands quiet over the tent
  const SPK81 = [0, 1, 2, 3, 4, 5, 6].map(k => { const z = k < 6 ? TC[1] + (k - 2.5) * .3 : TC[1], y = k < 6 ? FY + 1.28 + .06 * Math.cos((k - 2.5) * .55) : FY + 1.62;
    const s = spriteGlow(TC[0] + .1, y, z, .16, '#ffd880', 0); s.visible = false; g.add(s); const h = spriteGlow(TC[0] + .1, y, z, .5, '#ffc860', 0); h.visible = false; g.add(h);
    return { s, h, k, y, z, t0: k < 6 ? 45.45 + .46 * k : 48.7 }; });
  const spkL = new THREE.PointLight(0xffd890, 0, 4.5, 1.3); g.add(spkL); spkL.position.set(TC[0] + .4, FY + 1.3, TC[1]);
  // ---------------- the inside of the tent (31:7): the glow on the table of the bread and on the lampstand (the ark's glow is arkGl8)
  const tbGl81 = spriteGlow(TB[0], SANY + .14, TB[1], .6, '#ffe2a8', 0); tbGl81.visible = false; g.add(tbGl81);
  const lsGl81 = spriteGlow(LS[0], SANY + .3, LS[1], .7, '#ffe2a8', 0); lsGl81.visible = false; g.add(lsGl81);
  // ---------------- the two tablets of the covenant (31:18): stone, with a rounded top, in Moses' hands; the writing is light (a row for each line, lit one after another); a beam of light from above
  const tabGrp = new THREE.Group(); g.add(tabGrp); tabGrp.visible = false;
  const tabSl = mkG(10120, b => { for (const sx of [-1, 1]) { b.box('#9a9286', [sx * .082, -.01, 0], [.14, .21, .02], [0, 0, 0], .008); b.add(G.ico0, '#a39b8e', [sx * .082, .095, 0], [.07, .045, .0108], [0, 0, 0], .006); b.box('#b8b0a2', [sx * .082, -.01, .0105], [.12, .19, .002], [0, 0, 0], .004); b.add(G.ico0, '#b8b0a2', [sx * .082, .095, .0105], [.058, .036, .0016], [0, 0, 0], .003); } }, true);
  tabGrp.add(tabSl);
  const tabRows = []; for (let r = 0; r < 7; r++) for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xffd36a, toneMapped: false })); m.visible = false; m.userData = { r, sx }; tabGrp.add(m); tabRows.push(m); }
  const tabGl = spriteGlow(0, 0, 0, .6, '#ffe2a8', 0); tabGl.visible = false; g.add(tabGl);
  const tabBeam = [0, 1, 2, 3, 4, 5, 6].map(k => { const s = spriteGlow(0, 0, 0, .22 + .03 * k, '#fff0c8', 0); s.visible = false; g.add(s); return s; });
  const tabL = new THREE.PointLight(0xffe2a8, 0, 2.4, 1.4); g.add(tabL);
  // ---------------- the stage hook of the world (a pure function of t)
  const exo31 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    if (t >= 54.3) stMo.visible = false;               // (after exo28(0), which holds the staff again: the staff is put down: both hands hold the tablets)
    const wk = wkOn(t), ev = smooth(58.7, 60.0, t);
    if (!inter) lampL.intensity = lampL.intensity / .45 * (.45 + .5 * ev);
    gateLt.intensity = (.3 + 1.1 * ev) * (.94 + .06 * Math.sin(t * 12.1));
    if (inter) { lampL.intensity *= .5; gateLt.intensity *= .45; }
    FLM.forEach(o => { if (o.gl.userData.s0 === undefined) o.gl.userData.s0 = o.gl.scale.x; o.gl.scale.setScalar(o.gl.userData.s0 * (inter ? .3 : 1)); });
    // ---- the workshop with the work on its table
    [wkMat, wkTable, wkBack, wkLoom, wkWeave].forEach(m => { m.visible = wk; }); wkWeave.scale.set(1, 1, 1);
    wkSh.forEach(([m]) => { m.visible = wk; });
    restHam.visible = wk && !(t >= 15.4 && t < 18.4); restChi.visible = wk && !(t >= 19.9 && t < 21.9); restMal.visible = wk && !(t >= 19.9 && t < 21.9);
    { const uC = smooth(18.54, 18.9, t), uS = smooth(18.96, 19.3, t);                       // the stone is cut (18.54) and set (18.96); it glints on "stones" (19.21-19.82)
      gmRough.visible = wk && t < 18.95; gmRough.scale.setScalar(nsm(1 - uC)); gmCut.visible = wk && uC > .01 && t >= 18.4; gmCut.scale.setScalar(nsm(uC));
      const cx = GEMX - .06 + .15 * uS, cz = ZT + .02 - .02 * uS; gmCut.position.set(cx, TY8 + .012 * uS + .035 * Math.sin(Math.PI * uS), cz);
      const gl = ON(t, 19.2, 19.45, 19.85, 20.3), cutF = ON(t, 18.5, 18.6, 18.8, 18.95) * (.5 + .5 * Math.sin(t * 40));
      gmGl.visible = wk && (gl > .01); gmGl.material.opacity = .7 * gl * (.85 + .15 * Math.sin(t * 9)); gmGl.position.set(GEMX + .09, TY8 + .045, ZT); gmGl2.visible = wk && (gl > .01 || cutF > .02); gmGl2.material.opacity = Math.min(1, .8 * gl + .9 * cutF); gmGl2.position.set(gl > .01 ? GEMX + .09 : GEMX - .06, TY8 + .045, ZT + .02); }
    { const u = smooth(20.0, 21.5, t); cvCuts.visible = wk && u > .01; cvCuts.scale.set(nsm(u), 1, 1); }
    [16.48, 17.23, 17.81].forEach((tg, k) => { const a = ON(t, tg - .08, tg + .18, tg + .55, tg + .95), v = wk && a > .01; metGl[k][0].visible = metGl[k][1].visible = v; metGl[k][0].material.opacity = .8 * a; metGl[k][1].material.opacity = .95 * a * (.8 + .2 * Math.sin(t * 21 + k)); });
    { const a = ON(t, 38.3, 39.0, 60.0, 60.1) + ON(t, 58.7, 59.3, 70, 71), k = Math.max(0, Math.min(1, a)), fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
      wkLampGl.visible = wkLampG2.visible = wk && k > .01; wkLampGl.material.opacity = .85 * k * fl; wkLampG2.material.opacity = .9 * k * fl; wkLamp.intensity = (sid === 'night' ? 1.0 : .8) * k * fl; wkLampM.visible = wk; }
    // ---- the light on Bezalel (31:3): gathers at "filled" (8.49), falls into him with the motes, stays while the narration names the gifts, and is gone by the end of the shot
    { const a = ON(t, 8.35, 9.0, 11.0, 11.3), k = a > .01 ? 1 : 0, fl = .94 + .06 * Math.sin(t * 5.3);
      bzBeam.forEach((s, q) => { s.visible = k > 0; s.material.opacity = .26 * a * fl; s.position.set(BZP[0], .25 + .2 * q, BZP[1]); }); bzPool.visible = k > 0; bzPool.material.opacity = .6 * a * fl; bzPool.position.y = WKY + .03;
      bzL.intensity = 1.5 * a; bzMotes.update(t, a * .9, BZP[0], 1.8, BZP[1], -1.6, .035, 2); }
    // ---- the tent (31:7): the glory glows over it as the narration says "tent" (30.17)
    { const gk = ON(t, 30.1, 30.5, 31.0, 31.4);
      gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
      gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TC[0] + .3, FY + .1, TC[1]]); }
    // ---- the inside: the ark (31.57), the table (32.43), the lampstand (33.16), then the altars (34.02) and the garments (35.07)
    { const ua = ON(t, 31.5, 31.8, 32.1, 32.4); arkGl8.visible = ua > .01; arkGl8.material.opacity = .75 * ua * (.9 + .1 * Math.sin(t * 5));
      const ub = ON(t, 32.4, 32.7, 33.0, 33.3); tbGl81.visible = ub > .01; tbGl81.material.opacity = .7 * ub * (.9 + .1 * Math.sin(t * 5 + 1));
      const uc = ON(t, 33.1, 33.4, 33.9, 34.2); lsGl81.visible = uc > .01; lsGl81.material.opacity = .7 * uc * (.9 + .1 * Math.sin(t * 5 + 2));
      const ud = ON(t, 33.98, 34.25, 34.7, 35.2); altGl.visible = altGl2.visible = ud > .01; altGl.material.opacity = .85 * ud * (.92 + .08 * Math.sin(t * 7)); altGl2.material.opacity = .9 * ud * (.9 + .1 * Math.sin(t * 9 + 1)); altL.intensity = 1.4 * ud; }
    // ---- the days: six sparks (45.45 ... 47.75) and the seventh (48.7), steady; after it the others settle
    { const calm = smooth(48.7, 49.6, t); let sum = 0;
      SPK81.forEach(o => { const u = smooth(o.t0, o.t0 + .55, t), on = u > .01 && t < 58.7; o.s.visible = o.h.visible = on; if (!on) return; const k7 = o.k === 6, fl = k7 ? 1 : (1 - calm) * (.82 + .1 * Math.sin(t * 7 + o.k * 1.3) + .08 * Math.sin(t * 13 + o.k)) + calm * .9;
        const pop = 1 + .8 * Math.exp(-(t - o.t0) * 3.2) * (t > o.t0 ? 1 : 0), sz = (k7 ? .42 : .28) * nsm(u) * pop; o.s.scale.set(sz, sz, 1); o.s.material.opacity = Math.min(1, u * fl * (k7 ? 1.1 : 1)); o.h.scale.set(sz * 2.8, sz * 2.8, 1); o.h.material.opacity = .45 * u * fl; o.h.position.y = o.y + (k7 ? .0 : .03 * Math.sin(t * 1.7 + o.k)); o.s.position.y = o.h.position.y; sum += u * (k7 ? 1.4 : 1); });
      spkL.intensity = .26 * sum * (sid === 'six' || sid === 'seventh' ? 1 : 0); }
    // ---- the night (58.7-): a thin column of smoke rises from the tent
    nightSmoke.update(t, sid === 'night' ? .9 * smooth(58.9, 60.4, t) : 0, TC[0] + .1, FY + WH + .22, TC[1], 1.7, .07, .5);
  };
