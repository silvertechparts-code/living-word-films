"""SCORE BRIEF - Episode 112, Leviticus 22 'Give Your Best' (rule 25: every story gets its own score).
Story + mood: the sacred offerings are to be treated with care (22:1-2); an unclean priest waits for sunset (22:4-7); the daughter who comes home may eat again (22:13); every animal offered must be without blemish (22:17-25); the newborn stays seven days with its mother, mother and young are not slaughtered on one day (22:27-28); 'I am the LORD who makes you holy' (22:31-33).
Reflection: what we give shows what the receiver is worth to us; not the leftovers. Question: what is your best gift for God?
The feeling is THE WHOLE, UNBROKEN GIFT, pastoral and clear: a shepherd's pipe, not a priest's march.
MODE: G Yo pentatonic (G A C D E), a five-note mode with no half step at all: the music itself is 'without blemish'. ONE foreign note, F-sharp, is the BLEMISH: it sounds only at 'unclean' (10.1), 'blind, lame, maimed' (32.8-35.0) and 'leftovers' (74.5), and is each time answered by G (clean, whole, your best). The reflection opens into G major.
METER: 20/8, eighth = .25 s, bar = 5.0 s exactly, grouped 3+3+3+3+3+3+2: six full measures and one short remnant; the frame drum plays the six full ones and leaves the remnant EMPTY ('not what is left'). Bars 12 / 16 / 18 land on 60 / 80 / 90 s.
No shared meter or mode with Ep80-Ep111 (Ep95 A suspended pentatonic and Ep93 D-flat major pentatonic are other modes of the pentatonic family; Yo itself has not been used).
Palette: the REED pipe (the lead), HARP, low bowed DRONE (G2), glass PAD, FRAME DRUM and grain RATTLE, small BELL, CHOIR in the reflection.
seed 112, 20/8, G Yo -> G major.
Times are word starts from vo/align/ep112_words.json + PLACE.
Run:  python3 score_ep112.py OUTDIR/        (seed 112)
"""

import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

CH = {'P1': [55, 62, 67, 74], 'P2': [55, 60, 64, 69, 72], 'P3': [57, 60, 64, 69], 'P4': [60, 67, 69, 74], 'P5': [55, 57, 62, 69, 74],
      'X': [55, 62, 66, 69],                                     # the blemish (F-sharp)
      'Ma': [55, 59, 62, 67, 71, 74, 79], 'Mb': [60, 64, 67, 72, 76], 'Mc': [62, 66, 69, 74, 78], 'Md': [52, 59, 64, 67, 71], 'Me': [55, 59, 62, 66, 71]}
GAIN = {'P1': .76, 'P2': .72, 'P3': .70, 'P4': .72, 'P5': .72, 'X': .62, 'Ma': .84, 'Mb': .76, 'Mc': .74, 'Md': .72, 'Me': .70}
STORY = [(0.0, 'P1'), (2.5, 'P2'), (5.0, 'P1'), (7.5, 'P5'), (10.1, 'X'), (13.5, 'P3'), (15.8, 'P1'), (17.8, 'P2'), (19.2, 'P3'), (21.5, 'P5'), (24.5, 'P3'), (25.7, 'P2'), (27.6, 'P1'),
         (29.2, 'P4'), (32.75, 'X'), (35.1, 'H'), (36.6, 'P1'), (39.5, 'P2'), (41.8, 'P4'), (44.3, 'P3'), (47.1, 'P5'), (49.6, 'P1'), (51.5, 'P3'), (54.4, 'P2'), (56.9, 'P4'), (58.4, 'P1')]
REFL = [(62.0, 'Ma'), (65.0, 'Mb'), (66.7, 'Ma'), (68.0, 'Md'), (70.0, 'Mb'), (72.0, 'Ma'), (73.4, 'Me'), (74.5, 'X'), (78.8, 'Md'), (80.0, 'Mc'), (81.1, 'Ma'), (83.5, 'Mb'), (85.2, 'Ma')]
BAR = 5.0; DIV = 20; E = BAR / DIV

