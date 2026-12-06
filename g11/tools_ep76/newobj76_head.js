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
