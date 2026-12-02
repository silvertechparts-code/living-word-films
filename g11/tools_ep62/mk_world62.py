#!/usr/bin/env python3
# Derives g11/src/world62.js from world61.js (the same floating country: Pharaoh's court in the west, the fields, the Nile, Goshen in the south-west, the walled town in the east, the sky),
# replacing the Exodus 11 acts with the Exodus 12 acts (NRSV-CE 12): the month that begins the year (12:1-2), the lamb of the household chosen on the tenth day and kept to the fourteenth (12:3-6),
# slaughtered at twilight, its blood on the two doorposts and the lintel (12:7), the meal eaten that night, roasted, with unleavened bread and bitter herbs, loins girded, sandals on, staff in hand (12:8-11),
# the LORD passes through Egypt that night and passes over the houses with the blood (12:12-13), Moses calls the elders, the people bow low and do as commanded (12:21-28), midnight, the firstborn struck down,
# a loud cry in Egypt, no house without its dead (12:29-30), Pharaoh calls Moses and Aaron by night: go, take your flocks and your herds too (12:31-32), they set out from Rameses for Succoth, about six hundred thousand men on foot,
# besides children, and a mixed crowd, and flocks and herds (12:37-38). Cinematic interpretation (Scripture gives none of these): the shape and the number of the houses, the lane, the lamp, the family around the table, the moon, the lit windows of the town, the column.
import os
S = '/home/claude/g11/src/'
s = open(S + 'world61.js').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

# ---- header
L = s.split('\n'); assert L[5].startswith('import'), L[5][:60]
hdr = ["// Episode 62: Exodus 12 (NRSV-CE; the same events are 12:1-51 in the NABRE). The LORD said to Moses and Aaron in the land of Egypt: this month shall be for you the beginning of months (12:1-2); on the tenth day every household takes a lamb, without blemish, and keeps it until the fourteenth day, when the whole assembly slaughters it at twilight (12:3-6);",
 "// they take some of the blood and put it on the two doorposts and the lintel of the houses in which they eat it (12:7); they eat the flesh that night, roasted, with unleavened bread and bitter herbs, loins girded, sandals on the feet, staff in hand, in haste: it is the passover of the LORD (12:8-11);",
 "// the LORD will pass through the land of Egypt that night; when he sees the blood he will pass over you (12:12-13); Moses called all the elders, the people bowed down and worshiped, and did as the LORD had commanded (12:21-28); at midnight the LORD struck down all the firstborn in Egypt, and there was a loud cry, for there was not a house without its dead (12:29-30);",
 "// Pharaoh summoned Moses and Aaron by night: rise up, go, and take your flocks and your herds, as you said (12:31-32); the Israelites journeyed from Rameses to Succoth, about six hundred thousand men on foot, besides children, and a mixed crowd went up with them, and very many livestock (12:37-38).",
 "// Cinematic interpretation (Scripture gives none of these): the five houses and the lane of Goshen, the cut-away of the family's house, the lamp, the staffs and bundles, the crescent and the full moon, the lit windows of the town, the column on the road. The land is still the land the locusts left bare (Ex 10:15). The deaths are told, never shown."]
s = '\n'.join(hdr + L[5:])

# ---- the light of the sea and the sky, one preset per run (the changes fall on the cuts)
RUNS = [(0.0, 7.5, 'SUNSET'), (7.5, 14.0, 'DUSK'), (14.0, 60.6, 'NIGHT')]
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

s = rep(s, "  // ---- Exodus 11 (11:1-10)", "  // ---- Exodus 12 (12:1-51)")
s = rep(s, "  const nightF = t => .55 * smooth(12.8, 14.4, t) + .45 * smooth(17.0, 18.2, t) - .45 * smooth(46.2, 47.2, t) + .45 * smooth(57.6, 58.6, t);   // sunset 0, dusk .55, night 1 (the midnight of 11:4)\n  const darkF = t => 0;",
        "  const nightF = t => .5 * smooth(7.35, 7.65, t) + .5 * smooth(13.85, 14.15, t);   // sunset 0, dusk .5, night 1 (the night of 12:12)\n  const darkF = t => 0;")

