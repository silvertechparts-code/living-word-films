  // ================================ the acts (Exodus 30)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only a few of it are in this episode)
  const DE8 = faceTo([0, 0], [1, 0]), DW8 = faceTo([0, 0], [-1, 0]), DS8 = faceTo([0, 0], [0, 1]), DN8 = faceTo([0, 0], [0, -1]);   // east, west, south, north
  const lerpA = (a, b, u) => a + (b - a) * u;
  const aOne0 = k => k > .001 ? { a0x: -2.0 * k, a0z: .2 * k } : {};                                   // the left arm raised in front: to pour
  const aPut = k => k > .001 ? { a0x: -1.3 * k, a0z: .1 * k } : {};                                     // the left arm forward: to put a coin on the table
  const aDip = k => k > .001 ? { a0x: -1.05 * k, a1x: -1.05 * k, a0z: .12 * k, a1z: -.12 * k } : {};    // both hands forward and down: into the water of the basin
  // ---- the people: Aaron, his four sons and Moses (the same figures, colours and garments as in Episodes 78 and 79), the men of the census, a rich man and a poor man
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const AAR = PROPT(5801, { pants: '#9a8664', top: '#8a7a5a', hair: '#6a665e', beard: '#7a766c', cloth: null }, .3);
  const SONP = [PROPT(5811, { pants: '#9a8664', top: '#8a7a5a', hair: '#241610', beard: '#2a1a10', cloth: null }, .27), PROPT(5812, { pants: '#9a8664', top: '#867456', hair: '#241610', skin: '#b88a60', cloth: null }, .27),
    PROPT(5813, { pants: '#9a8664', top: '#8a7a5a', hair: '#2a1a10', beard: '#2a1a10', skin: '#a8754c', cloth: null }, .27), PROPT(5814, { pants: '#9a8664', top: '#867456', hair: '#2a1a10', skin: '#b08058', cloth: null }, .27)];
  const RICH = PROPT(5821, { pants: '#efe6d0', top: '#5a3a7a', cloth: '#efe6d0', mantle: '#c8a040', sash: '#d8b048', hair: '#241610', beard: '#2a1a10', skin: '#b08058' }, .46);
  const POOR = PROPT(5822, { pants: '#d8c9a8', top: '#9a8a6a', cloth: null, sash: '#7a6a4a', hair: '#241610', skin: '#a8714a' }, .4);
  // ---- the places: the foot of the mountain, the table of the census west of the court, the altar of incense in the holy place, the basin, the table of the spices in the court, the entrance of the tent, the row of the priests
  const MP2 = [5.45, 5.3];                                       // Moses at the foot of the mountain while the LORD speaks (30:1)
  const INA8 = [INC8[0], INC8[1] + .26];                         // Aaron south of the altar of incense, facing north
  const MOC8 = [CT8[0] + .36, CT8[1]];                           // Moses behind the table of the census
  const QP8 = (k, dz = 0) => [CT8[0] - .31 - .42 * k, CT8[1] + dz];   // the men in front of the table: k = 0 is the front
  const MOB8 = [BSN[0], BSN[1] + .36];                           // Moses pours the water into the basin from the south
  const AAB8 = [BSN[0], BSN[1] - .3];                            // Aaron north of the basin, his sons around it
  const SNB8 = [[BSN[0] - .21, BSN[1] - .21], [BSN[0] + .21, BSN[1] - .21], [BSN[0] - .3, BSN[1]], [BSN[0] + .26, BSN[1] + .02]];
  const MOS8 = [SPT8[0] + .15, SPT8[1] - .3];                      // Moses behind the table of the spices (north of it), facing south
  const MOT8 = [9.5, 4.55];                                      // Moses before the entrance of the tent
  const ROW8 = [[10.2, 3.95], [10.5, 3.95], [10.8, 3.95], [11.1, 3.95], [11.4, 3.95]];   // the five priests in a row: Aaron, Nadab, Abihu, Eleazar, Ithamar
  const MPA8 = [9.78, 3.95];                                     // Moses west of Aaron, who is anointed
  // a place for every time window: [t0, t1, [x, z]]; the jump to the next place falls in the millisecond before the cut (the shots are hard cuts)
  const plc8 = segs => { const ks = []; segs.forEach(([t0, t1, p], i) => { const nx = segs[i + 1];
      ks.push([i === 0 ? t0 : t0 - .001, p[0], p[1], 'L']); ks.push([nx ? Math.min(t1, nx[0] - .002) : t1, p[0], p[1], 'L']); }); return ks; };
  const within8 = segs => t => segs.some(([a, b]) => t >= a && t < b);
  const MOSEG = [[0, 2.3, MP2], [9.1, 23.2, MOC8], [23.2, 26.5, MOB8], [31.2, 37.8, MOS8], [37.8, 39.5, MOT8], [41.2, 44.9, MPA8], [44.9, 55.7, MOS8]];
  act(MO, plc8(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.3) return toP([p.x, p.z], [7.2, -.6]); if (tt < 23.2) return DW8 + .03 * Math.sin(tt * .5); if (tt < 26.5) return DN8; if (tt < 37.8) return DS8 + .02 * Math.sin(tt * .5); if (tt < 39.5) return DW8; if (tt < 44.9) return DE8; return DS8 + .02 * Math.sin(tt * .5); },
    ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, .6, 1.0, 1.9, 2.3) + .28 * ON(tt, 21.0, 21.6, 22.6, 23.1) + .28 * ON(tt, 51.9, 52.4, 54.9, 55.5)),
      aO(.3 * ON(tt, 9.5, 10.1, 11.3, 11.9) + .28 * ON(tt, 15.5, 16.0, 16.9, 17.2) + .3 * ON(tt, 18.1, 18.4, 18.9, 19.2) + .3 * ON(tt, 19.4, 19.7, 20.1, 20.4) + .28 * ON(tt, 31.6, 32.0, 33.3, 33.7) + .25 * ON(tt, 45.6, 46.3, 47.8, 48.6)),
      aOne0(ON(tt, 24.35, 24.7, 25.95, 26.35) + ON(tt, 35.95, 36.25, 37.25, 37.65) + ON(tt, 38.15, 38.5, 39.2, 39.5) + ON(tt, 41.45, 41.8, 43.1, 43.45))) });
  // Aaron: at the altar of incense in the morning and in the evening (30:7-8), at the basin (30:19-20), in the row when the priests are anointed (30:30)
  const AASEG = [[5.5, 9.1, INA8], [26.5, 31.2, AAB8], [41.2, 44.9, ROW8[0]], [55.7, 58.5, INA8]];
  act(AAR, plc8(AASEG), { show: within8(AASEG), sp: 6,
    face: (tt, p) => { if (p.mv) return null; if (tt < 9.1) return DN8; if (tt < 44.9) return DS8 + .02 * Math.sin(tt * .5); return DN8; },
    ex: tt => mixA({ lx: .01 * Math.sin(tt * 1.1) + .5 * ON(tt, 29.05, 29.28, 29.6, 29.85) }, aF(.3 * ON(tt, 5.6, 6.0, 8.8, 9.1) + .3 * ON(tt, 55.8, 56.1, 58.0, 58.5) + .3 * ON(tt, 30.0, 30.4, 31.0, 31.25) + .28 * ON(tt, 41.3, 41.7, 44.3, 44.8)),
      aOne0(.55 * ON(tt, 6.05, 6.35, 6.8, 7.1) + .55 * ON(tt, 56.1, 56.4, 56.9, 57.2)), aDip(ON(tt, 28.4, 28.66, 29.15, 29.35) + .5 * ON(tt, 29.2, 29.4, 29.6, 29.85))) });
  // his sons: around the basin (26.5-31.2), in the row (41.2-44.9)
  SONP.forEach((f, k) => { const sg = [[26.5, 31.2, SNB8[k]], [41.2, 44.9, ROW8[k + 1]]];
    act(f, plc8(sg), { show: within8(sg), sp: 6, ph: k * 1.9,
      face: (tt, p) => { if (p.mv) return null; if (tt < 31.2) return toP([p.x, p.z], BSN); return DS8 + .05 * Math.sin(tt * .5 + k); },
      ex: tt => mixA({ lx: .01 + .5 * ON(tt, 29.08 + .03 * k, 29.3, 29.62, 29.85) }, aDip(ON(tt, 28.45 + .04 * k, 28.7, 29.15, 29.35) + .5 * ON(tt, 29.2, 29.4, 29.6, 29.85)), aF(.28 * ON(tt, 30.0 + .05 * k, 30.4, 31.0, 31.25) + .28 * ON(tt, 41.3, 41.8, 44.3, 44.8))) }); });
  // the men of the census: they stand in a row in front of the table, facing east; the front man puts his half-shekel on the table (14.45); the row moves up; a rich man and a poor man put down the same coin (18.55 and 19.65)
  const HQS = [
    [[9.1, 15.1, QP8(0)]],
    [[9.1, 15.1, QP8(1, -.04)], [15.1, 17.3, QP8(0)], [17.3, 20.3, QP8(1, -.17)]],
    [[9.1, 15.1, QP8(2, .05)], [15.1, 17.3, QP8(1, -.04)], [17.3, 20.3, QP8(1, .17)]],
    [[9.1, 15.1, QP8(3, -.03)], [15.1, 17.3, QP8(2, .05)], [17.3, 20.3, QP8(2, -.17)]],
    [[9.1, 15.1, QP8(4, .04)], [15.1, 17.3, QP8(3, -.03)], [17.3, 20.3, QP8(2, .17)]],
    [[9.1, 15.1, QP8(5, -.05)], [15.1, 17.3, QP8(4, .04)]]];
  HQS.forEach((sg, k) => act(HB[k], plc8(sg), { show: within8(sg), sp: 6, ph: k * 1.7, face: (tt, p) => { if (p.mv) return null; return DE8 + .04 * Math.sin(tt * .45 + k * 1.3); },
    ex: tt => mixA({ lx: .01 }, k === 0 ? aPut(ON(tt, 13.9, 14.25, 14.7, 15.0)) : {}) }));
  const RSEG = [[17.3, 20.3, QP8(0, -.17)]], PSEG = [[17.3, 20.3, QP8(0, .17)]];
  act(RICH, plc8(RSEG), { show: within8(RSEG), sp: 6, ph: .4, face: (tt, p) => DE8 + .03 * Math.sin(tt * .5), ex: tt => mixA({ lx: -.01 }, aPut(ON(tt, 17.95, 18.25, 18.85, 19.15))) });
  act(POOR, plc8(PSEG), { show: within8(PSEG), sp: 6, ph: 2.1, face: (tt, p) => DE8 + .03 * Math.sin(tt * .5 + 1), ex: tt => mixA({ lx: .05 }, aPut(ON(tt, 19.05, 19.35, 19.95, 20.25))) });
  // ---- what is added to the figures: Aaron's garments of Exodus 28 and the tunics, sashes and caps of his sons (all on), the light on the priests when they are anointed, the water, the oil and the coins (pure functions of t; they run after the actors have been posed)
  let AD = null, SD = null, HAL = null;
  const SASH = ['#40399a', '#7a3a90', '#b3302a', '#40399a'];
  const _jv = new THREE.Vector3(), _tp = new THREE.Vector3(), _dv = new THREE.Vector3(), _tv = new THREE.Vector3();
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
  const COINS8 = [[HB[0], 14.45, coin8[0]], [RICH, 18.55, coin8[1]], [POOR, 19.65, coin8[2]]];
  const post80 = t => {
    tt9 = t;
    if (!AD) { AD = dressAaron(AAR); SD = SONP.map((f, k) => dressSon(f, SASH[k], k));
      HAL = [AAR, ...SONP].map((f, k) => { const s = spriteGlow(0, 1.18, 0, .9, '#ffe2a8', 0); s.visible = false; f.group.add(s); return s; }); }
    // Aaron's garments of Exodus 28 stay on: robe, ephod with its two onyx stones, breastpiece with the twelve stones, turban with the plate
    AD.grp.visible = true; AD.robe.visible = AD.hem.visible = true; AD.sleeves.forEach(m => { m.visible = true; }); AD.eph.visible = true; AD.onyx.forEach(m => { m.visible = true; }); AD.bp.grp.visible = true; AD.tur.visible = true; AD.plate.visible = true;
    AD.robe.scale.setScalar(1); AD.hem.scale.setScalar(1); AD.eph.scale.setScalar(1); AD.bp.grp.scale.setScalar(1); AD.tur.scale.setScalar(1);
    AD.bp.glows.forEach((s, k) => { s.material.opacity = .4 * (.85 + .15 * Math.sin(t * 6.3 + k * .9)); }); AD.bp.halo.material.opacity = .2 * (.85 + .15 * Math.sin(t * 6.3)); AD.bp.marks.forEach(m => { m.visible = true; });
    AD.bellGl.forEach(s => { s.visible = false; }); AD.plGl.visible = false;
    // his sons: tunic, sash and cap
    SD.forEach((o, k) => { o.grp.visible = true; o.tunic.visible = true; o.sl.forEach(m => { m.visible = true; }); o.sh.visible = true; o.sh.scale.set(1, 1, 1); o.cap.visible = true; o.cap.position.y = 0; });
    // the oil makes the priests holy (30:30): a warm light gathers over the five (42.4-44.7), strongest at "holy" (43.85)
    HAL.forEach((s, k) => { const a = ON(t, 42.4 + .08 * k, 43.3 + .04 * k, 44.35, 44.85); s.visible = a > .01 && [AAR, ...SONP][k].group.visible; s.material.opacity = .6 * a * (.9 + .1 * Math.sin(t * 5 + k)); });
    // jars and streams: all hidden unless a window below shows them
    waJar.visible = waStr.visible = waGl.visible = false; olJar.visible = olStr.visible = olGl.visible = false; anJar.visible = anoStr.visible = anoGl.visible = false;
    // the water into the basin (30:18): Moses pours (24.8-26.15)
    { const on = t >= 24.3 && t < 26.5, sOn = ON(t, 24.8, 25.1, 25.9, 26.15), pt = smooth(24.45, 24.85, t) * (1 - smooth(26.0, 26.4, t));
      if (on && MO.group.visible) { _tp.set(BSN[0], FC + .19, BSN[1]); pourJar(MO, waJar, waStr, waGl, 0, -1, pt, _tp, sOn, .35); waStr.material.color.set(0xb4e0f8); } }
    // the olive oil (30:24): Moses pours it into the bowl on the table (36.3-37.2)
    { const on = t >= 35.9 && t < 37.7, sOn = ON(t, 36.28, 36.55, 37.2, 37.45), pt = smooth(36.05, 36.4, t) * (1 - smooth(37.3, 37.65, t));
      if (on && MO.group.visible) { _tp.set(MIXP[0], SPY + .045, MIXP[1]); pourJar(MO, olJar, olStr, olGl, MIXP[0] - MOS8[0], MIXP[1] - MOS8[1], pt, _tp, sOn, .3); } }
    // the tent is anointed (30:26): Moses holds the jar of oil to the entrance (38.0-39.45), no stream is drawn
    { const on = t >= 38.0 && t < 39.5; if (on && MO.group.visible) hold(MO, 0, anJar, [-.5, .85, 0], true); }
    // the oil on Aaron's head (30:30): Moses pours it (41.75-43.3)
    { const on = t >= 41.3 && t < 43.6, sOn = ON(t, 41.75, 42.05, 43.0, 43.3), pt = smooth(41.5, 41.9, t) * (1 - smooth(43.1, 43.5, t));
      if (on && MO.group.visible) { AAR.group.updateMatrixWorld(true); AAR.group.localToWorld(_tp.set(0, 1.13, .02)); pourJar(MO, anJar, anoStr, anoGl, ROW8[0][0] - MPA8[0], ROW8[0][1] - MPA8[1], pt, _tp, sOn, .35); } }
    // the half-shekels (30:13): the coin is in the hand, then it falls into the bowl
    COINS8.forEach(([f, tc, m]) => { if (f.group.visible && t > tc - .5 && t < tc + .3) { const h = handW(f, 0), u = Math.max(0, (t - tc) / .3);
        m.position.set(h.x + (CT8[0] - h.x) * u, h.y + .012 + (CTT + .05 - h.y - .012) * u + .035 * Math.sin(Math.PI * u), h.z + (CT8[1] - h.z) * u); m.rotation.set(0, t * 9, 0); m.visible = true; } else m.visible = false; });
  };
