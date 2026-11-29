#!/usr/bin/env python3
# Derives g11/src/world51.js from world50.js (the same floating country, Goshen tents, the bed and its lamps, the court, the granary yard, the river), replacing the Genesis 50 acts with the Exodus 1 acts:
# the coffin and the camp that fills, the new king, the brick yard, the king's order to the midwives, the lamp-lit birth, the questioning, the families, the decree, the empty Nile.
S = '/home/claude/g11/src/'
s = open(S + 'world50.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[4].startswith('// The ten brothers') and L[5].startswith('import'), L[4][:60]
hdr = ["// Episode 51: Exodus 1 (NRSV-CE). Joseph, his brothers and all that generation died; the Israelites were fruitful and multiplied, and the land was filled with them (1:6-7). A new king arose over Egypt who did not know Joseph and said that the Israelites were more numerous than the Egyptians (1:8-9).",
 "// Taskmasters forced them into hard labor; they built the store cities of Pithom and Raamses for Pharaoh (1:11); the more they were oppressed, the more they multiplied; the Egyptians dreaded them and made their lives bitter with hard service in mortar and brick and every kind of field labor (1:12-14).",
 "// The king ordered the Hebrew midwives, Shiphrah and Puah: kill the boys at birth, let the girls live (1:15-16). The midwives feared God and did not do as the king said, and let the boys live (1:17). The king asked why; they said the Hebrew women are vigorous and give birth before the midwife comes (1:18-19). God dealt well with the midwives and gave them families (1:20-21). Pharaoh ordered: every Hebrew boy that is born is to be thrown into the Nile (1:22).",
 "// Cinematic interpretation: the coffin at dawn, the camp filling with tents and families, the new king's face and dress, the brick yard, its mud pit, rows of bricks and unfinished wall, the court and where the midwives stand, the lamp-lit room, the families around the midwives, the empty Nile at dusk (Scripture gives none of these). Omissions kept: the genealogy of the sons of Israel (1:1-5), the size of the people (1:7 'the land was filled' is kept), the midwives' ages.",
 "// The Egyptians are those of Genesis 47 (officers, guards, townsfolk); the king is a new figure; the Hebrews are new people; Shiphrah and Puah are the figures of this episode only."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky
s = rep(s, "const nightF = t => .5 * ON(t, -1.0, 0.0, 6.0, 6.7);", "const nightF = t => Math.min(.5, .5 * ON(t, 39.9, 40.4, 43.2, 43.5) + .5 * ON(t, 56.5, 57.5, 60.0, 60.6));")
i = s.index("  const CLOUD = [[0, '#6a5a80']"); j = s.index("  const colAt = ")
s = s[:i] + """  const CLOUD = [[0, '#b8a0b8'], [2.4, '#b8a0b8'], [4.0, '#e8d0ac'], [8.5, '#e8d0ac'], [8.6, '#d8c4a8'], [15.7, '#d8c4a8'], [15.8, '#e8d8b8'], [22.7, '#e8d8b8'], [22.8, '#e8d0ac'], [26.0, '#e8d0ac'], [26.1, '#d8c4a8'], [29.4, '#d8c4a8'], [29.5, '#c8c0b8'], [36.6, '#c8c0b8'], [36.7, '#e8a078'], [40.2, '#e8a078'], [40.3, '#6a5a80'], [43.3, '#6a5a80'], [43.4, '#c8c0b8'], [50.4, '#c8c0b8'], [50.5, '#e8d0ac'], [53.8, '#e8d0ac'], [53.9, '#e8a078'], [56.8, '#e8a078'], [56.9, '#6a5a80'], [60.3, '#6a5a80'], [60.4, '#d8c4a8'], [90, '#d8c4a8'], [110, '#e8b8c8'], [130, '#d8c4a8']];
  const CEM = [[0, '#5a4a60'], [2.4, '#5a4a60'], [4.0, '#6a5c4a'], [36.6, '#6a5c4a'], [36.7, '#5a4444'], [40.2, '#5a4444'], [40.3, '#3a3450'], [43.3, '#3a3450'], [43.4, '#6a5c4a'], [53.8, '#6a5c4a'], [53.9, '#5a4444'], [56.8, '#5a4444'], [56.9, '#3a3450'], [60.3, '#3a3450'], [60.4, '#6a5c4a'], [90, '#6a5c4a'], [110, '#7a5668'], [130, '#6a5c4a']];
""" + s[j:]

cave_txt = s[s.index("  // ---- the cave of Machpelah"):s.index("  function update(t, camera, sid) {")]

NEW = r"""  // ---- Exodus 1 (1:1-22)
  const HS = 0;
  const HIDEQ = ['more', 'bitter', 'decree'];   // shots in which a figure standing between the camera and the subject is not drawn
  const ringAt = (c, R, th) => [c[0] + R * Math.cos(th * Math.PI / 180), c[1] + R * Math.sin(th * Math.PI / 180)];
  const faceTo = (p, c) => headZ(c[0] - p[0], c[1] - p[1]);
  const SHP = [];
  [[-3.0, 7.0], [-2.6, 6.8], [-2.2, 7.0], [-2.9, 7.4], [-2.4, 7.4], [-2.0, 7.3], [-2.7, 7.7]].forEach((p, i) => { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const r = route(0, p); for (let k = 0; k < 8; k++) { const a = i * 1.7 + k * 2.1; r.go(.07, [p[0] + .25 * Math.cos(a), p[1] + .2 * Math.sin(a)]); r.wait(r.keys[r.keys.length - 1][0] + 3.5 + (i % 3)); }
    SHP.push({ s: sh, keys: r.keys, i, sc: .6, ap: 0, show: () => true }); });

  // ---- the people of Exodus 1: the new king, the midwives, the Hebrews of the yard (HB) and of the camp (HC)
  const kg = person(rng(5100), { pants: '#efe6d0', top: '#f2ead6', skin: '#a8714a', hair: '#0e0a08', cloth: '#8a2a22', mantle: '#4a1e1a', sash: '#d8b048', seed: 5100 }, .52);
  { const b = new GB(rng(5101)); b.box('#d8aa48', [0, 1.12, 0], [.25, .06, .25], [0, 0, 0], .008); b.box('#e8c458', [0, 1.17, .125], [.035, .09, .035], [0, 0, 0], .004); b.box('#d8aa48', [0, 1.16, -.125], [.22, .05, .02], [0, 0, 0], .004); b.box('#f0f0f0', [0, 1.24, 0], [.07, .1, .07], [0, 0, 0], .004);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; kg.group.add(m); }
  g.add(kg.group);
  const SHI = person(rng(5301), { pants: '#e8dcc0', top: '#7a4a6a', skin: '#c58c60', hair: '#1e1208', long: true, cloth: '#efe6d0', sash: '#c9a15a', seed: 5301 }, .42);
  const PUA = person(rng(5302), { pants: '#e8dcc0', top: '#5a7a4a', skin: '#b98a62', hair: '#1e1208', long: true, cloth: '#e8dcc0', sash: '#c9a15a', seed: 5302 }, .42);
  const TOPS = ['#8a6a4a', '#6a7a5a', '#a07850', '#7a6a8a', '#8a5a4a', '#5a7a8a', '#9a8a5a', '#7a5a3a', '#a8564a', '#4a7a8a', '#8a6a9a', '#b8944a'], SK = ['#c58c60', '#b98a62', '#a8714a', '#c58c60', '#9a6a44'];
  const mkHeb = (sd, i, w) => person(rng(sd), { pants: w ? '#e8dcc0' : (i % 2 ? '#d8ccb0' : '#e0d4b8'), top: TOPS[i % TOPS.length], skin: SK[(i + 2) % SK.length], hair: '#241610', long: w, beard: !w && i % 3 === 0 ? '#2a1a10' : null, cloth: (w || i % 5 === 0) ? ['#efe6d0', '#d8c9a8', '#e8dcc0'][i % 3] : undefined, sash: '#6a4a2a', seed: sd }, w ? .4 : .41 + .015 * (i % 3));
  const HB = []; for (let i = 0; i < 16; i++) HB.push(mkHeb(5200 + i, i, i >= 13));
  const HC = []; for (let i = 0; i < 22; i++) HC.push(mkHeb(5240 + i, i + 3, i >= 17));
  g.add(SHI.group, PUA.group, ...HB.map(o => o.group), ...HC.map(o => o.group));
  const mkLoad = sd => { const b = new GB(rng(sd)); b.box('#c4925f', [0, 0, 0], [.3, .1, .2], [0, 0, 0], .01); b.box('#b8854f', [0, .09, 0], [.27, .08, .18], [0, .1, 0], .01); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(0, .9, .4); m.visible = false; return m; };
  const mkStaff = () => { const b = new GB(rng(5410)); b.box('#6b4a2c', [0, .52, 0], [.035, 1.05, .035], [0, 0, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.position.set(.3, 0, .1); return m; };
  [VQ[0], VQ[1], VQ[4], ofc].forEach(f => f.group.add(mkStaff()));
  const babyB = (() => { const b = new GB(rng(5420)); b.box('#efe6d0', [0, 0, 0], [.15, .08, .09], [0, 0, 0], .004); b.box('#c8452e', [.03, .045, 0], [.08, .02, .1], [0, 0, 0], .003); b.box('#d8b080', [-.07, .01, 0], [.05, .05, .05], [0, 0, 0], .002); const m = new THREE.Mesh(b.build(), lam); m.position.set(0, .5, .2); m.visible = false; WIV[1].group.add(m); return m; })();

  // ---- the coffin of Joseph at dawn (50:26), the lamp beside it
  const CHEST = [-2.98, .72];
  const chestG = new THREE.Group(); { const b = new GB(rng(2502)), x = CHEST[0], z = CHEST[1], y = hC(x, z), k = 1.6;
    b.box('#8a6238', [x, y + .06 * k, z], [.26 * k, .12 * k, .14 * k], [0, 0, 0], .004); b.box('#a07848', [x, y + .13 * k, z], [.27 * k, .03 * k, .15 * k], [0, 0, 0], .004);
    for (const dx of [-.09, .09]) b.box('#d8aa48', [x + dx * k, y + .08 * k, z], [.025 * k, .14 * k, .152 * k], [0, 0, 0], .002); b.box('#e8c458', [x, y + .1 * k, z + .076 * k], [.03 * k, .04 * k, .006 * k], [0, 0, 0], .001);
    b.box('#6a4a2a', [x + .3, y + .05, z - .12], [.04, .1, .04], [0, 0, 0], .002); b.add(G.cyl6, '#8a6a3a', [x + .3, y + .11, z - .12], [.05, .025, .05], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; chestG.add(m); chestG.visible = false; g.add(chestG); }
  const cLamp = spriteGlow(CHEST[0] + .3, hC(CHEST[0], CHEST[1]) + .16, CHEST[1] - .12, .34, 0xffb060, 0), cLamp2 = spriteGlow(CHEST[0] + .3, hC(CHEST[0], CHEST[1]) + .16, CHEST[1] - .12, .1, 0xfff0c0, 0); g.add(cLamp, cLamp2);

  // ---- the camp that fills: more tents, appearing one after another (1:7)
  const EXT = [[-1.0, 5.4, .72, '#d4c29c', .1, 2.6], [-2.3, 4.9, .7, '#b8946a', -.3, 3.4], [-4.5, 6.8, .72, '#cdb48c', .2, 4.2], [-7.2, 4.4, .7, '#d9c8a4', -.2, 4.9], [-.7, 3.0, .7, '#c2a67a', .3, 5.6], [-6.7, 6.6, .7, '#c2a67a', .3, 6.3], [-5.2, 2.2, .65, '#d4c29c', .4, 7.0], [-1.6, 6.9, .68, '#cdb48c', -.1, 7.7]];
  const EXT2 = [[-.6, 4.6, .7, '#cdb48c', .2, 10], [-7.6, 5.6, .68, '#d4c29c', -.3, 11], [-4.0, 7.5, .7, '#b8946a', .1, 12], [-2.8, 5.0, .65, '#d9c8a4', -.2, 13], [-6.3, 7.4, .66, '#c2a67a', .3, 14], [-.4, 6.2, .66, '#d4c29c', .2, 14]];
  [...EXT, ...EXT2].forEach(([x, z, sc, c, ry, ap], i) => { const m = tentMesh(rng(1350 + i), c, sc); m.position.set(x, hC(x, z) - .02, z); m.rotation.y = ry; m.castShadow = true; ca.add(m); tentObjs.push({ m, ap }); });
  for (const [cx, cz, cr] of [[6.6, 2.8, 2.7]]) for (let k = occ.length - 1; k >= 0; k--) { const p = occ[k].m.position; if (Math.hypot(p.x - cx, p.z - cz) < cr) { ca.remove(occ[k].m); occ.splice(k, 1); } }
  const TA = [...TENTS48, ...EXT, ...EXT2];
  const isOpen = (x, z) => TA.every(([tx, tz, ts]) => Math.hypot(x - tx, z - tz) > .42 + .3 * ts) && Math.hypot(x - BED[0], z - BED[1]) > 1.0 && Math.hypot(x - CHEST[0], z - CHEST[1]) > .5 && z > 1.7;
  const spots = (n, seed, c, R) => { const r = rng(seed), o = []; let guard = 0; while (o.length < n && guard++ < 6000) { const a = r() * TAU, d = Math.sqrt(r()) * R, x = c[0] + d * Math.cos(a), z = c[1] + d * Math.sin(a) * .8; if (isOpen(x, z) && o.every(q => Math.hypot(q[0] - x, q[1] - z) > .4)) o.push([x, z]); } return o; };
  const CC = [-3.9, 4.4];
  const wanderR = (r, t1, rr, sp = .22, pause = 2.2) => { const l = r.keys[r.keys.length - 1], p = [l[1], l[2]]; let k = 0;
    while (r.keys[r.keys.length - 1][0] < t1 && k++ < 40) { const a = rr() * TAU, d = .25 + .35 * rr(), q = [p[0] + d * Math.cos(a), p[1] + d * Math.sin(a)]; if (!isOpen(q[0], q[1])) { r.wait(r.keys[r.keys.length - 1][0] + .8); continue; }
      r.go(sp, q); r.wait(r.keys[r.keys.length - 1][0] + pause * (.5 + rr())); r.go(sp, p); r.wait(r.keys[r.keys.length - 1][0] + pause * (.5 + rr())); } return r.keys; };

  // ---- 0 - 8.6  the camp at dawn and in the sun: families walk in, the land fills (1:6-7)
  { const sp = spots(14, 4101, CC, 3.4);
    HC.slice(0, 14).forEach((f, k) => { const to = sp[k], rr = rng(4200 + k), ang = Math.atan2(to[1] - CC[1], to[0] - CC[0]); const from = [to[0] + 1.8 * Math.cos(ang), to[1] + 1.5 * Math.sin(ang)];
      const r = k < 4 ? route(0, to) : route(1.2 + .42 * (k - 4), from).go(.5, to);
      act(f, wanderR(r, 9, rr, .2, 2.0), { sp: 6, show: W_(0, 8.6), ex: () => mixA({ lx: .03 }) }); });
    WIV.forEach((f, k) => { const to = sp[k % 14], q = [to[0] + .4, to[1] + .2]; const rr = rng(4300 + k); const r = route(0, [q[0] + .6, q[1] + .3]).go(.3, q); act(f, wanderR(r, 9, rr, .2, 2.4), { sp: 6, show: W_(0, 8.6), ex: () => mixA({}, aF(.25)) }); });
    KID.forEach((f, k) => { const rr = rng(4400 + k), to = sp[(k * 3 + 1) % 14]; const r = route(0, [to[0] - .5, to[1] + .4]).go(.6, to); act(f, wanderR(r, 9, rr, .55, .9), { sp: 8, show: W_(0, 8.6) }); }); }

  // ---- 8.6 - 15.8  the new king (1:8-9): the court; he knew nothing of Joseph
  const COURT = [[8.6, 15.8], [29.5, 36.7], [43.4, 50.5], [53.9, 56.9]];
  const inCt = t => COURT.some(([a, b]) => t >= a && t < b);
  const KX = [t => mixA({ lx: .02 }, aO(.55 * ON(t, 12.9, 13.4, 14.5, 15.0)), aP(.85 * ON(t, 15.0, 15.3, 15.7, 15.9))),
    t => mixA({ lx: .03 }, aP(.85 * ON(t, 33.6, 34.0, 34.9, 35.3)), aOne(.7 * ON(t, 35.5, 35.9, 36.4, 36.7))),
    t => mixA({ lx: .02 }, aOne(.75 * ON(t, 43.8, 44.2, 45.0, 45.4)), aF(.4 * ON(t, 45.6, 46.0, 50.0, 50.4))),
    t => mixA({ lx: .04 }, aP(.95 * ON(t, 54.3, 54.8, 56.4, 56.8)))];
  COURT.forEach(([a, b], i) => {
    still(kg, TH, a, b, { y: () => .06, face: () => HE, ex: KX[i] });
    still(gu1, [-5.75, -1.55], a, b, { face: () => HE }); still(gu2, [-5.75, .35], a, b, { face: () => HE });
    still(ofc, [-6.35, -1.1], a, b, { face: () => HE, ex: i === 3 ? (t => mixA({ lx: .3 * ON(t, 55.0, 55.5, 56.3, 56.8) }, aF(.4))) : (() => mixA({}, aF(.4))) });
    still(VQ[0], [-6.5, .15], a, b, { face: () => HE, ex: () => mixA({}, aF(.35)) }); still(VQ[1], [-6.5, -.9], a, b, { face: () => HE }); });
  // the counsellors who answer the king (12.3 - 14.6)
  still(VQ[4], [-6.3, -1.8], 8.6, 15.8, { face: () => HE, ex: t => mixA({ lx: .05 }, aOne(.5 * ON(t, 13.2, 13.6, 14.3, 14.7))) });

  // ---- 15.8 - 29.8  the brick yard (1:11-14): the mud pit, the rows of bricks, the unfinished wall of the store city; taskmasters over the Hebrews
  const PIT = [7.1, 3.3], RW1 = [6.2, 2.0], WLL = [5.1, 3.7];
  { const b = new GB(rng(5401)), rr = rng(5402), py = hC(PIT[0], PIT[1]);
    b.box('#4a3420', [PIT[0], py + .012, PIT[1]], [.8, .024, .55], [0, .2, 0], .004); b.box('#6a4a2c', [PIT[0], py + .026, PIT[1]], [.62, .012, .4], [0, .2, 0], .003);
    for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; b.box('#9a8a6a', [PIT[0] + .46 * Math.cos(a), py + .02, PIT[1] + .32 * Math.sin(a)], [.1, .04, .08], [0, a, 0], .006); }
    for (let r = 0; r < 5; r++) for (let k = 0; k < 11; k++) { const x = RW1[0] - .7 + k * .125, z = RW1[1] - .22 + r * .11, y = hC(x, z); b.box('#c9a074', [x, y + .018, z], [.1, .036, .06], [0, (rr() - .5) * .08, 0], .003); }
    for (const [x, z, n] of [[7.9, 2.0, 4], [7.9, 2.35, 3], [7.7, 1.55, 3], [5.5, 1.3, 4], [5.5, 1.65, 3]]) { const y = hC(x, z); for (let l = 0; l < n; l++) for (let k = 0; k < 3; k++) b.box(l % 2 ? '#c8985f' : '#c09058', [x + (l % 2) * .02 + (k - 1) * .105, y + .02 + l * .04, z], [.1, .036, .06], [0, 0, 0], .004); }
    for (let c = 0; c < 7; c++) { const n = 17 - 2 * c; for (let k = 0; k < n; k++) { const x = WLL[0] - .1 + k * .152 + (c % 2) * .07, z = WLL[1] + (rr() - .5) * .01, y = hC(x, z); b.box(['#c9a074', '#c09058', '#d0a87a'][(k + c) % 3], [x, y + .02 + c * .042, z], [.15, .04, .12], [0, 0, 0], .004); } }
    for (const x of [5.0, 5.9, 6.8]) { const y = hC(x, WLL[1] - .22); b.box('#8a6a3a', [x, y + .2, WLL[1] - .22], [.03, .4, .03], [0, 0, 0], .003); } b.box('#7a5a38', [5.9, hC(5.9, WLL[1] - .22) + .3, WLL[1] - .22], [1.9, .025, .03], [0, 0, 0], .003); b.box('#7a5a38', [5.9, hC(5.9, WLL[1] - .22) + .18, WLL[1] - .22], [1.9, .025, .03], [0, 0, 0], .003);
    b.add(G.ico1, '#d8c068', [7.7, hC(7.7, 3.95) + .06, 3.95], [.3, .12, .26], [0, .4, 0], .02); b.add(G.ico1, '#c8b058', [6.3, hC(6.3, 4.3) + .05, 4.3], [.22, .1, .2], [0, 1, 0], .02);
    for (const [x, z] of [[6.5, 3.75], [7.55, 2.85]]) { const y = hC(x, z); b.add(G.cyl6, '#b8825a', [x, y + .06, z], [.06, .12, .06], [0, 0, 0], .004); }
    ca.add(meshOf(b)); }
  const YARD1 = W_(15.8, 22.8), YARD2 = W_(26.1, 29.5), YARD = t => YARD1(t) || YARD2(t);
  const cyc = (t0, t1, pts, v, wait) => { const r = route(t0, pts[0]), carry = []; let i = 0; while (r.keys[r.keys.length - 1][0] < t1 && i < 60) { i++; const a = r.keys[r.keys.length - 1][0]; const q = pts[i % pts.length]; r.go(v, q); if (i % pts.length === 1) carry.push([a, r.keys[r.keys.length - 1][0]]); r.wait(r.keys[r.keys.length - 1][0] + wait); } return { keys: r.keys, carry }; };
  for (let k = 0; k < 9; k++) { const f = HB[k], ld = mkLoad(5430 + k); f.group.add(ld);
    const c = cyc(15.2 + .5 * (k % 5), 30, [[RW1[0] - .5 + .12 * k, RW1[1] + .5], [WLL[0] + .3 + .35 * (k % 4), WLL[1] - .55], [PIT[0] - .6 + .1 * (k % 3), PIT[1] - .45]], .5 + .03 * (k % 3), .45);
    act(f, c.keys, { sp: 7, show: YARD, ex: tt => { const ldd = c.carry.some(([a, b]) => tt >= a && tt < b); ld.visible = ldd; return ldd ? mixA({ lx: .1 }, aE(.95)) : mixA({ lx: .08 }, aF(.1)); } }); }
  for (let k = 0; k < 3; k++) { const f = HB[9 + k], p = ringAt(PIT, .62, 20 + 120 * k); still(f, p, 15.8, 29.5, { show: YARD, face: () => faceTo(p, PIT), ex: tt => mixA({ lx: .66 + .12 * Math.sin(tt * 2.2 + k * 1.9) }, aD(1.0)) }); }
  for (let k = 0; k < 2; k++) { const f = HB[12 + k], p = [WLL[0] + .7 + 1.2 * k, WLL[1] + .3]; still(f, p, 15.8, 29.5, { show: YARD, face: () => HN, ex: tt => mixA({ lx: .4 + .1 * Math.sin(tt * 1.9 + k * 2) }, aE(.8)) }); }
  for (let k = 0; k < 3; k++) { const f = HB[13 + k], r = cyc(15.8, 30, [[6.0 + .3 * k, 2.9], [5.5 + .3 * k, 3.45], [6.2 + .2 * k, 2.9]], .42, .5); act(f, r.keys, { sp: 6, show: YARD, ex: () => mixA({ lx: .12 }, aF(.2)) }); }
  [[VQ[0], [6.0, 1.45], 17.0], [VQ[1], [5.6, 4.35], 19.8], [VQ[4], [7.6, 1.7], 23.0], [ofc, [7.5, 4.2], 27.0]].forEach(([f, p, t0], k) => { const q = k % 2 ? [WLL[0] + 1.0, WLL[1] - .2] : RW1;
    still(f, p, 15.8, 29.5, { show: YARD, face: () => faceTo(p, k % 2 ? [6.3, 3.3] : [6.3, 2.9]), ex: tt => mixA({ lx: .02 }, aP(.8 * ON(tt, t0, t0 + .4, t0 + 1.5, t0 + 1.9)), aP(.8 * ON(tt, t0 + 4.4, t0 + 4.8, t0 + 5.9, t0 + 6.3)), aOne(.5 * ON(tt, t0 + 2.4, t0 + 2.8, t0 + 3.6, t0 + 4.0))) }); });

  // ---- 22.8 - 26.1  the more they were oppressed, the more they multiplied (1:12): the camp is fuller than ever; two Egyptians at the road's edge watch it
  { const sp = spots(22, 4301, CC, 3.7), CW = W_(22.8, 26.1);
    HC.forEach((f, k) => { const rr = rng(4500 + k), r = route(22.0, sp[k]); act(f, wanderR(r, 27, rr, .2, 1.6), { sp: 6, show: CW, ex: () => mixA({ lx: .03 }) }); });
    WIV.forEach((f, k) => { const p = sp[(k * 5 + 2) % 22], rr = rng(4600 + k); act(f, wanderR(route(22.0, [p[0] + .35, p[1] + .1]), 27, rr, .2, 2.0), { sp: 6, show: CW, ex: () => mixA({}, aF(.25)) }); });
    KID.forEach((f, k) => { const p = sp[(k * 4 + 3) % 22], rr = rng(4700 + k); act(f, wanderR(route(22.0, [p[0] - .3, p[1] + .3]), 27, rr, .6, .8), { sp: 8, show: CW }); });
    still(VQ[2], [-2.35, 1.6], 22.8, 26.1, { face: () => HS, ex: tt => mixA({ lx: .02 }, aF(.35)) }); still(VQ[3], [-1.9, 1.55], 22.8, 26.1, { face: () => HS + .15, ex: tt => mixA({ lx: .02 }, aF(.3), aOne(.4 * ON(tt, 24.6, 25.0, 25.6, 26.0))) }); }

  // ---- 29.5 - 36.7  the king orders the midwives, Shiphrah and Puah (1:15-16): they come in and stand before him
  { const mk = (f, from, to, t0, ph) => { const keys = route(t0, from).go(.6, to).wait(37).keys; act(f, keys, { sp: 6, show: W_(29.5, 36.7), face: (tt, p) => p.mv ? null : HW,
      ex: tt => mixA({ lx: .02 + .22 * ON(tt, 31.9 + ph, 32.4 + ph, 33.0 + ph, 33.5 + ph) + .03 * Math.sin(tt * 1.3 + ph) }, aF(.55 * ON(tt, 33.2, 33.8, 36.7, 36.8)), aU(.35 * ON(tt, 35.6, 36.0, 36.4, 36.7))) }); };
    mk(SHI, [-3.4, -.2], [-5.1, -.95], 28.6, 0); mk(PUA, [-3.4, .4], [-5.1, -.25], 28.9, .15); }

  // ---- 36.7 - 40.3  the midwives feared God (1:17): out on the road at dusk, they stop and stand reverent; then they refuse
  { const sh = (f, from, to, ph, dirTo) => { const keys = route(36.3, from).go(.55, to).wait(41).keys;
      act(f, keys, { sp: 6, show: W_(36.7, 40.3), face: (tt, p) => p.mv ? null : (faceTo([p.x, p.z], dirTo) + (ph ? .3 : -.3) * Math.sin((tt - 39.5) * 9) * ON(tt, 39.5, 39.7, 40.0, 40.3)),
        ex: tt => mixA({ lx: -.06 * ON(tt, 38.0, 38.5, 39.3, 39.8) }, aF(.5 * ON(tt, 38.0, 38.4, 39.4, 39.6)), aO(.4 * ON(tt, 37.9, 38.3, 39.2, 39.5))) }); };
    sh(SHI, [-3.2, .9], [-1.95, .95], 0, [-2.0, 1.5]); sh(PUA, [-3.4, .8], [-2.0, 1.5], 1, [-1.95, .95]); }

  // ---- 40.3 - 43.4  they let the boys live (1:17): the lamp-lit room; a mother with her newborn son, a midwife at the bed
  { const JBW = [BED[0] + .4, BED[1]], JOB = [BED[0] - .3, BED[1] + .45], BW = W_(40.3, 43.4);
    still(WIV[1], JBW, 40.3, 43.4, { face: () => HE, y: () => .22, ex: () => mixA({ s: 1, lx: -1.5 }, lyA(.5)) });
    still(SHI, JOB, 40.3, 43.4, { face: () => HN, ex: tt => { const lean = ON(tt, 40.5, 41.2, 42.2, 42.8); return mixA({ lx: .1 + .6 * lean + .04 * Math.sin(tt * 2.1) * lean }, aE(.7 * lean), aF(.5 * ON(tt, 42.9, 43.2, 43.35, 43.4))); } });
    still(PUA, [BED[0] + .32, BED[1] + .52], 40.3, 43.4, { face: () => HN, ex: tt => mixA({ lx: .05 }, aF(.5)) });
    still(HC[3], [BED[0] + .95, BED[1] + .1], 40.3, 43.4, { face: () => HW, ex: tt => mixA({ lx: .06 + .1 * ON(tt, 41.4, 42.0, 43.0, 43.4) }, aF(.55)) }); }

  // ---- 43.4 - 50.5  the king asks why (1:18); the midwives answer (1:19): they stand before him again
  { const SP = [[-5.1, -.95], [-5.1, -.25]];
    still(SHI, SP[0], 43.4, 50.5, { face: () => HW, ex: tt => mixA({ lx: .02 + .06 * Math.sin(tt * 1.1) }, aF(.5 * (1 - ON(tt, 45.6, 46.1, 47.6, 48.2))), aO(.55 * ON(tt, 45.6, 46.1, 47.6, 48.2))) });
    still(PUA, SP[1], 43.4, 50.5, { face: () => HW, ex: tt => mixA({ lx: .02 + .06 * Math.sin(tt * 1.0 + 1) }, aF(.5 * (1 - ON(tt, 48.0, 48.5, 49.6, 50.2))), aO(.5 * ON(tt, 48.0, 48.5, 49.6, 50.2))) }); }

  // ---- 50.5 - 53.9  God dealt well with the midwives and gave them families (1:20-21)
  { const F0 = [-1.9, 1.05], FW = W_(50.5, 53.9);
    const put = (f, dx, dz, ex) => { const p = [F0[0] + dx, F0[1] + dz]; still(f, p, 50.5, 53.9, { face: () => HE, ex }); };
    put(SHI, 0, -.38, tt => mixA({}, aF(.4 * (1 - ON(tt, 51.9, 52.4, 53.2, 53.6))), aU(.45 * ON(tt, 51.9, 52.4, 53.2, 53.6)))); put(PUA, 0, .38, tt => mixA({}, aF(.4 * (1 - ON(tt, 52.1, 52.6, 53.3, 53.7))), aU(.45 * ON(tt, 52.1, 52.6, 53.3, 53.7))));
    put(HC[5], -.5, -.62, () => mixA({}, aF(.35))); put(HC[6], -.5, .12, () => mixA({}, aF(.3))); put(HC[7], -.5, .72, () => mixA({ lx: .02 }, aF(.35)));
    put(WIV[0], .05, -.95, () => mixA({}, aF(.3))); put(WIV[2], .05, .98, () => mixA({}, aF(.3)));
    KID.forEach((f, k) => put(f, .5 + .06 * (k % 2), -.62 + .31 * k, tt => mixA({ lx: .02 * Math.sin(tt * 1.5 + k) }, k === 2 ? aOne(.4 * ON(tt, 52.5, 52.9, 53.3, 53.7)) : {}))); }

  // ---- 56.9 - 60.4  throw every newborn Hebrew boy into the Nile (1:22): nobody on the bank
  const CHS = [], BS = [], HM = [];
  [ben, joL, ...br, sv, pha, kg, SHI, PUA, ...HB, ...HC, ...VQ, ...WIV, ...KID, ofc, gu1, gu2].forEach(f => { if (f && f.group && !ACT.some(a => a.f === f)) f.group.visible = false; });   // a person with no part in this episode is never drawn (they stood at the origin, in the Nile)

"""

s = between(s, "  // ---- Genesis 50 (50:1-26)", "  // ---- the cave of Machpelah", NEW)

# ---- update(): the figures between the camera and a close subject, the props, the lamps and stars follow the Exodus 1 timeline
s = rep(s, "[jac, joL, joOld, ben, ...br, ...VQ, ...WIV, ...KID, ofc].forEach(f => {", "[kg, SHI, PUA, ...HB, ...HC, ...VQ, ...WIV, ...KID, ofc, gu1, gu2].forEach(f => {")
s = rep(s, "    // ---- Genesis 50\n    thr.visible = t >= 6.8 && t < 13.6;", "    // ---- Exodus 1\n    thr.visible = inCt(t);")
s = rep(s, "chestG.visible = t >= 56.6 && t < 60.2;", "chestG.visible = t < 3.6; babyB.visible = t >= 40.3 && t < 43.4;")
s = rep(s, "const lk = 1 - smooth(6.3, 6.8, t)", "const lk = ON(t, 40.0, 40.5, 43.2, 43.5)")
s = rep(s, "const so = ON(t, -1.0, 0.0, 6.0, 6.7);", "const so = Math.min(1, ON(t, 39.9, 40.4, 43.2, 43.5) + ON(t, 56.5, 57.5, 60.0, 60.6));")
s = rep(s, "{ const c0 = kp(t, CHS[0].keys), c1 = kp(t, CHS[1].keys), dk = ON(t, 13.6, 14.0, 16.2, 16.6); dust.update(t, dk * .6, [c0.x - .3, .25, c0.z]); dustR.update(t, dk * .8, [c1.x - .4, .2, c1.z]); }",
        "{ const dk = ON(t, 15.5, 16.2, 29.3, 29.8); dust.update(t, dk * .5, [6.4, .35, 2.7]); dustR.update(t, dk * .45, [6.9, .3, 3.1]); const cl = ON(t, -1.0, 0.0, 2.6, 3.5) * (.9 + .07 * Math.sin(t * 11.3) + .04 * Math.sin(t * 19.7)); cLamp.material.opacity = .5 * cl; caveL.intensity = 2.6 * cl; caveL.position.set(CHEST[0] + .2, hC(CHEST[0], CHEST[1]) + .32, CHEST[1] + .38); cLamp2.material.opacity = .6 * cl; cLamp.visible = cLamp2.visible = cl > .01; }")
i = s.index("    // ---- the bier, the chariots and the horsemen of Genesis 50"); j = s.index("    bedL.visible = true;")
s = s[:i] + s[j:]

# ---- the light and the sky over the story (0-60)
i = s.index("  const light = [Dk(0, ...DUSK)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = """  const COLD = ['#a8b0c8', '#5e5058', .92, '#e8c8a8', 2.2, [9, 2.8, -5], .45, '#e8c8a0', FD, 14];
  const light = [Dk(0, ...DAWN), Dk(2.4, ...DAWN), Dk(4.0, ...GOLD), Dk(8.5, ...GOLD), Dk(8.6, ...HAZE), Dk(15.7, ...HAZE), Dk(15.8, ...DRY), Dk(22.7, ...DRY), Dk(22.8, ...GOLD), Dk(26.0, ...GOLD), Dk(26.1, ...HAZE), Dk(29.4, ...HAZE), Dk(29.5, ...COLD), Dk(36.6, ...COLD), Dk(36.7, ...SUNSET), Dk(40.2, ...SUNSET), Dk(40.3, ...DUSK), Dk(43.3, ...DUSK), Dk(43.4, ...COLD), Dk(50.4, ...COLD), Dk(50.5, ...GOLD), Dk(53.8, ...GOLD), Dk(53.9, ...SUNSET), Dk(56.8, ...SUNSET), Dk(56.9, ...DUSK), Dk(60.3, ...DUSK), Dk(60.4, ...HAZE), Dk(90, ...HAZE)];
  const bg = [[0, ['#5a6aa8', '#f0b890']], [2.4, ['#5a6aa8', '#f0b890']], [4.0, ['#5a86c4', '#f6c890']], [8.5, ['#5a86c4', '#f6c890']], [8.6, ['#8a98b8', '#d8c8b0']], [15.7, ['#8a98b8', '#d8c8b0']], [15.8, ['#7aa0c8', '#f4d8a8']], [22.7, ['#7aa0c8', '#f4d8a8']], [22.8, ['#5a86c4', '#f6c890']], [26.0, ['#5a86c4', '#f6c890']], [26.1, ['#8a98b8', '#d8c8b0']], [29.4, ['#8a98b8', '#d8c8b0']], [29.5, ['#7a88aa', '#d0c0b0']], [36.6, ['#7a88aa', '#d0c0b0']], [36.7, ['#3a56a4', '#f08a62']], [40.2, ['#3a56a4', '#f08a62']], [40.3, ['#141e4c', '#6a4a70']], [43.3, ['#141e4c', '#6a4a70']], [43.4, ['#7a88aa', '#d0c0b0']], [50.4, ['#7a88aa', '#d0c0b0']], [50.5, ['#5a86c4', '#f6c890']], [53.8, ['#5a86c4', '#f6c890']], [53.9, ['#3a56a4', '#f08a62']], [56.8, ['#3a56a4', '#f08a62']], [56.9, ['#141e4c', '#6a4a70']], [60.3, ['#141e4c', '#6a4a70']], [60.4, ['#8a98b8', '#d8c8b0']], [90, ['#8a98b8', '#d8c8b0']], [110, ['#7a6aa8', '#f8b898']], [130, ['#8a98b8', '#d8c8b0']]];
"""
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world51.js', 'w').write(s)
print('world51.js', len(s))
