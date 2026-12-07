"""SCORE BRIEF - Episode 82, Exodus 32 'The Golden Calf' (rule 25: every story gets its own score).
Story + mood: impatience that turns into a feast, then judgement, then intercession.  The people cannot wait; gold becomes a calf; a feverish dance; the LORD's anger; Moses pleads and God relents;
the tablets are thrown and broken; the calf is burned; "come to me"; the Levites; about three thousand die; Moses goes up again: forgive them; the angel will go before you.
Fevered and lurching in the camp, heavy and quiet on the mountain; sorrow without spectacle; a small, open hope at the end.
Palette: OUD (the camp's lurching pulse, low drone figures), REED (the shrill dance line, the LORD's low voice, the plea, the call "come to me"), the NEW low TOM (heartbeat of the anger, the broken tablets),
light frame-drum TAKS + ZILS (the revel only), bowed BASS (E drone, with an F against it for the anger), glass PAD (dissonant cluster for judgement, open fifths for mercy, E major for the angel and the reflection),
HARP (the names Abraham-Isaac-Israel, the angel's rising line, the reflection).  NEW in the kit: tom (scorekit.tom / Score.TM).
NO shared seed / mode / meter with Ep80 (6/8, D Phrygian-dominant) or Ep81 (4/4, G Mixolydian): seed 82, E Phrygian-dominant for the camp (F, G#), E Phrygian for the judgement, E Dorian for the plea,
E major (add9) from the angel on, 5/4 at 120 bpm, bar 2.5 s (lands on 60 / 85 / 90 s exactly), quarter 0.5 s, eighth = 0.25 s, accents 3+2 (eighth 0 and 6).
Arc (bar = 2.5 s):  bars 0-1 (0-5) hook: bowed E, a far reed F, one far tom;  bars 2-4 (5-12.5) the people gather: the 5/4 oud pulse, taps, gold shimmer at 8.3;
bar 5 (12.5-15) the revel: fast oud ostinato, taps, zils, toms on 3+2, shrill reed - and a hard cut at 15.0;  bars 6-8 (15-22.5) the LORD speaks: bowed E against F, a cluster pad, slow tom heartbeat,
a roll that builds to one hit at 21.2 ("burn against them");  bars 9-11 (22.5-30) Moses pleads: E Dorian, reed plea, harp on the three names (24.0 / 24.9 / 25.7), the pad opens to fifths at 26.8 ("changed his mind");
bars 12-14 (30-37.5) down the mountain: tom march, the camp heard far off from 33.2, the camp cut at 35.5, the big hit at 36.5 (the tablets break);  bars 15-17 (37.5-45) fire and powder: bass drone, low harp E-F-E, reed lament,
the call "come to me" (a reed rising B-E at 42.9);  bars 18-19 (45-50) the Levites: slow heartbeat, lament, everything thins at 49.6 ("died");  bars 20-23 (50-60) Moses goes up again: the plea, then the pad
turns to E major at 57.0 ("my angel") and the harp rises;  bars 24-33 (60-85) reflection: E major add9, harp in 5/4 + glass pad + soft bass, NO drums, a long rest under "silent" (67.9-68.8), a small reed answer after "listened" (83.1);
bars 34-35 (85-90) the question: a held E add9 chord, two harp notes (E5 at 86.9, B5 at 88.2).
Run:  python3 score_ep82.py OUTDIR/        (seed 82)
"""
import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

