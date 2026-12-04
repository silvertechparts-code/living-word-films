  const cWs = new THREE.Color(0x7ab8dc), cWw = new THREE.Color(0xe6b090), cPs = new THREE.Color(0x6aa8d0), cPw = new THREE.Color(0xc89a86);
  const exoProps = t => {
@@HEAD@@
    water.visible = false; RIP.forEach(m => { m.visible = false; });   // no water in the river bed at Rephidim (17:1)
    // the light of the LORD on the rock while he speaks (17:6): "I will be standing there in front of you on the rock at Horeb"
    { const k = ON(t, 12.9, 13.9, 16.4, 17.3), RT = [ROCK[0] + .1, RY0 + 1.1, ROCK[1]];
      lordS.position.set(ROCK[0] + .1, RY0 + .1, ROCK[1]); lordG.position.set(RT[0], RT[1], RT[2]);
      const k2 = ON(t, 57.4, 58.2, 99, 100) * .55, kk = Math.max(k, k2); if (k2 > k) { lordS.position.set(ALT[0], ALY, ALT[1]); lordG.position.set(ALT[0], ALY + 1.0, ALT[1]); }
      lordS.material.opacity = .34 * kk * (.95 + .05 * Math.sin(t * 2.1)); lordS.visible = kk > .01; lordG.material.opacity = .14 * kk; lordG.visible = kk > .01; }
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = [[0, 3.6, 1.4, 6.9, 1.7], [12.3, 4.4, 1.4, 6.4, 1.7], [15.8, 5.8, 1.4, 4.6, 1.9], [26.1, 6.2, 1.4, 4.6, 1.8], [33.9, 8.9, 1.6, 7.2, 2.2], [38.0, 10.0, 1.5, 6.8, 2.0], [52.4, 8.4, 1.6, 8.0, 2.0], [55.4, 10.6, 1.5, 5.8, 2.0]];
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
    // the empty pots (17:3): six of the people hold a clay pot, and take it to the water
    POTS.forEach((m, i) => { hold(CROWD[POTID[i]], PHAND[i], m, [.1, 1, .35], t < 26.0); });
    // the weapons: the raiders carry spears, the men Joshua chooses carry staffs, Joshua a sword (17:9, 17:13)
    AM.forEach((o, j) => hold(o, 1, SPA[j], [.04, 1, .12], t >= 26.2 && t < 55.4));
    MEN.forEach((ci, k) => hold(CROWD[ci], 1, STM[k], [.04, 1, 0], t >= 29.2 && t < 55.4));
    hold(JO, 1, swordM, [.25, 1, 0], t >= 30.0);
    // Moses' staff: raised, then it strikes the rock (17:6), then it is held upright again
    { const u1 = smooth(16.6, 17.05, t), u2 = smooth(17.05, 17.38, t), u3 = smooth(18.0, 18.9, t);
      const dx = lerp(lerp(.04, .5, u1), -1.0, u2), dy = lerp(1, .12, u2), rx = lerp(dx, .04, u3), ry = lerp(dy, 1, u3);
      hold(MO, 1, stMo, [rx, ry, 0], true); }
    // the water of the rock (17:6): a spurt at the spring, a stream over the dry floor, a pool that grows
    { const T0 = 17.45, gu = smooth(T0, T0 + .35, t), gI = gu * (1 - .45 * smooth(21.0, 26.0, t)), sh = smooth(T0, T0 + 1.7, t), on = t > T0;
      wM.visible = on; poolM.visible = false;
      if (on) { const P = wGeo.attributes.position.array;
        for (let i = 0; i <= WSEG; i++) { const u = sh * i / WSEG, p = wAt(u), p2 = wAt(Math.min(1, u + .02)), p1 = wAt(Math.max(0, u - .02));
          let tx = p2[0] - p1[0], tz = p2[2] - p1[2]; const tl = Math.hypot(tx, tz) || 1; tx /= tl; tz /= tl; const w = (.034 + .07 * u + .014 * Math.sin(i * 1.3 + t * 9)) * gu;
          P[i * 6] = p[0] - tz * w; P[i * 6 + 1] = p[1] + .004; P[i * 6 + 2] = p[2] + tx * w; P[i * 6 + 3] = p[0] + tz * w; P[i * 6 + 4] = p[1] + .004; P[i * 6 + 5] = p[2] - tx * w; }
        wGeo.attributes.position.needsUpdate = true; }
      const ms = smooth(47.0, 52.0, t); wMat.color.copy(cWs).lerp(cWw, ms); poolMat.color.copy(cPs).lerp(cPw, ms);
      const pr = 1.5 * smooth(18.2, 22.8, t); poolM.visible = pr > .03; poolM.scale.set(pr * 1.1, pr, 1);
      WRP.forEach((m, i) => { const u = (t * .42 + i / 3) % 1, r = Math.max(.01, pr * (.18 + .8 * u)); m.visible = pr > .2; m.position.set(6.72, .113, 2.86); m.scale.set(r * 1.08, r, 1); m.material.opacity = .32 * (1 - u) * smooth(.2, .6, pr); });
      for (let i = 0; i < GLN; i++) { const q = GLP[i]; let k = 0, x = 0, y = -5, z = 0, sc = .00001;
        if (on && q.kind === 0) { const u = ((t * .5 + q.u0) % 1) * sh, p = wAt(u); x = p[0]; y = p[1] + .012; z = p[2]; k = gu * Math.max(0, Math.sin(t * q.f + q.ph)) * .8 + .2 * gu; sc = q.s * k; }
        else if (on && q.kind === 1 && pr > .15) { x = PC[0] + Math.cos(q.a) * q.r * pr * 1.05; z = PC[1] + Math.sin(q.a) * q.r * pr * .96; y = .125; k = Math.max(0, Math.sin(t * q.f + q.ph)) ** 2; sc = q.s * k; }
        wObj.position.set(x, y, z); wObj.rotation.set(0, q.ph, 0); wObj.scale.setScalar(Math.max(.00001, sc)); wObj.updateMatrix(); glM.setMatrixAt(i, wObj.matrix); }
      glM.instanceMatrix.needsUpdate = true; glM.visible = on;
      for (let i = 0; i < DRN; i++) { const q = DRP[i]; let x = 0, y = -5, z = 0, sc = .00001;
        if (on) { const u = (t / q.per + q.ph) % 1, tau = u * q.per; x = SPR[0] + q.vx * tau; y = SPR[1] + q.vy * tau - 1.9 * tau * tau; z = SPR[2] + q.vz * tau; if (y > hC(x, z) + .012) sc = q.s * gI * (1 - .6 * u); else y = -5; }
        wObj.position.set(x, y, z); wObj.rotation.set(0, 0, 0); wObj.scale.setScalar(Math.max(.00001, sc)); wObj.updateMatrix(); drM.setMatrixAt(i, wObj.matrix); }
      drM.instanceMatrix.needsUpdate = true; drM.visible = on;
      sprG.visible = on; sprG.material.opacity = .55 * gI * (.9 + .1 * Math.sin(t * 11)); sprG.scale.setScalar(.45 + .9 * (1 - smooth(T0, T0 + .9, t)));
      splG.visible = on && sh > .9; splG.material.opacity = .3 * gI * (.8 + .2 * Math.sin(t * 7)); }
    // the stone under Moses (17:12): set down on the hill, where he sits
    { const k = smooth(46.2, 47.0, t); seatM.visible = k > .01; seatM.position.set(MH[0], hC(MH[0], MH[1]) + .12 * (1 - k), MH[1]); seatM.rotation.y = faceTo(MH, BAT); seatM.scale.setScalar(Math.max(.001, k)); }
    // the altar (17:15): the stones come one by one, then a small fire, the pole with the banner and a soft light
    { ALS.forEach((m, i) => { const a = 55.7 + i * .22, k = smooth(a, a + .35, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); const dy = [0, 0, 0, 0, .12, .12, .22][i]; m.position.y = ALY + dy * .62 + .2 * (1 - k); });
      const kf = smooth(57.3, 57.9, t), fl2 = .85 + .1 * Math.sin(t * 9.3) + .05 * Math.sin(t * 17.1 + 1);
      flameG.visible = flameC.visible = kf > .01; flameG.material.opacity = .6 * kf * fl2; flameC.material.opacity = .8 * kf * fl2; flameG.scale.setScalar(.8 * (.9 + .1 * Math.sin(t * 7.7)));
      const kb = smooth(57.4, 58.2, t); bnPole.visible = kb > .01; bnPole.scale.set(1, Math.max(.001, kb), 1); bnM.visible = kb > .3;
      if (bnM.visible) { const A = bnGeo.attributes.position.array; for (let i = 0; i < A.length; i += 3) { const x0 = bnP0[i] + .17, y0 = bnP0[i + 1]; A[i + 2] = .05 * Math.sin(x0 * 15 - t * 5.5 + y0 * 3) * (x0 / .34); A[i + 1] = bnP0[i + 1] - .02 * Math.sin(x0 * 12 - t * 5.5) * (x0 / .34); } bnGeo.attributes.position.needsUpdate = true; } }
  };
  const exoDust = t => { const kB = ON(t, 26.2, 28.4, 52.6, 55.0), kC = ON(t, 33.4, 34.6, 51.6, 54.6);
    dust.update(t, .8 * kC, [8.1, .3, 8.2]); dustR.update(t, .9 * kB, [9.2, .2, 8.2]); };
