  // ================================ the acts (Exodus 35)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31: all the people of the camp (0-4 children, 5-8 women, 9-16 men, 17-30 Hebrews)
  // a path through windows: [t0, t1, [p, q, ...], 'eq'?]: the points are reached at equal distances (at equal times with 'eq'); a window with a single place is a stay; the jump to the next window falls in the millisecond before the cut
  const pth = wins => { const ks = [];
    wins.forEach(([t0, t1, pts, eq], i) => { const nx = wins[i + 1], tE = nx ? Math.min(t1, nx[0] - .002) : t1; let tot = 0; const dd = pts.map((p, q) => q ? (tot += Math.hypot(p[0] - pts[q - 1][0], p[1] - pts[q - 1][1]), tot) : 0);
      pts.forEach((p, q) => { const f = pts.length < 2 ? 0 : (eq || tot < .001 ? q / (pts.length - 1) : dd[q] / tot); ks.push([q === 0 ? (i === 0 ? t0 : t0 - .001) : t0 + (tE - t0) * f, p[0], p[1], 'L']); });
      if (pts.length === 1) ks.push([tE, pts[0][0], pts[0][1], 'L']); });
    for (let q = 1; q < ks.length; q++) if (!(ks[q][0] > ks[q - 1][0])) ks[q][0] = ks[q - 1][0] + .0005;
    return ks; };
  const within8 = wins => t => wins.some(([a, b]) => t >= a && t < b);
  const DOORP = (i) => { const ti = i % 10, sl = Math.floor(i / 10), [cx, cz, d] = CTE[ti], dd = d * Math.PI / 180, dx = Math.cos(dd), dz = -Math.sin(dd), px = -dz, pz = dx, r = .78 + .15 * (sl % 2), lat = (sl - 1) * .24 + (ti % 2 ? .05 : -.05); return [cx + dx * r + px * lat, cz + dz * r + pz * lat]; };
  const OCp = [OCX, OCZ], MCp = [MCX, MCZ], dist2 = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  // ---- Moses stands at the north side of the cloth and speaks to the people (35:1-35); he does not leave his place
  const MOSEG = [[0, 62.9, [MCp]]];
  act(MO, pth(MOSEG), { show: within8(MOSEG), sp: 8,
    face: (tt, p) => toP([p.x, p.z], [OCX + .1 * Math.sin(tt * .3), OCZ + 1.2]),
    ex: tt => mixA({ lx: .012 * Math.sin(tt * 1.2) }, { s: 1 + .006 * Math.sin(tt * 1.4) },
      aO(.45 * ON(tt, 1.0, 1.6, 3.6, 4.4)), aF(.55 * ON(tt, 5.0, 5.4, 7.4, 8.0)), aOne(.7 * ON(tt, 8.4, 8.8, 9.7, 10.1)), aO(.55 * ON(tt, 10.0, 10.4, 11.6, 12.2)),
      aO(.6 * ON(tt, 14.6, 15.1, 17.8, 18.6)), aOne(.5 * ON(tt, 19.8, 20.2, 22.6, 23.2)), aP(.4 * ON(tt, 23.4, 23.8, 26.6, 27.2)),
      aO(.6 * ON(tt, 27.7, 28.2, 31.0, 31.8)), aF(.35 * ON(tt, 33.4, 34.0, 37.0, 38.0)), aF(.25 * ON(tt, 41.0, 41.6, 49.6, 50.4)),
      aO(.5 * ON(tt, 51.6, 52.1, 54.0, 54.6)), aP(.55 * ON(tt, 54.6, 55.0, 56.6, 57.2)), aO(.4 * ON(tt, 57.6, 58.1, 59.6, 60.4))) });
  // ---- the people. Each comes out of the door of a tent (0.7-2.4), gathers round the cloth in two arcs (35:1); the skilled step forward (35:10); all leave for their tents (35:20) and come back each with a bundle (35:21-22)
  const SKS = new Set(D85.SKILLED), SPNP = D85.SPN, FWD = s => [s[0] + (OCX + (s[0] - OCX) * .5 - s[0]) * .45, s[1] + (OCZ + .36 - s[1]) * .45];
  const CP = CROWD.map((f, i) => { const home = DOORP(i), slot = D85.SLOT[i], d = dist2(home, slot), ts = .7 + .035 * (i % 12), ta = ts + clamp(d / .95, 1.5, 3.3), tl = 33.0 + .03 * (i % 9), tr = tl + clamp(d / 1.2, 1.2, 2.2), tc = clamp(d / .95, 1.5, 3.0), tb = Math.max(37.9 + .095 * D85.RANK[i], tr + .15 + tc);
    return { home, slot, ts, ta, tl, tr, td: tb - tc, tb }; });
  const TA2 = k => 46.3 + .06 * k;
  const CWINS = i => { const c = CP[i], w = [[0, c.ts, [c.home]], [c.ts, c.ta, [c.home, c.slot]]]; let at = c.slot;
    if (SKS.has(i)) { const fw = FWD(c.slot); w.push([c.ta, 27.7, [c.slot]], [27.7, 28.7, [c.slot, fw]], [28.7, c.tl, [fw]]); at = fw; } else w.push([c.ta, c.tl, [c.slot]]);
    w.push([c.tl, c.tr, [at, c.home]], [c.tr, c.td, [c.home]], [c.td, c.tb, [c.home, c.slot]]);
    if (i >= 5 && i <= 8) { const k = i - 5, sp = SPNP[k], ta2 = TA2(k), ts2 = ta2 - clamp(dist2(c.slot, sp) / .9, 1.4, 3.2); w.push([c.tb, ts2, [c.slot]], [ts2, ta2, [c.slot, sp]], [ta2, 62.9, [sp]]); }
    else if (i === 1) w.push([c.tb, 56.6, [c.slot]], [56.6, 57.9, [c.slot, KDP]], [57.9, 62.9, [KDP]]);
    else w.push([c.tb, 62.9, [c.slot]]);
    for (let q = 1; q < w.length; q++) if (!(w[q][0] >= w[q - 1][0] && w[q][0] < w[q][1])) throw new Error('crowd window ' + i + ' ' + q + ' ' + JSON.stringify(w[q - 1].slice(0, 2)) + JSON.stringify(w[q].slice(0, 2)));
    return w; };
  CROWD.forEach((f, i) => {
    const c = CP[i], wins = CWINS(i), kid = KID.includes(f), ph = i * 1.7, spn = i >= 5 && i <= 8, k5 = i - 5;
    act(f, pth(wins), { show: within8(wins), sp: kid ? 13.5 : 11, ph,
      face: (tt, p) => { if (p.mv) return null; if (i === 1 && tt >= 57.9) return toP([p.x, p.z], [BZP[0], BZP[1]]); if (spn && tt >= TA2(k5)) return toP([p.x, p.z], OCp) + .05 * Math.sin(tt * .7 + i);
        if (tt < c.ts || (tt > c.tr && tt < c.td)) return toP([p.x, p.z], OCp) + .04 * Math.sin(tt * .7 + i); return toP([p.x, p.z], [MCX, MCZ + .3]) + .03 * Math.sin(tt * .7 + i); },
      ex: tt => { const car = ON(tt, c.td, c.td + .25, c.tb, c.tb + .25), sk = SKS.has(i) ? ON(tt, 27.8, 28.2, 31.5, 32.3) : 0, sw = spn ? ON(tt, TA2(k5) + .1, TA2(k5) + .6, 62.8, 63.0) : 0;
        return mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) }, { s: 1 + .006 * Math.sin(tt * 1.4 + ph) }, aF(.9 * car), aF(.25 * sk),
          sw > .01 ? { a1x: -.55 * sw + .3 * sw * Math.sin(tt * 7 + k5), a0x: -.5 * sw + .15 * sw * Math.sin(tt * 5 + 1 + k5), a0z: .1 * sw, a1z: -.1 * sw } : {}); } }); });
  // ---- Bezalel and Oholiab (35:30-35): they come in from behind the tents at the west and the east and stand beside Moses (50.9-53.0); the light is on them from 53.9
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const BEZ = PROPT(5831, { pants: '#e0d4b8', top: '#a8743a', skin: '#b08058', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#40399a' }, .42);       // Bezalel: a tan tunic, a blue sash, bare head, dark curls and beard
  const OHO = PROPT(5832, { pants: '#e0d4b8', top: '#5a7a5a', skin: '#a8714a', hair: '#241610', beard: '#2a1a10', cloth: '#efe6d0', sash: '#7a3a90' }, .43);       // Oholiab: a green tunic, a purple sash, a pale head cloth
  const BEZSEG = [[50.9, 53.0, [[1.3, 8.9], [BZP[0] + .05, BZP[1]]]], [53.0, 62.9, [[BZP[0] + .05, BZP[1]]]]], OHOSEG = [[50.9, 53.0, [[6.9, 8.7], [OHP[0] + .05, OHP[1]]]], [53.0, 62.9, [[OHP[0] + .05, OHP[1]]]]];
  act(BEZ, pth(BEZSEG), { show: within8(BEZSEG), sp: 8, ph: .3,
    face: (tt, p) => { if (p.mv) return null; if (tt >= 58.0) return toP([p.x, p.z], KDP) + .03 * Math.sin(tt * .8); return toP([p.x, p.z], [OCX, OCZ + 1.0]) + .03 * Math.sin(tt * .6); },
    ex: tt => mixA({ lx: .012 + .008 * Math.sin(tt * 1.3) }, { s: 1 + .006 * Math.sin(tt * 1.4) }, aF(.3 * ON(tt, 52.0, 52.6, 55.8, 56.4)), aOne(.7 * ON(tt, 58.3, 58.7, 60.0, 60.5))) });
  act(OHO, pth(OHOSEG), { show: within8(OHOSEG), sp: 8, ph: 1.1,
    face: (tt, p) => { if (p.mv) return null; return toP([p.x, p.z], [OCX, OCZ + 1.0]) + .03 * Math.sin(tt * .6 + 1); },
    ex: tt => mixA({ lx: .012 + .008 * Math.sin(tt * 1.2 + 1) }, { s: 1 + .006 * Math.sin(tt * 1.4 + 1) }, aF(.3 * ON(tt, 52.0, 52.6, 55.8, 56.4)), aF(.2 * ON(tt, 58.3, 58.7, 60.0, 60.5))) });
  // ---- the warm glow on the heart of the man who gives willingly (35:5, 35:21): fixed to his chest
  CROWD[HRT].group.add(hrtG); hrtG.position.set(0, .68, .2); hrtG.scale.set(.5, .5, 1);
  // ---- what is added to the figures: the bundles, the spindles of the women, the glow on the heart
  const post85 = t => {
    TP.forEach(f => { f.group.visible = false; }); ofc.group.visible = false;
    CROWD.forEach((f, i) => { const c = CP[i], m = BUN[i], ks = KID.includes(f) ? .7 : 1;
      if (t < c.td) { m.visible = false; return; }
      const s = f.group.scale.y, ry = f.group.rotation.y, px = f.group.position.x, py = f.group.position.y, pz = f.group.position.z, sx = px + Math.sin(ry) * .26 * s, sy = py + .6 * s, sz = pz + Math.cos(ry) * .26 * s, L = LAND(i);
      m.visible = true; m.rotation.set(0, ry, 0);
      if (t < c.tb) { m.position.set(sx, sy, sz); m.scale.setScalar(nsm(ks * smooth(c.td - .05, c.td + .2, t))); }
      else { const q = clamp((t - c.tb) / .45), e = q * q * (3 - 2 * q); m.position.set(lerp(sx, L[0], e), lerp(sy, L[2], e) + .16 * Math.sin(Math.PI * q), lerp(sz, L[1], e)); m.rotation.y = lerp(ry, i * 1.3, e); m.scale.setScalar(ks * lerp(1, .8, e)); } });
    WIV.forEach((f, k) => { const on = t > TA2(k) + .05 && f.group.visible, ry = f.group.rotation.y; hold(f, 1, SPD[k], [Math.sin(ry) * .45, 1, Math.cos(ry) * .45], on); });
    { const c = CP[HRT], a = ON(t, 16.9, 17.5, 19.2, 19.8) + .8 * ON(t, c.td, c.td + .4, c.tb, c.tb + .5); hrtG.visible = a > .01; hrtG.material.opacity = .62 * a * (.9 + .1 * Math.sin(t * 6)); }
  };