def compose(S):
    harp, bass, pad, D, K, CH_, BL, RT = S.harp, S.bass, S.pad, S.D, S.K, S.CH, S.BL, S.RT
    def PIPE(t, m, d, g=.5, **kw): S.rd(t, m, d, g, att=.12, pan=.08, **kw)
    segs = STORY + REFL; ends = [s for s, _ in segs[1:]] + [90.5]
    for (s, key), e in zip(segs, ends):
        if key in CH: pad(max(0, s - .1), e + .15, CH[key], GAIN[key] * (.86 if 29.0 <= s < 60.0 else .8 if s >= 73.0 else .95))
    for (s, key), e in zip(segs, ends):
        bass(max(0, s - .1), e + .2, 43, .18 if key == 'H' else .55 if s >= 60 else .64, att=2.4 if s == 0 else 1.0)
    # six full measures of three; the remnant of two stays empty
    for b in range(0, 18):
        for k in range(6):
            t0 = round(b * BAR + 3 * k * E, 4)
            if t0 < 2.5 or (10.0 <= t0 < 13.4) or (32.6 <= t0 < 36.5) or (74.4 <= t0 < 80.5) or t0 >= 85.0: continue
            v = .030 if t0 < 19 else .038 if t0 < 49 else .045 if t0 < 62 else .034
            if k % 2 == 0: D(t0, v)
            else: K(t0, v * .75)
            if 36.5 <= t0 < 49.4 or 80.5 <= t0 < 85.0: RT(t0 + 2 * E, .22, 'tick', pan=.2)
    # the harp: a walking figure through each full measure, thinning under the blemish
    FIG = (67, 74, 72, 69, 76, 74)
    for b in range(0, 17):
        for k in range(6):
            t0 = round(b * BAR + 3 * k * E + E, 4)
            if t0 < 1.0 or (10.0 <= t0 < 15.8) or (32.6 <= t0 < 36.5) or (74.4 <= t0 < 80.5) or t0 >= 85.0 or k % 2 and t0 < 19: continue
            harp(t0, FIG[(k + b) % 6], 2.2, .045 if t0 < 60 else .040, pan=-.12 + .05 * k)
    # the pipe: the phrases of the telling
    for t, m, d, g in ((0.59, 67, 1.0, .34), (1.29, 74, 1.4, .36), (2.59, 72, .8, .30), (3.19, 74, .9, .30), (5.07, 76, .8, .30), (5.75, 74, 1.3, .34), (8.51, 72, .45, .28), (8.91, 67, 1.1, .34),
                       (13.62, 69, 1.1, .28), (14.90, 72, .9, .30), (15.82, 79, 1.6, .40), (17.80, 74, 1.2, .30),
                       (19.60, 64, 1.0, .26), (21.98, 69, .8, .28), (22.76, 67, 1.6, .26), (25.68, 72, 1.1, .30), (26.92, 74, .7, .30), (28.02, 79, 1.2, .38),
                       (29.66, 74, 1.0, .32), (31.22, 79, 1.4, .40),
                       (36.74, 72, .5, .28), (37.22, 74, .8, .30), (38.08, 76, .7, .30), (38.80, 74, .7, .28), (40.56, 72, 1.2, .34), (41.78, 76, 1.0, .32), (42.94, 79, 1.2, .34),
                       (46.28, 72, .8, .26), (47.42, 69, 1.4, .30), (50.08, 74, 1.3, .30), (52.30, 72, .5, .28), (52.70, 67, 1.4, .34),
                       (54.92, 67, .5, .30), (55.44, 72, .5, .34), (55.86, 79, 1.0, .40), (56.88, 74, .8, .32), (57.68, 76, .8, .34), (58.46, 79, 2.6, .44)):
        PIPE(t, m, d, g)
    # the blemish and its answers
    PIPE(10.14, 66, 1.4, .34); harp(10.14, 54, 2.6, .10); PIPE(11.92, 66, .9, .22)                         # 'unclean'
    harp(15.82, 67, 3.0, .11); harp(15.82, 79, 3.0, .09); BL(15.84, 91, .14, ring=2.0, pan=.2)             # 'clean': G
    for t in (32.76, 33.68, 34.38): harp(t, 66, 1.8, .11); harp(t, 54, 1.8, .08)                           # 'blind, lame, maimed'
    harp(36.60, 55, 3.0, .11); harp(36.62, 67, 3.0, .10)                                                    # answered: G
    for t in (5.07, 31.22, 40.56, 55.86): BL(t, 91, .13, ring=2.0, pan=.2)
    for k, m in enumerate((67, 71, 74, 79)): harp(60.3 + .3 * k, m, 3.4, .10, pan=-.08 + .05 * k)
    # reflection
    for t, m, g in ((62.0, 67, .09), (63.34, 71, .09), (64.08, 74, .11), (65.72, 64, .08), (66.18, 66, .07), (68.52, 67, .08), (69.32, 71, .09), (70.08, 74, .11), (70.64, 79, .10), (73.4, 71, .08)): harp(t, m, 3.0, g)
    PIPE(64.08, 79, 1.2, .34); PIPE(70.08, 74, 1.6, .34)
    PIPE(74.54, 66, 1.6, .32); harp(74.54, 54, 3.0, .10)                                                    # 'leftovers': the blemish
    for t, m in ((75.94, 62), (77.04, 64), (78.10, 62), (78.78, 66)): harp(t, m, 2.2, .07)
    CH_(80.0, 89.5, [55, 59, 62, 67, 71, 74, 79, 83], .15, vowel='a', att=1.4, rel=2.8)
    harp(80.60, 67, 3.0, .10); PIPE(81.12, 79, 1.8, .34); BL(81.14, 91, .17, ring=2.2, pan=.2)              # 'best': G, whole
    harp(82.08, 71, 2.6, .08); harp(82.62, 62, 2.6, .08)
    # the question
    PIPE(85.20, 69, 1.0, .30); harp(85.70, 71, 3.0, .10); harp(86.00, 74, 3.0, .11); PIPE(86.52, 74, 1.6, .34)
    harp(87.6, 67, 3.0, .12); harp(88.2, 71, 3.0, .12); harp(88.7, 79, 3.4, .14); PIPE(88.72, 79, 3.0, .42); BL(88.74, 91, .15, ring=2.2, pan=.25)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep112/'
    cfg = {'oud': (1.6, 11, .12, 2.2), 'reed': (3.0, 12, .34, 1.6), 'bass': (1.0, 13, .0, .8), 'daf': (1.1, 14, .10, 1.5), 'pad': (4.0, 15, .5, .36), 'harp': (3.0, 16, .35, 1.3)}
    S = Score(seed=112, out=out, bar=BAR, div=DIV, cfg=cfg)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
