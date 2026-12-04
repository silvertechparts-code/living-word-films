  // ---- Exodus 18: the camp of Israel at the mountain of God (the tents of Episodes 66-67), the hill to the east where Jethro first stands, the meeting ground, the meal awning, the altar of his sacrifice (18:12), the seat of Moses and the line of the people (18:13); Jethro, Zipporah and her sons (cinematic interpretation of how they look and of the places: Scripture gives none of the shapes)
  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (basinD(p.x, p.z) < 1.45) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const CAMP = [4.0, 8.9], MOSP = [4.0, 7.3], AARP = [4.7, 7.4];                                         // the centre of the camp; where Moses and Aaron are when Jethro comes
  const HILLP = [11.3, 4.9], MJ = [8.2, 6.8], MM = [7.8, 6.8], SEAT = [8.6, 6.3], ALT = [10.0, 6.9], AWN = [8.3, 9.4], JD2 = [9.15, 6.95];   // Jethro on the hill; the meeting of Jethro and Moses; the seat of Moses; the altar; the awning of the meal; where Jethro stands on the second day
  for (const [cx, cz, cr] of [[CAMP[0], CAMP[1], 4.4], [8.6, 7.0, 2.6], [10.8, 5.4, 2.6], [AWN[0], AWN[1], 1.8], [0.2, 9.0, 1.5]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const lordS = shaft(5.2, .24, .8, [1, .84, .5], .9, .22); lordS.visible = false; g.add(lordS);
  const lordG = spriteGlow(0, 0, 0, 2.0, 0xffd890, 0); lordG.visible = false; g.add(lordG);
  // ---- the dry floor of the basin: a net of cracks in the pale earth
  { const b = new GB(rng(6800)), rr = rng(6801);
    for (let x = 4.7; x < 10.8; x += .62) for (let z = -5.0; z < 4.9; z += .62) { const cx = x + (rr() - .5) * .5, cz = z + (rr() - .5) * .5; if (basinD(cx, cz) > .93) continue;
      const a = rr() * 3.14, l = .22 + .26 * rr(), a2 = a + (rr() - .5) * 1.3, l2 = .14 + .2 * rr(), y = hC(cx, cz) + .004, ex = cx + Math.cos(a) * l, ez = cz + Math.sin(a) * l;
      b.box('#a38c62', [cx + Math.cos(a) * l / 2, y, cz + Math.sin(a) * l / 2], [l, .005, .016], [0, -a, 0], .001);
      b.box('#a38c62', [ex + Math.cos(a2) * l2 / 2, hC(ex, ez) + .004, ez + Math.sin(a2) * l2 / 2], [l2, .005, .013], [0, -a2, 0], .001); }
    for (let k = 0; k < 26; k++) { const x = 4.9 + 5.7 * rr(), z = -4.8 + 9.4 * rr(); if (basinD(x, z) > .92) continue; b.add(G.ico0, ['#a8987c', '#9a8c72', '#b0a084'][k % 3], [x, hC(x, z) + .008, z], [.035 + .03 * rr(), .02, .03 + .03 * rr()], [k, k * 1.7, 0], .01); }
    ca.add(meshOf(b)); }
  // ---- the tents of the camp (the same ten as in Episode 66), jars and cold fire stones
  const TENTD = [10, 42, 76, 110, 144, 176, 206, 232, 324, 352];
  const CTE = TENTD.map((d, k) => [CAMP[0] + (2.85 + .18 * (k % 2)) * Math.cos(d * Math.PI / 180), CAMP[1] + (2.2 + .1 * (k % 3)) * Math.sin(d * Math.PI / 180), d]);
  const CMT = CTE.map(([x, z, d], i) => { const m = tentMesh(rng(6720 + i), ['#cdb48c', '#c2a67a', '#d4c29c', '#b8946a', '#d9c8a4', '#c2a67a', '#cdb48c', '#b8946a', '#d4c29c', '#c2a67a'][i], .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = d * Math.PI / 180 + 1.57; m.castShadow = true; ca.add(m); return m; });
  { const b = new GB(rng(6740)); for (const [x, z, sc] of [[1.4, 8.1, 1], [1.7, 10.1, .9], [6.5, 10.2, 1], [6.9, 8.2, .9], [2.7, 10.6, 1], [5.4, 10.8, .9]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
    for (const [x, z] of [[2.2, 9.6], [5.9, 9.5]]) { const y = hC(x, z); for (let k = 0; k < 7; k++) { const a = k * .9; b.add(G.ico0, '#6a5e52', [x + Math.cos(a) * .14, y + .01, z + Math.sin(a) * .14], [.045, .035, .045], [k, a, 0], .03); } }
    ca.add(meshOf(b)); }
  // ---- Jethro (priest of Midian, 18:1), Zipporah and her two sons (18:2-3, 18:5-6): they come to the camp together (cinematic interpretation of how they look)
  const JETH = person(rng(6801), { pants: '#d8ccb0', top: '#3a5a78', skin: '#a8714a', hair: '#dcd8d0', beard: '#e4e0d8', cloth: '#e8e0cc', mantle: '#8a3a2a', sash: '#d0a840', seed: 6801 }, .48);
  const ZIP = person(rng(6802), { pants: '#e8dcc0', top: '#7a3a5a', skin: '#b98a62', hair: '#1e1208', long: true, cloth: '#e8dcc0', sash: '#d0a840', seed: 6802 }, .42);
  const SON = [[6803, .27, '#3f8a6a', '#c58c60'], [6804, .24, '#c8883a', '#b98a62']].map(([sd, sc, top, skin]) => person(rng(sd), { pants: '#e8dcc0', top, skin, hair: '#1e1208', seed: sd }, sc));
  g.add(JETH.group, ZIP.group, ...SON.map(o => o.group));
  // ---- the awning of the meal (18:12): four poles, a roof of striped cloth, a low table with bread and bowls, mats
  const AWY = hC(AWN[0], AWN[1]);
  const awnG = new THREE.Group(), foodG = new THREE.Group(); g.add(awnG, foodG);
  { const b = new GB(rng(6810)), fd = new GB(rng(6811)), P = (dx, dy, dz) => [AWN[0] + dx, AWY + dy, AWN[1] + dz];
    for (const [dx, dz] of [[-.92, -.7], [.92, -.7], [-.92, .7], [.92, .7]]) b.box('#6b4a2c', P(dx, .38, dz), [.028, .76, .028], [0, 0, 0], .004);
    b.box('#d8c49a', P(0, .78, 0), [2.1, .03, 1.65], [.05, 0, 0], .004);
    for (const dx of [-.7, -.23, .23, .7]) b.box('#a8564a', P(dx, .795, 0), [.22, .02, 1.66], [.05, 0, 0], .004);
    b.box('#8a6a3a', P(0, .17, 0), [.74, .035, .42], [0, 0, 0], .004);
    for (const [dx, dz] of [[-.3, -.15], [.3, -.15], [-.3, .15], [.3, .15]]) b.box('#6b4a2c', P(dx, .085, dz), [.035, .17, .035], [0, 0, 0], .003);
    for (const [dx, dz, c] of [[-.5, -.45, '#a8564a'], [0, -.5, '#4a7a8a'], [.5, -.45, '#8a6a9a'], [-.78, 0, '#b8944a'], [.78, 0, '#a8564a'], [-.5, .5, '#4a7a8a']]) b.box(c, P(dx, .012, dz), [.5, .012, .34], [0, 0, 0], .003);
    fd.add(G.ico0, '#c8a05a', P(-.18, .2, .02), [.075, .035, .06], [0, .3, 0], .006); fd.add(G.ico0, '#d2ae66', P(.04, .2, -.07), [.07, .033, .055], [0, 1.1, 0], .006); fd.add(G.ico0, '#c8a05a', P(.2, .2, .06), [.07, .033, .06], [0, 2.1, 0], .006);
    for (const [dx, dz, c] of [[-.28, -.08, '#b87a4a'], [.3, .08, '#a8683c'], [.05, .13, '#b87a4a']]) { fd.add(G.cylT, c, P(dx, .19, dz), [.045, .045, .045], [0, 0, 0], .004); fd.add(G.cyl6, '#4a2c1c', P(dx, .222, dz), [.038, .006, .038], [0, 0, 0], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; awnG.add(m); const m2 = new THREE.Mesh(fd.build(), lam); foodG.add(m2); }
    { const sc = .72; for (const gr of [awnG, foodG]) { gr.scale.setScalar(sc); gr.position.set(AWN[0] * (1 - sc), AWY * (1 - sc), AWN[1] * (1 - sc)); } }   // the awning and the meal are smaller than first built: people are about .5 high
  // ---- the staffs of Jethro and of the leaders (18:21): the staff is a thin box with a knob, as in the earlier episodes
  const stJe = mkStaffW(); const STL = [0, 1, 2, 3].map(() => mkStaffW());
  // ---- the altar of Jethro's sacrifice (18:12): seven stones, a fire, a column of smoke and a warm light
  const ALY = hC(ALT[0], ALT[1]);
  const ALS = [[-.17, 0, .1, .16, .075], [.15, 0, .1, .17, .075], [-.14, 0, -.14, .16, .075], [.17, 0, -.12, .15, .07], [-.02, .12, 0, .17, .07], [.1, .12, -.02, .13, .06], [0, .22, .02, .13, .06]].map(([dx, dy, dz, r, h], i) => {
    const b = new GB(rng(7010 + i)); b.add(G.ico1, ['#a89a84', '#b0a28c', '#9c8e78', '#a89a84', '#b6a890', '#a29480', '#b0a28c'][i], [0, h * .6, 0], [r, h, r * .9], [0, i * .8, 0], .02);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(ALT[0] + dx, ALY + dy * .62, ALT[1] + dz); m.visible = false; m.userData.s = 1; g.add(m); return m; });
  const flameG = spriteGlow(ALT[0], ALY + .42, ALT[1], .8, 0xff9a40, 0), flameC = spriteGlow(ALT[0], ALY + .36, ALT[1], .3, 0xfff0b8, 0); flameG.visible = flameC.visible = false; g.add(flameG, flameC);
  const smokeA = makeMotes({ n: 34, area: [.16, 1.1, .16], size: .055, v: .2, seed: 68, color: 0x7a7066 }); g.add(smokeA.mesh);
  // ---- the seat of Moses (18:13): a flat stone at the east end of the line
  const seatM = (() => { const b = new GB(rng(7000)); b.add(G.cyl6, '#a99c86', [0, .05, 0], [.2, .05, .17], [0, .3, 0], .02); b.add(G.cyl6, '#b8aa92', [0, .095, 0], [.17, .03, .14], [0, .5, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
