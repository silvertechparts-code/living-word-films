#!/usr/bin/env python3
# Derives g11/src/world61.js from world60.js (the same floating country: Pharaoh's court in the west, the fields, the Nile, Goshen in the south-west, the walled town in the east, the sky),
# replacing the Exodus 10 acts with the Exodus 11 acts (NRSV-CE 11): the LORD says one more blow, the Egyptians are kind and Moses is held in high regard, Moses announces the midnight (11:4-8),
# the picture of the night (the town, the hall, the handmill, the animals), the wailing, the dog that does not growl, the officials who will bow, Moses leaves in hot anger, Pharaoh's heart is hardened.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world60.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 61: Exodus 11 (NRSV-CE; the same events are 11:1-10 in the NABRE). The LORD said to Moses: one more blow, and Pharaoh will let you go, he will drive you out (11:1); the LORD made the Egyptians favorable toward the people, and Moses was held in great regard (11:3).",
 "// Moses said to Pharaoh: thus says the LORD: about midnight I will go out through Egypt; every firstborn in Egypt shall die, from the firstborn of Pharaoh who sits on his throne to the firstborn of the female slave behind the handmill, and all the firstborn of the livestock (11:4-5);",
 "// there will be a loud cry throughout Egypt, such as has never been and never will be again (11:6); but not a dog shall growl at any of the Israelites, that you may know that the LORD makes a distinction between Egypt and Israel (11:7);",
 "// all these your servants shall come down to me and bow low, saying: go out, you and all the people who follow you; and Moses went out from Pharaoh in hot anger (11:8); the LORD hardened Pharaoh's heart, and he did not let the people go (11:10).",
 "// Cinematic interpretation (Scripture gives none of these): the hall at sunset, the road and the bread, the picture of the night (the town with its lit windows, the torches, the handmill, the pen, the moon), the dog by the fire, the officials' bow, the faces. The land is still the land the locusts left bare (Ex 10:15)."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run
RUNS = [(0.0, 13.8, 'SUNSET'), (13.9, 17.4, 'DUSK'), (17.5, 46.5, 'NIGHT'), (46.6, 57.9, 'DUSK'), (58.0, 60.5, 'NIGHT')]
CL = {'SUNSET': '#e8b898', 'DUSK': '#7a7aa0', 'NIGHT': '#3a4468'}
CE = {'SUNSET': '#7a5648', 'DUSK': '#3a3a58', 'NIGHT': '#1a2040'}
BGG = {'SUNSET': ['#6a7ab8', '#f4b078'], 'DUSK': ['#1a2250', '#8a6a78'], 'NIGHT': ['#0a1030', '#2a3a6c']}
cloud_k = []; cem_k = []; light_k = []; bg_k = []
for (a, b, p) in RUNS:
    for tt in (a, round(b - .1, 2)):
        cloud_k.append((tt, "[%s, '%s']" % (tt, CL[p]))); cem_k.append((tt, "[%s, '%s']" % (tt, CE[p])))
        light_k.append((tt, "Dk(%s, ...%s)" % (tt, p))); bg_k.append((tt, "[%s, ['%s', '%s']]" % (tt, BGG[p][0], BGG[p][1])))
for k in (cloud_k, cem_k, light_k, bg_k): k.sort(key=lambda x: x[0]); assert all(k[i][0] < k[i + 1][0] for i in range(len(k) - 1)), [x[0] for x in k]
i = s.index("  const CLOUD = ["); j = s.index("  const colAt = ")
s = s[:i] + "  const CLOUD = [" + ', '.join([x[1] for x in cloud_k] + ["[60.6, '#3a4468']", "[90, '#3a4468']", "[110, '#e8b8c8']", "[130, '#d8c4a8']"]) + "];\n  const CEM = [" + ', '.join([x[1] for x in cem_k] + ["[60.6, '#1a2040']", "[90, '#1a2040']", "[110, '#7a5668']", "[130, '#6a5c4a']"]) + "];\n" + s[j:]

