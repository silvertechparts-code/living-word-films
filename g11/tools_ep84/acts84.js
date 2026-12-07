  // ================================ the acts (Exodus 34)
  const toP = (a, b) => faceTo(a, b);
  const SUMF = [6.4, .2];   // the people look toward the ledge and the summit (where Moses is and where the cloud rests)
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31: all the people of the camp
  // a path through windows: [t0, t1, [p, q, ...], 'eq'?]: the points are reached at equal distances (at equal times with 'eq'); a window with a single place is a stay; the jump to the next window falls in the millisecond before the cut
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const within8 = wins => t => wins.some(([a, b]) => t >= a && t < b);
  // ---- the places. Moses cuts the tablets at the quarry (34:1), climbs from CL0 to the ledge (34:4), stands there with the LORD (34:5-28), comes down the slope (34:29) and stops at the edge of the camp at MST (34:30)
  const CL0 = [5.15, 3.5], DS0 = [5.45, 1.5], DS1 = [5.3, 3.0], MST = [5.4, 6.2];
  // ---- Moses
  const MOSEG = [[2.0, 4.95, [QRY]], [4.95, 8.0, [CL0, LEDP]], [8.0, 52.95, [LEDP]], [53.0, 54.3, [DS0, DS1]], [54.3, 58.0, [DS1, MST]], [58.0, 62.9, [MST]]];
  const KN = tt => ON(tt, 29.7, 30.2, 37.6, 38.3);                // bowed to the ground (34:8; the figures have no legs: the body is lowered and leans forward)
  const CARRY = tt => ON(tt, 4.8, 5.0, 8.4, 8.9) + ON(tt, 52.9, 53.0, 62.95, 63.0);   // the tablets are held in both hands
  act(MO, pth(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 4.95) return toP([p.x, p.z], QTP); const c = pcAt(tt); if (tt < 52.95) return toP([p.x, p.z], c) + .03 * Math.sin(tt * .5); return null; },
    ex: tt => { const k = KN(tt), cr = CARRY(tt), hm = HAM(tt), st = ON(tt, 45.6, 46.2, 52.4, 52.9);
      return mixA({ lx: .015 * Math.sin(tt * 1.2) + .26 * k + .06 * st + .1 * hm },
        { s: 1 - .18 * k + .006 * Math.sin(tt * 1.4) },
        aF(.9 * cr), aF(.4 * k), aF(.25 * st), aO(.4 * ON(tt, 38.9, 39.4, 43.6, 44.4)), aO(.35 * ON(tt, 13.9, 14.4, 21.6, 22.2)),
        tt > 2.3 && tt < 4.8 ? { a1x: HAMX(tt) + .3, a1z: .14, a0x: -.5 * smooth(2.3, 2.6, tt), a0z: -.2 } : {}); } });
  // ---- the people: each stands at the door of a tent of the camp, looking at the mountain (34:3); three or four at each of the ten tents
  const DOORP = (i) => { const ti = i % 10, sl = Math.floor(i / 10), [cx, cz, d] = CTE[ti], dd = d * Math.PI / 180, dx = Math.cos(dd), dz = -Math.sin(dd), px = -dz, pz = dx, r = .78 + .15 * (sl % 2), lat = (sl - 1) * .24 + (ti % 2 ? .05 : -.05); return [cx + dx * r + px * lat, cz + dz * r + pz * lat]; };
  CROWD.forEach((f, i) => {
    const home = DOORP(i), kid = KID.includes(f), ph = i * 1.7, wins = [[0, 62.9, [home]]];
    act(f, pth(wins), { show: within8(wins), sp: kid ? 13.5 : 11, ph,
      face: (tt, p) => { if (p.mv) return null; if (tt < 53.2) return toP([p.x, p.z], SUMF) + .03 * Math.sin(tt * .7 + i); return toP([p.x, p.z], MST) + .03 * Math.sin(tt * .6 + i); },
      ex: tt => { const wk = ON(tt, 4.0 + .05 * (i % 9), 4.8 + .05 * (i % 9), 52.2, 53.0), fr = ON(tt, 57.1 + .06 * (i % 7), 57.9 + .06 * (i % 7), 62.8, 63.0);
        return mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) + .1 * wk - .2 * fr }, { s: 1 - .1 * fr * (i % 3 ? 0 : 1) + .006 * Math.sin(tt * 1.4 + ph) }, aF(.35 * wk), aF(.7 * fr)); } }); });
  // ---- what is added to the figures: the mallet at the quarry, the tablets (held, put down, held again), the radiance of Moses' face
  const _mid = new THREE.Vector3(), _hl = new THREE.Vector3(), _hr = new THREE.Vector3(), _hd = new THREE.Vector3();
  const post84 = t => {
    TP.forEach(f => { f.group.visible = false; }); ofc.group.visible = false;
    const mv = MO.group.visible, ry = MO.group.rotation.y;
    // the mallet in the right hand (2.3-4.8)
    { const on = mv && t > 2.3 && t < 4.8; if (on) { const th = HAMX(t) + .3, zz = -Math.sin(th), yy = -Math.cos(th); hold(MO, 1, mal, [zz * Math.sin(ry), yy, zz * Math.cos(ry)], true); } else mal.visible = false; }
    // the tablets: on the ground at the quarry while they are cut (2.35-4.95), in the hands while he climbs (4.95-8.6), put down on the ledge (8.6-9.4), in the hands again from 53.0
    const cut = mv && t >= 2.35 && t < 4.95, carried = mv && ((t >= 4.95 && t < 8.6) || t >= 53.0), put = mv && t >= 8.6 && t < 53.0, on = cut || carried || put;
    tabGrp.visible = on; tabGl.visible = on; tabL.intensity = 0;
    if (on) {
      let px, py, pz, rx = 0, ryy = ry, sc = 1;
      if (cut) { px = QTP[0]; pz = QTP[1]; py = hC(px, pz) + .115; ryy = .25; rx = -.08; sc = nsm(.55 + .45 * smooth(2.4, 4.7, t)); py = hC(px, pz) + .115 * sc; }
      else { MO.group.updateMatrixWorld(true); _hl.copy(handW(MO, 0)); _hr.copy(handW(MO, 1)); _mid.copy(_hl).add(_hr).multiplyScalar(.5); const hx = _mid.x + Math.sin(ry) * .035, hy = _mid.y + .085, hz = _mid.z + Math.cos(ry) * .035;
        if (carried) { px = hx; py = hy; pz = hz; ryy = ry; }
        else { const q = smooth(8.6, 9.4, t), gx = TBP[0], gz = TBP[1], gy = hC(gx, gz) + .115; px = lerp(hx, gx, q); pz = lerp(hz, gz, q); py = lerp(hy, gy, q) + .05 * Math.sin(Math.PI * q); ryy = lerp(ry, .35, q); rx = -.1 * q; } }
      tabGrp.rotation.set(rx, ryy, 0); tabGrp.scale.setScalar(sc); tabGrp.position.set(px, py, pz);
      // the lines of light that are written on the tablets (48.95-52.3); none before, all of them after
      const pr = smooth(49.0, 52.3, t), lit = t >= 53.0 ? 1 : pr;
      tabRows.forEach(m => { const { r, sx, i } = m.userData, w = [.09, .07, .09, .06, .08, .09, .05][r], f = clamp(lit * 14.5 - i), flash = 1 + 1.2 * ON(t, 49.0 + i * .22, 49.1 + i * .22, 49.2 + i * .22, 49.55 + i * .22) * (t < 53 ? 1 : 0);
        m.visible = f > .01; m.scale.set(w * (.3 + .7 * f), .0065, .002); m.position.set(sx * .082 + (sx > 0 ? .004 : -.004) - (1 - f) * .03 * sx * 0, .072 - .0265 * r, .0125); m.material.opacity = Math.min(1, f * (.8 + .2 * Math.sin(t * 6 + r + sx)) * flash); });
      const gl = (.1 + .55 * lit) * (.9 + .1 * Math.sin(t * 4)); tabGl.position.set(px, py + .02, pz); tabGl.scale.set(.34 + .2 * lit, .34 + .2 * lit, 1); tabGl.material.opacity = gl * (carried ? 1 : 1);
      tabL.position.set(px, py + .14, pz + .1); tabL.intensity = (.15 + 1.0 * lit) * (put ? 1 : .6); }
    else tabRows.forEach(m => { m.visible = false; });
    // the radiance of the face (34:29-30): from the descent on
    { const u = mv ? smooth(53.2, 54.8, t) : 0, s = MO.group.scale.y, hx = MO.group.position.x, hy = MO.group.position.y + 1.0 * s, hz = MO.group.position.z, pu = 1 + .04 * Math.sin(t * 5);
      radG.visible = radC.visible = u > .01; radG.position.set(hx, hy, hz); radC.position.set(hx, hy, hz); radG.scale.setScalar(.6 * pu * (.6 + .4 * u)); radC.scale.setScalar(.16 * pu); radG.material.opacity = .34 * u; radC.material.opacity = .34 * u;
      radL.position.set(hx + Math.sin(ry) * .12, hy + .04, hz + Math.cos(ry) * .12); radL.intensity = .9 * u; }
  };
