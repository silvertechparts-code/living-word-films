  // ---- the quail: each bird has a start over the sea (north), a landing place in the camp (ground or a tent peak), and a time of arrival
  const QPOT = [];
  { const rr = rng(6950), taken = [];
    for (let i = 0; i < QN; i++) {
      let L;
      if (i < 10) { const [tx, tz] = CTE[i]; L = [tx + (rr() - .5) * .06, hC(tx, tz) - .02 + .715 * 1, tz + (rr() - .5) * .06]; }
      else { for (let tr = 0; tr < 400; tr++) { const x = CAMP[0] + (rr() * 2 - 1) * 4.7, z = CAMP[1] + (rr() * 2 - 1) * 2.8; if (basinD(x, z) < 1.2 || z > 11.2 || z < 6.0 || CTE.some(([tx, tz]) => Math.hypot(x - tx, z - tz) < .8) || taken.some(([ux, uz]) => Math.hypot(x - ux, z - uz) < .22)) continue; taken.push([x, z]); L = [x, hC(x, z) + .03, z]; break; } }
      if (!L) L = [CAMP[0] + 1.2, hC(CAMP[0] + 1.2, CAMP[1]) + .03, CAMP[1]];
      const S = [CAMP[0] + (rr() - .5) * 9, 4.2 + rr() * 2.2, -5.5 - rr() * 4.5], t0 = 19.6 + rr() * 1.6, D = 2.0 + rr() * .8;
      QL.push({ S, L, t0, D, ph: rr() * 6.28, ry: rr() * 6.28, sc: 1.2 + .2 * rr(), tent: i < 10 });
    } }
  const quailAt = (q, t) => { const u = clamp((t - q.t0) / q.D), e = Math.pow(u, .8);
    return [lerp(q.S[0], q.L[0], e) + .25 * Math.sin(u * 9 + q.ph) * (1 - u), lerp(q.S[1], q.L[1], Math.pow(u, 1.6)) + .35 * Math.sin(Math.PI * u) * (1 - u * .5), lerp(q.S[2], q.L[2], e)]; };
  const POTS = [potM]; for (let i = 1; i < 6; i++) { const m = potM.clone(); m.visible = false; g.add(m); POTS.push(m); }
  const PHAND = [1, 1, 0, 1, 0, 1];                                                       // which hand holds the pot
  const exoProps = t => {
@@HEAD@@
    // the light of the LORD on Moses while the promise is given (16:4, 16:10)
    { const k = ON(t, 12.9, 13.9, 19.0, 20.0);
      lordS.position.set(MOSP[0], hC(MOSP[0], MOSP[1]) - .02, MOSP[1]); lordG.position.set(MOSP[0], hC(MOSP[0], MOSP[1]) + 1.1, MOSP[1]);
      lordS.material.opacity = .34 * k * (.95 + .05 * Math.sin(t * 2.1)); lordS.visible = k > .01; lordG.material.opacity = .14 * k; lordG.visible = k > .01; }
    // the warm fill on the faces: strongest in the morning, lower at dusk
    { laneL.position.set(CAMP[0] - .3, 1.4, CAMP[1] - .9); laneL.intensity = 1.8 * (1 - .5 * ON(t, 19.8, 20.8, 23.8, 24.4)); }
@@SEAUPD@@
    // the empty pots (16:3): six of the people hold a clay pot while they grumble and while the LORD speaks
    POTS.forEach((m, i) => { hold(CROWD[POTID[i]], PHAND[i], m, [.1, 1, .35], t < 20.0); });
    // the quail: they arrive from the sea in the evening (16:13), settle on the camp and on the tents, and are gone at the cut to the morning
    QUAIL.forEach((b, i) => { const q = QL[i], on = t >= q.t0 && t < 24.3; b.group.visible = on; if (!on) return;
      const p = quailAt(q, t), u = (t - q.t0) / q.D;
      if (u < 1) { const p2 = quailAt(q, t + .05); b.group.position.set(p[0], p[1], p[2]); b.group.rotation.set(0, Math.atan2(-(p2[2] - p[2]), p2[0] - p[0]), -.18 * Math.sin(t * 2 + q.ph)); b.group.scale.setScalar(q.sc);
        b.wings.forEach((w, k) => { w.rotation.x = (k ? 1 : -1) * (.9 * Math.sin(t * 19 + q.ph) * (1 - .8 * smooth(.88, 1, u))); }); }
      else { const hp = Math.sin(t * 5.1 + q.ph * 3) > .96 ? .02 : 0, wx = q.tent ? 0 : .07 * Math.sin(t * .6 + q.ph), wz = q.tent ? 0 : .05 * Math.cos(t * .5 + q.ph); b.group.position.set(q.L[0] + wx, q.L[1] + hp, q.L[2] + wz); b.group.rotation.set(0, q.ry + .3 * Math.sin(t * .4 + q.ph), 0); b.group.scale.setScalar(q.sc);
        b.wings.forEach((w, k) => { w.rotation.x = (k ? 1 : -1) * .12; }); } });
    // the dew (16:13): it lies on the ground in the morning, glitters, and lifts as the sun rises
    { const kD = ON(t, 24.3, 24.9, 27.6, 28.8);
      for (let i = 0; i < DEWN; i++) { const d = DEWP[i]; if (!d || kD < .003) { bkObj.scale.setScalar(.00001); bkObj.position.set(0, -5, 0); } else { const tw = .3 + .7 * Math.abs(Math.sin(t * (2.2 + d.f) + d.ph)); bkObj.position.set(d.x, d.y, d.z); bkObj.scale.setScalar(d.s * tw * kD); }
        bkObj.rotation.set(0, d.ph, 0); bkObj.updateMatrix(); dewM.setMatrixAt(i, bkObj.matrix); }
      dewM.instanceMatrix.needsUpdate = true; dewM.visible = kD > .003; }
    // the flakes (16:14, 16:21): they lie on the ground like frost until the one who gathers them comes; a few catch the light
    { for (let i = 0; i < FLN; i++) { const f = FLS[i]; if (!f) { bkObj.scale.setScalar(.00001); bkObj.position.set(0, -5, 0); bkObj.rotation.set(0, 0, 0); }
        else { const k = smooth(f.ts, f.ts + .5, t) * (1 - smooth(f.tv, f.tv + .5, t)); bkObj.position.set(f.x, f.y, f.z); bkObj.rotation.set(0, f.r, 0); bkObj.scale.set(Math.max(.00001, f.s * k), .006, Math.max(.00001, f.s * k)); }
        bkObj.updateMatrix(); flM.setMatrixAt(i, bkObj.matrix); }
      flM.instanceMatrix.needsUpdate = true;
      for (let i = 0; i < 240; i++) { const f = FLS[i * 3]; if (!f) { bkObj.scale.setScalar(.00001); bkObj.position.set(0, -5, 0); }
        else { const k = smooth(f.ts, f.ts + .5, t) * (1 - smooth(f.tv, f.tv + .5, t)), tw = .25 + .75 * Math.max(0, Math.sin(t * 3.1 + f.r * 5)); bkObj.position.set(f.x, f.y + .01, f.z); bkObj.scale.setScalar(Math.max(.00001, .02 * tw * k)); }
        bkObj.rotation.set(0, 0, 0); bkObj.updateMatrix(); flG.setMatrixAt(i, bkObj.matrix); }
      flG.instanceMatrix.needsUpdate = true; }
    // the baskets: they come with the gatherers and fill with manna
    for (let i = 0; i < BKN; i++) { const b = BK[i];
      if (!b) { bkObj.scale.setScalar(.00001); bkObj.position.set(0, -5, 0); bkObj.updateMatrix(); bkBody.setMatrixAt(i, bkObj.matrix); bkHeap.setMatrixAt(i, bkObj.matrix); continue; }
      const k = smooth(b.t0, b.t0 + .5, t) * (1 - smooth(b.tv, b.tv + .6, t)), h = smooth(b.h0, b.h1, t), s = Math.max(.00001, b.s * k);
      bkObj.position.set(b.x, hC(b.x, b.z) + .002, b.z); bkObj.rotation.set(0, b.r, 0); bkObj.scale.setScalar(s); bkObj.updateMatrix(); bkBody.setMatrixAt(i, bkObj.matrix);
      bkObj.scale.set(Math.max(.00001, s * (.55 + .45 * h)), Math.max(.00001, s * h), Math.max(.00001, s * (.55 + .45 * h))); bkObj.updateMatrix(); bkHeap.setMatrixAt(i, bkObj.matrix); }
    bkBody.instanceMatrix.needsUpdate = true; bkHeap.instanceMatrix.needsUpdate = true;
    // the basket that was kept till the morning (16:20): small dark specks at the rim and a faint smell; shown from a distance
    { const on = t >= 40.6 && t < 47.8; spG.visible = on; spSp.forEach((s, i) => { const u = (t * .32 + i / 3) % 1, o = on ? 1 : 0; s.visible = on; s.position.set(SPB[0] + .05 * Math.sin(t * 1.3 + i * 2), hC(SPB[0], SPB[1]) + .14 + .5 * u, SPB[1] + .04 * Math.cos(t * 1.1 + i)); s.scale.setScalar(.35 + .5 * u); s.material.opacity = .4 * Math.sin(Math.PI * u) * o; }); }
    // the jar of manna (16:33-34): Aaron carries it, then sets it down on the flat stone, where it keeps a faint light
    { const hy = hC(SLAB[0], SLAB[1]);
      if (t >= 56.3) { jarM.position.set(SLAB[0], hy + .06, SLAB[1]); jarM.quaternion.identity(); jarM.visible = true; }
      else hold(AA, 0, jarM, [0, 1, 0], t >= 52.4);
      const k = smooth(56.3, 57.4, t); jarG.visible = k > .01; jarG.material.opacity = .55 * k * (.92 + .08 * Math.sin(t * 2.7)); }
    // the glow over the basket of manna in the close shot
    { const k = ON(t, 51.4, 52.4, 55.2, 56.0); mannaG.visible = k > .01; mannaG.material.opacity = .5 * k * (.93 + .07 * Math.sin(t * 2.3)); }
  };
  const exoDust = t => { const p0 = kp(t, CROWD_KEYS[0]), p1 = kp(t, CROWD_KEYS[12]), k = ON(t, -1, 0, 5.0, 8.0);
    dust.update(t, .5 * k, [p0.x - .3, .25, p0.z]); dustR.update(t, .7 * k, [p1.x - .2, .2, p1.z]); };
