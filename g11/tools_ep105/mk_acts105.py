#!/usr/bin/env python3
# Builds acts105.js (the people of Leviticus 15) from the helpers of the earlier acts (acts104.js, up to the garments of Aaron and his sons) plus the new acts.
# Leviticus 15 (NRSV-CE 15:1-33): the LORD speaks of bodily discharges that made a person unclean for worship (15:1-2); a man with a discharge is unclean, and so is whatever he sits or lies on; whoever touches it must wash and is unclean until evening (15:2-12); when he is cleansed he waits seven days, washes and bathes in fresh water (15:13);
# on the eighth day he brings two turtledoves or pigeons to the priest, who offers them (15:14-15); a woman's monthly period makes her unclean for seven days with the same rules for bed and seat (15:19-23); a flow outside her period makes her unclean for as long as it lasts (15:25-27); when it stops she waits seven days, then brings two turtledoves or pigeons and the priest makes atonement for her (15:28-30);
# the LORD said to keep the Israelites apart from uncleanness so that they do not die through it by defiling his dwelling in their midst (15:31). Cinematic interpretation: the people, the places, the walking and the gestures are a picture; the chapter is told in plain, brief terms and nothing about the body is shown.
import sys
sys.path.insert(0, '/home/claude/g11/tools_ep105')
T = '/home/claude/g11/tools_ep105/'
src = open('/home/claude/g11/tools_ep104/acts104.js').read().split('\n')
k = [i for i, x in enumerate(src) if x.startswith('  const qDressAll = ')][0]
pre = src[2:k + 1]            # helpers (drop the two header comment lines)
HDR = ['  // ================================ the acts (Leviticus 15): the people of the camp. A man made unclean sits at the door of his tent (15:2), a neighbour touches his mat and washes (15:5-11), he is cleansed, waits seven days, washes and bathes (15:13), brings two doves to the priest on the eighth day (15:14-15);',
       '  // a woman rinses a cloth, is unclean seven days with the same rules for bed and seat (15:19-23), a flow outside her period (15:25-27), she waits seven days and brings two doves, the priest makes atonement (15:28-30); at the end the people stand at the doors of their tents and the light of the dwelling falls on every doorway (15:31). (Cinematic interpretation: nothing about the body is shown.)']
