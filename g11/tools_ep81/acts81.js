  // ================================ the acts (Exodus 31)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only a few of it are in this episode)
  const DE8 = faceTo([0, 0], [1, 0]), DW8 = faceTo([0, 0], [-1, 0]), DS8 = faceTo([0, 0], [0, 1]), DN8 = faceTo([0, 0], [0, -1]);   // east, west, south, north
  const aWork = (tt, ph, k = 1) => k > .001 ? { a0x: k * (-.85 + .12 * Math.sin(tt * 4.6 + ph)), a1x: k * (-.85 + .12 * Math.sin(tt * 4.6 + ph + 2.1)), a0z: .18 * k, a1z: -.18 * k } : {};   // both hands working at the table
  const aTab = k => k > .001 ? { a0x: -1.05 * k, a1x: -1.05 * k, a0z: .2 * k, a1z: -.2 * k } : {};                     // both arms forward: Moses holds the tablets
  // ---- the people: Moses (the figure of the earlier episodes), Aaron and his four sons (Episodes 78-80), Bezalel and Oholiab, five craftsmen of the workshop of Exodus 28
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const AAR = PROPT(5801, { pants: '#9a8664', top: '#8a7a5a', hair: '#6a665e', beard: '#7a766c', cloth: null }, .3);
  const SONP = [PROPT(5811, { pants: '#9a8664', top: '#8a7a5a', hair: '#241610', beard: '#2a1a10', cloth: null }, .27), PROPT(5812, { pants: '#9a8664', top: '#867456', hair: '#241610', skin: '#b88a60', cloth: null }, .27),
    PROPT(5813, { pants: '#9a8664', top: '#8a7a5a', hair: '#2a1a10', beard: '#2a1a10', skin: '#a8754c', cloth: null }, .27), PROPT(5814, { pants: '#9a8664', top: '#867456', hair: '#2a1a10', skin: '#b08058', cloth: null }, .27)];
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel: a tan tunic, a blue sash, bare head, dark curls and beard
  const OHO = PROPT(5832, { pants: '#e0d4b8', top: '#5a7a5a', skin: '#a8714a', hair: '#241610', beard: '#2a1a10', cloth: '#efe6d0', sash: '#7a3a90' }, .43);       // Oholiab: a green tunic, a purple sash, a pale head cloth
  const CR = [HB[3], HB[4], HB[5], HB[6], HB[7]];                                // the craftsmen C1 ... C5
  // ---- the places
  const MP2 = [5.45, 5.3];                                       // Moses at the foot of the mountain
  const ROW8 = [[10.2, 3.95], [10.5, 3.95], [10.8, 3.95], [11.1, 3.95], [11.4, 3.95]];   // the five priests in a row: Aaron, Nadab, Abihu, Eleazar, Ithamar
  const NZ = ZB;                                                 // the north line of the workshop table: the craftsmen stand here and face south
  // a place for every time window: [t0, t1, [x, z], [x2, z2]?]: a window with a second place is a walk from the first to the second; the jump to the next window falls in the millisecond before the cut
  const plc8 = segs => { const ks = []; segs.forEach(([t0, t1, p, q], i) => { const nx = segs[i + 1];
      ks.push([i === 0 ? t0 : t0 - .001, p[0], p[1], 'L']); const e = q || p; ks.push([nx ? Math.min(t1, nx[0] - .002) : t1, e[0], e[1], 'L']); }); return ks; };
  const within8 = segs => t => segs.some(([a, b]) => t >= a && t < b);
  // ---- Moses: at the foot of the mountain when the LORD speaks (31:1), and again when the LORD has finished speaking and gives him the tablets (31:18)
  const MOSEG = [[0, 2.3, MP2], [51.3, 58.7, MP2]];
  act(MO, plc8(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.3) return toP([p.x, p.z], [7.2, -.6]); if (tt < 54.3) return DN8 + .02 * Math.sin(tt * .5); return DS8 + .015 * Math.sin(tt * .6); },
    ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, .6, 1.0, 1.9, 2.3)),
      aO(.28 * ON(tt, 52.0, 52.5, 53.9, 54.3)), aTab(ON(tt, 54.45, 55.1, 58.2, 58.7))) });
  // ---- Aaron and his sons: the priests in a row at the altar (the garments of the priests are among the things the craftsmen make, 31:10)
  const AASEG = [[34.0, 37.7, ROW8[0]]];
  act(AAR, plc8(AASEG), { show: within8(AASEG), sp: 6, face: () => DS8 + .02, ex: tt => mixA({ lx: .01 * Math.sin(tt * 1.1) }, aF(.3 * ON(tt, 34.6, 35.0, 37.3, 37.65))) });
  SONP.forEach((f, k) => { const sg = [[34.0, 37.7, ROW8[k + 1]]];
    act(f, plc8(sg), { show: within8(sg), sp: 6, ph: k * 1.9, face: () => DS8 + .05 * Math.sin(k), ex: tt => mixA({ lx: .01 }, aF(.28 * ON(tt, 34.7, 35.1, 37.3, 37.65))) }); });
  // ---- Bezalel: at the north line of the table. 2.3-8.2 at work, then still; 15.4-18.4 he goes from the gold to the silver to the bronze with the hammer; 18.4-19.9 at the bench of the stones; 19.9-21.9 with the mallet and the chisel at the board; then with Oholiab; in the row for the sabbath
  const MGX = GLDX, MSX = SLVX, MRX = BRZX;
  const BEZSEG = [[2.3, 11.3, [9.35, NZ]], [11.3, 15.4, [9.3, NZ]], [15.4, 16.85, [MGX, NZ]], [16.85, 17.25, [MGX, NZ], [MSX, NZ]], [17.25, 17.55, [MSX, NZ]], [17.55, 17.95, [MSX, NZ], [MRX, NZ]], [17.95, 18.4, [MRX, NZ]],
    [18.4, 19.9, [GEMX + .06, NZ]], [19.9, 21.9, [BRDX - .02, NZ]], [21.9, 29.4, [9.2, NZ]], [37.7, 40.3, [9.41, 8.62]]];
  const bezMoves = tt => (tt >= 16.85 && tt < 17.25) || (tt >= 17.55 && tt < 17.95);
  act(BEZ, plc8(BEZSEG), { show: within8(BEZSEG), sp: 6, ph: 0.3,
    face: (tt, p) => { if (p.mv) return null; if (tt < 3.4) return DS8 + .02 * Math.sin(tt * .7); if (tt >= 21.9 && tt < 23.7) return DE8 + .1; return DS8 + .03 * Math.sin(tt * .5); },
    ex: tt => { const mv = bezMoves(tt), work = ON(tt, 2.3, 2.35, 3.3, 3.5) + ON(tt, 11.3, 11.6, 15.3, 15.4) + ON(tt, 18.5, 18.6, 19.8, 19.9);
      const ham = !mv ? ON(tt, 15.4, 15.5, 18.3, 18.4) : 0, wood = ON(tt, 19.9, 20.0, 21.8, 21.9);
      return mixA({ lx: ham > .5 || wood > .5 ? .12 + .04 * Math.sin(tt * 17) : -.17 * ON(tt, 8.5, 9.0, 10.8, 11.2) + .015 * Math.sin(tt * 1.3) },
        aWork(tt, .2, Math.min(1, work)),
        ham > .001 ? { a1x: -1.0 * ham + .32 * ham * Math.sin(tt * 17), a1z: -.12 * ham } : {},
        wood > .001 ? { a0x: -1.0 * wood, a1x: -1.05 * wood + .22 * wood * Math.sin(tt * 14), a0z: .14 * wood, a1z: -.12 * wood } : {},
        aO(.3 * ON(tt, 8.7, 9.2, 10.7, 11.1)), aF(.3 * ON(tt, 3.5, 3.9, 8.0, 8.2) + .3 * ON(tt, 22.0, 22.4, 25.0, 25.4) + .3 * ON(tt, 38.2, 38.6, 40.0, 40.3))); } });
  // ---- Oholiab: comes in from the east (22.0) and stands beside Bezalel; 25.5-29.4 he works at the table; in the row for the sabbath
  const OHOSEG = [[21.95, 25.5, [11.15, 7.3], [9.97, NZ]], [25.5, 29.4, [9.97, NZ]], [37.7, 40.3, [9.78, 8.62]]];
  { const rt = route(21.95, [11.15, 7.3]).go(.7, [9.97, NZ]).wait(25.5); const oh = [...rt.keys.map(k => k), [25.52, 9.97, NZ, 'L'], [29.4, 9.97, NZ, 'L'], [37.699, 9.97, NZ, 'L'], [37.7, 9.78, 8.62, 'L'], [40.3, 9.78, 8.62, 'L']];
    act(OHO, oh, { show: within8(OHOSEG), sp: 6, ph: 1.1,
      face: (tt, p) => { if (p.mv) return null; if (tt < 29.4) return tt < 25.5 ? DS8 - .1 : DS8 + .03 * Math.sin(tt * .6); return DS8 + .03 * Math.sin(tt * .6 + 1); },
      ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1 + 1) }, aWork(tt, 1.6, ON(tt, 26.9, 27.0, 29.2, 29.4)), aF(.3 * ON(tt, 24.2, 24.6, 26.7, 26.9) + .3 * ON(tt, 38.2, 38.6, 40.0, 40.3))) }); }
  // ---- the five craftsmen: C1 west of Bezalel, C2 at the loom, C3 at the west end of the table, C4 and C5 on the south side (2.3-8.2); in the row of the others (25.5-29.4); in the row for the sabbath (37.7-40.3)
  const SABX = [8.3, 8.67, 10.15, 9.04, 10.52];                   // C1 C2 C3 C4 C5 in the row of the sabbath (the order: C1 C2 C4 Bezalel Oholiab C3 C5)
  const OTHX = [8.35, 8.98, 9.62, 10.26, 10.9];
  const CSEG = [
    [[2.3, 18.4, [8.62, NZ]], [19.9, 25.5, [8.62, NZ]]],
    [[2.3, 18.4, [10.42, 7.56]], [21.9, 25.5, [10.42, 7.56]]],
    [[2.3, 15.4, [8.3, 8.05]]],
    [[2.3, 8.2, [8.95, 8.52]]],
    [[2.3, 8.2, [9.85, 8.52]]]];
  CR.forEach((f, k) => { const segs = [...CSEG[k], [25.5, 29.4, [OTHX[k], 8.75]], [37.7, 40.3, [SABX[k], 8.62]]];
    act(f, plc8(segs), { show: within8(segs), sp: 6, ph: k * 1.7,
      face: (tt, p) => { if (p.mv) return null; if (tt < 3.4) return k < 3 ? (k === 2 ? DE8 : DS8) : DN8 + .05 * Math.sin(tt + k); if (tt < 8.2) return toP([p.x, p.z], [9.35, NZ]); if (tt < 25.5) return k === 2 ? DE8 : DS8 + .05 * Math.sin(tt * .5 + k); return DS8 + .04 * Math.sin(tt * .45 + k * 1.3); },
      ex: tt => mixA({ lx: .02 + .01 * Math.sin(tt * 1.2 + k) }, aWork(tt, k * 1.3 + .5, (ON(tt, 2.3, 2.35, 3.3, 3.5) + ON(tt, 8.2, 8.25, 21.8, 21.9) * (k < 2 ? 1 : 0) + ON(tt, 21.9, 22.0, 25.4, 25.5) * (k < 2 ? 1 : 0)) * (k < 3 ? 1 : (tt < 8.2 ? 1 : 0))),
        aF(.28 * ON(tt, 3.5, 3.9, 8.0, 8.2) + .28 * ON(tt, 25.6, 26.0, 29.0, 29.4) + .28 * ON(tt, 38.2, 38.6, 40.0, 40.3))) }); });
  // ---- what is added to the figures: Aaron's garments (Exodus 28) and his sons' tunics, the lights that gather on the chosen craftsmen, the tools in the hands, the tablets
  let AD = null, SD = null, HAL = null, HB8 = null;
  const SASH = ['#40399a', '#7a3a90', '#b3302a', '#40399a'];
  const _mid = new THREE.Vector3(), _hl = new THREE.Vector3(), _hr = new THREE.Vector3();
  const post81 = t => {
    if (!AD) { AD = dressAaron(AAR); SD = SONP.map((f, k) => dressSon(f, SASH[k], k));
      HAL = [AAR, ...SONP].map(f => { const s = spriteGlow(0, 1.18, 0, .9, '#ffe2a8', 0); s.visible = false; f.group.add(s); return s; });
      HB8 = [BEZ, OHO, ...CR].map(f => { const s = spriteGlow(0, 1.22, 0, 1.15, '#ffe2a8', 0); s.visible = false; f.group.add(s); return s; }); }
    // Aaron's garments of Exodus 28 (all on) and the tunics, sashes and caps of his sons
    AD.grp.visible = true; AD.robe.visible = AD.hem.visible = true; AD.sleeves.forEach(m => { m.visible = true; }); AD.eph.visible = true; AD.onyx.forEach(m => { m.visible = true; }); AD.bp.grp.visible = true; AD.tur.visible = true; AD.plate.visible = true;
    AD.robe.scale.setScalar(1); AD.hem.scale.setScalar(1); AD.eph.scale.setScalar(1); AD.bp.grp.scale.setScalar(1); AD.tur.scale.setScalar(1);
    AD.bp.glows.forEach((s, k) => { s.material.opacity = .4 * (.85 + .15 * Math.sin(t * 6.3 + k * .9)); }); AD.bp.halo.material.opacity = .2 * (.85 + .15 * Math.sin(t * 6.3)); AD.bp.marks.forEach(m => { m.visible = true; });
    AD.bellGl.forEach(s => { s.visible = false; }); AD.plGl.visible = false;
    SD.forEach(o => { o.grp.visible = true; o.tunic.visible = true; o.sl.forEach(m => { m.visible = true; }); o.sh.visible = true; o.sh.scale.set(1, 1, 1); o.cap.visible = true; o.cap.position.y = 0; });
    // the light on the priests as the narration says "garments" (35.07) and "priests" (35.85): it gathers (35.05-35.7), stays and fades at the cut
    HAL.forEach((s, k) => { const a = ON(t, 35.05 + .08 * k, 35.75 + .04 * k, 37.2, 37.65); s.visible = a > .01 && [AAR, ...SONP][k].group.visible; s.material.opacity = .6 * a * (.9 + .1 * Math.sin(t * 5 + k)); });
    // the light on the craftsmen: on Bezalel as he is named (3.54-11.3), on Oholiab (22.0-25.4), on the others one after another (26.1 + .37 each; strongest at "craftsmen" 27.74-28.43)
    { const hb = (k, a) => { const s = HB8[k]; s.visible = a > .01 && [BEZ, OHO, ...CR][k].group.visible; s.material.opacity = .55 * a * (.9 + .1 * Math.sin(t * 5 + k * 1.7)); };
      hb(0, ON(t, 3.5, 4.1, 10.9, 11.4)); hb(1, ON(t, 22.0, 22.6, 25.0, 25.5));
      for (let k = 0; k < 5; k++) hb(2 + k, ON(t, 26.1 + .37 * k, 26.7 + .37 * k, 29.0, 29.4) * (.7 + .5 * ON(t, 27.74, 28.0, 28.4, 28.8))); }
    // the tools in the hands of Bezalel: the hammer (15.4-18.4), the mallet and the chisel (19.9-21.9)
    hamH.visible = chiH.visible = malH.visible = false;
    if (BEZ.group.visible) {
      if (t >= 15.4 && t < 18.4) { const ph = .35 + 1.0 * (.5 + .5 * Math.sin(t * 17)); hold(BEZ, 1, hamH, [0, Math.cos(ph + .6), Math.sin(ph + .6)], true); }
      if (t >= 19.9 && t < 21.9) { hold(BEZ, 1, malH, [0, .9, .5 + .3 * Math.sin(t * 14)], true); hold(BEZ, 0, chiH, [0, -1, .35], true); }
    }
    // the stone tablets (31:18): they take shape in the hands of Moses (55.3-55.8), light writes on them from the top (57.0-58.6), and a beam falls on them from above
    { const on = MO.group.visible && t >= 55.25 && t < 58.7, u = nsm(smooth(55.25, 55.85, t));
      tabGrp.visible = on; tabGl.visible = on; tabL.intensity = 0; tabBeam.forEach(s => { s.visible = false; });
      if (on) { MO.group.updateMatrixWorld(true); _hl.copy(handW(MO, 0)); _hr.copy(handW(MO, 1)); _mid.copy(_hl).add(_hr).multiplyScalar(.5);
        const ry = MO.group.rotation.y; tabGrp.rotation.set(0, ry, 0); tabGrp.scale.setScalar(Math.max(.001, u));
        tabGrp.position.set(_mid.x + Math.sin(ry) * .035, _mid.y + .085, _mid.z + Math.cos(ry) * .035);
        // the writing: a row of light for each line, lit from the top downwards, from the left to the right of the line (57.0-58.6)
        const wr = smooth(57.0, 58.55, t);
        tabRows.forEach(m => { const { r, sx } = m.userData, r0 = r / 7 * .88, g0 = smooth(r0, r0 + .2, wr), w = [.09, .07, .09, .06, .08, .09, .05][r];
          m.visible = g0 > .01; m.scale.set(Math.max(.001, w * g0), .0065, .002); m.position.set(sx * .082 - w / 2 + w * g0 / 2 + (sx > 0 ? .004 : -.004), .072 - .0265 * r, .0125); m.material.transparent = true; m.material.opacity = 1; });
        const kf = ON(t, 57.2, 57.55, 58.2, 58.65);
        tabGl.position.set(tabGrp.position.x, tabGrp.position.y + .02, tabGrp.position.z + .06 * Math.cos(ry) + .02); tabGl.scale.set(.2 + .16 * kf, .2 + .16 * kf, 1); tabGl.material.opacity = .1 + .32 * kf;
        const kb = ON(t, 55.1, 55.7, 58.2, 58.65);
        tabBeam.forEach((s, k) => { s.visible = kb > .01; s.position.set(tabGrp.position.x - Math.sin(ry) * .3, tabGrp.position.y + .12 + .2 * k, tabGrp.position.z - Math.cos(ry) * .3); s.material.opacity = .13 * kb * (.92 + .08 * Math.sin(t * 6 + k)); });
        tabL.position.set(tabGrp.position.x + Math.sin(ry) * .3, tabGrp.position.y + .15, tabGrp.position.z + Math.cos(ry) * .3); tabL.intensity = .35 * (.35 * kb + .65 * kf); } }
  };
