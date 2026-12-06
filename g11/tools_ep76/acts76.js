  // ================================ the acts (Exodus 26)
  const toP = (a, b) => faceTo(a, b);
  const CROWD = [...KID, ...WIV, ...VQ, ...HB];   // (the shared code of the world refers to CROWD; only six men of it are in this episode)
  const aUp = k => k > .001 ? { a0x: -2.7 * k, a1x: -2.7 * k, a0z: -.28 * k, a1z: .28 * k } : {};          // both arms raised
  // ---- the craftsmen (cinematic interpretation: Scripture gives the instructions, not the workers): six men stand round the terrace and watch the tent grow; at the setup (26.2-29.0) they lift their arms to the sheets
  const WK = [[HB[0], [7.05, 3.5]], [HB[1], [8.0, 3.4]], [HB[2], [8.95, 3.5]], [HB[3], [7.25, 6.42]], [HB[4], [8.2, 6.48]], [HB[5], [9.15, 6.42]]];
  WK.forEach(([f, p], i) => { const rt = route(0, p).wait(64.5);
    act(f, rt.keys, { show: W_(0, 64.5), sp: 11, ph: i * 1.9, face: (tt, q) => q.mv ? null : toP([q.x, q.z], tt < 62.0 ? TC : [XE + 1.5, TC[1]]) + .06 * Math.sin(tt * .6 + i),
      ex: tt => mixA({ lx: .012 + .008 * Math.sin(tt * 1.1 + i) }, aUp(.9 * ON(tt, 26.1 + .07 * i, 26.7 + .07 * i, 28.3 + .07 * i, 29.0)), (i % 2) ? aF(.3 * ON(tt, 3.0, 3.8, 9.0, 10.0)) : {}, (i % 3 === 0) ? aF(.3 * ON(tt, 59.0, 59.8, 64.0, 65.0)) : {}) }); });
  // ---- Moses stands at the foot of the mountain, between the mountain and the terrace; he looks at the mountain while the LORD speaks (0.3-3.0, 28.2-31.3) and at the tent while it is described
  const MOR = route(0, MP).wait(64.5);
  act(MO, MOR.keys, { show: W_(0, 64.5), sp: 8,
    face: (tt, p) => { if (p.mv) return null; if (tt < 2.9 || (tt >= 28.0 && tt < 31.5)) return toP([p.x, p.z], [7.2, -.6]); return toP([p.x, p.z], TC) + .04 * Math.sin(tt * .5); },
    ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.3 * ON(tt, 0.6, 1.0, 2.6, 3.0)), aO(.5 * ON(tt, 28.4, 28.9, 30.8, 31.3)), aF(.3 * ON(tt, 58.8, 59.4, 64.0, 65.0))) });
