  // ---- Exodus 32 (32:1-34; the NRSV-CE verse numbers). Moses is long on the mountain (32:1); the people ask Aaron for a god to lead them (32:1); Aaron takes their gold earrings and makes a calf (32:2-4); "these are your gods, O Israel" (32:4); they rise early to revel (32:6);
  // the LORD tells Moses that the people have acted corruptly (32:7-10); Moses pleads: remember Abraham, Isaac and Israel (32:11-13); the LORD changes his mind about the disaster he threatened (32:14); Moses comes down with the two tablets (32:15), sees the calf and the dancing and throws the tablets down and breaks them (32:19);
  // he burns the calf and grinds it to powder (32:20); whoever is for the LORD, come to me; the Levites gather to him (32:26); about three thousand of the people fall that day (32:28); Moses goes back up to the LORD: forgive them, or blot me out of your book (32:30-32); the LORD: my angel shall go before you (32:34).
  // Cinematic interpretation (Scripture gives none of the pictures): the shape of the calf, the pedestal, the bowl and the glow of the melting gold, the ring dance, the fire on the calf, the fragments of the tablets, the three lights of the names, the light that goes ahead; no killing is shown and no body or face of God.
  const CALF = [8.6, 5.6], CAY = hC(CALF[0], CALF[1]);
  const nsm = x => Math.max(.001, x);
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };   // a mesh that goes into a group of its own
  const goldMat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x3a2606, flatShading: true });
  // ---------------- the pedestal and the calf (32:4): a young bull of gold on a stepped base of stone
  const calfG = new THREE.Group(); calfG.position.set(CALF[0], CAY - .02, CALF[1]); calfG.rotation.y = .55; calfG.visible = false; g.add(calfG);
  const pedM = mkG(8201, b => { b.box('#8c8068', [0, .045, 0], [.92, .09, .74], [0, 0, 0], .02); b.box('#a89a82', [0, .125, 0], [.66, .07, .52], [0, 0, 0], .02); b.box('#b8aa92', [0, .165, 0], [.5, .015, .38], [0, 0, 0], .01); }, true);
  calfG.add(pedM);
  const calfM = (() => { const b = new GB(rng(8210)), C = ['#e8b43a', '#f4cc50', '#d9a02a', '#f0c242'], bx = (c, p, s, r = [0, 0, 0]) => b.box(c, p, s, r, .05);
    bx(C[0], [0, .27, 0], [.17, .16, .40]); bx(C[1], [0, .35, .12], [.15, .07, .16]); bx(C[2], [0, .29, .26], [.11, .12, .09], [.5, 0, 0]); bx(C[3], [0, .30, .335], [.12, .11, .11]); bx(C[0], [0, .275, .40], [.09, .07, .06]);
    for (const sx of [-1, 1]) { bx(C[2], [sx * .058, .39, .32], [.022, .06, .022], [0, 0, -sx * .5]); bx(C[2], [sx * .08, .335, .31], [.045, .02, .035], [0, 0, sx * .3]); bx('#3a2a10', [sx * .052, .325, .385], [.014, .014, .01]); }
    for (const [x, z] of [[-.058, .14], [.058, .14], [-.058, -.15], [.058, -.15]]) { bx(C[2], [x, .085, z], [.046, .17, .046]); bx('#b0802a', [x, .012, z], [.052, .026, .056]); }
    bx(C[2], [0, .27, -.23], [.02, .14, .02], [.35, 0, 0]); bx(C[1], [0, .19, -.255], [.03, .035, .03]);
    const m = new THREE.Mesh(b.build(), goldMat); m.castShadow = true; m.receiveShadow = true; m.position.y = .172; return m; })();
  calfG.add(calfM);
  const calfGl = spriteGlow(CALF[0], CAY + .45, CALF[1], 1.2, '#ffd070', 0); calfGl.visible = false; g.add(calfGl);
  const calfFl = spriteGlow(CALF[0], CAY + .4, CALF[1], 1.9, '#fff0c0', 0); calfFl.visible = false; g.add(calfFl);
  const GLT = Array.from({ length: 7 }, (_, k) => { const a = k * 2.4 + .4, r = .13 + .05 * (k % 3), s = spriteGlow(CALF[0] + Math.cos(a) * r, CAY + .26 + .16 * ((k * 3) % 4) / 3, CALF[1] + Math.sin(a) * r, .14, '#fff2c0', 0); s.visible = false; g.add(s); return s; });
  // ---------------- the bowl of gold earrings (32:2-3) with the glow of the melting; rings fly from the people into it
  const bowlG = new THREE.Group(); bowlG.position.set(CALF[0], CAY - .01, CALF[1]); bowlG.visible = false; g.add(bowlG);
  bowlG.add(mkG(8230, b => { b.add(G.cyl6, '#8a5a30', [0, .035, 0], [.2, .05, .2], [0, 0, 0], .03); b.add(G.cyl6, '#a8703c', [0, .06, 0], [.215, .012, .215], [0, 0, 0], .02); }, true));
  const ringGeo = new THREE.TorusGeometry(.028, .0075, 5, 9), ringMat = new THREE.MeshLambertMaterial({ color: 0xe8b83a, emissive: 0x4a3008, flatShading: true });
  const NR = 48, heap = new THREE.InstancedMesh(ringGeo, ringMat, NR); heap.castShadow = true; heap.frustumCulled = false;
  { const R2 = rng(8240), o = new THREE.Object3D(); for (let k = 0; k < NR; k++) { const r = .14 * Math.sqrt(R2()), a = R2() * TAU; o.position.set(r * Math.cos(a), .07 + (1 - r / .14) * .06 + R2() * .02, r * Math.sin(a)); o.rotation.set(R2() * 3, R2() * 3, R2() * 3); o.scale.setScalar(.85 + .4 * R2()); o.updateMatrix(); heap.setMatrixAt(k, o.matrix); } }
  bowlG.add(heap);
  const heapGl = spriteGlow(CALF[0], CAY + .15, CALF[1], .5, '#ffcf70', 0); heapGl.visible = false; g.add(heapGl);
  const crFire = [0, 1, 2, 3].map(k => { const a = k * 1.57 + .5, s = spriteGlow(CALF[0] + Math.cos(a) * .14, CAY + .1, CALF[1] + Math.sin(a) * .14, .2, k % 2 ? '#ffb050' : '#ff8a38', 0); s.visible = false; g.add(s); return s; });
  const heapL = new THREE.PointLight(0xff9a48, 0, 2.6, 1.4); heapL.position.set(CALF[0], CAY + .3, CALF[1]); g.add(heapL);
  const RFL = Array.from({ length: 12 }, (_, k) => { const m = new THREE.Mesh(ringGeo, ringMat); m.visible = false; m.scale.setScalar(1.1); g.add(m); return m; });
  // ---------------- the fire on the calf (32:20), the powder and its dust
  const calfFire = Array.from({ length: 10 }, (_, k) => { const s = spriteGlow(CALF[0], CAY + .25, CALF[1], .4, ['#ff7a30', '#ffa040', '#ffd070', '#ff6a28', '#ff9038'][k % 5], 0); s.visible = false; g.add(s); return { s, a: k * 2.3, r: .1 + .12 * ((k * 5) % 7) / 7, h: .1 + .35 * ((k * 3) % 5) / 5, sz: .26 + .22 * ((k * 7) % 4) / 4 }; });
  const fireCL = new THREE.PointLight(0xff8a40, 0, 5.0, 1.2); fireCL.position.set(CALF[0], CAY + .5, CALF[1]); g.add(fireCL);
  const powderM = mkG(8260, b => { b.add(G.ico1, '#a8905a', [0, .04, 0], [.2, .06, .17], [0, .4, 0], .06); b.add(G.ico0, '#b8a064', [.07, .075, .02], [.08, .04, .07], [0, 1, 0], .06); b.add(G.ico0, '#9a8450', [-.08, .06, -.04], [.09, .035, .08], [0, 2, 0], .06); }, false);
  powderM.visible = false; powderM.position.set(CALF[0], CAY + .17, CALF[1]); g.add(powderM);
  const NDU = 70, duMat = new THREE.MeshBasicMaterial({ color: 0xcdb070, transparent: true, opacity: .6, depthWrite: false }), duM = new THREE.InstancedMesh(G.tet, duMat, NDU); duM.frustumCulled = false; duM.visible = false; g.add(duM);
  const DUS = Array.from({ length: NDU }, (_, k) => { const R2 = rng(8300 + k); return { a: R2() * TAU, r: .02 + .22 * R2(), s: .008 + .012 * R2(), v: .12 + .22 * R2(), ph: R2() * 6, dr: .05 + .22 * R2(), t0: R2() * 1.2 }; });
  const _ob = new THREE.Object3D();
  // ---------------- the two tablets of stone (32:15-16): the work of God; they glow with a row of light for each line; they are thrown down and break (32:19)
  const tabGrp = new THREE.Group(); g.add(tabGrp); tabGrp.visible = false;
  const tabSl = mkG(10120, b => { for (const sx of [-1, 1]) { b.box('#9a9286', [sx * .082, -.01, 0], [.14, .21, .02], [0, 0, 0], .008); b.add(G.ico0, '#a39b8e', [sx * .082, .095, 0], [.07, .045, .0108], [0, 0, 0], .006); b.box('#b8b0a2', [sx * .082, -.01, .0105], [.12, .19, .002], [0, 0, 0], .004); b.add(G.ico0, '#b8b0a2', [sx * .082, .095, .0105], [.058, .036, .0016], [0, 0, 0], .003); } }, true);
  tabGrp.add(tabSl);
  const tabRows = []; for (let r = 0; r < 7; r++) for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xffd36a, toneMapped: false })); m.visible = false; m.userData = { r, sx }; tabGrp.add(m); tabRows.push(m); }
  const tabGl = spriteGlow(0, 0, 0, .6, '#ffe2a8', 0); tabGl.visible = false; g.add(tabGl);
  const tabL = new THREE.PointLight(0xffe2a8, 0, 2.4, 1.4); g.add(tabL);
  const NFR = 11, FRG = Array.from({ length: NFR }, (_, k) => { const m = mkG(10200 + k, b => { b.add(G.ico0, k % 3 ? '#9a9286' : '#b0a898', [0, 0, 0], [.03 + .022 * ((k * 5) % 4) / 3, .016 + .012 * (k % 3), .026 + .018 * ((k * 3) % 4) / 3], [k, k * 1.7, 0], .06); }, true); m.visible = false; g.add(m);
    const R2 = rng(10300 + k), a = k * 2.1 + R2(); return { m, a, d: .1 + .32 * R2(), vh: .35 + .5 * R2(), spin: 3 + 6 * R2(), s: .8 + .8 * R2() }; });
  const LBT = Array.from({ length: 6 }, (_, k) => { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xffd36a, toneMapped: false, transparent: true, opacity: 1 })); m.visible = false; g.add(m); return m; });
  const impFl = spriteGlow(0, 0, 0, 1.1, '#fff0c8', 0); impFl.visible = false; g.add(impFl);
  const impDu = [0, 1, 2, 3].map(k => { const s = spriteGlow(0, 0, 0, .4, '#c8b898', 0); s.visible = false; g.add(s); return s; });
  // ---------------- the three names (32:13): three lights over Moses, one for each name
  const triGl = [-1, 0, 1].map((k, q) => { const s = spriteGlow(LEDP[0] + .26 * k, LEDY + .86 + (k ? .0 : .16), LEDP[1] - .08, .3, '#ffe2a8', 0); s.visible = false; g.add(s); const c = spriteGlow(LEDP[0] + .26 * k, LEDY + .86 + (k ? .0 : .16), LEDP[1] - .08, .1, '#ffffff', 0); c.visible = false; g.add(c); return [s, c]; });
  // ---------------- the light that goes before the people (32:34): no figure, only light
  const ANG = [[6.4, 5.2], [8.0, 5.3], [10.0, 5.45], [13.0, 5.6]];
  const angG = spriteGlow(0, 0, 0, 1.0, '#ffd890', 0); angG.visible = false; g.add(angG);
  const angC = spriteGlow(0, 0, 0, .38, '#fff6d8', 0); angC.visible = false; g.add(angC);
  const angR = [0, 1, 2, 3].map(k => { const s = spriteGlow(0, 0, 0, .3, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const angL = new THREE.PointLight(0xffd890, 0, 4.0, 1.2); g.add(angL);
  const angPos = (t, o) => {   // where the light is at time t: from the ledge to the foot of the mountain (56.9-58.7), then east along the open ground (58.7-62.9)
    const u1 = smooth(56.85, 58.7, t), e = Math.max(0, t - 58.7);
    if (t < 58.7) { o.x = lerp(LEDP[0], 6.4, u1); o.z = lerp(LEDP[1], 5.2, u1); o.y = lerp(LEDY + .95, hC(6.4, 5.2) + .85, u1) + .05 * Math.sin(t * 3); }
    else { const x = 6.4 + 1.55 * e; let z = 5.2 + .2 * smooth(0, 2, e); o.x = x; o.z = z; o.y = hC(x, z) + .8 + .06 * Math.sin(t * 3); }
    return o; };
  const ANGV = { x: 0, y: 0, z: 0 };
  // the cloud and the fire of the mountain: calm (the glory of the LORD, 24:17), darker and hotter when the LORD speaks of anger (32:10)
  const KF = t => .3 + .35 * ON(t, 17.3, 18.5, 21.4, 22.6) + .3 * ON(t, 55.5, 56.0, 58.4, 59.2);   // (the glows over the summit: additive, so kept low or they turn the far peaks yellow)
  const KFL = t => .3 + 1.1 * ON(t, 17.3, 18.5, 21.4, 22.6) + .3 * ON(t, 55.5, 56.0, 58.4, 59.2);   // (the light the cloud throws on the ledge)
  const KD = t => .9 * ON(t, 15.9, 17.1, 21.5, 23.2);
  const CBL = []; let cblDone = false;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo82 = t => {
    stMo.visible = false;                                           // (no staff in this episode)
    const fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
    // the cloud blobs darken with the anger of the LORD (32:10) and are light again when he changes his mind (32:14)
    if (!cblDone) { cblDone = true; for (const o of [...CAPB, ...DECK, ...SMK, ...WRAP]) CBL.push([o.m.material, o.m.material.color.clone()]); }
    { const dk = 1 - .5 * ON(t, 15.9, 17.1, 21.5, 23.2); for (const [mt, c0] of CBL) mt.color.copy(c0).multiplyScalar(dk); }
    // ---- the bowl of earrings (7.3-9.3): rings fly in from the people, the gold glows and melts
    { const on = t >= 7.25 && t < 9.3; bowlG.visible = on; heap.visible = on;
      const heat = smooth(7.9, 9.2, t), k = on ? 1 : 0;
      heapGl.visible = on && heat > .02; heapGl.material.opacity = .85 * heat * (.9 + .1 * Math.sin(t * 17)); heapGl.scale.setScalar(.3 + .7 * heat); heapGl.position.set(CALF[0], CAY + .13, CALF[1]);
      crFire.forEach((s, q) => { s.visible = on && heat > .05; s.material.opacity = .75 * heat * (.8 + .2 * Math.sin(t * (9 + q * 2.1) + q)); s.position.y = CAY + .1 + .08 * (.5 + .5 * Math.sin(t * 7 + q * 1.7)); s.scale.setScalar(.2 + .12 * heat); });
      heapL.intensity = on ? 1.6 * heat * fl : 0;
      ringMat.emissive.setRGB(.29 + .55 * heat, .19 + .22 * heat, .03 + .02 * heat);
      RFL.forEach((m, q) => { const t0 = 7.4 + .14 * q, u = (t - t0) / .55, ok = u > 0 && u < 1; m.visible = ok; if (!ok) return; const a = -.3 + .35 * q, r0 = 1.35 + .55 * (q % 3), x0 = CALF[0] + Math.cos(a) * r0, z0 = CALF[1] + Math.sin(a) * r0, e = u * u * (3 - 2 * u);
        m.position.set(lerp(x0, CALF[0], e), lerp(hC(x0, z0) + .42, CAY + .12, e) + .3 * Math.sin(Math.PI * u), lerp(z0, CALF[1], e)); m.rotation.set(u * 9, u * 7, 0); }); }
    // ---- the calf (9.3-): it appears in a flash, stands on the pedestal and glints; the fire (37.75-40.5) and the powder (39.2-)
    { const on = t >= 9.3; calfG.visible = on; const u = nsm(smooth(9.3, 9.95, t)), heat = smooth(37.8, 38.7, t), melt = smooth(38.9, 39.7, t), gone = t >= 39.75;
      calfM.visible = on && !gone; calfM.scale.set(u * (1 + .2 * melt), Math.max(.001, u * (1 - .85 * melt)), u * (1 + .2 * melt));
      goldMat.emissive.setRGB(.23 + .6 * heat, .15 + .1 * heat - .08 * melt, .02);
      const fl2 = ON(t, 9.28, 9.4, 9.45, 9.95);
      calfFl.visible = on && fl2 > .01; calfFl.material.opacity = .9 * fl2; calfFl.position.set(CALF[0], CAY + .4, CALF[1]); calfFl.scale.setScalar(1.2 + 1.2 * (1 - fl2));
      const gk = on && t < 39.2 ? (.5 + .4 * smooth(9.3, 10.0, t)) * (1 - heat * .4) : 0; calfGl.visible = gk > .01; calfGl.material.opacity = .5 * gk * (.92 + .08 * Math.sin(t * 5.1)); calfGl.position.set(CALF[0], CAY + .42, CALF[1]); calfGl.scale.setScalar(1.1 + .2 * heat);
      GLT.forEach((s, q) => { const a = on && !gone ? Math.pow(Math.max(0, Math.sin(t * (3.1 + .7 * q) + q * 1.9)), 6) * .9 : 0; s.visible = a > .02; s.material.opacity = a; });
      // the fire
      const kfi = ON(t, 37.7, 38.1, 40.5, 41.7), fr = .9 + .1 * Math.sin(t * 13.3);
      calfFire.forEach((o, q) => { const b = .55 + .45 * Math.sin(t * (8 + q * 1.3) + q * 2); o.s.visible = kfi > .02; o.s.material.opacity = .85 * kfi * b; o.s.position.set(CALF[0] + Math.cos(o.a + t * .5) * o.r, CAY + .2 + o.h * (.7 + .5 * b) * (1 - .35 * melt), CALF[1] + Math.sin(o.a + t * .5) * o.r); o.s.scale.setScalar(o.sz * (.8 + .4 * b) * (1 + .3 * kfi)); });
      fireCL.intensity = 3.2 * kfi * fr + .5 * ON(t, 41.0, 41.7, 47.0, 49.0);
      powderM.visible = t >= 39.15; powderM.scale.set(nsm(smooth(39.15, 40.1, t)), nsm(smooth(39.4, 40.4, t)), nsm(smooth(39.15, 40.1, t)));
      // the dust of the powder drifts away on the wind (39.2-48)
      const dk = ON(t, 39.2, 39.8, 46.5, 49.5); duM.visible = dk > .01; duMat.opacity = .6 * dk;
      if (duM.visible) DUS.forEach((d, q) => { const s0 = Math.max(0, t - 39.2 - d.t0); const a = d.a + s0 * .8; _ob.position.set(CALF[0] + Math.cos(a) * (d.r + d.dr * s0 * .5) + .35 * s0 * .5, CAY + .2 + d.v * s0 * .9 + .04 * Math.sin(t * 3 + d.ph), CALF[1] + Math.sin(a) * (d.r + d.dr * s0 * .5)); _ob.rotation.set(t * 2 + d.ph, t * 1.7, 0); _ob.scale.setScalar(d.s * (s0 > 0 ? 1 : .01)); _ob.updateMatrix(); duM.setMatrixAt(q, _ob.matrix); });
      if (duM.visible) duM.instanceMatrix.needsUpdate = true; }
    // ---- the three names: Abraham 23.99, Isaac 24.94, Israel 25.65
    [23.95, 24.9, 25.6].forEach((ts, q) => { const a = ON(t, ts, ts + .35, 26.2, 26.9), v = a > .01; triGl[q][0].visible = triGl[q][1].visible = v; triGl[q][0].material.opacity = .85 * a * (.9 + .1 * Math.sin(t * 6 + q)); triGl[q][1].material.opacity = .95 * a; });
    // ---- the light that goes before them (56.8-)
    { const a = ON(t, 56.75, 57.35, 70, 71), v = a > .01; angG.visible = angC.visible = v; angR.forEach(s => { s.visible = v; });
      if (v) { angPos(t, ANGV); const pu = 1 + .06 * Math.sin(t * 7); angG.position.set(ANGV.x, ANGV.y, ANGV.z); angC.position.set(ANGV.x, ANGV.y, ANGV.z); angG.material.opacity = .85 * a; angC.material.opacity = a; angG.scale.setScalar(1.0 * pu); angC.scale.setScalar(.38 * pu);
        angR.forEach((s, q) => { const ph = t * 1.4 + q * 1.57; s.position.set(ANGV.x - .3 * Math.cos(ph) * (q % 2 ? 1 : -1) - .15 * (q + 1), ANGV.y + .12 * Math.sin(ph * 1.3), ANGV.z + .18 * Math.sin(ph)); s.material.opacity = .45 * a * (.6 + .4 * Math.sin(ph * 2)); s.scale.setScalar(.22 + .08 * q); });
        angL.position.set(ANGV.x, ANGV.y + .2, ANGV.z); angL.intensity = 2.2 * a; } else angL.intensity = 0; }
  };
