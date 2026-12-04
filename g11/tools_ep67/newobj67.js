  // ---- Exodus 17: the dry bed of the old sea basin is the wadi at Rephidim, with no water in it; the rock at Horeb on its west edge, the camp of Israel, the hill where Moses stands, Hur, Joshua and the raiders of Amalek (cinematic interpretation of the places and of the people; Scripture gives none of the shapes)
  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (basinD(p.x, p.z) < 1.45) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const CAMP = [4.0, 8.9], MOSP = [4.0, 7.3], AARP = [4.7, 7.4], HURP = [3.3, 7.45];                  // the centre of the camp; where Moses, Aaron and Hur stand when the people come
  const ROCK = [4.5, 3.7], ROCKF = [5.78, 3.7], PC = [6.8, 2.7];                                        // the rock at Horeb; where Moses stands to strike it; the centre of the pool
  const BAT = [8.0, 8.4], MH = [10.7, 5.9], ALT = [11.8, 4.9];                                           // the plain of the battle; Moses on the hill; the altar
  for (const [cx, cz, cr] of [[CAMP[0], CAMP[1], 4.4], [8.6, 7.4, 2.4], [10.6, 6.9, 1.4], [0.2, 9.0, 1.5], [BAT[0], BAT[1] + .2, 3.1]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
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
  // ---- the rock at Horeb (17:6): a rounded outcrop of sandstone on the west edge of the dry floor, with a small shelf on its east face where the water will come out
  const RY0 = hC(ROCK[0], ROCK[1]) - .05, SPR = [ROCK[0] + .79, RY0 + .5, ROCK[1]];
  { const b = new GB(rng(6810)), P = (dx, dy, dz) => [ROCK[0] + dx, RY0 + dy, ROCK[1] + dz];
    b.add(G.ico1, '#b8946a', P(0, .42, 0), [.82, .52, .64], [0, .2, 0], .03); b.add(G.ico1, '#c8a478', P(.1, .86, -.02), [.52, .36, .44], [0, .6, 0], .03);
    b.add(G.ico1, '#a88460', P(-.55, .3, .14), [.5, .34, .46], [0, .9, 0], .03); b.add(G.ico1, '#b08a60', P(.64, .15, .06), [.44, .2, .5], [0, .3, 0], .025);
    b.add(G.ico1, '#a58058', P(-.05, .3, -.56), [.52, .34, .4], [0, 1.4, 0], .03); b.add(G.ico1, '#bb9566', P(0, .26, .6), [.5, .3, .4], [0, 2.2, 0], .03);
    b.add(G.ico1, '#9a7a54', P(-.5, .62, -.2), [.3, .22, .28], [0, 2.8, 0], .02);
    for (const [dy, c] of [[.2, '#9a7850'], [.5, '#a88660'], [.74, '#9a7850']]) b.add(G.cyl6, c, P(.02, dy, 0), [.8 - dy * .2, .018, .62 - dy * .15], [0, .2, 0], .006);
    b.add(G.ico0, '#3a2a1c', [SPR[0] - .02, SPR[1], SPR[2]], [.045, .05, .06], [0, 0, 0], .004);
    for (const [dx, dz, s] of [[.95, .7, .16], [1.2, -.55, .12], [-.9, .75, .15], [.3, .95, .1], [1.05, .2, .09], [-1.0, -.3, .13]]) b.add(G.ico0, ['#9e7e58', '#a88860', '#8e704e'][Math.abs(Math.floor(dx * 7)) % 3], P(dx, .03, dz), [s, s * .6, s * .85], [dz, dx, 0], .02);
    const m = meshOf(b); m.castShadow = true; ca.add(m); }
  // ---- the water of the rock (17:6): a spurt at the spring, a stream over the dry floor to a pool that grows
  const WPT = [[SPR[0], SPR[1], SPR[2]], [SPR[0] + .12, SPR[1] - .07, SPR[2]], [SPR[0] + .3, 0, SPR[2] + .03], [5.95, 0, 3.44], [6.35, 0, 3.12], [6.72, 0, 2.86], [6.85, 0, 2.74]].map((p, i) => i < 2 ? p : [p[0], hC(p[0], p[2]) + .02, p[2]]);
  const WLEN = [0]; for (let q = 1; q < WPT.length; q++) WLEN.push(WLEN[q - 1] + Math.hypot(WPT[q][0] - WPT[q - 1][0], WPT[q][1] - WPT[q - 1][1], WPT[q][2] - WPT[q - 1][2]));
  const wAt = u => { const d = clamp(u) * WLEN[WLEN.length - 1]; let q = 1; while (q < WPT.length - 1 && d > WLEN[q]) q++; const k = (d - WLEN[q - 1]) / (WLEN[q] - WLEN[q - 1]); return [lerp(WPT[q - 1][0], WPT[q][0], k), lerp(WPT[q - 1][1], WPT[q][1], k), lerp(WPT[q - 1][2], WPT[q][2], k)]; };
  const WSEG = 44, wGeo = (() => { const geo = new THREE.BufferGeometry(), P = new Float32Array((WSEG + 1) * 2 * 3), N = new Float32Array((WSEG + 1) * 2 * 3), I = [];
    for (let i = 0; i <= WSEG; i++) { N[i * 6 + 1] = 1; N[i * 6 + 4] = 1; } for (let i = 0; i < WSEG; i++) { const a = i * 2; I.push(a, a + 1, a + 2, a + 2, a + 1, a + 3); }
    geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(N, 3)); geo.setIndex(I); return geo; })();
  const wMat = new THREE.MeshBasicMaterial({ color: 0x7ab8dc, transparent: true, opacity: .94, side: THREE.DoubleSide, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const wM = new THREE.Mesh(wGeo, wMat); wM.frustumCulled = false; wM.renderOrder = 3; wM.visible = false; g.add(wM);
  const poolMat = new THREE.MeshBasicMaterial({ color: 0x6aa8d0, transparent: true, opacity: .95, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 });
  const poolM = new THREE.Mesh(new THREE.CircleGeometry(1, 44), poolMat); poolM.rotation.x = -Math.PI / 2; poolM.position.set(PC[0], .108, PC[1]); poolM.renderOrder = 2; poolM.visible = false; g.add(poolM);
  const WRP = [0, 1, 2].map(i => { const m = new THREE.Mesh(new THREE.RingGeometry(.9, 1, 48), new THREE.MeshBasicMaterial({ color: 0xe8f6ff, transparent: true, opacity: .0, depthWrite: false, toneMapped: false })); m.rotation.x = -Math.PI / 2; m.position.set(PC[0], .113, PC[1]); m.renderOrder = 4; m.visible = false; g.add(m); return m; });
  const GLN = 70, glM = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .9, toneMapped: false, depthWrite: false, blending: THREE.AdditiveBlending }), GLN);
  glM.frustumCulled = false; glM.renderOrder = 8; glM.visible = false; g.add(glM);
  const GLP = Array.from({ length: GLN }, (_, i) => { const rr = rng(6830 + i); return { a: rr() * 6.28, r: Math.sqrt(rr()), ph: rr() * 6.28, f: 1.5 + 2 * rr(), s: .012 + .014 * rr(), kind: i < 26 ? 0 : 1, u0: rr() }; });   // 0: the glints on the stream, 1: the glints on the pool
  const DRN = 84, drM = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: 0xd8efff, transparent: true, opacity: .9, toneMapped: false, depthWrite: false, blending: THREE.AdditiveBlending }), DRN);
  drM.frustumCulled = false; drM.renderOrder = 8; drM.visible = false; g.add(drM);
  const DRP = Array.from({ length: DRN }, (_, i) => { const rr = rng(6900 + i); return { vx: .45 + .45 * rr(), vy: .3 + .55 * rr(), vz: (rr() - .5) * .5, per: .55 + .5 * rr(), ph: rr(), s: .008 + .01 * rr() }; });
  const sprG = spriteGlow(SPR[0] + .06, SPR[1], SPR[2], .55, 0xdaf2ff, 0); sprG.visible = false; g.add(sprG);
  const splG = spriteGlow(PC[0] - .3, hC(PC[0] - .3, PC[1] + .15) + .1, PC[1] + .15, .45, 0xe8f8ff, 0); splG.visible = false; g.add(splG);
  const wObj = new THREE.Object3D();
  // ---- the tents of the camp (the same ten as in Episode 66), jars and cold fire stones
  const TENTD = [10, 42, 76, 110, 144, 176, 206, 232, 324, 352];
  const CTE = TENTD.map((d, k) => [CAMP[0] + (2.85 + .18 * (k % 2)) * Math.cos(d * Math.PI / 180), CAMP[1] + (2.2 + .1 * (k % 3)) * Math.sin(d * Math.PI / 180), d]);
  const CMT = CTE.map(([x, z, d], i) => { const m = tentMesh(rng(6720 + i), ['#cdb48c', '#c2a67a', '#d4c29c', '#b8946a', '#d9c8a4', '#c2a67a', '#cdb48c', '#b8946a', '#d4c29c', '#c2a67a'][i], .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = d * Math.PI / 180 + 1.57; m.castShadow = true; ca.add(m); return m; });
  { const b = new GB(rng(6740)); for (const [x, z, sc] of [[1.4, 8.1, 1], [1.7, 10.1, .9], [6.5, 10.2, 1], [6.9, 8.2, .9], [2.7, 10.6, 1], [5.4, 10.8, .9]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
    for (const [x, z] of [[2.2, 9.6], [5.9, 9.5]]) { const y = hC(x, z); for (let k = 0; k < 7; k++) { const a = k * .9; b.add(G.ico0, '#6a5e52', [x + Math.cos(a) * .14, y + .01, z + Math.sin(a) * .14], [.045, .035, .045], [k, a, 0], .03); } }
    ca.add(meshOf(b)); }
  // ---- Hur, Joshua and the raiders of Amalek (cinematic interpretation of how they look: Scripture gives none of it)
  const HUR = person(rng(5801), { pants: '#d8ccb0', top: '#4a6a68', skin: '#a8714a', hair: '#7a766c', beard: '#8a867c', cloth: '#d8c9a8', mantle: '#5a4a3a', sash: '#4a3a24', seed: 5801 }, .46);
  const JO = person(rng(5901), { pants: '#d0c4a4', top: '#8a4a38', skin: '#b98a62', hair: '#2a1a10', beard: '#2a1a10', sash: '#3a2a1c', seed: 5901 }, .47);
  g.add(HUR.group, JO.group);
  const AMT = ['#3a2a28', '#2e2a34', '#4a3028', '#322a2a'], AMS = ['#a8714a', '#9a6a44', '#b98a62', '#8a5a3a'];
  const AM = Array.from({ length: 10 }, (_, j) => person(rng(5910 + j), { pants: '#3a3028', top: AMT[j % 4], skin: AMS[j % 4], hair: '#120c08', long: j % 3 === 0, beard: j % 2 ? '#1a1008' : null, cloth: j % 2 ? undefined : ['#4a3a30', '#3a3a46', '#44302a'][j % 3], sash: '#7a2a1a', seed: 5910 + j }, .44 + .01 * (j % 3)));
  g.add(...AM.map(o => o.group));
  const mkSpr67 = (sd, tip) => { const b = new GB(rng(sd)); b.box('#6b4a2c', [0, 0, 0], [.016, .66, .016], [0, 0, 0], .003); if (tip) b.add(G.ico0, '#b0b0b8', [0, .35, 0], [.02, .06, .012], [0, 0, 0], .002); else b.add(G.ico0, '#5a3a20', [0, .33, 0], [.026, .026, .026], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const SPA = AM.map((o, j) => mkSpr67(6950 + j, true)), STM = Array.from({ length: 10 }, (_, j) => mkSpr67(6970 + j, false));
  const swordM = (() => { const b = new GB(rng(6990)); b.box('#c8c8d0', [0, .17, 0], [.022, .3, .006], [0, 0, 0], .002); b.box('#8a6a3a', [0, .015, 0], [.09, .02, .02], [0, 0, 0], .002); b.box('#4a3420', [0, -.04, 0], [.02, .08, .02], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  // the empty pots (17:3): six of the people carry a clay pot, first empty, then to the water
  const potM = (() => { const b = new GB(rng(6780)); b.add(G.cylT, '#b87a4a', [0, .04, 0], [.06, .1, .06], [0, 0, 0], .01); b.add(G.cyl6, '#4a3020', [0, .092, 0], [.052, .008, .052], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const POTS = [potM]; for (let i = 1; i < 6; i++) { const m = potM.clone(); m.visible = false; g.add(m); POTS.push(m); }
  const PHAND = [1, 1, 0, 1, 0, 1];
  // ---- the flat stone for Moses to sit on, the altar (17:15) and the banner on its pole
  const seatM = (() => { const b = new GB(rng(7000)); b.add(G.cyl6, '#a99c86', [0, .05, 0], [.2, .05, .17], [0, .3, 0], .02); b.add(G.cyl6, '#b8aa92', [0, .095, 0], [.17, .03, .14], [0, .5, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const ALY = hC(ALT[0], ALT[1]);
  const ALS = [[-.17, 0, .1, .16, .075], [.15, 0, .1, .17, .075], [-.14, 0, -.14, .16, .075], [.17, 0, -.12, .15, .07], [-.02, .12, 0, .17, .07], [.1, .12, -.02, .13, .06], [0, .22, .02, .13, .06]].map(([dx, dy, dz, r, h], i) => {
    const b = new GB(rng(7010 + i)); b.add(G.ico1, ['#a89a84', '#b0a28c', '#9c8e78', '#a89a84', '#b6a890', '#a29480', '#b0a28c'][i], [0, h * .6, 0], [r, h, r * .9], [0, i * .8, 0], .02);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(ALT[0] + dx, ALY + dy * .62, ALT[1] + dz); m.visible = false; m.userData.s = 1; g.add(m); return m; });
  const flameG = spriteGlow(ALT[0], ALY + .42, ALT[1], .8, 0xff9a40, 0), flameC = spriteGlow(ALT[0], ALY + .36, ALT[1], .3, 0xfff0b8, 0); flameG.visible = flameC.visible = false; g.add(flameG, flameC);
  const BNP = [ALT[0] + .55, ALT[1] + .15];
  const bnPole = (() => { const b = new GB(rng(7030)); b.box('#6b4a2c', [0, .62, 0], [.022, 1.24, .022], [0, 0, 0], .003); b.add(G.ico0, '#c8a050', [0, 1.26, 0], [.03, .03, .03], [0, 0, 0], .002); b.box('#6b4a2c', [.14, 1.1, 0], [.3, .016, .016], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(BNP[0], hC(BNP[0], BNP[1]), BNP[1]); m.visible = false; g.add(m); return m; })();
  const bnGeo = new THREE.PlaneGeometry(.34, .36, 10, 3), bnP0 = Float32Array.from(bnGeo.attributes.position.array);
  const bnM = new THREE.Mesh(bnGeo, new THREE.MeshLambertMaterial({ color: 0xe8d6a0, emissive: 0x4a3a1c, side: THREE.DoubleSide })); bnM.position.set(BNP[0] + .17, hC(BNP[0], BNP[1]) + .92, BNP[1]); bnM.castShadow = true; bnM.visible = false; g.add(bnM);
