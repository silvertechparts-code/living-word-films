  // ---------------- Leviticus 13 (NRSV-CE 13:1-59): the LORD speaks to Moses and Aaron about skin diseases: a person with a swelling, a rash or a spot that may be serious is brought to the priest (13:1-2); the priest examines the mark and, if it looks like the disease, declares him unclean (13:3);
  // if it is not clear he keeps the person apart seven days and examines him again (13:4-5); if the mark has faded and not spread he declares him clean: it was only a scab, and he washes his clothes (13:6); if it has spread he declares him unclean (13:7-8); the same careful examination is made for boils, burns and sores on the head or beard (13:18-44);
  // a person with the disease must wear torn clothes, let his hair hang loose, cover his upper lip and cry out "unclean, unclean" (13:45); as long as he has the disease he is unclean, he lives alone, outside the camp (13:46). (13:47-59, the mildew in clothing, is not told.)
  // Cinematic interpretation (Scripture gives none of the pictures): the yard, the shelter apart, the seven stones, the trough and the lone shelter, the three men, the walking and the gestures are a picture, not a Bible quotation; the marks are small, muted patches and nothing is graphic.
  const L13 = { apt: [1.3, 11.1], ls: [8.4, 10.45], wsh: [6.3, 11.95], lamp: [7.78, 10.92] };
  // ---- a home: a mat, a lean-to awning of undyed cloth on four poles, a back cloth, a cushion, a water jug and a bowl (the shelter where a person is kept apart)
  const mkHome = (cx, cz, sd, band) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); g.add(gr); const b = new GB(rng(sd));
    b.box('#6a4a30', [0, .005, .1], [1.2, .01, .86], [0, 0, 0], .002); b.box('#b88a58', [0, .011, .1], [1.06, .012, .72], [0, 0, 0], .002); b.box('#efe6d0', [0, .018, .12], [1.06, .004, .05], [0, 0, 0], .001); b.box(band, [0, .018, .3], [1.06, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.58, -.3, .56], [.58, -.3, .56], [-.58, .44, .82], [.58, .44, .82]]) b.box('#5a3a22', [px, h / 2, pz], [.03, h, .03], [0, 0, 0], .004);
    b.box('#e6dac0', [0, .69, .07], [1.34, .02, 1.0], [-.27, 0, 0], .004); b.box(band, [-.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002); b.box(band, [.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002);
    b.box('#d8c9a8', [0, .31, -.31], [1.2, .52, .02], [0, 0, 0], .004); b.box('#c4b490', [0, .31, -.3], [1.14, .04, .015], [0, 0, 0], .002); b.box(band, [0, .2, -.298], [1.2, .03, .012], [0, 0, 0], .001); b.box('#b8a47c', [0, .4, -.298], [1.2, .014, .01], [0, 0, 0], .001); b.box('#b8a47c', [-.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001); b.box('#b8a47c', [.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001);
    b.add(G.ico1, '#c8b890', [-.42, .05, -.12], [.24, .07, .1], [0, .3, 0], .006); b.add(G.ico1, '#b8a47c', [-.42, .045, -.04], [.2, .06, .09], [0, -.2, 0], .006);
    b.add(G.cylT, '#a8683c', [.7, 0, .0], [.075, .17, .075], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [.7, .15, .0], [.045, .06, .045], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.52, .012, .26], [.1, .03, .1], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  mkHome(L13.apt[0], L13.apt[1], 13101, '#7a7a8a');
  // ---- the lone shelter outside the camp (east of the ring of tents): a thin mat, four poles, a grey awning, a patched back cloth, a jug and a bowl; its open side looks west toward the camp
  const mkHut = (cx, cz, sd, ry) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); gr.rotation.y = ry; g.add(gr); const b = new GB(rng(sd));
    b.box('#5a4630', [0, .005, .08], [1.0, .01, .82], [0, 0, 0], .002); b.box('#8a7656', [0, .012, .1], [.78, .012, .58], [0, 0, 0], .002); b.box('#c8b898', [0, .019, .2], [.78, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.46, -.28, .5], [.46, -.28, .5], [-.46, .38, .7], [.46, .38, .7]]) b.box('#4a3420', [px, h / 2, pz], [.028, h, .028], [0, 0, 0], .004);
    b.box('#a89878', [0, .6, .06], [1.06, .018, .92], [-.24, 0, 0], .004); b.box('#968664', [-.3, .606, .06], [.06, .004, .92], [-.24, 0, 0], .002);
    b.box('#a09070', [0, .27, -.28], [.98, .46, .02], [0, 0, 0], .004); b.box('#6a5a40', [.22, .2, -.268], [.3, .22, .008], [0, 0, 0], .001); b.box('#8a7a5a', [-.2, .34, -.268], [.22, .14, .008], [0, 0, 0], .001);
    b.add(G.ico1, '#b8a47c', [-.28, .05, -.1], [.18, .06, .08], [0, .3, 0], .006);
    b.add(G.cylT, '#9a6a3a', [.5, 0, .02], [.06, .14, .06], [0, 0, 0], .004); b.add(G.cylT, '#9a6a3a', [.5, .13, .02], [.036, .05, .036], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.34, .012, .3], [.08, .026, .08], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  mkHut(L13.ls[0], L13.ls[1], 13102, -Math.PI / 2);
  // the clay lamp at the lone shelter (lit at dusk): a small flame and a glow
  const FLP = [L13.lamp[0], hC(L13.lamp[0], L13.lamp[1]) + .06, L13.lamp[1]];
  { const b = new GB(rng(13105)); b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(FLP[0], FLP[1] - .035, FLP[2]); g.add(m); }
  const lvFlame = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); lvFlame.position.set(FLP[0] + .03, FLP[1] - .01, FLP[2]); lvFlame.visible = false; g.add(lvFlame);
  const lvLg1 = spriteGlow(FLP[0] + .03, FLP[1], FLP[2], .55, 0xffb060, 0), lvLg2 = spriteGlow(FLP[0] + .03, FLP[1], FLP[2], .15, 0xfff0c0, 0); lvLg1.visible = lvLg2.visible = false; g.add(lvLg1, lvLg2);
  // ---- the seven stones that count the days of the waiting (13:4): a small stone for each day, before the shelter apart
  const stG = [0, 1, 2].map(k => { const b = new GB(rng(13200 + k)); b.add(G.ico0, ['#9a968c', '#a8a498', '#8e8a80'][k], [0, .016, 0], [.04, .028, .036], [0, k, 0], .004); return b.build(); });
  const STN = []; const stAdd = (x, z, t0) => { const m = new THREE.Mesh(stG[STN.length % 3], lam); m.castShadow = true; m.position.set(x, hC(x, z), z); m.rotation.y = STN.length * .7; m.visible = false; g.add(m); STN.push({ m, t0, sc: .9 + .15 * ((STN.length * 7) % 5) / 4 }); return t0; };
  for (let k = 0; k < 7; k++) stAdd(.75 + .2 * k, 12.05, 20.85 + .15 * k);
  const stPop = (t, t0) => { const u = (t - t0) / .22; return u <= 0 ? 0 : u >= 1 ? 1 : (1 - Math.pow(1 - u, 3)) + .18 * Math.sin(Math.PI * u); };
  // ---- the trough for the washing of the clothes (13:6) and the line where the cloak dries; the cloak in the water, then on the line
  const trough = qmk(13300, b => { b.box('#6a4a2c', [0, .06, 0], [.62, .12, .2], [0, 0, 0], .004); b.box('#7a5a38', [0, .122, .1], [.62, .012, .02], [0, 0, 0], .002); b.box('#7a5a38', [0, .122, -.1], [.62, .012, .02], [0, 0, 0], .002); b.box('#5a8aa0', [0, .112, 0], [.56, .008, .17], [0, 0, 0], .001); });
  trough.position.set(L13.wsh[0], hC(L13.wsh[0], L13.wsh[1]), L13.wsh[1]); g.add(trough);
  const lineG = qmk(13301, b => { b.box('#5a3a22', [-.45, .3, 0], [.03, .6, .03], [0, 0, 0], .004); b.box('#5a3a22', [.45, .3, 0], [.03, .6, .03], [0, 0, 0], .004); b.box('#c8b898', [0, .55, 0], [.9, .008, .008], [0, 0, 0], .001); });
  lineG.position.set(7.15, hC(7.15, 11.55), 11.55); g.add(lineG);
  const cloakL = qmk(13302, b => { b.box('#7a8fa8', [0, .44, 0], [.3, .21, .014], [0, 0, 0], .004); b.box('#6a7f98', [-.06, .44, .008], [.06, .21, .004], [0, 0, 0], .002); b.box('#efe6d0', [0, .54, 0], [.31, .012, .02], [0, 0, 0], .001); });
  cloakL.position.set(7.05, hC(7.05, 11.55), 11.55); cloakL.visible = false; g.add(cloakL);
  const cloakW = qmk(13303, b => { b.box('#7a8fa8', [0, 0, 0], [.2, .022, .13], [0, .3, 0], .004); b.box('#6a7f98', [.03, .014, .01], [.1, .014, .08], [0, -.2, 0], .003); });
  cloakW.visible = false; g.add(cloakW);
  const crit103 = t => {
    // the lamp at the lone shelter: lit at dusk
    { const k = smooth(57.9, 59.2, t), fl = .9 + .08 * Math.sin(t * 11) + .05 * Math.sin(t * 19 + 1);
      lvFlame.visible = k > .02; lvFlame.scale.set(.012 * k * (1 + .1 * Math.sin(t * 13)), .022 * k * fl, .012 * k); lvFlame.position.set(FLP[0] + .03, FLP[1] - .01 + .01 * k, FLP[2]);
      lvLg1.visible = lvLg2.visible = k > .02; lvLg1.material.opacity = .5 * k * fl; lvLg2.material.opacity = .7 * k * fl;
      homeL.position.set(FLP[0] + .03, FLP[1] + .1, FLP[2] + .0); homeL.color.setRGB(1, .66, .38); homeL.intensity = 1.2 * k * fl; }
    // the stones appear one by one
    STN.forEach(o => { const u = stPop(t, o.t0); o.m.visible = u > .01; if (u > .01) o.m.scale.setScalar(o.sc * u); });
    // the cloak: in the water while he washes, on the line after
    { const w = t >= 29.95 && t < 31.5; cloakW.visible = w; if (w) { const q = Math.sin((t - 29.95) * 6.5); cloakW.position.set(L13.wsh[0] + .05 * q, hC(L13.wsh[0], L13.wsh[1]) + .125 + .006 * Math.sin(t * 9), L13.wsh[1] + .01 * q); cloakW.rotation.y = .25 * q; }
      cloakL.visible = t >= 31.5 && t < 36.2; if (cloakL.visible) cloakL.rotation.z = .02 * Math.sin(t * 2.1); }
  };
