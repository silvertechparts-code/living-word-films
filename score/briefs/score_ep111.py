"""SCORE BRIEF - Episode 111, Leviticus 21 'Those Who Serve' (rule 25: every story gets its own score).
Story + mood: the LORD tells Moses to speak to the priests, the sons of Aaron (21:1); a priest must not make himself unclean for the dead, except for his closest family, mother, father, son, daughter, brother, an unmarried sister (21:1-3); they must not shave their heads, trim the edges of their beards or cut their bodies (21:5); they shall be holy to their God and not profane his name, because they bring the LORD's offerings, the food of their God (21:6); the high priest, anointed with oil and consecrated, has stricter rules still, not even for his father or mother (21:10-11); he must not leave the sanctuary, because the oil of his God's anointing is on him (21:12); 'I am the LORD who makes them holy', and Moses told this to Aaron, his sons and all Israel (21:15, 21:23-24).
Reflection: those who served at God's altar were held to a higher standard; it was never for show, they carried the people's gifts to God; maybe you serve others, as a parent, a teacher or a volunteer; serve with care, God himself makes you holy for it. Question: whom has God asked you to serve?
The feeling is THE CAREFUL STEP OF THOSE WHO CARRY. The story is in the LYDIAN SHARP-TWO mode on F (F G-sharp A B C D E): a seven-note mode with a raised second (G-sharp) and a raised fourth (B), the two STRANGE NOTES, here the notes of the HIGHER STANDARD: the second sits close above the home note, the fourth a tritone away. There is no G natural in the story.
The music is a TEN FOUR, the bar 5.0 s exactly (the quarter is 0.5 s, 120 to the minute), grouped 3+3+2+2: two long steps and two short ones, the walk of someone who carries a basket and does not hurry.
THE STEP: the FRAME DRUM is the priest's step: a dum at the start of each group and a tak on the last quarter of the long groups (dum . tak) and on the second quarter of the short ones (dum tak). It enters at 'the priests' (2.5), FALLS SILENT at 'unclean for the dead' (9.6-12.4), at 'cut their bodies' (23.0-24.7) and at 'not go near any dead body' (42.6-46.4): the step stops where the priest may not go. From the high priest (34.5) a BOWL marks the last short group of every bar: the oil.
THE STRANGE NOTES ANSWERED: the flute hangs B4 (the raised fourth) high and faint at 'mother' (45.9), the one thing the high priest may not do, and it is answered by C5 at 'makes them holy' (55.1): the LORD answers the strange note. In the reflection G-sharp resolves to A and B to C ('higher standard', 'makes you holy'), and the question opens on B4 again (85.3) and finds C5 at the very end (88.6).
METER: 10/4, quarter = 0.5 s (bar = 5.0 s exactly): bars 12 / 16 / 18 land on 60 / 80 / 90 s.
NO shared meter / mode with Ep80 (6/8 D Phrygian-dominant), Ep81 (4/4 G Mixolydian), Ep82 (5/4 E Phrygian), Ep83 (3/4 A Aeolian), Ep84 (12/8 F Lydian), Ep85 (7/8 C Dorian), Ep86 (9/8 E-flat major), Ep87 (11/8 D Lydian dominant), Ep88 (13/8 B-flat Mixolydian b6), Ep89 (10/8 F Dorian b2), Ep90 (8/8 B harmonic minor), Ep91 (6/4 A-flat harmonic major), Ep92 (2/4 F-sharp melodic minor), Ep93 (15/8 D-flat major pentatonic), Ep94 (7/4 G Hungarian minor), Ep95 (14/8 A suspended pentatonic), Ep96 (16/8 C double harmonic major), Ep97 (9/4 E Dorian #4), Ep98 (3/2 B-flat Lydian augmented), Ep99 (5/8 D Neapolitan major), Ep100 (17/8 D Hirajoshi), Ep101 (21/8 C Neapolitan minor), Ep102 (3/8 A-flat Ionian #5), Ep103 (11/4 C Locrian natural-six), Ep104 (19/8 E whole-tone), Ep105 (13/4 G octatonic), Ep106 (18/8 B Persian), Ep107 (23/8 B-flat Insen), Ep108 (27/8 A Locrian natural-two), Ep109 (25/8 C-sharp Kumoi), Ep110 (15/4 E-flat Hungarian major).
The Lydian SHARP-TWO mode (1 #2 3 #4 5 6 7) has not been used (Ep84 is plain Lydian, Ep87 Lydian dominant, Ep98 Lydian augmented, Ep110 Hungarian major with a flat seventh; this one has the raised second AND the raised fourth with a MAJOR seventh and no flat seventh); the bar of ten quarters has not been used (Ep89's 10/8 is five quarters; Ep105's 13/4 and Ep110's 15/4 are other counts).
Palette: the HARP (the telling, the strange notes, the arpeggios), the OUD (the low plain note, the rule), the low BASS DRONE (F2), the glass PAD, the FRAME DRUM (the step), the BOWL (the oil), the BELL (small, holiness), the FLUTE (the voice that answers), the CHOIR (the reflection, from 'carried'). Effects are the page's own: water poured at the laver, the steps of the carrier.
seed 111, 10/4, F Lydian sharp-two -> F major.
Times are the starts of the words in the narration (forced alignment of the real clips + PLACE: a1 .45, a2 7.5, b1 18.8, b2 25.4, c1 34.5, c2 41.4, d1 47.2, d2 53.6, h1 62.0, h2 68.0, h3 74.0, h4 80.0, i 85.2).
Run:  python3 score_ep111.py OUTDIR/        (seed 111)
"""

