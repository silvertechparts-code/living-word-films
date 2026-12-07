"""SCORE BRIEF - Episode 81, Exodus 31 'Hands That Make' (rule 25: every story gets its own score).
Story + mood: a workshop in the desert.  God names a maker and fills him with skill; gold, silver, bronze, stone and wood; a tent made by many hands; a day of rest; the stone tablets.
Warm, patient, handmade; quiet wonder at the start, working rhythm in the middle, stillness for the Sabbath, a deep slow weight at Sinai.
Palette (all kit instruments): HARP leads (the call and the rolling figures), OUD as the workshop pulse (a steady arpeggio), light frame-drum TAKS as hammer taps (no heavy drum in the story),
bowed bass, glass pad for "filled with the spirit", reed for the calling phrase and the Sinai peak.   NO shared seed / mode / meter with Ep80: seed 81, G major-Mixolydian colour (F natural)
turning to G major-Lydian (C#) in the reflection, 4/4 at 96 bpm, bar 2.5 s (lands on 60 / 85 / 90 s exactly), eighth = 0.3125 s.
Arc (bar = 2.5 s):  bars 0-1 (0-5) hook: lone bowed G, a far reed D, one tap;  bars 2-3 (5-10) the call: harp rises, glass pad swells on 'filled' (8.3 s);
bars 4-11 (10-30) the workshop: oud arpeggio + taps build, harp counter-line, G-G-C-D;  bars 12-14 (30-37.5) the tent: pulse thins to a low heartbeat, harp + pad + reed;
bars 15-17 (37.5-45) the Sabbath: no pulse, no taps, slow harp, long pad, held reed;  bars 18-19 (45-50) six days: six soft rising harp notes, then the seventh = one long held chord;
bars 20-23 (50-60) Sinai: bowed bass and pad deepen, slow dum heartbeat, reed + rolling harp peak at bars 21-22 (52.5-57.5), near-empty bar 23 (the hinge at 59.3);
bars 24-33 (60-85) reflection: G Lydian, harp + glass pad + soft bass, NO drums, small reed answer after "both" (82.8 s);  bars 34-35 (85-90) the question: held chord, two harp notes.
Run:  python3 score_ep81.py OUTDIR/        (seed 81)
"""
import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

