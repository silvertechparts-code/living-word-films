#!/usr/bin/env python3
# Derives g11/src/world53.js from world52.js (the same floating country: the river, the plateau of the east hill, the brick yard, the stars), replacing the Exodus 2 acts with the Exodus 3 acts:
# Moses and Jethro's flock on the slope of Horeb, the bush that burns without being consumed, the sandals and holy ground, the vision of the brick yard ("I have seen the misery of my people"), the night over the mountain.
S = '/home/claude/g11/src/'
s = open(S + 'world52.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---- header
L = s.split('\n'); assert L[4].startswith('// Cinematic interpretation (Scripture gives none of these): the dawn at the tent') and L[5].startswith('import'), L[4][:60]
hdr = ["// Episode 53: Exodus 3 (NRSV-CE). Moses was tending the flock of his father-in-law Jethro, priest of Midian; he led the flock beyond the wilderness and came to Horeb, the mountain of God (3:1). The angel of the LORD appeared to him in a flame of fire out of a bush; the bush was blazing, yet it was not consumed (3:2).",
 "// Moses turned aside to see (3:3). God called to him out of the bush: 'Moses, Moses!' and he said 'Here I am' (3:4). 'Come no closer! Remove the sandals from your feet, for the place on which you are standing is holy ground' (3:5). 'I am the God of your father, the God of Abraham, the God of Isaac, and the God of Jacob'; Moses hid his face, for he was afraid to look at God (3:6).",
 "// God has seen the misery of his people in Egypt, has heard their cry, and has come down to deliver them (3:7-8). 'I will send you to Pharaoh' (3:10). Moses: 'Who am I?'; 'I will be with you' (3:11-12). Moses asked what to say if Israel asked the name; 'I am who I am', and 'Thus you shall say to the Israelites, I AM has sent me to you' (3:13-14). 'The LORD, the God of your ancestors... has sent me to you: this is my name forever' (3:15).",
 "// Omitted: the land flowing with milk and honey and its peoples (3:8), the sign (3:12), the elders and the three days' journey (3:16-18), Pharaoh who will not let them go and the wonders (3:19-20), and the plunder (3:21-22).",
 "// Cinematic interpretation (Scripture gives none of these): the shape and size of the bush, the colour and height of its flames, the sparks, the slope and the stones of the mountain, the number of sheep, Moses' age and dress, the time of day and the stars, the shaft of light, the brick yard shown as a vision and the people in it. God is not drawn: only the fire and the light are shown. The vision of the yard is a picture of the words 'I have seen the misery of my people'; Scripture gives no such scene."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per shot
B = [0.0, 3.6, 7.9, 11.0, 14.5, 17.2, 21.3, 25.0, 28.4, 31.2, 34.5, 37.5, 40.5, 44.3, 48.5, 52.5, 56.5, 60.6]
RUNS = [(0.0, 3.6, 'GOLD'), (3.6, 7.9, 'SUNSET'), (7.9, 21.3, 'DUSK'), (21.3, 31.2, 'NIGHT'), (31.2, 34.5, 'SUNSET'), (34.5, 60.6, 'NIGHT')]
CL = {'GOLD': '#e8d0ac', 'SUNSET': '#e8a078', 'DUSK': '#6a5a80', 'NIGHT': '#58507a'}
CE = {'GOLD': '#6a5c4a', 'SUNSET': '#5a4444', 'DUSK': '#3a3450', 'NIGHT': '#2e2a48'}
BGG = {'GOLD': ['#5a86c4', '#f6c890'], 'SUNSET': ['#3a56a4', '#f08a62'], 'DUSK': ['#141e4c', '#6a4a70'], 'NIGHT': ['#0e1640', '#4a3a68']}
s = rep(s, "const nightF = t => Math.min(.5, .3 * ON(t, -1.0, 0.0, 2.0, 3.5) + .5 * ON(t, 52.7, 56.0, 60.0, 60.6));",
        "const nightF = t => Math.min(.5, .5 * ON(t, 8.0, 24.0, 60.0, 60.6) * (1 - .7 * ON(t, 31.1, 31.4, 34.3, 34.6)));")
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
cloud_keys = []; cem_keys = []; light_keys = []; bg_keys = []
for k, (a, b, p) in enumerate(RUNS):
    cloud_keys += ["[%s, '%s']" % (a, CL[p]), "[%s, '%s']" % (round(b - .1, 2), CL[p])]
    cem_keys += ["[%s, '%s']" % (a, CE[p]), "[%s, '%s']" % (round(b - .1, 2), CE[p])]
    light_keys += ["Dk(%s, ...%s)" % (a, p), "Dk(%s, ...%s)" % (round(b - .1, 2), p)]
    bg_keys += ["[%s, ['%s', '%s']]" % (a, BGG[p][0], BGG[p][1]), "[%s, ['%s', '%s']]" % (round(b - .1, 2), BGG[p][0], BGG[p][1])]
s = s[:i] + "  const CLOUD = [" + ', '.join(cloud_keys + ["[60.6, '#d8c4a8']", "[90, '#d8c4a8']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join(cem_keys + ["[60.6, '#6a5c4a']", "[90, '#6a5c4a']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

NEW = r"""  // ---- Exodus 3 (3:1-15)
  const HIDEQ = [];   // no shot of this episode hides a figure standing between the camera and the subject
  const faceTo = (p, c) => headZ(c[0] - p[0], c[1] - p[1]);
  const ringAt = (c, R, th) => [c[0] + R * Math.cos(th * Math.PI / 180), c[1] + R * Math.sin(th * Math.PI / 180)];
  const BUSH = [12.15, 5.3], BYG = hC(BUSH[0], BUSH[1]), MP = [11.25, 5.3];
  const inCt = () => false;
  const camHide = () => false;
  tentObjs.forEach(o => { o.dead = true; o.s = o.s || .8; });   // the tents of Goshen are not at Horeb

  // ---- Jethro's flock, led up the slope to the plateau
  const SHP = [];
  for (let i = 0; i < 8; i++) { const sh = makeSheep(rng(700 + i)); sh.group.scale.setScalar(.6); g.add(sh.group);
    const p0 = [7.0 + .5 * (i % 4) + .12 * Math.sin(i * 2.1), 4.1 + .55 * Math.floor(i / 4) + .2 * (i % 3)], p1 = [9.2 + .42 * (i % 4), 6.1 + .42 * Math.floor(i / 4) + .15 * (i % 2)];
    const r = route(0, p0).go(.34 + .02 * (i % 3), p1);
    for (let k = 0; k < 10; k++) { const a = i * 1.7 + k * 2.1; r.go(.07, [p1[0] + .22 * Math.cos(a), p1[1] + .18 * Math.sin(a)]); r.wait(r.keys[r.keys.length - 1][0] + 3.5 + (i % 3)); }
    SHP.push({ s: sh, keys: r.keys, i, sc: .6, ap: 0, show: () => true }); }

  // ---- the people: Moses, an old shepherd (he is eighty when he speaks to Pharaoh, 7:7), the Hebrews of the brick yard seen in the vision
  const MO = person(rng(5601), { pants: '#d8ccb0', top: '#8a6a4a', skin: '#b8855a', hair: '#8e8a80', beard: '#a8a49a', cloth: '#d8cba8', mantle: '#7a5a3a', sash: '#4a3a24', seed: 5601 }, .47);
  g.add(MO.group);
  const mkStaff = () => { const b = new GB(rng(5410)); b.box('#6b4a2c', [0, .52, 0], [.035, 1.05, .035], [0, 0, 0], .02); const m = new THREE.Mesh(b.build(), lam); m.position.set(.3, 0, .1); return m; };
  [MO, VQ[3], ofc].forEach(f => f.group.add(mkStaff()));
  const TOPS = ['#8a6a4a', '#6a7a5a', '#a07850', '#7a6a8a', '#8a5a4a', '#5a7a8a', '#9a8a5a', '#7a5a3a', '#a8564a', '#4a7a8a', '#8a6a9a', '#b8944a'], SK = ['#c58c60', '#b98a62', '#a8714a', '#c58c60', '#9a6a44'];
  const mkHeb = (sd, i, w) => person(rng(sd), { pants: w ? '#e8dcc0' : (i % 2 ? '#d8ccb0' : '#e0d4b8'), top: TOPS[i % TOPS.length], skin: SK[(i + 2) % SK.length], hair: '#241610', long: w, beard: !w && i % 3 === 0 ? '#2a1a10' : null, cloth: (w || i % 5 === 0) ? ['#efe6d0', '#d8c9a8', '#e8dcc0'][i % 3] : undefined, sash: '#6a4a2a', seed: sd }, w ? .4 : .41 + .015 * (i % 3));
  const HB = []; for (let i = 0; i < 11; i++) HB.push(mkHeb(5200 + i, i, i >= 9));
  g.add(...HB.map(o => o.group));
  const mkLoad = sd => { const b = new GB(rng(sd)); b.box('#c4925f', [0, 0, 0], [.3, .1, .2], [0, 0, 0], .01); b.box('#b8854f', [0, .09, 0], [.27, .08, .18], [0, .1, 0], .01); const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(0, .9, .4); m.visible = false; return m; };

  // ---- the bush: dry thorny stems with green leaves (it is not consumed), the flames, the glow, the sparks
  { const b = new GB(rng(5801)), rr = rng(5802);
    for (let k = 0; k < 46; k++) { const a = rr() * TAU, d = rr() * .16, tl = .25 + rr() * .55, h = .38 + rr() * .42, x0 = BUSH[0] + d * Math.cos(a), z0 = BUSH[1] + d * Math.sin(a);
      const dx = Math.sin(tl) * Math.cos(a), dz = Math.sin(tl) * Math.sin(a), dy = Math.cos(tl);
      b.add(G.cone5, pk(rr, ['#6a5236', '#5a4630', '#7a6040', '#4e3c28']), [x0, BYG - .02, z0], [.03, h, .03], [tl * Math.sin(a), 0, -tl * Math.cos(a)], .02);
      if (rr() < .85) b.add(G.ico0, pk(rr, ['#6e7e3c', '#7c8c46', '#5e7034', '#86924e']), [x0 + dx * h, BYG + dy * h, z0 + dz * h], [.05 + rr() * .05, .04 + rr() * .04, .05 + rr() * .05], [rr() * 3, rr() * 3, 0], .02); }
    for (let k = 0; k < 12; k++) { const a = rr() * TAU, d = .08 + rr() * .2; b.add(G.ico0, pk(rr, ['#6e7e3c', '#7c8c46', '#5e7034', '#86924e']), [BUSH[0] + d * Math.cos(a), BYG + .12 + rr() * .2, BUSH[1] + d * Math.sin(a)], [.08 + rr() * .06, .06 + rr() * .04, .08 + rr() * .06], [rr() * 3, rr() * 3, 0], .02); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; g.add(m); }
  const flameMat = (col, op) => new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, toneMapped: false, depthWrite: false });
  const FL = [];
  { const rr = rng(5810);
    for (let k = 0; k < 16; k++) { const lay = k < 7 ? 0 : k < 12 ? 1 : 2, a = rr() * TAU, d = Math.sqrt(rr()) * [.26, .17, .08][lay], h = [.5, .4, .26][lay] * (.75 + .5 * rr()), r = [.08, .062, .042][lay] * (.8 + .4 * rr());
      const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, 7), flameMat([0xff6a1a, 0xffa030, 0xfff0a0][lay], [.62, .75, .9][lay])); m.visible = false; g.add(m);
      FL.push({ m, h, bx: BUSH[0] + d * Math.cos(a), bz: BUSH[1] + d * Math.sin(a), by: BYG + .2 + .18 * rr(), ph: rr() * TAU }); } }
  const bushH1 = spriteGlow(BUSH[0], BYG + .45, BUSH[1], 2.2, 0xff8a30, 0), bushH2 = spriteGlow(BUSH[0], BYG + .5, BUSH[1], .8, 0xffd890, 0); g.add(bushH1, bushH2);
  const EMB = [];
  { const rr = rng(5820); for (let k = 0; k < 22; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.018, .018, .018), new THREE.MeshBasicMaterial({ color: 0xffc860, transparent: true, opacity: .9, toneMapped: false, depthWrite: false })); m.visible = false; g.add(m); EMB.push({ m, ph: rr(), ax: rr() * TAU, r: .05 + .15 * rr(), sp: .22 + .2 * rr() }); } }
  const holyS = shaft(8, .2, 1.0, [1, .86, .52], .9, .08); holyS.position.set(BUSH[0], BYG - .05, BUSH[1]); holyS.visible = false; g.add(holyS);
  // the sandals Moses takes off (3:5)
  const sandals = new THREE.Group(); { const b = new GB(rng(5830));
    for (const [dx, dz, ry] of [[0, 0, .3], [.1, .13, -.2]]) { b.box('#7a5a38', [dx, .008, dz], [.07, .014, .17], [0, ry, 0], .002); b.box('#5a4028', [dx, .018, dz - .03], [.075, .006, .02], [0, ry, 0], .001); b.box('#5a4028', [dx, .018, dz + .04], [.075, .006, .02], [0, ry, 0], .001); }
    sandals.add(new THREE.Mesh(b.build(), lam)); sandals.position.set(MP[0] - .22, hC(MP[0] - .22, MP[1] + .12), MP[1] + .12); sandals.visible = false; g.add(sandals); }
  // the rocks of the mountain behind the bush
  { const b = new GB(rng(5840)), rr = rng(5841);
    for (const [x, z, sx, sy, sz] of [[13.0, 4.0, .7, .55, .5], [13.5, 4.9, .9, .9, .7], [13.6, 6.0, .8, .7, .6], [13.0, 6.9, .7, .5, .6], [12.2, 7.4, .6, .4, .5], [12.6, 3.6, .5, .4, .4]]) { const y = hC(x, z);
      b.add(G.ico0, pk(rr, ['#9a8a70', '#a89878', '#8a7a62', '#b0a082']), [x, y + sy * .32, z], [sx, sy, sz], [rr(), rr() * 3, rr()], .03); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; g.add(m); }

  // ---- the brick yard of the vision (the work of the Hebrews in Egypt, Exodus 1:11-14): rows of bricks, the unfinished wall, the mud pit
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
  const YARD = t => (t >= 30.9 && t < 33.0) || (t >= 34.6 && t < 44.3), CRY = W_(33.0, 34.6);
  const cyc = (t0, t1, pts, v, wait) => { const r = route(t0, pts[0]), carry = []; let i = 0; while (r.keys[r.keys.length - 1][0] < t1 && i < 60) { i++; const a = r.keys[r.keys.length - 1][0]; const q = pts[i % pts.length]; r.go(v, q); if (i % pts.length === 1) carry.push([a, r.keys[r.keys.length - 1][0]]); r.wait(r.keys[r.keys.length - 1][0] + wait); } return { keys: r.keys, carry }; };

  // ---- the props follow the clock
  const exoProps = t => {
    const ig = smooth(8.0, 9.3, t), fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    FL.forEach(o => { const sc = Math.max(.001, ig * (1 + .2 * Math.sin(t * 8.3 + o.ph) + .1 * Math.sin(t * 17.1 + o.ph * 1.7)));
      o.m.visible = ig > .01; o.m.scale.set(1 + .12 * Math.sin(t * 11 + o.ph * 2.3), sc, 1 + .12 * Math.cos(t * 9.7 + o.ph));
      o.m.position.set(o.bx + .015 * Math.sin(t * 5 + o.ph), o.by + o.h * .5 * sc, o.bz + .015 * Math.cos(t * 4.6 + o.ph)); o.m.rotation.z = .1 * Math.sin(t * 3.1 + o.ph); o.m.rotation.x = .1 * Math.cos(t * 2.7 + o.ph * 1.3); });
    bushH1.material.opacity = .5 * ig * fl; bushH2.material.opacity = .6 * ig * fl; bushH1.visible = bushH2.visible = ig > .01;
    EMB.forEach(o => { const u = (t * o.sp + o.ph) % 1; o.m.visible = ig > .3; o.m.position.set(BUSH[0] + o.r * Math.cos(o.ax + u * 3) + .1 * u * Math.sin(t + o.ph * 9), BYG + .5 + u * 1.3, BUSH[1] + o.r * Math.sin(o.ax + u * 3)); o.m.scale.setScalar(Math.max(.01, 1 - u)); o.m.material.opacity = .9 * (1 - u) * ig; });
    caveL.position.set(BUSH[0] - .15, BYG + .7, BUSH[1]); caveL.distance = 6; caveL.intensity = 3.0 * ig * fl;
    const hs = .6 * ON(t, 23.0, 24.4, 60.0, 60.6) * (.92 + .08 * Math.sin(t * 1.3)); holyS.material.opacity = hs; holyS.visible = hs > .01;
    sandals.visible = t >= 23.6;
  };

  // ---- 0 - 7.9  Moses leads Jethro's flock up the slope and comes to Horeb, the mountain of God (3:1); from 8.0 the bush burns (3:2)
  const MOk = route(0, [8.0, 4.55]).go(.45, [10.3, 5.4]).wait(14.5).go(.4, MP).wait(61).keys;
  act(MO, MOk, { sp: 7, show: () => true,
    face: (tt, p) => p.mv ? null : (tt < 7.9 ? HE : tt < 37.4 ? faceTo([p.x, p.z], BUSH) + 2.5 * ON(tt, 28.4, 28.9, 30.9, 31.4) : aLerp(faceTo([p.x, p.z], BUSH), HW, ON(tt, 37.4, 38.0, 40.2, 40.9))),
    y: tt => -.15 * smooth(21.8, 22.5, tt) * (1 - smooth(33.6, 34.6, tt)),
    ex: tt => { const kn = smooth(21.8, 22.5, tt) * (1 - smooth(33.6, 34.6, tt)), hid = ON(tt, 28.5, 28.9, 30.9, 31.4);
      return mixA({ lx: .03 + .32 * kn + .02 * Math.sin(tt * 1.2) }, aOne(.5 * ON(tt, 8.6, 9.2, 13.8, 14.4)), aO(.7 * ON(tt, 19.0, 19.4, 20.4, 20.9)), aD(.95 * ON(tt, 22.0, 22.5, 23.4, 23.9)), aF(.6 * ON(tt, 23.9, 24.4, 28.2, 28.6)),
        { a1x: -2.2 * hid, a1z: -.6 * hid, a0x: -.5 * hid }, aF(.5 * ON(tt, 31.5, 32.0, 36.6, 37.2)), aO(.8 * ON(tt, 40.6, 41.0, 41.5, 42.0)), aE(.5 * ON(tt, 41.6, 42.0, 43.4, 43.9)), aOne(.7 * ON(tt, 44.6, 45.0, 47.2, 47.7)), aF(.4 * ON(tt, 48.6, 49.0, 52.0, 52.5)), aO(.5 * ON(tt, 56.6, 57.2, 60.0, 60.6))); } });

  // ---- 30.9 - 44.3  the vision of the brick yard: the people at work (3:7), their cry (3:7), the overseer; Moses sees none of it (the yard is a picture of God's words)
  const LDS = [];
  for (let k = 0; k < 6; k++) { const f = HB[k], ld = mkLoad(5430 + k); f.group.add(ld); LDS.push(ld);
    const c = cyc(30.0 + .5 * (k % 5), 46, [[RW1[0] - .5 + .12 * k, RW1[1] + .5], [WLL[0] + .3 + .35 * (k % 4), WLL[1] - .55], [PIT[0] - .6 + .1 * (k % 3), PIT[1] - .45]], .5 + .03 * (k % 3), .45);
    act(f, c.keys, { sp: 7, show: YARD, ex: tt => { const ldd = c.carry.some(([a, b]) => tt >= a && tt < b); ld.visible = ldd; return ldd ? mixA({ lx: .1 }, aE(.95)) : mixA({ lx: .08 }, aF(.1)); } }); }
  for (let k = 0; k < 3; k++) { const f = HB[6 + k], p = ringAt(PIT, .62, 20 + 120 * k); still(f, p, 30.9, 44.3, { show: YARD, face: () => faceTo(p, PIT), ex: tt => mixA({ lx: .66 + .12 * Math.sin(tt * 2.2 + k * 1.9) }, aD(1.0)) }); }
  for (let k = 0; k < 2; k++) { const f = HB[9 + k], p = [WLL[0] + .7 + 1.2 * k, WLL[1] + .3]; still(f, p, 30.9, 44.3, { show: YARD, face: () => HN, ex: tt => mixA({ lx: .4 + .1 * Math.sin(tt * 1.9 + k * 2) }, aE(.8)) }); }
  still(VQ[3], [7.4, 4.0], 30.9, 44.3, { show: t => t >= 30.9 && t < 44.3, face: () => faceTo([7.4, 4.0], [6.3, 3.3]), ex: tt => mixA({ lx: .02 }, aP(.8 * ON(tt, 31.6, 32.0, 32.8, 33.2))) });
  still(ofc, [4.9, 4.3], 30.9, 44.3, { show: t => t >= 30.9 && t < 44.3, face: () => faceTo([4.9, 4.3], [6.0, 3.3]), ex: tt => mixA({ lx: .02 }, aOne(.5 * ON(tt, 32.0, 32.4, 32.8, 33.0))) });
  // 33.0 - 34.6  and heard their cry: the workers stand with raised hands
  { const RS = HB.slice(0, 11);
    RS.forEach((f, k) => { const row = k % 3, col = Math.floor(k / 3), p = [5.35 + .45 * col + .12 * (row % 2), 2.55 + .42 * row]; still(f, p, 33.0, 34.6, { show: CRY, face: () => HE + .15 * (row - 1), ex: tt => { LDS.forEach(l => { l.visible = false; }); return mixA({ lx: -.03 }, aU(.95 * ON(tt, 33.1 + .05 * k, 33.5 + .05 * k, 34.3, 34.6))); } }); }); }

  [ben, joL, ...br, sv, pha, ...HB, ...VQ, ...WIV, ...KID, ofc, gu1, gu2, MO].forEach(f => { if (f && f.group && !ACT.some(a => a.f === f)) f.group.visible = false; });   // a person with no part in this episode is never drawn

"""
s = rep(s, "tentObjs.forEach(o => { const k = o.ap ? Math.max(.001, smooth(o.ap, o.ap + 1.0, t)) : 1; o.m.scale.setScalar(k); const hd = o.dead || (SID !== 'godheard' && camHide(camera, o.m.position.x, o.m.position.y + .55 * (o.s || .8), o.m.position.z, .75 * (o.s || .8))); o.m.visible = k > .01 && !hd; });",
        "tentObjs.forEach(o => { o.m.visible = false; });")
s = between(s, "  // ---- Exodus 2 (2:1-25)", "  // ---- the cave of Machpelah", NEW)

# ---- update(): the props and the lights follow the Exodus 3 timeline
s = rep(s, "[kg, ...HB, ...HC, ...VQ, ...WIV, ...KID, ofc, gu1, gu2].forEach(f => {", "[...HB, ...VQ, ofc].forEach(f => {")
s = rep(s, "    // ---- Exodus 2\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 3\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "caveG.visible = sid === 'cave'; caveL.intensity = sid === 'cave' ? 2.6 : 0;", "caveG.visible = false;")
s = rep(s, "const so = ON(t, 55.0, 56.6, 60.0, 60.6);", "const so = ON(t, 20.0, 27.0, 60.0, 60.6) * (1 - ON(t, 31.1, 31.4, 34.3, 34.6));")
s = rep(s, "{ const dk = ON(t, 34.9, 35.6, 53.4, 54.0); dust.update(", "{ const dk = ON(t, 30.9, 31.6, 44.0, 44.3); dust.update(")

# ---- the light and the sky over the story (0-60.6), one preset per shot
i = s.index("  const light = [Dk(0.0, ...DAWN)"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join(light_keys + ["Dk(60.6, ...HAZE)", "Dk(90, ...HAZE)"]) + "];\n"
            "  const bg = [" + ', '.join(bg_keys + ["[60.6, ['#8a98b8', '#d8c8b0']]", "[90, ['#8a98b8', '#d8c8b0']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
open(S + 'world53.js', 'w').write(s)
print('world53.js', len(s))
