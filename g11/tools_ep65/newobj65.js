  // ---- Exodus 15: the trees of the sea, of the east shore, of Marah and of Elim are cleared
  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (basinD(p.x, p.z) < 1.45) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const MP = [9.45, 8.15];                                                                                   // where Moses stands at Marah, east of the pool, between the pool and the people
  for (const [cx, cz, cr] of [[13.0, 1.0, 3.2], [MAR[0], MAR[1], 3.6], [ELM[0], ELM[1], 3.2], [12.7, 3.8, 1.3], [11.7, 5.6, 1.3], [10.3, 7.2, 1.4], [10.8, 8.8, 1.3], [6.4, 9.4, 1.3]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  // ---- the rock of Moses on the east shore (cinematic interpretation), and the light of the LORD that falls on it, on the wood and on Moses at Marah
  const ROCK = [11.95, .35], ROCKY = hC(ROCK[0], ROCK[1]), RH = .3;
  { const b = new GB(rng(6401)), y = ROCKY - .02;
    b.add(G.cyl6, '#9a8e7c', [ROCK[0], y, ROCK[1]], [.58, RH, .5], [0, .35, 0], .03);
    b.add(G.cyl6, '#a99c86', [ROCK[0] - .05, y, ROCK[1] + .04], [.46, RH * .55, .4], [0, 1.2, 0], .03);
    for (const [dx, dz, sc, c] of [[.62, .2, .3, '#8e8272'], [-.58, -.24, .26, '#a09484'], [.38, -.52, .22, '#85796a'], [-.46, .46, .24, '#99907c'], [.74, -.22, .17, '#a99c86'], [-.2, .62, .18, '#8e8272']])
      b.add(G.ico0, c, [ROCK[0] + dx, y + sc * .3, ROCK[1] + dz], [sc, sc * .7, sc * .9], [dx * 3, dz * 3, 0], .05);
    ca.add(meshOf(b)); }
  const lordS = shaft(5.2, .24, .8, [1, .84, .5], .9, .22); lordS.visible = false; g.add(lordS);
  const lordG = spriteGlow(0, 0, 0, 2.0, 0xffd890, 0); lordG.visible = false; g.add(lordG);
  const mkFireP = (x, z, big, sd) => { const y = hC(x, z), bb = new GB(rng(sd)); for (let k = 0; k < 6; k++) { const an = k * 1.047 + .3; bb.add(G.ico0, '#6a5e52', [Math.cos(an) * .12 * big, .02, Math.sin(an) * .12 * big], [.04 * big, .032 * big, .04 * big], [k, an, 0], .03); }
    const m = meshOf(bb); m.position.set(x, y, z); ca.add(m);
    const gl = new THREE.Group(); gl.position.set(x, y, z); gl.visible = false; g.add(gl);
    const fb = new GB(rng(sd + 1)); fb.add(G.cone6, '#ff8a2a', [0, .02, 0], [.07 * big, .2 * big, .07 * big], [0, 0, 0], .06); fb.add(G.cone5, '#ffc040', [.015, .03, .01], [.045 * big, .2 * big, .045 * big], [0, .4, 0], .05);
    gl.add(new THREE.Mesh(fb.build(), new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false })));
    const sp = spriteGlow(x, y + .22 * big, z, .9 * big, 0xff9a48, 0), sp2 = spriteGlow(x, y + .2 * big, z, .28 * big, 0xfff0c0, 0); sp.visible = sp2.visible = false; g.add(sp, sp2);
    return { gl, s: sp, s2: sp2, x, y, z }; };

  // ---- the sea (15:1, 15:4, 15:10): calm now, the water of the basin; no road across it, no walls of water (cinematic interpretation of the shape of the sea)
  const SWX0 = SBX - SBHX - .15, SWX1 = SBX + SBHX + .15, NXS = 40, ZS = [];
  for (let z = -SBHZ - .15; z <= SBHZ + .1501; z += .3) ZS.push(Math.round(z * 100) / 100);
  const swGeo = (() => { const geo = new THREE.BufferGeometry(), nz = ZS.length, P = new Float32Array((NXS + 1) * nz * 3), N = new Float32Array((NXS + 1) * nz * 3), I = [];
    for (let ix = 0; ix <= NXS; ix++) for (let iz = 0; iz < nz; iz++) { const v = (ix * nz + iz) * 3; P[v] = SWX0 + (SWX1 - SWX0) * ix / NXS; P[v + 1] = WL + .04; P[v + 2] = ZS[iz]; N[v + 1] = 1; }
    for (let ix = 0; ix < NXS; ix++) for (let iz = 0; iz < nz - 1; iz++) { const a = ix * nz + iz, b = (ix + 1) * nz + iz; I.push(a, a + 1, b, b, a + 1, b + 1); }
    geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(N, 3)); geo.setIndex(I); return geo; })();
  const swMat = new THREE.MeshLambertMaterial({ color: 0x3a6c92, emissive: 0x14304a, transparent: true, opacity: .92, side: THREE.DoubleSide });
  const swM = new THREE.Mesh(swGeo, swMat); swM.receiveShadow = true; swM.frustumCulled = false; g.add(swM);
  // the streaks of light on the sea
  const SRP = Array.from({ length: 44 }, (_, i) => { const rr = rng(6460 + i), m = new THREE.Mesh(new THREE.BoxGeometry(.34, .008, .035), new THREE.MeshBasicMaterial({ color: 0xcfe4f0, transparent: true, opacity: .4, toneMapped: false })); m.userData = { x0: rr() * 6.0, z: -4.5 + 9.0 * rr(), sp: .04 + .06 * rr(), w: .5 + rr() }; m.visible = false; g.add(m); return m; });
  // the timbers and the wheels of the chariots that float on the sea (15:1, 15:4, 15:19): no body is shown
  const PLKM = new THREE.MeshLambertMaterial({ color: 0x7a5a38 }), PLK = [];
  { const rr = rng(6470); for (let i = 0; i < 22; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.5 + .3 * rr(), .025, .06 + .03 * rr()), PLKM); m.visible = false; g.add(m);
      PLK.push({ m, x: i < 14 ? 8.2 + 2.0 * rr() : 5.3 + 3.0 * rr(), z: -3.6 + 7.2 * rr(), r: rr() * 3, s: rr() * 6, dx: .012 + .01 * rr() }); } }
  const mkWheelF = sd => { const wb = new GB(rng(sd)); wb.add(G.cyl6, '#6a4a2a', [0, 0, 0], [.17, .026, .17], [0, 0, 0], .004); for (let q = 0; q < 3; q++) wb.box('#d8b070', [0, .02, 0], [.34, .018, .024], [0, q * 1.0472, 0], .002); wb.add(G.cyl6, '#4a3a22', [0, -.01, 0], [.04, .05, .04], [0, 0, 0], .003);
    const m = new THREE.Mesh(wb.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const mkCabF = (sd, col) => { const b = new GB(rng(sd)); b.box('#8a6a3a', [0, 0, 0], [.34, .03, .26], [0, 0, 0], .004); b.box(col, [0, .02, 0], [.22, .012, .16], [0, 0, 0], .002); b.box('#6a4a28', [.14, .1, 0], [.035, .2, .27], [0, 0, 0], .004); b.box('#d8aa48', [.14, .2, 0], [.04, .02, .29], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const WHF = [[9.3, 1.6, .5, 6471], [8.4, -1.9, 2.0, 6472], [9.8, -.6, 1.1, 6473]].map(([x, z, r, sd]) => ({ m: mkWheelF(sd), x, z, r }));
  const CABF = [[9.0, .4, '#c8452e', 6474, .8], [8.0, 2.6, '#2e5a9a', 6475, 2.2]].map(([x, z, c, sd, r]) => ({ m: mkCabF(sd, c), x, z, r }));

  // ---- Marah (15:23): a pool of bitter water, the bank of pebbles, dead scrub on the west side; the pool is bitter until the wood is thrown in (15:25) and then fresh
  const marMat = new THREE.MeshLambertMaterial({ color: 0x2e2c16, emissive: 0x0a0a04, transparent: true, opacity: .97, side: THREE.DoubleSide });
  const marM = new THREE.Mesh(new THREE.CircleGeometry(1.16, 36), marMat); marM.rotation.x = -Math.PI / 2; marM.position.set(MAR[0], WL + .025, MAR[1]); marM.receiveShadow = true; marM.frustumCulled = false; g.add(marM);
  const scumM = (() => { const b = new GB(rng(6571)), rr = rng(6572); for (let k = 0; k < 14; k++) { const a = k * 2.4 + .5, r = .1 + .8 * rr(); b.add(G.cyl6, '#5c5a30', [MAR[0] + Math.cos(a) * r, WL + .034, MAR[1] + Math.sin(a) * r], [.05 + .05 * rr(), .006, .05 + .04 * rr()], [0, a, 0], .05); }
    const m = new THREE.Mesh(b.build(), lam); m.frustumCulled = false; g.add(m); return m; })();
  { const b = new GB(rng(6573)), rr = rng(6574);
    for (let k = 0; k < 26; k++) { const a = k * .2415 + rr() * .1, r = 1.18 + .2 * rr(), x = MAR[0] + Math.cos(a) * r, z = MAR[1] + Math.sin(a) * r; b.add(G.ico0, ['#9a8e7c', '#a99c86', '#85796a'][k % 3], [x, hC(x, z) + .005, z], [.04 + .035 * rr(), .028 + .02 * rr(), .04 + .035 * rr()], [rr() * 3, rr() * 3, 0], .06); }
    for (let k = 0; k < 9; k++) { const a = 1.9 + k * .52 + rr() * .2, r = 1.45 + 1.2 * rr(), x = MAR[0] + Math.cos(a) * r, z = MAR[1] + Math.sin(a) * r, y = hC(x, z);
      for (let q = 0; q < 6; q++) { const aa = q * 1.05 + rr(), h = .16 + .12 * rr(); b.box(q % 2 ? '#6a5a3a' : '#7a6a48', [x + Math.cos(aa) * .035, y + h / 2, z + Math.sin(aa) * .035], [.012, h, .012], [Math.sin(aa) * .5, 0, Math.cos(aa) * .5], .02); } }
    ca.add(meshOf(b)); }
  const reedG = new THREE.Group(); { const b = new GB(rng(6575)), rr = rng(6576);
    for (let k = 0; k < 9; k++) { const a = 2.2 + k * .5 + rr() * .2, r = 1.2 + .1 * rr(), x = Math.cos(a) * r, z = Math.sin(a) * r, y = hC(MAR[0] + x, MAR[1] + z) - hC(MAR[0], MAR[1]);
      for (let q = 0; q < 5; q++) { const aa = q * 1.3 + rr(), h = .18 + .14 * rr(); b.box(['#5f8a3a', '#6a9a44', '#7aa84c'][q % 3], [x + Math.cos(aa) * .03, y + h / 2, z + Math.sin(aa) * .03], [.012, h, .012], [Math.sin(aa) * .25, 0, Math.cos(aa) * .25], .03); } }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; reedG.add(m); reedG.position.set(MAR[0], hC(MAR[0], MAR[1]), MAR[1]); reedG.visible = false; g.add(reedG); }
  const marG = spriteGlow(MAR[0], WL + .14, MAR[1], 2.4, 0xffe8b0, 0); marG.visible = false; g.add(marG);
  const RIPG = [0, 1, 2].map(() => { const m = ringMesh(1, .07, 0xe8f6ff, 0); m.visible = false; m.position.set(MAR[0] + .4, WL + .036, MAR[1] + .05); g.add(m); return m; });
  // the piece of wood (15:25): lies by Moses, he takes it up and throws it in; it floats
  const WOODP = [9.1, 8.72];
  const woodM = (() => { const b = new GB(rng(6580)); b.box('#7a5a38', [0, 0, 0], [.3, .034, .04], [0, 0, 0], .02); b.box('#6a4a2c', [.06, .012, .02], [.12, .024, .024], [0, .5, .4], .02); b.add(G.ico0, '#5a3a20', [.15, 0, 0], [.028, .026, .026], [0, 0, 0], .01); b.add(G.ico0, '#8a6a44', [-.15, 0, 0], [.022, .02, .02], [0, 0, 0], .01);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const WOODT = [MAR[0] + .38, WL + .05, MAR[1] + .06];                                                      // where it lands in the water
  // Moses' arm at the moment of the throw: the hand is held still for a breath, so the wood leaves from a fixed point
  const MFACE = faceTo(MP, MAR), ARMT = -2.15;
  const H0 = (() => { pose(MO, MP[0], hC(MP[0], MP[1]) - .02, MP[1], MFACE, { a0x: ARMT, a0z: -.3 }); return handW(MO, 0).toArray(); })();

  // ---- the tambourine of Miriam (15:20)
  const tamM = (() => { const b = new GB(rng(6551)); b.add(G.cyl6, '#8a5a2a', [0, 0, 0], [.075, .012, .075], [0, 0, 0], .01); b.add(G.cyl6, '#e0c890', [0, .006, 0], [.062, .01, .062], [0, 0, 0], .01); for (let k = 0; k < 6; k++) { const a = k / 6 * TAU; b.add(G.cyl6, '#e8c040', [Math.cos(a) * .078, 0, Math.sin(a) * .078], [.012, .008, .012], [0, 0, 0], .003); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();

  // ---- Elim (15:27): twelve springs, seventy palm trees (thirty stand for them), grass, tents and fires; it is there from the moment they arrive
  const ELSP = Array.from({ length: 12 }, (_, k) => { const a = k * .5236 + .2, r = [.55, .95, 1.3][k % 3]; return [ELM[0] + r * Math.cos(a), ELM[1] + r * Math.sin(a) * .85]; });
  const ELTE = [20, 70, 125, 185, 240, 320].map(d => [ELM[0] + 2.55 * Math.cos(d * Math.PI / 180), ELM[1] + 2.4 * Math.sin(d * Math.PI / 180), d]);
  const ELFI = [40, 150, 270].map(d => [ELM[0] + 1.95 * Math.cos(d * Math.PI / 180), ELM[1] + 1.8 * Math.sin(d * Math.PI / 180)]);
  const ELPA = Array.from({ length: 30 }, (_, k) => { const a = k * 2.39996 + 1.1, r = 1.1 + 2.5 * Math.sqrt((k + .5) / 30); return [ELM[0] + r * Math.cos(a), ELM[1] + r * Math.sin(a) * .9, .75 + .35 * ((k * 7) % 5) / 4]; });
  const elimG = new THREE.Group(); g.add(elimG); elimG.visible = false;
  { const b = new GB(rng(6700)), rr = rng(6701);
    ELSP.forEach(([x, z], k) => { b.add(G.cyl6, '#4a9ac4', [x, hC(x, z) + .01, z], [.11 + .02 * (k % 3), .01, .1 + .02 * (k % 2)], [0, k, 0], .03); for (let q = 0; q < 5; q++) { const a = q * 1.26 + k; b.add(G.ico0, '#9a8e7c', [x + Math.cos(a) * .13, hC(x, z) + .012, z + Math.sin(a) * .12], [.028, .022, .028], [q, a, 0], .05); } });
    const m = new THREE.Mesh(b.build(), new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x1a4a62 })); m.frustumCulled = false; elimG.add(m); }
  { const b = new GB(rng(6702)), rr = rng(6703);
    for (let k = 0; k < 70; k++) { const a = rr() * TAU, r = .5 + 2.7 * Math.sqrt(rr()), x = ELM[0] + r * Math.cos(a), z = ELM[1] + r * Math.sin(a) * .9; if (ELSP.some(([sx, sz]) => Math.hypot(x - sx, z - sz) < .2)) continue; const y = hC(x, z);
      for (let q = 0; q < 3; q++) { const aa = q * 2.1 + rr(), h = .09 + .06 * rr(); b.add(G.cone5, ['#5f8a3a', '#6a9a44', '#7aa84c', '#557f36'][(k + q) % 4], [x + Math.cos(aa) * .02, y, z + Math.sin(aa) * .02], [.022, h, .022], [Math.sin(aa) * .3, 0, Math.cos(aa) * .3], .04); } }
    const m = new THREE.Mesh(b.build(), lam); m.frustumCulled = false; elimG.add(m); }
  const ELMT = ELTE.map(([x, z, d], i) => { const m = tentMesh(rng(6720 + i), ['#cdb48c', '#c2a67a', '#d4c29c', '#b8946a', '#d9c8a4', '#c2a67a'][i], .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = d * Math.PI / 180 + 1.57; m.castShadow = true; m.visible = false; ca.add(m); return m; });
  const ELFIRES = ELFI.map(([x, z], i) => mkFireP(x, z, [1.0, .9, 1.0][i], 6740 + 2 * i));
  ELPA.forEach(([x, z, s], k) => { palm(x, z, s, 6800 + k); occ[occ.length - 1].late = 52.0; });