import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

# pad voicings (midi): F3 = 53, G-sharp3 = 56, A3 = 57, B3 = 59, C4 = 60, D4 = 62, E4 = 64, F4 = 65, G-sharp4 = 68, A4 = 69, B4 = 71, C5 = 72, D5 = 74, E5 = 76, F5 = 77
CH = {'P1': [53, 60, 65, 72, 77],                      # F open fifths: home, no third (the plain frame)
      'P2': [53, 60, 64, 69, 72],                      # F major seventh (F C E A C): the mode's own warm chord
      'P3': [56, 59, 62, 69, 74],                      # G-sharp B D A D: a diminished triad on G-sharp (the strict rule)
      'P4': [53, 59, 65, 71, 77],                      # F B F B F: the tritone stack (the dead, the dust)
      'P5': [57, 62, 65, 69, 74],                      # D minor, open (the dead, mourning)
      'P6': [52, 59, 64, 68, 71],                      # E major (E B E G-sharp B): the anointing, bright and strange
      'P7': [53, 57, 60, 62, 69],                      # F add six (F A C D): the warm room (the family, the offerings)
      'Ma': [53, 57, 60, 65, 69, 72, 77, 81],          # F MAJOR: HOME, where the strange notes are answered
      'Mb': [58, 62, 65, 70, 74, 77],                  # B-flat major
      'Mc': [60, 64, 67, 72, 76, 79],                  # C major
      'Md': [50, 57, 60, 65, 69],                      # D minor 7: 'maybe'
      'Me': [53, 57, 60, 64, 69, 72],                  # F major 7: the warm room
      'Mf': [55, 58, 62, 65, 70],                      # G minor 7
      'Mh': [58, 60, 65, 70, 72]}                      # B-flat suspended: 'maybe you serve'
ROOT = {k: 41 for k in list(CH) + ['H', 'Q']}          # the drone is F2 throughout
GAIN = {'P1': .74, 'P2': .72, 'P3': .66, 'P4': .66, 'P5': .70, 'P6': .70, 'P7': .76, 'Ma': .82, 'Mb': .76, 'Mc': .76, 'Md': .74, 'Me': .80, 'Mf': .74, 'Mh': .72}
BASS = {'H': .38, 'Q': .16}                            # bass-only hushes ('H' the drone alone)
STORY = [(0.0, 'P1'), (2.4, 'P2'), (5.8, 'P1'), (7.5, 'P2'), (9.1, 'P4'), (10.9, 'P5'), (12.0, 'P7'), (17.1, 'P2'),
         (18.8, 'P1'), (19.4, 'P3'), (23.0, 'P4'), (24.2, 'H'),
         (25.4, 'P7'), (26.5, 'P2'), (27.8, 'P3'), (29.3, 'P7'), (31.8, 'P2'), (33.9, 'H'),
         (34.5, 'P1'), (36.2, 'P6'), (38.5, 'P3'), (39.1, 'P1'), (40.5, 'H'),
         (41.4, 'P5'), (42.8, 'P4'), (44.9, 'P3'), (46.4, 'H'),
         (47.2, 'P7'), (48.2, 'P2'), (49.9, 'P6'), (52.0, 'P7'),
         (53.6, 'P1'), (54.9, 'P2'), (56.0, 'P7'), (58.0, 'P2'), (59.15, 'Ma'), (60.9, 'Ma')]