NEW = r'''
  const D = a => a * Math.PI / 180;
  // a heading that follows the shot: [[t0, heading in degrees, blend seconds], ...] (0 degrees faces the camera of a shot from the south, 90 faces east, -90 faces west; a heading of a person always turns the shortest way)
  const FH = (...sg) => (tt, p) => { let i = 0; for (let q = 0; q < sg.length; q++) if (tt >= sg[q][0]) i = q; const cur = D(sg[i][1]); if (i === 0) return cur; const pv = D(sg[i - 1][1]), k = smooth(sg[i][0], sg[i][0] + (sg[i][2] ?? .35), tt); let d = cur - pv; d = Math.atan2(Math.sin(d), Math.cos(d)); return pv + d * k; };
  const ST2 = (f, x, z, face, show, ph, ex, y) => { const wins = [[0, 100, [[x, z]]]]; CHK('s2' + ph, wins); actU(f, pth(wins), { show, sp: 8, ph, face, ex, y }); };
  const sit = k => k > .001 ? { s: -.36 * k, lx: .05 * k } : {};                              // sits down (the figure shortens toward its feet)
  const carry = (f, i, m, on, dx = 0, dy = 0, dz = 0, ry = 0, sc = 1) => { if (on && f.group.visible) { const hd = handW(f, i); m.position.set(hd.x + dx, hd.y + dy, hd.z + dz); m.rotation.set(0, f.group.rotation.y - Math.PI / 2 + ry, 0); m.scale.setScalar(sc); m.visible = true; } else m.visible = false; };
  const P15 = { ap: [3.75, 11.05], exp: [4.16, 11.12], ts: [7.0, 10.3], ws: [1.5, 9.85], pondm: [7.75, 8.9], bas1: [6.55, 11.3] };   // the places of the story (see data105.py)
  // ---- the people of the story: the man (blue-grey tunic), the same man bathing, a neighbour, and the woman
  const MN = PROPT(15101, { pants: '#d4c8a8', top: '#5a7a8a', skin: '#a8714a', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: '#6a4a2a' }, .45);
  const MB = PROPT(15102, { pants: '#efe6d0', top: '#a8714a', skin: '#a8714a', hair: '#2a1a10', beard: '#2a1a10', cloth: null, sash: null }, .45);       // the same man bathing (bare to the waist, a white wrap)
  const NB = PROPT(15103, { pants: '#d8ccb0', top: '#9a5a3a', skin: '#9a6a44', hair: '#1e1208', beard: '#2a1a10', cloth: '#d8c9a8', sash: '#6a4a2a' }, .44);       // a neighbour
  const WM = PROPT(15104, { pants: '#e8dcc0', top: '#4a7a8a', skin: '#c58c60', hair: '#1e1208', long: true, cloth: '#efe6d0', sash: '#8a6a3a' }, .41);            // the woman
  // ---- the priest at the altar
  const FHA = FH([0, 0], [23.4, 85, .4], [60.0, 85]);
  actU(AAR, pth([[0, 100, [P15.ap]]]), { show: t => t < 29.8 || t >= 45.3, sp: 8, ph: 11.4, face: FHA,
    ex: tt => q9ex(tt, 11, aR(0.7 * ON(tt, 26.3, 26.6, 27.4, 27.6)), aF(0.8 * ON(tt, 27.5, 27.9, 29.0, 29.5)), aF(0.3 * ON(tt, 47.0, 47.4, 48.3, 48.6)), aRU(0.9 * ON(tt, 48.8, 49.1, 50.3, 50.8)), lean(0.05 * ON(tt, 27.5, 27.9, 29.0, 29.5)), lbk(0.08 * ON(tt, 48.8, 49.1, 50.3, 50.8))) });
  // ---- the man (15:2-13): he sits on his stool at the door of his tent, made unclean (3.1-17.7); he is cleansed, waits seven days (19.0-20.3), washes at the pond (20.3-21.0), and bathes (21.0-23.4); on the eighth day he brings two doves to the priest (23.4-29.8)
  const MNW = [[3.0, 19.1, [P15.ts]], [19.1, 20.3, [P15.ts, [7.5, 9.6], P15.pondm]], [20.3, 21.0, [P15.pondm]], [23.4, 24.3, [P15.ts]], [24.3, 26.9, [P15.ts, [6.4, 10.9], [5.4, 11.2], [4.6, 11.2], P15.exp]], [26.9, 29.0, [P15.exp]], [29.0, 29.8, [P15.exp, [5.4, 11.7]]]]; CHK('mn', MNW);
  const FHM = FH([3.0, -20], [4.9, -115, .5], [6.9, -20, .5], [17.7, -30, .5], [19.1, -150, .01], [20.3, 10, .01], [23.4, -25, .01], [26.9, -95, .01], [29.0, -80, .5]);
  actU(MN, pth(MNW), { show: t => (t >= 3.0 && t < 21.0) || (t >= 23.4 && t < 29.8), sp: 8, ph: 31.0, face: (tt, p) => p.mv ? null : FHM(tt, p),
    ex: tt => q9ex(tt, 31, sit(ON(tt, 3.1, 3.5, 17.4, 17.8)), aF(0.25 * ON(tt, 4.0, 4.4, 8.0, 8.4)), lean(0.1 * ON(tt, 3.4, 3.8, 4.9, 5.2)), lbk(0.1 * ON(tt, 5.2, 5.5, 6.4, 6.7)), aF(0.25 * ON(tt, 9.0, 9.4, 17.0, 17.4)),
      aO(0.45 * ON(tt, 17.9, 18.2, 18.8, 19.0)), aCar(0.8 * ON(tt, 20.35, 20.5, 20.9, 21.0)), lean(0.2 * ON(tt, 20.4, 20.5, 20.9, 21.0)), { a0x: -.22 * Math.sin(tt * 6.5) * ON(tt, 20.4, 20.5, 20.9, 21.0), a1x: -.22 * Math.sin(tt * 6.5 + 1.6) * ON(tt, 20.4, 20.5, 20.9, 21.0) },
      aCar(0.9 * ON(tt, 24.2, 24.5, 27.4, 27.6)), lean(0.06 * ON(tt, 27.0, 27.4, 28.6, 29.0))) });
  ST2(MB, 8.0, 8.7, FH([21.0, 80]), W_(21.0, 23.4), 32.0, tt => q9ex(tt, 32, aBl(0.5 * ON(tt, 21.3, 21.6, 23.0, 23.3)), lbk(0.08 * ON(tt, 21.5, 21.8, 23.0, 23.3))));
  // ---- the neighbour (15:5-11): he reaches toward the mat, draws his hand back, and washes at the basin; he waits there until the evening
  const NBW = [[12.6, 13.9, [[7.38, 11.15]]], [13.9, 14.6, [[7.38, 11.15], [6.75, 11.25]]], [14.6, 17.7, [[6.75, 11.25]]]]; CHK('nb', NBW);
  const FHN = FH([12.6, 170], [13.9, -110, .3], [14.6, -90, .3]);
  actU(NB, pth(NBW), { show: W_(12.6, 17.7), sp: 8, ph: 34.0, face: (tt, p) => p.mv ? null : FHN(tt, p),
    ex: tt => q9ex(tt, 34, aR(0.9 * ON(tt, 12.7, 13.0, 13.4, 13.8)), lean(0.12 * ON(tt, 12.7, 13.0, 13.4, 13.8)), aCar(0.6 * ON(tt, 14.6, 14.8, 16.0, 16.3)), lean(0.22 * ON(tt, 14.6, 14.8, 16.0, 16.3)), { a0x: -.2 * Math.sin(tt * 6.5) * ON(tt, 14.7, 14.9, 15.9, 16.1), a1x: -.2 * Math.sin(tt * 6.5 + 1.6) * ON(tt, 14.7, 14.9, 15.9, 16.1) }, lbk(0.08 * ON(tt, 16.4, 16.8, 17.4, 17.7))) });
  // ---- the woman (15:19-30): she rinses a cloth at the basin (29.8-31.4), sits on her stool at the door of her tent (31.4-42.6), stands when the flow stops, waits seven days (43.5-45.3), and brings two doves to the priest (45.3-47.9); the priest makes atonement for her (48.1-50.9)
  const WMW = [[29.8, 31.4, [[1.7, 10.3]]], [31.4, 32.2, [[1.7, 10.3], P15.ws]], [32.2, 45.2, [P15.ws]], [45.2, 48.0, [P15.ws, [2.4, 10.5], [3.1, 11.35], [3.85, 11.75], [4.35, 11.45], P15.exp]], [48.0, 50.9, [P15.exp]]]; CHK('wm', WMW);
  const FHW = FH([29.8, 65], [32.2, -10, .5], [43.5, 0, .5], [48.0, -95, .01], [50.9, -95]);
  actU(WM, pth(WMW), { show: W_(29.8, 50.9), sp: 8, ph: 35.0, face: (tt, p) => p.mv ? null : FHW(tt, p),
    ex: tt => q9ex(tt, 35, lean(0.3 * ON(tt, 29.95, 30.2, 31.2, 31.5)), aCar(0.5 * ON(tt, 29.95, 30.2, 31.2, 31.5)), { a0x: -.2 * Math.sin(tt * 6.5) * ON(tt, 30.2, 30.4, 31.1, 31.3), a1x: -.2 * Math.sin(tt * 6.5 + 1.6) * ON(tt, 30.2, 30.4, 31.1, 31.3) },
      sit(ON(tt, 32.2, 32.6, 42.2, 42.6)), aF(0.25 * ON(tt, 33.0, 33.4, 41.8, 42.2)), lean(0.08 * ON(tt, 37.4, 37.8, 38.6, 39.0)), aCar(0.9 * ON(tt, 45.2, 45.5, 48.0, 48.2)), sit(ON(tt, 48.3, 48.7, 50.2, 50.6))) });
  // ---- at the end the people stand at the doors of their tents, in the light of the dwelling that falls on every doorway equally (15:31)
  TDOOR.slice(0, 7).forEach((o, k) => { const f = HB[k], dx = o.x - o.cx, dz = o.z - o.cz, L = Math.hypot(dx, dz), px = o.cx + dx / L * 1.3, pz = o.cz + dz / L * 1.3;
    ST2(f, px, pz, (tt, q) => Math.atan2(L15.dw[0] - q.x, L15.dw[1] - q.z), t => t >= 51.2, 40.0 + k, tt => q9ex(tt, 40 + k, lean(0.04 * ON(tt, 53.0, 53.4, 62.0, 62.9)))); });
  const hold105 = t => {
    // the basket with the two doves: carried by the man (24.3-27.5), taken by the priest (27.5-29.5); carried by the woman (45.3-50.2)
    carry(MN, 0, bskM, false); { const on = MN.group.visible && t >= 24.2 && t < 27.5, hd = midH(MN, -.43); bskM.visible = on; if (on) { bskM.position.set(hd.x, hd.y - .02, hd.z); bskM.rotation.set(0, MN.group.rotation.y, 0); bskM.scale.setScalar(.9); } }
    { const on = AAR.group.visible && t >= 27.5 && t < 29.5, hd = midH(AAR, -.43); if (on) { bskM.visible = true; bskM.position.set(hd.x, hd.y - .02, hd.z); bskM.rotation.set(0, AAR.group.rotation.y, 0); bskM.scale.setScalar(.9); } }
    { const on = WM.group.visible && t >= 45.2 && t < 50.2, hd = midH(WM, -.43); bskW.visible = on; if (on) { bskW.position.set(hd.x, hd.y - .02, hd.z); bskW.rotation.set(0, WM.group.rotation.y, 0); bskW.scale.setScalar(.9); } }
    // the cloth in the water: the neighbour washes (14.9-16.2), the man washes his clothes at the pond (20.4-21.0), the woman rinses (30.0-31.3)
    { const a = t >= 14.7 && t < 16.3, b2 = t >= 20.4 && t < 21.0, c = t >= 30.0 && t < 31.3; clothP.visible = (a && NB.group.visible) || b2 || (c && WM.group.visible);
      if (clothP.visible) { const q = Math.sin(t * 6.5); if (a) clothP.position.set(6.55 + .04 * q, hC(6.55, 11.3) + .10, 11.3 + .01 * q); else if (b2) clothP.position.set(7.95 + .05 * q, hC(7.95, 8.75) + .09, 8.75 + .01 * q); else clothP.position.set(1.95 + .04 * q, hC(1.95, 10.1) + .10, 10.1 + .01 * q); clothP.rotation.y = .25 * q; } }
    // the water of the bath (21.2-23.2)
    bth15.forEach((d, k) => { const t0 = 21.3 + .2 * k, u = ((t - t0) % .6) / .6, on = MB.group.visible && t >= t0 && t < 23.2; d.visible = on; if (on) { const q = MB.group.position; d.position.set(q.x + .14 * Math.sin(k * 2.3), q.y + .4 - .38 * u * u, q.z + .1 * Math.cos(k * 1.9)); d.scale.setScalar(.012); } });
  };
  const bth15 = Array.from({ length: 8 }, (_, k) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#e2eef4', toneMapped: false })); m.visible = false; g.add(m); return m; });
  const post105 = t => {
    [...CROWD, ...TP, ofc, MO, AA].forEach(f => { if (!USED.has(f)) f.group.visible = false; });
    [2, 3, 4].forEach(k => { CMT[k].visible = false; LAN[k].b.visible = false; LAN[k].sp.visible = false; });
    qDressAll.forEach(o => { o.gr.visible = true; o.gr.scale.setScalar(1); });
    hold105(t);
  };
'''
open(T + 'acts105.js', 'w').write('\n'.join(HDR + pre) + '\n' + NEW)
print('acts105.js', len(pre) + len(NEW.split('\n')))
