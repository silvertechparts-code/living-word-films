  const D88 = __D88__;
  const e8n = x => Math.max(.001, x);
  const e8mk = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; return m; };   // a free mesh (not in the scene yet)
  const e8P = (par, sd, f, cast = true) => { const m = e8mk(sd, f, cast); m.visible = false; par.add(m); return m; };                                                        // a hidden mesh in a parent
  const e8G = (par, x = 0, y = 0, z = 0) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const VW = [];                                                       // (no light over the summit)
  const KF = t => .3, KFL = t => .3, KD = t => 0;
  const e8ST = D88.ST, e8AW = D88.AW, e8AHt = D88.AHT, e8CHX = D88.CHX, e8CHZ = D88.CHZ, e8CCH = D88.CCH, e8CHH = D88.CHH, e8T = D88.T;
  const e8Y = k => hC(e8ST[k][0], e8ST[k][1]);
  const e8WOOD = ['#8a6a3a', '#7e5e30', '#94743e'], e8GD = '#e2b444', e8GH = '#f0c850', e8GM = '#d9a62e', e8GB = '#e8bc4c', e8STONE = '#8a857a', e8CLAY = '#a8683c', e8BR = '#b8743a', e8BRH = '#d98f48', e8BRL = '#f0b060', e8BRD = '#8a5428', e8SV = '#dfe3ea', e8SVD = '#b8bec8', e8LIN = '#efe6d0';
  const e8Glow = (x, y, z, s, col = '#ffe08a') => { const sp = spriteGlow(x, y, z, s, col, 0); sp.visible = false; g.add(sp); return sp; };
  const e8Set = (sp, a) => { sp.visible = a > .012; sp.material.opacity = Math.max(0, a); };
  const e8Pop = (t, t0, d = .3) => 1 + .25 * Math.sin(Math.PI * clamp((t - t0) / d));
  const e8Fl = t => .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
  // a ring of eight small bars, its axis along x (radius R, thickness th)
  const e8Ring = (b, col, R, th) => { for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; b.box(col, [0, R * Math.cos(a), R * Math.sin(a)], [th * 1.4, th, 2 * R * Math.sin(Math.PI / 8) * 1.12], [a, 0, 0], .03); } };
  // ---------------- the anvil (a stump with a flat stone) and the sheet of gold that is beaten on it: it is there from the first frame (the hook)
  const e8ANp = e8ST.ANV, e8ANY = e8Y('ANV');
  const e8Anv = e8mk(8701, b => { b.add(G.cyl6, '#6a4a2a', [0, 0, 0], [.075, .19, .075], [0, .3, 0], .03); b.box(e8STONE, [0, .205, 0], [.17, .03, .13], [0, .1, 0], .04); b.box('#756f64', [.02, .225, .01], [.05, .01, .05], [0, .5, 0], .04); });
  e8Anv.position.set(e8ANp[0], e8ANY, e8ANp[1]); g.add(e8Anv);
  const e8Sheet = e8mk(8702, b => { b.box(e8BRH, [0, 0, 0], [.13, .004, .095], [0, .1, 0], .02); b.box(e8BR, [.04, .002, .03], [.05, .003, .04], [0, .5, 0], .03); });
  e8Sheet.position.set(e8ANp[0], e8ANY + .222, e8ANp[1]); g.add(e8Sheet);
  const e8AnvGl = e8Glow(e8ANp[0], e8ANY + .24, e8ANp[1], .24, '#ffb878'), e8AnvGl2 = e8Glow(e8ANp[0], e8ANY + .24, e8ANp[1], .1, '#ffe2b8');
  // the mallet (held by the worker at the anvil; the grip is at the origin's -.12)
  const e8Mal = e8mk(8703, b => { b.box('#6a4a2a', [0, -.04, 0], [.012, .16, .012], [0, 0, 0], .01); b.box('#7a5a38', [0, .05, 0], [.05, .03, .028], [0, 0, 0], .01); }); e8Mal.visible = false; g.add(e8Mal);
  const e8Gr = (m, u) => { m.visible = u > .01; m.scale.set(1, e8n(u), 1); };
  const e8Gs = (m, u) => { m.visible = u > .01; m.scale.setScalar(e8n(u)); };
  const e8Arc = (a, b, u, h) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u) + h * Math.sin(Math.PI * clamp(u)), lerp(a[2], b[2], u)];
  // ---------------- the tent of meeting (38:8 is the women at its entrance; the tent is the larger dark one of goat-hair cloth with a rug at its door)
  const e8TNp = e8ST.TNT, e8TNY = e8Y('TNT'), e8TS = .68, e8DR = [e8TNp[0], e8TNY + .2, e8TNp[1] + .6];
  const e8Tent = e8G(g, e8TNp[0], e8TNY - .02, e8TNp[1]);
  e8Tent.add(tentMesh(rng(8801), '#6a5442', e8TS));
  e8Tent.add(e8mk(8802, b => { b.box('#8a4a3a', [0, .014, .8], [.5, .012, .34], [0, 0, 0], .004); b.box('#d8c9a0', [0, .02, .8], [.36, .005, .2], [0, 0, 0], .002); for (const sx of [-1, 1]) b.box('#5a3a20', [sx * .26, .08, .66], [.026, .16, .026], [0, 0, 0], .004); }, false));
  e8Tent.visible = true;
  const e8TnGl = e8Glow(e8DR[0], e8DR[1] - .03, e8DR[2], .5, '#ffd890');
  // ---------------- the altar of burnt offering (38:1-7): a hollow square of acacia wood, a ledge halfway up, plates of bronze, a rim, a horn at each corner
  const e8ALp = e8ST.ALT, e8ALY = e8Y('ALT'), e8W = e8AW, e8H = e8AHt;
  const e8Al = e8G(g, e8ALp[0], e8ALY, e8ALp[1]);
  const e8AWd = e8P(e8Al, 8810, b => { b.box(e8WOOD[0], [0, e8H / 2, 0], [e8W, e8H, e8W], [0, 0, 0], .03); for (const y of [.25, .5, .75]) for (const [x, z, sx, sz] of [[0, e8W / 2 + .001, e8W * .98, .002], [0, -e8W / 2 - .001, e8W * .98, .002], [e8W / 2 + .001, 0, .002, e8W * .98], [-e8W / 2 - .001, 0, .002, e8W * .98]]) b.box('#5a3e22', [x, e8H * y, z], [sx, .004, sz], [0, 0, 0], .005); });
  const e8ALg = e8P(e8Al, 8811, b => { for (const [x, z, sx, sz] of [[0, e8W / 2 + .01, e8W + .04, .016], [0, -e8W / 2 - .01, e8W + .04, .016], [e8W / 2 + .01, 0, .016, e8W + .04], [-e8W / 2 - .01, 0, .016, e8W + .04]]) b.box(e8WOOD[2], [x, e8H * .55, z], [sx, .016, sz], [0, 0, 0], .02); });
  const e8APl = [['S', 0, 1], ['E', 1, 0], ['W', -1, 0], ['N', 0, -1]].map(([nm, dx, dz], k) => ({ m: e8P(e8Al, 8812 + k, b => { const L = dx ? e8W + .012 : e8W + .012, e = .007; b.box(k % 2 ? e8BR : e8BRH, [dx * (e8W / 2 + e / 2), e8H * .5, dz * (e8W / 2 + e / 2)], [dx ? e : L, e8H * .98, dz ? e : L], [0, 0, 0], .015); b.box(e8BRD, [dx * (e8W / 2 + e), e8H * .55, dz * (e8W / 2 + e)], [dx ? .004 : L * .9, .006, dz ? .004 : L * .9], [0, 0, 0], .005); }), t: e8T.plate + .22 * k, dx, dz }));
  const e8ATp = e8P(e8Al, 8816, b => { b.box(e8BR, [0, e8H + .003, 0], [e8W + .008, .008, e8W + .008], [0, 0, 0], .015); b.box('#3a2a1c', [0, e8H + .008, 0], [e8W - .03, .004, e8W - .03], [0, 0, 0], .01); });
  const e8ARm = e8P(e8Al, 8817, b => { for (const [x, z, sx, sz] of [[0, e8W / 2, e8W + .012, .014], [0, -e8W / 2, e8W + .012, .014], [e8W / 2, 0, .014, e8W + .012], [-e8W / 2, 0, .014, e8W + .012]]) b.box(e8BRH, [x, e8H + .012, z], [sx, .014, sz], [0, 0, 0], .01); });
  const e8AHn = [[-1, 1], [1, 1], [1, -1], [-1, -1]].map(([sx, sz], k) => ({ m: e8P(e8Al, 8818 + k, b => b.add(G.cone5, e8BRH, [0, 0, 0], [.017, .052, .017], [sz * .12, 0, -sx * .12], .02)), x: sx * (e8W / 2 - .002), z: sz * (e8W / 2 - .002), t: [6.31, 6.95, 7.59, 7.91][k] }));
  const e8AlGl = e8Glow(e8ALp[0], e8ALY + e8H * .6, e8ALp[1], .5, '#ffb878');
  // ---------------- the basin and its stand (38:8): bronze, with water in it
  const e8BSp = e8ST.BAS, e8BSY = e8Y('BAS'), e8SH = .1;
  const e8Bs = e8G(g, e8BSp[0], e8BSY, e8BSp[1]);
  const e8BsSt = e8P(e8Bs, 8820, b => { b.add(G.cylT, e8BR, [0, 0, 0], [.056, .014, .056], [0, .2, 0], .02); b.add(G.cyl6, e8BRD, [0, .012, 0], [.03, e8SH - .02, .03], [0, 0, 0], .015); b.add(G.cyl6, e8BRH, [0, e8SH - .014, 0], [.05, .014, .05], [0, .3, 0], .01); });
  const e8BsBw = e8P(e8Bs, 8821, b => { b.add(G.cylT, e8BRH, [0, 0, 0], [.1, .042, .1], [0, 0, 0], .02); b.add(G.cyl6, e8BR, [0, .038, 0], [.108, .008, .108], [0, 0, 0], .01); });
  const e8BsWt = e8P(e8Bs, 8822, b => b.add(G.cyl6, '#7fb4c4', [0, .037, 0], [.09, .004, .09], [0, 0, 0], .01), false);
  const e8BsGl = e8Glow(e8BSp[0], e8BSY + e8SH + .05, e8BSp[1], .42, '#ffc080'), e8BsGl2 = e8Glow(e8BSp[0], e8BSY + e8SH + .045, e8BSp[1], .18, '#cfe8f0');
  // the four hand mirrors of the women who served at the entrance of the tent: held up (12.68), then they go into the basin (13.0-14.2)
  const e8WX = [2.08, 2.3, 2.52, 2.74], e8WZ = [9.93, 9.99, 9.93, 9.99];
  const e8Mir = [0, 1, 2, 3].map(k => e8mk(8830 + k, b => { b.box(e8BRD, [0, -.025, 0], [.008, .07, .006], [0, 0, 0], .005); b.add(G.cyl6, e8BR, [0, .045, 0], [.042, .005, .042], [Math.PI / 2, 0, 0], .01); b.add(G.cyl6, '#ffe6c0', [0, .045, .0035], [.035, .003, .035], [Math.PI / 2, 0, 0], .005); }, false));
  e8Mir.forEach(m => { m.visible = false; g.add(m); });
  const e8MiGl = [0, 1, 2, 3].map(k => e8Glow(e8WX[k], e8Y('TNT') + .3, e8WZ[k], .12, '#fff0d0'));
  const e8MT = [13.0, 13.15, 13.3, 13.45], e8MS = k => [e8WX[k], hC(e8WX[k], e8WZ[k]) + .26, e8WZ[k] + .08], e8MD = [e8BSp[0], e8BSY + e8SH + .06, e8BSp[1]];
  // ---------------- the court (38:9-20): columns with bronze bases, silver hooks and fillets, hangings of fine linen between them (an L: the south side and the east side, seen from inside the camp)
  const e8CTp = e8ST.CRT, e8CP = [];
  for (let i = 0; i < 9; i++) e8CP.push([e8CTp[0] - .84 + .21 * i, e8CTp[1]]); for (let j = 1; j <= 3; j++) e8CP.push([e8CTp[0] + .84, e8CTp[1] - .21 * j]);
  const e8Ct = e8G(g, 0, 0, 0);
  const e8CS = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8840 + i, b => b.add(G.cyl6, '#c4ad80', [0, .028, 0], [.0135, .25, .0135], [0, .3 * i, 0], .02)); m.position.set(x, hC(x, z), z); return m; });
  const e8CB = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8860 + i, b => { b.add(G.cylT, e8BR, [0, 0, 0], [.028, .03, .028], [0, .2, 0], .015); b.add(G.cyl6, e8BRH, [0, .026, 0], [.019, .006, .019], [0, 0, 0], .01); }); m.position.set(x, hC(x, z), z); return m; });
  const e8CF = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8880 + i, b => { b.add(G.cyl6, e8SV, [0, .245, 0], [.0195, .008, .0195], [0, 0, 0], .01); b.add(G.cyl6, e8SVD, [0, .27, 0], [.017, .01, .017], [0, 0, 0], .01); }); m.position.set(x, hC(x, z), z); return m; });
  const e8CHk = e8CP.map(([x, z], i) => { const m = e8P(e8Ct, 8900 + i, b => { b.box(e8SV, [0, .292, 0], [.006, .024, .006], [0, 0, 0], .008); b.box(e8SV, [.007, .303, 0], [.016, .005, .006], [0, 0, 0], .008); }); m.position.set(x, hC(x, z), z); return m; });
  const e8CLn = e8CP.slice(0, -1).map(([x, z], i) => { const [x2, z2] = e8CP[i + 1], mx = (x + x2) / 2, mz = (z + z2) / 2, L = Math.hypot(x2 - x, z2 - z) - .03, ry = Math.atan2(-(z2 - z), x2 - x), h = .21;
    const m = e8P(e8Ct, 8920 + i, b => { for (let k = 0; k < 4; k++) b.box(['#efe6d0', '#e4d8bc', '#f4ecd8', '#e8dcc4'][(k + i) % 4], [(k - 1.5) * L / 4, -h / 2, 0], [L / 4 * 1.02, h, .006], [0, 0, 0], .008); b.box('#d8c9a0', [0, -h + .004, 0], [L, .008, .008], [0, 0, 0], .004); });
    m.position.set(mx, hC(mx, mz) + .258, mz); m.rotation.y = ry; return m; });
  const e8CGl = e8CP.map(([x, z]) => e8Glow(x, hC(x, z) + .02, z, .1, '#ffc080'));
  // ---------------- the accounts table (38:21): a scroll that rolls open, a line of writing after the other; later the bowl of the census (38:25-26)
  const e8ACp = e8ST.ACC, e8ACY = e8Y('ACC'), e8TH = .15, e8TLx = .27, e8TLz = .15;
  const e8Ac = e8G(g, e8ACp[0], e8ACY, e8ACp[1]);
  const e8AcT = e8P(e8Ac, 8960, b => { b.box(e8WOOD[1], [0, e8TH - .007, 0], [e8TLx, .014, e8TLz], [0, 0, 0], .03); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * (e8TLx / 2 - .012), (e8TH - .014) / 2, sz * (e8TLz / 2 - .012)], [.016, e8TH - .014, .016], [0, 0, 0], .03); b.box('#6a4a2a', [0, .03, 0], [e8TLx - .03, .012, .012], [0, 0, 0], .03); }); e8AcT.visible = false;
  const e8ScG = e8G(e8Ac, 0, e8TH + .002, 0);
  const e8ScSh = e8P(e8ScG, 8961, b => b.box('#ead9ae', [0, .002, 0], [.19, .003, .11], [0, .06, 0], .01), false);
  const e8ScRl = [-1, 1].map((sx, k) => e8P(e8ScG, 8962 + k, b => b.add(G.cyl6, '#d8c690', [0, .006, -.06], [.008, .12, .008], [Math.PI / 2, 0, 0], .006), false));
  const e8Ink = Array.from({ length: 8 }, (_, k) => ({ m: e8P(e8ScG, 8970 + k, b => b.box('#3a2a18', [-.01 + .01 * Math.sin(k * 2), .0045, 0], [.06 + .09 * (k % 3 === 1 ? .6 : 1) * (.5 + .5 * Math.abs(Math.sin(k * 1.7))), .0015, .0045], [0, .06, 0], .004), false), z: -.04 + .0115 * k, t: [26.3, 26.7, 27.1, 29.5, 30.0, 30.5, 31.0, 31.5][k] }));
  e8Ink.forEach(o => { o.m.position.z = o.z; });
  const e8Sty = e8mk(8980, b => { b.box('#6a4a2a', [0, -.02, 0], [.006, .07, .006], [0, 0, 0], .004); b.box('#2a1c10', [0, .018, 0], [.004, .012, .004], [0, 0, 0], .002); }, false); e8Sty.visible = false; g.add(e8Sty);
  const e8CBw = e8P(e8Ac, 8981, b => { b.add(G.cylT, '#7a5a38', [.075, e8TH, 0], [.03, .032, .03], [0, 0, 0], .015); b.add(G.cyl6, '#4a3418', [.075, e8TH + .028, 0], [.025, .004, .025], [0, 0, 0], .005); });
  const e8CCn = Array.from({ length: 9 }, (_, k) => e8P(e8Ac, 8990 + k, b => b.add(G.cyl6, e8SV, [0, 0, 0], [.012, .004, .012], [k * .7, 0, k * .5], .004), false));
  e8CCn.forEach((m, k) => m.position.set(.075 + Math.cos(k * 2.4) * .012, e8TH + .03 + .0035 * Math.floor(k / 3), Math.sin(k * 2.4) * .012));
  const e8MC = Array.from({ length: 8 }, (_, k) => { const m = e8mk(9000 + k, b => { b.add(G.cyl6, e8SV, [0, 0, 0], [.014, .0045, .014], [Math.PI / 2, 0, 0], .004); b.add(G.cyl6, e8SVD, [0, 0, .003], [.008, .002, .008], [Math.PI / 2, 0, 0], .002); }, false); m.visible = false; g.add(m); return m; });
  const e8BwGl = e8Glow(e8ACp[0] + .075, e8ACY + e8TH + .05, e8ACp[1], .24, '#e8f0ff');
  // ---------------- Oholiab's bench (38:23): a plate of bronze that is engraved, a frame in which the stitches of blue, purple and scarlet go in
  const e8OHp = e8ST.OHB, e8OHY = e8Y('OHB'), e8OH = .12;
  const e8Bn = e8G(g, e8OHp[0], e8OHY, e8OHp[1]);
  const e8BnT = e8P(e8Bn, 9010, b => { b.box(e8WOOD[1], [0, e8OH - .008, 0], [.34, .016, .15], [0, 0, 0], .03); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box('#6a4a2a', [sx * .15, (e8OH - .016) / 2, sz * .055], [.02, e8OH - .016, .02], [0, 0, 0], .03); b.box('#6a4a2a', [0, .028, 0], [.3, .012, .012], [0, 0, 0], .03); b.box('#b8bcc4', [.0, e8OH + .004, .062], [.05, .004, .01], [0, -.2, 0], .01); });
  const e8PtX = -.08, e8FrX = .09;
  const e8Pt = e8P(e8Bn, 9011, b => { b.box(e8BRH, [e8PtX, e8OH + .004, 0], [.14, .008, .095], [0, .08, 0], .012); b.box(e8BR, [e8PtX, e8OH + .0085, 0], [.128, .002, .083], [0, .08, 0], .008); });
  const e8Eng = Array.from({ length: 12 }, (_, k) => { const ang = k * Math.PI / 6, ring = k < 8; const px = e8PtX + (ring ? .042 * Math.cos(ang * 1.5) : (k - 10) * .034), pz = ring ? .026 * Math.sin(ang * 1.5) : -.0 + (k - 10) * .0;
    return { m: e8P(e8Bn, 9020 + k, b => b.box('#4a2a12', [px, e8OH + .0105, pz], [ring ? .026 : .05, .0016, .004], [0, ang * .9, 0], .003), false), t: 40.75 + .11 * k, x: px, z: pz }; });
  const e8EnGl = e8Glow(e8OHp[0] + e8PtX, e8OHY + e8OH + .02, e8OHp[1], .17, '#ffc890');
  const e8Fr = e8P(e8Bn, 9040, b => { b.box(e8WOOD[0], [e8FrX, e8OH + .06, 0], [.13, .008, .008], [0, 0, 0], .01); b.box(e8WOOD[0], [e8FrX, e8OH + .005, 0], [.13, .008, .008], [0, 0, 0], .01); b.box(e8WOOD[2], [e8FrX - .062, e8OH + .033, 0], [.008, .062, .008], [0, 0, 0], .01); b.box(e8WOOD[2], [e8FrX + .062, e8OH + .033, 0], [.008, .062, .008], [0, 0, 0], .01); b.box(e8LIN, [e8FrX, e8OH + .033, -.001], [.116, .052, .003], [0, 0, 0], .006);
    for (const sx of [-1, 1]) b.box('#5a3a20', [e8FrX + sx * .066, e8OH + .02, .02], [.01, .04, .01], [0, 0, -sx * .3], .01); });
  const e8StCols = ['#3a5a9a', '#6a3a8a', '#b8362e', '#3a5a9a', '#6a3a8a', '#b8362e'];
  const e8St = Array.from({ length: 16 }, (_, k) => { const a = k * .85, r = .006 + .005 * (k % 4), px = e8FrX + .026 * Math.cos(a) * (k < 8 ? 1 : .55) + (k < 8 ? 0 : .002), py = e8OH + .033 + .02 * Math.sin(a) * (k < 8 ? 1 : .6);
    return { m: e8P(e8Bn, 9050 + k, b => b.box(e8StCols[k % 6], [px, py, .002], [.014 + .004 * (k % 3), .004, .003], [0, 0, a], .003), false), t: 42.3 + .09 * k, px, py }; });
  const e8StGl = e8Glow(e8OHp[0] + e8FrX, e8OHY + e8OH + .05, e8OHp[1], .17, '#e8c8ff');
  // ---------------- the heap of gold (35:22; 38:24): rings, coins and small ornaments that the givers lay on a cloth, one after another; later the heap of bronze (38:29)
  const e8HGp = e8ST.HG, e8HGY = e8Y('HG');
  const e8Cloth = e8P(g, 9070, b => { b.box('#e8dcc0', [0, .006, 0], [.36, .012, .28], [0, .3, 0], .003); b.box('#a8564a', [0, .0125, 0], [.36, .003, .04], [0, .3, 0], .001); b.box('#4a7a8a', [0, .0126, .07], [.36, .003, .028], [0, .3, 0], .001); }, false);
  e8Cloth.position.set(e8HGp[0], e8HGY - .004, e8HGp[1]);
  const e8GP = [[-.34, -.22], [.38, -.2], [-.4, .12], [.4, .12], [-.1, -.4], [.14, -.4]];    // the places of the givers around the cloth (x, z offsets)
  const e8HeapPos = k => { const r = .095 * Math.sqrt(((k * 0.618) % 1)), a = k * 2.399; return [e8HGp[0] + r * Math.cos(a), e8HGY + .02 + (1 - r / .095) * .05 + .012 * (k % 3), e8HGp[1] + r * Math.sin(a) * .8]; };
  const e8GR = Array.from({ length: 22 }, (_, k) => { const own = k % 6, m = e8P(g, 9080 + k, b => { if (k % 4 === 3) b.add(G.cyl6, k % 8 === 3 ? e8GM : e8GH, [0, 0, 0], [.018, .006, .018], [0, 0, 0], .006); else e8Ring(b, k % 2 ? e8GD : e8GH, .02 - .002 * (k % 3), .0065); }); return { m, own, t: 44.4 + .085 * k, ph: k * 1.7 }; });
  const e8GGl = e8Glow(e8HGp[0], e8HGY + .09, e8HGp[1], .45, '#ffe08a');
  const e8BI = Array.from({ length: 16 }, (_, k) => { const m = e8P(g, 9110 + k, b => { const ty = k % 4; if (ty === 0) { b.add(G.cylT, e8BRH, [0, 0, 0], [.022, .016, .022], [0, 0, 0], .008); b.add(G.cyl6, e8BRD, [0, .014, 0], [.018, .003, .018], [0, 0, 0], .003); } else if (ty === 1) e8Ring(b, e8BRH, .02, .007); else if (ty === 2) { b.add(G.cyl6, e8BR, [0, 0, 0], [.03, .005, .03], [0, 0, 0], .008); b.add(G.cyl6, e8BRL, [0, .005, 0], [.024, .002, .024], [0, 0, 0], .004); } else { b.add(G.cylT, e8BR, [0, 0, 0], [.012, .036, .012], [0, 0, 0], .008); b.box(e8BRH, [0, .036, 0], [.026, .005, .008], [0, 0, 0], .004); } }); return { m, t: 53.45 + .1 * k, own: k % 6, ph: k * 1.3 }; });
  const e8BGl = e8Glow(e8HGp[0], e8HGY + .09, e8HGp[1], .42, '#ffa860');
  // ---------------- the bronze goes into the altar (38:30) and the pegs (38:31): the pegs drop into the ground at the foot of the hangings (57.24-)
  const e8PgP = Array.from({ length: 6 }, (_, k) => [e8CTp[0] - .72 + .29 * k, e8CTp[1] + .11 + .02 * (k % 2)]);
  const e8Pg = e8PgP.map(([x, z], k) => { const m = e8P(g, 9130 + k, b => { b.add(G.cone5, e8BR, [0, .08, 0], [.012, .08, .012], [Math.PI, 0, 0], .008); b.box(e8BRH, [0, .088, 0], [.032, .012, .012], [0, 0, 0], .006); }); m.position.set(x, hC(x, z), z); return m; });
  const e8PgGl = e8PgP.map(([x, z]) => e8Glow(x, hC(x, z) + .06, z, .14, '#ffb870'));
  // ---------------- the finale (60-62.9): the finished work in a pool of light (cinematic interpretation: a light, no figure, no face)
  const e8Pool = new THREE.Mesh(new THREE.CircleGeometry(.9, 40), new THREE.MeshBasicMaterial({ color: 0xffe2a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); e8Pool.rotation.x = -Math.PI / 2; e8Pool.position.set(3.7, hC(3.7, 9.2) + .015, 9.2); e8Pool.renderOrder = 6; e8Pool.visible = false; g.add(e8Pool);
  const e8PoolGl = e8Glow(e8ALp[0], e8ALY + .3, e8ALp[1], 1.2, '#ffe2a0');
  // ---------------- the strike of the mallet: one blow every .55 s
  const e8Hit = t => (t / .55) % 1;
  const e8Strike = t => { const p = e8Hit(t); return smooth(0, .6, p) * (1 - smooth(.62, .7, p)); };       // 0 low, 1 raised
  const e8Flash = t => { const p = e8Hit(t); return ON(p, .66, .7, .74, .9); };
  const e8HAMMER = [[0, 1.4], [3.95, 8.9], [57.2, 60.0]];                                                    // at the anvil while the altar is plated; at the pegs
  const e8Hamm = t => e8HAMMER.some(([a, b]) => t >= a && t < b);
  const e8MenT = k => 47.35 + .78 * k;                                                                     // the time at which man k puts his silver in the bowl
  const e8CourtOn = t => (t >= 18.2 && t < 38.0) || t >= 57.0;
  // ---------------- the stage hook of the world (a pure function of t)
  const exo88 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets)
    const fl = e8Fl(t);
    // ---- the anvil: the sheet of bronze that is beaten (the hook) and the blows that go on while the altar is plated
    { const hm = e8Hamm(t) && t < 9, fa = hm ? e8Flash(t) : 0; e8Set(e8AnvGl, .8 * fa); e8Set(e8AnvGl2, .9 * fa); const gw = .08 * smooth(0, 1.4, t); e8Sheet.scale.set(1 + .004 * Math.sin(t * 3) + gw, 1, 1 + gw); }
    // ---- the altar of burnt offering: the wooden body (1.62), the ledge (3.1), the plates of bronze (4.49), the rim (5.3), the horns (6.31-7.91)
    { const wd = smooth(e8T.wall, e8T.wall + 1.1, t); e8AWd.visible = wd > .01; e8AWd.scale.set(1, e8n(wd), 1); e8AWd.position.y = -.015 * (1 - wd);
      const lg = smooth(e8T.ledge, e8T.ledge + .5, t); e8ALg.visible = lg > .01; e8ALg.scale.set(e8n(lg), 1, e8n(lg));
      e8APl.forEach(o => { const u = smooth(o.t, o.t + .5, t); o.m.visible = u > .01; o.m.scale.set(1, e8n(u), 1); });
      { const u = smooth(5.1, 5.5, t); e8ATp.visible = u > .01; e8ATp.scale.set(e8n(u), e8n(u), e8n(u)); }
      { const u = smooth(e8T.rim, e8T.rim + .4, t); e8ARm.visible = u > .01; e8ARm.scale.set(e8n(u), e8n(u), e8n(u)); }
      let hg = 0; e8AHn.forEach(o => { const u = smooth(o.t, o.t + .35, t); o.m.visible = u > .01; o.m.position.set(o.x, e8H + .014, o.z); o.m.scale.setScalar(e8n(u * e8Pop(t, o.t + .12, .3))); hg += .55 * ON(t, o.t, o.t + .12, o.t + .4, o.t + .9); });
      e8Set(e8AlGl, Math.min(1, .55 * ON(t, e8T.plate, e8T.plate + .35, 5.4, 6.1) + hg + .4 * ON(t, e8T.hornall, e8T.hornall + .25, 8.6, 9.6) + (t > 55 ? .6 * ON(t, 55.8, 56.3, 56.8, 57.6) : 0))); }
    // ---- the basin (10.19) and its stand (11.07), the four mirrors that go into it (13.0-14.2)
    { const bw = smooth(9.66, 9.95, t), st = smooth(e8T.stand, e8T.stand + .55, t); e8Bs.visible = t >= 9.5;
      e8BsBw.visible = bw > .01; e8BsBw.scale.setScalar(e8n(bw * e8Pop(t, 10.1, .35))); e8BsBw.position.y = e8SH * st;
      e8BsWt.visible = bw > .5; e8BsWt.position.y = e8SH * st; e8BsWt.scale.set(e8n(bw) * (1 + .012 * Math.sin(t * 3.1)), 1, e8n(bw) * (1 + .012 * Math.cos(t * 2.7)));
      e8BsSt.visible = st > .01; e8BsSt.scale.set(1, e8n(st), 1);
      let bf = 0; e8Mir.forEach((m, k) => { const tk = e8MT[k], u = clamp((t - tk) / .8); m.visible = t >= 8.9 && t < tk; if (t >= tk && t < tk + .8) { const e = u * u * (3 - 2 * u), p = e8Arc(e8MS(k), e8MD, e, .2); m.position.set(p[0], p[1], p[2]); m.rotation.set(0, 0, 2.4 * e); m.scale.setScalar(e8n(1 - .6 * smooth(.55, 1, u))); m.visible = true; }
        bf += ON(t, tk + .7, tk + .82, tk + .92, tk + 1.45); e8Set(e8MiGl[k], .85 * ON(t, 12.62 + .1 * k, 12.74 + .1 * k, 12.9 + .1 * k, 13.12 + .1 * k)); });
      e8Set(e8BsGl, Math.min(1, .5 * bf + .38 * ON(t, 14.3, 14.9, 16.1, 17.2) + .3 * ON(t, e8T.stand, e8T.stand + .5, 11.8, 12.6))); e8Set(e8BsGl2, .35 * bw * ON(t, 13.6, 14.0, 17, 18)); }
    // ---- the tent of meeting: the glow at its door while it is named
    e8Set(e8TnGl, .5 * ON(t, 16.3, 17.0, 19.6, 20.6) * fl);
    // ---- the court: the columns rise (18.77), the hangings drop (20.34), the bronze bases pop on (22.45), the silver fillets and hooks go on (23.8-24.2); the south side and the east side
    { const on = e8CourtOn(t); e8Ct.visible = on;
      e8CS.forEach((m, i) => { const u = smooth(e8T.col + .08 * i, e8T.col + .08 * i + .5, t); m.visible = on && u > .01; m.scale.set(1, e8n(u), 1); });
      e8CLn.forEach((m, i) => { const u = smooth(e8T.hang + .08 * i, e8T.hang + .08 * i + .55, t); m.visible = on && u > .01; m.scale.set(1, e8n(u), 1); });
      e8CB.forEach((m, i) => { const u = smooth(e8T.base + .1 * i, e8T.base + .1 * i + .28, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, e8T.base + .1 * i + .1, .3))); });
      e8CF.forEach((m, i) => { const u = smooth(e8T.band + .06 * i, e8T.band + .06 * i + .25, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, e8T.band + .06 * i + .08, .3))); });
      e8CHk.forEach((m, i) => { const u = smooth(e8T.hook + .05 * i, e8T.hook + .05 * i + .25, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, e8T.hook + .05 * i + .08, .3))); });
      e8CGl.forEach((sp, i) => { const bs = ON(t, e8T.base + .5 + .1 * i, e8T.base + .6 + .1 * i, e8T.base + .75 + .1 * i, e8T.base + 1.1 + .1 * i), sv = ON(t, e8T.hook + .1 + .05 * i, e8T.hook + .2 + .05 * i, e8T.hook + .4 + .05 * i, e8T.hook + .8 + .05 * i), pg = ON(t, e8T.bases + .1 * i, e8T.bases + .1 + .1 * i, e8T.bases + .3 + .1 * i, e8T.bases + .9 + .1 * i);
        const x = e8CP[i][0], z = e8CP[i][1], y0 = hC(x, z); sp.position.set(x, y0 + (sv > bs && sv > pg ? .29 : .025), z); sp.material.color.set(sv > bs && sv > pg ? '#e8f0ff' : '#ffb878'); e8Set(sp, on ? .75 * Math.max(bs, sv, pg) : 0); }); }
    // ---- the accounts table: the scroll rolls open (25.7), the lines of the accounts are written (26.3-31.5); the bowl of the census (46.9-)
    { const on = t >= 25.4 && t < 53.2; e8Ac.visible = on; e8AcT.visible = on;
      const sc = t < 46.6; e8ScG.visible = on && sc; const un = smooth(25.7, 26.6, t); e8ScSh.visible = un > .01; e8ScSh.scale.set(e8n(un), 1, 1); e8ScRl.forEach((m, k) => { m.position.x = (k ? 1 : -1) * (.095 * un + .006); });
      e8Ink.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.m.visible = u > .01; o.m.scale.set(e8n(u), 1, 1); });
      const cs = t >= 46.8; e8CBw.visible = on && cs; let cf = 0;
      e8CCn.forEach((m, k) => { if (k >= 8) { m.visible = false; return; } const tk = e8MenT(k) + .32, u = smooth(tk, tk + .12, t); m.visible = on && u > .01; m.scale.setScalar(e8n(u * e8Pop(t, tk, .25))); cf += ON(t, tk, tk + .08, tk + .25, tk + .6); });
      e8Set(e8BwGl, on && cs ? Math.min(1, .16 * smooth(47, 50, t) + .5 * cf) : 0); }
    // ---- Oholiab's bench: the plate is engraved line by line (40.75-42.1), then the stitches go into the frame (42.3-43.7)
    { const on = t >= 37.8 && t < 44.4; e8Bn.visible = on; let la = null;
      e8Eng.forEach(o => { o.m.visible = on && t >= o.t; if (t >= o.t) la = o; });
      e8Set(e8EnGl, on && la && t < 42.4 ? .8 * ON(t, la.t - .02, la.t + .04, la.t + .08, la.t + .3) : 0); if (la) e8EnGl.position.set(e8OHp[0] + la.x, e8OHY + e8OH + .02, e8OHp[1] + la.z);
      let ls = null; e8St.forEach(o => { o.m.visible = on && t >= o.t; if (t >= o.t) ls = o; });
      e8Set(e8StGl, on && ls && t < 44 ? .75 * ON(t, ls.t - .02, ls.t + .04, ls.t + .08, ls.t + .3) : 0); if (ls) e8StGl.position.set(e8OHp[0] + ls.px, e8OHY + ls.py, e8OHp[1] + .03); }
    // ---- the heap of gold (44.1-46.9): the givers lay rings and coins on the cloth, one after another
    { const on = t >= 43.8 && t < 47.0; e8Cloth.visible = on;
      e8GR.forEach((o, k) => { const u = clamp((t - o.t) / .55), e = u * u * (3 - 2 * u), s0 = [e8HGp[0] + e8GP[o.own][0], e8HGY + .2, e8HGp[1] + e8GP[o.own][1]], d = e8HeapPos(k), p = e8Arc(s0, d, e, .12); o.m.visible = on && t >= o.t; o.m.position.set(p[0], p[1], p[2]); o.m.rotation.set(o.ph * (1 - e) + k * .9 * e, o.ph * .7, (1 - e) * 5 + o.ph * .3); o.m.scale.setScalar(e8n(.9 + .1 * e8Pop(t, o.t + .5, .3))); });
      e8Set(e8GGl, on ? .5 * smooth(44.2, 46.2, t) * (.92 + .08 * Math.sin(t * 6)) : 0); }
    // ---- the heap of bronze (53.45-55.4), then it goes into the altar (55.45-57.0): every piece flies to the top of the altar and is gone in a flash
    { const on = t >= 53.2 && t < 57.2; e8Cloth.visible = e8Cloth.visible || (t >= 53.2 && t < 55.6); let ar = 0;
      e8BI.forEach((o, k) => { const u = clamp((t - o.t) / .55), e = u * u * (3 - 2 * u), s0 = [e8HGp[0] + e8GP[o.own][0], e8HGY + .2, e8HGp[1] + e8GP[o.own][1]], d = e8HeapPos(k), tf = 55.45 + .09 * k, v = clamp((t - tf) / .7), ev = v * v * (3 - 2 * v), dst = [e8ALp[0] + .05 * Math.cos(k * 2.1), e8ALY + e8H + .03, e8ALp[1] + .05 * Math.sin(k * 2.1)];
        const p = t < tf ? e8Arc(s0, d, e, .12) : e8Arc(d, dst, ev, .34); o.m.visible = on && t >= o.t && v < 1; o.m.position.set(p[0], p[1], p[2]); o.m.rotation.set(o.ph, o.ph * .7 + 6 * v, o.ph * .3); o.m.scale.setScalar(e8n((t < tf ? .9 + .1 * e8Pop(t, o.t + .5, .3) : 1) * (1 - .8 * smooth(.7, 1, v)))); if (t >= tf + .66) ar += ON(t, tf + .66, tf + .72, tf + .8, tf + 1.15); });
      e8Set(e8BGl, on ? Math.min(1, .45 * smooth(53.6, 55.2, t) * (1 - smooth(56.3, 57.0, t))) : 0); e8Set(e8PoolGl, 0);
      if (ar > 0) e8Set(e8AlGl, Math.min(1, .35 + .12 * ar + (e8AlGl.visible ? e8AlGl.material.opacity : 0))); }
    // ---- the pegs drop at the foot of the hangings (57.24-): each lands with a flash
    e8Pg.forEach((m, k) => { const tk = e8T.peg + .13 * k, u = clamp((t - tk) / .22), y0 = hC(e8PgP[k][0], e8PgP[k][1]); m.visible = t >= tk; m.position.y = y0 + .5 * (1 - u) * (1 - u); m.scale.setScalar(e8n(1 + .18 * ON(t, tk + .22, tk + .25, tk + .3, tk + .4)));
      e8Set(e8PgGl[k], .8 * ON(t, tk + .2, tk + .26, tk + .34, tk + .8)); });
    // ---- the finale (60-62.9): the finished work in a pool of light (cinematic interpretation: a light, no figure, no face)
    { const a = smooth(e8T.light, e8T.light + 1.2, t); e8Pool.visible = a > .01; e8Pool.material.opacity = .4 * a * (.94 + .06 * Math.sin(t * 2.2)); e8Pool.scale.setScalar(1 + .06 * a); if (t >= e8T.light) e8Set(e8PoolGl, .5 * a); }
  };
