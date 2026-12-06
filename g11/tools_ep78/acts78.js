  // ================================ the acts (Exodus 28)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only a few of it are in this episode)
  const DE8 = faceTo([0, 0], [1, 0]), DW8 = faceTo([0, 0], [-1, 0]), DS8 = faceTo([0, 0], [0, 1]);   // east, west, south
  const lerpA = (a, b, u) => a + (b - a) * u;
  const aOne0 = k => k > .001 ? { a0x: -2.0 * k, a0z: .2 * k } : {};                                   // the left arm raised in front: to pour
  const aWork = (tt, ph) => ({ a0x: -.85 + .12 * Math.sin(tt * 4.6 + ph), a1x: -.85 + .12 * Math.sin(tt * 4.6 + ph + 2.1), a0z: .18, a1z: -.18 });
  // ---- the people: Aaron (the line, then the garments), his four sons, the workers, and Moses
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const AAR = PROPT(5801, { pants: '#9a8664', top: '#8a7a5a', hair: '#6a665e', beard: '#7a766c', cloth: null }, .3);
  const SONP = [PROPT(5811, { pants: '#9a8664', top: '#8a7a5a', hair: '#241610', beard: '#2a1a10', cloth: null }, .27), PROPT(5812, { pants: '#9a8664', top: '#867456', hair: '#241610', skin: '#b88a60', cloth: null }, .27),
    PROPT(5813, { pants: '#9a8664', top: '#8a7a5a', hair: '#2a1a10', beard: '#2a1a10', skin: '#a8754c', cloth: null }, .27), PROPT(5814, { pants: '#9a8664', top: '#867456', hair: '#2a1a10', skin: '#b08058', cloth: null }, .27)];
  // Moses: at the foot of the mountain while the LORD speaks and the priests are brought near (0-9.1), then at Aaron's side for the anointing (56.2-62.9)
  const MP2 = [5.45, 5.3], MOL = [5.45, 6.3];
  const AP2 = [9.85, 4.25], MPA = [9.45, 4.25];
  const MOR = route(0, MP2).wait(9.1); MOR.keys.push([56.2, MPA[0], MPA[1], 'L']); MOR.wait(63.0);
  act(MO, MOR.keys, { show: t => t < 9.1 || t >= 56.2, sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.4) return toP([p.x, p.z], [7.2, -.6]); if (tt < 9.2) return toP([p.x, p.z], MOL) + .03 * Math.sin(tt * .6); return toP([p.x, p.z], AP2); },
    ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 0.6, 1.0, 1.9, 2.3)), aO(.28 * ON(tt, 3.0, 3.6, 8.2, 8.9)), aOne0(ON(tt, 56.7, 57.2, 59.4, 59.9))) });
  // Aaron: brought near with his sons (28:1), then in the garments (28:6-38): into the holy place, out again, in again, and out to his place in the court
  const ARR = route(2.3, [MOL[0], 7.7]).go(.4, MOL).wait(9.1); ARR.keys.push([29.8, 9.85, 4.83, 'L']);
  ARR.wait(30.4).go(.42, [9.05, 4.83]).go(.4, [8.45, 4.95]).wait(37.2).go(.5, [9.0, 4.83]).go(.5, [9.7, 4.83]).wait(42.9).go(.5, [9.05, 4.83]).go(.5, [8.85, 4.9]).wait(45.0).go(.5, [9.3, 4.83]).go(.5, AP2).wait(63.0);
  const DNE8 = faceTo([0, 0], [AP2[0] - 9.3, AP2[1] - 4.83]);
  act(AAR, ARR.keys, { show: t => (t >= 2.3 && t < 9.1) || t >= 29.8, sp: 6,
    face: (tt, p) => { if (p.mv) return null;
      if (tt < 9.2) return toP([p.x, p.z], MP2) + .03 * Math.sin(tt * .5);
      if (tt < 34.8) return DW8;
      if (tt < 39.0) return lerpA(DW8, DE8, smooth(34.8, 35.5, tt));
      if (tt < 42.0) return DE8;
      if (tt < 43.0) return lerpA(DE8, DW8, smooth(42.2, 42.8, tt));
      if (tt < 44.76) return DW8;
      if (tt < 46.0) return lerpA(DW8, DE8, smooth(44.76, 44.99, tt));
      if (tt < 56.0) return lerpA(DNE8, DS8, smooth(47.5, 48.05, tt));
      return lerpA(DS8, DW8, smooth(56.1, 56.6, tt)); },
    ex: tt => mixA({ lx: .01 * Math.sin(tt * 1.1) + .2 * ON(tt, 57.1, 57.6, 59.3, 59.8) }, aO(.4 * ON(tt, 35.6, 36.2, 37.0, 37.5)), aF(.25 * ON(tt, 54.8, 55.4, 56.0, 56.5))) });
  // his sons: in the line (2.3-9.1), then in the court in their tunics, sashes and caps (51.3-62.9)
  const SX = [4.99, 5.21, 5.69, 5.91], SC = [[10.85, 3.9], [11.15, 3.9], [11.45, 3.9], [11.75, 3.9]];
  SONP.forEach((f, k) => { const rt = route(2.3 + .1 * k, [SX[k], 7.7]).go(.4, [SX[k], MOL[1]]).wait(9.1); rt.keys.push([51.3, SC[k][0], SC[k][1], 'L']); rt.wait(63.0);
    act(f, rt.keys, { show: t => (t >= 2.3 && t < 9.1) || t >= 51.3, sp: 6, ph: k * 1.9,
      face: (tt, p) => { if (p.mv) return null; if (tt < 9.2) return toP([p.x, p.z], MP2) + .03 * Math.sin(tt * .6 + k); return DS8 + .05 * Math.sin(tt * .5 + k); },
      ex: tt => mixA({ lx: .01 }, aF(.3 * ON(tt, 51.6, 52.2, 63.0, 64.0))) }); });
  // the workers of the workshop (28:3: "all who have skill"): at the table, at the loom
  const WKW = [[HB[3], [WKP[0] - .45, WKP[1] + .5], 0], [HB[11], [WKP[0] + .35, WKP[1] + .5], 1], [HB[4], [WKP[0] - .25, WKP[1] - .5], 2], [HB[12], [WKP[0] + .45, WKP[1] - .5], 3], [HB[5], [WKP[0] + 1.02, WKP[1] + .38], 4]];
  WKW.forEach(([f, p, i]) => { const rt = route(8.5, p).wait(30.5), tc = i === 4 ? [WKP[0] + 1.02, WKP[1] - .12] : [WKP[0], WKP[1]];
    act(f, rt.keys, { show: W_(8.5, 16.4), sp: 6, ph: i * 1.7, face: (tt, q) => toP([q.x, q.z], tc) + .05 * Math.sin(tt * .7 + i), ex: tt => mixA({ lx: .02 + .015 * Math.sin(tt * 4.6 + i) }, aWork(tt, i * 1.3)) }); });
  // ---- what is added to the figures, and the anointing (a pure function of t; it runs after the actors have been posed)
  let AD = null, SD = null;
  const SASH = ['#40399a', '#7a3a90', '#b3302a', '#40399a'];
  const _jv = new THREE.Vector3(), _tp = new THREE.Vector3(), _dv = new THREE.Vector3();
  const post78 = t => {
    if (!AD) { AD = dressAaron(AAR); SD = SONP.map((f, k) => dressSon(f, SASH[k], k)); }
    const sh = nsm;
    // Aaron's garments (the ephod, the breastpiece, the robe, the turban) from the moment he comes to the sanctuary
    AD.grp.visible = t >= 29.8; AD.sleeves.forEach(m => { m.visible = t >= 29.8; });
    { const lit = smooth(33.4, 34.6, t), pul = .85 + .15 * Math.sin(t * 6.3); AD.bp.glows.forEach((s, k) => { s.material.opacity = .62 * lit * (.85 + .15 * Math.sin(t * 6.3 + k * .9)); }); AD.bp.halo.material.opacity = .32 * lit * pul; AD.bp.marks.forEach(m => { m.visible = true; }); }
    AD.bellGl.forEach((s, k) => { const a = ON(t, 39.75, 40.1, 42.7, 43.1) * .9 + ON(t, 43.1, 43.4, 46.4, 46.9) * (.45 + .45 * Math.sin(t * 13 + k * 1.7)) + ON(t, 37.4, 37.7, 39.7, 40.0) * (.3 + .3 * Math.sin(t * 13 + k * 1.7)); s.material.opacity = Math.max(0, a) * .85; s.visible = a > .01; });
    AD.plGl.material.opacity = .55 * ON(t, 48.1, 48.6, 51.2, 51.8); AD.plGl.visible = AD.plGl.material.opacity > .01;
    // the sons: tunic (52.45), sash (53.2) and cap (53.95), as the narration names them
    SD.forEach((o, k) => { o.grp.visible = t >= 51.3;
      const ut = smooth(52.45, 52.85, t), us = smooth(53.2 + .05 * k, 53.6 + .05 * k, t), uc = smooth(53.95 + .05 * k, 54.35 + .05 * k, t);
      o.tunic.visible = ut > .01; o.sl.forEach(m => { m.visible = ut > .01; }); o.sh.visible = us > .01; o.sh.scale.set(1 + .25 * (1 - us), 1, 1 + .25 * (1 - us)); o.cap.visible = uc > .01; o.cap.position.y = .2 * (1 - uc); });
    // the anointing (28:41): Moses pours the oil on Aaron's head
    const an = t >= 56.7 && t < 63.0, hv = t >= 56.7;
    if (an && MO.group.visible) { MO.group.updateMatrixWorld(true); AAR.group.updateMatrixWorld(true);
      _dv.set(AP2[0] - MPA[0], 0, AP2[1] - MPA[1]).normalize(); const pt = smooth(57.0, 57.5, t) * (1 - smooth(59.5, 59.9, t));
      _dv.multiplyScalar(.55).add(new THREE.Vector3(0, -.2 - .8 * pt, 0)); hold(MO, 0, anJar, [_dv.x, _dv.y, _dv.z], true);
      anJar.updateMatrixWorld(true); anJar.localToWorld(_jv.set(0, -.097, 0)); AAR.group.localToWorld(_tp.set(0, 1.13, .02));
      const sOn = ON(t, 57.25, 57.55, 59.35, 59.75); const len = _jv.distanceTo(_tp);
      anoStr.visible = sOn > .02 && len > .01; anoStr.material.opacity = 1; const sL = Math.min(len, .35) * sh(sOn); _dv.copy(_jv).sub(_tp).normalize().multiplyScalar(sL / 2); anoStr.position.copy(_tp).add(_dv); anoStr.scale.set(.011, .011, sL); anoStr.lookAt(_tp);   // the stream ends on his head and, when it stops, draws back into it
      anoGl.visible = sOn > .02; anoGl.position.copy(_tp); anoGl.material.opacity = .85 * sOn * (.9 + .1 * Math.sin(t * 9)); }
    else { anJar.visible = false; anoStr.visible = false; anoGl.visible = false; }
  };