s = rep(s, "  // ---- Exodus 10 (10:1-29)", "  // ---- Exodus 11 (11:1-10)")
s = rep(s, "  const nightF = t => .85 * smooth(20.9, 21.5, t) * (1 - smooth(22.5, 23.2, t));   // the night of the east wind (10:13)\n  const darkF = t => smooth(37.0, 38.3, t) * (1 - smooth(44.6, 45.0, t));          // the darkness over Egypt (10:22)",
        "  const nightF = t => .55 * smooth(12.8, 14.4, t) + .45 * smooth(17.0, 18.2, t) - .45 * smooth(46.2, 47.2, t) + .45 * smooth(57.6, 58.6, t);   // sunset 0, dusk .55, night 1 (the midnight of 11:4)\n  const darkF = t => 0;")

NEW = r"""  // ---- the places (Exodus 11)
  const xMC = [-4.25, -1.1];                                                       // Moses before Pharaoh (11:4-8)
  const GF = [-3.5, 3.55];                                                         // the fire of the camp of the Israelites (Goshen, 11:7), south-west of the court
  const MILL = [3.3, 3.72], PEN = [4.45, 4.95], GIFT = [-2.92, 1.5];                // a poor yard with a handmill and a pen on the east bank (11:5); bread and water on the road (11:3)
  const GOSID = ['dog', 'distinct', 'notgo'];                                      // the shots in which the camp is seen (the tents are drawn only in these)
  const TOWNSID = ['midnight', 'wail'];                                            // the shots in which the walled town is seen
  // ---- the land is still the land the locusts left bare (10:15): the green of the ground and of the trees is turned to bare earth once, at the start (the same colours as the end of Episode 60)
  const eatW = (x, xf) => smooth(xf - .7, xf + 1.1, x);
  const gM = ca.children[0], gA = gM.geometry.attributes.color, gP = gM.geometry.attributes.position, gC0 = Float32Array.from(gA.array), gWt = new Float32Array(gA.count);
  for (let i = 0; i < gA.count; i++) gWt[i] = gP.getY(i) > .17 ? clamp((gC0[3 * i + 1] / (gC0[3 * i] + 1e-3) - 1.05) / .13) : 0;
  { const a = gA.array; for (let i = 0; i < gA.count; i++) { const k = gWt[i] * eatW(gP.getX(i), -30); a[3 * i] = gC0[3 * i] * (1 + .3 * k); a[3 * i + 1] = gC0[3 * i + 1] * (1 - .5 * k); a[3 * i + 2] = gC0[3 * i + 2] * (1 - .42 * k); } gA.needsUpdate = true; }
  for (const o of occ) { const a = o.m.geometry.attributes.color, c0 = Float32Array.from(a.array), arr = a.array; for (let i = 0; i < a.count; i++) { const w = clamp((c0[3 * i + 1] / (c0[3 * i] + 1e-3) - 1.04) / .1); arr[3 * i] = c0[3 * i] * (1 + .25 * w); arr[3 * i + 1] = c0[3 * i + 1] * (1 - .48 * w); arr[3 * i + 2] = c0[3 * i + 2] * (1 - .15 * w); } a.needsUpdate = true; }
  // ---- two torches at the portico of the great house (cinematic interpretation), lit at dusk
  const HT = [[-5.85, -1.95], [-5.85, -.05]];
  { const b = new GB(rng(6101)); for (const [x, z] of HT) { b.box('#5a3a22', [x, hC(x, z) + .3, z], [.03, .6, .03], [0, 0, 0], .01); b.box('#3a2a1c', [x, hC(x, z) + .62, z], [.09, .05, .09], [0, 0, 0], .01); } ca.add(meshOf(b)); }
  const htG = HT.map(([x, z]) => { const s = spriteGlow(x, hC(x, z) + .72, z, .34, 0xffa850, 0), s2 = spriteGlow(x, hC(x, z) + .7, z, .13, 0xfff0c0, 0); g.add(s, s2); return [s, s2]; });
  const hallL = HT.map(([x, z]) => { const l = new THREE.PointLight(0xffa050, 0, 4.4, 1.5); l.position.set(x + .12, hC(x, z) + .85, z); return l; });
  // ---- the fire of the camp
  { const bb = new GB(rng(6110)); for (let k = 0; k < 7; k++) { const an = k * .8976 + .3; bb.add(G.ico0, '#6a5e52', [Math.cos(an) * .15, .025, Math.sin(an) * .15], [.05, .04, .05], [k, an, 0], .03); }
    bb.box('#4a3220', [0, .035, 0], [.2, .03, .04], [0, .5, 0], .004); bb.box('#4a3220', [0, .035, 0], [.2, .03, .04], [0, -.6, 0], .004);
    const m = meshOf(bb); m.position.set(GF[0], hC(GF[0], GF[1]), GF[1]); ca.add(m); }
  const gfS = spriteGlow(GF[0], hC(GF[0], GF[1]) + .22, GF[1], .7, 0xff9a48, 0), gfS2 = spriteGlow(GF[0], hC(GF[0], GF[1]) + .2, GF[1], .26, 0xfff0c0, 0); g.add(gfS, gfS2);
  const goshL = new THREE.PointLight(0xffa860, 0, 6.0, 1.4); goshL.position.set(GF[0], hC(GF[0], GF[1]) + .55, GF[1]);
  // ---- the poor yard on the east bank: a low bench with a handmill (11:5), a pen with its fence, two lamps
  { const b = new GB(rng(6120)), x = MILL[0], z = MILL[1], y = hC(x, z), BH = .15;
    for (const [dx, dz] of [[-.17, -.12], [.17, -.12], [-.17, .12], [.17, .12]]) b.box('#6a4a2a', [x + dx, y + BH / 2, z + dz], [.035, BH, .035], [0, 0, 0], .004);
    b.box('#7a5a38', [x, y + BH, z], [.44, .03, .32], [0, 0, 0], .004);
    b.add(G.cyl6, '#8f8574', [x, y + BH + .015, z], [.17, .05, .17], [0, 0, 0], .008);
    b.add(G.cyl6, '#a39a88', [x, y + BH + .065, z], [.15, .04, .15], [0, 0, 0], .008);
    b.box('#6a4a2a', [x + .08, y + BH + .13, z], [.02, .08, .02], [0, 0, 0], .003);
    b.box('#d8c8a0', [x - .02, y + BH + .035, z + .22], [.14, .01, .1], [0, 0, 0], .003);
    ca.add(meshOf(b)); }
  { const b = new GB(rng(6130)), x0 = PEN[0] - .85, x1 = PEN[0] + .85, z0 = PEN[1] - .65, z1 = PEN[1] + .65;
    for (const [px, pz] of [[x0, z0], [x1, z0], [x0, z1], [x1, z1], [PEN[0], z0], [PEN[0], z1], [x0, PEN[1]], [x1, PEN[1]]]) b.box('#6a4a2a', [px, hC(px, pz) + .1, pz], [.04, .2, .04], [0, 0, 0], .004);
    const rail = (xa, za, xb, zb) => { const l = Math.hypot(xb - xa, zb - za), a = -Math.atan2(zb - za, xb - xa), xm = (xa + xb) / 2, zm = (za + zb) / 2; b.box('#7a5a38', [xm, hC(xm, zm) + .17, zm], [l, .025, .025], [0, a, 0], .003); b.box('#7a5a38', [xm, hC(xm, zm) + .09, zm], [l, .025, .025], [0, a, 0], .003); };
    rail(x0, z0, x1, z0); rail(x0, z1, x1, z1); rail(x0, z0, x0, z1); rail(x1, z0, x1, z1);
    ca.add(meshOf(b)); }
  const L1 = [MILL[0] - .35, MILL[1] + .05], L2 = [PEN[0] + .95, PEN[1] - .75];
  { const b = new GB(rng(6140)); for (const [x, z] of [L1, L2]) { b.box('#6a4a2a', [x, hC(x, z) + .14, z], [.025, .28, .025], [0, 0, 0], .003); b.add(G.cyl6, '#8a6a3a', [x, hC(x, z) + .28, z], [.06, .03, .06], [0, 0, 0], .003); } ca.add(meshOf(b)); }
  const lmS = [L1, L2].map(([x, z]) => { const s = spriteGlow(x, hC(x, z) + .33, z, .42, 0xffa850, 0), s2 = spriteGlow(x, hC(x, z) + .32, z, .13, 0xfff0c0, 0); g.add(s, s2); return [s, s2]; });
  const yardL = new THREE.PointLight(0xffa860, 0, 3.4, 1.5);
  // ---- bread and water on the road (11:3): a rug, a basket of loaves, a jar
  const giftG = new THREE.Group(); { const b = new GB(rng(6150)), x = GIFT[0], z = GIFT[1], y = hC(x, z);
    b.box('#c8452e', [x, y + .006, z], [.34, .012, .26], [0, .1, 0], .002);
    b.box('#8a6a3a', [x - .06, y + .045, z - .03], [.15, .06, .12], [0, 0, 0], .004);
    for (let k = 0; k < 3; k++) b.add(G.ico0, ['#d8a860', '#c89850', '#e0b068'][k], [x - .1 + k * .05, y + .09, z - .03 + (k % 2) * .03], [.05, .035, .04], [0, k, 0], .01);
    b.add(G.cylT, '#b87a4a', [x + .1, y, z + .02], [.06, .14, .06], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x + .1, y + .14, z + .02], [.032, .03, .032], [0, 0, 0], .005);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; giftG.add(m); giftG.visible = false; g.add(giftG); }
  // ---- the moon over the town (cinematic interpretation): a disc and a soft halo on the horizon in the direction the camera looks, only in the shots that show the sky
  const moonM = new THREE.Mesh(new THREE.CircleGeometry(3.4, 40), new THREE.MeshBasicMaterial({ color: 0xf3efdc, toneMapped: false, transparent: true, opacity: 1, depthWrite: false })); moonM.renderOrder = 6; moonM.frustumCulled = false; moonM.visible = false; g.add(moonM);
  const moonG = spriteGlow(0, 0, 0, 34, 0xa8b8e8, 0); moonG.visible = false; g.add(moonG);
  const MOOND = { midnight: 3, wail: 9, throne: 7, mill: 7, animals: 6, dog: 6, notgo: 14 };
  const exoProps = t => {
    const sid = SID, cam = CAMREF, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    fLush.visible = false; fDry.visible = true;
    giftG.visible = sid === 'kind';
    // the walled town: the lit windows come on one after the other, the torches at the gate (11:4-6)
    { const on = TOWNSID.includes(sid), wl = ON(t, 31.0, 31.4, 34.2, 34.5);
      torchL.forEach((l, i) => { l.intensity = on ? 1.7 * (fl + .05 * i) : 0; });
      torchG.forEach(([s, s2], i) => { s.material.opacity = on ? .85 * (fl + .04 * i) : 0; s2.material.opacity = on ? .9 * fl : 0; s.visible = s2.visible = on; });
      gateL.intensity = on ? 1.3 * fl : 0; gateG.material.opacity = on ? .5 * fl : 0; gateG.visible = on;
      WINS.forEach(w => { const o = on ? smooth(17.6 + 2.2 * w.ord, 18.5 + 2.2 * w.ord, t) : 0, fk = 1 - .28 * wl * (.5 + .5 * Math.sin(t * 6 + w.ph * 3)); w.s.material.opacity = .85 * o * fk * (.88 + .12 * Math.sin(t * 2.3 + w.ph)); w.s.visible = o > .01; }); }
    // the torches of the great house, the fire of the camp, the lamps of the yard
    { const k = smooth(12.6, 13.9, t); htG.forEach(([s, s2], i) => { s.material.opacity = .85 * k * (fl + .04 * i); s2.material.opacity = .9 * k * fl; s.visible = s2.visible = k > .01; }); hallL.forEach((l, i) => { l.intensity = 2.3 * k * (fl + .05 * i); }); }
    { const k = smooth(16.0, 17.2, t); gfS.material.opacity = .85 * k * fl; gfS2.material.opacity = .9 * k * fl; gfS.visible = gfS2.visible = k > .01; goshL.intensity = 2.6 * k * fl; }
    { const k = ON(t, 24.6, 25.6, 31.2, 31.6), m = sid === 'mill' ? 0 : sid === 'animals' ? 1 : -1;
      lmS.forEach(([s, s2], i) => { const o = i === m ? k : 0; s.material.opacity = .85 * o * fl; s2.material.opacity = .9 * o * fl; s.visible = s2.visible = o > .01; });
      yardL.intensity = m >= 0 ? 1.9 * k * fl : 0; if (m >= 0) { const P = m === 0 ? L1 : L2; yardL.position.set(P[0], hC(P[0], P[1]) + .42, P[1]); } }
    // the moon
    { const mk = ON(t, 16.8, 17.6, 46.2, 46.6) + ON(t, 57.8, 58.4, 60.8, 61.0), cp = cam && cam.position, on = !!cp && mk > .01 && sid in MOOND;
      moonM.visible = moonG.visible = on;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[sid], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
  };
  // ---- the people of the court: the officials and servants of Pharaoh (11:3, 11:8)
  const EGT = ['#efe6d0', '#e8dcc0', '#d8c9a8', '#f2ead6', '#e0d4b8', '#d8ccb0'], EGS = ['#a8714a', '#b98a62', '#9a6a44', '#c58c60', '#a8714a', '#b98a62'];
  const TP = EGT.map((top, j) => person(rng(5810 + j), { pants: '#efe6d0', top, skin: EGS[j], hair: '#1a1410', long: j === 2 || j === 5, sash: '#8a6a3a', seed: 5810 + j }, j === 2 || j === 5 ? .42 : .45));
  g.add(...TP.map(o => o.group));
  // ---- the animals of the pen (11:5) and the dog of the camp (11:7)
  const addAn = (s, keys, o = {}) => { g.add(s.group); SHP.push({ s, keys, i: SHP.length, sc: o.sc ?? .6, ap: 0, show: o.show || (() => true), lie: o.lie || null, hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1 }); return SHP[SHP.length - 1]; };
  const mkAn = (k, sd) => k === 'ox' ? makeOx(rng(sd)) : k === 'go' ? mkGoat(sd) : makeSheep(rng(sd));
  const PW_ = SH([25.7, 31.4]);   // the shots in which the pen is seen
  [[4.1, 4.75, 'ox', 1.2], [4.6, 4.7, 'sh', 2.4], [4.95, 5.15, 'sh', 0.4], [4.25, 5.2, 'go', 3.6], [4.7, 5.4, 'sh', 5.2], [5.05, 4.65, 'sh', 1.0]]
    .forEach(([x, z, k, hd], i) => addAn(mkAn(k, 6100 + i), [[0, x, z, 'L']], { sc: k === 'ox' ? .55 : .6, show: PW_, hd }));
  const DOG = makeQuad({ rn: rng(6160), len: .42, h: .15, w: .11, legL: .15, legW: .035, col: '#b08a58', col2: '#d8c098', neck: [.12, 1.0, .07], head: [.15, .09, .08], ears: true, legCol: '#8a6a40' });
  addAn(DOG, [[0, -3.05, 3.95, 'L']], { sc: 1.0, show: SH([37.9, 41.8], [41.4, 46.9], [57.8, 60.7]), hd: HE });

  // ================================ the acts
  // ---- Pharaoh on his throne (11:1-10), the guards with him; he does not turn away, he listens and sits still (11:8-10)
  still(pha, TH, 0, 60.7, { face: () => HE, ex: t => mixA({ lx: -.03 }, aO(.3 * ON(t, 3.9, 4.3, 6.5, 6.9)), aF(.3 * ON(t, 55.9, 56.3, 57.9, 58.2)), aP(.35 * ON(t, 49.5, 49.9, 51.5, 51.9))) });
  still(gu1, [-6.0, -1.55], 0, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-6.0, .35], 0, 60.7, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  // ---- Moses before Pharaoh: he listens to the LORD (11:1), speaks (11:4-8), leaves in hot anger (11:8)
  still(MO, xMC, [[0, 17.7], [46.5, 53.85]], 0, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .05 * ON(tt, .6, 1.4, 3.2, 3.8) + .06 * ON(tt, 51.8, 52.4, 53.4, 53.8) }, aF(.55 * ON(tt, .8, 1.5, 3.2, 3.8)), aP(.55 * ON(tt, 14.5, 14.9, 15.6, 16.0)), aO(.6 * ON(tt, 16.0, 16.4, 17.0, 17.4)), aF(.3 * ON(tt, 46.8, 47.2, 48.8, 49.2)), aO(.5 * ON(tt, 49.6, 50.0, 51.4, 51.7)), aD(.65 * ON(tt, 51.8, 52.3, 53.7, 53.9))) });
  act(MO, route(53.8, xMC).go(.62, [-2.3, -1.0]).keys, { show: W_(53.8, 58.0), sp: 6.5, ex: () => mixA({ lx: .03 }, aD(.55)) });
  // ---- the Egyptians are kind (11:3): bread and water on the road; and Moses is held in high regard
  [[TP[3], -3.38, 1.28, HE, 9.0, 9.4, 10.6], [TP[5], -3.34, 1.76, HE, 9.2, 9.6, 10.6], [HB[2], -2.52, 1.3, HW, 0, 0, 0], [WIV[1], -2.58, 1.78, HW, 0, 0, 0], [KID[1], -2.78, 1.94, HW, 0, 0, 0]]
    .forEach(([f, x, z, h, a0, a1, a2], j) => still(f, [x, z], 7.5, 10.8, { face: () => h, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + j) }, j < 2 ? aE(.8 * ON(tt, 8.0, 8.5, 10.4, 10.8)) : j === 2 ? aO(.35 * ON(tt, 8.4, 8.9, 10.2, 10.6)) : aF(.35 * ON(tt, 8.4, 8.9, 10.2, 10.6))) }));
  [[TP[0], -4.85, -1.55, HE], [TP[1], -4.85, -.62, HE], [TP[4], -3.78, -.45, HW]].forEach(([f, x, z, h], j) => still(f, [x, z], 10.5, 14.0, { face: () => h, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + j) + .2 * ON(tt, 11.0, 11.8, 13.2, 13.8) }, aF(.3 * ON(tt, 11.0, 11.6, 13.4, 13.9))) }));
  // ---- the officials who will bow to Moses and say: go out (11:8)
  [[TP[0], -4.78, -1.62], [TP[1], -4.84, -.66], [TP[4], -5.22, -1.14]].forEach(([f, x, z], j) => still(f, [x, z], 46.5, 53.9, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + j) + (.6 - .08 * j) * ON(tt, 47.4, 48.4, 49.0, 49.6) }, aF(.3 * ON(tt, 47.4, 48.2, 49.0, 49.5)), aO(.55 * ON(tt, 49.7, 50.1, 51.6, 52.0))) }));
  // ---- the picture of the night (11:5): a slave-girl at the handmill; the animals are in the pen
  still(WIV[2], [MILL[0], MILL[1] - .2], 25.6, 28.3, { face: () => 0, ex: tt => mixA({ lx: .3 + .03 * Math.sin(tt * 2.4) }, { a0x: -1.1 + .14 * Math.sin(tt * 2.4), a1x: -1.1 - .14 * Math.sin(tt * 2.4), a0z: -.05, a1z: .05 }) });
  // ---- the camp of the Israelites by its fire (11:7): they stand quiet around it; the dog is calm; a man walks past it
  { const IS = mkIsaac(rng(6001)); g.add(IS.group);
    const CP = [[IS, -4.0, 3.4], [HB[0], -4.7, 3.7], [HB[3], -4.5, 4.45], [WIV[0], -2.8, 3.0], [WIV[3], -4.2, 4.05], [KID[0], -3.55, 4.05], [KID[2], -4.3, 3.0], [KID[3], -2.65, 4.2], [HB[11], -3.1, 3.1]];
    CP.forEach(([f, x, z], j) => { const tf = faceTo([x, z], GF), th = faceTo([x, z], [-6.0, -1.0]);
      still(f, [x, z], [[37.9, 41.8], [41.4, 46.9], [57.8, 60.7]], 0, { face: tt => aLerp(tf, th, smooth(58.0, 59.0, tt) * (j % 2 ? 1 : .55)), ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1 + j) }, j % 3 === 0 ? aF(.3) : {}) }); });
    act(HB[1], route(38.4, [-2.2, 3.62]).go(.5, [-3.95, 3.62]).keys, { show: W_(38.2, 41.9), sp: 6.0, ex: () => mixA({ lx: .02 }, aD(.2)) }); }
"""
a0 = s.index("  // ---- the places (Exodus 10)"); b0 = s.index("  [ben, joL, ...br, sv, pha, ")
s = s[:a0] + NEW + s[b0:]
s = rep(s, "  [ben, joL, ...br, sv, pha, ...HB, ...VQ, ...WIV, ...KID, ofc, gu1, gu2, MO].forEach(", "  [ben, joL, ...br, sv, pha, ...HB, ...VQ, ...WIV, ...KID, ofc, gu1, gu2, MO, ...TP].forEach(")
# ---- update(): the props, the town, the camp and the lights follow the Exodus 11 timeline
s = rep(s, "    // ---- Exodus 10\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 11\n    thr.visible = inCt(t); exoProps(t);")
s = rep(s, "    townG.visible = false;", "    townG.visible = TOWNSID.includes(sid);")
s = rep(s, "    bedL.visible = true; bedL2.visible = true; caveL.visible = true; goshL.visible = true;", "    bedL.visible = true; bedL2.visible = true; caveL.visible = true; goshL.visible = true; yardL.visible = true; hallL.forEach(l => { l.visible = true; });")
s = rep(s, "pl: [prL, ...ptL, ...torchL, gateL, campL, bedL, bedL2, caveL, goshL]", "pl: [...torchL, gateL, goshL, yardL, ...hallL]")
# ---- the light presets
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...NIGHT)", "Dk(90, ...NIGHT)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#0a1030', '#2a3a6c']]", "[90, ['#0a1030', '#2a3a6c']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
# ---- the granary yard of Genesis 41 (three round silos, low wall, sacks, two heaps) is not part of Exodus 11: it is hidden, and the handmill stands where its third silo was
s = rep(s, "    ca.add(meshOf(b)); }\n  const pileM = PILES.map(", "    const granM = meshOf(b); granM.visible = false; ca.add(granM); }\n  const pileM = PILES.map(")
s = rep(s, "  pileM.forEach(m => m.scale.setScalar(1));", "  pileM.forEach(m => { m.scale.setScalar(1); m.visible = false; });")
open(S + 'world61.js', 'w').write(s)
print('world61.js', len(s))