NEW = r"""  // ---- the places (Exodus 12)
  const GOSID = [];                                                                // (no tents: the people of Goshen live in houses)
  const TOWNSID = ['midnight', 'struck', 'wail'];                                  // the shots in which the walled town of Egypt is seen
  const HEROIN = ['table', 'dressed', 'faces'];                                    // the shots in which the roof and the front wall of the family's house are lifted away (a cut-away)
  const HIDEA = [], HIDEB = ['lamb', 'lane', 'bowl', 'mark', 'dressed', 'faces', 'passover', 'elders', 'bowed', 'stayed'];                       // the shots in which a row of houses is not drawn, so that it does not stand in front of the lens (A: the north row, doors to the south; B: the south row, doors to the north)
  // ---- the land is still the land the locusts left bare (10:15): the green of the ground and of the trees is turned to bare earth once, at the start (the same colours as the end of Episode 60)
  const eatW = (x, xf) => smooth(xf - .7, xf + 1.1, x);
  const gM = ca.children[0], gA = gM.geometry.attributes.color, gP = gM.geometry.attributes.position, gC0 = Float32Array.from(gA.array), gWt = new Float32Array(gA.count);
  for (let i = 0; i < gA.count; i++) gWt[i] = gP.getY(i) > .17 ? clamp((gC0[3 * i + 1] / (gC0[3 * i] + 1e-3) - 1.05) / .13) : 0;
  { const a = gA.array; for (let i = 0; i < gA.count; i++) { const k = gWt[i] * eatW(gP.getX(i), -30); a[3 * i] = gC0[3 * i] * (1 + .3 * k); a[3 * i + 1] = gC0[3 * i + 1] * (1 - .5 * k); a[3 * i + 2] = gC0[3 * i + 2] * (1 - .42 * k); } gA.needsUpdate = true; }
  for (const o of occ) { const a = o.m.geometry.attributes.color, c0 = Float32Array.from(a.array), arr = a.array; for (let i = 0; i < a.count; i++) { const w = clamp((c0[3 * i + 1] / (c0[3 * i] + 1e-3) - 1.04) / .1); arr[3 * i] = c0[3 * i] * (1 + .25 * w); arr[3 * i + 1] = c0[3 * i + 1] * (1 - .48 * w); arr[3 * i + 2] = c0[3 * i + 2] * (1 - .15 * w); } a.needsUpdate = true; }
  // ---- two torches at the portico of the great house (cinematic interpretation), lit at night
  const HT = [[-5.85, -1.95], [-5.85, -.05]];
  { const b = new GB(rng(6101)); for (const [x, z] of HT) { b.box('#5a3a22', [x, hC(x, z) + .3, z], [.03, .6, .03], [0, 0, 0], .01); b.box('#3a2a1c', [x, hC(x, z) + .62, z], [.09, .05, .09], [0, 0, 0], .01); } ca.add(meshOf(b)); }
  const htG = HT.map(([x, z]) => { const s = spriteGlow(x, hC(x, z) + .72, z, .34, 0xffa850, 0), s2 = spriteGlow(x, hC(x, z) + .7, z, .13, 0xfff0c0, 0); g.add(s, s2); return [s, s2]; });
  const hallL = HT.map(([x, z]) => { const l = new THREE.PointLight(0xffa050, 0, 4.4, 1.5); l.position.set(x + .12, hC(x, z) + .85, z); return l; });
  // ---- Goshen: five small houses of mud brick on a lane (cinematic interpretation). The north row has its doors to the south, the south row has its doors to the north; the lane lies between them.
  const HS = [
    { p: [-4.4, 3.0], w: 2.0, d: 1.3, h: .78, side: 'S', wc: '#c0a070' },        // the house of the family of the table (the hero house)
    { p: [-6.5, 3.05], w: 1.5, d: 1.1, h: .7, side: 'S', wc: '#b89868' },
    { p: [-2.4, 3.15], w: 1.4, d: 1.1, h: .68, side: 'S', wc: '#c4a678' },
    { p: [-5.5, 5.6], w: 1.5, d: 1.1, h: .7, side: 'N', wc: '#b49464' },
    { p: [-3.3, 5.7], w: 1.5, d: 1.1, h: .72, side: 'N', wc: '#bc9c6c' }];
  const DW = .4, DH = .6, TW = .09;
  const markMat = new THREE.MeshLambertMaterial({ color: 0x9a2218, emissive: 0x3a0c08 });
  const HOUSES = HS.map((o, k) => {
    const [hx, hz] = o.p, y0 = hC(hx, hz), W = o.w, D = o.d, H = o.h, rn = rng(6200 + k), sg = o.side === 'N' ? -1 : 1;
    const grp = new THREE.Group(); grp.position.set(hx, y0, hz); grp.rotation.y = o.side === 'N' ? Math.PI : 0; ca.add(grp);
    const bs = new GB(rn);
    bs.box(o.wc, [0, (H - .12) / 2, -D / 2 + TW / 2], [W, H + .12, TW], [0, 0, 0], .012);
    bs.box(o.wc, [-W / 2 + TW / 2, (H - .12) / 2, 0], [TW, H + .12, D], [0, 0, 0], .012);
    bs.box(o.wc, [W / 2 - TW / 2, (H - .12) / 2, 0], [TW, H + .12, D], [0, 0, 0], .012);
    bs.box('#8a6a44', [0, -.04, 0], [W - .02, .05, D - .02], [0, 0, 0], .008);
    bs.box('#a8845a', [0, .03, -D / 2 - .01], [W + .02, .07, .03], [0, 0, 0], .004);
    grp.add(meshOf(bs));
    const bf = new GB(rn), fw = (W - DW) / 2;
    bf.box(o.wc, [-(DW / 2 + fw / 2), (H - .12) / 2, D / 2 - TW / 2], [fw, H + .12, TW], [0, 0, 0], .012);
    bf.box(o.wc, [(DW / 2 + fw / 2), (H - .12) / 2, D / 2 - TW / 2], [fw, H + .12, TW], [0, 0, 0], .012);
    bf.box(o.wc, [0, (DH + H) / 2, D / 2 - TW / 2], [DW, H - DH, TW], [0, 0, 0], .012);
    for (const q of [-1, 1]) bf.box('#5a3a22', [q * (DW / 2 - .02), DH / 2, D / 2 - TW / 2 + .004], [.05, DH, TW + .016], [0, 0, 0], .004);
    bf.box('#5a3a22', [0, DH + .03, D / 2 - TW / 2 + .004], [DW + .08, .06, TW + .016], [0, 0, 0], .004);
    bf.box('#a8946a', [0, -.02, D / 2 + .1], [DW + .16, .04, .2], [0, 0, 0], .006);
    bf.box('#a8845a', [0, .03, D / 2 + .005], [W + .02, .07, .03], [0, 0, 0], .004);
    const front = meshOf(bf); grp.add(front);
    const br = new GB(rn);
    br.box('#a07e54', [0, H + .04, 0], [W + .16, .09, D + .16], [0, 0, 0], .014);
    br.box('#b08a5c', [0, H + .1, D / 2 + .06], [W + .16, .05, .04], [0, 0, 0], .004); br.box('#b08a5c', [0, H + .1, -D / 2 - .06], [W + .16, .05, .04], [0, 0, 0], .004);
    br.box('#b08a5c', [W / 2 + .06, H + .1, 0], [.04, .05, D + .16], [0, 0, 0], .004); br.box('#b08a5c', [-W / 2 - .06, H + .1, 0], [.04, .05, D + .16], [0, 0, 0], .004);
    for (let q = 0; q < 5; q++) br.add(G.cyl6, '#5a3a22', [-W / 2 + .15 + q * (W - .3) / 4, H - .035, D / 2 + .04], [.022, .12, .022], [Math.PI / 2, 0, 0], .002);
    const roof = meshOf(br); grp.add(roof);
    const door = new THREE.Group(); door.position.set(-DW / 2 + .03, 0, D / 2 - TW / 2); grp.add(door);
    { const bd = new GB(rn); bd.box('#6a4a2c', [(DW - .06) / 2, DH / 2 - .01, 0], [DW - .06, DH - .03, .03], [0, 0, 0], .006); bd.box('#4a3220', [(DW - .06) / 2, DH * .3, .02], [DW - .06, .03, .012], [0, 0, 0], .002); bd.box('#4a3220', [(DW - .06) / 2, DH * .72, .02], [DW - .06, .03, .012], [0, 0, 0], .002); door.add(meshOf(bd)); }
    const mkPost = () => { const gm = new THREE.BoxGeometry(.06, DH - .06, .014); gm.translate(0, -(DH - .06) / 2, 0); return new THREE.Mesh(gm, markMat); };
    const mL = mkPost(), mR = mkPost(), mT = new THREE.Mesh(new THREE.BoxGeometry(DW + .1, .065, .014), markMat);
    mL.position.set(-(DW / 2 - .02), DH - .02, D / 2 + .02); mR.position.set(DW / 2 - .02, DH - .02, D / 2 + .02); mT.position.set(0, DH + .03, D / 2 + .02);
    grp.add(mL, mR, mT);
    const dgl = spriteGlow(hx, y0 + .28, hz + sg * (D / 2 + .1), k === 0 ? .8 : .6, 0xffa850, 0); g.add(dgl);
    return { grp, front, roof, door, mL, mR, mT, dgl, k, sg };
  });
  // ---- the hero house: the table, the meal, the lamp, the staffs and the bundles by the wall (12:8-11)
  const HHX = HS[0].p[0], HHZ = HS[0].p[1], HHY = hC(HHX, HHZ);
  const mealG = new THREE.Group(), roastG = new THREE.Group(), packG = new THREE.Group();
  { const b = new GB(rng(6240)), ty = HHY + .2;
    for (const [dx, dz] of [[-.32, -.12], [.32, -.12], [-.32, .12], [.32, .12]]) b.box('#5a3a22', [HHX + dx, HHY + .1, HHZ + dz], [.035, .2, .035], [0, 0, 0], .003);
    b.box('#7a5a38', [HHX, ty + .015, HHZ], [.8, .03, .36], [0, 0, 0], .004);
    b.box('#c8452e', [HHX + .02, ty + .033, HHZ + .02], [.5, .006, .2], [0, 0, 0], .002);
    for (let q = 0; q < 3; q++) b.add(G.cyl6, '#e6d2a0', [HHX - .24, ty + .045 + q * .014, HHZ + .06], [.075, .01, .075], [0, q, 0], .004);
    b.add(G.cyl6, '#e0cc9c', [HHX + .26, ty + .045, HHZ + .02], [.07, .01, .07], [0, 1, 0], .004);
    b.add(G.cyl6, '#8a6a3a', [HHX + .02, ty + .042, HHZ + .09], [.085, .012, .085], [0, 0, 0], .003);
    for (let q = 0; q < 7; q++) b.add(G.ico0, ['#5f7f3a', '#6a8a42', '#527232'][q % 3], [HHX + .02 + Math.cos(q * 1.1) * .035, ty + .06 + (q % 2) * .01, HHZ + .09 + Math.sin(q * 1.1) * .03], [.026, .016, .02], [0, q, 0], .003);
    for (const [dx, dz] of [[-.05, -.12], [.1, -.13], [.24, -.1]]) { b.add(G.cylT, '#a8683c', [HHX + dx, ty + .03, HHZ + dz], [.03, .045, .03], [0, 0, 0], .003); }
    b.add(G.cylT, '#8a5a34', [HHX - .1, ty + .03, HHZ - .1], [.026, .04, .026], [0, 0, 0], .003);
    b.add(G.cyl6, '#8a6a3a', [HHX - .02, ty + .045, HHZ - .08], [.05, .02, .05], [0, 0, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; mealG.add(m); mealG.visible = false; g.add(mealG); }
  { const b = new GB(rng(6241)), ty = HHY + .2 + .03;
    b.add(G.cyl6, '#8a6a3a', [HHX + .12, ty + .012, HHZ + .02], [.2, .012, .1], [0, 0, 0], .004);
    b.add(G.ico1, '#a85a28', [HHX + .12, ty + .055, HHZ + .02], [.15, .05, .065], [0, 0, 0], .01);
    b.add(G.ico0, '#bd6c34', [HHX + .09, ty + .085, HHZ + .02], [.09, .03, .05], [0, .2, 0], .008);
    for (const [dx, dz] of [[-.05, -.05], [-.05, .05], [.2, -.05], [.2, .05]]) b.add(G.cyl6, '#c8a070', [HHX + .1 + dx, ty + .085, HHZ + .02 + dz], [.011, .06, .011], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; roastG.add(m); roastG.visible = false; g.add(roastG); }
  { const b = new GB(rng(6242)), wx = HHX - HS[0].w / 2 + TW + .04;
    for (const [dz, tl] of [[-.5, .08], [-.38, -.05], [.4, .1], [.5, -.06]]) { b.box('#6b4a2c', [wx + .04 * Math.sign(tl), HHY + .26, HHZ + dz], [.02, .56, .02], [tl * 1.6, 0, tl * 2.4], .003); b.add(G.ico0, '#5a3a20', [wx + .1 * Math.sign(tl), HHY + .5, HHZ + dz], [.03, .03, .03], [0, 0, 0], .002); }
    for (const [dz, sx] of [[-.1, 1], [.15, .8], [-.3, .7]]) { b.box('#c4925f', [wx + .09, HHY + .05, HHZ + dz], [.16 * sx, .1, .12 * sx], [0, .2, 0], .008); b.box('#b8854f', [wx + .09, HHY + .125, HHZ + dz], [.14 * sx, .06, .1 * sx], [0, .3, 0], .008); b.box('#8a6a3a', [wx + .09, HHY + .165, HHZ + dz], [.03, .02, .1 * sx], [0, 0, 0], .002); }
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; packG.add(m); packG.visible = false; g.add(packG); }
  const LAMPP = [HHX - .02, HHY + .2 + .03 + .09, HHZ - .08];
  const lampS = spriteGlow(LAMPP[0], LAMPP[1], LAMPP[2], .5, 0xffb060, 0), lampS2 = spriteGlow(LAMPP[0], LAMPP[1], LAMPP[2], .14, 0xfff0c0, 0); g.add(lampS, lampS2);
  const homeL = new THREE.PointLight(0xffa860, 0, 3.4, 1.4); homeL.position.set(HHX, HHY + .5, HHZ - .02);
  const laneL = new THREE.PointLight(0xffa860, 0, 4.2, 1.5); laneL.position.set(HHX + .1, HHY + .6, HHZ + 1.35);
  // ---- jars and a basket here and there on the lane, and the basin of blood at the door of the hero house (12:7)
  { const b = new GB(rng(6250)); for (const [x, z, sc] of [[-5.9, 3.78, 1], [-6.9, 3.85, .9], [-2.9, 3.8, 1], [-1.9, 3.85, .8], [-6.2, 4.95, 1], [-4.75, 4.92, .9], [-2.75, 5.0, 1], [-1.95, 5.1, .8]]) { const y = hC(x, z); b.add(G.cylT, '#b87a4a', [x, y, z], [.06 * sc, .15 * sc, .06 * sc], [0, 0, 0], .01); b.add(G.cyl6, '#a8683c', [x, y + .15 * sc, z], [.034 * sc, .03 * sc, .034 * sc], [0, 0, 0], .005); }
    ca.add(meshOf(b)); }
  const BAS = [-4.12, 3.93];
  const basinG = new THREE.Group(); { const b = new GB(rng(6251)), y = hC(BAS[0], BAS[1]);
    b.add(G.cylT, '#a8683c', [BAS[0], y, BAS[1]], [.1, .08, .1], [0, 0, 0], .006);
    b.add(G.cyl6, '#8a1a14', [BAS[0], y + .075, BAS[1]], [.085, .006, .085], [0, 0, 0], .002);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; basinG.add(m); basinG.visible = false; g.add(basinG); }
  // ---- the hyssop (12:22): a green bunch on a short stick, held in the father's hand
  const mkHyssop = () => { const b = new GB(rng(6252)); b.box('#7a5a38', [0, 0, 0], [.012, .2, .012], [0, 0, 0], .002); for (let q = 0; q < 7; q++) b.add(G.ico0, ['#5f7f3a', '#6a8a42', '#7a9a4c'][q % 3], [Math.cos(q * 1.3) * .025, .1 + (q % 3) * .018, Math.sin(q * 1.3) * .025], [.03, .035, .03], [0, q, 0], .003);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.visible = false; g.add(m); return m; };
  const hyss = mkHyssop();
  // ---- a bundle for the road, carried on the back (12:34, 12:39): the same box for everyone, a different colour
  const mkBundle = sd => { const rb = rng(sd), b = new GB(rb), c = ['#c4925f', '#b8854f', '#a8785a', '#c8a070', '#b09070'][Math.floor(rb() * 5)];
    b.box(c, [0, 0, 0], [.42, .34, .24], [0, 0, 0], .012); b.box('#8a6a3a', [0, .01, 0], [.44, .04, .26], [0, 0, 0], .004); b.box('#d8c9a0', [0, .17, 0], [.2, .05, .2], [0, .3, 0], .006);
    const m = new THREE.Mesh(b.build(), lam); m.castShadow = true; m.position.set(0, .78, -.2); m.visible = false; return m; };
  // ---- the moon (cinematic interpretation): the thin crescent of the first day of the month in the first shot, and the full moon of the night of the passover (the fourteenth day) in the night shots
  const moonM = new THREE.Mesh(new THREE.CircleGeometry(3.4, 40), new THREE.MeshBasicMaterial({ color: 0xf3efdc, toneMapped: false, transparent: true, opacity: 1, depthWrite: false })); moonM.renderOrder = 6; moonM.frustumCulled = false; moonM.visible = false; g.add(moonM);
  const moonG = spriteGlow(0, 0, 0, 34, 0xa8b8e8, 0); moonG.visible = false; g.add(moonG);
  const crTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#f6efd8'; x.beginPath(); x.arc(128, 128, 110, 0, TAU); x.fill(); x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.arc(166, 108, 100, 0, TAU); x.fill(); const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return tx; })();
  const crescM = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), new THREE.MeshBasicMaterial({ map: crTex, toneMapped: false, transparent: true, opacity: 1, depthWrite: false })); crescM.renderOrder = 6; crescM.frustumCulled = false; crescM.visible = false; g.add(crescM);
  const crescG = spriteGlow(0, 0, 0, 20, 0xffd8a8, 0); crescG.visible = false; g.add(crescG);
  const MOOND = { midnight: 22, wail: 17, pharaoh: 8, leave: 8, east: 18, through: 5 };
  const CRESD = { lord: 8, lamb: 13 };
  const hold = (f, i, m, d, on) => { if (on && f.group.visible) { held(m, handW(f, i), d); } else m.visible = false; };
  const exoProps = t => {
    const sid = SID, cam = CAMREF, fl = .9 + .07 * Math.sin(t * 13.1) + .04 * Math.sin(t * 23.7 + 1);
    fLush.visible = false; fDry.visible = true;
    // the houses: the doors open at the dusk and close before the night of the waiting; the doorposts and the lintel are marked with the blood (12:7)
    HOUSES.forEach((h, k) => {
      const hid = k < 3 ? HIDEA.includes(sid) : HIDEB.includes(sid), cut = k === 0 && HEROIN.includes(sid), co = 33.3 + .25 * k;
      h.grp.visible = !hid; h.front.visible = !cut; h.roof.visible = !cut; h.door.visible = !cut;
      h.door.rotation.y = 1.7 * ON(t, 7.0 + .08 * k, 7.5 + .08 * k, co, co + .55);
      const ts = k === 0 ? [12.5, 12.95, 13.3] : [14.6 + .35 * k, 14.9 + .35 * k, 15.2 + .35 * k];
      h.mL.scale.y = Math.max(.001, smooth(ts[0], ts[0] + .45, t)); h.mR.scale.y = Math.max(.001, smooth(ts[1], ts[1] + .45, t)); h.mT.scale.x = Math.max(.001, smooth(ts[2], ts[2] + .45, t));
      h.mL.visible = t > ts[0] && !cut; h.mR.visible = t > ts[1] && !cut; h.mT.visible = t > ts[2] && !cut;
      const lit = smooth(7.2, 9.0, t) * (1 - .7 * smooth(co, co + 1.2, t)) * (k === 0 ? 1 : .8);
      h.dgl.material.opacity = (k === 0 ? .6 : .45) * lit * (fl + .03 * k); h.dgl.visible = !hid && lit > .01 && !cut; });
    { const k = smooth(11.6, 12.6, t) * (1 - smooth(48.8, 49.6, t)); homeL.intensity = 1.9 * k * fl; lampS.material.opacity = .5 * k * fl; lampS2.material.opacity = .55 * k * fl; lampS.visible = lampS2.visible = k > .01; }
    laneL.intensity = 1.5 * smooth(7.6, 9.0, t) * (sid === 'passover' || sid === 'elders' || sid === 'bowed' || sid === 'flocks' || sid === 'mark' || sid === 'lane' || sid === 'bowl' ? fl : 0);
    mealG.visible = t > 11.9 && t < 49.6; roastG.visible = t > 13.9 && t < 49.6; packG.visible = t > 13.5 && t < 49.0; basinG.visible = t > 10.2 && t < 14.6;
    // the stick of hyssop, the staffs
    hold(HB[0], 1, hyss, [.5, 1, .15], t >= 10.9 && t < 13.7);
    hold(HB[0], 1, stFa, [.04, 1, 0], t >= 17.0 && t < 22.1); hold(HB[3], 1, stGr, [.04, 1, 0], t >= 17.0 && t < 22.1);
    hold(MO, 1, stMo, [.04, 1, 0], (t < 3.5) || (t >= 27.9 && t < 32.8) || (t >= 43.9 && t < 49.8));
    // the bundles of the people who leave
    COLP.forEach(f => { f.ld.visible = t >= 48.8 && f.group.visible; });
    // the walled town: the lit windows come on one after the other, the torches at the gate (12:29-30)
    { const on = TOWNSID.includes(sid), wl = ON(t, 38.4, 38.8, 43.6, 44.0);
      torchL.forEach((l, i) => { l.intensity = on ? 1.7 * (fl + .05 * i) : 0; });
      torchG.forEach(([s, s2], i) => { s.material.opacity = on ? .85 * (fl + .04 * i) : 0; s2.material.opacity = on ? .9 * fl : 0; s.visible = s2.visible = on; });
      gateL.intensity = on ? 1.3 * fl : 0; gateG.material.opacity = on ? .5 * fl : 0; gateG.visible = on;
      WINS.forEach(w => { const o = on ? smooth(38.6 + 4.4 * w.ord, 39.4 + 4.4 * w.ord, t) : 0, fk = 1 - .28 * wl * (.5 + .5 * Math.sin(t * 6 + w.ph * 3)); w.s.material.opacity = .85 * o * fk * (.88 + .12 * Math.sin(t * 2.3 + w.ph)); w.s.visible = o > .01; }); }
    // the torches of the great house
    { const k = smooth(13.4, 14.0, t); htG.forEach(([s, s2], i) => { s.material.opacity = .85 * k * (fl + .04 * i); s2.material.opacity = .9 * k * fl; s.visible = s2.visible = k > .01; }); hallL.forEach((l, i) => { l.intensity = 2.3 * k * (fl + .05 * i); }); }
    // the moons
    { const mk = ON(t, 13.9, 14.4, 60.8, 61.0), cp = cam && cam.position, on = !!cp && mk > .01 && sid in MOOND;
      moonM.visible = moonG.visible = on;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; moonM.position.set(cp.x + v3.x / hl * 150, cp.y + MOOND[sid], cp.z + v3.z / hl * 150); moonM.lookAt(cp); moonM.material.opacity = mk; moonG.position.copy(moonM.position); moonG.material.opacity = .26 * mk; } }
    { const mk = ON(t, 0.0, .5, 7.2, 7.5), cp = cam && cam.position, on = !!cp && mk > .01 && sid in CRESD;
      crescM.visible = crescG.visible = on;
      if (on) { cam.getWorldDirection(v3); const hl = Math.hypot(v3.x, v3.z) || 1; crescM.position.set(cp.x + v3.x / hl * 150, cp.y + CRESD[sid], cp.z + v3.z / hl * 150); crescM.lookAt(cp); crescM.rotation.z += .45; crescM.material.opacity = mk; crescG.position.copy(crescM.position); crescG.material.opacity = .22 * mk; } }
  };
  // ---- the people of the court: the officials and servants of Pharaoh (12:30-31); some of them go with the mixed crowd (12:38)
  const EGT = ['#efe6d0', '#e8dcc0', '#d8c9a8', '#f2ead6', '#e0d4b8', '#d8ccb0'], EGS = ['#a8714a', '#b98a62', '#9a6a44', '#c58c60', '#a8714a', '#b98a62'];
  const TP = EGT.map((top, j) => person(rng(5810 + j), { pants: '#efe6d0', top, skin: EGS[j], hair: '#1a1410', long: j === 2 || j === 5, sash: '#8a6a3a', seed: 5810 + j }, j === 2 || j === 5 ? .42 : .45));
  g.add(...TP.map(o => o.group));
  // ---- Aaron (the same Aaron as in Episode 60: seed 5701)
  const AA = person(rng(5701), { pants: '#e0d4b8', top: '#6a5a8a', skin: '#b08058', hair: '#6a665e', beard: '#7a766c', cloth: '#e8dcc0', mantle: '#8a4a3a', sash: '#6a4a2a', seed: 5701 }, .5);
  g.add(AA.group);
  // ---- the staffs: Moses carries his staff; the father and the grandfather of the table are dressed for travel, staff in hand (12:11)
  const stMo = mkStaffW(), stFa = mkStaffW(), stGr = mkStaffW();
  // ---- the lambs and the flocks
  const addAn = (s, keys, o = {}) => { g.add(s.group); SHP.push({ s, keys, i: SHP.length, sc: o.sc ?? .6, ap: 0, show: o.show || (() => true), lie: o.lie || null, hd: o.hd ?? null, sg: o.sg ?? 1, hw: o.hw ?? .1 }); return SHP[SHP.length - 1]; };
  const mkAn = (k, sd) => k === 'ox' ? makeOx(rng(sd)) : k === 'go' ? mkGoat(sd) : makeSheep(rng(sd));
  addAn(makeSheep(rng(6301)), [[0, -3.78, 4.04, 'L']], { sc: .42, show: SH([0, 10.3]), hd: HW });                 // the lamb of the household (12:3-5), tied by the door until the twilight
  [[-5.3, 4.45, 1.2], [-3.1, 4.58, 2.0], [-6.1, 4.1, 4.2]].forEach(([x, z, hd], i) => addAn(makeSheep(rng(6310 + i)), [[0, x, z, 'L']], { sc: .46, show: SH([3.3, 10.3]), hd }));   // the lambs of the other households
  const exo = (r, v, off) => { r.go(v, [-1.5, 4.1 + off * .4]).go(v, [-1.25, 2.5]).go(v, [-.9, 1.3 + off * .5]); alongE(r, v, off * .5, -.8, 3.2); r.go(v, [4.3, 2.7 + off]).go(v, [5.3, 3.9 + off]).go(v, [8.0, 4.7 + .6 * off]).go(v, [9.8, 5.2 + .6 * off]).go(v, [12.4, 4.0 + off]); return r; };
  for (let i = 0; i < 14; i++) { const k = i % 5 === 4 ? 'go' : i === 7 ? 'ox' : 'sh', col = Math.floor(i / 2), row = i % 2, x = -7.5 + col * .22, z = 4.25 + row * .3 + ((i * 7) % 5 - 2) * .04, off = (row - .5) * .5 + ((i * 3) % 4 - 1.5) * .05;
    const r = exo(route(49.7 + (i % 4) * .15, [x, z]), .42, off);
    addAn(mkAn(k, 6320 + i), r.keys, { sc: k === 'ox' ? .55 : (k === 'go' ? .55 : .52), show: W_(49.3, 61), hd: null }); }

  // ================================ the acts
  const HS_ = 0;   // heading south
  // ---- the LORD speaks to Moses and Aaron (12:1) at the dusk of the first day of the month (cinematic interpretation: the thin crescent)
  still(MO, [-3.3, 1.75], 0, 3.5, { face: () => -1.35, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aF(.5 * ON(tt, .6, 1.2, 2.9, 3.4))) });
  still(AA, [-2.95, 1.98], 0, 3.5, { face: () => -1.5, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 1) }, aF(.35 * ON(tt, .8, 1.4, 2.9, 3.4))) });
  // ---- on the tenth day each household takes a lamb (12:3): the father and his child by the lamb
  still(HB[0], [-4.55, 4.04], 3.3, 7.6, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aO(.35 * ON(tt, 4.4, 5.0, 6.4, 7.0))) });
  still(KID[0], [-4.2, 3.98], 3.3, 7.6, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3) }, aP(.7 * ON(tt, 4.8, 5.3, 6.6, 7.1))) });
  still(WIV[1], [-4.62, 3.82], 5.5, 7.6, { face: () => HE, ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1) }, aF(.3)) });
  // ---- on the fourteenth day, at twilight (12:6): the households at their doors; the lamb is led away out of sight at the twilight, nothing is shown
  still(HB[0], [-4.5, 4.06], 7.5, 10.3, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1) }, aOne(.35 * ON(tt, 8.8, 9.3, 9.9, 10.2))) });
  still(KID[0], [-4.2, 3.98], 7.5, 10.3, { face: () => HE, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3) }) });
  still(HB[6], [-6.5, 3.98], 7.5, 10.9, { face: () => HN, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 1) }) });
  still(WIV[0], [-6.12, 4.02], 7.5, 10.9, { face: () => HN, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2 + 2) }, aF(.3)) });
  still(HB[9], [-5.5, 4.68], 7.5, 10.9, { face: () => HS_, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.0 + 3) }) });
  still(WIV[3], [-5.1, 4.66], 7.5, 10.9, { face: () => HS_, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 4) }, aF(.3)) });
  still(KID[3], [-3.3, 4.7], 7.5, 10.9, { face: () => HS_, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.4 + 1) }) });
  still(HB[4], [-2.4, 3.98], 7.5, 10.9, { face: () => HN, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 5) }) });
  // ---- the blood on the two doorposts and the lintel (12:7, 12:22): the father with the hyssop, his child beside him
  still(HB[0], [-4.05, 3.98], 10.3, 14.05, { face: () => faceTo([-4.05, 3.98], [-4.3, 3.62]), ex: tt => mixA({ lx: .04 + .02 * Math.sin(tt * 1.1) }, aOne(.55 * ON(tt, 10.9, 11.3, 11.9, 12.3) + .6 * ON(tt, 12.4, 12.7, 13.2, 13.5)), tt > 13.2 && tt < 13.9 ? { a1x: -.9 * ON(tt, 13.2, 13.5, 13.7, 13.95) } : {}) });
  still(KID[0], [-3.78, 4.02], 10.3, 14.0, { face: () => faceTo([-3.78, 4.02], [-4.3, 3.62]), ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.3) }, aF(.3)) });
  // ---- the meal that night (12:8-11): the family stands around the low table, dressed for travel, staffs in hand
  [[HB[3], -4.85, 2.62, HS_], [WIV[1], -4.4, 2.6, HS_], [KID[1], -3.98, 2.64, HS_], [HB[0], -3.7, 3.05, HW], [KID[0], -5.08, 3.0, HE]]
    .forEach(([f, x, z, h], j) => still(f, [x, z], 14.0, 22.2, { face: tt => h + (j === 2 ? .35 * ON(tt, 18.5, 19.2, 20.4, 21.0) : 0) + (j === 1 ? -.3 * ON(tt, 20.2, 20.8, 21.6, 22.0) : 0), ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1 + j) }, j === 3 ? aOne(.4 * ON(tt, 14.6, 15.2, 16.0, 16.6)) : j === 1 ? aE(.35 * ON(tt, 15.6, 16.2, 17.0, 17.6)) : j === 4 ? aF(.3) : {}) }));
  // ---- the LORD will pass through Egypt (12:12-13): nobody is seen; only the lane under the moon, the doors marked (shots 'through' and 'passover')
  // ---- Moses calls the elders (12:21-27): Moses tells them what the LORD commanded
  still(MO, [-3.4, 4.38], 27.9, 30.3, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) }, aO(.5 * ON(tt, 28.5, 29.0, 29.6, 30.1))) });
  [[HB[0], -4.15, 4.12], [HB[3], -4.2, 4.5], [HB[6], -4.55, 4.28], [HB[9], -4.6, 4.7]].forEach(([f, x, z], j) => still(f, [x, z], 27.9, 30.3, { face: () => faceTo([x, z], [-3.4, 4.38]), ex: tt => mixA({ lx: .015 * Math.sin(tt * 1.1 + j) + .04 * ON(tt, 29.6, 30.0, 30.2, 30.4) }, j % 2 ? aF(.3) : {}) }));
  // ---- the people bow low (12:27): the lane full of people, bowing; then they go in and stay in until morning (12:22)
  const BOWP = [[MO, -3.35, 4.4], [HB[0], -4.0, 4.15], [HB[3], -4.3, 4.55], [HB[6], -4.6, 4.2], [HB[9], -4.9, 4.6], [HB[1], -3.7, 4.65], [HB[2], -5.2, 4.25], [HB[4], -2.9, 4.2], [WIV[0], -3.05, 4.6], [WIV[1], -3.95, 4.7], [WIV[2], -5.4, 4.7], [WIV[3], -5.6, 4.35], [KID[1], -4.45, 4.7], [KID[2], -3.35, 4.1], [KID[3], -2.6, 4.45], [KID[4], -5.0, 4.05], [VQ[0], -6.0, 4.45], [VQ[1], -6.3, 4.2]];
  const DRS = [[-6.5, 3.72], [-4.4, 3.74], [-2.4, 3.8], [-5.5, 4.98], [-3.3, 5.08]], nearDoor = (x, z) => DRS.filter(d => (z > 4.4) === (d[1] > 4.4)).sort((a, b) => Math.hypot(a[0] - x, a[1] - z) - Math.hypot(b[0] - x, b[1] - z))[0];
  BOWP.forEach(([f, x, z], j) => { const h = j === 0 ? HW : faceTo([x, z], [-3.4, 4.38]) + (j % 3 - 1) * .1, dn = f === MO ? [0, 0] : nearDoor(x, z);
    still(f, [x, z], 30.1, 32.5, { face: () => h, ex: tt => mixA({ lx: .9 * ON(tt, 30.5, 31.1, 31.8, 32.4) + .015 * Math.sin(tt * 1.1 + j) }, aD(.5 * ON(tt, 30.5, 31.1, 31.8, 32.4))) });
    if (f !== MO) act(f, route(32.4, [x, z]).go(.55, dn).keys, { show: W_(32.4, 33.8 + (j % 6) * .4), sp: 6.5, ex: () => mixA({ lx: .03 }) }); });
  // ---- the great house at midnight (12:29-31): Pharaoh, roused in the night, at the door between the torches; Moses and Aaron before him
  still(pha, [-6.2, -1.0], 43.9, 49.8, { face: () => HE, ex: tt => mixA({ lx: -.02 + .03 * ON(tt, 44.2, 44.8, 46.0, 46.6) }, aO(.5 * ON(tt, 45.6, 46.1, 48.4, 48.9)), aP(.4 * ON(tt, 48.5, 48.9, 49.3, 49.6))) });
  still(gu1, [-5.95, -1.55], 43.9, 49.8, { face: () => HE, ex: () => mixA({ lx: -.02 }) }); still(gu2, [-5.95, -.45], 43.9, 49.8, { face: () => HE, ex: () => mixA({ lx: -.02 }) });
  still(MO, [-5.05, -1.2], 43.9, 49.8, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.2) + .04 * ON(tt, 47.7, 48.2, 49.0, 49.4) }, aF(.4 * ON(tt, 44.4, 44.9, 47.0, 47.4)), aD(.3 * ON(tt, 48.0, 48.4, 49.2, 49.5))) });
  still(AA, [-5.05, -.72], 43.9, 49.8, { face: () => HW, ex: tt => mixA({ lx: .02 * Math.sin(tt * 1.1 + 2) + .03 * ON(tt, 47.7, 48.2, 49.0, 49.4) }, aF(.35 * ON(tt, 44.6, 45.1, 47.0, 47.4))) });
  // ---- they set out from Rameses (12:37-38): the people of Goshen with their bundles, their children, a mixed crowd, and the flocks
  const COLP = [];
  const COLL = [...HB, ...WIV, ...KID, ...VQ, ...TP];
  COLL.forEach((f, i) => { const col = Math.floor(i / 4), row = i % 4, x = -2.45 - col * .5 + ((i * 5) % 3 - 1) * .06, z = 3.98 + row * .27 + ((i * 3) % 4 - 1.5) * .02, off = (row - 1.5) * .17 + ((i * 7) % 5 - 2) * .02;
    const sd = 6400 + i, ld = mkBundle(sd); f.group.add(ld); f.ld = ld; COLP.push(f);
    const r = exo(route(49.8 + (i % 5) * .12 + col * .05, [x, z]), .6 + ((i * 3) % 5) * .012, off), kid = KID.includes(f);
    act(f, r.keys, { show: W_(49.3, 61), sp: kid ? 8.5 : 6.6, ph: i * 1.7, ex: () => mixA({ lx: .035 + (kid ? .01 : 0) }) }); });
  [ben, joL, ...br, sv, pha, ...HB, ...VQ, ...WIV, ...KID, ofc, gu1, gu2, MO, AA, ...TP].forEach(f => { if (f && f.group && !ACT.some(a => a.f === f)) f.group.visible = false; });   // a person with no part in this episode is never drawn
"""
a0 = s.index("  // ---- the places (Exodus 11)"); b0 = s.index("  // ---- the cave of Machpelah")
# keep the line that hides the persons with no act and what follows: the new block ends with its own copy of that line, so the old block (up to the cave) is replaced as a whole
s = s[:a0] + NEW + "\n" + s[b0:]
# ---- update(): the props, the town and the lights follow the Exodus 12 timeline
s = rep(s, "    // ---- Exodus 11\n    thr.visible = inCt(t); exoProps(t);", "    // ---- Exodus 12\n    thr.visible = false; exoProps(t);")
s = rep(s, "    townG.visible = TOWNSID.includes(sid);", "    townG.visible = TOWNSID.includes(sid);")
s = rep(s, "    bedL.visible = true; bedL2.visible = true; caveL.visible = true; goshL.visible = true; yardL.visible = true; hallL.forEach(l => { l.visible = true; });", "    bedL.visible = true; bedL2.visible = true; caveL.visible = true; homeL.visible = true; laneL.visible = true; hallL.forEach(l => { l.visible = true; });")
s = rep(s, "pl: [...torchL, gateL, goshL, yardL, ...hallL]", "pl: [...torchL, gateL, homeL, laneL, ...hallL]")
# ---- the light presets
i = s.index("  const light = [Dk(0.0"); j = s.index("  return { group: g, update, light, bg")
NEWLIGHT = ("  const light = [" + ', '.join([x[1] for x in light_k] + ["Dk(60.6, ...NIGHT)", "Dk(90, ...NIGHT)"]) + "];\n"
            "  const bg = [" + ', '.join([x[1] for x in bg_k] + ["[60.6, ['#0a1030', '#2a3a6c']]", "[90, ['#0a1030', '#2a3a6c']]", "[110, ['#7a6aa8', '#f8b898']]", "[130, ['#8a98b8', '#d8c8b0']]"]) + "];\n")
s = s[:i] + NEWLIGHT + s[j:]
# ---- the terrain: a flat pad under the houses of Goshen
s = rep(s, "[CAN[0], CAN[1], .31, 2.9]];", "[CAN[0], CAN[1], .31, 2.9], [-4.6, 4.3, .31, 6.4]];")
open(S + 'world62.js', 'w').write(s)
print('world62.js', len(s))
