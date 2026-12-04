  // ---- Exodus 16: the trees of the sea basin and of the camp are cleared; the camp of Israel in the wilderness of Sin (cinematic interpretation of the place)
  for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (basinD(p.x, p.z) < 1.45) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const CAMP = [4.0, 8.9], MOSP = [4.0, 7.3], AARP = [4.7, 7.4], SLAB = [3.5, 7.05];                          // the centre of the camp; where Moses and Aaron stand; the flat stone for the jar
  for (const [cx, cz, cr] of [[CAMP[0], CAMP[1], 4.4], [8.6, 7.4, 2.4], [10.6, 6.9, 1.4], [0.2, 9.0, 1.5]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const lordS = shaft(5.2, .24, .8, [1, .84, .5], .9, .22); lordS.visible = false; g.add(lordS);
  const lordG = spriteGlow(0, 0, 0, 2.0, 0xffd890, 0); lordG.visible = false; g.add(lordG);
  // ---- the sea beyond the camp: calm (the same basin as Episode 65, no road, no timbers)
@@SEA@@
  // ---- the tents of the camp (16:16 each in his tent): a loose ring with the north side open for Moses and Aaron
  const TENTD = [10, 42, 76, 110, 144, 176, 206, 232, 324, 352];
  const CTE = TENTD.map((d, k) => [CAMP[0] + (2.85 + .18 * (k % 2)) * Math.cos(d * Math.PI / 180), CAMP[1] + (2.2 + .1 * (k % 3)) * Math.sin(d * Math.PI / 180), d]);
  const CMT = CTE.map(([x, z, d], i) => { const m = tentMesh(rng(6720 + i), ['#cdb48c', '#c2a67a', '#d4c29c', '#b8946a', '#d9c8a4', '#c2a67a', '#cdb48c', '#b8946a', '#d4c29c', '#c2a67a'][i], .62); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = d * Math.PI / 180 + 1.57; m.castShadow = true; ca.add(m); return m; });
  // jars, a few cold fire stones and the flat stone for the jar of manna
  { const b = new GB(rng(6740)); for (const [x, z, sc] of [[1.4, 8.1, 1], [1.7, 10.1, .9], [6.5, 10.2, 1], [6.9, 8.2, .9], [2.7, 10.6, 1], [5.4, 10.8, .9]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
    for (const [x, z] of [[2.2, 9.6], [5.9, 9.5]]) { const y = hC(x, z); for (let k = 0; k < 7; k++) { const a = k * .9; b.add(G.ico0, '#6a5e52', [x + Math.cos(a) * .14, y + .01, z + Math.sin(a) * .14], [.045, .035, .045], [k, a, 0], .03); } }
    { const y = hC(SLAB[0], SLAB[1]); b.add(G.cyl6, '#a99c86', [SLAB[0], y, SLAB[1]], [.2, .05, .17], [0, .3, 0], .02); b.add(G.cyl6, '#b8aa92', [SLAB[0], y + .045, SLAB[1]], [.17, .03, .14], [0, .5, 0], .02); }
    ca.add(meshOf(b)); }
  // ---- baskets (a wicker body and a heap of manna), drawn as instances; BK = [x, z, appear, heapFrom, heapTo, vanish, scale]
  const BKN = 100, bkBody = new THREE.InstancedMesh((() => { const b = new GB(rng(6750)); b.add(G.cylT, '#b0824a', [0, .035, 0], [.075, .07, .075], [0, 0, 0], .01); b.add(G.cyl6, '#8a5e30', [0, .072, 0], [.082, .008, .082], [0, 0, 0], .003); b.add(G.cyl6, '#4a3420', [0, .07, 0], [.066, .006, .066], [0, 0, 0], .002); return b.build(); })(), lam, BKN);
  const bkHeap = new THREE.InstancedMesh((() => { const b = new GB(rng(6751)); b.add(G.ico1, '#f4eed8', [0, .07, 0], [.07, .045, .07], [0, 0, 0], .03); return b.build(); })(), new THREE.MeshLambertMaterial({ color: 0xe6dcc0, emissive: 0x4a4228, vertexColors: true }), BKN);
  bkBody.frustumCulled = bkHeap.frustumCulled = false; bkBody.castShadow = true; g.add(bkBody, bkHeap);
  const BK = [];                                                                                             // filled by the acts (the places of the gatherers are known there)
  const bkObj = new THREE.Object3D();
  // ---- the dew (16:13): small points of light on the ground that lift as the sun comes up
  const DEWN = 560, DEWP = [], dewM = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .95, toneMapped: false, depthWrite: false, blending: THREE.AdditiveBlending }), DEWN);
  dewM.frustumCulled = false; dewM.renderOrder = 8; g.add(dewM);
  // ---- the fine flakes on the ground like frost (16:14), two sets: the first morning and the sixth day (16:22); each flake belongs to the one who gathers it
  const FLN = 760, FLS = [], flM = new THREE.InstancedMesh(new THREE.CylinderGeometry(.5, .5, 1, 6), new THREE.MeshLambertMaterial({ color: 0xfff6e2, emissive: 0x7a6e52 }), FLN);
  flM.frustumCulled = false; flM.receiveShadow = false; g.add(flM);
  const flG = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: 0xfff8e6, transparent: true, opacity: .8, toneMapped: false, depthWrite: false, blending: THREE.AdditiveBlending }), 240);
  flG.frustumCulled = false; flG.renderOrder = 8; g.add(flG);
  // the flat field where the dew lies and the flakes fall: an ellipse round the camp, without the tents and the sea
  const inField = (x, z) => { if (basinD(x, z) < 1.18 || z > 11.1 || z < 6.0 || Math.hypot(x, z) > 12.2) return false; if (((x - CAMP[0]) / 5.4) ** 2 + ((z - CAMP[1]) / 2.9) ** 2 > 1) return false; return !CTE.some(([tx, tz]) => Math.hypot(x - tx, z - tz) < .8); };
  // ---- the quail (16:13): they come in the evening and cover the camp
  const QN = 60, QC = ['#a8825a', '#b8945c', '#98744c', '#b09060'], QL = [];
  const QUAIL = Array.from({ length: QN }, (_, i) => { const b = makeBird(rng(6900 + i), QC[i % QC.length]); b.group.visible = false; g.add(b.group); return b; });
  // ---- the spoiled basket (16:20): a basket left till the morning, with small dark specks crawling at its rim, a man turning his face away; it is shown from a distance and not in detail
  const SPB = [2.55, 7.55];
  const spG = new THREE.Group(); { const b = new GB(rng(6760)); b.add(G.cylT, '#b0824a', [0, .035, 0], [.08, .07, .08], [0, 0, 0], .01); b.add(G.cyl6, '#8a5e30', [0, .072, 0], [.088, .008, .088], [0, 0, 0], .003); b.add(G.ico1, '#bdb592', [0, .085, 0], [.07, .035, .07], [0, 0, 0], .03);
    for (let k = 0; k < 14; k++) { const a = k * 2.4; b.add(G.ico0, k % 3 ? '#3a2a1c' : '#6a5a3a', [Math.cos(a) * (.05 + .035 * ((k * 7) % 5) / 5), .11, Math.sin(a) * (.05 + .035 * ((k * 3) % 5) / 5)], [.011, .009, .011], [0, a, 0], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; spG.add(m); spG.position.set(SPB[0], hC(SPB[0], SPB[1]), SPB[1]); spG.visible = false; g.add(spG); }
  const spSp = [0, 1, 2].map(i => { const s = spriteGlow(SPB[0], hC(SPB[0], SPB[1]) + .25, SPB[1], .55, 0x7a8a46, 0); s.visible = false; g.add(s); return s; });
  // ---- the jar of manna (16:33-34): a clay jar with a lid; Aaron carries it and sets it on the flat stone
  const jarM = (() => { const b = new GB(rng(6770)); b.add(G.cylT, '#c8a060', [0, .06, 0], [.075, .12, .075], [0, 0, 0], .008); b.add(G.cyl6, '#b88a48', [0, .13, 0], [.042, .035, .042], [0, 0, 0], .005); b.add(G.cyl6, '#8a5e30', [0, .155, 0], [.05, .014, .05], [0, 0, 0], .003); b.add(G.cyl6, '#e8c060', [0, .1, 0], [.078, .012, .078], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
  const jarG = spriteGlow(SLAB[0], hC(SLAB[0], SLAB[1]) + .16, SLAB[1], .9, 0xffe0a0, 0); jarG.visible = false; g.add(jarG);
  // the empty pot of the one who is hungry (16:3): a clay pot in a man's hand
  const potM = (() => { const b = new GB(rng(6780)); b.add(G.cylT, '#b87a4a', [0, .04, 0], [.06, .1, .06], [0, 0, 0], .01); b.add(G.cyl6, '#4a3020', [0, .092, 0], [.052, .008, .052], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; })();
