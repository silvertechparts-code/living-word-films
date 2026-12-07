"""SCORE BRIEF - Episode 84, Exodus 34 'Gracious and Merciful' (rule 25: every story gets its own score).
Story + mood: the second set of tablets.  The LORD tells Moses to cut two stone tablets like the first and to come up Sinai alone; he comes down in a cloud, stands with Moses and passes before him,
and PROCLAIMS his own name: "the LORD, the LORD, a God gracious and merciful, slow to anger, abounding in love and fidelity; forgiving wickedness, rebellion and sin, yet not declaring the guilty guiltless".
Moses bows; "go with us, though this is a stiff-necked people; forgive us, and take us as yours"; the covenant and the wonders; forty days and forty nights; the words written on the tablets;
Moses comes down with a face that shines, and does not know it; the people are afraid to come near.  The feeling is MERCY: patient, flowing, lit from within - not spectacle, not fear.
Palette: BOWED BASS (F drone; D, G, Bb under the prayer), GLASS PAD (F Lydian: the raised fourth B natural is "the light"; F minor for one breath at "does not declare the guilty guiltless"; F sus4 for "afraid to come near"),
solo REED (the name: a rising fourth for "the LORD, the LORD"; the MERCY THEME C5-A4-B4-C5 for "gracious and merciful" and again in the reflection), HARP (rolling triplet figures in 12/8 = mercy that keeps flowing; the
pass-by sweep across the stereo field at "passed before him"; the cascade up the Lydian scale at "wonders"; the pentatonic lines for the words written on the tablets), OUD (the chisel walk, the climb, the walk down),
K taps (the chisel on stone), two soft D pulses (the covenant), TWO low toms only (the guilty / the covenant), a few ZILS (the light of the face).
NO shared seed / mode / meter with Ep80 (6/8, D Phrygian-dominant), Ep81 (4/4 at 96, G Mixolydian), Ep82 (5/4 at 120, E Phrygian / E major) or Ep83 (3/4 at 72, A Aeolian -> A major):
seed 84, F LYDIAN with a short F minor shadow and a D minor / G minor bow, 12/8, dotted quarter = 96 (a four-beat bar of 2.5 s: lands on 60 / 85 / 90 s exactly), dotted quarter = .625 s, eighth = .2083 s.
Progression of the reflection (not the Ep83 I-vi-IV-V): F | Am7 | Bbmaj7 | F/C | Dm7 | Gm7 | C7sus4 | F | Bbmaj7#11 | F.
Arc (bar = 2.5 s):  bars 0-1 (0-5) hook: bowed F, a far reed C4 -> F4 (a rising fourth), Fmaj7 glass; bar 1 (2.5-5) "cut two stone tablets" (2.4-4.9): K chisel taps on the beat and an oud F-C;
bars 2-3 (5-10) "come up Mount Sinai alone" (5.1-7.0): the oud climbs F-C-D-E, a lone reed F4, one far harp C5;  bar 3+ (8.0-10.2) "came down in a cloud": the pad swells to F Lydian, the reed F4 breathes in;
bars 4-5 (10-15) "stood with Moses" / "passed before him" (11.7-12.8): the harp sweeps F4-A4-C5-E5-G5-B5 across the stereo field, left to right; a hush before the name;
bars 6-9 (15-25) THE NAME: reed F4 at "the LORD" (15.2) and C5 at "the LORD" (15.8), the pad opens to full Lydian, the MERCY THEME in the reed at "gracious and merciful" (16.4-18.2), harp triplet rolls, the bass rises F-A-Bb,
"abounding in love and fidelity" (19.9-21.9) on Bbmaj7#11 with the reed climbing E5-G5;  bars 10-11 (25-30) "forgives" (23.1) bell and a reed A4 answer;  "yet does not declare the guilty guiltless" (26.2-28.6): F minor, a reed Ab4,
one tom at "guilty" (27.4), then the pad turns back to F major at "guiltless" (27.9: the Ab becomes A);  bars 12-14 (30-37.5) Moses bows: Dm7 (the reed falls C5-A4-G4), Gm7 at "stiff-necked people" (33.5), F at "forgive us" (35.1) with the harp rising, "yours" (36.8) a high C6;
bars 15-17 (37.5-45) the covenant: F add9 at 39.7, a soft tom (40.2) and a wide harp chord, two D pulses a bar, the cascade F5 -> F6 for "wonders such as have never been done in all the earth", Bbmaj7#11 at 42.5;
bars 18-20 (45-52.5) forty days and forty nights: Dm9 for the days, then Csus / Am for the nights (47.6: darker, quieter), the bass long and low, three harp notes - one for each pair; "the words ... written on the tablets" (48.95-51.9): the pad opens to F add9 and
eight pentatonic harp notes F5 - G5 - A5 - C6 - D6 - F6 appear one by one like the lines of light;  bars 21-23 (52.5-60) he came down (53.3): the oud walks F4-D4-C4-A3; "his face was radiant" (54.3): the pad opens wide to F Lydian
and the harp glitters up to A6, a held reed F5, three zils; "though he did not know it" (55.9): thin, F-C only; "the people were afraid to come near" (57.6): F sus4, a reed Bb4 -> A4, unresolved until bar 24;
bars 24-33 (60-85) reflection: F - Am7 - Bbmaj7 - F/C - Dm7 - Gm7 - C7sus4 - F - Bbmaj7#11 - F, harp triplet rolls, glass pad, soft bass, NO drums;  the MERCY THEME returns in the reed at "gracious and merciful" (67.9) and climbs at
"slow to anger, abounding in love" (70.0-72.2);  Gm7 and a reed Bb4 -> A4 at "a failure you think God is angry about" (73.3-74.8);  C7sus4 -> F at "come back" (77.5-78.0), a reed rise A4-C5-F5 (78.1-80.4);  the theme once more, quietly (81.6-83.4);
bars 34-35 (85-90) the question: F add9 / Lydian held; the harp answers only after the voice - C6 (88.0), F5 (88.9): a falling fourth, settling.
Run:  python3 score_ep84.py OUTDIR/        (seed 84)
"""
import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