def compose(S):
    tm, oud, harp, rd, bass, pad, D, K, Z, TM = S.tm, S.oud, S.harp, S.rd, S.bass, S.pad, S.D, S.K, S.Z, S.TM
    E = S.E          # eighth = .25 s
    # ---------- the hook: bars 0-1 ----------
    bass(0.0, 5.6, 40, .9, att=2.8)                                  # bowed E2
    rd(1.5, 65, 2.4, .42, att=.9, vdel=.8)                           # a far reed on F (the flat second)
    TM(3.4, .32, 55)                                                 # one far tom, like a first thunder
    # ---------- the people gather: bars 2-4 (5-12.5) ----------
    bass(5.0, 12.7, 40, .9, att=1.2)
    for b in (2, 3, 4):
        t0 = tm(b); vel = .46 if b == 2 else .54
        for e, m, f in ((0, 52, 1.0), (3, 59, .72), (6, 53, .95), (8, 52, .7)): oud(t0 + e * E, m, 1.1, vel * f)       # E . . B . . F . E . (3+2 lurch)
        K(t0, .34); K(t0 + 6 * E, .42)
    S.phrase([(7.8, 65, .6), (8.5, 64, .5), (9.0, 65, .7), (9.9, 68, .8), (10.9, 65, .5), (11.5, 64, 1.0)], .42)         # the reed turns F-E-F-G# (the gold, the calf)
    pad(7.6, 14.8, [40, 52, 53, 59, 64], .8)                         # a thin E / F cluster under "gold earrings" (8.3)
    Z(8.3, .5); Z(9.3, .45)                                          # a gold shimmer
    # ---------- the revel: bar 5 (12.5-15) ----------
    t0 = tm(5)
    fast = [(0, 52), (1, 64), (2, 59), (3, 64), (4, 65), (5, 64), (6, 59), (7, 68), (8, 65), (9, 64)]
    for e, m in fast: oud(t0 + e * E, m, .5, .7 * (1.0 if e in (0, 6) else .78 if e % 2 == 0 else .6), pan=-.2 + .04 * e)
    for e in (1, 3, 5, 7, 9): K(t0 + e * E, .44)
    for e in (0, 6): TM(t0 + e * E, .5, 66)
    for e in (6, 8): Z(t0 + e * E, .7)
    S.phrase([(12.6, 76, .35), (13.0, 77, .35), (13.4, 80, .55), (14.1, 77, .35), (14.5, 76, .45)], .5)                 # the shrill line E-F-G#-F-E
    bass(12.5, 15.05, 40, .7, att=.5)
    TM(15.0, .95, 52)                                                # the hard cut: one low hit, then the LORD speaks
    # ---------- the LORD speaks: bars 6-8 (15-22.5) ----------
    bass(15.0, 22.8, 40, .95, att=1.6); bass(18.3, 22.8, 41, .5, att=2.4)               # an F grinds against the E
    pad(15.2, 23.0, [40, 41, 52, 58, 65], .95)                                        # the judgement cluster
    S.phrase([(16.3, 64, 2.2), (19.2, 65, 2.6)], .5)                                  # the LORD's low voice: E, then F
    for t, v in ((15.8, .6), (17.3, .42), (18.3, .6), (19.8, .44)): TM(t, v, 55)      # the slow heartbeat
    for i, (t, v) in enumerate(((19.9, .4), (20.3, .5), (20.65, .6), (20.95, .72))): TM(t, v, 58 - i)   # the roll
    TM(21.2, 1.0, 48)                                                # "burn against them"
    # ---------- Moses pleads: bars 9-11 (22.5-30) ----------
    bass(22.5, 30.5, 40, .85, att=1.6)
    pad(22.4, 31.5, [40, 52, 59, 66, 71], .8)                         # open fifths, E Dorian
    S.phrase([(22.7, 71, 1.5), (24.3, 69, 1.0), (25.5, 67, 1.9)], .5)                 # the plea B-A-G
    harp(24.0, 59, 3.2, .55, pan=.1); harp(24.94, 64, 3.0, .56, pan=.15); harp(25.65, 71, 3.4, .6, pan=.2)   # Abraham, Isaac, Israel
    for i, m in enumerate((64, 71, 76, 80)): harp(26.8 + .42 * i, m, 3.0, .46 + .03 * i, pan=.1 + .05 * i)    # "the LORD changed his mind": a rising E major
    S.phrase([(27.4, 76, 1.6), (29.2, 71, 1.4)], .4)
    # ---------- down the mountain: bars 12-14 (30-37.5) ----------
    bass(30.0, 36.4, 40, .9, att=1.4); bass(30.0, 36.4, 47, .6, att=1.4)
    for b in (12, 13):
        for e, v in ((0, .55), (6, .5)): TM(tm(b) + e * E, v + .08 * (b == 13), 58)       # the march
    for e, m in fast: oud(33.2 + e * E, m, .45, .24 + .06 * (e % 2 == 0), pan=-.3 + .06 * e)            # the camp heard far off (33.2 - 35.4), cut at 35.5
    for t in (33.7, 34.2, 34.7, 35.1, 35.3): K(t, .26)
    Z(34.2, .4); Z(35.0, .5)
    pad(35.6, 41.2, [40, 41, 52, 53, 58], 1.0)                        # after the throw: a dissonant swell
    TM(36.49, 1.0, 46)                                               # the tablets break
    # ---------- fire and powder: bars 15-17 (37.5-45) ----------
    bass(37.4, 45.2, 40, .8, att=1.5)
    for t, m in ((38.5, 52), (40.0, 53), (41.6, 52)): harp(t, m, 3.0, .5, pan=-.1)  # a low E-F-E
    S.phrase([(38.6, 65, 1.4), (40.2, 64, 2.2)], .46)                    # the lament F-E
    rd(42.5, 59, .8, .5, att=.4); rd(43.05, 64, 1.7, .72, att=.25)        # the call: "come to me" (43.0)
    TM(44.2, .4, 56)
    # ---------- the Levites: bars 18-19 (45-50) ----------
    pad(44.8, 52.5, [40, 47, 52, 59, 60], .8)
    for t, v in ((45.2, .5), (47.4, .45), (48.4, .5)): TM(t, v, 56)       # the slow heartbeat
    S.phrase([(46.0, 69, 2.2), (48.5, 67, 1.1)], .42)                      # a lament, A-G
    bass(45.0, 51.2, 40, .78, att=1.8)
    # ---------- Moses goes up again: bars 20-23 (50-60) ----------
    bass(50.6, 60.2, 40, .82, att=2.2)
    S.phrase([(52.9, 71, 1.6), (54.7, 69, 1.5), (56.1, 71, 1.2)], .5)      # "forgive them ... or blot me out"
    TM(54.7, .32, 55)
    pad(52.0, 57.3, [40, 52, 59, 64, 69], .85)
    pad(57.0, 62.6, [40, 52, 59, 64, 68, 71], .98)                         # "my angel will go before you": E major opens (G#)
    for i, m in enumerate((52, 59, 64, 68, 71, 76)): harp(56.6 + .42 * i, m, 3.6, .46 + .03 * i, pan=-.1 + .06 * i)
    # ---------- reflection: bars 24-33 (60-85), E major add9, no drums ----------
    bass(60.0, 84.9, 40, .62, att=2.4)
    pad(60.0, 72.0, [40, 52, 59, 64, 68, 71], .9); pad(72.0, 79.0, [45, 52, 61, 64, 68, 73], .88); pad(79.0, 85.5, [40, 52, 59, 64, 68, 78], .95)
    ARP = {24: 52, 25: 52, 26: 57, 27: 52, 28: 59, 29: 61, 30: 57, 31: 52, 32: 57, 33: 52}       # roots E E A E B | C#m A E A E (octave 3)
    TERT = {52: (7, 12, 16, 19), 57: (7, 12, 16, 19), 59: (7, 12, 16, 19), 61: (7, 12, 15, 19)}   # rising 5-note arpeggios
    for b in range(24, 34):
        r = ARP[b]; notes = [r] + [r + x for x in TERT[r]]; vel = .38 if b < 28 else .46
        for n, e in enumerate((0, 2, 4, 6, 8)):
            if b == 27 and e < 6: continue                                # the long rest under "silent" (67.9-68.8)
            harp(tm(b, e), notes[n], 2.9, vel * (1.0 if e == 0 else .8), pan=.12 + .07 * n)
    rd(83.1, 76, .9, .62, att=.3); rd(84.0, 71, 1.0, .55, att=.3); rd(85.0, 68, 1.7, .46, att=.4)   # a small answer after "listened"
    # ---------- the question: bars 34-35 (85-90) ----------
    pad(85.0, 90.5, [40, 52, 59, 64, 68, 71, 78], .8)
    harp(86.9, 76, 3.2, .55, pan=.2); harp(88.2, 83, 3.0, .5, pan=.1)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep82/'
    S = Score(seed=82, out=out, bar=2.5, div=10)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
