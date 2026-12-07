  // ================================ Exodus 31 (31:1-18): Bezalel and Oholiab, the sabbath, the two tablets
  // Scripture: the LORD told Moses: I have singled out Bezalel son of Uri, son of Hur, of the tribe of Judah (31:1-2); I have filled him with a divine spirit of skill, understanding and knowledge in every kind of craft: to design in gold, silver and bronze, to cut and set stones, to carve wood (31:3-5);
  // I have appointed with him Oholiab son of Ahisamach, of the tribe of Dan, and I have given skill to all the skilled workers (31:6): they shall make the tent of meeting, the ark of the covenant, the table, the lampstand, the altars, the garments for the priests and the rest (31:7-11).
  // Then he spoke of the sabbath: keep it, for it is a sign between me and you throughout your generations (31:12-17); for in six days the LORD made heaven and earth, and on the seventh day he rested (31:17).
  // When he finished speaking with Moses on Mount Sinai, he gave him the two tablets of the covenant, tablets of stone, written with the finger of God (31:18).
  // Cinematic interpretation (Scripture names the craftsmen and the crafts, not the pictures): the workshop table and the pieces of work on it, the light that gathers on the chosen craftsman, the way the other craftsmen are lit one after another, the lamps of the camp, the six sparks and the seventh,
  // the stone tablets and the light that writes on them (no letters are shown, no hand and no body of God is shown). The tent, the court and the altar of Exodus 26-27, the garments of Exodus 28, the altar of incense of Exodus 30 and the workshop of Exodus 28 are the finished pieces of the previous episodes.
  // ---------------- the workshop of the craftsmen: the table of Exodus 28 with the pieces of work laid out along its north edge, from west to east: the gem bench, the gold, the silver, the bronze, the board that will be carved
  const WKX = WKP[0], WKZ = WKP[1], ZT = WKZ - .1, ZB = WKZ - .42;             // the middle of the table, the line of the work along its north edge, the line where the craftsmen stand north of it
  const GEMX = WKX - .68, GLDX = WKX - .33, SLVX = WKX + .02, BRZX = WKX + .37, BRDX = WKX + .66;
  const wkOn = t => (t >= 2.3 && t < 29.4) || (t >= 37.7 && t < 40.3) || t >= 58.7;   // the shots that are in the workshop
  const gdSheet = mkM(10100, b => { for (let k = 0; k < 3; k++) b.box(k % 2 ? '#f0c850' : '#e4b63e', [0, .004 + .0075 * k, 0], [.15 - .012 * k, .007, .1 - .008 * k], [0, .12 * k, 0], .012); b.box('#f8dc70', [0, .0265, 0], [.1, .004, .07], [0, .1, 0], .008);
    b.box('#d8a830', [.1, .006, .02], [.07, .012, .026], [0, .4, 0], .01); b.box('#f4d060', [.1, .0125, .02], [.058, .003, .02], [0, .4, 0], .008); }, true);
  gdSheet.position.set(GLDX, TY8, ZT);
  const slIng = mkM(10101, b => { [[-.045, 0, -.01], [.045, 0, .005], [0, .014, 0]].forEach(([x, y, z], i) => { b.box(i % 2 ? '#c2c8d2' : '#d8dce4', [x, .007 + y, z], [.075, .014, .036], [0, i * .18, 0], .01); b.box('#eef2f8', [x, .0145 + y, z], [.06, .003, .026], [0, i * .18, 0], .008); }); }, true);
  slIng.position.set(SLVX, TY8, ZT);
  const brzSet = mkM(10102, b => { b.add(G.cyl6, '#9a5c2e', [0, 0, 0], [.04, .01, .04], [0, 0, 0], .008); b.add(G.cyl6, '#b8763a', [0, .01, 0], [.056, .016, .056], [0, 0, 0], .008); b.add(G.cyl6, '#c4823e', [0, .026, 0], [.066, .012, .066], [0, 0, 0], .008); b.add(G.cyl6, '#e0a058', [0, .038, 0], [.058, .003, .058], [0, 0, 0], .006);
    b.box('#b8763a', [.11, .008, .03], [.07, .016, .035], [0, .3, 0], .01); b.box('#d8924a', [.11, .0165, .03], [.056, .003, .026], [0, .3, 0], .008); }, true);
  brzSet.position.set(BRZX, TY8, ZT);
  // the gem bench: a setting of gold with an empty socket, a rough stone, and the cut stone that takes its place
  const gmSet = mkM(10103, b => { b.add(G.cyl6, '#e8bc44', [0, 0, 0], [.032, .006, .032], [0, 0, 0], .006); b.add(G.cyl6, '#f4d060', [0, .006, 0], [.024, .006, .024], [0, 0, 0], .006);
    for (let k = 0; k < 6; k++) { const a = k * 1.047; b.box('#f4d060', [Math.cos(a) * .022, .016, Math.sin(a) * .022], [.006, .014, .006], [0, a, 0], .004); } b.add(G.cyl6, '#2a1e14', [0, .0125, 0], [.017, .001, .017], [0, 0, 0], .004); }, true);
  gmSet.position.set(GEMX + .09, TY8, ZT);
  const gmRough = mkM(10104, b => { b.add(G.ico0, '#6e6a70', [0, .015, 0], [.03, .024, .028], [.4, .7, .2], .008); b.add(G.ico0, '#85808a', [.014, .022, .004], [.015, .012, .013], [.2, .1, .5], .006); }, true);
  gmRough.position.set(GEMX - .06, TY8, ZT + .02);
  const gmCut = mkM(10105, b => { b.add(G.ico0, '#2a62d0', [0, .016, 0], [.028, .028, .028], [0, .6, 0], .004); b.add(G.ico0, '#6a9af4', [0, .031, 0], [.015, .013, .015], [0, .3, 0], .003); }, false);
  const gmGl = spriteGlow(GEMX, TY8 + .05, ZT, .22, '#bcd4ff', 0); gmGl.visible = false; g.add(gmGl);
  const gmGl2 = spriteGlow(GEMX, TY8 + .05, ZT, .1, '#ffffff', 0); gmGl2.visible = false; g.add(gmGl2);
  // the board of acacia wood, and the carving that grows along it
  const cvBoard = mkM(10106, b => { b.box('#a8703c', [.15, .01, 0], [.32, .02, .2], [0, 0, 0], .012); b.box('#966034', [.15, .0205, 0], [.3, .002, .18], [0, 0, 0], .01);
    for (const s of [-1, 1]) b.box('#7a4c28', [.15, .022, s * .095], [.32, .006, .012], [0, 0, 0], .006); b.box('#7a4c28', [-.005, .022, 0], [.012, .006, .2], [0, 0, 0], .006); b.box('#7a4c28', [.305, .022, 0], [.012, .006, .2], [0, 0, 0], .006); }, true);
  cvBoard.position.set(BRDX - .15, TY8, ZT + .02);
  const cvCuts = mkM(10107, b => { for (let k = 0; k < 6; k++) b.box('#4a2c14', [.035 + .048 * k, .0235, 0], [.012, .003, .12 - .018 * Math.abs(k - 2.5)], [0, 0, 0], .002);
    for (const s of [-1, 1]) b.box('#4a2c14', [.155, .0235, s * .06], [.26, .003, .008], [0, 0, 0], .002); for (let k = 0; k < 5; k++) b.box('#5a3418', [.06 + .048 * k, .0238, 0], [.02, .003, .02], [0, .785, 0], .002); }, false);
  cvCuts.position.set(BRDX - .15, TY8, ZT + .02);
  // the tools: a hammer, a chisel and a mallet (the three lie on the table when they are not in a hand), a file, an awl, a saw
  const mkHam = (b, flat) => { const R = flat ? ([x, y, z]) => [y, x, z] : (p => p);   // (not used: the flat tools are built apart)
    b.box('#7a5a38', [0, -.05, 0], [.012, .14, .012], [0, 0, 0], .004); b.box('#8e8e94', [0, .03, 0], [.044, .022, .022], [0, 0, 0], .004); b.box('#a8a8ae', [.024, .03, 0], [.008, .026, .026], [0, 0, 0], .003); };
  const hamH = mkM(10110, b => mkHam(b), true);
  const chiH = mkM(10111, b => { b.box('#7a5a38', [0, -.075, 0], [.012, .09, .012], [0, 0, 0], .004); b.box('#c8c8cc', [0, 0, 0], [.009, .06, .004], [0, 0, 0], .003); b.box('#e4e4e8', [0, .032, 0], [.009, .006, .004], [0, 0, 0], .002); }, true);
  const malH = mkM(10112, b => { b.box('#7a5a38', [0, -.045, 0], [.012, .15, .012], [0, 0, 0], .004); b.box('#8a5a30', [0, .04, 0], [.05, .032, .032], [0, 0, 0], .005); }, true);
  const restHam = mkM(10113, b => { b.box('#7a5a38', [0, .006, 0], [.14, .012, .012], [0, 0, 0], .004); b.box('#8e8e94', [.075, .011, 0], [.022, .022, .044], [0, 0, 0], .004); }, true);
  const restChi = mkM(10114, b => { b.box('#7a5a38', [-.03, .005, 0], [.09, .01, .012], [0, 0, 0], .004); b.box('#c8c8cc', [.038, .004, 0], [.06, .008, .009], [0, 0, 0], .003); }, true);
  const restMal = mkM(10115, b => { b.box('#7a5a38', [0, .006, 0], [.15, .012, .012], [0, 0, 0], .004); b.box('#8a5a30', [.08, .016, 0], [.032, .03, .05], [0, 0, 0], .005); }, true);
  restHam.position.set(GLDX + .14, TY8, ZT + .09); restHam.rotation.y = .3; restChi.position.set(BRDX + .02, TY8, ZT + .15); restChi.rotation.y = -.1; restMal.position.set(BRDX - .17, TY8, ZT + .16); restMal.rotation.y = .15;
  const toolsM = mkM(10116, b => { b.box('#9a9a98', [0, .004, 0], [.11, .006, .012], [0, 0, 0], .003); b.box('#6a4a2a', [-.07, .005, 0], [.04, .01, .014], [0, 0, 0], .003);                // a file
    b.box('#9a9a98', [.04, .004, .05], [.08, .004, .004], [0, .4, 0], .003); b.box('#7a5a38', [-.01, .006, .06], [.03, .01, .012], [0, .4, 0], .003);                                                                  // an awl
    b.box('#b8b8bc', [-.02, .004, -.06], [.12, .01, .03], [0, -.2, 0], .003); for (let k = 0; k < 8; k++) b.box('#b8b8bc', [-.075 + .02 * k, .01, -.062 + .004 * k], [.006, .008, .006], [0, -.2, 0], .002); b.box('#7a5a38', [.065, .008, -.07], [.04, .014, .018], [0, -.2, 0], .003); }, true);   // a saw
  toolsM.position.set(WKX + .17, TY8, WKZ + .12);
  const wkSh = [[gdSheet, 0], [slIng, 0], [brzSet, 0], [gmSet, 0], [cvBoard, 0], [restHam, 0], [restChi, 0], [restMal, 0], [toolsM, 0]];
  // the glints of the metals, the stones and the cutting
  const metGl = [[GLDX, '#ffe27a'], [SLVX, '#e8f0ff'], [BRZX, '#ffb070']].map(([x, col]) => { const s = spriteGlow(x, TY8 + .045, ZT, .3, col, 0); s.visible = false; g.add(s); const s2 = spriteGlow(x, TY8 + .05, ZT, .13, '#ffffff', 0); s2.visible = false; g.add(s2); return [s, s2]; });
  // a little lamp on the table for the evening of the sabbath and for the night
  const wkLampM = mkM(10117, b => { b.add(G.cylT, '#b8763a', [0, 0, 0], [.03, .022, .03], [0, 0, 0], .006); b.add(G.cyl6, '#a8683c', [0, .022, 0], [.022, .008, .022], [0, 0, 0], .005); b.box('#a8683c', [.03, .02, 0], [.022, .008, .01], [0, 0, 0], .004); }, true);
  const LMP = [WKX - .12, WKZ + .17];
  wkLampM.position.set(LMP[0], TY8, LMP[1]);
  const wkLampGl = spriteGlow(LMP[0] + .03, TY8 + .04, LMP[1], .26, '#ffb060', 0); wkLampGl.visible = false; g.add(wkLampGl);
  const wkLampG2 = spriteGlow(LMP[0] + .03, TY8 + .04, LMP[1], .09, '#fff0c0', 0); wkLampG2.visible = false; g.add(wkLampG2);
  const wkLamp = new THREE.PointLight(0xffb060, 0, 2.4, 1.5); g.add(wkLamp); wkLamp.position.set(LMP[0] + .03, TY8 + .3, LMP[1] - .05);
  // ---------------- the light that gathers on Bezalel (31:3): a column of gold light, motes that fall into it
  const BZP = [WKX - .05, ZB];
  const bzBeam = [0, 1, 2, 3, 4, 5, 6, 7, 8].map(k => { const s = spriteGlow(BZP[0], .3 + .2 * k, BZP[1], .3 + .035 * k, '#ffe2a8', 0); s.visible = false; g.add(s); return s; });
  const bzPool = spriteGlow(BZP[0], WKY + .03, BZP[1], .55, '#ffd890', 0); bzPool.visible = false; g.add(bzPool);
  const bzMotes = mkSmoke8(16, '#ffe29a');
  const bzL = new THREE.PointLight(0xffd890, 0, 2.2, 1.4); g.add(bzL); bzL.position.set(BZP[0], WKY + .7, BZP[1] + .25);
  // ---------------- the sparks of the days (31:17): six, and then the seventh that stands quiet over the tent
  const SPK81 = [0, 1, 2, 3, 4, 5, 6].map(k => { const z = k < 6 ? TC[1] + (k - 2.5) * .3 : TC[1], y = k < 6 ? FY + 1.28 + .06 * Math.cos((k - 2.5) * .55) : FY + 1.62;
    const s = spriteGlow(TC[0] + .1, y, z, .16, '#ffd880', 0); s.visible = false; g.add(s); const h = spriteGlow(TC[0] + .1, y, z, .5, '#ffc860', 0); h.visible = false; g.add(h);
    return { s, h, k, y, z, t0: k < 6 ? 45.45 + .46 * k : 48.7 }; });
  const spkL = new THREE.PointLight(0xffd890, 0, 4.5, 1.3); g.add(spkL); spkL.position.set(TC[0] + .4, FY + 1.3, TC[1]);
  // ---------------- the inside of the tent (31:7): the glow on the table of the bread and on the lampstand (the ark's glow is arkGl8)
  const tbGl81 = spriteGlow(TB[0], SANY + .14, TB[1], .6, '#ffe2a8', 0); tbGl81.visible = false; g.add(tbGl81);
  const lsGl81 = spriteGlow(LS[0], SANY + .3, LS[1], .7, '#ffe2a8', 0); lsGl81.visible = false; g.add(lsGl81);
  // ---------------- the two tablets of the covenant (31:18): stone, with a rounded top, in Moses' hands; the writing is light (a row for each line, lit one after another); a beam of light from above
  const tabGrp = new THREE.Group(); g.add(tabGrp); tabGrp.visible = false;
  const tabSl = mkG(10120, b => { for (const sx of [-1, 1]) { b.box('#9a9286', [sx * .082, -.01, 0], [.14, .21, .02], [0, 0, 0], .008); b.add(G.ico0, '#a39b8e', [sx * .082, .095, 0], [.07, .045, .0108], [0, 0, 0], .006); b.box('#b8b0a2', [sx * .082, -.01, .0105], [.12, .19, .002], [0, 0, 0], .004); b.add(G.ico0, '#b8b0a2', [sx * .082, .095, .0105], [.058, .036, .0016], [0, 0, 0], .003); } }, true);
  tabGrp.add(tabSl);
  const tabRows = []; for (let r = 0; r < 7; r++) for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({ color: 0xffd36a, toneMapped: false })); m.visible = false; m.userData = { r, sx }; tabGrp.add(m); tabRows.push(m); }
  const tabGl = spriteGlow(0, 0, 0, .6, '#ffe2a8', 0); tabGl.visible = false; g.add(tabGl);
  const tabBeam = [0, 1, 2, 3, 4, 5, 6].map(k => { const s = spriteGlow(0, 0, 0, .22 + .03 * k, '#fff0c8', 0); s.visible = false; g.add(s); return s; });
  const tabL = new THREE.PointLight(0xffe2a8, 0, 2.4, 1.4); g.add(tabL);
  // ---------------- the stage hook of the world (a pure function of t)
  const exo31 = t => {
    const sid = SID, inter = INTER.includes(sid);
    exo28(0);                                       // the tent, the court, the altar and the lamp stand finished; the workshop is hidden; the screen of the entrance is closed
    if (t >= 54.3) stMo.visible = false;               // (after exo28(0), which holds the staff again: the staff is put down: both hands hold the tablets)
    const wk = wkOn(t), ev = smooth(58.7, 60.0, t);
    if (!inter) lampL.intensity = lampL.intensity / .45 * (.45 + .5 * ev);
    gateLt.intensity = (.3 + 1.1 * ev) * (.94 + .06 * Math.sin(t * 12.1));
    if (inter) { lampL.intensity *= .5; gateLt.intensity *= .45; }
    FLM.forEach(o => { if (o.gl.userData.s0 === undefined) o.gl.userData.s0 = o.gl.scale.x; o.gl.scale.setScalar(o.gl.userData.s0 * (inter ? .3 : 1)); });
    // ---- the workshop with the work on its table
    [wkMat, wkTable, wkBack, wkLoom, wkWeave].forEach(m => { m.visible = wk; }); wkWeave.scale.set(1, 1, 1);
    wkSh.forEach(([m]) => { m.visible = wk; });
    restHam.visible = wk && !(t >= 15.4 && t < 18.4); restChi.visible = wk && !(t >= 19.9 && t < 21.9); restMal.visible = wk && !(t >= 19.9 && t < 21.9);
    { const uC = smooth(18.54, 18.9, t), uS = smooth(18.96, 19.3, t);                       // the stone is cut (18.54) and set (18.96); it glints on "stones" (19.21-19.82)
      gmRough.visible = wk && t < 18.95; gmRough.scale.setScalar(nsm(1 - uC)); gmCut.visible = wk && uC > .01 && t >= 18.4; gmCut.scale.setScalar(nsm(uC));
      const cx = GEMX - .06 + .15 * uS, cz = ZT + .02 - .02 * uS; gmCut.position.set(cx, TY8 + .012 * uS + .035 * Math.sin(Math.PI * uS), cz);
      const gl = ON(t, 19.2, 19.45, 19.85, 20.3), cutF = ON(t, 18.5, 18.6, 18.8, 18.95) * (.5 + .5 * Math.sin(t * 40));
      gmGl.visible = wk && (gl > .01); gmGl.material.opacity = .7 * gl * (.85 + .15 * Math.sin(t * 9)); gmGl.position.set(GEMX + .09, TY8 + .045, ZT); gmGl2.visible = wk && (gl > .01 || cutF > .02); gmGl2.material.opacity = Math.min(1, .8 * gl + .9 * cutF); gmGl2.position.set(gl > .01 ? GEMX + .09 : GEMX - .06, TY8 + .045, ZT + .02); }
    { const u = smooth(20.0, 21.5, t); cvCuts.visible = wk && u > .01; cvCuts.scale.set(nsm(u), 1, 1); }
    [16.48, 17.23, 17.81].forEach((tg, k) => { const a = ON(t, tg - .08, tg + .18, tg + .55, tg + .95), v = wk && a > .01; metGl[k][0].visible = metGl[k][1].visible = v; metGl[k][0].material.opacity = .8 * a; metGl[k][1].material.opacity = .95 * a * (.8 + .2 * Math.sin(t * 21 + k)); });
    { const a = ON(t, 38.3, 39.0, 60.0, 60.1) + ON(t, 58.7, 59.3, 70, 71), k = Math.max(0, Math.min(1, a)), fl = .88 + .07 * Math.sin(t * 11.3) + .05 * Math.sin(t * 19.7);
      wkLampGl.visible = wkLampG2.visible = wk && k > .01; wkLampGl.material.opacity = .85 * k * fl; wkLampG2.material.opacity = .9 * k * fl; wkLamp.intensity = (sid === 'night' ? 1.0 : .8) * k * fl; wkLampM.visible = wk; }
    // ---- the light on Bezalel (31:3): gathers at "filled" (8.49), falls into him with the motes, stays while the narration names the gifts, and is gone by the end of the shot
    { const a = ON(t, 8.35, 9.0, 11.0, 11.3), k = a > .01 ? 1 : 0, fl = .94 + .06 * Math.sin(t * 5.3);
      bzBeam.forEach((s, q) => { s.visible = k > 0; s.material.opacity = .26 * a * fl; s.position.set(BZP[0], .25 + .2 * q, BZP[1]); }); bzPool.visible = k > 0; bzPool.material.opacity = .6 * a * fl; bzPool.position.y = WKY + .03;
      bzL.intensity = 1.5 * a; bzMotes.update(t, a * .9, BZP[0], 1.8, BZP[1], -1.6, .035, 2); }
    // ---- the tent (31:7): the glory glows over it as the narration says "tent" (30.17)
    { const gk = ON(t, 30.1, 30.5, 31.0, 31.4);
      gloA.visible = gk > .02; gloA.material.opacity = .5 * gk * (.94 + .06 * Math.sin(t * 2.3)); gloB.visible = gloA.visible; gloB.material.opacity = .45 * gk * (.92 + .08 * Math.sin(t * 3.1 + 1)); gloC.visible = gloA.visible; gloC.material.opacity = .7 * gk * (.9 + .1 * Math.sin(t * 5.3));
      gloL.intensity = 1.9 * gk; gloM.update(t, gk > .02 ? .9 * gk : 0, [TC[0] + .3, FY + .1, TC[1]]); }
    // ---- the inside: the ark (31.57), the table (32.43), the lampstand (33.16), then the altars (34.02) and the garments (35.07)
    { const ua = ON(t, 31.5, 31.8, 32.1, 32.4); arkGl8.visible = ua > .01; arkGl8.material.opacity = .75 * ua * (.9 + .1 * Math.sin(t * 5));
      const ub = ON(t, 32.4, 32.7, 33.0, 33.3); tbGl81.visible = ub > .01; tbGl81.material.opacity = .7 * ub * (.9 + .1 * Math.sin(t * 5 + 1));
      const uc = ON(t, 33.1, 33.4, 33.9, 34.2); lsGl81.visible = uc > .01; lsGl81.material.opacity = .7 * uc * (.9 + .1 * Math.sin(t * 5 + 2));
      const ud = ON(t, 33.98, 34.25, 34.7, 35.2); altGl.visible = altGl2.visible = ud > .01; altGl.material.opacity = .85 * ud * (.92 + .08 * Math.sin(t * 7)); altGl2.material.opacity = .9 * ud * (.9 + .1 * Math.sin(t * 9 + 1)); altL.intensity = 1.4 * ud; }
    // ---- the days: six sparks (45.45 ... 47.75) and the seventh (48.7), steady; after it the others settle
    { const calm = smooth(48.7, 49.6, t); let sum = 0;
      SPK81.forEach(o => { const u = smooth(o.t0, o.t0 + .55, t), on = u > .01 && t < 58.7; o.s.visible = o.h.visible = on; if (!on) return; const k7 = o.k === 6, fl = k7 ? 1 : (1 - calm) * (.82 + .1 * Math.sin(t * 7 + o.k * 1.3) + .08 * Math.sin(t * 13 + o.k)) + calm * .9;
        const pop = 1 + .8 * Math.exp(-(t - o.t0) * 3.2) * (t > o.t0 ? 1 : 0), sz = (k7 ? .42 : .28) * nsm(u) * pop; o.s.scale.set(sz, sz, 1); o.s.material.opacity = Math.min(1, u * fl * (k7 ? 1.1 : 1)); o.h.scale.set(sz * 2.8, sz * 2.8, 1); o.h.material.opacity = .45 * u * fl; o.h.position.y = o.y + (k7 ? .0 : .03 * Math.sin(t * 1.7 + o.k)); o.s.position.y = o.h.position.y; sum += u * (k7 ? 1.4 : 1); });
      spkL.intensity = .26 * sum * (sid === 'six' || sid === 'seventh' ? 1 : 0); }
    // ---- the night (58.7-): a thin column of smoke rises from the tent
    nightSmoke.update(t, sid === 'night' ? .9 * smooth(58.9, 60.4, t) : 0, TC[0] + .1, FY + WH + .22, TC[1], 1.7, .07, .5);
  };