def compose(S):
    tm, oud, harp, rd, bass, pad, D, K, Z, E = S.tm, S.oud, S.harp, S.rd, S.bass, S.pad, S.D, S.K, S.Z, S.E
    # ---------- the hook: bars 0-1 ----------
    bass(0.0, 5.5, 43, .9, att=2.8)                                 # lone bowed G
    rd(1.4, 74, 2.6, .42, att=.9, vdel=.8)                          # a far reed D
    K(4.0, .35)                                                     # one tap, like a first hammer
    # ---------- the call: bars 2-3 (5-10) ----------
    for i, (t, m) in enumerate([(5.2, 55), (5.85, 62), (6.5, 67), (7.15, 71), (7.8, 74)]): harp(t, m, 2.8, .48 + .03 * i, pan=.1 + .05 * i)   # a rising G arpeggio
    pad(7.6, 14.0, [43, 55, 62, 67, 71], .85)                       # 'filled him with a divine spirit' (8.3)
    bass(5.5, 10.0, 43, .85, att=1.4)
    # ---------- the workshop: bars 4-11 (10-30) ----------
    roots = {b: r for b, r in zip(range(4, 12), [55, 55, 48, 50, 52, 48, 55, 50])}          # G G C D | Em C G D  (oud register)
    bass_roots = {4: 43, 6: 36, 8: 40, 10: 43}                                              # two-bar holds: G, C, E, G
    for b, m in bass_roots.items(): bass(tm(b), tm(b + 2) + .4, m, .9, att=1.0)
    for b in range(4, 12):
        r = roots[b]; t0 = tm(b); dense = b >= 7; vel = .42 if b < 6 else .55 if b < 8 else .7
        third = 16 if r in (55, 48, 50) else 15                                             # major third (Em is minor)
        fifth = 7
        pat = [(0, r), (2, r + fifth), (3, r + 12), (5, r + fifth), (6, r + 12 + third - 12 if dense else r + 12)] if not dense else \
              [(0, r), (1, r + fifth), (2, r + 12), (3, r + 12 + third - 12), (4, r + 12), (5, r + fifth), (6, r + 12), (7, r + 12 + third - 12)]
        for e, m in pat: oud(t0 + e * E, m, 1.0, vel * (1.0 if e == 0 else .74 if e % 2 == 0 else .6))
        for e in (2, 6) if b >= 6 else (6,): K(t0 + e * E, .38 if b < 8 else .5)           # hammer taps on 3 and 7 (offbeats of the pulse)
        if b >= 8:
            D(t0, .42); D(t0 + 4 * E, .34)                                                  # a light heartbeat on 1 and 3
    # harp counter-line over the workshop (a simple, singing motive, answered a step higher)
    M = [(12.5, 74, 1.2), (13.75, 71, .6), (14.4, 67, 1.4), (17.5, 74, 1.2), (18.75, 76, .6), (19.4, 79, 1.6),
         (22.5, 76, 1.2), (23.75, 74, .6), (24.4, 71, 1.4), (27.5, 74, 1.2), (28.75, 71, .6), (29.4, 67, 1.4)]
    for t, m, d in M: harp(t, m, d + 1.4, .6, pan=.2)
    # ---------- the tent: bars 12-14 (30-37.5) ----------
    bass(30.0, 37.8, 43, .8, att=1.6)
    for b in range(12, 15):
        D(tm(b), .4 if b < 14 else .28)
        for e, m in ((0, 67), (2, 74), (4, 71), (6, 74)): harp(tm(b) + e * E, m + (0 if b < 14 else -2), 2.2, .42 + .05 * (b < 13), pan=.1)
    pad(30.0, 38.0, [43, 55, 59, 62, 67, 74], .95)
    S.phrase([(31.4, 71, 1.4), (33.0, 74, .8), (34.0, 76, 2.0), (36.4, 74, 1.4)], .5)      # reed: the tent, the ark ...
    # ---------- the Sabbath: bars 15-17 (37.5-45): rest ----------
    pad(37.5, 46.0, [43, 50, 55, 62, 67], .75)
    for t, m in [(37.9, 67), (39.4, 62), (40.9, 59), (42.4, 62), (43.9, 67)]: harp(t, m, 3.4, .4, pan=.15)     # slow, level, settling
    rd(40.0, 74, 4.2, .42, att=1.2, vdel=1.2)                                                # one long held reed
    bass(38.0, 45.5, 43, .6, att=2.0)
    # ---------- six days, and the seventh: bars 18-19 (45-50) ----------
    for i, m in enumerate([55, 59, 62, 67, 71, 74]): harp(45.3 + .46 * i, m, 1.9, .42 + .02 * i, pan=-.1 + .06 * i)   # six rising notes
    pad(47.4, 53.5, [43, 55, 62, 67, 71, 78], .9)                                            # the seventh: one long held chord
    harp(48.75, 79, 4.0, .5, pan=.15)
    # ---------- Sinai: bars 20-23 (50-60) ----------
    bass(50.0, 59.8, 38, .78, att=2.0)                                                       # bowed D (the fifth below G: weight)
    pad(52.0, 60.0, [38, 50, 57, 62, 66, 69], .88)
    for b in range(21, 23): D(tm(b), .6); D(tm(b, 4), .45)
    D(tm(20, 4), .5)
    for b in range(21, 23):
        for e, m in ((0, 62), (1, 66), (2, 69), (3, 74), (4, 69), (5, 74), (6, 78), (7, 74)): harp(tm(b) + e * E, m, 1.8, .38 + .02 * e % 3, pan=.05 + .04 * (e % 4))
    S.phrase([(52.6, 74, 1.8), (54.5, 76, .8), (55.5, 79, 2.6), (58.1, 78, 1.4)], .62)       # the reed peak: Sinai / the tablets (55.8)
    # ---------- reflection: bars 24-33 (60-85) ----------
    bass(60.0, 84.8, 43, .62, att=2.4)
    pad(60.0, 72.0, [43, 55, 62, 66, 71, 78], .9); pad(72.0, 79.0, [48, 55, 64, 67, 71], .88); pad(79.0, 85.4, [43, 55, 62, 66, 71, 78], .95)
    VOIC = {range(24, 29): [67, 71, 74, 78], range(29, 32): [72, 76, 79, 83], range(32, 34): [71, 74, 78, 83]}
    for b in range(24, 34):
        v = [x for r, x in VOIC.items() if b in r][0]; vel = .4 if b < 28 else .5
        for e, i in ((0, 0), (2, 1), (4, 2), (6, 3)):
            harp(tm(b, e), v[i], 2.9, vel * (1.0 if e == 0 else .78), pan=.12 + .08 * (i - 1))
    rd(83.1, 79, .9, .68, att=.3); rd(84.0, 78, 1.0, .6, att=.3); rd(85.0, 74, 1.6, .5, att=.4)   # a small answer after "both"
    # ---------- the question: bars 34-35 (85-90) ----------
    pad(85.0, 90.5, [43, 55, 62, 66, 71], .8)
    harp(86.9, 78, 3.2, .55, pan=.2); harp(88.2, 83, 3.0, .5, pan=.1)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep81/'
    S = Score(seed=81, out=out, bar=2.5, div=8)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
