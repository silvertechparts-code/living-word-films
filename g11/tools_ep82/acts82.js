  // ================================ the acts (Exodus 32)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31: all the people of the camp are at the calf
  const DE8 = faceTo([0, 0], [1, 0]), DW8 = faceTo([0, 0], [-1, 0]), DS8 = faceTo([0, 0], [0, 1]), DN8 = faceTo([0, 0], [0, -1]);   // east, west, south, north
  const KK = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  const aV = k => k > .001 ? { a0x: -2.35 * k, a1x: -2.35 * k, a0z: -.45 * k, a1z: .45 * k } : {};                 // both arms up and out (the cry, the dance, the plea)
  const aUp1 = k => k > .001 ? { a1x: -2.8 * k, a1z: .2 * k, a0x: -.5 * k, a0z: -.5 * k } : {};                    // one arm straight up: Moses calls
  const aTab = k => k > .001 ? { a0x: -1.05 * k, a1x: -1.05 * k, a0z: .2 * k, a1z: -.2 * k } : {};                // both arms forward: Moses holds the tablets
  // a path through windows: [t0, t1, [p, q, ...], 'eq'?]: the points are reached at equal distances (at equal times with 'eq'); a window with a single place is a stay; the jump to the next window falls in the millisecond before the cut
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const within8 = wins => t => wins.some(([a, b]) => t >= a && t < b);
  // ---- the places. The calf stands at CA; Aaron at AP, north of it, with the mountain behind him; Moses throws the tablets at the foot of the mountain (32:19) at MFT, they break at IMP
  const CA = CALF, AP = [CA[0], CA[1] - .75];
  const MFT = [6.55, 4.7], IMP = [7.45, 5.15], ML = [7.7, 5.95];
  const MCR = [8.6, 7.9];                                        // the middle of the crowd
  // ---- Aaron (the Aaron of Episode 60): from the first request to the cry and the dance
  const AASEG = [[2.9, 15.3, [AP]]];
  act(AA, pth(AASEG), { show: within8(AASEG), sp: 6, face: tt => DS8 + .04 * Math.sin(tt * .6),
    ex: tt => mixA({ lx: .012 * Math.sin(tt * 1.1) + .1 * ON(tt, 7.5, 7.9, 9.0, 9.3) },
      aF(.35 * ON(tt, 3.3, 3.7, 6.8, 7.2)),
      (tt >= 7.3 && tt < 9.3) ? { a0x: -1.2 * ON(tt, 7.5, 7.9, 9.0, 9.3), a1x: -1.2 * ON(tt, 7.5, 7.9, 9.0, 9.3), a0z: .22 * ON(tt, 7.5, 7.9, 9.0, 9.3), a1z: -.22 * ON(tt, 7.5, 7.9, 9.0, 9.3) } : {},
      aO(.8 * ON(tt, 9.4, 9.8, 12.8, 13.3)), aV(.6 * ON(tt, 13.3, 13.7, 14.9, 15.3))) });
  // ---- Moses: on the ledge before God (32:1; 32:7-14), down the zig-zag with the tablets (32:15), at the foot of the mountain (32:19-20), by the calf and the people (32:26-28), up the track again (32:30-31) and on the ledge once more (32:31-34)
  const MOSEG = [[0, 2.9, [LEDP]], [15.3, 30.2, [LEDP]], [30.2, 32.95, [LEDP, CLIMB[5], CLIMB[4]]], [32.95, 34.15, [CLIMB[0], MFT]], [34.15, 36.7, [MFT]], [36.7, 37.8, [MFT, [ML[0] - .1, ML[1] - .1]]], [37.8, 50.55, [ML]],
    [50.55, 52.9, [CLIMB[0], CLIMB[1], CLIMB[2]]], [52.9, 58.7, [LEDP]]];
  const KN = tt => ON(tt, 22.1, 22.6, 26.1, 26.6) + ON(tt, 53.0, 53.4, 55.3, 55.8);        // kneeling for the plea (the figures have no legs: the body is lowered and leans forward)
  act(MO, pth(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.9) return toP([p.x, p.z], CAMP); if (tt < 30.2) return toP([p.x, p.z], [SINP[0] - .6, SINP[1] + .4]); if (tt >= 34.15 && tt < 36.7) return toP([p.x, p.z], CA); if (tt >= 37.8 && tt < 40.5) return toP([p.x, p.z], CA); if (tt >= 40.5 && tt < 50.55) return toP([p.x, p.z], MCR); return toP([p.x, p.z], [SINP[0] - .6, SINP[1] + .4]); },
    ex: tt => { const k = KN(tt);
      return mixA({ lx: .015 * Math.sin(tt * 1.2) + .18 * k + .07 * ON(tt, 18.2, 18.8, 21.6, 22.0) + KK(tt, [[35.3, 0], [35.55, -.16], [35.76, .3], [36.4, .04], [36.8, 0]]) + .1 * ON(tt, 47.0, 47.6, 49.8, 50.4) },
        { s: 1 - .12 * k + .006 * Math.sin(tt * 1.4) },
        aF(.3 * ON(tt, 15.5, 15.9, 17.8, 18.2)), aO(.45 * ON(tt, 18.5, 19.0, 21.2, 21.7)), aV(.85 * ON(tt, 22.45, 23.1, 25.8, 26.3)), aF(.35 * ON(tt, 26.9, 27.3, 29.5, 29.9)),
        aTab(ON(tt, 29.8, 30.3, 35.28, 35.3)),
        (tt >= 35.28 && tt < 36.8) ? { a0x: KK(tt, [[35.28, -1.05], [35.55, -2.5], [35.72, -1.3], [36.3, -.3], [36.8, 0]]), a1x: KK(tt, [[35.28, -1.05], [35.55, -2.5], [35.72, -1.3], [36.3, -.3], [36.8, 0]]), a0z: KK(tt, [[35.28, .2], [35.55, -.3], [36.3, -.3], [36.8, 0]]), a1z: KK(tt, [[35.28, -.2], [35.55, .3], [36.3, .3], [36.8, 0]]) } : {},
        { a0x: -1.4 * ON(tt, 37.95, 38.3, 38.9, 39.3), a0z: -.5 * ON(tt, 37.95, 38.3, 38.9, 39.3) },
        aUp1(ON(tt, 40.7, 41.15, 43.3, 43.8)), aO(.55 * ON(tt, 44.7, 45.2, 49.2, 49.9)),
        aV(.8 * ON(tt, 53.45, 53.9, 55.25, 55.7)), aO(.45 * ON(tt, 56.2, 56.7, 58.2, 58.65))); } });
  // ---- the people: the crowd and the Levites. Seven dance in an inner ring and twelve in an outer ring, the rest stand and clap
  const LEV = [18, 19, 21, 22, 23, 25];                          // six men of the crowd (HB 1, 2, 4, 5, 6, 8): the Levites (32:26)
  const REST = CROWD.map((f, i) => i).filter(i => !LEV.includes(i));
  const RIN = REST.filter((_, k) => k % 4 === 0), ROUT = REST.filter((_, k) => k % 4 === 1 || k % 4 === 2), STD = REST.filter((_, k) => k % 4 === 3);
  const HOMEP = i => { const a = i * 2.4 + .5, r = 1.3 + 1.7 * (((i * 7) % 5) / 4); return [CAMP[0] + 1.2 * r * Math.cos(a), CAMP[1] + .9 * r * Math.sin(a)]; };
  const ARCR = [1.35, 1.9, 2.45], ARCN = [9, 11, 11];
  const arcP = i => { let s = (i * 7) % 31, r = 0; while (s >= ARCN[r]) { s -= ARCN[r]; r++; } const th = (-15 + 210 * (s + .5) / ARCN[r]) * Math.PI / 180; return [CA[0] + ARCR[r] * Math.cos(th), CA[1] + ARCR[r] * Math.sin(th)]; };
  const polar = (r, th) => [CA[0] + r * Math.cos(th * Math.PI / 180), CA[1] + r * Math.sin(th * Math.PI / 180)];
  const T_D0 = 13.15, T_D1 = 35.9;                               // the dance: from the cut of 'revel' to the moment the tablets leave the hands
  const dance = (r, ph0, w, n) => { const o = []; for (let q = 0; q <= n; q++) { const a = ph0 + w * (T_D1 - T_D0) * q / n; o.push([CA[0] + r * Math.cos(a), CA[1] + r * Math.sin(a)]); } return o; };
  const LEVP = m => { const th = (30 + 24 * m) * Math.PI / 180; return [ML[0] + .66 * Math.cos(th), ML[1] + .66 * Math.sin(th)]; };
  const LINE = i => { const s = (i * 7) % 31; return [5.4 - .27 * s, 5.45 + .22 * Math.sin(s * 1.9)]; };
  CROWD.forEach((f, i) => {
    const rin = RIN.indexOf(i), rout = ROUT.indexOf(i), lev = LEV.indexOf(i), std = STD.indexOf(i), kid = KID.includes(f);
    const ph0 = rin >= 0 ? .4 + TAU * rin / RIN.length : .9 + TAU * rout / ROUT.length, W = rin >= 0 ? 1.35 : -1.0, R0 = rin >= 0 ? .85 : 1.4;
    const stand = lev >= 0 ? polar(2.75, 140 + 12 * lev) : polar(2.9 + .25 * (std % 2), -30 + 33 * std);
    let wins;
    if (rin >= 0 || rout >= 0) { const pts = dance(R0, ph0, W, 228), last = pts[pts.length - 1], a1 = Math.atan2(last[1] - CA[1], last[0] - CA[0]), back = rin >= 0 ? 2.3 : 2.7, bp = [CA[0] + back * Math.cos(a1), CA[1] + back * Math.sin(a1)];
      wins = [[0, 2.9, [HOMEP(i)]], [2.9, T_D0, [arcP(i)]], [T_D0, T_D1, pts, 'eq'], [T_D1, 37.6, [last, bp]], [37.6, 58.7, [bp]]]; }
    else if (lev >= 0) wins = [[0, 2.9, [HOMEP(i)]], [2.9, T_D0, [arcP(i)]], [T_D0, 44.45, [stand]], [44.45, 46.4, [stand, LEVP(lev)]], [46.4, 58.7, [LEVP(lev)]]];
    else wins = [[0, 2.9, [HOMEP(i)]], [2.9, T_D0, [arcP(i)]], [T_D0, 58.7, [stand]]];
    wins.push([58.7, 62.9, [LINE(i), [LINE(i)[0] + 1.3 * 4.2, LINE(i)[1]]]]);
    const dancer = rin >= 0 || rout >= 0, kn = tt => lev >= 0 ? 0 : ON(tt, 46.8 + .05 * (i % 6), 47.6, 49.9, 50.5), ph = i * 1.7, sw = i % 7;
    act(f, pth(wins), { show: within8(wins), sp: kid ? 13.5 : 11, ph,
      face: (tt, p) => { if (p.mv && tt >= T_D0 && tt < T_D1) return null; if (tt >= 58.7) return p.mv ? null : DE8;
        if (tt < 2.9) return toP([p.x, p.z], CAMP); if (tt < 7.3) return toP([p.x, p.z], AP) + .04 * Math.sin(tt + i); if (tt < T_D0) return toP([p.x, p.z], CA) + .03 * Math.sin(tt + i);
        if (tt < 37.6 && tt >= T_D1) return toP([p.x, p.z], MFT); if (tt < T_D1) return toP([p.x, p.z], CA) + .04 * Math.sin(tt * .7 + i);
        if (tt < 50.55) return toP([p.x, p.z], ML) + .04 * Math.sin(tt * .5 + i); return toP([p.x, p.z], LEDP) + .03 * Math.sin(tt * .6 + i); },
      y: tt => dancer ? ON(tt, T_D0, T_D0 + .2, T_D1 - .25, T_D1) * .05 * Math.abs(Math.sin(5 * tt + ph)) : (std >= 0 || lev >= 0) ? ON(tt, T_D0, T_D0 + .3, T_D1 - .25, T_D1) * .02 * Math.abs(Math.sin(4.2 * tt + ph)) : 0,
      ex: tt => { const k = kn(tt), osc = Math.sin(7 * tt + ph), dn = ON(tt, T_D0 + .05, T_D0 + .25, T_D1 - .3, T_D1);
        return mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + .35 * k + (tt >= 36.5 && tt < 37.4 ? .05 * Math.sin(tt * 30 + i) : 0) }, { s: 1 - .24 * k + .006 * Math.sin(tt * 1.4 + ph) },
          (i % 2 && tt < 7.3) ? { a1x: -1.15 * .8 * ON(tt, 3.3 + .1 * sw, 3.8 + .1 * sw, 6.5, 6.95), a1z: -.35 * .8 * ON(tt, 3.3 + .1 * sw, 3.8 + .1 * sw, 6.5, 6.95) } : {}, (i % 3 === 0 && tt < 7.3) ? aO(.45 * ON(tt, 3.0, 3.5, 6.6, 7.0)) : {},
          (i % 2 === 0 && tt >= 7.3 && tt < 9.3) ? { a1x: -1.0 * ON(tt, 7.35 + .07 * (i % 12), 7.75 + .07 * (i % 12), 8.4 + .07 * (i % 12), 8.8 + .07 * (i % 12)), a1z: -.3 * ON(tt, 7.35 + .07 * (i % 12), 7.75 + .07 * (i % 12), 8.4 + .07 * (i % 12), 8.8 + .07 * (i % 12)) } : {},
          aO(.7 * ON(tt, 9.35, 9.7, 10.2, 10.4)), (i % 5 !== 4) ? aV(.95 * ON(tt, 10.42 + .04 * (i % 8), 10.85 + .04 * (i % 8), 12.95, 13.2)) : aO(.8 * ON(tt, 10.5, 10.9, 12.9, 13.2)),
          dancer ? { a0x: -2.2 * dn + .35 * dn * osc, a1x: -2.2 * dn + .35 * dn * Math.sin(7 * tt + ph + 1.6), a0z: -.45 * dn, a1z: .45 * dn } : ((std >= 0 || lev >= 0) ? (i % 2 ? aV(.6 * dn) : aF(.5 * dn * (.6 + .4 * osc))) : {}),
          (tt >= 35.9 && tt < 46.5) ? (i % 2 ? aF(.5 * ON(tt, 36.0, 36.4, 44.0, 46.0)) : aD(.35 * ON(tt, 36.0, 36.4, 44.0, 46.0))) : {},
          aF(.4 * k), (lev >= 0 && tt >= 46.4 && tt < 50.55) ? aF(.3 * ON(tt, 46.4, 46.8, 49.8, 50.4)) : {}); } }); });
  // ---- what is added to the figures: the tablets (32:15-19), the light on the pieces that break
  const _mid = new THREE.Vector3(), _hl = new THREE.Vector3(), _hr = new THREE.Vector3();
  const T_REL = 35.55, T_IMP = 36.5;
  const post82 = t => {
    TP.forEach(f => { f.group.visible = false; }); ofc.group.visible = false;
    const carried = MO.group.visible && t >= 29.8 && t < T_REL, flight = t >= T_REL && t < T_IMP, on = carried || flight, u = nsm(smooth(29.8, 30.4, t));
    tabGrp.visible = on; tabGl.visible = on; tabL.intensity = 0;
    if (on) {
      let px, py, pz, ry = faceTo(MFT, CA);
      if (carried) { MO.group.updateMatrixWorld(true); _hl.copy(handW(MO, 0)); _hr.copy(handW(MO, 1)); _mid.copy(_hl).add(_hr).multiplyScalar(.5); ry = MO.group.rotation.y; px = _mid.x + Math.sin(ry) * .035; py = _mid.y + .085; pz = _mid.z + Math.cos(ry) * .035; tabGrp.rotation.set(0, ry, 0); tabGrp.scale.setScalar(u); }
      else { const q = (t - T_REL) / (T_IMP - T_REL), x0 = MFT[0] + Math.sin(ry) * .2, z0 = MFT[1] + Math.cos(ry) * .2, y0 = hC(MFT[0], MFT[1]) + .78, yG = hC(IMP[0], IMP[1]) + .05;
        px = lerp(x0, IMP[0], q); pz = lerp(z0, IMP[1], q); py = lerp(y0, yG, q * q) + .34 * 4 * q * (1 - q); tabGrp.rotation.set(q * 7, ry + q * 2.4, q * 4.5); tabGrp.scale.setScalar(1); }
      tabGrp.position.set(px, py, pz);
      const wr = 1; tabRows.forEach(m => { const { r, sx } = m.userData, w = [.09, .07, .09, .06, .08, .09, .05][r];
        m.visible = true; m.scale.set(w, .0065, .002); m.position.set(sx * .082 + (sx > 0 ? .004 : -.004), .072 - .0265 * r, .0125); m.material.transparent = true; m.material.opacity = .8 + .2 * Math.sin(t * 6 + r + sx); });
      tabGl.position.set(px, py + .02, pz); tabGl.scale.set(.34, .34, 1); tabGl.material.opacity = (.14 + .1 * Math.sin(t * 4)) * (carried ? u : 1);
      tabL.position.set(px, py + .12, pz); tabL.intensity = .3 * (carried ? u : 1); }
    else tabRows.forEach(m => { m.visible = false; });
    // the break (36.5): a flash, the fragments that fly and lie on the ground, the lines of light that rise, the dust
    { const tau = t - T_IMP, bk = tau > 0 && t < 58.69, gI = hC(IMP[0], IMP[1]);
      impFl.visible = tau > -.02 && tau < .45; impFl.material.opacity = .95 * ON(t, T_IMP - .02, T_IMP + .04, T_IMP + .1, T_IMP + .45); impFl.position.set(IMP[0], gI + .12, IMP[1]); impFl.scale.setScalar(.5 + 1.6 * clamp(tau / .45));
      FRG.forEach((o, q) => { o.m.visible = bk; if (!bk) return; const s = clamp(tau / .4), d = o.d * (1 - Math.pow(1 - s, 2.2)), x = IMP[0] + Math.cos(o.a) * d, z = IMP[1] + Math.sin(o.a) * d, fl = Math.max(0, o.vh * tau - 3.4 * tau * tau);
        o.m.position.set(x, hC(x, z) + .012 + fl, z); o.m.rotation.set(tau < .4 ? tau * o.spin : q, tau < .4 ? tau * o.spin * .7 : q * 1.7, tau < .4 ? tau * o.spin * .4 : 0); o.m.scale.setScalar(o.s); });
      LBT.forEach((m, q) => { const e = tau - .05 * q, v = e > 0 && e < 1.7; m.visible = v; if (!v) return; const a = q * 1.1 + .4, rr = .12 + .1 * q; m.position.set(IMP[0] + Math.cos(a) * rr * (1 + e), gI + .08 + .5 * e * (.7 + .1 * q), IMP[1] + Math.sin(a) * rr * (1 + e)); m.scale.set(.09 - .007 * q, .008, .004); m.rotation.set(0, -a, .5 * Math.sin(q * 2 + e * 2)); m.material.opacity = .9 * (1 - e / 1.7); });
      impDu.forEach((s, q) => { const e = (tau - .04 * q) / 1.9, v = e > 0 && e < 1; s.visible = v; if (!v) return; const a = q * 1.57 + .5; s.position.set(IMP[0] + Math.cos(a) * (.1 + .4 * e), gI + .06 + .1 * e, IMP[1] + Math.sin(a) * (.1 + .4 * e)); s.scale.setScalar(.3 + .9 * e); s.material.opacity = .42 * (1 - e) * Math.min(1, e * 8); }); }
  };
