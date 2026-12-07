"""SCORE BRIEF - Episode 83, Exodus 33 'Face to Face' (rule 25: every story gets its own score).
Story + mood: a loss that turns into nearness.  "I will not go with you" - the people mourn and lay down their ornaments; Moses pitches the tent outside the camp; the pillar of cloud comes down at its door;
the LORD speaks with Moses face to face, as one speaks to a friend; Moses prays; the answer: "my presence will go with you, and I will give you rest"; Moses will not go up without him; "show me your glory" -
"you cannot see my face, but you will see my back".  Grave at first, then hushed and close; the warmth is small and near, never spectacle.
Palette: BOWED BASS (A drone, F# under the insistence), GLASS PAD (A minor 7 open, a Bb cluster for "stiff-necked", A major add9 for the cloud and the answer, sus2 for "you cannot see my face"),
solo REED (the lament, the friend phrase, the prayer, the answer "rest"), HARP (the descending light of the cloud, broken chords for the friend, the rising glory line, the reflection arpeggios),
OUD (the tent walk, three sparse notes a bar), very few TOMS (a far one at "not go with you", a heartbeat under "do not make us go up", one soft hit at "glory" and at "face"), a few ZILS (the rings laid down).
No frame-drum groove at all.  NO shared seed / mode / meter with Ep80 (6/8, D Phrygian-dominant), Ep81 (4/4 at 96, G Mixolydian) or Ep82 (5/4 at 120, E Phrygian / E major):
seed 83, A Aeolian -> A Dorian (the tent) -> A major (cloud, friend, answer, reflection), 3/4 at 72 bpm, bar 2.5 s (lands on 60 / 85 / 90 s exactly), quarter = 0.8333 s, eighth = 0.4167 s.
Arc (bar = 2.5 s):  bars 0-1 (0-5) hook: bowed A, a far reed A-G, A minor 7 glass, one far tom at "not go with you" (4.6);  bars 2-3 (5-10) "stiff-necked people" (6.5): a Bb cluster against the A;
bars 3-5 (9.2-15) the people mourn: the reed lament A-G-E-D-C, low harp, three zils for the rings laid down (12.4-13.7);  bars 6-7 (15-20) the tent outside the camp: the oud walk A-E-D (Dorian),
cloth, far taps, the reed A-B, open fifths A-E-A on "the tent of meeting" (18.1);  bars 8-9 (20-25) the cloud comes down: the pad swells to A major at 20.4, the harp falls A5-E5-C#5-A4 (21.5-22.7);
bars 10-11 (25-30) face to face: broken A major chords in the harp, the reed E5-C#5-A4 (25.2 / 27.4 "friend" / 28.4);  bars 12-14 (30-37.5) Moses prays: F#m - D - A, rising harp, the reed C#5-D5-E5-C#5;
bars 15-17 (37.5-45) the answer: a big A major add9 at 38.4, the harp rises at "my presence will go with you" (40.6), the reed A4 under "rest" (42.9);  bars 18-19 (45-50) Moses will not go up: bass on F#,
F#m, a quiet heartbeat (46.7 / 47.6), firmer at 48.9-50.1, the reed D-C#-B, a short roll into 52.4;  bars 20-22 (50-57.5) "show me your glory": hush (A sus2), the harp climbs to C#6 and the pad opens to A major add9 at 54.3,
then it thins for "you cannot see my face" (A sus2, a reed B4, one soft tom at 57.3);  bars 22-23 (57.5-60) "you will see my back": the harp falls E-C#-A-C# like light going by and the pad settles on A major;
bars 24-33 (60-85) reflection: A - A - F#m - D - E - A - F#m - D - E - A, harp arpeggios in 3/4, glass pad, soft bass, NO drums, a small reed answer after "rest" (81.5);
bars 34-35 (85-90) the question: a held A add9 chord, two harp notes (A5 at 86.7, C#6 at 88.1: a small rising third).
Run:  python3 score_ep83.py OUTDIR/        (seed 83)
"""
import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

