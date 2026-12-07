  // ---- Exodus 33 (33:1-23; the NRSV-CE verse numbers). The LORD tells Moses to go on to the promised land, but he will not go with them, for they are a stiff-necked people (33:1-3); the people mourn and no one wears ornaments (33:4-6);
  // Moses pitches the tent of meeting outside the camp (33:7); the people stand at their tent doors and watch him go in (33:8); the pillar of cloud comes down at the entrance and the LORD speaks to Moses face to face, as one speaks to a friend (33:9-11);
  // Moses prays: show me your ways, remember that this people is yours (33:12-13); the LORD answers: my presence will go with you and I will give you rest (33:14); Moses: if your presence does not go with us, do not make us go up from here (33:15-16);
  // show me your glory: you cannot see my face, but you will see my back (33:18-23).
  // Cinematic interpretation (Scripture gives none of the pictures): the shape and cloth of the tent, the column of cloud and its light, the cloth with the laid-down ornaments, the cleft of the rock with the veil of light, the light that passes by; no figure and no face of God.
  const nsm = x => Math.max(.001, x);
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };   // a mesh that goes into a group of its own
  // ---------------- the places: the tent of meeting stands outside the camp (33:7), its door toward the camp; the cloud stands at its door (33:9); Moses stands before the cloud (33:11)
  const TM = [10.6, 6.4], TMR = faceTo(TM, CAMP), TMD = [Math.sin(TMR), Math.cos(TMR)], atD = k => [TM[0] + k * TMD[0], TM[1] + k * TMD[1]];
  const TDR = atD(.85), PIL = atD(1.15), MSP = atD(1.8), ORN = [4.2, 9.3];
  // ---------------- the tent of meeting (33:7): a larger tent of dark goat-hair cloth, with a rug at its door; it is pitched (it rises) while Moses stands before it
  const tmG = new THREE.Group(); tmG.position.set(TM[0], hC(TM[0], TM[1]) - .02, TM[1]); tmG.rotation.y = TMR; tmG.visible = false; g.add(tmG);
  tmG.add(tentMesh(rng(8301), '#7a6350', 1.0));
  tmG.add(mkG(8302, b => { b.box('#8a4a3a', [0, .012, 1.12], [.7, .014, .5], [0, 0, 0], .004); b.box('#d8c9a0', [0, .02, 1.12], [.5, .006, .3], [0, 0, 0], .002); for (const sx of [-1, 1]) { b.box('#5a3a20', [sx * .98, .07, .86], [.03, .15, .03], [0, 0, 0], .004); b.box('#5a3a20', [sx * .98, .07, -.86], [.03, .15, .03], [0, 0, 0], .004); } }, false));
  const tmGl = spriteGlow(TDR[0], hC(TDR[0], TDR[1]) + .26, TDR[1], .62, '#ffd890', 0); tmGl.visible = false; g.add(tmGl);
  // ---------------- the pillar of cloud (33:9-10): a column of soft cloud with a light inside; it comes down from the sky at the door and stands there
  const PH = 2.3, NPL = 16;
  const PLB = Array.from({ length: NPL }, (_, k) => { const r = rng(8350 + k); return { m: mkBl(['#f6ecda', '#eedfc4', '#faf0e0', '#e6d6bc'][k % 4], .82), k, ph: r() * 6, w: .85 + .3 * r(), a: r() * TAU }; });
  const pilGls = [[.3, 1.5, '#ffd8a8'], [1.0, 2.0, '#ffe4c4'], [1.9, 1.3, '#ffe4c4']].map(([hh, sz, c]) => { const s = spriteGlow(PIL[0], hC(PIL[0], PIL[1]) + hh, PIL[1], sz, c, 0); s.visible = false; g.add(s); return s; });
  const pilL = new THREE.PointLight(0xffd890, 0, 4.2, 1.3); pilL.position.set(PIL[0], hC(PIL[0], PIL[1]) + .9, PIL[1]); g.add(pilL);
  // ---------------- the cloth with the ornaments that the people lay down (33:4-6): a linen cloth, a heap of gold rings and coloured beads, rings that are put on it
  const ornG = new THREE.Group(); ornG.position.set(ORN[0], hC(ORN[0], ORN[1]) - .005, ORN[1]); ornG.visible = false; g.add(ornG);
  ornG.add(mkG(8401, b => { b.box('#e8dcc0', [0, .008, 0], [.62, .016, .46], [0, .3, 0], .003); b.box('#a8564a', [0, .0165, 0], [.62, .003, .05], [0, .3, 0], .001); b.box('#4a7a8a', [0, .0166, .11], [.62, .003, .035], [0, .3, 0], .001); }, false));
  const ringGeo = new THREE.TorusGeometry(.03, .008, 5, 9), ringMat = new THREE.MeshLambertMaterial({ color: 0xe8b83a, emissive: 0x4a3008, flatShading: true });
  const NR = 46, heap = new THREE.InstancedMesh(ringGeo, ringMat, NR); heap.castShadow = true; heap.frustumCulled = false;
  { const R2 = rng(8410), o = new THREE.Object3D(); for (let k = 0; k < NR; k++) { const r = .2 * Math.sqrt(R2()), a = R2() * TAU; o.position.set(r * Math.cos(a), .03 + (1 - r / .2) * .06 + R2() * .02, r * Math.sin(a)); o.rotation.set(R2() * 3, R2() * 3, R2() * 3); o.scale.setScalar(.85 + .4 * R2()); o.updateMatrix(); heap.setMatrixAt(k, o.matrix); } }
  ornG.add(heap);
  const NBD = 20, beads = new THREE.InstancedMesh(G.ico0, new THREE.MeshLambertMaterial({ color: 0xffffff, flatShading: true }), NBD); beads.frustumCulled = false;
  { const R2 = rng(8420), o = new THREE.Object3D(), C = ['#4a9a8a', '#a8564a', '#d8b048', '#6a7aa8', '#c9553c']; for (let k = 0; k < NBD; k++) { const r = .24 * Math.sqrt(R2()), a = R2() * TAU; o.position.set(r * Math.cos(a), .028 + (1 - r / .24) * .035, r * Math.sin(a)); o.scale.setScalar(.014 + .008 * R2()); o.rotation.set(R2() * 3, R2() * 3, 0); o.updateMatrix(); beads.setMatrixAt(k, o.matrix); beads.setColorAt(k, new THREE.Color(C[k % 5])); } }
  ornG.add(beads);
  const RF3 = Array.from({ length: 10 }, (_, k) => { const m = new THREE.Mesh(ringGeo, ringMat); m.visible = false; m.scale.setScalar(1.1); g.add(m); return m; });
  // ---------------- the cleft of the rock (33:22): two slabs and a back wall with a lintel on the ledge where Moses stands; the veil of light that covers him (the hand of the LORD) and the glory that passes by (33:22-23)
  const cleftG = new THREE.Group(); cleftG.visible = false; g.add(cleftG);
  const cleftW = new THREE.Group(); cleftW.visible = false; g.add(cleftW);          // the west wall and the roof stone: gone when the hand is taken away (33:23)
  { const x0 = LEDP[0], z0 = LEDP[1], y0 = hC(x0, z0) - .03;
    cleftG.add(mkG(8430, b => { b.add(G.ico1, '#8e7e68', [x0 + .56, y0 + .42, z0 - .08], [.26, .52, .42], [0, .4, 0], .04); b.add(G.ico1, '#7e6e5a', [x0 + .1, y0 + .5, z0 - .6], [.64, .62, .3], [0, .1, 0], .04); b.add(G.ico1, '#9a8a72', [x0 + .64, y0 + .12, z0 + .3], [.2, .16, .22], [1, 2, 0], .03); }, true));
    cleftW.add(mkG(8431, b => { b.add(G.ico1, '#86765f', [x0 - .54, y0 + .46, z0 + .02], [.28, .56, .44], [0, -.3, 0], .04); b.add(G.ico1, '#a09078', [x0 + .02, y0 + 1.2, z0 - .22], [.62, .16, .48], [0, .2, 0], .03); }, true)); }
  const VL = Array.from({ length: 9 }, (_, k) => { const r = rng(8440 + k); return { m: mkBl('#f2dcc8', .45), k, ph: r() * 6, a: r() * TAU }; });
  const glG = spriteGlow(LEDP[0] + .2, hC(LEDP[0], LEDP[1]) + .7, LEDP[1] - .3, 1.7, '#ffc890', 0); glG.visible = false; g.add(glG);
  // ---------------- the light that passes by (33:22-23): no figure, only light; it goes away along the slope and over the plain
  const PS0 = [LEDP[0] + .65, hC(LEDP[0], LEDP[1]) + .6, LEDP[1] + .2], PS1 = [8.6, 1.5, 2.7], PS2 = [13.6, 2.0, 6.8];
  const bez = (u, a, b2, c) => a + 2 * u * (b2 - a) + u * u * (a + c - 2 * b2) - 0 * u;
  const pasG = spriteGlow(0, 0, 0, 1.0, '#ffc888', 0); pasG.visible = false; g.add(pasG);
  const pasC = spriteGlow(0, 0, 0, .38, '#fff6d8', 0); pasC.visible = false; g.add(pasC);
  const pasR = [0, 1, 2, 3].map(k => { const s = spriteGlow(0, 0, 0, .3, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const pasL = new THREE.PointLight(0xffd890, 0, 4.0, 1.2); g.add(pasL);
  const pasAt = (t, o) => { const e = clamp((t - 57.1) / 5.8), u = e * e * (3 - 2 * e) * .55 + e * .45; o.x = bez(u, PS0[0], PS1[0], PS2[0]); o.z = bez(u, PS0[2], PS1[2], PS2[2]); o.y = Math.max(hC(o.x, o.z) + .55, bez(u, PS0[1], PS1[1], PS2[1])); return o; };
  const PASV = { x: 0, y: 0, z: 0 };
  // the cloud and the fire of the mountain: calm (the glory of the LORD, 24:17), a little darker at the words about a stiff-necked people (33:3), brighter when the glory is asked for and passes (33:18-22)
  const KF = t => .3 + .1 * ON(t, 5.2, 6.2, 7.4, 8.6) + .06 * ON(t, 53.4, 54.4, 58.0, 59.6);   // (the glows over the summit: additive, so kept low or they turn the far peaks yellow)
  const KFL = t => .3 + .15 * ON(t, 5.2, 6.2, 7.4, 8.6) + .4 * ON(t, 54.4, 55.4, 58.0, 59.6);   // (the light the cloud throws on the ledge)
  const KD = t => .45 * ON(t, 5.0, 6.0, 7.6, 8.8);
  const CBL = []; let cblDone = false;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo83 = t => {
    stMo.visible = false;                                           // (no staff in this episode)
    const fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
    if (!cblDone) { cblDone = true; for (const o of [...CAPB, ...DECK, ...SMK, ...WRAP]) CBL.push([o.m.material, o.m.material.color.clone()]); }
    { const dk = 1 - .4 * ON(t, 5.0, 6.0, 7.6, 8.8); for (const [mt, c0] of CBL) mt.color.copy(c0).multiplyScalar(dk); }
    // ---- the tent of meeting is pitched (15.5-17.4)
    { const u = smooth(15.5, 17.4, t), on = t >= 15.45; tmG.visible = on; tmG.scale.setScalar(nsm(u * (1 + .07 * Math.sin(Math.PI * u))));
      const dg = ON(t, 24.3, 25.2, 52.0, 53.0); tmGl.visible = dg > .01; tmGl.material.opacity = .55 * dg * fl; }
    // ---- the pillar of cloud comes down at the door (20.9-22.9) and stands there; it is brighter when the LORD answers (39-42) and when Moses asks (46-50)
    { const u = smooth(20.9, 22.9, t), a = ON(t, 20.8, 21.4, 51.0, 52.3), v = a > .01, glow = 1 + .3 * ON(t, 38.7, 39.7, 41.2, 42.8) + .12 * ON(t, 46.4, 47.4, 50.4, 51.4), gy = hC(PIL[0], PIL[1]);
      PLB.forEach(o => { const q = o.k / (NPL - 1); o.m.visible = v; if (!v) return; const yy = gy + .1 + q * PH * (.55 + .45 * u) + (1 - u) * (3.6 + 1.2 * q), rr = .3 * (1 - .22 * q) * o.w;
        o.m.position.set(PIL[0] + .05 * Math.sin(t * .8 + o.ph), yy, PIL[1] + .05 * Math.cos(t * .7 + o.ph)); o.m.scale.set(rr * (1 + .06 * Math.sin(t * 1.3 + o.ph)), .26 + .06 * o.w, rr);
        o.m.material.opacity = .82 * a; o.m.material.emissive.setRGB(.13 * glow * fl, .1 * glow * fl, .08 * glow * fl); });
      pilGls.forEach((s, q) => { s.visible = v; s.material.opacity = [.18, .11, .08][q] * a * glow * (.92 + .08 * Math.sin(t * 6 + q)); s.position.y = gy + [.3, 1.0, 1.9][q] * (.55 + .45 * u) + (1 - u) * 3.6; });
      pilL.intensity = .95 * a * glow * fl * (.4 + .6 * u); }
    // ---- the cloth with the ornaments (9.0-62.9): rings are put on it while the people mourn (11.6-14.6)
    { const on = t >= 9.0 && t < 15.4; ornG.visible = on; heap.count = Math.floor(16 + 30 * smooth(11.8, 14.6, t)); beads.visible = on;
      RF3.forEach((m, q) => { const t0 = 11.5 + .32 * q, u = (t - t0) / .6, ok = on && u > 0 && u < 1; m.visible = ok; if (!ok) return; const a = q * 1.9 + .5, r0 = .75 + .12 * (q % 3), x0 = ORN[0] + Math.cos(a) * r0, z0 = ORN[1] + Math.sin(a) * r0 * .8, e = u * u * (3 - 2 * u);
        m.position.set(lerp(x0, ORN[0], e), lerp(hC(x0, z0) + .38, hC(ORN[0], ORN[1]) + .06, e) + .16 * Math.sin(Math.PI * u), lerp(z0, ORN[1], e)); m.rotation.set(u * 7, u * 5, 0); }); }
    // ---- the cleft of the rock (from the cut at 52.4); the veil of light that covers Moses (55.6-58.0); the glory that passes by (57.1-62.9)
    { cleftG.visible = t >= 52.3; cleftW.visible = t >= 52.3 && t < 57.99;
      const vk = ON(t, 55.5, 56.3, 57.6, 58.6), vy = hC(LEDP[0], LEDP[1]);
      VL.forEach(o => { const q = o.k / (VL.length - 1), lift = smooth(57.6, 58.8, t), a = o.a; o.m.visible = vk > .01; o.m.position.set(LEDP[0] + .04 + .34 * Math.cos(a) * (.4 + .6 * q) + .05 * Math.sin(t * .9 + o.ph) + .6 * lift, vy + .96 + .1 * Math.sin(o.ph) + .5 * lift, LEDP[1] - .12 - .2 * Math.abs(Math.sin(a)) * (.4 + .6 * q) + .04 * Math.cos(t * .8 + o.ph)); o.m.scale.set(.2 + .05 * (o.k % 3), .13 + .03 * (o.k % 2), .2); o.m.material.opacity = .4 * vk; o.m.material.emissive.setRGB(.2 * vk, .15 * vk, .11 * vk); });
      const gk = ON(t, 55.3, 56.3, 57.3, 58.3); glG.visible = gk > .01; glG.material.opacity = .2 * gk * (.93 + .07 * Math.sin(t * 7)); glG.position.set(LEDP[0] + .2, vy + .7, LEDP[1] - .3);
      const a = ON(t, 57.0, 57.5, 62.0, 62.9), v = a > .01; pasG.visible = pasC.visible = v; pasR.forEach(s => { s.visible = v; });
      if (v) { pasAt(t, PASV); const e = clamp((t - 57.1) / 5.8), pu = 1 + .06 * Math.sin(t * 7), sz = lerp(1.15, .55, e);
        pasG.position.set(PASV.x, PASV.y, PASV.z); pasC.position.set(PASV.x, PASV.y, PASV.z); pasG.material.opacity = .6 * a; pasC.material.opacity = a; pasG.scale.setScalar(sz * pu); pasC.scale.setScalar(sz * .38 * pu);
        pasR.forEach((s, q) => { const ph = t * 1.4 + q * 1.57, ee = clamp(e - .04 * (q + 1)); pasAt(t - .25 * (q + 1), _tmpv); s.position.set(_tmpv.x + .12 * Math.sin(ph), _tmpv.y + .1 * Math.sin(ph * 1.3), _tmpv.z + .12 * Math.cos(ph)); s.material.opacity = .45 * a * (.6 + .4 * Math.sin(ph * 2)); s.scale.setScalar((.2 + .06 * q) * (.6 + .4 * (1 - e))); });
        pasL.position.set(PASV.x, PASV.y + .15, PASV.z); pasL.intensity = 2.4 * a * (1 - .6 * e); } else pasL.intensity = 0; }
  };
  const _tmpv = { x: 0, y: 0, z: 0 };