REFL = [(62.0, 'Ma'), (63.6, 'Mb'), (65.0, 'Ma'), (66.7, 'Me'), (68.6, 'Mc'), (70.0, 'Ma'), (72.0, 'Mb'), (73.0, 'Ma'),
        (74.6, 'Md'), (76.1, 'Mf'), (77.6, 'Mh'), (78.8, 'Ma'), (80.0, 'Mc'), (81.2, 'Mb'), (82.3, 'Me'), (83.8, 'Ma'), (85.2, 'Ma')]
BAR = 5.0; DIV = 10; E = BAR / DIV                     # the 10/4 bar, 5.0 s; the quarter, .5 s

def walk_gain(t):
    """loudness of the step (frame drum, the priest) at time t (None = silent)"""
    if t < 2.5 - 1e-6: return None                              # the step enters at 'the priests'
    if t < 9.6: return .030 + .012 * (t - 2.5) / 7.1
    if t < 12.4 - 1e-6: return None                             # unclean for the dead: silent
    if t < 23.0 - 1e-6: return .038                             # the family, the head, the beard
    if t < 24.7 - 1e-6: return None                             # cut their bodies: silent
    if t < 42.6: return .044                                    # holy to their God, the offerings, the high priest
    if t < 46.4 - 1e-6: return None                             # not go near any dead body, not even for his father or mother: silent
    if t < 62.0: return .050                                    # in the sanctuary, with the oil on him: stronger
    if t < 85.0: return .052
    return .036                                                 # the question: the step goes on, softer

