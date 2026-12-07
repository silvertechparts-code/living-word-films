  // ---- Exodus 34 (34:1-35; the NRSV-CE verse numbers). The LORD tells Moses to cut two tablets of stone like the first and to come up Mount Sinai alone in the morning (34:1-3); Moses cuts them, rises early and goes up with them (34:4);
  // the LORD comes down in a cloud, stands with him and passes before him (34:5-6); he proclaims his name: a God merciful and gracious, slow to anger and abounding in love and fidelity; forgiving wickedness, rebellion and sin, yet not declaring the guilty guiltless (34:6-7);
  // Moses bows to the ground and prays: go with us, though this is a stiff-necked people; pardon our wickedness and sin and take us as your own (34:8-9); the LORD: I will make a covenant; before all your people I will perform wonders that have not been done in all the earth (34:10);
  // Moses is there forty days and forty nights and the words of the covenant are written on the tablets (34:28); when he comes down, the skin of his face shines, he does not know it, and the people are afraid to come near (34:29-30).
  // Cinematic interpretation (Scripture gives none of the pictures): the quarry and the chips of stone, the column of cloud that comes down and passes by, the light over the camp, the lines of light on the tablets, the radiance of the face; no figure and no face of God, and no one is shown writing (the text does not make the writer certain).
  const nsm = x => Math.max(.001, x);
  const mkM = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  const mkG = (sd, f, cast = true) => { const m = mkM(sd, f, cast); g.remove(m); m.visible = true; return m; };   // a mesh that goes into a group of its own
  // ---------------- the places: the quarry at the foot of the mountain (the tablets are cut), the ledge (the LORD stands with Moses), the camp below
  const QRY = [4.9, 4.7], QTP = [QRY[0] + .38, QRY[1] + .02];                                   // Moses at the stone, the tablets before him
  const TBP = [LEDP[0] - .34, LEDP[1] + .24];                                                  // the tablets stand on the ledge while the words are written
  const PILP = [LEDP[0] + 1.0, LEDP[1] + .15], PWC = [LEDP[0] - .95, LEDP[1] + .1];              // the column of cloud comes down on the east side and passes before Moses to the west side
  // the words of the LORD: the voice is only light (the summit glows while he speaks)
  const VW = [[0.45, 7.0], [13.9, 22.0], [23.0, 28.7], [38.4, 44.5]];
  const VOXK = t => { let k = 0; for (const [a, b] of VW) k = Math.max(k, ON(t, a - .15, a + .3, b - .25, b + .5)); return k; };
  // ---------------- the mallet (34:1, he cuts the tablets): a short wooden handle with a stone head, held in the right hand
  const mal = mkM(8501, b => { b.box('#6a4a2a', [0, -.04, 0], [.014, .2, .014], [0, 0, 0], .004); b.box('#8e8678', [0, .08, 0], [.06, .04, .04], [0, 0, 0], .005); }, true);
  const HAM = t => { if (t < 2.4 || t > 4.78) return 0; const u = ((t - 2.4) / .36) % 1; return (u < .7 ? smooth(0, .7, u) : 1 - smooth(.7, .97, u)) * smooth(2.4, 2.7, t) * (1 - smooth(4.5, 4.78, t)); };
  const HAMX = t => -.3 - 1.55 * HAM(t);                                                       // the rotation of the right arm about its shoulder
  // ---------------- the two tablets of stone (34:1, 34:4): cut like the first ones; they are blank until the words are written (34:28)
  const tabGrp = new THREE.Group(); g.add(tabGrp); tabGrp.visible = false;
  tabGrp.add(mkG(10120, b => { for (const sx of [-1, 1]) { b.box('#9a9286', [sx * .082, -.01, 0], [.14, .21, .02], [0, 0, 0], .008); b.add(G.ico0, '#a39b8e', [sx * .082, .095, 0], [.07, .045, .0108], [0, 0, 0], .006); b.box('#b8b0a2', [sx * .082, -.01, .0105], [.12, .19, .002], [0, 0, 0], .004); b.add(G.ico0, '#b8b0a2', [sx * .082, .095, .0105], [.058, .036, .0016], [0, 0, 0], .003); } }, true));
  const tabRows = []; for (let r = 0; r < 7; r++) for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xffd36a, toneMapped: false, transparent: true, opacity: 0 })); m.visible = false; m.userData = { r, sx, i: r * 2 + (sx > 0 ? 1 : 0) }; tabGrp.add(m); tabRows.push(m); }
  const tabGl = spriteGlow(0, 0, 0, .6, '#ffe2a8', 0); tabGl.visible = false; g.add(tabGl);
  const tabL = new THREE.PointLight(0xffe2a8, 0, 2.6, 1.4); g.add(tabL);
  // ---------------- the chips of stone and the dust at the quarry
  const chips = Array.from({ length: 8 }, (_, k) => { const m = new THREE.Mesh(G.tet, new THREE.MeshBasicMaterial({ color: 0xe4d8bc, toneMapped: false })); m.visible = false; m.scale.setScalar(.014 + .007 * (k % 3)); g.add(m); return m; });
  const qDu = [0, 1, 2].map(k => { const s = spriteGlow(0, 0, 0, .2, '#d8c8a8', 0); s.visible = false; g.add(s); return s; });
  // ---------------- the column of cloud (34:5): it comes down at the ledge, stands with Moses and passes before him; a light is inside it
  const PH = 2.0, NPL = 16;
  const PLB = Array.from({ length: NPL }, (_, k) => { const r = rng(8450 + k); return { m: mkBl(['#f6ecda', '#eedfc4', '#faf0e0', '#e6d6bc'][k % 4], .82), k, ph: r() * 6, w: .85 + .3 * r(), a: r() * TAU }; });
  const pilGls = [[.3, 1.5, '#ffd8a8'], [1.0, 2.0, '#ffe4c4'], [1.9, 1.3, '#ffe4c4']].map(([hh, sz, c]) => { const s = spriteGlow(0, 0, 0, sz, c, 0); s.visible = false; g.add(s); return s; });
  const pilL = new THREE.PointLight(0xffd890, 0, 4.2, 1.3); g.add(pilL);
  const pcAt = t => { const e = smooth(11.5, 13.7, t); return [lerp(PILP[0], PWC[0], e), lerp(PILP[1], PWC[1], e) - .65 * Math.sin(Math.PI * e)]; };
  // two pulses of light at the column while the name is spoken twice (34:6: the LORD, the LORD)
  const namG = spriteGlow(0, 0, 0, 1.2, '#fff0c8', 0); namG.visible = false; g.add(namG);
  // ---------------- the light over the camp (34:6: gracious and merciful; 34:10: wonders): warm light that spreads over the tents
  const CGD = [[0, 0, 2.4], [1.7, .5, 1.9], [-1.6, .3, 1.9], [.5, 1.5, 1.7], [.3, -1.2, 1.7]];
  const CG = CGD.map(([dx, dz, sz]) => { const s = spriteGlow(CAMP[0] + dx, hC(CAMP[0] + dx, CAMP[1] + dz) + 1.1, CAMP[1] + dz, sz, '#ffd8a0', 0); s.visible = false; g.add(s); return s; });
  const campLt = new THREE.PointLight(0xffd890, 0, 7.5, 1.2); campLt.position.set(CAMP[0] + .3, hC(CAMP[0], CAMP[1]) + 1.8, CAMP[1] - .3); g.add(campLt);
  const campK = t => .85 * ON(t, 16.6, 17.4, 23.4, 24.4) + .4 * ON(t, 34.7, 35.4, 38.2, 39.0) + 1.0 * ON(t, 40.8, 41.6, 45.2, 46.2);
  // ---------------- the radiance of Moses' face (34:29-30): a soft light round the head and a light on what is near
  const radG = spriteGlow(0, 0, 0, .8, '#ffe6b0', 0); radG.visible = false; g.add(radG);
  const radC = spriteGlow(0, 0, 0, .3, '#fff8e0', 0); radC.visible = false; g.add(radC);
  const radL = new THREE.PointLight(0xffe2a0, 0, 2.8, 1.3); g.add(radL);
  // the cloud and the fire of the mountain: calm (the glory of the LORD, 24:17), darker at the words about guilt (34:7), brighter while the LORD speaks
  const KF = t => .3 + .1 * VOXK(t);   // (the glows over the summit: additive, so kept low or they turn the far peaks yellow)
  const KFL = t => .3 + .3 * VOXK(t);   // (the light the cloud throws on the ledge)
  const KD = t => .45 * ON(t, 25.8, 26.4, 28.9, 29.8);
  const CBL = []; let cblDone = false;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo84 = t => {
    stMo.visible = false;                                           // (no staff in this episode)
    const fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
    if (!cblDone) { cblDone = true; for (const o of [...CAPB, ...DECK, ...SMK, ...WRAP]) CBL.push([o.m.material, o.m.material.color.clone()]); }
    { const dk = 1 - .4 * ON(t, 25.8, 26.4, 28.9, 29.8); for (const [mt, c0] of CBL) mt.color.copy(c0).multiplyScalar(dk); }
    // ---- the chips and the dust at the quarry (2.4-4.8)
    { const on = t > 2.4 && t < 4.8, ph = (t - 2.4) / .36, kk = Math.floor(ph), u = ph - kk, q = u / .75, gq = hC(QTP[0], QTP[1]);
      chips.forEach((m, j) => { const ok = on && u < .75; m.visible = ok; if (!ok) return; const R2 = rng(8600 + kk * 13 + j), a = R2() * TAU, v = .08 + .14 * R2();
        m.position.set(QTP[0] + .02 + v * q * Math.cos(a), gq + .22 + .1 * q - .32 * q * q * (.6 + R2()), QTP[1] + v * q * Math.sin(a)); m.rotation.set(q * 9, q * 7, 0); });
      qDu.forEach((s, j) => { const ok = on && u < .9; s.visible = ok; if (!ok) return; const a = j * 2.1 + kk; s.position.set(QTP[0] + .08 * Math.cos(a) * (1 + u), gq + .2 + .12 * u, QTP[1] + .08 * Math.sin(a) * (1 + u)); s.scale.setScalar(.12 + .14 * u); s.material.opacity = .2 * (1 - u) * smooth(2.4, 2.8, t); }); }
    // ---- the column of cloud comes down at the east side of the ledge (8.0-10.0), stands with Moses and passes before him to the west side (11.5-13.7); it stays there while the LORD speaks
    { const [cx, cz] = pcAt(t), u = smooth(8.0, 10.0, t), a = ON(t, 7.95, 8.6, 52.4, 53.2), v = a > .01, gy = hC(cx, cz), vx = VOXK(t), glow = 1 + .35 * vx;
      PLB.forEach(o => { const q = o.k / (NPL - 1); o.m.visible = v; if (!v) return; const yy = gy + .1 + q * PH * (.55 + .45 * u) + (1 - u) * (3.6 + 1.2 * q), rr = .3 * (1 - .22 * q) * o.w;
        o.m.position.set(cx + .05 * Math.sin(t * .8 + o.ph), yy, cz + .05 * Math.cos(t * .7 + o.ph)); o.m.scale.set(rr * (1 + .06 * Math.sin(t * 1.3 + o.ph)), .26 + .06 * o.w, rr);
        o.m.material.opacity = .82 * a; o.m.material.emissive.setRGB(.13 * glow * fl, .1 * glow * fl, .08 * glow * fl); });
      pilGls.forEach((s, q) => { s.visible = v; s.material.opacity = [.18, .11, .08][q] * a * glow * (.92 + .08 * Math.sin(t * 6 + q)); s.position.set(cx, gy + [.3, 1.0, 1.9][q] * (.55 + .45 * u) + (1 - u) * 3.6, cz); });
      pilL.position.set(cx, gy + .9, cz); pilL.intensity = .95 * a * glow * fl * (.4 + .6 * u);
      const np = ON(t, 15.2, 15.4, 15.6, 15.78) + ON(t, 15.78, 15.95, 16.1, 16.32); namG.visible = np > .01; namG.position.set(cx, gy + 1.5, cz); namG.material.opacity = .32 * np; namG.scale.setScalar(1.2 + .5 * np); }
    // ---- the light over the camp
    { const k = campK(t); CG.forEach((s, q) => { s.visible = k > .01; s.material.opacity = .13 * k * (.93 + .07 * Math.sin(t * 3 + q)); }); campLt.intensity = 2.0 * k; }
  };
