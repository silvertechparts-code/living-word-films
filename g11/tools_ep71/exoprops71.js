  const exoProps = t => {
@@HEAD@@
    // ---- Exodus 21: which places stand in the shot
    const LANE = ['work', 'free', 'daughter', 'denied', 'leave', 'rod', 'day', 'property', 'eye', 'out'], FRONTAL = ['work', 'free', 'daughter', 'denied', 'leave', 'rod', 'day', 'property', 'eye'];
    const inLane = LANE.includes(sid);
    HOUSES.forEach((h, k) => { h.grp.visible = inLane && !(k >= 3 && FRONTAL.includes(sid)); h.door.rotation.y = 1.45; h.mL.visible = h.mR.visible = h.mT.visible = false; });
    CMT.forEach(m => { m.visible = !inLane; });   // the tents of the camp are not in the lane of the houses
    { const mt = sid === 'hurt' || sid === 'pay', m2 = sid === 'miscarry' || sid === 'husband';
      matA.visible = mt; matB.visible = m2; matD.visible = sid === 'rod'; seatM.visible = ['hall', 'kill', 'avenge', 'scale'].includes(sid);
      seatM.position.set(SEAT[0], hC(SEAT[0], SEAT[1]), SEAT[1]); seatM.rotation.y = faceTo(SEAT, [SEAT[0] - 1, SEAT[1]]);
      coinsA.visible = sid === 'pay' && t >= 30.85; coinsB.visible = sid === 'husband' && t >= 50.95;
      if (coinsA.visible) coinsA.scale.setScalar(Math.max(.01, smooth(30.85, 31.1, t))); if (coinsB.visible) coinsB.scale.setScalar(Math.max(.01, smooth(50.95, 51.2, t))); }
    // the balance: tips under the weight of the wrong, then comes level at 'life for life' (21:23-25)
    { scaleG.visible = sid === 'scale'; const tip = .3 * (1 - smooth(54.0, 55.6, t)) * (.6 + .4 * Math.cos((t - 52.8) * 2.4)) * smooth(52.8, 53.3, t); beamG.rotation.x = tip; panL.rotation.x = -tip; panR.rotation.x = -tip; }
    bowlG.visible = ['daughter', 'denied', 'leave'].includes(sid);
    hold(MAST, 1, stRod, [.04, 1, 0], t >= 38.2 && t < 60.4 && ['day', 'property', 'eye'].includes(sid));
    stRest.visible = ['rod', 'out'].includes(sid);
    bundleS.visible = sid === 'work'; bundleD.visible = sid === 'leave';
    bandM.visible = sid === 'hurt' || sid === 'pay';
    // the warm fill on the faces: a light that stays with the action of the shot
    { const LF = @@LF@@;
      let L = LF[0]; for (const q of LF) if (t >= q[0]) L = q; laneL.position.set(L[1], L[2], L[3]); laneL.intensity = L[4]; }
  };
  const exoDust = t => { const k = ON(t, 0.3, 1.2, 60.0, 62.0); dust.update(t, .55 * k, [5.4, .3, 6.6]); dustR.update(t, .45 * k, [8.0, .2, 6.5]); };