# four-note harp sets for the rolling triplet figure (low to high)
RS = {'F': [53, 60, 64, 69], 'Am7': [57, 64, 67, 72], 'Bb': [58, 65, 69, 74], 'F/C': [48, 60, 65, 69], 'Dm7': [50, 57, 60, 65],
      'Gm7': [55, 62, 65, 70], 'C7sus': [48, 55, 58, 65], 'Bb#11': [58, 64, 69, 74], 'Fadd9': [53, 60, 67, 72], 'Fup': [53, 57, 60, 65]}
PAT = [(0, 1, 2), (1, 2, 3), (0, 2, 3), (1, 3, 2)]       # which chord tones the three eighths of each dotted-quarter beat play

def compose(S):
    tm, oud, harp, rd, bass, pad, D, K, Z, TM = S.tm, S.oud, S.harp, S.rd, S.bass, S.pad, S.D, S.K, S.Z, S.TM
    E = S.E          # eighth = .2083 s (12/8: twelve eighths to the bar, four dotted-quarter beats of .625 s)

    def roll(bar, key, vel, beats=4, b0=0):
        """the flowing figure: three quick harp notes per dotted-quarter beat, the first slightly stronger"""
        ns = RS[key]
        for b in range(b0, b0 + beats):
            for j, idx in enumerate(PAT[b % 4]):
                harp(tm(bar, 3 * b + j), ns[idx], 2.6, vel * (1.0 if j == 0 else .78), pan=.0 + .06 * idx)

    # ---------- the hook: bars 0-1 (0-5) ----------
    bass(0.0, 5.6, 41, .9, att=2.4)                                  # bowed F2
    pad(0.4, 6.4, [41, 48, 53, 60, 64], .8)                          # F major 7, open
    S.phrase([(1.0, 60, 1.5), (2.4, 65, 2.2)], .38)                  # a far reed C4 - F4: a rising fourth, the call up the mountain
    # ---------- "cut two stone tablets like the first ones": bar 1 (2.5-5): the chisel ----------
    for b in range(4):
        K(tm(1, 3 * b), .20 + .02 * (b == 0)); oud(tm(1, 3 * b), 53 if b % 2 == 0 else 60, 1.0, .34 if b % 2 == 0 else .26)   # F . C . F . C on the beat
    K(tm(1, 7), .12); K(tm(1, 10), .12)                              # two soft off-beat taps: the chisel's glance
    # ---------- "come up Mount Sinai alone": bars 2-3 (5-10) ----------
    bass(4.9, 10.2, 41, .85, att=1.2)
    pad(5.2, 8.2, [41, 48, 55, 60, 64], .66)
    for i, m in enumerate((53, 60, 62, 64)): oud(5.0 + .625 * i, m, 1.2, .3 - .02 * i, pan=-.25 + .06 * i)         # F3 C4 D4 E4: the climb (Lydian)
    rd(6.5, 65, 2.0, .4, att=.3)                                     # F4 alone
    harp(7.3, 72, 3.0, .38, pan=.2)                                  # one far C5
    # ---------- "came down in a cloud": (8.0-10.2) ----------
    pad(8.0, 13.8, [41, 48, 57, 60, 64, 71], .82)                    # F Lydian: F C A C E B, the raised fourth is the light
    rd(8.1, 65, 3.2, .36, att=1.0)                                   # the reed breathes in on F4
    harp(9.3, 53, 3.0, .42, pan=-.1)
    # ---------- "stood with Moses ... passed before him": bars 4-5 (10-15) ----------
    bass(10.0, 15.2, 41, .82, att=1.4)
    rd(10.4, 72, 1.8, .34, att=.5)                                   # C5, standing
    for i, m in enumerate((65, 69, 72, 76, 79, 83)): harp(11.7 + .22 * i, m, 3.0, .36, pan=-.75 + .3 * i)         # F4 A4 C5 E5 G5 B5, left to right: "passed before him"
    # ---------- THE NAME: bars 6-9 (15-25) ----------
    bass(15.0, 17.7, 41, .9, att=.9); bass(17.4, 20.2, 45, .86, att=.9); bass(19.9, 22.8, 46, .88, att=.9)
    pad(15.1, 17.7, [41, 48, 57, 60, 64, 71, 76], .9)                # F Lydian, full: the name is spoken
    rd(15.2, 65, .75, .5, att=.12); rd(15.8, 72, .9, .52, att=.12)   # "the LORD" F4, "the LORD" C5: a rising fourth
    harp(15.2, 53, 3.0, .5, pan=-.1); harp(15.22, 60, 3.0, .4, pan=.05); harp(15.24, 69, 3.0, .36, pan=.2)     # the opening chord, broken a hair
    roll(6, 'F', .26, 4)
    S.phrase([(16.4, 72, 1.0), (17.05, 69, .75), (17.55, 71, .75), (18.05, 72, 1.7)], .46)                     # THE MERCY THEME: C5 A4 B4 C5, "gracious and merciful"
    pad(17.4, 20.2, [45, 52, 57, 60, 64, 67], .84)                   # Am7
    roll(7, 'Am7', .27, 4)
    pad(19.9, 23.0, [46, 53, 58, 62, 69, 76], .9)                    # Bb maj 7 #11: "abounding in love and fidelity"
    S.phrase([(19.95, 76, 1.2), (21.0, 79, 1.9)], .44)               # E5 - G5, climbing
    roll(8, 'Bb', .28, 4)
    # ---------- "forgives wickedness, rebellion and sin": bar 9 + (22.5-26) ----------
    pad(22.6, 26.3, [41, 48, 53, 60, 64, 67], .76)                   # back to F, add9: forgiven
    bass(22.5, 26.4, 41, .8, att=1.0)
    harp(23.1, 84, 3.2, .42, pan=.25)                                # a high bell on "forgives"
    rd(23.3, 69, 1.5, .4, att=.3); rd(24.7, 72, 1.5, .38, att=.3)    # A4 ... C5, the answer
    roll(9, 'F', .24, 4)
    # ---------- "yet does not declare the guilty guiltless": bars 10-11 (25-28.6) ----------
    pad(26.0, 28.3, [41, 48, 53, 56, 60], .86)                       # F minor: the shadow (Ab)
    rd(26.9, 68, 1.6, .4, att=.3)                                    # Ab4 over "declare"
    TM(27.42, .38, 50)                                               # one low tom at "guilty"
    pad(27.9, 31.4, [41, 48, 53, 57, 60, 67], .8)                    # and back to F major at "guiltless": the Ab becomes A
    bass(27.4, 32.6, 41, .72, att=.8)
    # ---------- Moses bows: bars 12-14 (30-37.5) ----------
    bass(29.8, 33.0, 38, .76, att=1.0); bass(32.4, 35.4, 43, .74, att=1.0); bass(35.0, 38.2, 41, .8, att=.9)
    pad(30.0, 33.0, [38, 45, 50, 53, 57, 60], .66)                   # Dm7: "Moses bowed to the ground"
    S.phrase([(30.3, 72, 1.2), (31.4, 69, 1.0), (32.3, 67, 1.4)], .38)                                          # the reed falls C5 - A4 - G4
    roll(12, 'Dm7', .22, 4)
    pad(32.5, 35.4, [43, 50, 55, 58, 62, 65], .68)                   # Gm7: "stiff-necked people" (33.5)
    roll(13, 'Gm7', .23, 4)
    pad(35.1, 38.6, [41, 48, 53, 57, 60, 64, 67], .76)               # F: "forgive us"
    for i, m in enumerate((53, 57, 60, 65, 69, 72)): harp(35.2 + .26 * i, m, 3.0, .3 + .02 * i, pan=-.1 + .06 * i)  # rises F3 ... C5
    harp(36.8, 84, 3.2, .44, pan=.2)                                 # "yours": a high C6
    # ---------- the covenant: bars 15-17 (37.5-45) ----------
    bass(38.0, 45.6, 41, .84, att=1.2)
    pad(39.7, 45.0, [41, 48, 57, 60, 64, 67, 72], .86)               # F add9
    TM(40.2, .34, 56)                                                # a soft tom at "covenant"
    for i, m in enumerate((53, 57, 60, 64, 67, 72)): harp(40.2 + .03 * i, m, 3.4, .4 - .02 * i, pan=-.2 + .08 * i)  # a wide chord, spread a hair
    for t in (40.0, 40.0 + 6 * E, 42.5, 42.5 + 6 * E): D(t, .26)     # two soft pulses a bar
    for i, m in enumerate((77, 79, 81, 83, 84, 86, 88, 89)): harp(41.1 + .3 * i, m, 2.8, .3 + .015 * i, pan=-.35 + .1 * i)   # the Lydian cascade F5 G5 A5 B5 C6 D6 E6 F6: "wonders"
    S.phrase([(41.2, 72, 1.3), (42.4, 76, 1.3), (43.5, 81, 2.2)], .4)
    pad(42.5, 46.0, [46, 53, 58, 62, 69, 76], .78)                   # Bb maj 7 #11 under "never been done in all the earth"
    # ---------- forty days and forty nights: bars 18-20 (45-52.5) ----------
    bass(45.4, 53.0, 41, .72, att=1.6)
    pad(45.8, 47.6, [38, 45, 50, 53, 57, 64], .66)                   # Dm9: the days
    harp(46.7, 69, 3.0, .34, pan=.15)                                # "days"
    pad(47.5, 50.0, [36, 43, 48, 55, 60, 64], .6)                    # C sus / Am: the nights, darker and quieter
    harp(47.75, 64, 3.2, .3, pan=-.15)                               # "nights"
    oud(48.3, 53, 1.8, .26); oud(49.4, 48, 1.8, .22)                 # two slow low notes: the long wait
    pad(48.9, 53.2, [41, 48, 53, 57, 60, 67, 72], .82)               # F add9: the words are written
    for i, m in enumerate((77, 79, 81, 84, 86, 89, 84, 81)): harp(49.2 + .36 * i, m, 3.0, .32 + .01 * (i % 3), pan=-.3 + .08 * i)   # F5 G5 A5 C6 D6 F6 ...: the lines of light
    # ---------- "when he came down": bars 21-22 (52.5-55) ----------
    for i, m in enumerate((65, 62, 60, 57)): oud(53.25 + .625 * i, m, 1.3, .3 - .02 * i, pan=-.2 + .08 * i)      # F4 D4 C4 A3: the walk down
    bass(52.8, 60.2, 41, .8, att=1.4)
    # ---------- "his face was radiant": bars 22-23 (55-60) ----------
    pad(54.1, 58.0, [41, 48, 57, 60, 64, 71, 76, 81], .98)           # F Lydian, wide open: the light
    rd(54.8, 77, 2.6, .46, att=.5)                                   # F5, held
    for i, m in enumerate((76, 81, 84, 88, 93)): harp(54.4 + .28 * i, m, 3.0, .32, pan=-.3 + .15 * i)           # glitter up to A6
    Z(54.9, .3); Z(55.3, .26); Z(55.8, .22)                          # the shining of the face
    pad(55.9, 57.9, [41, 48, 53, 60], .6)                            # "though he did not know it": thin, F and C
    harp(56.6, 77, 3.0, .3, pan=.1)
    pad(57.5, 60.4, [41, 48, 53, 58, 65], .76)                       # F sus4: "afraid to come near"
    rd(57.7, 70, 1.4, .38, att=.3); rd(59.0, 69, 1.8, .36, att=.4)   # Bb4 falls to A4, still unresolved
    # ---------- reflection: bars 24-33 (60-85), F Lydian / F major, no drums ----------
    bass(60.0, 84.9, 41, .62, att=2.4)
    pad(60.0, 62.6, [41, 48, 57, 60, 64, 71], .9)                    # F Lydian
    pad(62.5, 65.1, [45, 52, 57, 60, 64, 67], .86)                   # Am7
    pad(65.0, 67.6, [46, 53, 58, 62, 65, 69], .86)                   # Bb maj 7
    pad(67.5, 70.1, [41, 48, 53, 57, 60, 65], .88)                   # F / C
    pad(70.0, 72.6, [38, 45, 50, 53, 57, 60], .86)                   # Dm7
    pad(72.5, 75.1, [43, 50, 55, 58, 62, 65], .86)                   # Gm7
    pad(75.0, 77.7, [36, 43, 48, 55, 58, 65], .84)                   # C7 sus4
    pad(77.5, 80.1, [41, 48, 53, 57, 60, 64, 67], .9)                # F
    pad(80.0, 82.6, [46, 53, 58, 62, 64, 69], .86)                   # Bb maj 7 #11
    pad(82.5, 85.6, [41, 48, 57, 60, 64, 67], .84)                   # F add9
    for bar, key, vel in ((24, 'F', .27), (25, 'Am7', .27), (26, 'Bb', .27), (27, 'F/C', .27), (28, 'Dm7', .3), (29, 'Gm7', .3), (30, 'C7sus', .28), (31, 'F', .3), (32, 'Bb#11', .28), (33, 'Fadd9', .27)):
        roll(bar, key, vel, 4)
    S.phrase([(67.9, 72, 1.0), (68.55, 69, .7), (69.05, 71, .7), (69.55, 72, 1.3)], .46)                       # THE MERCY THEME at "gracious and merciful"
    S.phrase([(70.05, 76, 1.2), (71.05, 79, 1.7)], .42)                                                         # "slow to anger, abounding in love": E5 - G5, as in the story
    S.phrase([(73.3, 70, 1.5), (74.8, 69, 1.8)], .38)                                                           # a failure you carry: Bb4 - A4
    S.phrase([(78.1, 69, 1.0), (79.3, 72, 1.2), (80.4, 77, 1.9)], .42)                                          # "come back": A4 - C5 - F5, rising
    S.phrase([(81.6, 72, .8), (82.25, 69, .65), (82.75, 71, .65), (83.3, 72, 2.0)], .36)                       # the mercy theme once more, quietly
    # ---------- the question: bars 34-35 (85-90) ----------
    pad(85.0, 90.5, [41, 48, 57, 60, 64, 67, 72, 76], .8)            # F add9 / Lydian, held
    harp(88.0, 84, 3.2, .5, pan=.2); harp(88.9, 77, 3.0, .46, pan=.1)    # C6 - F5: a falling fourth, settling (after the voice)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep84/'
    cfg = {'oud': (1.6, 11, .12, 2.2), 'reed': (3.0, 12, .34, .78), 'bass': (1.0, 13, .0, 1.0), 'daf': (1.1, 14, .10, 1.5), 'pad': (4.0, 15, .5, .36), 'harp': (3.0, 16, .35, 1.4)}   # the rolling harp figure is busy: its bus sits lower than in Ep83 (2.0), the reed (the mercy theme) a little higher
    S = Score(seed=84, out=out, bar=2.5, div=12, cfg=cfg)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
