  // ---- Exodus 24 (24:1-18): the altar and the twelve pillars at the foot of the mountain, the book of the covenant, the lamp, the blood, the vision on the ledge (cinematic interpretation: Scripture gives none of the shapes)
@@SH@@
  const ALT = [7.2, 4.95], ALY = hC(ALT[0], ALT[1]);
  const stoneMesh = (sd, f) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; m.visible = false; g.add(m); return m; };
  // the altar of rough stones (24:4): two courses of stones and a flat top, which go up one after the other
  const ALC = [[-.17, -.1, .17, .13, '#a89a84'], [.0, -.11, .18, .14, '#9a8c76'], [.17, -.1, .17, .13, '#b0a28a'], [-.17, .1, .17, .13, '#9a8c76'], [.0, .11, .18, .14, '#a89a84'], [.17, .1, .17, .13, '#a29480']];
  const altC = [0, 1, 2].map(k => { const m = stoneMesh(7410 + k, b => { if (k < 2) for (const [dx, dz, sx, sz, c] of ALC) b.add(G.ico0, c, [dx + .015 * k, .04 + .07 * k, dz], [sx * (1 - .1 * k), .045, sz * (1 - .08 * k)], [0, dx * 3 + k, 0], .012); else b.box('#b8aa92', [0, .168, 0], [.5, .036, .34], [0, .05, 0], .006); }); m.position.set(ALT[0], ALY, ALT[1]); return m; });
  // the twelve pillars, one for each tribe (24:4), in a half circle behind the altar, on the mountain side
  const PIC = [7.2, 5.3], PIR = .95;
  const PIL = Array.from({ length: 12 }, (_, i) => { const a = (196 + i * 148 / 11) * Math.PI / 180, x = PIC[0] + PIR * Math.cos(a), z = PIC[1] + PIR * Math.sin(a) * .82, h = .3 + .05 * ((i * 5) % 3);
    const m = stoneMesh(7430 + i, b => { b.add(G.ico0, ['#a89a82', '#9c8e78', '#b0a28a'][i % 3], [0, h / 2, 0], [.058, h / 2, .046], [0, i * 1.3, 0], .015); b.add(G.ico0, '#8a7c68', [.0, h * .97, 0], [.05, .035, .04], [0, i, 0], .01); }); m.position.set(x, hC(x, z), z); return { m, x, z, h }; });
  // the book of the covenant (24:4, 24:7): a scroll with its rollers, held in the hand
  const scrollM = (() => { const b = new GB(rng(7450)); b.box('#e8dcc0', [0, 0, 0], [.024, .15, .1], [0, 0, 0], .003); b.box('#6b4a2c', [0, .082, 0], [.034, .02, .12], [0, 0, 0], .002); b.box('#6b4a2c', [0, -.082, 0], [.034, .02, .12], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  // a bowl of blood held in the other hand (24:6) and the drops that fly toward the people (24:8)
  const bowlM = (() => { const b = new GB(rng(7455)); b.add(G.cyl6, '#6a4a32', [0, .02, 0], [.05, .02, .05], [0, 0, 0], .004); b.add(G.cyl6, '#7a1a14', [0, .043, 0], [.042, .004, .042], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const BLOODP = [7.2, 5.62];                                                              // where Moses stands when he sprinkles the people (south of the altar, facing south)
  const DRP = Array.from({ length: 30 }, (_, i) => { const r = rng(7460 + i), m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ color: 0x8a1612, emissive: 0x2a0604 })); m.visible = false; m.castShadow = false; g.add(m);
    return { m, t0: SHW.blood[0] + .62 + i * .04 + .02 * r(), dx: (r() - .5) * 2.7, dz: .55 + .85 * r(), s: .014 + .012 * r() }; });
  // the lamp of the night of writing, on the ground by the seat of Moses
  const WRP = [8.9, 5.3];                                                                // where Moses sits to write
  const seatM = (() => { const b = new GB(rng(7000)); b.add(G.cyl6, '#a99c86', [0, .05, 0], [.2, .05, .17], [0, .3, 0], .02); b.add(G.cyl6, '#b8aa92', [0, .095, 0], [.17, .03, .14], [0, .5, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const lampM = (() => { const b = new GB(rng(7470)); b.add(G.cyl6, '#8a5a38', [0, .02, 0], [.034, .02, .034], [0, 0, 0], .004); b.box('#6a4426', [.035, .035, 0], [.03, .012, .012], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const wlG1 = spriteGlow(0, 0, 0, .5, 0xffc070, 0); wlG1.visible = false; g.add(wlG1); const wlG2 = spriteGlow(0, 0, 0, 1.3, 0xff9a48, 0); wlG2.visible = false; g.add(wlG2);
  // the vision of the elders on the ledge (24:10): something like a pavement of sapphire, as clear as the sky itself, and above it a shape of bright light without a face
  const PAV = [6.05, -.2], PAVY = hC(PAV[0], PAV[1]) + .32;
  const pavG = new THREE.Group(); { const tm = new THREE.MeshLambertMaterial({ color: 0x2e5cc8, emissive: 0x2450c0, transparent: true, opacity: .0, depthWrite: false });
    for (let ix = 0; ix < 4; ix++) for (let iz = 0; iz < 3; iz++) { const tile = new THREE.Mesh(new THREE.BoxGeometry(.245, .03, .245), tm); tile.position.set((ix - 1.5) * .26, 0, (iz - 1) * .26); pavG.add(tile); }
    pavG.position.set(PAV[0], PAVY, PAV[1]); pavG.rotation.y = .5; pavG.scale.set(1.7, 1, 1.7); pavG.visible = false; g.add(pavG); pavG.userData.mat = tm; }
  const preS = shaft(1.55, .06, .14, [1, .9, .66], 1.0, .35); preS.visible = false; g.add(preS);
  const preG = spriteGlow(PAV[0], PAVY + .8, PAV[1], 2.4, 0xfff0d0, 0); preG.visible = false; g.add(preG);
  const preG2 = spriteGlow(PAV[0], PAVY + .05, PAV[1], 1.4, 0x7aa8ff, 0); preG2.visible = false; g.add(preG2);
  // the light of the vision is only a shape of light and the pavement: never a face and never a body
  const exo24 = t => {
    { const sOn = (t >= 16.5 && t < 18.3) || (t >= 23.3 && t < 29.0), bOn = t >= 29.0 && t < 35.4;   // the staff is put down while the book and the bowl are in his hand
      hold(MO, 1, stMo, [.04, 1, 0], !(sOn || bOn) && t < 54.8); hold(MO, 1, scrollM, [0, 1, 0], sOn); hold(MO, 1, bowlM, [0, 1, 0], bOn); }
    // the altar goes up (24:4): three layers, each rising from the ground
    altC.forEach((m, k) => { const u = smooth(SHW.altar[0] + .4 + .5 * k, SHW.altar[0] + .9 + .5 * k, t); m.visible = u > .01; m.scale.set(1, Math.max(.001, u), 1); });
    PIL.forEach((o, i) => { const u = smooth(SHW.altar[0] + 1.85 + .16 * i, SHW.altar[0] + 2.25 + .16 * i, t); o.m.visible = u > .01; o.m.scale.set(1, Math.max(.001, u), 1); });
    // the scroll and the bowl: held by Moses (the hand is set by the acts: see hold calls in acts); the seat and the lamp at the night of writing
    { const k = ON(t, SHW.write[0] - .01, SHW.write[0] + .02, SHW.write[1] - .02, SHW.write[1] + .01); seatM.visible = k > .5; seatM.position.set(WRP[0], hC(WRP[0], WRP[1]) - .02, WRP[1]);
      const lp = [WRP[0] - .38, WRP[1] + .12]; lampM.visible = k > .5; lampM.position.set(lp[0], hC(lp[0], lp[1]), lp[1]);
      const fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1), y = hC(lp[0], lp[1]) + .07; wlG1.position.set(lp[0], y, lp[1]); wlG2.position.set(lp[0], y, lp[1]);
      wlG1.material.opacity = .9 * k * fl; wlG2.material.opacity = .42 * k * fl; wlG1.visible = wlG2.visible = k > .5; }
    // the drops of blood: each flies in an arc from the hand of Moses toward the people
    DRP.forEach(o => { const u = (t - o.t0) / .62, ok = u > 0 && u < 1; o.m.visible = ok; if (!ok) return; const x = BLOODP[0] + .1 + o.dx * u, z = BLOODP[1] + .1 + o.dz * u, y = hC(BLOODP[0], BLOODP[1]) + .3 + .22 * Math.sin(Math.PI * Math.min(1, u * .9)) - .34 * u * u;
      o.m.position.set(x, y, z); o.m.scale.set(o.s, o.s * 1.6, o.s); o.m.rotation.set(u * 5, u * 3, 0); });
    // the vision: the pavement of sapphire and a shape of light above it, over the ledge (24:10-11), faint at first and clear while they eat and drink
    { const k = ON(t, SHW.sapphire[0] + .15, SHW.sapphire[0] + 1.0, SHW.meal[1] - .3, SHW.meal[1] + .05), fl = .94 + .06 * Math.sin(t * 2.3);
      pavG.visible = k > .01; pavG.userData.mat.opacity = .85 * k; pavG.position.y = PAVY + .02 * Math.sin(t * .9);
      preS.visible = k > .01; preS.position.set(PAV[0], PAVY + .03, PAV[1]); preS.material.opacity = .24 * k * fl; preS.scale.set(1, 1, 1);
      preG.visible = k > .01; preG.material.opacity = .12 * k * fl; preG.position.set(PAV[0], PAVY + .8, PAV[1]); preG2.visible = k > .01; preG2.material.opacity = .5 * k; }
  };
