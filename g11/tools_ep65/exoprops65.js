  const exoProps = t => {
    const sid = SID, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    fLush.visible = false; fDry.visible = false;
    HOUSES.forEach(h => { h.grp.visible = false; h.mL.visible = h.mR.visible = h.mT.visible = false; h.dgl.visible = false; });
    homeL.intensity = 0; lampS.visible = lampS2.visible = false; mealG.visible = roastG.visible = packG.visible = basinG.visible = hyss.visible = false;
    stM.visible = false; hold(MO, 1, stMo, [.04, 1, 0], true);
    moonM.visible = moonG.visible = crescM.visible = crescG.visible = false;
    torchL.forEach(l => { l.intensity = 0; }); hallL.forEach(l => { l.intensity = 0; }); gateL.intensity = 0;
    // the light of the LORD: on Moses at the sea (the song), on the wood (15:25), on Moses at Marah (15:26)
    { const k1 = ON(t, 9.6, 10.6, 15.0, 16.0), k2 = ON(t, 38.3, 38.9, 40.2, 40.9), k3 = ON(t, 44.9, 45.6, 53.0, 54.2), k = Math.max(k1, k2, k3);
      const P3 = t < 30 ? [ROCK[0], ROCKY + RH - .02, ROCK[1]] : t < 42 ? [WOODP[0], hC(WOODP[0], WOODP[1]) - .02, WOODP[1]] : [MP[0], hC(MP[0], MP[1]) - .02, MP[1]];
      lordS.position.set(P3[0], P3[1], P3[2]); lordG.position.set(P3[0], P3[1] + 1.1, P3[2]);
      lordS.material.opacity = .5 * k * (.95 + .05 * Math.sin(t * 2.1)); lordS.visible = k > .01; lordG.material.opacity = .3 * k; lordG.visible = k > .01; }
    // the warm fill on the faces: at the shore (the song), then at Marah, then the fires at Elim
    { const kA = 1 - smooth(23.2, 24.0, t), kB = smooth(29.6, 30.6, t) * (1 - smooth(53.6, 54.6, t));
      if (kA > .01) { laneL.position.set(11.1, 1.35, .45); laneL.intensity = 1.9 * kA; } else if (kB > .01) { laneL.position.set(7.4, 1.25, 8.5); laneL.intensity = 1.7 * kB; } else laneL.intensity = 0; }
    // the sea: calm
    { const P = swGeo.attributes.position, nz = ZS.length;
      for (let ix = 0; ix <= NXS; ix++) { const x = SWX0 + (SWX1 - SWX0) * ix / NXS; for (let iz = 0; iz < nz; iz++) { const z = ZS[iz]; P.setY(ix * nz + iz, WL + .04 + .012 * Math.sin(x * 2.3 + z * 1.7 + t * 1.2) + .008 * Math.sin(x * 4.1 - z * 2.9 - t * 1.6)); } }
      P.needsUpdate = true; swMat.color.copy(water.material.color).multiplyScalar(.82); swMat.emissive.copy(water.material.emissive).multiplyScalar(.6);
      SRP.forEach(m => { const u = m.userData, x = 4.7 + ((u.x0 + t * u.sp) % 5.8); m.position.set(x, WL + .046, u.z); m.scale.x = u.w; m.visible = true; m.material.opacity = .4; }); }
    // the timbers and the wheels float and drift while the song is sung (15:1)
    { const kv = 1 - smooth(23.0, 24.0, t);
      PLK.forEach(o => { o.m.visible = kv > .01; if (kv > .01) { o.m.position.set(o.x + o.dx * t + .05 * Math.sin(t * .9 + o.s), WL + .048 + .006 * Math.sin(t * 1.6 + o.s), o.z + .04 * Math.cos(t * .8 + o.s)); o.m.rotation.y = o.r + .12 * Math.sin(t * .7 + o.s); o.m.scale.setScalar(kv); } });
      WHF.forEach(o => { o.m.visible = kv > .01; if (kv > .01) { o.m.position.set(o.x + .02 * t + .04 * Math.sin(t * .7 + o.r), WL + .05 + .008 * Math.sin(t * 1.4 + o.r), o.z + .03 * Math.cos(t * .6 + o.r)); o.m.rotation.set(.12 * Math.sin(t * .9 + o.r), o.r + .1 * t, .1 * Math.cos(t * .8 + o.r)); o.m.scale.setScalar(kv); } });
      CABF.forEach(o => { o.m.visible = kv > .01; if (kv > .01) { o.m.position.set(o.x + .015 * t, WL + .03 + .006 * Math.sin(t * 1.1 + o.r), o.z); o.m.rotation.set(.06 * Math.sin(t + o.r), o.r, -.3 + .05 * Math.sin(t * .8 + o.r)); o.m.scale.setScalar(kv); } }); }
    // Marah: the water is bitter, then fresh
    { const kw = smooth(41.5, 43.6, t); marMat.color.setRGB(lerp(.10, .28, kw), lerp(.09, .52, kw), lerp(.04, .70, kw)); marMat.emissive.setRGB(lerp(.02, .10, kw), lerp(.02, .24, kw), lerp(.008, .34, kw)); marMat.opacity = lerp(.97, .9, kw);
      marM.position.y = WL + .025 + .004 * Math.sin(t * 1.3) * kw; scumM.visible = t < 43.2; if (scumM.visible) scumM.scale.setScalar(Math.max(.001, 1 - smooth(41.6, 43.0, t)));
      { const kr = smooth(43.0, 45.5, t); reedG.visible = kr > .01; reedG.scale.set(1, Math.max(.001, kr), 1); }
      { const k = ON(t, 41.4, 41.9, 43.2, 44.8); marG.visible = k > .01; marG.material.opacity = .45 * k * (.9 + .1 * Math.sin(t * 3.1)); }
      RIPG.forEach((m, i) => { const u = t - 41.4 - .3 * i; const on = u > 0 && u < 1.9; m.visible = on; if (on) { m.scale.setScalar(.08 + .5 * u); m.material.opacity = .6 * Math.pow(1 - u / 1.9, 1.5) * smooth(0, .1, u); m.position.set(WOODT[0], WL + .036, WOODT[2]); } }); }
    // the piece of wood: it lies where the LORD showed it, Moses takes it up (15:25), throws it into the water, and it floats there
    { const wy = hC(WOODP[0], WOODP[1]) + .03; let on = false;
      if (t >= 38.3 && t < 40.0) { woodM.position.set(WOODP[0], wy, WOODP[1]); woodM.rotation.set(0, .5, 0); on = true; }
      else if (t >= 40.0 && t < 40.95) { const hd = handW(MO, 0), k = smooth(40.0, 40.45, t); woodM.position.set(lerp(WOODP[0], hd.x, k), lerp(wy, hd.y, k) + .12 * Math.sin(Math.PI * k), lerp(WOODP[1], hd.z, k)); woodM.rotation.set(0, lerp(.5, MFACE + 1.57, k), lerp(0, 1.3, k)); on = true; }
      else if (t >= 40.95 && t < 41.4) { const u = (t - 40.95) / .45; woodM.position.set(lerp(H0[0], WOODT[0], u), lerp(H0[1], WOODT[1], u) + .38 * 4 * u * (1 - u), lerp(H0[2], WOODT[2], u)); woodM.rotation.set(0, MFACE + 1.57, 1.3 + 9 * u); on = true; }
      else if (t >= 41.4) { woodM.position.set(WOODT[0] + .04 * Math.sin(t * .8), WOODT[1] - .004 + .006 * Math.sin(t * 1.9), WOODT[2] + .03 * Math.cos(t * .7)); woodM.rotation.set(0, .6 + .15 * Math.sin(t * .6), 0); on = true; }
      woodM.visible = on; }
    // the tambourine in Miriam's hand (15:20): raised, shaken
    { const on = t >= 19.6 && t < 24.4 && MIR.group.visible; if (on) { const ry = MIR.group.rotation.y, d = [Math.sin(ry), .55, Math.cos(ry)], hd = handW(MIR, 0, -.4); dirV.set(d[0], d[1], d[2]).normalize(); tamM.quaternion.setFromUnitVectors(UPV, dirV); tamM.position.set(hd.x, hd.y + .03, hd.z); tamM.rotateY(t * 14); }
      tamM.visible = on; }
    // Elim (15:27): the springs, the grass and the palm trees are there when they come; the tents rise and the fires are lit
    { const kE = smooth(52.6, 53.6, t); elimG.visible = kE > .01;
      ELMT.forEach((m, i) => { const k = smooth(57.0 + .3 * i, 58.4 + .3 * i, t); m.visible = k > .01; m.scale.setScalar(Math.max(.001, k)); });
      const kk = smooth(57.6, 58.8, t);
      [torchL[1], gateL, hallL[0]].forEach((l, i) => { const f = ELFIRES[i]; l.position.set(f.x, f.y + .5, f.z); l.intensity = 1.6 * kk * (fl + .05 * i); });
      ELFIRES.forEach((f, i) => { const o = kk > .01; f.gl.visible = o; f.s.visible = f.s2.visible = o; if (o) { f.gl.scale.set(1 + .12 * Math.sin(t * 11 + i), .85 + .3 * Math.abs(Math.sin(t * 9 + i * 2)), 1 + .1 * Math.cos(t * 10 + i)); f.s.material.opacity = .8 * kk * (fl + .05 * i); f.s2.material.opacity = .9 * kk * fl; } }); }
  };
  const exoDust = t => { const p0 = kp(t, MR.keys), p1 = kp(t, CROWD_KEYS[12]), k = ON(t, 24.4, 25.6, 34.0, 36.0);
    dust.update(t, .55 * k, [p0.x - .3, .25, p0.z]); dustR.update(t, .7 * k, [p1.x - .2, .2, p1.z]); };