def compose(S):
    harp, rd, bass, pad, D, K, W, CH_, FL, oud, BL, RT, TM = S.harp, S.rd, S.bass, S.pad, S.D, S.K, S.W, S.CH, S.FL, S.oud, S.BL, S.RT, S.TM
    def FLq(t, m, d, g, **kw): FL(t, m, d, g * .62, **kw)                                  # the flute sits well under the harp: it is a voice, not a lead

    # ---------- the chords and the drone ('H' = the drone alone)
    segs = STORY + REFL; ends = [s for s, _ in segs[1:]] + [90.5]
    for (s, key), e in zip(segs, ends):
        if key in CH: pad(max(0, s - .1), e + .15, CH[key], GAIN[key] * (.9 if 28.0 <= s < 43.0 else .86 if 43.0 <= s < 60.0 else .9 if 62.0 <= s < 78.0 else .78 if 78.0 <= s < 85.0 else .8 if s >= 85.0 else 1.0))
    for (s, key), e in zip(segs, ends):
        g = BASS.get(key, .56 if s >= 60 else .66)
        bass(max(0, s - .1), e + .2, ROOT[key], g, att=2.4 if s == 0 else 1.0)

    # ---------- THE STEP (bars 1-17): groups of 3+3+2+2 quarters, dum . tak in the threes and dum tak in the twos
    for b in range(0, 18):
        for q0, ln in ((0, 3), (3, 3), (6, 2), (8, 2)):
            t0 = b * BAR + q0 * E; v = walk_gain(t0)
            if v is not None:
                D(round(t0, 4), v); K(round(t0 + (2 if ln == 3 else 1) * E, 4), v * .70)
        # THE OIL: from the high priest the last short group of every bar is marked by the bowl
        tb = b * BAR + 8 * E
        if tb >= 34.0 and tb < 90.0 and not (42.6 <= tb < 46.4): W(round(tb, 4), 53, .10 if tb < 85 else .08, ring=2.4, pan=.1)

    # ---------- THE LORD TELLS MOSES TO SPEAK TO THE PRIESTS (0-7.5)
    oud(0.15, 53, 2.2, .22, pan=-.1)                                                        # before 'the LORD': one plain low F3
    harp(1.31, 65, 3.0, .10, pan=-.05); harp(1.52, 72, 3.0, .09, pan=.05)                   # 'Moses': F4, C5, a plain fifth
    harp(2.70, 69, 2.8, .09, pan=.05)                                                       # 'priests': A4, the warm third
    harp(3.66, 72, 2.6, .08, pan=-.05); harp(4.28, 65, 2.6, .08, pan=.05)                   # 'sons', 'Aaron': C5, F4
    oud(5.90, 53, 1.8, .19, pan=-.1); harp(5.99, 77, 3.4, .09, pan=.0)                      # 'keep': F3 and F5
    # ---------- NOT UNCLEAN FOR THE DEAD, EXCEPT THE CLOSEST FAMILY (7.5-18.8)
    harp(7.70, 64, 2.6, .08, pan=.0)                                                        # 'priest': E4
    harp(9.24, 68, 2.8, .08, pan=.05); oud(9.30, 56, 1.8, .16, pan=-.1)                     # 'unclean': G-sharp4 (the strange note) and G-sharp3
    W(10.06, 53, .13, ring=2.2, pan=.1)                                                     # 'dead': the bowl, and the step is silent
    oud(10.40, 59, 2.2, .17, pan=-.1)                                                       # B3, the tritone, alone
    harp(10.92, 57, 2.4, .07, pan=.0)                                                       # 'except': A3
    harp(11.60, 64, 2.4, .08, pan=-.05); harp(12.12, 69, 2.6, .09, pan=.05)                 # 'closest', 'family': E4, A4
    BL(12.40, 89, .14, ring=2.0, pan=.2)                                                    # 'family': one small bell
    for t, m, g in ((13.24, 69, .09), (13.96, 72, .09), (14.50, 65, .09), (15.08, 69, .09), (15.74, 72, .09)): harp(t, m, 2.6, g, pan=-.05 + .03 * (m % 3))   # mother, father, son, daughter, brother
    harp(16.54, 64, 2.4, .08, pan=.0)                                                       # 'unmarried': E4
    harp(17.18, 77, 3.2, .10, pan=.05); BL(17.22, 89, .16, ring=2.0, pan=.2)                # 'sister': F5 and a bell
    # ---------- THE HEAD, THE BEARD, THE BODY (18.8-25.4)
    harp(19.50, 68, 2.4, .08, pan=.05); oud(20.10, 59, 1.8, .16, pan=-.1)                   # 'shave': G-sharp4; 'heads': B3
    harp(20.94, 71, 2.4, .08, pan=.0); harp(21.50, 68, 2.4, .08, pan=.05)                   # 'trim', 'edges': B4, G-sharp4
    oud(22.16, 56, 1.8, .16, pan=-.1)                                                       # 'beards': G-sharp3
    W(23.16, 53, .13, ring=2.2, pan=.1)                                                     # 'cut': the bowl, and the step is silent
    oud(23.62, 52, 2.2, .17, pan=-.1); harp(24.00, 59, 3.0, .07, pan=.05)                   # 'bodies': E3 alone; B3 low
    # ---------- HOLY TO THEIR GOD, THE LORD'S OFFERINGS, THE FOOD OF THEIR GOD (25.4-34.5)
    harp(25.50, 65, 3.0, .09, pan=-.05); harp(25.92, 72, 3.0, .09, pan=.05)                 # 'they shall be holy': F4, C5
    BL(26.00, 89, .16, ring=2.0, pan=.2); RT(26.05, .5, 'pour', pan=.15)                    # 'holy': one small bell and water poured at the basin
    harp(26.70, 69, 2.6, .08, pan=.0)                                                       # 'their God': A4
    harp(27.90, 68, 2.4, .08, pan=.05); oud(28.60, 53, 1.8, .15, pan=-.1)                   # 'profane': G-sharp4; 'name': F3
    harp(29.98, 60, 2.6, .08, pan=-.05); harp(30.88, 65, 2.8, .09, pan=.05)                 # 'bring': C4; 'offerings': F4
    BL(31.05, 89, .14, ring=2.0, pan=.2)
    harp(32.12, 69, 2.8, .09, pan=-.05); harp(32.88, 72, 3.2, .10, pan=.05)                 # 'food': A4; 'God': C5
    FLq(32.90, 77, 2.6, .38, att=.3, vib=.004, vdel=.3, pan=.12)                            # 'God': F5, the voice that receives the food
    # ---------- THE HIGH PRIEST, ANOINTED, STRICTER RULES (34.5-41.4)
    oud(34.55, 53, 1.8, .19, pan=-.1)
    harp(34.70, 65, 2.8, .09, pan=-.05); harp(35.06, 72, 2.8, .09, pan=.05)                 # 'high priest': F4, C5
    harp(36.38, 68, 2.8, .09, pan=.05)                                                      # 'anointed': G-sharp4
    BL(37.38, 92, .15, ring=2.0, pan=.2)                                                    # 'oil': G-sharp6, a small bell
    harp(37.78, 71, 3.0, .09, pan=.05); harp(37.82, 64, 3.0, .08, pan=-.05)                 # 'consecrated': B4 and E4 (E major, bright)
    oud(39.20, 52, 1.8, .18, pan=-.1); harp(39.62, 59, 2.6, .07, pan=.0)                    # 'stricter': E3; 'rules': B3
    W(40.00, 56, .13, ring=2.2, pan=.1)                                                     # 'still': the bowl on G-sharp3
    # ---------- NOT GO NEAR ANY DEAD BODY, NOT EVEN FOR HIS FATHER OR MOTHER (41.4-47.2)
    oud(42.06, 53, 1.8, .16, pan=-.1)                                                       # 'go': F3
    harp(42.86, 59, 2.4, .08, pan=.05); oud(43.20, 47, 2.4, .17, pan=-.1)                   # 'dead': B3 and B2 (the tritone below)
    harp(44.06, 68, 2.4, .07, pan=.0)                                                       # 'not even': G-sharp4
    harp(45.00, 69, 2.6, .08, pan=.05)                                                      # 'father': A4
    FLq(45.92, 71, 3.0, .26, att=.5, vib=.005, vdel=.3, pan=.14)                            # 'mother': one high faint flute on B4, the strange note, not answered yet
    # ---------- HE MUST NOT LEAVE THE SANCTUARY: THE OIL IS ON HIM (47.2-53.6)
    oud(47.86, 53, 1.8, .16, pan=-.1)                                                       # 'leave': F3
    harp(48.26, 65, 2.8, .09, pan=-.05); harp(48.72, 72, 3.0, .10, pan=.05)                 # 'sanctuary': F4, C5
    BL(50.20, 92, .15, ring=2.0, pan=.2)                                                    # 'oil': G-sharp6
    harp(51.18, 68, 2.4, .08, pan=.05); harp(51.22, 71, 2.4, .08, pan=-.05)                 # 'anointing': G-sharp4 and B4, both strange notes
    harp(52.30, 69, 3.6, .11, pan=-.05); harp(52.32, 72, 3.6, .11, pan=.05)                 # 'on him': both resolve, G-sharp to A and B to C
    W(52.42, 53, .12, ring=2.4, pan=.1)
    # ---------- I AM THE LORD WHO MAKES THEM HOLY (53.6-62.0)
    oud(54.12, 53, 1.8, .17, pan=-.1)                                                       # 'the LORD'
    harp(54.60, 65, 2.8, .09, pan=-.05); harp(55.02, 72, 3.2, .10, pan=.05)                 # 'makes them holy': F4, C5
    FLq(55.10, 72, 3.0, .40, att=.25, vib=.004, vdel=.3, pan=.12)                           # C5: the strange note B of 'mother' is answered
    BL(55.08, 89, .16, ring=2.0, pan=.2)
    harp(56.06, 69, 2.6, .08, pan=.0); harp(57.40, 65, 2.6, .08, pan=-.05)                  # 'Moses', 'Aaron': A4, F4
    harp(58.10, 72, 2.6, .08, pan=.05)                                                      # 'sons': C5
    harp(59.22, 69, 3.0, .10, pan=-.05); harp(59.24, 77, 3.4, .10, pan=.05)                 # 'Israel': A4 and F5
    BL(59.40, 89, .16, ring=2.4, pan=.2)
    for k, (m, g) in enumerate(((65, .10), (69, .10), (72, .10), (77, .10))): harp(60.50 + .32 * k, m, 3.4, g, pan=-.08 + .05 * k)   # arrival: F4 A4 C5 F5
    BL(61.60, 89, .16, ring=2.0, pan=.2)

    # ---------- REFLECTION (62-85)
    oud(61.85, 53, 1.6, .20, pan=-.15)                                                      # before 'those': the low F3
    harp(62.52, 69, 3.0, .08, pan=.05)                                                      # 'served': A4
    BL(63.70, 89, .16, ring=2.0, pan=.2)                                                    # 'altar': one small bell
    harp(64.60, 65, 2.8, .08, pan=-.05)                                                     # 'held': F4
    harp(65.18, 71, 3.0, .08, pan=.05)                                                      # 'higher': B4, the strange note, hanging in the major chord
    harp(65.62, 72, 3.2, .10, pan=-.05); harp(65.64, 77, 3.2, .10, pan=.05)                 # 'standard': B resolves to C
    FLq(65.70, 81, 2.6, .38, att=.25, vib=.004, vdel=.3, pan=.12)                           # the flute answers on A5
    CH_(70.0, 79.0, [53, 60, 65, 69, 72, 77, 81], .21, vowel='a', att=1.4, rel=2.6)         # the choir on F major, from 'carried'
    harp(68.40, 64, 2.4, .07, pan=.05)                                                      # 'never for show': E4, open
    harp(70.02, 65, 2.8, .09, pan=-.05); harp(70.52, 69, 2.8, .09, pan=.05)                 # 'carried', 'people's'
    harp(70.94, 72, 3.0, .10, pan=-.05); BL(70.96, 89, .16, ring=2.0, pan=.2)               # 'gifts': C5 and a bell
    harp(71.46, 77, 3.4, .11, pan=.05)                                                      # 'God': F5
    harp(74.02, 62, 2.4, .07, pan=.0)                                                       # 'maybe': D4
    harp(74.60, 69, 2.6, .08, pan=-.05); harp(75.02, 72, 2.6, .08, pan=.05)                 # 'serve others'
    harp(75.68, 65, 2.4, .08, pan=.0); harp(76.66, 69, 2.4, .08, pan=-.05)                  # 'parent', 'teacher'
    harp(77.58, 72, 3.4, .10, pan=.05); FLq(77.62, 77, 2.6, .30, att=.3, vib=.004, vdel=.3, pan=.12)   # 'volunteer': C5 and the flute on F5
    harp(78.40, 67, 3.0, .08, pan=-.05); harp(78.42, 72, 3.0, .08, pan=.05)                 # open C and G
    # ---------- SERVE WITH CARE; GOD HIMSELF MAKES YOU HOLY FOR IT (80.0-85.2): the choir builds
    CH_(80.0, 88.5, [53, 60, 65, 69, 72, 77, 81, 84], .19, vowel='a', att=1.6, rel=2.8)    # the choir on F major
    harp(80.06, 65, 3.0, .09, pan=.0); harp(80.62, 72, 3.0, .09, pan=.05)                   # 'serve', 'care'
    harp(81.56, 69, 3.0, .09, pan=-.05)                                                     # 'God'
    for t, m, g in ((82.40, 65, .10), (82.60, 69, .10), (82.80, 72, .11)): harp(t, m, 3.0, g, pan=-.05)   # 'makes you holy': F4 A4 C5
    FLq(82.84, 77, 3.4, .46, att=.25, vib=.004, vdel=.3, pan=.12)                           # 'holy': F5
    BL(82.86, 89, .18, ring=2.0, pan=.2); BL(83.62, 101, .14, ring=2.2, pan=.25)
    # ---------- THE QUESTION (85.2-90): the flute asks, and the note finds its place at the very end
    oud(85.28, 53, 2.0, .19, pan=-.1)                                                       # 'whom': the low F3
    FLq(85.30, 71, 2.4, .34, att=.3, vib=.004, vdel=.3, pan=.12)                            # 'whom': B4, an open question
    harp(86.40, 65, 3.0, .10, pan=.05)                                                      # 'asked': F4
    harp(86.72, 69, 3.0, .11, pan=.05)                                                      # 'serve': A4
    harp(87.40, 65, 3.0, .12, pan=.05)
    harp(88.00, 69, 3.2, .13, pan=.05)
    harp(88.60, 77, 3.6, .15, pan=.05)
    FLq(88.62, 72, 3.0, .46, att=.3, vib=.004, vdel=.4, pan=.12)                            # C5 held to the end: the strange note found its place
    BL(88.70, 101, .16, ring=2.2, pan=.25)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep111/'
    cfg = {'oud': (1.6, 11, .12, 2.2), 'reed': (3.0, 12, .34, 1.6), 'bass': (1.0, 13, .0, .8), 'daf': (1.1, 14, .10, 1.5), 'pad': (4.0, 15, .5, .36), 'harp': (3.0, 16, .35, 1.3)}
    S = Score(seed=111, out=out, bar=BAR, div=DIV, cfg=cfg)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
