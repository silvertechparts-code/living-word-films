  // ---- Exodus 21: the places and the objects of the laws (cinematic interpretation: Scripture gives none of the shapes). The meeting ground at the mountain (the seat of Moses, the tents of the camp), the mud-brick houses of the lane (the settled life the laws look ahead to), the walled town with its gate (a place of refuge, 21:13), mats, coins, a balance, a bowl and a rod.
  const CAMP = [4.0, 8.9];
@@OCC@@
  const SEAT = [8.6, 6.3], SCP = [7.85, 6.32], MAT1 = [4.55, 10.35], MAT2 = [2.72, 7.62], MATD = [-3.7, 3.92], BOWLP = [-3.95, 3.95], RODP = [-4.03, 3.78];
  for (const [cx, cz, cr] of [[CAMP[0], CAMP[1], 4.4], [SEAT[0], SEAT[1], 3.0], [-4.4, 4.2, 3.4], [4.6, .3, 1.6], [0.2, 9.0, 1.5]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
@@CRACKS@@
@@TENTS@@
@@SEAT@@
  // ---- a mat: a woven rug with a darker border, laid on the ground
  const mkMat = (x, z, c1, c2, w = .56, d = .36) => { const b = new GB(rng(7100 + Math.round(x * 7 + z * 3))), y = hC(x, z) + .006;
    b.box(c2, [x, y, z], [w + .05, .008, d + .05], [0, 0, 0], .001); b.box(c1, [x, y + .006, z], [w, .008, d], [0, 0, 0], .001);
    for (const q of [-.3, -.1, .1, .3]) b.box(c2, [x + q * w, y + .011, z], [.03, .004, d - .02], [0, 0, 0], .0005);
    const m = new THREE.Mesh(b.build(), lam); m.visible = false; g.add(m); return m; };
  const matA = mkMat(MAT1[0], MAT1[1], '#a8564a', '#6a3a2a'), matB = mkMat(MAT2[0], MAT2[1], '#4a7a8a', '#2a4a58'), matD = mkMat(MATD[0], MATD[1], '#b8944a', '#6a4a2a', .5, .32);
  // ---- coins: a few small gold discs lying together
  const mkCoins = (x, z, n, sd) => { const rr = rng(sd), b = new GB(rr), y = hC(x, z) + .02; for (let q = 0; q < n; q++) b.add(G.cyl6, q % 3 ? '#e0c060' : '#c8aa4a', [x + (rr() - .5) * .12, y + .008 * Math.floor(q / 3), z + (rr() - .5) * .1], [.02, .006, .02], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const coinsA = mkCoins(MAT1[0] - .08, MAT1[1] + .03, 7, 7120), coinsB = mkCoins(MAT2[0] + .06, MAT2[1] + .02, 7, 7121);
  // ---- the balance (21:23-25 weighs a wrong against its measure): a low table, a post, a beam that tips and settles, two pans with coins
  const scaleG = new THREE.Group(); g.add(scaleG);
  const beamG = new THREE.Group(), panL = new THREE.Group(), panR = new THREE.Group();
  { const y = hC(SCP[0], SCP[1]), b = new GB(rng(7130));
    b.box('#8a6a3a', [SCP[0], y + .15, SCP[1]], [.4, .03, .26], [0, 0, 0], .004);
    for (const [dx, dz] of [[-.17, -.1], [.17, -.1], [-.17, .1], [.17, .1]]) b.box('#6a4a2a', [SCP[0] + dx, y + .075, SCP[1] + dz], [.035, .15, .035], [0, 0, 0], .003);
    b.box('#5a4028', [SCP[0], y + .31, SCP[1]], [.026, .3, .026], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [SCP[0], y + .17, SCP[1]], [.05, .012, .05], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; scaleG.add(m);
    beamG.position.set(SCP[0], y + .47, SCP[1]); scaleG.add(beamG);
    { const bb = new GB(rng(7131)); bb.box('#7a5a38', [0, 0, 0], [.02, .02, .4], [0, 0, 0], .002); bb.add(G.ico0, '#c8aa4a', [0, .02, 0], [.025, .025, .025], [0, 0, 0], .002); beamG.add(new THREE.Mesh(bb.build(), lam)); }
    for (const [pn, dz] of [[panL, -.2], [panR, .2]]) { pn.position.set(0, 0, dz); beamG.add(pn); const pb = new GB(rng(7132 + dz * 10));
      pb.box('#5a4028', [0, -.07, 0], [.008, .14, .008], [0, 0, 0], .001); pb.add(G.cyl6, '#c8b070', [0, -.145, 0], [.085, .012, .085], [0, 0, 0], .003);
      for (let q = 0; q < 3; q++) pb.add(G.cyl6, q % 2 ? '#e0c060' : '#c8aa4a', [(q - 1) * .025, -.13, (q % 2) * .02], [.02, .006, .02], [0, 0, 0], .002);
      pn.add(new THREE.Mesh(pb.build(), lam)); } }
  // ---- a bowl on the step of the house (empty) and a folded cloth beside it
  const bowlG = new THREE.Group(); g.add(bowlG);
  { const y = hC(BOWLP[0], BOWLP[1]), b = new GB(rng(7140)); b.add(G.cylT, '#a8683c', [BOWLP[0], y, BOWLP[1]], [.07, .05, .07], [0, 0, 0], .004); b.add(G.cyl6, '#2a1a10', [BOWLP[0], y + .048, BOWLP[1]], [.06, .006, .06], [0, 0, 0], .002);
    b.box('#cbbba0', [BOWLP[0] + .17, y + .012, BOWLP[1] - .03], [.14, .024, .1], [0, .3, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; bowlG.add(m); bowlG.visible = false; }
  // ---- the rod of the master (21:20): a staff resting against the doorpost; in the master's hand it is the same staff
  const stRod = mkStaffW(), stRest = mkStaffW();
  { const y = hC(RODP[0], RODP[1]); stRest.position.set(RODP[0], y + .25, RODP[1]); stRest.rotation.set(0, 0, .17); }
  // ---- a white cloth bound round the arm of the hurt man (21:18-19)
  const bandM = new THREE.Mesh(new THREE.BoxGeometry(.085, .13, .085), new THREE.MeshLambertMaterial({ color: 0xefe6d0 })); bandM.position.set(0, -.3, 0); bandM.visible = false;
  // ---- the bundles of the slave and of the daughter (21:2, 21:11): the same bundle as on the road of the exodus, a different colour