def compose(S):
    tm, oud, harp, rd, bass, pad, D, K, Z, TM = S.tm, S.oud, S.harp, S.rd, S.bass, S.pad, S.D, S.K, S.Z, S.TM
    E = S.E          # eighth = .4167 s (3/4: six eighths to the bar)
    # ---------- the hook: bars 0-1 (0-5) ----------
    bass(0.0, 5.6, 45, .9, att=2.6)                                  # bowed A2
    S.phrase([(1.0, 69, 1.4), (2.5, 67, 1.9)], .4)                   # a far reed A4 - G4 (the flat seventh: leaving)
    pad(0.6, 6.4, [45, 52, 57, 60, 67], .8)                          # A minor 7, open
    TM(4.6, .3, 55)                                                  # one far tom: "I will not go with you"
    # ---------- "a stiff-necked people": bars 2-3 (5-10) ----------
    bass(5.0, 9.9, 45, .85, att=1.2)
    pad(6.3, 9.8, [45, 46, 52, 58, 64], .72)                         # a Bb against the A: the hard word (6.5)
    harp(6.5, 45, 3.0, .5, pan=-.1)
    # ---------- the people mourn: bars 3-5 (9.2-15) ----------
    bass(9.8, 15.6, 45, .8, att=1.4)
    pad(9.5, 15.6, [45, 52, 57, 60, 64], .7)                         # A minor
    S.phrase([(9.7, 69, 1.4), (11.1, 67, 1.0), (11.5, 64, 1.9), (13.3, 62, 1.5), (14.5, 60, 1.6)], .44)   # the lament A-G-E-D-C
    harp(10.0, 45, 3.0, .5, pan=-.1); harp(12.0, 52, 3.0, .46); harp(14.0, 48, 3.0, .44, pan=.1)
    Z(12.4, .28); Z(13.1, .26); Z(13.7, .24)                         # the rings laid down
    # ---------- the tent outside the camp: bars 6-7 (15-20) ----------
    bass(15.0, 20.6, 45, .58, att=1.4)
    for b in (6, 7):
        t0 = tm(b); oud(t0, 57, 1.3, .36); oud(t0 + 2 * E, 64, 1.1, .27); oud(t0 + 4 * E, 62, 1.1, .3)       # A . E . D . (Dorian)
    D(tm(6), .4); K(tm(6, 2), .2); K(tm(6, 4), .2)                    # the tent pegs, far off
    S.phrase([(16.4, 69, 1.2), (17.8, 71, 1.4)], .3)                  # the reed A - B
    harp(18.1, 57, 3.2, .4); harp(18.7, 64, 3.2, .4, pan=.15); harp(19.3, 69, 3.2, .4, pan=.25)         # open fifths: "the tent of meeting"
    pad(17.8, 21.2, [45, 52, 57, 64], .6)
    # ---------- the cloud comes down: bars 8-9 (20-25) ----------
    bass(20.5, 30.0, 45, .85, att=1.8)
    pad(20.4, 27.5, [45, 52, 57, 61, 64, 69], .8)                    # A major: the cloud
    for i, m in enumerate((81, 76, 73, 69)): harp(21.5 + .4 * i, m, 3.0, .4 - .02 * i, pan=.25 - .08 * i)    # light falling A5-E5-C#5-A4
    # ---------- face to face: bars 10-11 (25-30) ----------
    S.phrase([(25.2, 76, 2.0), (27.4, 73, 1.2), (28.4, 69, 2.2)], .36)      # the friend phrase E5 - C#5 - A4
    for b in (10, 11):
        for e, m in ((0, 57), (2, 61), (3, 64), (4, 69)): harp(tm(b, e), m, 2.8, .3 + .02 * (e == 0), pan=.1 + .04 * e)
    # ---------- Moses prays: bars 12-14 (30-37.5): F#m - D - A ----------
    bass(29.9, 33.0, 42, .66, att=1.0); bass(32.5, 35.6, 38, .66, att=1.0); bass(35.0, 38.0, 45, .7, att=1.0)
    pad(30.0, 33.0, [42, 49, 54, 57, 61], .62); pad(32.5, 35.6, [38, 50, 54, 57, 62], .62); pad(35.0, 38.2, [45, 52, 57, 61, 64], .66)
    for b, notes in ((12, (54, 61, 66, 69, 73)), (13, (50, 57, 62, 66, 69)), (14, (57, 64, 69, 73, 76))):
        for n, m in enumerate(notes): harp(tm(b, n), m, 2.8, .28 + .02 * n, pan=.05 + .05 * n)
    S.phrase([(31.2, 73, 1.4), (33.2, 74, 1.1), (34.0, 76, 1.8), (36.6, 73, 1.8)], .36)                 # the prayer C#5 - D5 - E5 - C#5
    # ---------- the answer: bars 15-17 (37.5-45) ----------
    bass(37.5, 45.6, 45, .78, att=1.2)
    pad(38.4, 45.2, [45, 52, 57, 61, 64, 69, 73], .76)               # A major add9: "my presence will go with you"
    for i, m in enumerate((57, 61, 64, 69, 73, 76)): harp(40.6 + .35 * i, m, 3.4, .38 + .03 * i, pan=-.1 + .06 * i)
    rd(42.9, 69, 2.6, .46, att=.5)                                    # "I will give you rest": A4, long
    # ---------- Moses will not go up: bars 18-19 (45-50) ----------
    bass(45.0, 51.6, 42, .85, att=1.4)
    pad(45.0, 51.8, [42, 49, 54, 57, 64], .8)                         # F#m 7
    S.phrase([(46.5, 74, 1.6), (48.4, 73, 1.4), (50.0, 71, 1.8)], .46)                                   # D - C# - B
    for t, v in ((46.7, .38), (47.6, .32)): TM(t, v, 55)             # a quiet heartbeat
    for t, v in ((48.94, .5), (49.55, .56), (50.1, .6)): TM(t, v, 56)  # firmer: "do not make us go up from here"
    for i, (t, v) in enumerate(((51.4, .38), (51.75, .46), (52.05, .54), (52.35, .64))): TM(t, v, 58 - i)   # a short roll into "show me your glory"
    # ---------- "show me your glory": bars 20-22 (50-57.5) ----------
    bass(51.5, 57.7, 45, .8, att=1.0)
    pad(52.0, 54.2, [45, 52, 59, 64], .7)                             # A sus2: hush
    for i, m in enumerate((64, 69, 73, 76, 81, 85)): harp(53.7 + .34 * i, m, 3.0, .4 + .03 * i, pan=-.1 + .08 * i)   # the glory line climbs to C#6 (54.33)
    TM(54.33, .5, 52)
    pad(54.0, 56.4, [45, 52, 57, 61, 64, 69, 73], .8)                # A major add9, wide
    pad(56.2, 59.0, [45, 52, 59, 64, 71], .75)                        # thins: A sus2, "you cannot see my face"
    rd(56.4, 71, 1.6, .4, att=.5)                                     # B4
    TM(57.3, .3, 52)                                                  # "face"
    # ---------- "you will see my back": bars 22-23 (57.5-60) ----------
    pad(57.8, 63.0, [45, 52, 57, 61, 64, 69], .95)                    # the light goes by: A major settles
    for i, m in enumerate((85, 81, 76, 73)): harp(57.9 + .5 * i, m, 3.2, .45 - .02 * i, pan=.3 - .1 * i)      # C#6 - A5 - E5 - C#5
    # ---------- reflection: bars 24-33 (60-85), A major, no drums ----------
    bass(60.0, 84.9, 45, .62, att=2.4)
    pad(60.0, 67.0, [45, 52, 57, 61, 64, 69], .9); pad(67.0, 72.0, [42, 49, 54, 57, 61, 66], .88)
    pad(72.0, 77.0, [38, 50, 54, 57, 62, 66], .88); pad(77.0, 80.0, [40, 47, 52, 56, 59, 64], .9); pad(80.0, 85.5, [45, 52, 57, 61, 64, 71], .84)
    ROOT = {24: 57, 25: 57, 26: 54, 27: 50, 28: 52, 29: 57, 30: 54, 31: 50, 32: 52, 33: 57}         # A A | F#m D E | A F#m D E | A (octave 3)
    MIN = {54}
    for b in range(24, 34):
        r = ROOT[b]; third = 15 if r in MIN else 16; vel = .38 if b < 28 else .44 if b < 31 else .40
        for e, m in ((0, r), (2, r + 7), (3, r + 12), (4, r + third + 12)): harp(tm(b, e), m, 2.9, vel * (1.0 if e == 0 else .82), pan=.1 + .05 * e)
    rd(81.5, 73, 1.1, .5, att=.3); rd(82.6, 76, 1.2, .5, att=.3); rd(83.8, 81, 1.6, .44, att=.4)       # a small answer after "rest" (80.7): C#5 - E5 - A5
    # ---------- the question: bars 34-35 (85-90) ----------
    pad(85.0, 90.5, [45, 52, 57, 61, 64, 69, 76], .8)                 # A add9, held
    harp(86.7, 81, 3.2, .55, pan=.2); harp(88.1, 85, 3.0, .5, pan=.1)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep83/'
    S = Score(seed=83, out=out, bar=2.5, div=6)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
