  // ================================ the acts
  const HS_ = 0;
  const K = (tt, pts) => { if (tt <= pts[0][0]) return pts[0][1]; for (let q = 1; q < pts.length; q++) if (tt <= pts[q][0]) { const [a, va] = pts[q - 1], [b, vb] = pts[q]; return va + (vb - va) * ease.inOutSine(clamp((tt - a) / (b - a))); } return pts[pts.length - 1][1]; };
  // ---- the people: the same people on the shore (the song), on the march, at Marah and at Elim
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // 5 + 4 + 8 + 14 = 31
  const NC = CROWD.length, WOM = [5, 6, 7, 8, 28, 29, 30], MIR = CROWD[5], TST = 17;
  const DANC = WOM.filter(i => i !== 5);                                                  // the six women who follow Miriam (15:20)
  const SCX = [12.5, 12.8, 13.1, 13.4, 13.7], SCZ = [-.9, -.53, -.16, .21, .58, .95, 1.32];
  const SLOTS = []; for (let c = 0; c < 5; c++) for (let r = 0; r < 7; r++) { if (c >= 3 && (r === 0 || r === 6)) continue; SLOTS.push([c, r]); }   // 31 places on the shore, column by column from the west
  const FIXEDW = { 5: [1, 6], 6: [0, 6], 7: [2, 6], 8: [0, 5], 28: [1, 5], 29: [2, 5], 30: [3, 5] };      // the women stand at the south edge
  const usedS = new Set(Object.values(FIXEDW).map(([c, r]) => c * 10 + r)), freeSl = SLOTS.filter(([c, r]) => !usedS.has(c * 10 + r));
  const SC = CROWD.map((f, i) => i in FIXEDW ? FIXEDW[i] : null); { let q = 0; for (let i = 0; i < NC; i++) if (!SC[i]) SC[i] = freeSl[q++]; }
  const P0 = CROWD.map((f, i) => [SCX[SC[i][0]] + ((i * 5) % 3 - 1) * .035, SCZ[SC[i][1]] + ((i * 3) % 4 - 1.5) * .025]);
  const ORDL = CROWD.map((f, i) => i).sort((a, b) => SC[a][0] - SC[b][0] || SC[a][1] - SC[b][1]), ORD = []; ORDL.forEach((i, k) => { ORD[i] = k; });
  // the places round the pool of Marah: four arcs on the east and the south side, none in front of Moses
  const MSL = []; [1.75, 2.25, 2.75, 3.25].forEach((RR, ri) => { const dth = .52 / RR; for (let a = -.96 + (ri % 2) * dth / 2; a <= 1.75; a += dth) { if (Math.abs(a) < .3) continue; const x = MAR[0] + RR * Math.cos(a), z = MAR[1] + RR * Math.sin(a); if (z < 6.0 || x > 13.3) continue; MSL.push([x, z]); } });
  while (MSL.length > NC - 1) MSL.splice(MSL.length - 1 - ((MSL.length * 5) % 9), 1);
  if (MSL.length < NC - 1) throw new Error('not enough places at Marah: ' + MSL.length);
  const MS = []; { let q = 0; ORDL.forEach(i => { if (i !== TST) MS[i] = MSL[q++]; }); }
  const TASTE = [MAR[0] + 1.28 * Math.cos(.7), MAR[1] + 1.28 * Math.sin(.7)], TSTAND = [MAR[0] + 1.85 * Math.cos(.96), MAR[1] + 1.85 * Math.sin(.96)];   // the man who tastes the water kneels at the south-east bank
  MS[TST] = TSTAND;
  // the twelve who drink at the bank (15:25), kneeling
  const DRK = CROWD.map((f, i) => i).filter(i => (i * 11) % 31 < 12 && i !== 5), BANK = []; DRK.forEach((i, k) => { const a = (28 + k * 10.5) * Math.PI / 180, RR = k % 2 ? 1.52 : 1.28; BANK[i] = [MAR[0] + RR * Math.cos(a), MAR[1] + RR * Math.sin(a)]; });
  // Elim: the places among the springs, the fires, the tents and the palm trees
  const ELOB = [...ELSP.map(p => [p[0], p[1], .2]), ...ELFI.map(p => [p[0], p[1], .42]), ...ELTE.map(p => [p[0], p[1], .62]), ...ELPA.map(p => [p[0], p[1], .24])];
  const KNL = CROWD.map((f, i) => i).filter(i => (i * 7) % 31 < 8 && i !== 5);                                  // eight kneel at the springs
  const EL = []; KNL.forEach((i, k) => { const sp = ELSP[(k * 3 + 1) % 12], dx = sp[0] - ELM[0], dz = sp[1] - ELM[1], dl = Math.hypot(dx, dz) || 1; EL[i] = [sp[0] + .3 * dx / dl, sp[1] + .3 * dz / dl]; });
  { const used = KNL.map(i => EL[i]); let tries = 0; for (let i = 0; i < NC; i++) { if (EL[i]) continue; for (; tries < 4000; tries++) { const a = tries * 2.39996 + .4, r = Math.sqrt(.8 + 11.4 * ((tries * .754878) % 1)), x = ELM[0] + r * Math.cos(a), z = ELM[1] + r * Math.sin(a) * .9;
        if (Math.hypot(x, z) > 12.6 || z > 11.3 || ELOB.some(([ox, oz, rd]) => Math.hypot(x - ox, z - oz) < rd) || used.some(([ux, uz]) => Math.hypot(x - ux, z - uz) < .42)) continue; EL[i] = [x, z]; used.push(EL[i]); tries++; break; } if (!EL[i]) throw new Error('no place at Elim for ' + i); } }
  // ---- Moses sings on the rock (15:1), leads them into the wilderness of Shur (15:22), cries out at Marah (15:25), is shown the wood and throws it in, hears the LORD (15:26), and comes to Elim (15:27)
  const DC = [12.95, 3.0], WP = [[12.3, 2.3], [12.4, 4.6], [11.2, 6.6], [9.9, 7.9]], MEL = [4.95, 8.1];
  const mFace = tt => { let a = HW; a = aLerp(a, faceTo(ROCK, DC), smooth(16.4, 17.4, tt)); a = aLerp(a, 0, smooth(22.8, 23.6, tt)); return a; };
  act(MO, [[0, ROCK[0], ROCK[1], 'L']], { show: W_(0, 24.0), face: mFace, y: () => RH, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aU(.7 * ON(tt, 4.0, 4.8, 8.8, 9.6)), aO(.6 * ON(tt, 9.8, 10.6, 12.4, 13.0)), aU(.9 * ON(tt, 13.0, 13.7, 15.2, 16.0)), aF(.3 * ON(tt, 16.6, 17.4, 22.0, 23.0))) });
  const MR = route(24.0, ROCK); WP.forEach(q => MR.go(1.45, q)); MR.go(1.0, MP).wait(53.4).go(1.1, [8.7, 9.7]).go(1.2, [6.4, 9.5]).go(1.2, MEL);
  const MOF = tt => aLerp(faceTo(MP, MAR), faceTo(MEL, [7.2, 9.0]), smooth(56.8, 57.6, tt));
  act(MO, MR.keys, { show: W_(24.0, 60.7), sp: 8.6, face: (tt, p) => p.mv ? null : MOF(tt), y: tt => RH * (1 - smooth(24.0, 24.6, tt)),
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + K(tt, [[36.6, 0], [37.2, -.16], [38.9, -.16], [39.4, 0], [39.8, .5], [40.2, .55], [40.55, 0], [45.4, 0], [46.0, .1]]) },
      aU(.85 * ON(tt, 36.9, 37.5, 38.9, 39.5)), { a0x: K(tt, [[39.55, 0], [39.85, -.8], [40.2, -.8], [40.55, ARMT], [40.95, ARMT], [41.2, -.9], [41.7, 0]]), a0z: -.3 * ON(tt, 40.3, 40.6, 40.95, 41.3) },
      aF(.35 * ON(tt, 41.9, 42.6, 44.5, 45.2)), aF(.3 * ON(tt, 45.8, 46.6, 53.0, 53.6)), aO(.45 * ON(tt, 29.6, 30.2, 30.9, 31.5)), aF(.3 * ON(tt, 57.4, 58.4, 99, 100))) });
  // ---- Miriam the prophet, Aaron's sister, takes a tambourine and the women follow her, dancing (15:20)
  const DCR = .62, OMG = .95;
  const ringPt = (th) => [DC[0] + DCR * Math.cos(th), DC[1] + DCR * Math.sin(th)];
  // ---- every one of the people has a route: the song, the march, Marah, the drinking, Elim
  const CROWD_KEYS = [];
  CROWD.forEach((f, i) => {
    const kid = KID.includes(f), dancer = DANC.includes(i), j = DANC.indexOf(i), v = (kid ? 1.5 : 1.7) + ((i * 3) % 5) * .02, ox = ((i * 7) % 7 - 3) * .09, oz = ((i * 5) % 7 - 3) * .09, t0m = 24.0 + ORD[i] * .07;
    const rt = route(0, P0[i]); let ta = 0, tEnd = 0, th0 = 0;
    const march = (fromW) => { for (let q = fromW; q < WP.length; q++) rt.go(v, [WP[q][0] + ox, WP[q][1] + oz]); };
    if (i === 5) { rt.wait(12.9).go(1.0, DC).wait(24.9); march(1); }
    else if (dancer) { th0 = j * Math.PI / 3 + .4; rt.wait(19.8 + .12 * j).go(1.6, ringPt(th0)); ta = rt.keys[rt.keys.length - 1][0]; tEnd = 24.4 + .15 * j;
      for (let tt = ta + .4; tt < tEnd + .2; tt += .4) { const p = ringPt(th0 + OMG * (tt - ta)); rt.keys.push([tt, p[0], p[1], 'L']); } march(1); }
    else { rt.wait(t0m); march(0); }
    if (i === TST) { rt.go(1.0, TASTE); const tz = rt.keys[rt.keys.length - 1][0]; rt.wait(32.7).go(1.0, TSTAND); }
    else rt.go(v, MS[i]);
    const tMar = rt.keys[rt.keys.length - 1][0];
    let tdk = 0, tkn = 0;
    if (DRK.includes(i)) { tdk = 45.2 + .1 * DRK.indexOf(i); rt.wait(tdk).go(1.2, BANK[i]); tkn = rt.keys[rt.keys.length - 1][0]; rt.wait(50.4 + .05 * DRK.indexOf(i)).go(1.2, MS[i]); }
    const tE = 53.2 + ORD[i] * .05, sy = .15 * ((i * 3) % 5 - 2) * .4;
    rt.wait(tE).go(1.4, [7.4, 9.9 + sy]).go(1.5, [5.8, 9.7 + sy]).go(1.5, EL[i]); const tElim = rt.keys[rt.keys.length - 1][0];
    CROWD_KEYS[i] = rt.keys;
    const kneelEl = KNL.includes(i);
    const songFace = tt => HW + ((i * 7) % 5 - 2) * .05;
    const fc = (tt, p) => { if (p.mv) return null;
      if (tt < 24.5) { if (i === 5) return HW + 2.6 * (clamp(tt, 20.2, 24.4) - 20.2); if (dancer) return null; return tt < 17 ? songFace(tt) : aLerp(songFace(tt), faceTo([p.x, p.z], DC), .55 * smooth(19.0, 19.8, tt)); }
      if (tt < tE) { const hs = .35 * Math.sin(tt * 3.1 + i) * ON(tt, 33.2, 33.8, 36.3, 36.9); return faceTo([p.x, p.z], MAR) + hs; }
      return faceTo([p.x, p.z], ELM) + .15 * Math.sin(tt * .9 + i); };
    const exf = tt => mixA({ lx: .012 + .01 * Math.sin(tt * 1.3 + i) },
      // the song: arms up, then open, then in front
      (i % 3 === 0) ? aU(.55 * ON(tt, 4.2 + .05 * (i % 6), 5.0, 8.8, 9.6)) : aO(.45 * ON(tt, 4.4, 5.2, 8.8, 9.6)),
      (i % 2) ? aU(.5 * ON(tt, 10.0 + .04 * (i % 5), 10.8, 15.2, 16.2)) : aO(.55 * ON(tt, 9.8, 10.6, 15.4, 16.4)),
      dancer || i === 5 ? {} : ((i % 2) ? aF(.4 * ON(tt, 16.6, 17.4, 23.0, 24.0)) : aU(.3 * ON(tt, 19.8 + .05 * (i % 5), 20.6, 22.8, 23.8))),
      dancer ? aU(.75 * ON(tt, ta - .4, ta + .3, tEnd, tEnd + .5)) : {},
      i === 5 ? mixA(aU(.45 * ON(tt, 12.8, 13.8, 19.2, 19.8)), { a0x: (-2.15 + .25 * Math.sin(tt * 12)) * ON(tt, 19.5, 20.0, 24.3, 24.8), a1x: -1.9 * ON(tt, 19.8, 20.3, 24.3, 24.8), a0z: -.25 * ON(tt, 19.8, 20.3, 24.3, 24.8), a1z: .25 * ON(tt, 19.8, 20.3, 24.3, 24.8) }) : {},
      // Marah: they grumble (15:24), then marvel (15:25) and drink
      (i % 2 && i !== TST) ? aO(.5 * ON(tt, 33.2 + .05 * (i % 6), 33.9, 36.2, 36.9)) : ((i % 5 === 0 && i !== TST) ? aP(.5 * ON(tt, 33.4, 34.0, 36.0, 36.8)) : {}),
      aU(.6 * ON(tt, 41.9 + .03 * (i % 7), 42.7, 44.5, 45.4)),
      i === TST ? mixA({ lx: K(tt, [[31.1, 0], [31.5, .9], [32.0, .9], [32.3, -.3], [32.9, -.3], [33.4, 0]]) }, aU(.5 * ON(tt, 32.1, 32.5, 32.9, 33.4))) : {},
      (DRK.includes(i)) ? { lx: .95 * ON(tt, tkn + .1, tkn + .7, 50.0 + .05 * DRK.indexOf(i), 50.5 + .05 * DRK.indexOf(i)) } : {},
      kneelEl ? { lx: .95 * ON(tt, tElim + .1, tElim + .7, 99, 100) } : {});
    const yf = tt => -.1 * Math.max(i === TST ? ON(tt, 31.2, 31.7, 32.0, 32.4) : 0, DRK.includes(i) ? ON(tt, tkn + .1, tkn + .7, 50.0 + .05 * DRK.indexOf(i), 50.5 + .05 * DRK.indexOf(i)) : 0, kneelEl ? ON(tt, tElim + .1, tElim + .7, 99, 100) : 0);
    act(f, rt.keys, { show: W_(0, 60.7), sp: kid ? 13.5 * v : 11 * v, ph: i * 1.7, face: fc, y: yf, ex: exf });
  });
