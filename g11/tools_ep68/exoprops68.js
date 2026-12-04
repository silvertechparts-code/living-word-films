  const exoProps = t => {
@@HEAD@@
    water.visible = false; RIP.forEach(m => { m.visible = false; });   // no water in the river bed at the mountain of God
    // the light of the LORD on Jethro while he says that the LORD is greater than all gods (18:11)
    { const k = ON(t, 19.2, 20.0, 21.6, 22.3), y0 = hC(MJ[0], MJ[1]);
      lordS.position.set(MJ[0], y0, MJ[1]); lordG.position.set(MJ[0], y0 + 1.0, MJ[1]);
      lordS.material.opacity = .34 * k * (.95 + .05 * Math.sin(t * 2.1)); lordS.visible = k > .01; lordG.material.opacity = .14 * k; lordG.visible = k > .01; }
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = [[0, 10.2, 1.6, 6.6, 1.7], [6.85, 9.4, 1.5, 8.4, 1.6], [11.3, 7.9, 1.4, 5.3, 1.8], [14.2, 6.6, 1.4, 5.6, 1.8], [17.45, 8.1, 1.2, 8.0, 1.8], [22.36, 11.4, 1.5, 8.2, 1.9], [24.6, 8.4, 1.4, 11.4, 1.9], [27.35, 4.8, 1.5, 8.2, 1.9], [31.22, 8.4, 1.6, 8.2, 2.0], [34.45, 7.6, 1.6, 8.4, 2.0], [39.0, 8.6, 1.4, 7.6, 2.0], [43.9, 7.6, 1.6, 7.6, 2.0], [52.85, 5.2, 2.2, 5.0, 2.2], [57.0, 7.6, 1.5, 7.9, 2.0]];
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
    // the staffs: Moses and Jethro carry theirs on the road; the leaders receive theirs when they are chosen (18:21)
    hold(MO, 1, stMo, [.04, 1, 0], t < 11.9 || t >= 44.0);
    hold(JETH, 1, stJe, [.04, 1, 0], t < 17.6 || t >= TD2);
    STL.forEach((m, q) => { hold(CROWD[LD[q]], 1, m, [.04, 1, 0], t >= LSTAFF[q]); });
    // the awning and the table of the meal (18:12)
    awnG.visible = t < TD2 + .02; foodG.visible = t >= TM - 1.0 && t < TD2 + .02;
    // the altar of the sacrifice (18:12): the stones, the fire, the smoke and a warm light
    { ALS.forEach((m, i) => { const k = smooth(22.0 + i * .03, 22.25 + i * .03, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
      const kf = ON(t, 22.5, 23.1, 26.6, 27.3), fl2 = .85 + .1 * Math.sin(t * 9.3) + .05 * Math.sin(t * 17.1 + 1);
      flameG.visible = flameC.visible = kf > .01; flameG.material.opacity = .6 * kf * fl2; flameC.material.opacity = .8 * kf * fl2; flameG.scale.setScalar(.8 * (.9 + .1 * Math.sin(t * 7.7)));
      smokeA.update(t, .9 * kf, [ALT[0], ALY + .35, ALT[1]]);
      homeL.position.set(ALT[0], ALY + .55, ALT[1]); homeL.intensity = 1.1 * kf * fl2; }
    // the seat of Moses (18:13)
    { const k = smooth(26.9, 27.1, t); seatM.visible = k > .01; seatM.position.set(SEAT[0], hC(SEAT[0], SEAT[1]), SEAT[1]); seatM.rotation.y = faceTo(SEAT, [SEAT[0] - 1, SEAT[1]]); seatM.scale.setScalar(Math.max(.001, k)); }
  };
  const exoDust = t => { const k = ON(t, 27.3, 28.8, 58.0, 60.0);
    dust.update(t, .7 * k, [5.4, .3, 6.6]); dustR.update(t, .6 * k, [8.0, .2, 6.5]); };
