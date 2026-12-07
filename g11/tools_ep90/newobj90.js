  // ---- Exodus 40 (40:1-38). On the first day of the first month Moses sets up the dwelling as the LORD commanded (40:1-2): the ark of the covenant with the veil before it (40:3), the table with its arrangement, the lampstand (40:4), the golden altar of incense (40:5),
  // the altar of burnt offering before the entrance and the basin with water (40:6-7), the court (40:8); the anointing of the dwelling and its furnishings (40:9-11); Aaron and his sons washed, dressed and anointed (40:12-15); Moses did all just as the LORD commanded him (40:16-33):
  // the tablets put into the ark (40:20), the veil hung (40:21), the bread set on the table (40:23), the lamps lit (40:25), the incense burned (40:27); then the cloud covered the tent of meeting and the glory of the LORD filled the dwelling (40:34), Moses could not enter (40:35);
  // whenever the cloud lifted the Israelites set out, otherwise they stayed (40:36-37); the cloud of the LORD was over the dwelling by day and fire in it by night, in the sight of all the house of Israel (40:38).
  // Cinematic interpretation (Scripture gives none of the pictures): the open-front dwelling of gold boards with its roof of dark cloth, the veil posts, the oil, the garments, the form of the cloud, of the glory and of the pillar of fire; no face is given to God; the helpers at the setting-up are unnamed.
  const D90 = __D90__;
  const qn = x => Math.max(.001, x);
  const qmk = (sd, f, cast = true) => { const b = new GB(rng(sd)); f(b); const m = new THREE.Mesh(b.build(), lam); m.castShadow = cast; m.receiveShadow = true; return m; };
  const qP = (par, sd, f, cast = true) => { const m = qmk(sd, f, cast); m.visible = false; par.add(m); return m; };
  const qG = (par, x = 0, y = 0, z = 0) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const VW = [];
  const KF = t => 0, KFL = t => 0, KD = t => 0;
  const qST = D90.ST, qDW = D90.DW, qT = D90.T;
  const qB = hC(4.0, 8.85) - .01;                                                         // the floor level of the dwelling
  const qWD = ['#8a6a3a', '#7e5e30', '#94743e'], qGD = '#e2b444', qGH = '#f0c850', qGM = '#d9a62e', qGB = '#e8bc4c', qBR = '#b8743a', qBRH = '#d98f48', qBRD = '#8a5428', qLIN = '#efe6d0', qLIND = '#d8cdb0';
  const qBL = '#3a5a9a', qPU = '#6a3a8a', qSC = '#b8362e', qVI = '#5a3a9a', qSV = '#b8bcc4';
  const qGlow = (x, y, z, s, col = '#ffe08a') => { const sp = spriteGlow(x, y, z, s, col, 0); sp.visible = false; g.add(sp); return sp; };
  const qSet = (sp, a) => { sp.visible = a > .012; sp.material.opacity = Math.max(0, a); };
  const qPop = (t, t0, d = .3) => 1 + .2 * Math.sin(Math.PI * clamp((t - t0) / d));
  const qFl = t => .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
  const qShow = (o, t, t0, t1, d = .35, s = 1) => { const u = smooth(t0, t0 + d, t) * (t < t1 ? 1 : 0); o.visible = u > .01; if (o.visible) o.scale.setScalar(qn(u * qPop(t, t0 + .08, d)) * s); return u; };
  const qGrow = (o, t, a, b) => { const u = smooth(a, b, t); o.visible = u > .01; o.scale.y = qn(u); return u; };
  const qI = nm => qST[nm];
  // ---------------- the marked place on the ground (40:2): four pegs and a pale line, where the dwelling will stand
  const qOut = qmk(9001, b => { const W = qDW.w, x0 = qDW.x - W / 2, x1 = qDW.x + W / 2, z0 = qDW.back, z1 = qDW.front;
    b.box('#e4d6ae', [qDW.x, .004, z0], [W, .006, .012], [0, 0, 0], .004); b.box('#e4d6ae', [qDW.x, .004, z1], [W, .006, .012], [0, 0, 0], .004);
    for (const x of [x0, x1]) b.box('#e4d6ae', [x, .004, (z0 + z1) / 2], [.012, .006, z1 - z0], [0, 0, 0], .004);
    for (const x of [x0, x1]) for (const z of [z0, z1]) { b.box('#8a6a3a', [x, .035, z], [.022, .07, .022], [0, 0, 0], .01); b.add(G.ico0, '#e4d6ae', [x, .074, z], [.016, .016, .016], [0, 0, 0], .01); } }, false);
  qOut.position.set(0, qB + .004, 0); qOut.visible = false; g.add(qOut);
  const qMk = qGlow(qDW.x, qB + .22, (qDW.back + qDW.front) / 2, 1.9, '#ffd890');
  // ---------------- the dwelling: floor of linen, walls of gold boards on silver bases (the back, the west and the east wall), the roof of cloths (the front is open)
  const qDWc = [qDW.x, (qDW.back + qDW.front) / 2], qLEN = qDW.front - qDW.back, qHT = qDW.h;
  const qFloor = qmk(9002, b => { b.box(qLIN, [0, .004, 0], [qDW.w, .008, qLEN], [0, 0, 0], .008); b.box('#8a4a3a', [0, .0085, 0], [.34, .003, qLEN * .96], [0, 0, 0], .004); b.box('#3a5a6a', [0, .0095, 0], [.24, .002, qLEN * .96], [0, 0, 0], .003); }, false);
  qFloor.position.set(qDWc[0], qB, qDWc[1]); qFloor.visible = false; g.add(qFloor);
  const qBoards = (sd, n, alongX) => qmk(sd, b => { const L = alongX ? qDW.w : qLEN, w = L / n; for (let i = 0; i < n; i++) { const o = -L / 2 + w * (i + .5);
      b.box(i % 2 ? qGD : qGM, alongX ? [o, qHT / 2, 0] : [0, qHT / 2, o], alongX ? [w * .94, qHT, .024] : [.024, qHT, w * .94], [0, 0, 0], .018);
      b.box(qSV, alongX ? [o, .014, 0] : [0, .014, o], alongX ? [w, .03, .034] : [.034, .03, w], [0, 0, 0], .01); }
    b.box(qGH, alongX ? [0, qHT - .006, 0] : [0, qHT - .006, 0], alongX ? [qDW.w, .012, .03] : [.03, .012, qLEN], [0, 0, 0], .01); });
  const qWallB = qG(g, qDWc[0], qB - .02, qDW.back), qWallW = qG(g, qDW.x - qDW.w / 2, qB - .02, qDWc[1]), qWallE = qG(g, qDW.x + qDW.w / 2, qB - .02, qDWc[1]);
  qWallB.add(qBoards(9003, 10, true)); qWallW.add(qBoards(9004, 15, false)); qWallE.add(qBoards(9005, 15, false));
  [qWallB, qWallW, qWallE].forEach(o => { o.visible = false; });
  const qRf = qG(g, qDW.x, qB + qHT, qDW.back); qRf.visible = false;                       // the roof spreads from the back to the front (the origin is the back edge)
  qRf.add(qmk(9006, b => { b.box('#3e322a', [0, .012, qLEN / 2 + .06], [qDW.w + .14, .014, qLEN + .12], [0, 0, 0], .012); b.box('#4a3a7a', [0, -.004, qLEN / 2 + .02], [qDW.w + .02, .012, qLEN + .03], [0, 0, 0], .01);
    b.box('#8a3a2a', [0, .022, qLEN / 2 + .06], [qDW.w + .14, .006, .24], [0, 0, 0], .01); for (const sx of [-1, 1]) b.box('#5a3e22', [sx * (qDW.w / 2 + .05), .002, qLEN / 2 + .06], [.012, .024, qLEN + .12], [0, 0, 0], .01); b.box('#5a4a38', [0, -.018, qLEN + .1], [qDW.w + .1, .02, .014], [0, 0, 0], .01); }));
  // ---------------- the four posts of the veil (40:3), the veil that is hung on them later (40:21)
  const qVZ = qI('VEIL')[1], qPX = [-.42, -.14, .14, .42];
  const qVP = qG(g, qDW.x, qB, qVZ); qVP.visible = false;
  qVP.add(qmk(9007, b => { for (const x of qPX) { b.box(qGD, [x, qHT * .46, 0], [.026, qHT * .92, .026], [0, 0, 0], .015); b.add(G.cyl6, qSV, [x, .014, 0], [.03, .028, .03], [0, 0, 0], .01); b.add(G.ico0, qGH, [x, qHT * .93, 0], [.02, .02, .02], [0, 0, 0], .01); }
    b.box(qGM, [0, qHT * .93, 0], [.9, .012, .012], [0, 0, 0], .01); }));
  const qVl = qG(g, qDW.x, qB + qHT * .93, qVZ + .02); qVl.visible = false;
  qVl.add(qmk(9008, b => { const H = qHT * .88; [qBL, qPU, qSC].forEach((c, k) => b.box(c, [-.31 + .31 * k, -H / 2, 0], [.3, H, .008], [0, 0, 0], .012));
    for (const x of [-.31, 0, .31]) { b.add(G.ico0, qGD, [x, -H * .45, .006], [.05, .035, .008], [0, 0, 0], .01); b.add(G.ico0, qGH, [x, -H * .72, .006], [.036, .026, .008], [0, 0, 0], .01); }
    b.box(qGD, [0, -H + .004, .004], [.93, .008, .01], [0, 0, 0], .01); }));
  // ---------------- the ark of the covenant (40:3, 40:20-21): a body and a lid with its two cherubim; at 26.9 the lid slides aside, the tablets go in, the lid returns
  const qAK = qI('ARK'), qAS = 1.6;
  const qArk = qG(g, qAK[0], qB + .012, qAK[1]); qArk.visible = false;
  qArk.add(qmk(9010, b => { b.box(qGD, [0, .052, 0], [.15, .09, .092], [0, 0, 0], .02); b.box(qGH, [0, .056, .0465], [.138, .05, .002], [0, 0, 0], .01);
    for (const sz of [-1, 1]) b.box(qGD, [0, .06, sz * .062], [.3, .008, .008], [0, 0, 0], .02); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cyl6, qGH, [sx * .06, .056, sz * .052], [.011, .006, .011], [Math.PI / 2, 0, 0], .01); }));
  const qLid = qG(qArk, 0, 0, 0);
  qLid.add(qmk(9011, b => { b.box(qGM, [0, .098, 0], [.162, .012, .104], [0, 0, 0], .02); b.box(qGB, [0, .105, 0], [.15, .006, .092], [0, 0, 0], .015);
    for (const sx of [-1, 1]) { b.add(G.cylT, qGB, [sx * .056, .108, 0], [.018, .046, .018], [0, 0, 0], .02); b.add(G.ico0, qGH, [sx * .056, .158, 0], [.017, .017, .017], [0, 0, 0], .01); b.box(qGD, [sx * .056, .146, -.03], [.034, .005, .03], [-.5, 0, sx * .3], .02); b.box(qGD, [sx * .056, .146, .03], [.034, .005, .03], [.5, 0, sx * -.3], .02); } }));
  const qTab = qG(qArk, 0, .34, 0); qTab.visible = false;
  qTab.add(qmk(9012, b => { for (const sx of [-1, 1]) { b.box('#d4cab6', [sx * .034, 0, 0], [.056, .074, .011], [0, 0, 0], .015); b.add(G.ico0, '#d4cab6', [sx * .034, .037, 0], [.028, .018, .0055], [0, 0, 0], .01);
      for (let i = 0; i < 4; i++) b.box('#8a8272', [sx * .034, .024 - .014 * i, .0062], [.036, .003, .001], [0, 0, 0], .002); } }));
  const qAkGl = qGlow(qAK[0], qB + .16, qAK[1] + .06, .5, '#ffe08a');
  // ---------------- the table (40:4, 40:22-23), the lampstand (40:4, 40:24-25), the altar of incense (40:5, 40:26-27)
  const qTBp = qI('TAB'), qLPp = qI('LAM'), qINp = qI('INC');
  const qTb = qG(g, qTBp[0], qB + .012, qTBp[1]); qTb.visible = false;
  qTb.add(qmk(9020, b => { b.box(qGB, [0, .125, 0], [.2, .012, .11], [0, 0, 0], .02); b.box(qGH, [0, .1325, 0], [.18, .004, .09], [0, 0, 0], .01); b.box(qGM, [0, .119, .058], [.206, .014, .006], [0, 0, 0], .02);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.box(qGD, [sx * .088, .0625, sz * .045], [.014, .125, .014], [0, 0, 0], .02);
    for (const [x, z] of [[-.06, .03], [.06, .03]]) b.add(G.cylT, qGD, [x, .14, z], [.01, .022, .01], [0, 0, 0], .01); }));
  const qBrd = [];                                                                    // the bread: two piles of six loaves
  for (const [pi, px] of [[0, -.05], [1, .05]]) for (let k = 0; k < 6; k++) qBrd.push({ m: qP(qTb, 9021 + pi * 6 + k, b => { b.add(G.cyl6, k % 2 ? '#d8b878' : '#e4c484', [px, .141 + .0072 * k, -.01], [.036, .0066, .028], [0, .3 * k, 0], .012); }), t: 31.95 + .055 * (pi * 6 + k) });
  const qLp = qG(g, qLPp[0], qB + .012, qLPp[1]); qLp.visible = false;
  qLp.add(qmk(9040, b => { b.add(G.cyl6, qGD, [0, 0, 0], [.04, .01, .04], [0, 0, 0], .01); b.add(G.cylT, qGH, [0, .01, 0], [.03, .02, .03], [0, 0, 0], .01); b.add(G.cyl6, qGD, [0, .03, 0], [.0085, .17, .0085], [0, 0, 0], .01);
    for (const [y, w] of [[.085, .07], [.1, .14], [.115, .21]]) { b.box(qGD, [0, y, 0], [w, .008, .008], [0, 0, 0], .01); for (const s of [-1, 1]) b.box(qGD, [s * w / 2, (y + .2) / 2, 0], [.007, .2 - y, .007], [0, 0, 0], .01); }
    for (const x of [-.105, -.07, -.035, 0, .035, .07, .105]) { b.add(G.cyl6, qGB, [x, .2, 0], [.011, .008, .011], [0, 0, 0], .01); b.add(G.ico0, '#f6dcdc', [x, .192, 0], [.008, .006, .008], [0, 0, 0], .02); } }));
  const qLS = 1.4, qLX = [-.105, -.07, -.035, 0, .035, .07, .105];
  const qFlm = qLX.map((x, k) => ({ m: qP(qLp, 9041 + k, b => b.add(G.ico0, '#fff0b8', [x, .212, 0], [.0052, .013, .0052], [0, 0, 0], .01), false), gl: qGlow(qLPp[0] + x * qLS, qB + .012 + .222 * qLS, qLPp[1] + .02, .075, '#ffd890'), t: 33.33 + .055 * k, x }));
  const qLmGl = qGlow(qLPp[0], qB + .012 + .17 * qLS, qLPp[1] + .03, .5, '#ffd890');
  const qIn = qG(g, qINp[0], qB + .012, qINp[1]); qIn.visible = false;
  qIn.add(qmk(9050, b => { b.box(qGD, [0, .07, 0], [.07, .14, .07], [0, 0, 0], .02); b.box(qGH, [0, .1, .0355], [.064, .028, .001], [0, 0, 0], .01); b.box(qGM, [0, .146, 0], [.086, .012, .086], [0, 0, 0], .02); b.box(qGB, [0, .154, 0], [.062, .006, .062], [0, 0, 0], .01);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cone5, qGB, [sx * .036, .152, sz * .036], [.012, .042, .012], [0, 0, 0], .02); for (const sx of [-1, 1]) b.add(G.cyl6, qGH, [sx * .037, .1, 0], [.012, .005, .012], [0, 0, Math.PI / 2], .01); }));
  const qInS = 1.6, qSmk = Array.from({ length: 7 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial({ color: '#e6ddd0', transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); m.visible = false; g.add(m); return { m, ph: k / 7, dx: .008 * Math.sin(k * 2.3) }; });
  const qInGl = qGlow(qINp[0], qB + .012 + .16 * qInS, qINp[1] + .03, .34, '#ffd890');
  // ---------------- the altar of burnt offering before the entrance (40:6) and the basin with water between the tent and the altar (40:7)
  const qALp = qI('ALT'), qBSp = qI('BAS'), qALS = 2.4, qBSS = 1.5, qALy = hC(qALp[0], qALp[1]), qBSy = hC(qBSp[0], qBSp[1]);
  const qAl = qG(g, qALp[0], qALy, qALp[1]); qAl.visible = false;
  qAl.add(qmk(9060, b => { b.box(qWD[0], [0, .045, 0], [.14, .09, .14], [0, 0, 0], .03); for (const [x, z, sx, sz] of [[0, .0725, .146, .005], [0, -.0725, .146, .005], [.0725, 0, .005, .146], [-.0725, 0, .005, .146]]) b.box(qBRH, [x, .045, z], [sx, .06, sz], [0, 0, 0], .02);
    b.box(qBR, [0, .092, 0], [.15, .01, .15], [0, 0, 0], .02); b.box('#3a2a1c', [0, .098, 0], [.12, .004, .12], [0, 0, 0], .01); for (const sx of [-1, 1]) for (const sz of [-1, 1]) b.add(G.cone5, qBRH, [sx * .072, .092, sz * .072], [.014, .04, .014], [sz * .12, 0, -sx * .12], .02); }));
  const qBs = qG(g, qBSp[0], qBSy, qBSp[1]); qBs.visible = false;
  qBs.add(qmk(9061, b => { b.add(G.cylT, qBR, [0, 0, 0], [.056, .014, .056], [0, .2, 0], .02); b.add(G.cyl6, qBRD, [0, .012, 0], [.03, .07, .03], [0, 0, 0], .015); b.add(G.cylT, qBRH, [0, .078, 0], [.1, .042, .1], [0, 0, 0], .02); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; b.box(qBR, [.094 * Math.cos(a), .105, .094 * Math.sin(a)], [.03, .014, .016], [0, -a, 0], .01); } }));
  const qWt = qP(qBs, 9062, b => b.add(G.cyl6, '#7fb4c4', [0, 0, 0], [.092, .004, .092], [0, 0, 0], .006), false);
  const qAlGl = qGlow(qALp[0], qALy + .12 * qALS, qALp[1] + .05, .6, '#ffc080'), qBsGl = qGlow(qBSp[0], qBSy + .12 * qBSS, qBSp[1] + .03, .4, '#ffc890');
  const qDwGl = qGlow(qDW.x, qB + .3, qDW.front - .05, 1.1, '#ffd890');
  // the jar with which Moses pours the water, the stream, the flask of oil and the sweep of the oil
  const qJar = qmk(9070, b => { b.add(G.cylT, qBR, [0, 0, 0], [.036, .05, .036], [0, 0, 0], .02); b.add(G.cyl6, qBRD, [0, .05, 0], [.018, .03, .018], [0, 0, 0], .01); b.add(G.cyl6, qBR, [0, .08, 0], [.026, .008, .026], [0, 0, 0], .01); }, false); qJar.visible = false; g.add(qJar);
  const qStr = qmk(9071, b => b.box('#a8d8ec', [0, .5, 0], [.007, 1, .007], [0, 0, 0], .002), false); qStr.visible = false; g.add(qStr);
  const qFk = qmk(9072, b => { b.add(G.cylT, qGM, [0, 0, 0], [.022, .04, .022], [0, 0, 0], .01); b.add(G.cyl6, qGH, [0, .04, 0], [.012, .02, .012], [0, 0, 0], .01); b.add(G.ico0, '#ffe8a0', [0, .062, 0], [.008, .008, .008], [0, 0, 0], .01); }, false); qFk.visible = false; g.add(qFk);
  const qOil = qGlow(qALp[0], qALy + .3, qALp[1], .16, '#ffe090'), qOil2 = qGlow(0, 0, 0, .2, '#ffe090');
  const qOilPath = [[17.95, qALp[0], qALy + .3, qALp[1]], [18.25, qBSp[0], qBSy + .24, qBSp[1]], [18.55, qDW.x, qB + .46, qDW.front], [18.85, qDW.x, qB + .3, qDW.back + .6]];
  // ---------------- the garments of Aaron and his sons (40:13): the blue ephod with its onyx stones, the breastpiece with twelve gems, the turban; the caps and the sashes of the sons
  const qGEM = [['#b8362e', '#d8c04a', '#3a8a4a'], ['#3aa0a8', '#2a4a9a', '#e8e4dc'], ['#d8782a', '#8a6aa0', '#7a3a9a'], ['#3a9a8a', '#2e2a34', '#a8483a']];
  const qDress = (fig, kind, k) => { const out = []; const add = (sd, f, t) => { const m = qmk(sd, f, false); const gr = new THREE.Group(); gr.add(m); gr.visible = false; fig.group.add(gr); out.push({ gr, t }); };
    if (kind === 'aaron') {
      add(9080, b => { b.box(qBL, [0, .62, .1], [.29, .36, .04], [0, 0, 0], .01); for (const sx of [-1, 1]) { b.box(qGD, [sx * .11, .84, .02], [.05, .12, .2], [0, 0, 0], .01); b.add(G.ico0, '#2e2a36', [sx * .15, .9, .02], [.034, .034, .034], [0, 0, 0], .01); b.add(G.cyl6, qGH, [sx * .15, .9, .02], [.038, .01, .038], [Math.PI / 2, 0, 0], .005); } b.box(qGH, [0, .47, .1], [.3, .03, .05], [0, 0, 0], .01); }, 19.78);
      add(9081, b => { b.box(qGM, [0, .73, .125], [.21, .18, .02], [0, 0, 0], .01); b.box(qGH, [0, .73, .137], [.2, .17, .008], [0, 0, 0], .01); qGEM.forEach((row, r) => row.forEach((col, c) => b.add(G.ico0, col, [-.058 + .058 * c, .79 - .045 * r, .148], [.017, .017, .01], [0, 0, 0], .02))); }, 19.98);
      add(9082, b => { b.add(G.cyl6, qLIN, [0, 1.1, 0], [.13, .065, .13], [0, 0, 0], .01); b.add(G.cyl6, qLIND, [0, 1.15, 0], [.105, .05, .105], [0, .5, 0], .01); b.add(G.cyl6, qBL, [0, 1.075, 0], [.133, .016, .133], [0, 0, 0], .005); b.box(qGM, [0, 1.1, .128], [.09, .04, .012], [0, 0, 0], .01); }, 20.14);
    } else {
      add(9083 + k, b => { b.add(G.cyl6, qLIN, [0, 1.11, 0], [.112, .05, .112], [0, 0, 0], .01); b.add(G.cyl6, qLIND, [0, 1.15, 0], [.09, .035, .09], [0, .5, 0], .01); }, 21.34 + .26 * k);
      add(9087 + k, b => { b.add(G.cylT, [qBL, qPU, qSC][k], [0, .5, 0], [.185, .06, .155], [0, 0, 0], .01); b.add(G.cylT, qGD, [0, .545, 0], [.186, .01, .156], [0, 0, 0], .005); }, 21.46 + .26 * k);
    }
    return out; };
  // ---------------- the cloud (40:34-38): a low cluster of puffs; it comes down on the dwelling, rests, lifts, and stands over it; the glory of the LORD: light that fills the dwelling and rises through the cloud
  const qCm = lam.clone(); qCm.emissive = new THREE.Color('#5a544c'); qCm.transparent = true;
  const qCl = new THREE.Group(); qCl.visible = false; g.add(qCl);
  { const b = new GB(rng(9100)); const r = rng(9101); for (let i = 0; i < 17; i++) { const a = i * 2.4 + r() * .6, rr = Math.sqrt((i + .5) / 17) * .74, x = Math.cos(a) * rr * .9, z = Math.sin(a) * rr * 1.1, hgt = (1 - rr / .74) * .22 + r() * .05, s = .17 + .12 * (1 - rr / .74) + .05 * r();
      b.add(G.ico1, i % 3 ? '#d8ccb8' : '#c9bda9', [x, hgt, z], [s * 1.2, s * .8, s * 1.2], [r() * 3, r() * 3, 0], .03); }
    const m = new THREE.Mesh(b.build(), qCm); m.castShadow = false; m.receiveShadow = false; qCl.add(m); }
  const qSh = shaft(1.0, .28, .46, [1, .86, .5], 1, .35); qSh.position.set(qDW.x, qB + qHT - .1, qDWc[1]); qSh.visible = false; g.add(qSh);
  const qGl = [qGlow(qDW.x, qB + .32, qDWc[1], 1.5, '#ffd890'), qGlow(qDW.x, qB + .3, qDW.front, .9, '#ffe4b0'), qGlow(qDW.x, qB + qHT + .1, qDWc[1], 1.3, '#ffdc9c'), qGlow(qDW.x, qB + .35, qDW.back + .3, .7, '#ffe8c0')];
  // ---------------- the fire in the cloud by night (40:38): a pillar of flame over the dwelling; ground glow and light
  const qFr = new THREE.Group(); qFr.visible = false; qFr.position.set(qDW.x, qB + qHT - .05, qDWc[1]); g.add(qFr);
  const qFrT = []; { const bb = new GB(rng(9110)); [[0, .3, .17, '#ff8a30'], [.05, .55, .13, '#ffa040'], [-.05, .8, .12, '#ffb050'], [.04, 1.05, .1, '#ffc060'], [-.03, 1.3, .085, '#ffd070'], [0, 1.52, .06, '#ffe090'], [0, .2, .1, '#fff0b0'], [.02, .5, .07, '#fff4c0']].forEach(([x, y, s, c], i) => bb.add(G.ico0, c, [x, y, 0], [s, s * 2.6, s], [0, 0, 0], .02));
    const m = new THREE.Mesh(bb.build(), new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false })); qFr.add(m); qFrT.push(m); }
  const qFrG = [[0, .18, .9, '#ff9a50'], [0, .6, .8, '#ffb060'], [0, 1.0, .7, '#ffc070'], [0, 1.4, .6, '#ffd890'], [0, 1.7, .5, '#fff0c0']].map(([x, y, s, c]) => qGlow(qDW.x + x, qB + qHT - .05 + y, qDWc[1], s, c));
  const qFrP = pool(1.5, '#ff9a50', 0); qFrP.position.set(qDW.x, hC(qDW.x, 10.2) + .01, 10.2); qFrP.visible = false; g.add(qFrP);
  const exo90 = t => {
    stMo.visible = false; tblG.visible = false;                                                       // (no staff for Moses, no tablets of the earlier episodes)
    const fl = qFl(t);
    // ---- the marked place, then the dwelling going up (40:2)
    { const u = smooth(1.2, 2.3, t) * (1 - smooth(5.8, 6.4, t)); qOut.visible = u > .01; qOut.scale.set(qn(u), 1, qn(u)); qOut.position.set(qDW.x * (1 - u), qB + .004, qDWc[1] * (1 - u)); qMk.visible = false; qSet(qMk, .3 * ON(t, .2, 1.0, 3.9, 4.7) * (.9 + .1 * Math.sin(t * 3))); }
    { const u = smooth(4.4, 4.95, t); qFloor.visible = u > .01; qFloor.scale.set(qn(u), 1, qn(u)); }
    qGrow(qWallB, t, 5.0, 5.8); qGrow(qWallW, t, 5.4, 6.2); qGrow(qWallE, t, 5.8, 6.6);
    { const u = smooth(6.5, 7.6, t); qRf.visible = u > .01; qRf.scale.z = qn(u); }
    qGrow(qVP, t, qT.veil - .2, qT.veil + .6); qGrow(qVl, t, 28.95, 30.0);
    // ---- the ark: it comes at the command; the lid slides aside, the tablets are put in, the lid returns (40:20)
    { const u = qShow(qArk, t, qT.ark, 999, .55, qAS); const s1 = smooth(26.9, 27.5, t), s2 = smooth(28.3, 28.7, t), a1 = smooth(26.9, 27.3, t), a2 = smooth(28.55, 28.85, t), sl = s1 - s2, lf = a1 - a2;
      qLid.position.set(.2 * sl, .05 * Math.max(a1 - a2, 0) + .02 * sl, 0);
      { const v = smooth(qT.tablets, qT.tablets + .25, t) * (t < 28.82 ? 1 : 0); qTab.visible = u > .01 && v > .01; qTab.scale.setScalar(qn(v)); qTab.position.y = lerp(.34, .075, smooth(27.55, 28.3, t)); }
      qSet(qAkGl, u > .01 ? (.22 * u + .5 * ON(t, qT.ark, qT.ark + .35, 9.4, 10.2) + .6 * ON(t, 26.9, 27.35, 28.7, 29.3) + .35 * ON(t, 42.0, 43.0, 49.0, 51.0)) * fl : 0); }
    // ---- the table and its bread, the lampstand and its seven lamps, the altar of incense (40:22-27)
    { const u = qShow(qTb, t, qT.table, 999, .5, 1.5); qBrd.forEach(o => { o.m.visible = u > .01 && t >= o.t; }); }
    { const u = qShow(qLp, t, qT.lamp, 999, .5, qLS);
      qFlm.forEach((o, k) => { const on = u > .01 && t >= o.t; o.m.visible = on; o.m.scale.set(1 + .12 * Math.sin(t * 17 + k * 2), 1 + .25 * Math.sin(t * 13 + k), 1); qSet(o.gl, on ? (.5 + .2 * Math.sin(t * 15 + k * 1.7)) * Math.min(1, smooth(o.t, o.t + .2, t)) : 0); });
      qSet(qLmGl, u > .01 ? (.12 * u + .38 * smooth(33.33, 34.0, t) + .2 * ON(t, 42.0, 43.0, 49.0, 51.0)) * fl : 0); }
    { const u = qShow(qIn, t, 34.12, 999, .5, qInS);
      qSmk.forEach((o, k) => { const q = ((t * .45 + o.ph) % 1 + 1) % 1, on = u > .01 && t > 34.5, y = qB + .012 + (.17 + .3 * q) * qInS * .9; o.m.visible = on; o.m.position.set(qINp[0] + o.dx + .04 * q * Math.sin(k * 1.9 + t), y, qINp[1] + .02 * Math.cos(k * 2.3)); o.m.scale.setScalar(.014 + .034 * q); o.m.material.opacity = on ? .5 * Math.sin(Math.PI * q) * smooth(34.5, 35.2, t) : 0; });
      qSet(qInGl, u > .01 ? (.18 * u + .35 * ON(t, 34.12, 34.5, 36.0, 37.5) + .2 * ON(t, 42.0, 43.0, 49.0, 51.0)) * fl : 0); }
    // ---- the altar of burnt offering and the basin with its water (40:6-7): water level rises while Moses pours (16.1-17.5)
    { const u = qShow(qAl, t, qT.altar, 999, .55, qALS); qSet(qAlGl, u > .01 ? (.1 * u + .45 * ON(t, qT.altar, qT.altar + .35, 14.9, 15.4) + .35 * smooth(17.9, 18.2, t) * (1 - smooth(19.0, 19.5, t)) + .12 * ON(t, 42.0, 43.0, 49.0, 51.0)) * fl : 0); }
    { const u = qShow(qBs, t, qT.basin, 999, .5, qBSS), w = smooth(16.1, 17.5, t); qWt.visible = u > .01 && w > .01; qWt.position.y = .1 + .007 * w; qWt.scale.set(1, 1, 1);
      qSet(qBsGl, u > .01 ? (.1 * u + .4 * ON(t, qT.basin, qT.basin + .3, 15.9, 16.3) + .4 * ON(t, 16.4, 16.9, 17.5, 17.9) + .3 * ON(t, 18.3, 18.6, 18.9, 19.3) + .1 * ON(t, 42.0, 43.0, 49.0, 51.0)) * fl : 0); }
    // ---- the oil (40:9-11): a gold glow runs over the altar, the basin, the dwelling and what is in it; after it the dwelling and the altar keep a soft glow
    { let ox = 0, oy = 0, oz = 0, oa = 0; if (t >= 17.9 && t < 18.95) { let k = 0; while (k < qOilPath.length - 2 && t > qOilPath[k + 1][0]) k++; const A = qOilPath[k], Bq = qOilPath[k + 1], u = clamp((t - A[0]) / (Bq[0] - A[0])); ox = lerp(A[1], Bq[1], u); oy = lerp(A[2], Bq[2], u) + .04 * Math.sin(u * Math.PI); oz = lerp(A[3], Bq[3], u); oa = .8 * ON(t, 17.9, 18.05, 18.7, 18.95); }
      qOil.position.set(ox, oy, oz); qSet(qOil, oa); qOil2.position.set(ox, oy, oz); qSet(qOil2, oa * .5);
      qSet(qDwGl, (.4 * ON(t, 18.2, 18.7, 19.4, 20.4) + .12 * smooth(19.0, 20.0, t) * (t < 26.0 ? 1 : 0) + .28 * smooth(26.0, 27.0, t) * (1 - smooth(36.5, 37.5, t)) + .3 * ON(t, 41.8, 42.8, 50.0, 52.0)) * (t >= 18.2 ? fl : 0)); }
    // ---- the garments and the anointing of the priests (40:13-15)
    qDressAll.forEach(o => { const u = smooth(o.t, o.t + .3, t); o.gr.visible = u > .01 && qPriShow(t); o.gr.scale.setScalar(qn(u * qPop(t, o.t + .05, .3))); });
    // ---- the cloud covers the tent (40:34), the glory fills the dwelling (40:34), the cloud lifts (40:36), the cloud by day (40:38)
    { const rest = qB + qHT + .05, dsc = smooth(39.1, 41.55, t), lft = smooth(50.0, 52.4, t), back = smooth(54.0, 54.9, t), fade = 1 - smooth(55.35, 56.0, t);
      const yy = lerp(qB + 3.0, rest, dsc * dsc * (3 - 2 * dsc)) + 1.1 * lft * (1 - back) + .6 * back, xx = qDW.x + .55 * lft * (1 - back) + (.04) * Math.sin(t * .4), on = t >= 39.1 && t < 56.0;
      qCl.visible = on; qCl.position.set(xx, yy, qDWc[1]); const br = 1 + .03 * Math.sin(t * .9), sc = (.8 + .35 * dsc) * br; qCl.scale.set(sc * (1 + .15 * back), sc * (1 + .7 * back), sc * (1 + .15 * back)); qCl.rotation.y = t * .05;
      qCm.opacity = on ? Math.min(1, smooth(39.1, 39.7, t)) * fade : 0;
      const gk = ON(t, 41.75, 42.4, 50.0, 52.0), gp = ON(t, 41.9, 42.6, 44.3, 45.6);
      qCm.emissive.setRGB(.22 + .14 * gk, .2 + .11 * gk, .18 + .04 * gk);
      const gl = (.16 * gk + .22 * gp) * fl;
      qSet(qGl[0], gl * .9); qSet(qGl[1], gl * .7); qSet(qGl[2], on ? gl * .8 : 0); qSet(qGl[3], gl * .7);
      qSh.visible = gk > .01; qSh.material.opacity = .5 * (.5 * gk + .5 * gp) * fl; qSh.scale.set(1, 1 + .5 * gp, 1); }
    // ---- the pillar of fire (40:38)
    { const fk = smooth(55.35, 56.0, t); qFr.visible = fk > .01; qFr.scale.set(qn(fk) * (1 + .05 * Math.sin(t * 7)), qn(fk) * (1 + .04 * Math.sin(t * 9.3) + .02 * Math.sin(t * 21)), qn(fk) * (1 + .05 * Math.cos(t * 6.4))); qFr.rotation.y = t * .6;
      qFrG.forEach((sp, k) => qSet(sp, fk * (.5 + .12 * Math.sin(t * (8 + k * 2.3) + k)) * (k === 4 ? .8 : 1))); qFrP.visible = fk > .01; qFrP.material.opacity = .5 * fk * fl; }
    // ---- the lights: the glory (gold-white, inside the dwelling) and the fire (orange)
    { const gk = ON(t, 41.75, 42.4, 50.0, 52.0), gp = ON(t, 41.9, 42.6, 44.3, 45.6), fk = smooth(55.35, 56.0, t);
      if (fk > .01) { fireL.color.setRGB(1, .55, .22); fireL.position.set(qDW.x, qB + 1.0, 9.6); fireL.intensity = 5.2 * fk * fl; }
      else { fireL.color.setRGB(1, .86, .55); fireL.position.set(qDW.x, qB + .5, qDWc[1] + .35); fireL.intensity = (.8 * gk + 1.6 * gp) * fl; } }
  };
