  // ================================ the acts (Exodus 29)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only a few of it are in this episode)
  const DE8 = faceTo([0, 0], [1, 0]), DW8 = faceTo([0, 0], [-1, 0]), DS8 = faceTo([0, 0], [0, 1]), DN8 = faceTo([0, 0], [0, -1]);   // east, west, south, north
  const lerpA = (a, b, u) => a + (b - a) * u;
  const aOne0 = k => k > .001 ? { a0x: -2.0 * k, a0z: .2 * k } : {};                                   // the left arm raised in front: to pour
  // ---- the people: Aaron, his four sons and Moses (29:1-9); the same figures, the same colours and the same garments as in Episode 78
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const AAR = PROPT(5801, { pants: '#9a8664', top: '#8a7a5a', hair: '#6a665e', beard: '#7a766c', cloth: null }, .3);
  const SONP = [PROPT(5811, { pants: '#9a8664', top: '#8a7a5a', hair: '#241610', beard: '#2a1a10', cloth: null }, .27), PROPT(5812, { pants: '#9a8664', top: '#867456', hair: '#241610', skin: '#b88a60', cloth: null }, .27),
    PROPT(5813, { pants: '#9a8664', top: '#8a7a5a', hair: '#2a1a10', beard: '#2a1a10', skin: '#a8754c', cloth: null }, .27), PROPT(5814, { pants: '#9a8664', top: '#867456', hair: '#2a1a10', skin: '#b08058', cloth: null }, .27)];
  // the places: the court of Exodus 27 (the altar (10.35, 4.95), the entrance of the tent at x 9.2); the washing, the dressing and the anointing at the north end of the entrance, the row of the five priests north of the altar
  const MP2 = [5.45, 5.3];                                   // Moses at the foot of the mountain while the LORD speaks (29:1)
  const AP2 = [9.85, 4.25], MPA = [9.45, 4.25];              // Aaron's place and Moses' place (the same as in Episode 78)
  const ROW9 = [[10.2, 3.95], [10.5, 3.95], [10.8, 3.95], [11.1, 3.95], [11.4, 3.95]];   // the five priests in a row: Aaron, Nadab, Abihu, Eleazar, Ithamar
  const LAM19 = [9.62, 5.06], LAM29 = [9.56, 4.8];             // the two lambs at the entrance of the tent (29:38-42)
  const OFP9 = [9.78, 4.58], LOF9 = [9.78, 4.98];              // the morning and the twilight offering: Aaron, the lamb
  const FLA9 = [10.02, 4.2];                                  // the flour and the oil: Aaron east of the stand
  const WNA9 = [9.8, 4.5];                                    // the wine: Aaron at the north-west of the altar
  const GLM9 = [9.5, 4.55], GLA9 = [9.5, 5.3];                 // Moses and Aaron before the entrance while the LORD speaks (29:42-46)
  // Moses: at the foot of the mountain (0-2.3), beside Aaron for the washing, the dressing and the anointing (2.3-14.2), before the entrance at the end (44.9-62.9)
  const MOR = route(0, MP2).wait(2.25); MOR.keys.push([2.3, MPA[0], MPA[1], 'L']); MOR.wait(14.2); MOR.keys.push([44.9, GLM9[0], GLM9[1], 'L']); MOR.wait(63.0);
  act(MO, MOR.keys, { show: t => t < 14.2 || t >= 44.9, sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.3) return toP([p.x, p.z], [7.2, -.6]); if (tt < 14.2) return toP([p.x, p.z], AP2) + .02 * Math.sin(tt * .6); return DW8 + .04 * Math.sin(tt * .5); },
    ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, .6, 1.0, 1.9, 2.3)), aOne0(ON(tt, 5.1, 5.5, 6.8, 7.2) + ON(tt, 12.2, 12.6, 13.8, 14.1)), aO(.28 * ON(tt, 45.6, 46.3, 52.0, 53.0))) });
  // Aaron: he comes into the court with his sons (2.3-5.0), is washed (5.0-8.5), dressed (8.5-11.2) and anointed (11.2-14.2), joins his sons in the row (15.0-16.1), stands in the row until 29.2; then he serves at the altar alone
  const ARR = route(2.3, [11.6, 4.2]).go(.7, AP2).wait(14.6).go(.5, ROW9[0]).wait(29.2);
  ARR.keys.push([33.9, OFP9[0], OFP9[1], 'L']); ARR.wait(37.95); ARR.keys.push([38.0, FLA9[0], FLA9[1], 'L']); ARR.wait(41.85); ARR.keys.push([41.9, WNA9[0], WNA9[1], 'L']); ARR.wait(44.85); ARR.keys.push([44.9, GLA9[0], GLA9[1], 'L']); ARR.wait(63.0);
  act(AAR, ARR.keys, { show: t => t >= 2.3 && !(t >= 29.2 && t < 33.9), sp: 6,
    face: (tt, p) => { if (p.mv) return null;
      if (tt < 5.0) return DW8;
      if (tt < 14.7) return lerpA(DW8, DS8, smooth(4.9, 5.4, tt));
      if (tt < 29.2) return DS8 + .02 * Math.sin(tt * .5);
      if (tt < 33.9) return DS8;
      if (tt < 38.0) return DS8;                       // the offering of the lamb: facing the lamb in the south
      if (tt < 41.9) return DW8;                       // the flour: facing the stand in the west
      if (tt < 44.9) return toP([p.x, p.z], [10.1, 4.72]);   // the wine: facing the altar
      return DW8 + .03 * Math.sin(tt * .5); },
    ex: tt => mixA({ lx: .01 * Math.sin(tt * 1.1) }, aF(.3 * ON(tt, 22.0, 22.6, 24.0, 24.6)), aO(.25 * ON(tt, 26.6, 27.2, 28.4, 29.0)), aOne0(ON(tt, 40.2, 40.6, 41.5, 41.9) + ON(tt, 42.3, 42.7, 43.8, 44.2))) });
  // his sons: they come in behind him (2.3-5.0) and stand in the row (5.0-29.2)
  SONP.forEach((f, k) => { const rt = route(2.3, [12.1 + .32 * k, 3.95]).go(.7, ROW9[k + 1]).wait(29.2);
    act(f, rt.keys, { show: t => t >= 2.3 && t < 29.2, sp: 6, ph: k * 1.9,
      face: (tt, p) => { if (p.mv) return null; return DS8 + .05 * Math.sin(tt * .5 + k); },
      ex: tt => mixA({ lx: .01 }, aF(.28 * ON(tt, 7.0, 7.6, 14.5, 15.0) + .28 * ON(tt, 19.4, 20.0, 23.0, 23.6)), aO(.25 * ON(tt, 26.7 + .05 * k, 27.3, 28.4, 29.0))) }); });
  // the two lambs of the daily offering (29:38): standing calmly at the entrance of the tent; no killing and no blood are shown or described
  const lamb1 = addAn(makeSheep(rng(7901)), [[0, LAM19[0], LAM19[1], 'L'], [33.9, LOF9[0], LOF9[1], 'L'], [35.5, LAM19[0], LAM19[1], 'L']], { sc: .46, show: t => (t >= 29.2 && t < 35.5), hd: faceTo(LAM19, [AX, AZ]), hw: .08 });
  const lamb2 = addAn(makeSheep(rng(7902)), [[0, LAM29[0], LAM29[1], 'L'], [35.5, LOF9[0], LOF9[1], 'L'], [38.0, LAM29[0], LAM29[1], 'L']], { sc: .46, show: t => (t >= 29.2 && t < 33.9) || (t >= 35.5 && t < 38.0), hd: faceTo(LAM29, [AX, AZ]), hw: .08 });
  // ---- what is added to the figures: Aaron's garments (the garments of Exodus 28, put on one after the other while the narration says "dressed in the sacred garments", 8.55-10.9), the tunics, sashes and caps of his sons,
  // the water, the oil and the wine, the light on the priests when they are consecrated (a pure function of t; it runs after the actors have been posed)
  let AD = null, SD = null, HAL = null, DFL = null;
  const SASH = ['#40399a', '#7a3a90', '#b3302a', '#40399a'];
  const _jv = new THREE.Vector3(), _tp = new THREE.Vector3(), _dv = new THREE.Vector3(), _tv = new THREE.Vector3();
  const popT = (m, u) => { m.visible = u > .01; m.scale.setScalar(.9 + .1 * smooth(0, 1, u)); };
  // a jar in a hand, tilted to pour in the direction (dx, dz), and a thin stream from its mouth to the point tp (world); the stream draws back into the target when it stops
  const pourJar = (f, jar, str, gl, dx, dz, tilt, tp, sOn, maxL) => {
    if (!f.group.visible) { jar.visible = false; str.visible = false; gl.visible = false; return; }
    f.group.updateMatrixWorld(true);
    _dv.set(dx, 0, dz).normalize().multiplyScalar(.55).add(_tv.set(0, -.2 - .8 * tilt, 0)); hold(f, 0, jar, [_dv.x, _dv.y, _dv.z], true);
    jar.updateMatrixWorld(true); jar.localToWorld(_jv.set(0, -.097, 0));
    const len = _jv.distanceTo(tp), sL = Math.min(len, maxL) * nsm(sOn);
    str.visible = sOn > .02 && len > .01; str.material.opacity = 1; _dv.copy(_jv).sub(tp).normalize().multiplyScalar(sL / 2); str.position.copy(tp).add(_dv); str.scale.set(.011, .011, sL); str.lookAt(tp);
    gl.visible = sOn > .02; gl.position.copy(tp); gl.material.opacity = .85 * sOn * (.9 + .1 * Math.sin(tt9 * 9)); };
  let tt9 = 0;
  const post79 = t => {
    tt9 = t;
    if (!AD) { AD = dressAaron(AAR); SD = SONP.map((f, k) => dressSon(f, SASH[k], k));
      HAL = [AAR, ...SONP].map((f, k) => { const s = spriteGlow(0, 1.18, 0, .9, '#ffe2a8', 0); s.visible = false; f.group.add(s); return s; });
      DFL = spriteGlow(0, .55, 0, 1.5, '#ffe2a8', 0); DFL.visible = false; AAR.group.add(DFL); }
    // Aaron's garments: robe and sleeves (9.05), ephod with its two onyx stones (9.55), breastpiece (10.1), turban with the plate (10.6)
    const uR = smooth(9.05, 9.4, t), uE = smooth(9.55, 9.9, t), uB = smooth(10.1, 10.45, t), uT = smooth(10.6, 10.9, t);
    AD.grp.visible = t >= 9.0; AD.robe.visible = uR > .01; AD.hem.visible = uR > .01; AD.sleeves.forEach(m => { m.visible = uR > .01; });
    AD.eph.visible = uE > .01; AD.onyx.forEach(m => { m.visible = uE > .01; }); AD.bp.grp.visible = uB > .01; AD.tur.visible = uT > .01; AD.plate.visible = uT > .01;
    AD.robe.scale.setScalar(.9 + .1 * uR); AD.hem.scale.setScalar(.9 + .1 * uR); AD.eph.scale.setScalar(.9 + .1 * uE); AD.bp.grp.scale.setScalar(.9 + .1 * uB); AD.tur.scale.setScalar(.9 + .1 * uT);
    { const pul = .85 + .15 * Math.sin(t * 6.3), lit = smooth(10.3, 11.2, t) * (1 - .35 * smooth(14.2, 16.0, t)); AD.bp.glows.forEach((s, k) => { s.material.opacity = .62 * lit * (.85 + .15 * Math.sin(t * 6.3 + k * .9)); }); AD.bp.halo.material.opacity = .3 * lit * pul; AD.bp.marks.forEach(m => { m.visible = true; }); }
    AD.bellGl.forEach(s => { s.visible = false; }); AD.plGl.material.opacity = .45 * ON(t, 10.7, 11.0, 11.6, 12.2); AD.plGl.visible = AD.plGl.material.opacity > .01;
    { const fl = ON(t, 9.05, 9.2, 9.5, 9.8) + ON(t, 9.55, 9.7, 10.0, 10.3) + ON(t, 10.1, 10.25, 10.55, 10.9) + ON(t, 10.6, 10.75, 11.0, 11.3); DFL.visible = fl > .01 && AAR.group.visible; DFL.material.opacity = .42 * Math.min(1, fl); }
    // his sons: tunic (16.55), sash (17.6) and cap (18.25), as the narration names them
    SD.forEach((o, k) => { o.grp.visible = SONP[k].group.visible;
      const ut = smooth(16.55, 16.95, t), us = smooth(17.6 + .05 * k, 18.0 + .05 * k, t), uc = smooth(18.25 + .05 * k, 18.65 + .05 * k, t);
      o.tunic.visible = ut > .01; o.sl.forEach(m => { m.visible = ut > .01; }); o.sh.visible = us > .01; o.sh.scale.set(1 + .25 * (1 - us), 1, 1 + .25 * (1 - us)); o.cap.visible = uc > .01; o.cap.position.y = .2 * (1 - uc); });
    // the consecration (26.5-28.7): a warm light gathers over the five priests
    HAL.forEach((s, k) => { const a = ON(t, 26.5 + .08 * k, 27.3 + .08 * k, 28.2, 29.0); s.visible = a > .01 && [AAR, ...SONP][k].group.visible; s.material.opacity = .6 * a * (.9 + .1 * Math.sin(t * 5 + k)); });
    // the water (5.2-7.1): Moses pours it over Aaron's head
    { const on = t >= 5.0 && t < 7.4, sOn = ON(t, 5.45, 5.75, 6.85, 7.2), pt = smooth(5.2, 5.6, t) * (1 - smooth(6.9, 7.3, t));
      if (on && MO.group.visible) { AAR.group.updateMatrixWorld(true); AAR.group.localToWorld(_tp.set(0, 1.13, .02)); pourJar(MO, waJar, waStr, waGl, AP2[0] - MPA[0], AP2[1] - MPA[1], pt, _tp, sOn, .35); waStr.material.color.set(0xb4e0f8); }
      else { waJar.visible = false; waStr.visible = false; waGl.visible = false; } }
    // the anointing (29:7): the oil is poured on his head (12.7-14.0)
    { const on = t >= 12.2 && t < 14.2, sOn = ON(t, 12.75, 13.05, 13.85, 14.15), pt = smooth(12.4, 12.8, t) * (1 - smooth(13.9, 14.2, t));
      if (on && MO.group.visible) { AAR.group.updateMatrixWorld(true); AAR.group.localToWorld(_tp.set(0, 1.13, .02)); pourJar(MO, anJar, anoStr, anoGl, AP2[0] - MPA[0], AP2[1] - MPA[1], pt, _tp, sOn, .35); }
      else if (!(t >= 40.2 && t < 42.0)) { anJar.visible = false; anoStr.visible = false; anoGl.visible = false; } }
    // the oil on the flour (29:40): Aaron pours the oil into the bowl on the stand (40.4-41.8)
    { const on = t >= 40.0 && t < 42.0, sOn = ON(t, 40.45, 40.75, 41.55, 41.85), pt = smooth(40.2, 40.6, t) * (1 - smooth(41.6, 41.95, t));
      if (on && AAR.group.visible) { _tp.set(FLP9[0], FC + .185, FLP9[1]); pourJar(AAR, anJar, anoStr, anoGl, FLP9[0] - FLA9[0], FLP9[1] - FLA9[1], pt, _tp, sOn, .3); flOil.visible = sOn > .02; flOil.material.opacity = .6 * sOn; } else flOil.visible = false; }
    // the wine (29:40): Aaron pours it out at the altar (42.4-43.9)
    { const on = t >= 42.2 && t < 44.3, sOn = ON(t, 42.55, 42.85, 43.75, 44.1), pt = smooth(42.3, 42.7, t) * (1 - smooth(43.8, 44.2, t));
      if (on && AAR.group.visible) { _tp.set(AX - .27, FC + .06, AZ - .27); pourJar(AAR, wiJar, wiStr, wiGl, 10.1 - WNA9[0], 4.72 - WNA9[1], pt, _tp, sOn, .3); }
      else { wiJar.visible = false; wiStr.visible = false; wiGl.visible = false; } }
  };
