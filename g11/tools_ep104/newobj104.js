  // ---------------- Leviticus 14 (NRSV-CE 14:1-32): the LORD gives the law for the day a person with a skin disease is healed: the priest goes out of the camp to the person (14:1-3); if he is healed the priest orders two live clean birds, cedar, scarlet yarn and hyssop (14:4);
  // one bird is killed over fresh water, the living bird is dipped with the cedar, the yarn and the hyssop in the blood and the priest sprinkles him seven times (14:5-7); he declares him clean and lets the living bird fly into the open country (14:7);
  // the person washes his clothes, shaves off all his hair and bathes, then he may enter the camp but stays outside his tent seven days (14:8-9); on the eighth day he brings lambs, flour and oil and the priest puts blood and oil on his right ear, thumb and big toe (14:10-18);
  // if he is poor he brings one lamb and two turtledoves or pigeons instead (14:21-22); the priest makes atonement for him and he is clean (14:20, 14:31). (14:33-57, the mildew in houses, is not told.)
  // Cinematic interpretation (Scripture gives none of the pictures): the rock, the flat stone, the cage, the basin, the pond, the tent, the seven shoots, the people and the walking are a picture, not a Bible quotation; the killing of the bird is not shown (hands over a basin, then nothing), the blood is only a faint rose in the water and a small dark mark; nothing is graphic.
  const L14 = { ls: [8.4, 10.45], rk: [7.95, 10.85], sl: [7.2, 11.4], pond: [8.2, 8.4] };
  const lvFoot = (s, kind) => s.legs.forEach(l => { l.geometry.computeBoundingBox(); const bb = l.geometry.boundingBox, L = -bb.min.y, W = bb.max.x - bb.min.x;
    if (kind === 'pad') { const m = new THREE.Mesh(G.ico0, lamC('#b98a5a')); m.position.set(.006, -L + .012, 0); m.scale.set(W * .85, .022, W * .8); l.add(m); }
    else for (const sz of [-1, 1]) { const m = new THREE.Mesh(G.box, lamC('#2e2018')); m.position.set(.004, -L + .014, sz * W * .28); m.scale.set(W * 1.08, .03, W * .4); m.castShadow = true; l.add(m); } });
  // ---- the lone shelter outside the camp (east of the ring of tents; the shelter of Episode 103, empty now): a thin mat, four poles, a grey awning, a patched back cloth, a jug and a bowl; its open side looks west toward the camp
  const mkHut = (cx, cz, sd, ry) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); gr.rotation.y = ry; g.add(gr); const b = new GB(rng(sd));
    b.box('#5a4630', [0, .005, .08], [1.0, .01, .82], [0, 0, 0], .002); b.box('#8a7656', [0, .012, .1], [.78, .012, .58], [0, 0, 0], .002); b.box('#c8b898', [0, .019, .2], [.78, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.46, -.28, .5], [.46, -.28, .5], [-.46, .38, .7], [.46, .38, .7]]) b.box('#4a3420', [px, h / 2, pz], [.028, h, .028], [0, 0, 0], .004);
    b.box('#a89878', [0, .6, .06], [1.06, .018, .92], [-.24, 0, 0], .004); b.box('#968664', [-.3, .606, .06], [.06, .004, .92], [-.24, 0, 0], .002);
    b.box('#a09070', [0, .27, -.28], [.98, .46, .02], [0, 0, 0], .004); b.box('#6a5a40', [.22, .2, -.268], [.3, .22, .008], [0, 0, 0], .001); b.box('#8a7a5a', [-.2, .34, -.268], [.22, .14, .008], [0, 0, 0], .001);
    b.add(G.ico1, '#b8a47c', [-.28, .05, -.1], [.18, .06, .08], [0, .3, 0], .006);
    b.add(G.cylT, '#9a6a3a', [.5, 0, .02], [.06, .14, .06], [0, 0, 0], .004); b.add(G.cylT, '#9a6a3a', [.5, .13, .02], [.036, .05, .036], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.34, .012, .3], [.08, .026, .08], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  mkHut(L14.ls[0], L14.ls[1], 13102, -Math.PI / 2);
  // ---- the low rock where he sits (the healed man waits before his shelter) and the flat stone for the rite (south of the two men)
  const rockG = qmk(14001, b => { b.add(G.ico1, '#8e8a80', [0, .055, 0], [.2, .1, .15], [0, .3, 0], .012); b.add(G.ico0, '#a29e92', [.04, .09, -.01], [.12, .05, .1], [0, -.5, 0], .008); b.add(G.ico0, '#7e7a70', [-.12, .03, .06], [.08, .05, .07], [0, .8, 0], .006); });
  rockG.position.set(L14.rk[0], hC(L14.rk[0], L14.rk[1]), L14.rk[1]); g.add(rockG);
  const slabG = qmk(14002, b => { b.box('#8a867a', [0, .04, 0], [.64, .08, .36], [0, .08, 0], .006); b.box('#a29e90', [0, .085, 0], [.6, .012, .32], [0, .08, 0], .004); b.box('#76726a', [-.2, .01, .1], [.14, .04, .1], [0, .4, 0], .006); });
  slabG.position.set(L14.sl[0], hC(L14.sl[0], L14.sl[1]), L14.sl[1]); slabG.visible = false; g.add(slabG);
  const SLY = hC(L14.sl[0], L14.sl[1]) + .092;   // the top of the flat stone
  const pop14 = (t, t0, d = .22) => { const u = (t - t0) / d; return u <= 0 ? 0 : u >= 1 ? 1 : (1 - Math.pow(1 - u, 3)) + .16 * Math.sin(Math.PI * u); };
  // ---- the birds: one pale, one darker (14:4); each sits facing +x
  const mkBd = (sd, col, chest, neck, tail) => { const m = qmk(sd, b => { b.add(G.ico1, col, [0, .06, 0], [.09, .065, .06], [0, 0, 0], .003); b.add(G.ico1, chest, [.03, .05, 0], [.06, .05, .045], [0, 0, 0], .002); b.add(G.ico1, col, [.085, .1, 0], [.034, .034, .032], [0, 0, 0], .002); b.add(G.ico0, neck, [.06, .088, 0], [.03, .022, .035], [0, 0, 0], .002);
    b.add(G.cone5, '#2a2218', [.125, .098, 0], [.012, .03, .012], [0, 0, -Math.PI / 2], .001); b.add(G.tet, tail, [-.1, .055, 0], [.06, .02, .04], [0, 0, .25], .002); b.add(G.ico0, chest, [-.01, .082, 0], [.07, .02, .052], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const birdP = mkBd(14011, '#e6dec8', '#f6f0e0', '#b8a888', '#c8bea8'), birdD = mkBd(14012, '#8a7664', '#b09a84', '#4a3c30', '#5a4a3c');
  // the wicker cage on the flat stone: a base, twelve upright canes, two rings and a cap; the two birds stand inside
  const cageG = new THREE.Group(); cageG.visible = false; g.add(cageG);
  cageG.add(qmk(14021, b => { b.add(G.cyl6, '#8a6a3a', [0, .008, 0], [.105, .016, .105], [0, 0, 0], .002); for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; b.box('#b08850', [Math.sin(a) * .098, .075, Math.cos(a) * .098], [.01, .13, .01], [0, 0, 0], .002); }
    for (const yy of [.05, .1]) for (let k = 0; k < 12; k++) { const a = (k + .5) / 12 * 6.283; b.box('#9a7a44', [Math.sin(a) * .1, yy, Math.cos(a) * .1], [.034, .008, .012], [0, a, 0], .001); } b.add(G.cyl6, '#8a6a3a', [0, .142, 0], [.1, .01, .1], [0, 0, 0], .002); b.add(G.cone5, '#8a6a3a', [0, .162, 0], [.04, .04, .04], [0, 0, 0], .002); }));
  // ---- the cedar (dark green branches on a brown stem), the scarlet yarn (a coil) and the hyssop (a pale green sprig with small lilac flowers), lying on the flat stone; the bundle tied with the yarn
  const mkCedar = sd => qmk(sd, b => { b.box('#6a4a2e', [0, .085, 0], [.012, .17, .012], [0, 0, .12], .002); for (let k = 0; k < 7; k++) { const y = .03 + .022 * k, s = .05 - .004 * k; b.add(G.ico0, k % 2 ? '#3a5a34' : '#2e4a2c', [.018 * (k % 2 ? -1 : 1), y, .008 * (k % 3 - 1)], [s, .022, s * .8], [0, k * .9, 0], .004); } b.add(G.ico0, '#3a5a34', [0, .175, 0], [.026, .03, .026], [0, 0, 0], .003); });
  const mkYarn = sd => qmk(sd, b => { for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283; b.box('#c0302a', [Math.sin(a) * .045, .012 + .004 * (k % 3), Math.cos(a) * .045], [.016, .012, .022], [0, a, 0], .001); } for (let k = 0; k < 10; k++) { const a = k / 10 * 6.283; b.box('#a8241f', [Math.sin(a) * .032, .02, Math.cos(a) * .032], [.014, .012, .02], [0, a, 0], .001); } b.box('#c0302a', [.06, .008, .02], [.07, .008, .012], [0, .3, 0], .001); });
  const mkHyss = sd => qmk(sd, b => { b.box('#7a8a4a', [0, .07, 0], [.008, .14, .008], [0, 0, -.1], .002); for (let k = 0; k < 8; k++) { const y = .025 + .018 * k, s = .02 - .001 * k; b.add(G.ico0, '#8aa860', [.012 * (k % 2 ? 1 : -1), y, 0], [s, .012, s * .7], [0, k * 1.3, 0], .002); } for (let k = 0; k < 3; k++) b.add(G.ico0, '#9a8ab8', [.006 * (k - 1), .15 + .005 * k, 0], [.01, .012, .01], [0, 0, 0], .001); });
  const cedP = mkCedar(14031), yarnP = mkYarn(14032), hyssP = mkHyss(14033);
  const bundleL = new THREE.Group(); bundleL.visible = false; g.add(bundleL); bundleL.add(mkCedar(14034), mkHyss(14035)); bundleL.children[1].position.set(.012, 0, .008); bundleL.children[1].rotation.z = .08;
  bundleL.add(qmk(14036, b => { for (let k = 0; k < 3; k++) b.box('#c0302a', [0, .05 + .012 * k, 0], [.03, .008, .03], [0, k * .4, 0], .001); b.box('#c0302a', [.03, .04, .01], [.05, .006, .01], [0, 0, -.5], .001); }));
  const bundleH = new THREE.Group(); bundleH.visible = false; g.add(bundleH); bundleH.add(mkCedar(14037), mkHyss(14038)); bundleH.children[1].position.set(.012, 0, .008); bundleH.children[1].rotation.z = .08;
  bundleH.add(qmk(14039, b => { for (let k = 0; k < 3; k++) b.box('#c0302a', [0, .05 + .012 * k, 0], [.03, .008, .03], [0, k * .4, 0], .001); b.box('#c0302a', [.03, .04, .01], [.05, .006, .01], [0, 0, -.5], .001); }));
  [cedP, yarnP, hyssP].forEach(m => { m.visible = false; g.add(m); });
  // ---- the basin of fresh water on the flat stone (the water turns a faint rose after the killing: 14:5-6)
  const bsnG = qmk(14041, b => { b.add(G.cylT, '#a8683c', [0, 0, 0], [.085, .05, .085], [0, 0, 0], .004); b.add(G.cyl6, '#8a5a30', [0, .05, 0], [.092, .008, .092], [0, 0, 0], .002); }); bsnG.visible = false; g.add(bsnG);
  const bsnW = new THREE.Mesh(new THREE.CircleGeometry(.075, 20), new THREE.MeshLambertMaterial({ color: 0x6aa0c0, emissive: 0x143448, transparent: true, opacity: .95 })); bsnW.rotation.x = -Math.PI / 2; bsnW.visible = false; g.add(bsnW);
  const cBlue = new THREE.Color(0x6aa0c0), cRose = new THREE.Color(0xb88890);
  // ---- the seven drops of the sprinkling (14:7): small, pale, with a faint rose
  const drops14 = Array.from({ length: 7 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: k % 2 ? '#dfe9f0' : '#e6d4d8', toneMapped: false })); m.visible = false; g.add(m); return m; });
  // ---- the living bird flies into the open country (14:7): wings that beat, the flight to the north-west over the camp
  const flyB = makeBird(rng(14050), '#ece4d0'); flyB.group.scale.setScalar(.55); flyB.group.visible = false; g.add(flyB.group);
  // ---- the razor and the hair that falls (14:9)
  const razorM = qmk(14061, b => { b.box('#b8b4aa', [0, .03, 0], [.008, .06, .024], [0, 0, 0], .001); b.box('#5a3a22', [0, -.006, 0], [.014, .03, .014], [0, 0, 0], .001); }, false); razorM.visible = false; g.add(razorM);
  const clipM = Array.from({ length: 14 }, (_, k) => { const m = qmk(14070 + k, b => b.box(k % 3 ? '#1e1208' : '#2e2016', [0, 0, 0], [.03, .005, .012], [0, k, 0], .001), false); m.visible = false; g.add(m); return m; });
  // ---- the water of the bath: drops that fall from his hands (14:9)
  const bathD = Array.from({ length: 8 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#e2eef4', toneMapped: false })); m.visible = false; g.add(m); return m; });
  const cloakP = qmk(14081, b => { b.box('#8a6a4a', [0, 0, 0], [.2, .022, .13], [0, .3, 0], .004); b.box('#6a4a32', [.03, .014, .01], [.1, .014, .08], [0, -.2, 0], .003); }); cloakP.visible = false; g.add(cloakP);
  // ---- the seven shoots that count the days at his tent (14:8-9): a small green shoot for each day
  const shG = [0, 1].map(k => { const b = new GB(rng(14090 + k)); b.box('#5a8a3a', [0, .035, 0], [.008, .07, .008], [0, 0, k ? .08 : -.06], .002); b.add(G.ico0, '#7ab04a', [.016, .06, 0], [.034, .01, .018], [0, 0, .5], .002); b.add(G.ico0, '#8ac05a', [-.016, .072, 0], [.03, .01, .016], [0, 0, -.5], .002); return b.build(); });
  const SHT = Array.from({ length: 7 }, (_, k) => { const x = 6.5 + .125 * k, z = 10.93 + .03 * Math.sin(k * 1.4), m = new THREE.Mesh(shG[k % 2], lam); m.castShadow = true; m.position.set(x, hC(x, z), z); m.visible = false; g.add(m); return { m, t0: 38.35 + .32 * k }; });
  // ---- the eighth-day gifts (14:10): a board with a basket of fine flour and a jar of oil; the small bowl of oil with a dark red touch for the priest; the foot that shows for the mark
  const trayG = new THREE.Group(); trayG.visible = false; g.add(trayG);
  trayG.add(qmk(14101, b => { b.box('#8a6a3a', [0, 0, 0], [.26, .012, .14], [0, 0, 0], .004); b.add(G.cylT, '#b08850', [-.07, .006, 0], [.052, .038, .052], [0, 0, 0], .003); b.add(G.ico0, '#f4eee0', [-.07, .046, 0], [.046, .028, .046], [0, 0, 0], .003); b.add(G.cylT, '#a8683c', [.07, .006, 0], [.04, .07, .04], [0, 0, 0], .003); b.add(G.cylT, '#a8683c', [.07, .07, 0], [.024, .03, .024], [0, 0, 0], .002); b.add(G.cyl6, '#d8b848', [.07, .098, 0], [.02, .004, .02], [0, 0, 0], .001); }));
  const bowlG = qmk(14102, b => { b.add(G.cylT, '#8a6a3a', [0, 0, 0], [.03, .018, .03], [0, 0, 0], .005); b.add(G.cyl6, '#d8b848', [0, .017, 0], [.027, .003, .027], [0, 0, 0], .002); b.add(G.ico0, '#a32a24', [.008, .02, 0], [.01, .006, .01], [0, 0, 0], .001); }, false); bowlG.visible = false; g.add(bowlG);
  const mark14 = (par, x, y, z, r) => { const m = qmk(14110 + par.id % 7, b => b.add(G.ico0, '#a32a24', [0, 0, 0], [r, r, r], [0, 0, 0], .01), false); m.position.set(x, y, z); m.visible = false; par.add(m); return m; };
  const mkBskt = sd => { const gr = new THREE.Group(); gr.visible = false; g.add(gr); const m = qmk(sd, b => { b.add(G.cylT, '#b08850', [0, 0, 0], [.1, .09, .1], [0, 0, 0], .004); b.add(G.cyl6, '#8a6a3a', [0, .09, 0], [.108, .012, .108], [0, 0, 0], .002); b.add(G.cyl6, '#9a7a44', [0, .035, 0], [.104, .008, .104], [0, 0, 0], .001); b.add(G.cyl6, '#9a7a44', [0, .065, 0], [.105, .008, .105], [0, 0, 0], .001); }); gr.add(m); return gr; };
  const bskP = mkBskt(14121);
  const dvP = [mkBd(14122, '#b89a80', '#d8b8a4', '#2a2420', '#5a4a3c'), mkBd(14123, '#a8aab4', '#c8cad2', '#5a6a8a', '#5a5c68')];
  [[dvP[0], -.035, 0], [dvP[1], .04, .1]].forEach(([d, dz, ry]) => { bskP.add(d); d.position.set(0, .075, dz); d.rotation.y = ry + (dz < 0 ? .5 : -.4); d.scale.setScalar(.8); d.visible = true; });
  // ---- the glow when he is clean (14:20, 14:31): a soft gold light around the one who is cleansed
  const cleanGl = spriteGlow(0, 0, 0, 1.1, 0xffe8a8, 0); cleanGl.visible = false; g.add(cleanGl);
  const crit104 = t => {
    // the flat stone, the cage and the things on it appear when the priest names them (14:4); they stay until the bird has flown
    const alive = t < 32.95;
    const pSl = alive ? pop14(t, 9.6) : 0, pCg = alive ? pop14(t, 10.45) : 0, pCd = alive ? pop14(t, 12.6) : 0, pYn = alive ? pop14(t, 13.5) : 0, pHy = alive ? pop14(t, 14.5) : 0, pBs = alive ? pop14(t, 16.9) : 0;
    slabG.visible = pSl > .01; slabG.scale.setScalar(qn(pSl));
    cageG.visible = pCg > .01; cageG.position.set(L14.sl[0] - .2, SLY, L14.sl[1] - .02); cageG.scale.setScalar(qn(pCg));
    const lay = t < 16.25;   // loose pieces until the priest ties them (the bundle lies on the stone until he takes it up at 18.8)
    cedP.visible = lay && pCd > .01; cedP.position.set(L14.sl[0] + .06, SLY + .006, L14.sl[1] + .11); cedP.rotation.set(0, 0, 0); cedP.rotation.z = 1.45; cedP.rotation.y = .3; cedP.scale.setScalar(qn(pCd));
    yarnP.visible = lay && pYn > .01; yarnP.position.set(L14.sl[0] + .2, SLY + .002, L14.sl[1] + .08); yarnP.scale.setScalar(qn(pYn));
    hyssP.visible = lay && pHy > .01; hyssP.position.set(L14.sl[0] - .06, SLY + .006, L14.sl[1] + .11); hyssP.rotation.z = -1.45; hyssP.rotation.y = -.2; hyssP.scale.setScalar(qn(pHy));
    const pBd = alive && t >= 16.25 && t < 18.8 ? pop14(t, 16.25) : 0;
    bundleL.visible = pBd > .01; bundleL.position.set(L14.sl[0] + .0, SLY + .006, L14.sl[1] + .11); bundleL.rotation.set(0, .3, 1.45); bundleL.scale.setScalar(qn(pBd));
    bsnG.visible = pBs > .01; bsnG.position.set(L14.sl[0] + .04, SLY, L14.sl[1] - .11); bsnG.scale.setScalar(qn(pBs) * 1.3);
    bsnW.visible = pBs > .01; bsnW.position.set(L14.sl[0] + .04, SLY + .069, L14.sl[1] - .11); bsnW.scale.setScalar(qn(pBs) * 1.3);
    bsnW.material.color.copy(cBlue).lerp(cRose, .8 * smooth(18.0, 19.0, t));
    // the seven shoots grow one by one (14:8-9)
    SHT.forEach(o => { const u = pop14(t, o.t0, .3); o.m.visible = u > .01; if (u > .01) o.m.scale.setScalar(qn(u) * 1.7); });
  };
