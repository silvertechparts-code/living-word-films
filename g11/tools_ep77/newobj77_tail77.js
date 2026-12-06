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
