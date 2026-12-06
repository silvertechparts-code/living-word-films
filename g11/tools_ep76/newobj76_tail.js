  // ---------------- the glow on the floor of the two rooms (26:33: the holy place and the holy of holies; cinematic interpretation: a soft warm light shows which is which)
  const holyG = pool(.62, 0xffc870, 0); holyG.visible = false; holyG.scale.set(1.25, 1, .75); holyG.position.set((VX + XE) / 2, SANY + .012, TC[1]); g.add(holyG);
  const hohG = pool(.42, 0xffd890, 0); hohG.visible = false; hohG.scale.set(1.05, 1, 1.1); hohG.position.set(XW + .45, SANY + .012, TC[1]); g.add(hohG);
  const exo26 = t => {
    const sid = SID, inter = INTER.includes(sid);
    hold(MO, 1, stMo, [.04, 1, 0], true);
    slab.visible = true;
    // ---- the sheets (26:1-14): they are laid on the terrace one after another (linen 3.1, goat hair 11.3, skins 15.3), taken away at the cut to the frames (17.7), and lowered over the standing frames at the setup (26.2-28.9)
    STR.forEach(o => {
      const flat = t >= o.tApp && t < 17.7, drape = t >= o.l0 && !inter;
      o.grp.visible = flat || drape; if (!o.grp.visible) return;
      if (flat) {
        const u = smooth(o.tApp, o.tApp + .55, t);
        o.grp.position.set(o.x, FY + o.fy + o.hov * (1 - u) * (1 - u), TC[1]); o.grp.scale.set(Math.max(.001, u), 1, 1); o.pivN.rotation.x = 0; o.pivS.rotation.x = 0;
        o.bands.forEach(m => { const k = smooth(m.userData.ta, m.userData.ta + .6, t); m.visible = k > .01; m.scale.set(1, 1, Math.max(.001, k)); });
        o.figs.forEach(m => { const k = smooth(m.userData.ta, m.userData.ta + .4, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
      } else {
        const u = smooth(o.l0, o.l1, t), k = smooth(o.l0 + .3, o.l1 + .15, t);
        o.grp.position.set(o.x, FY + WH + o.roofOff + .5 * (1 - u) * (1 - u), TC[1]); o.grp.scale.set(1, 1, 1); o.pivN.rotation.x = -k * Math.PI / 2; o.pivS.rotation.x = k * Math.PI / 2;
        o.bands.forEach(m => { m.visible = true; m.scale.set(1, 1, 1); }); o.figs.forEach(m => { m.visible = true; m.scale.setScalar(1); });
      } });
    // ---- the frames (26:15-25): each lies on the terrace, rises, takes its gold and its silver base
    FR.forEach(o => {
      const vis = t >= o.t0 - .4; o.root.visible = vis; if (!vis) return;
      const gs = smooth(o.t0 - .4, o.t0 - .05, t), e = smooth(o.t0, o.t0 + .8, t);
      o.root.scale.setScalar(Math.max(.001, gs)); o.tilt.rotation.x = o.lie * (1 - e);
      o.gold.scale.y = Math.max(.001, smooth(o.tg, o.tg + .45, t)); o.base.scale.y = Math.max(.001, smooth(o.ts, o.ts + .3, t));
    });
    // ---- the bars (26:26-29)
    BAR.forEach(o => { const u = smooth(o.t, o.t + .75, t); o.m.visible = t >= o.t - .01 && !(sid === 'mount');
      if (o.wall === 'W') o.m.position.set(XW - .035, o.y, TC[1] + (o.y > FY + .3 ? -1 : 1) * .9 * (1 - u)); else o.m.position.set(TC[0] + 1.3 * (1 - u), o.y, o.wall === 'N' ? ZN - .035 : ZS + .035); });
    // ---- the columns, the rail and the veil (26:31-33)
    VCOL.forEach((c, k) => { const tw = 31.55 + .12 * k, tg = 36.95 + .22 * k; c.root.visible = t >= tw; c.wood.visible = c.gold.visible = true;
      c.wood.scale.y = Math.max(.001, smooth(tw, tw + .6, t)); c.gold.scale.y = Math.max(.001, smooth(tg, tg + .5, t)); });
    { const u = smooth(32.0, 33.3, t); veilM.visible = u > .01; veilM.position.set(VX, FY + VY0, TC[1]); veilM.scale.set(1, Math.max(.001, u), 1); vRail.visible = t > 31.9; vRail.position.set(VX, FY + VY0 + .011, TC[1]); }
    VFIG.forEach((m, k) => { const q = smooth(m.userData.ta, m.userData.ta + .45, t); m.visible = q > .01 && smooth(32.0, 33.3, t) > .99; m.scale.setScalar(Math.max(.001, q)); m.position.set(VX + .006, FY + VY0 - VH * .52, m.userData.z); });
    { const k1 = ON(t, 40.9, 41.6, 42.0, 42.6), k2 = ON(t, 42.1, 42.8, 44.9, 45.6); holyG.visible = k1 > .01; holyG.material.opacity = .34 * k1; hohG.visible = k2 > .01; hohG.material.opacity = .42 * k2; }
    // ---- the ark of the covenant and its cover (26:34): it is lowered into the room behind the veil
    { const vis = t >= 45.55, u = smooth(45.6, 46.8, t), d = .5 * (1 - u) * (1 - u);
      [arkWood, arkOut, arkIn, arkMold].forEach(m => { m.visible = vis; m.scale.set(1, 1, 1); m.position.set(AK[0], SANY + d, AK[1]); });
      ringM.forEach(m => { m.visible = vis; m.scale.setScalar(1); m.position.set(AK[0] + m.userData.x, SANY + .06 + d, AK[1] + m.userData.z); });
      poleM.forEach(m => { m.visible = vis; m.position.set(AK[0], SANY + .06 + d, AK[1] + m.userData.z); });
      tabM.forEach((m, i) => { m.visible = vis; m.position.set(AK[0] + (i ? .05 : -.05), SANY + .076 + d, AK[1]); m.rotation.y = 0; });
      const uc = smooth(47.6, 48.5, t); coverM.visible = uc > .01; coverM.position.set(AK[0], SANY + AH + .55 * (1 - uc) * (1 - uc), AK[1]);
      { const k = ON(t, 48.3, 48.55, 48.7, 49.1); glintC.visible = k > .01; glintC.material.opacity = .8 * k; glintC.position.set(AK[0], SANY + AH + .04, AK[1]); }
      CHER.forEach((o, i) => { const uu = smooth(48.1 + .12 * i, 48.8 + .12 * i, t), wo = smooth(48.4 + .15 * i, 49.8 + .15 * i, t); o.grp.visible = uu > .01; o.grp.scale.setScalar(Math.max(.001, uu)); o.grp.position.set(AK[0] + o.s * .16, SANY + AH + .02, AK[1]);
        o.wings.forEach(({ w, fs, z }) => { w.rotation.x = z * .42 * wo; fs.forEach((f, j) => { f.rotation.z = -(CHF[j] * .93 * wo + .04 + .02 * j * (1 - wo)); f.rotation.x = 0; }); w.position.y = .13 + .003 * Math.sin(t * 1.7 + i); }); }); }
    // ---- the table on the north side (26:35): it is lowered, the bread is set on it
    { const u = smooth(49.3, 50.5, t), d = .5 * (1 - u) * (1 - u); tblWood.visible = tblGold.visible = t >= 49.25; tblWood.position.set(TB[0], SANY + d, TB[1]); tblGold.position.set(TB[0], SANY + d, TB[1]); }
    LOAF.forEach((m, k) => { const tt = 50.95 + .22 * k, uu = Math.min(1, Math.max(0, (t - tt) / .28)), d = m.userData; m.visible = t > tt; m.position.set(TB[0] + d.x, SANY + TBH + .02 + d.y + .14 * (1 - uu) * (1 - uu), TB[1] + d.z); });
    // ---- the lampstand on the south side (26:35): the stem, then the six branches
    { const u = smooth(52.2, 53.1, t); lsStem.visible = u > .01; lsStem.scale.set(1, Math.max(.001, u), 1); lsStem.position.set(LS[0], SANY, LS[1]);
      LBR.forEach((m, i) => { const ub = smooth(53.0 + .22 * i, 53.5 + .22 * i, t); m.visible = ub > .01; m.scale.set(Math.max(.001, ub), 1, 1); m.position.set(LS[0], SANY, LS[1]); }); }
    FLM.forEach(o => { o.m.visible = false; o.gl.visible = false; }); lampL.intensity = 0;
    // ---- the screen of the entrance and its five columns (26:36-37)
    SCOL.forEach((c, k) => { const tw = 54.4 + .12 * k, tg = 59.8 + .2 * k; c.root.visible = t >= tw; c.wood.scale.y = Math.max(.001, smooth(tw, tw + .6, t)); c.gold.scale.y = Math.max(.001, smooth(tg, tg + .5, t)); });
    { const u = smooth(55.4, 56.7, t); scrM.visible = u > .01; scrM.position.set(XE, FY + VY0 - .02, TC[1]); scrM.scale.set(1, Math.max(.001, u), 1); sRail.visible = t > 55.3; sRail.position.set(XE, FY + VY0 - .009, TC[1]); }
    preS.visible = preG.visible = preG2.visible = false; tabG.visible = false;
  };
