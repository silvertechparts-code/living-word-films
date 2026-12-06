  // ================================ the acts (Exodus 27)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only a few of it are in this episode)
  // ---- Moses stands at the foot of the mountain, west of the court, and looks at the mountain while the LORD speaks (0.3-2.3) and as it was shown there (24.2-27.2); later he looks at the court
  const MP2 = [5.45, 5.3];
  const MOR = route(0, MP2).wait(64.5);
  act(MO, MOR.keys, { show: W_(0, 64.5), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.5 || (tt >= 22.4 && tt < 27.4)) return toP([p.x, p.z], [7.2, -.6]); return toP([p.x, p.z], TC) + .04 * Math.sin(tt * .5); },
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 0.6, 1.0, 2.0, 2.4)), aO(.5 * ON(tt, 24.4, 24.9, 26.6, 27.2)), aF(.3 * ON(tt, 58.8, 59.4, 64.0, 65.0))) });
  // ---- three Israelites bring the oil (27:20): jars in their hands, in through the gate and across the court to the altar
  const BR = [[HB[0], [13.5, 4.6], [11.7, 5.4]], [HB[1], [13.9, 5.1], [12.0, 5.7]], [HB[2], [13.7, 5.5], [11.2, 5.05]]];
  BR.forEach(([f, p0, p1], i) => { const rt = route(44.2 + .22 * i, p0).go(.62, [12.75, 4.78 + .2 * (i - 1)]).go(.62, p1).wait(49.8);
    act(f, rt.keys, { show: W_(44.1, 49.8), sp: 9, ph: i * 2.1, face: (tt, q) => q.mv ? null : toP([q.x, q.z], [OX, OZ]) + .05 * Math.sin(tt * .7 + i), ex: tt => mixA({ lx: .01 }, aF(.75)) }); });
  // ---- Aaron and his sons (27:21): small figures of the cutaway, in the holy place by the lampstand, from evening to morning
  const PROPT = (sd, o, sc) => { const p = person(rng(sd), { pants: '#e0d4b8', skin: '#b08058', cloth: '#efe6d0', sash: '#6a4a2a', seed: sd, ...o }, sc); g.add(p.group); p.group.visible = false; return p; };
  const AAS = PROPT(5701, { top: '#6a5a8a', hair: '#6a665e', beard: '#7a766c', mantle: '#8a4a3a' }, .2);
  const SONS = [PROPT(5711, { top: '#6a8a9a', hair: '#241610', beard: '#2a1a10' }, .19), PROPT(5712, { top: '#8a7a5a', hair: '#241610', beard: '#2a1a10', skin: '#b88a60' }, .19), PROPT(5713, { top: '#7a6a8a', hair: '#2a1a10', skin: '#a8754c' }, .19)];
  const PS = [[AAS, [8.74, 5.1]], [SONS[0], [9.0, 4.78]], [SONS[1], [8.1, 4.95]], [SONS[2], [8.98, 5.35]]];
  PS.forEach(([f, p], i) => { const rt = route(52.0, p).wait(63.0);
    act(f, rt.keys, { show: W_(52.0, 56.9), sp: 6, ph: i * 1.7, face: (tt, q) => toP([q.x, q.z], i === 0 ? LS : (i === 1 ? LS : [LS[0] - .1, LS[1] - .3])) + .06 * Math.sin(tt * .6 + i),
      ex: tt => mixA({ lx: .01 }, i === 0 ? aOne(.9 * ON(tt, 52.9, 53.5, 55.6, 56.1)) : aF(.3 * ON(tt, 53.0, 53.6, 56.0, 56.6))) }); });
  // props held in the hands are placed after the actors have been posed (post27 is called after the actor loop)
  const post27 = t => { BR.forEach(([f], i) => { hold(f, 0, JARS27[i], [.04, 1, .25], t >= 44.1 && t < 49.8); }); };
