  // ---------------- Leviticus 12 (NRSV-CE 12:1-8): the LORD tells Moses to speak to the Israelites about a woman who gives birth: after a son she is unclean seven days, as in her monthly period; on the eighth day the boy is circumcised (12:1-3);
  // she waits thirty-three more days for her purification and touches nothing holy and does not enter the sanctuary until the days are complete (12:4); for a daughter the times are doubled: two weeks, then sixty-six days (12:5);
  // when the days are complete she brings a yearling lamb for a burnt offering and a pigeon or a turtledove for a purification offering to the priest at the entrance of the tent of meeting, and the priest makes atonement for her and she is clean (12:6-7);
  // if she cannot afford a lamb she brings two turtledoves or two pigeons, and the priest makes atonement for her too (12:8).
  // Cinematic interpretation (Scripture gives none of the pictures): the two homes with a mat and an awning, the rows of stones that count the days, the walking and the gestures are a picture, not a Bible quotation; no animal is hurt, no blood and no wound is shown, and the circumcision itself is not shown.
  const H1 = [5.25, 11.55], H2 = [1.2, 10.7];                                           // the home of the mother of the son and the home of the mother of the daughter
  const SEAT1 = [H1[0] - .03, H1[1] + .05], SEAT2 = [H2[0] - .03, H2[1] + .05];       // where the mothers sit on their mats
  const SITD = .27;                                                                     // a seated person is lowered by this part of her height (the long dress folds on the mat)
  const lvFoot = (s, kind) => s.legs.forEach(l => { l.geometry.computeBoundingBox(); const bb = l.geometry.boundingBox, L = -bb.min.y, W = bb.max.x - bb.min.x;
    if (kind === 'pad') { const m = new THREE.Mesh(G.ico0, lamC('#b98a5a')); m.position.set(.006, -L + .012, 0); m.scale.set(W * .85, .022, W * .8); l.add(m); }
    else for (const sz of [-1, 1]) { const m = new THREE.Mesh(G.box, lamC('#2e2018')); m.position.set(.004, -L + .014, sz * W * .28); m.scale.set(W * 1.08, .03, W * .4); m.castShadow = true; l.add(m); } });
  // ---- a home: a mat, a lean-to awning of undyed cloth on four poles, a back cloth, a cushion, a water jug and a bowl
  const mkHome = (cx, cz, sd, band) => { const gr = new THREE.Group(); gr.position.set(cx, hC(cx, cz), cz); g.add(gr); const b = new GB(rng(sd));
    b.box('#6a4a30', [0, .005, .1], [1.2, .01, .86], [0, 0, 0], .002); b.box('#b88a58', [0, .011, .1], [1.06, .012, .72], [0, 0, 0], .002); b.box('#efe6d0', [0, .018, .12], [1.06, .004, .05], [0, 0, 0], .001); b.box(band, [0, .018, .3], [1.06, .004, .035], [0, 0, 0], .001);
    for (const [px, pz, h] of [[-.58, -.3, .56], [.58, -.3, .56], [-.58, .44, .82], [.58, .44, .82]]) b.box('#5a3a22', [px, h / 2, pz], [.03, h, .03], [0, 0, 0], .004);
    b.box('#e6dac0', [0, .69, .07], [1.34, .02, 1.0], [-.27, 0, 0], .004); b.box(band, [-.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002); b.box(band, [.35, .698, .07], [.07, .004, 1.0], [-.27, 0, 0], .002);
    b.box('#d8c9a8', [0, .31, -.31], [1.2, .52, .02], [0, 0, 0], .004); b.box('#c4b490', [0, .31, -.3], [1.14, .04, .015], [0, 0, 0], .002); b.box(band, [0, .2, -.298], [1.2, .03, .012], [0, 0, 0], .001); b.box('#b8a47c', [0, .4, -.298], [1.2, .014, .01], [0, 0, 0], .001); b.box('#b8a47c', [-.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001); b.box('#b8a47c', [.3, .3, -.298], [.012, .5, .01], [0, 0, 0], .001);
    b.add(G.ico1, '#c8b890', [-.42, .05, -.12], [.24, .07, .1], [0, .3, 0], .006); b.add(G.ico1, '#b8a47c', [-.42, .045, -.04], [.2, .06, .09], [0, -.2, 0], .006);
    b.add(G.cylT, '#a8683c', [.7, 0, .0], [.075, .17, .075], [0, 0, 0], .004); b.add(G.cylT, '#a8683c', [.7, .15, .0], [.045, .06, .045], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [.52, .012, .26], [.1, .03, .1], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.receiveShadow = true; gr.add(m); return gr; };
  mkHome(H1[0], H1[1], 12101, '#8a6a9a'); mkHome(H2[0], H2[1], 12102, '#4a7a8a');
  // the cloth over the lap of a seated mother
  const lapG = (p, sd) => { const m = qmk(sd, b => { b.add(G.ico1, '#c9a88a', [0, .0, 0], [.17, .06, .13], [0, 0, 0], .006); b.add(G.ico0, '#b8886a', [.04, .035, .02], [.09, .03, .08], [0, .6, 0], .004); }); m.position.set(p[0], hC(p[0], p[1]) + .07, p[1] + .06); g.add(m); return m; };
  const lap1 = lapG(SEAT1, 12103), lap2 = lapG(SEAT2, 12104);
  // the clay lamp by the first home (lit at dusk): a small flame and a glow
  const FLP = [H1[0] + .55, hC(H1[0] + .55, H1[1] + .1) + .06, H1[1] + .1];
  { const b = new GB(rng(12105)); b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(FLP[0], FLP[1] - .035, FLP[2]); g.add(m); }
  const lvFlame = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); lvFlame.position.set(FLP[0] + .03, FLP[1] - .01, FLP[2]); lvFlame.visible = false; g.add(lvFlame);
  const lvLg1 = spriteGlow(FLP[0] + .03, FLP[1], FLP[2], .55, 0xffb060, 0), lvLg2 = spriteGlow(FLP[0] + .03, FLP[1], FLP[2], .15, 0xfff0c0, 0); lvLg1.visible = lvLg2.visible = false; g.add(lvLg1, lvLg2);
  // ---- the stones that count the days: a small stone for each day. Row A: seven (12:2); the white eighth stone (12:3); row B: thirty-three (12:4); the second home: row C fourteen and the rows D sixty-six (12:5)
  const stG = [0, 1, 2].map(k => { const b = new GB(rng(12200 + k)); b.add(G.ico0, ['#9a968c', '#a8a498', '#8e8a80'][k], [0, .016, 0], [.04, .028, .036], [0, k, 0], .004); return b.build(); });
  const stW = (() => { const b = new GB(rng(12210)); b.add(G.ico0, '#f2ead8', [0, .02, 0], [.06, .036, .05], [0, .4, 0], .004); return b.build(); })();
  const STN = []; const stAdd = (x, z, t0, w) => { const m = new THREE.Mesh(w ? stW : stG[STN.length % 3], lam); m.castShadow = true; m.position.set(x, hC(x, z), z); m.rotation.y = STN.length * .7; m.visible = false; g.add(m); STN.push({ m, t0, sc: w ? 1 : .9 + .15 * ((STN.length * 7) % 5) / 4 }); return t0; };
  const ST_A = [], ST_B = [], ST_C = [], ST_D = [];
  for (let k = 0; k < 7; k++) ST_A.push(stAdd(3.4 + .2 * k, 12.05, 8.7 + .17 * k));
  const ST_8 = stAdd(4.85, 12.05, 12.85, true);
  for (let k = 0; k < 33; k++) ST_B.push(stAdd(4.9 - .1 * k, 12.22 + .015 * Math.sin(k * 1.3), k < 30 ? 17.0 + .047 * k : [24.3, 24.8, 25.3][k - 30]));
  for (let k = 0; k < 14; k++) ST_C.push(stAdd(.6 + .2 * (k % 7), k < 7 ? 11.4 : 11.55, k < 7 ? 27.35 + .13 * k : 29.1 + .1 * (k - 7)));
  for (let k = 0; k < 66; k++) ST_D.push(stAdd(1.3 - .115 * (k % 22), 11.85 + .12 * Math.floor(k / 22), 31.0 + .026 * k));
  const stPop = (t, t0) => { const u = (t - t0) / .22; return u <= 0 ? 0 : u >= 1 ? 1 : (1 - Math.pow(1 - u, 3)) + .18 * Math.sin(Math.PI * u); };
  // ---- the babies in their cloth (the boy with a blue-grey band, the girl with a rose band): a bundle and a small round head; each is carried in the arms of the one who holds it
  const mkBaby = (sd, band) => { const m = qmk(sd, b => { b.add(G.ico1, '#efe6d0', [0, 0, 0], [.1, .04, .055], [0, 0, 0], .004); b.add(G.ico0, band, [-.01, .012, 0], [.075, .036, .058], [0, 0, 0], .003); b.add(G.ico1, '#c58c60', [.095, .018, 0], [.032, .032, .032], [0, 0, 0], .002); b.add(G.ico0, '#efe6d0', [.088, .034, 0], [.034, .02, .034], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const baby1 = mkBaby(12301, '#7a8fa8'), baby2 = mkBaby(12302, '#c98a8a');
  // ---- the birds: the pigeon (grey with a dark band on the wing), the turtledove (rosy brown with a dark patch on the neck); each sits facing +x
  const mkDove = (sd, col, chest, neck) => { const m = qmk(sd, b => { b.add(G.ico1, col, [0, .06, 0], [.09, .065, .06], [0, 0, 0], .003); b.add(G.ico1, chest, [.03, .05, 0], [.06, .05, .045], [0, 0, 0], .002); b.add(G.ico1, col, [.085, .1, 0], [.034, .034, .032], [0, 0, 0], .002); b.add(G.ico0, neck, [.06, .088, 0], [.03, .022, .035], [0, 0, 0], .002);
    b.add(G.cone5, '#2a2218', [.125, .098, 0], [.012, .03, .012], [0, 0, -Math.PI / 2], .001); b.add(G.tet, col === '#a8aab4' ? '#5a5c68' : '#5a4a3c', [-.1, .055, 0], [.06, .02, .04], [0, 0, .25], .002); b.add(G.ico0, col === '#a8aab4' ? '#6a6c78' : '#8a6a52', [-.01, .082, 0], [.07, .02, .052], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const PIG = ['#a8aab4', '#c8cad2', '#5a6a8a'], TDV = ['#b89a80', '#d8b8a4', '#2a2420'];
  const mkBasket = sd => { const gr = new THREE.Group(); gr.visible = false; g.add(gr); const m = qmk(sd, b => { b.add(G.cylT, '#b08850', [0, 0, 0], [.1, .09, .1], [0, 0, 0], .004); b.add(G.cyl6, '#8a6a3a', [0, .09, 0], [.108, .012, .108], [0, 0, 0], .002); b.add(G.cyl6, '#9a7a44', [0, .035, 0], [.104, .008, .104], [0, 0, 0], .001); b.add(G.cyl6, '#9a7a44', [0, .065, 0], [.105, .008, .105], [0, 0, 0], .001); }); gr.add(m); return gr; };
  const bskA = mkBasket(12401), bskB = mkBasket(12402);        // the first mother's basket (a pigeon and a turtledove) and the poorer woman's basket (two turtledoves, then two pigeons)
  const dvA = [mkDove(12411, ...PIG), mkDove(12412, ...TDV)], dvB1 = [mkDove(12413, ...TDV), mkDove(12414, ...TDV)], dvB2 = [mkDove(12415, ...PIG), mkDove(12416, ...PIG)];
  [[dvA[0], bskA, -.035, 0], [dvA[1], bskA, .04, .1], [dvB1[0], bskB, -.035, 0], [dvB1[1], bskB, .04, .1], [dvB2[0], bskB, -.035, 0], [dvB2[1], bskB, .04, .1]].forEach(([d, bk, dz, ry]) => { bk.add(d); d.position.set(0, .075, dz); d.rotation.y = ry + (dz < 0 ? .5 : -.4); d.scale.setScalar(.8); });
  const basketAt = (gr, f, on) => { gr.visible = !!on && f.group.visible; if (!gr.visible) return; const a = handW(f, 0), b2 = handW(f, 1); gr.position.set((a.x + b2.x) / 2, (a.y + b2.y) / 2 - .09, (a.z + b2.z) / 2); gr.rotation.set(0, f.group.rotation.y, 0); };
  const lvChew = [];
  const crit102 = t => {
    // the lamp by the first home: lit at dusk
    { const k = smooth(60.2, 61.8, t), fl = .9 + .08 * Math.sin(t * 11) + .05 * Math.sin(t * 19 + 1);
      lvFlame.visible = k > .02; lvFlame.scale.set(.012 * k * (1 + .1 * Math.sin(t * 13)), .022 * k * fl, .012 * k); lvFlame.position.set(FLP[0] + .03, FLP[1] - .01 + .01 * k, FLP[2]);
      lvLg1.visible = lvLg2.visible = k > .02; lvLg1.material.opacity = .5 * k * fl; lvLg2.material.opacity = .7 * k * fl;
      homeL.position.set(FLP[0] + .03, FLP[1] + .1, FLP[2] + .0); homeL.color.setRGB(1, .66, .38); homeL.intensity = 1.25 * k * fl; }
    // the stones appear one by one
    STN.forEach(o => { const u = stPop(t, o.t0); o.m.visible = u > .01; if (u > .01) o.m.scale.setScalar(o.sc * u); });
    // the cloth over the laps (the first mother rises at 33.7-34.6 and sits again at the lamp from 60.0)
    lap1.visible = (t >= 2.4 && t < 33.8) || t >= 59.9; lap2.visible = t >= 26.9 && t < 33.3;
  };
  // what the people hold (placed after the figures are posed): the babies and the baskets
  const BABY1 = [[2.4, WIV[0]], [13.0, HB[0]], [15.5, WIV[0]], [33.5, WIV[1]], [59.9, WIV[0]]];       // who holds the boy (12:2-3): his mother, his father on the eighth day, his mother, the older woman while she goes to the entrance, his mother at the lamp
  const BABY2 = [[26.9, WIV[2]]];
  const hand2 = f => { const a = handW(f, 0), b2 = handW(f, 1); return V3((a.x + b2.x) / 2, (a.y + b2.y) / 2, (a.z + b2.z) / 2); };
  const babyHold = (m, sch, on, t, wob) => { m.visible = false; if (!on) return; let i = -1; sch.forEach((q, k) => { if (t >= q[0]) i = k; }); if (i < 0) return; const cur = sch[i][1]; if (!cur.group.visible) return;
    const pos = hand2(cur); if (i > 0 && sch[i - 1][1].group.visible && sch[i - 1][1] !== cur) { const u = smooth(sch[i][0], sch[i][0] + .7, t); if (u < 1) pos.lerp(hand2(sch[i - 1][1]), 1 - u); }
    m.visible = true; m.position.set(pos.x, pos.y + .012, pos.z); m.rotation.set(0, cur.group.rotation.y + wob, .08); };
  const hold102 = t => {
    babyHold(baby1, BABY1, (t >= 2.4 && t < 51.4) || t >= 59.9, t, .03 * Math.sin(t * 1.7));
    babyHold(baby2, BABY2, t >= 26.9 && t < 33.3, t, .03 * Math.sin(t * 1.9 + 1));
    // the baskets and the birds
    basketAt(bskA, WIV[0], t >= 35.0 && t < 45.2); dvA[0].visible = dvA[1].visible = bskA.visible;
    basketAt(bskB, WIV[3], t >= 51.4 && t < 60.0); dvB1.forEach(d => { d.visible = bskB.visible && t < 55.5; }); dvB2.forEach(d => { d.visible = bskB.visible && t >= 55.5; });
    [dvA, dvB1, dvB2].forEach((arr, q) => arr.forEach((d, k) => { if (d.visible) d.rotation.y = (k ? .1 : 0) + (k ? -.4 : .5) + .12 * Math.sin(t * 1.3 + k * 2 + q); }));
  };
