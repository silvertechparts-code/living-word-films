  // ---------------- Leviticus 15 (NRSV-CE 15:1-33): the LORD speaks of bodily discharges that made a person unclean for worship (15:1-2); a man with a discharge is unclean, and so is whatever he sits or lies on; whoever touches it must wash and is unclean until evening (15:2-12);
  // when he is cleansed he waits seven days, washes and bathes in fresh water (15:13); on the eighth day he brings two turtledoves or pigeons to the priest, who offers them (15:14-15); a woman's monthly period makes her unclean for seven days with the same rules for bed and seat (15:19-23);
  // a flow outside her period makes her unclean for as long as it lasts (15:25-27); when it stops she waits seven days, then brings two turtledoves or pigeons and the priest makes atonement for her (15:28-30); the LORD said to keep the Israelites apart from uncleanness so that they do not die through it by defiling his dwelling in their midst (15:31).
  // Cinematic interpretation (Scripture gives none of the pictures): the stools, the bed mats, the basin, the pond, the seven small lamps, the paths of light and the people are a picture, not a Bible quotation; the chapter is told in plain, brief terms and nothing about the body is shown.
  const L15 = { dw: [4.0, 9.4], pond: [8.2, 8.4] };
  const lvFoot = (s, kind) => s.legs.forEach(l => { l.geometry.computeBoundingBox(); const bb = l.geometry.boundingBox, L = -bb.min.y, W = bb.max.x - bb.min.x;
    if (kind === 'pad') { const m = new THREE.Mesh(G.ico0, lamC('#b98a5a')); m.position.set(.006, -L + .012, 0); m.scale.set(W * .85, .022, W * .8); l.add(m); }
    else for (const sz of [-1, 1]) { const m = new THREE.Mesh(G.box, lamC('#2e2018')); m.position.set(.004, -L + .014, sz * W * .28); m.scale.set(W * 1.08, .03, W * .4); m.castShadow = true; l.add(m); } });
  const pop15 = (t, t0, d = .22) => { const u = (t - t0) / d; return u <= 0 ? 0 : u >= 1 ? 1 : (1 - Math.pow(1 - u, 3)) + .16 * Math.sin(Math.PI * u); };
  // ---- a low stool (three legs and a round seat) and a bed mat with a folded blanket and a small pillow: the man's and the woman's
  const mkStool15 = (sd, col) => qmk(sd, b => { b.add(G.cyl6, col, [0, .14, 0], [.1, .02, .1], [0, 0, 0], .003); for (let k = 0; k < 3; k++) { const a = k / 3 * 6.283 + .4; b.box('#5a3a22', [Math.sin(a) * .06, .065, Math.cos(a) * .06], [.018, .13, .018], [Math.cos(a) * .12, 0, -Math.sin(a) * .12], .002); } });
  const mkBed15 = (sd, blanket, band) => qmk(sd, b => { b.box('#6a4a30', [0, .006, 0], [.62, .012, .3], [0, 0, 0], .002); b.box('#c8a46c', [0, .018, 0], [.56, .016, .26], [0, 0, 0], .002); b.box(blanket, [.06, .036, 0], [.34, .026, .24], [0, 0, 0], .003); b.box(band, [.06, .052, 0], [.34, .004, .05], [0, 0, 0], .001); b.add(G.ico0, '#efe6d0', [-.2, .04, 0], [.07, .03, .1], [0, 0, 0], .003); });
  const stl1 = mkStool15(15001, '#a07850'), stl2 = mkStool15(15002, '#a07850'), bed1 = mkBed15(15003, '#7a8fa8', '#efe6d0'), bed2 = mkBed15(15004, '#a8564a', '#efe6d0');
  stl1.position.set(7.0, hC(7.0, 10.32), 10.32); bed1.position.set(7.45, hC(7.45, 10.62), 10.62); bed1.rotation.y = .3;
  stl2.position.set(1.5, hC(1.5, 9.87), 9.87); bed2.position.set(1.0, hC(1.0, 10.35), 10.35); bed2.rotation.y = -.25;
  [stl1, stl2, bed1, bed2].forEach(m => { m.visible = false; g.add(m); });
  // ---- the washing basin near the man's tent (a wide bowl of water) and the cloth in it
  const wbG = qmk(15010, b => { b.add(G.cylT, '#a8683c', [0, 0, 0], [.13, .07, .13], [0, 0, 0], .004); b.add(G.cyl6, '#8a5a30', [0, .07, 0], [.14, .01, .14], [0, 0, 0], .002); }); wbG.visible = false; g.add(wbG);
  const wbW = new THREE.Mesh(new THREE.CircleGeometry(.115, 20), new THREE.MeshLambertMaterial({ color: 0x6aa0c0, emissive: 0x143448, transparent: true, opacity: .95 })); wbW.rotation.x = -Math.PI / 2; wbW.visible = false; g.add(wbW);
  const wbG2 = qmk(15011, b => { b.add(G.cylT, '#a8683c', [0, 0, 0], [.13, .07, .13], [0, 0, 0], .004); b.add(G.cyl6, '#8a5a30', [0, .07, 0], [.14, .01, .14], [0, 0, 0], .002); }); wbG2.visible = false; g.add(wbG2);
  const wbW2 = new THREE.Mesh(new THREE.CircleGeometry(.115, 20), new THREE.MeshLambertMaterial({ color: 0x6aa0c0, emissive: 0x143448, transparent: true, opacity: .95 })); wbW2.rotation.x = -Math.PI / 2; wbW2.visible = false; g.add(wbW2);
  const clothP = qmk(15012, b => { b.box('#efe6d0', [0, 0, 0], [.2, .018, .13], [0, .3, 0], .004); b.box('#d8c9a8', [.03, .012, .01], [.1, .012, .08], [0, -.2, 0], .003); }); clothP.visible = false; g.add(clothP);
  // a cloth hung on a short line to dry, near the woman's tent
  const lineG15 = qmk(15013, b => { b.box('#5a3a22', [-.4, .3, 0], [.03, .6, .03], [0, 0, 0], .004); b.box('#5a3a22', [.4, .3, 0], [.03, .6, .03], [0, 0, 0], .004); b.box('#c8b898', [0, .55, 0], [.8, .008, .008], [0, 0, 0], .001); b.box('#efe6d0', [-.05, .43, 0], [.3, .22, .012], [0, 0, 0], .004); b.box('#a8564a', [-.05, .545, .006], [.31, .012, .02], [0, 0, 0], .001); }); lineG15.position.set(.55, hC(.55, 9.4), 9.4); lineG15.rotation.y = .5; lineG15.visible = false; g.add(lineG15);
  // ---- the pond: the man bathes (the pond itself belongs to the camp of the earlier chapters)
  // ---- the birds and the basket (the two turtledoves or pigeons): the same basket and the same doves as in Episode 104
  const mkBd = (sd, col, chest, neck, tail) => { const m = qmk(sd, b => { b.add(G.ico1, col, [0, .06, 0], [.09, .065, .06], [0, 0, 0], .003); b.add(G.ico1, chest, [.03, .05, 0], [.06, .05, .045], [0, 0, 0], .002); b.add(G.ico1, col, [.085, .1, 0], [.034, .034, .032], [0, 0, 0], .002); b.add(G.ico0, neck, [.06, .088, 0], [.03, .022, .035], [0, 0, 0], .002);
    b.add(G.cone5, '#2a2218', [.125, .098, 0], [.012, .03, .012], [0, 0, -Math.PI / 2], .001); b.add(G.tet, tail, [-.1, .055, 0], [.06, .02, .04], [0, 0, .25], .002); b.add(G.ico0, chest, [-.01, .082, 0], [.07, .02, .052], [0, 0, 0], .002); }); m.visible = false; g.add(m); return m; };
  const mkBskt = sd => { const gr = new THREE.Group(); gr.visible = false; g.add(gr); const m = qmk(sd, b => { b.add(G.cylT, '#b08850', [0, 0, 0], [.1, .09, .1], [0, 0, 0], .004); b.add(G.cyl6, '#8a6a3a', [0, .09, 0], [.108, .012, .108], [0, 0, 0], .002); b.add(G.cyl6, '#9a7a44', [0, .035, 0], [.104, .008, .104], [0, 0, 0], .001); b.add(G.cyl6, '#9a7a44', [0, .065, 0], [.105, .008, .105], [0, 0, 0], .001); }); gr.add(m); return gr; };
  const bskM = mkBskt(15021), bskW = mkBskt(15022);
  const dvM = [mkBd(15023, '#b89a80', '#d8b8a4', '#2a2420', '#5a4a3c'), mkBd(15024, '#a8aab4', '#c8cad2', '#5a6a8a', '#5a5c68')], dvW = [mkBd(15025, '#b89a80', '#d8b8a4', '#2a2420', '#5a4a3c'), mkBd(15026, '#a8aab4', '#c8cad2', '#5a6a8a', '#5a5c68')];
  [[dvM, bskM], [dvW, bskW]].forEach(([ds, bk]) => [[ds[0], -.035, 0], [ds[1], .04, .1]].forEach(([d, dz, ry]) => { bk.add(d); d.position.set(0, .075, dz); d.rotation.y = ry + (dz < 0 ? .5 : -.4); d.scale.setScalar(.8); d.visible = true; }));
  // ---- the seven small lamps that count the seven days (15:13, 15:28): clay lamps in a row at the door of the tent, lit one by one
  const mkLamps = (x0, z0) => Array.from({ length: 7 }, (_, k) => { const x = x0 + .15 * k, z = z0 + .02 * Math.sin(k * 1.7), m = qmk(15030 + k + Math.round(x0 * 10), b => { b.add(G.cylT, '#9a6a3a', [0, 0, 0], [.034, .03, .034], [0, 0, 0], .003); b.add(G.cyl6, '#8a5a2a', [.03, .018, 0], [.018, .01, .018], [0, 0, 0], .002); }, false);
    m.position.set(x, hC(x, z), z); m.visible = false; g.add(m);
    const fl = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#ffd070', toneMapped: false })); fl.visible = false; g.add(fl);
    const gl = spriteGlow(x + .03, hC(x, z) + .06, z, .32, 0xffb060, 0); gl.visible = false; g.add(gl); return { m, fl, gl, x, z, y: hC(x, z) }; });
  const LMP15A = mkLamps(6.35, 10.95), LMP15B = mkLamps(.65, 10.0);
  // ---- the paths of light: from the dwelling to the door of every tent, the same light on every doorway (15:31: God dwells in the midst of his people)
  const rayTex = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 32; const x = c.getContext('2d'), gr = x.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, 'rgba(255,226,150,.9)'); gr.addColorStop(1, 'rgba(255,226,150,.22)'); x.fillStyle = gr; x.fillRect(0, 0, 256, 32);
    x.globalCompositeOperation = 'destination-in'; const g2 = x.createLinearGradient(0, 0, 0, 32); g2.addColorStop(0, 'rgba(0,0,0,0)'); g2.addColorStop(.5, 'rgba(0,0,0,1)'); g2.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g2; x.fillRect(0, 0, 256, 32); return new THREE.CanvasTexture(c); })();
  const TENTD15 = [10, 42, 76, 110, 144, 176, 206, 232, 324, 352];
  const TDOOR = TENTD15.map((d, k) => { const a = d * Math.PI / 180, cx = 4.0 + (2.85 + .18 * (k % 2)) * Math.cos(a), cz = 8.9 + (2.2 + .1 * (k % 3)) * Math.sin(a), dx = L15.dw[0] - cx, dz = L15.dw[1] - cz, L = Math.hypot(dx, dz); return { k, x: cx + dx / L * .95, z: cz + dz / L * .95, cx, cz }; }).filter(o => ![2, 3, 4].includes(o.k));
  const RAYS = TDOOR.map(o => { const dx = o.x - L15.dw[0], dz = o.z - L15.dw[1], L = Math.hypot(dx, dz), grp = new THREE.Group(), m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: rayTex, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
    m.rotation.x = -Math.PI / 2; m.scale.set(L, .26, 1); m.position.set(L / 2, 0, 0); grp.add(m); grp.rotation.y = Math.atan2(-dz, dx); const gy = hC((o.x + L15.dw[0]) / 2, (o.z + L15.dw[1]) / 2); grp.position.set(L15.dw[0], gy + .02, L15.dw[1]); grp.visible = false; grp.renderOrder = 6; g.add(grp); return { grp, m }; });
  const crit105 = t => {
    // the stools, the bed mats, the basins and the line appear with the story and stay
    stl1.visible = bed1.visible = t >= 0 && t < 50.9; stl2.visible = bed2.visible = t >= 29.0;
    wbG.visible = wbW.visible = t >= 12.9 && t < 17.7; wbG.position.set(6.55, hC(6.55, 11.3), 11.3); wbW.position.set(6.55, hC(6.55, 11.3) + .081, 11.3);
    wbG2.visible = wbW2.visible = t >= 29.0 && t < 42.6; wbG2.position.set(1.95, hC(1.95, 10.1), 10.1); wbW2.position.set(1.95, hC(1.95, 10.1) + .081, 10.1);
    lineG15.visible = t >= 29.0 && t < 42.6;
    // the seven lamps of the man (19.0-23.4) and of the woman (43.5-45.3): lit one by one
    [[LMP15A, 19.04, 23.4], [LMP15B, 43.55, 45.3]].forEach(([ls, t0, t1]) => ls.forEach((o, k) => { const on = t >= t0 - .25 + (t1 === 23.4 ? .3 : .22) * k && t < t1, lit = smooth(t0 + (t1 === 23.4 ? .3 : .22) * k, t0 + .15 + (t1 === 23.4 ? .3 : .22) * k, t), fl = .9 + .1 * Math.sin(t * 11 + k * 2);
      o.m.visible = t >= t0 - .6 && t < t1; o.fl.visible = o.gl.visible = on && lit > .02 && t < t1; if (o.fl.visible) { o.fl.position.set(o.x + .03, o.y + .05, o.z); o.fl.scale.set(.011, .02 * fl * lit, .011); o.gl.material.opacity = .6 * lit * fl; } }));
    // the paths of light from the dwelling to every doorway: at the beginning (the LORD speaks), at the end (God dwells in the midst of his people)
    const rk = Math.max(ON(t, 0.4, 1.2, 4.0, 5.6), ON(t, 51.2, 52.6, 61.6, 62.9));
    RAYS.forEach((o, k) => { const u = smooth(.4 + .08 * k, .9 + .08 * k, t) * ON(t, 0.4, 1.2, 4.0, 5.6) + smooth(52.3 + .12 * k, 53.0 + .12 * k, t) * (1 - smooth(62.0, 62.9, t)) * (t >= 51.0 ? 1 : 0); o.grp.visible = u > .01; o.m.material.opacity = .62 * u * (.9 + .1 * Math.sin(t * 3 + k)); });
  };
