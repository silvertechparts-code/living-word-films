# Shared timing and place data for Episode 102 (Leviticus 12): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep102_words.json), the shot boundaries B, the light runs and the places of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering, two family homes in the yard south of it: a mother with her newborn son and a mother with her newborn daughter, the rows of stones that count the days, the lamb, the doves, the priest).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 6.1, "b1": 12.4, "b2": 16.2, "c1": 27.2, "c2": 33.6, "d1": 47.0, "d2": 51.6, "h1": 62.0, "h2": 67.4, "h3": 72.0, "h4": 78.6, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep102_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (40): 1 lord (the LORD told), 2 moses, 3 israel (to the Israelites: the yard with the two homes), 4 woman (a woman who gives birth), 5 son (if she bears a son), 6 unclean (she is unclean), 7 seven (for seven days: the seven stones),
# 8 period (as in her monthly period), 9 eighth (on the eighth day: the white stone), 10 baby (the baby boy), 11 circ (is circumcised: the family gathers), 12 waits (then she waits), 13 thirty3 (thirty-three more days: the row of stones),
# 14 purif (for her purification), 15 touch (she is not to touch: the altar), 16 holy (anything holy: the lampstand), 17 sanct (enter the sanctuary: she looks toward the dwelling), 18 complete (until the days are complete: the last stones),
# 19 daughter (if she bears a daughter), 20 doubled (the times are doubled), 21 weeks (two weeks), 22 sixty6 (then sixty-six days), 23 whenc (when the days are complete), 24 lamb (she brings a yearling lamb), 25 burnt (for a burnt offering),
# 26 pigeon (and a pigeon), 27 dove (or a turtledove), 28 purifoff (for a purification offering), 29 priest (to the priest), 30 entrance (at the entrance), 31 tent (of the tent of meeting), 32 atone (the priest makes atonement for her),
# 33 clean (and she is clean), 34 again (again), 35 afford (if she cannot afford a lamb), 36 twodoves (two turtledoves), 37 twopig (or two pigeons), 38 priest2 (and the priest makes atonement), 39 too (for her too), 40 home (the family at dusk)
B = [0.0, 1.3, 2.5, 3.7, 6.0, 7.5, 8.6, 10.0, 12.3, 13.4, 14.4, 16.1, 17.0, 18.6, 20.2, 21.7, 22.5, 24.0, 26.9, 28.3, 29.7, 30.7, 33.3, 35.3, 37.0, 38.3, 39.45, 40.4, 42.6, 43.7, 45.2, 46.9, 48.9, 50.2, 51.4, 53.6, 55.5, 57.0, 58.6, 60.0, 62.9]
SHOT_IDS = ['lord', 'moses', 'israel', 'woman', 'son', 'unclean', 'seven', 'period', 'eighth', 'baby', 'circ', 'waits', 'thirty3', 'purif', 'touch', 'holy', 'sanct', 'complete', 'daughter', 'doubled',
            'weeks', 'sixty6', 'whenc', 'lamb', 'burnt', 'pigeon', 'dove', 'purifoff', 'priest', 'entrance', 'tent', 'atone', 'clean', 'again', 'afford', 'twodoves', 'twopig', 'priest2', 'too', 'home']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run; the days pass in the changes of light (morning, afternoon, sunset); the eighth day begins at dawn; the offering is made in golden light; the last shot is dusk
RUNS = [(0.0, 3.7, 'GOLD'), (3.7, 7.5, 'MORN'), (7.5, 8.6, 'HAZE'), (8.6, 10.0, 'LOCU'), (10.0, 12.3, 'SUNSET'), (12.3, 14.4, 'DAWN'), (14.4, 17.0, 'MORN'), (17.0, 18.6, 'LOCU'), (18.6, 20.2, 'SUNSET'),
        (20.2, 22.5, 'HAZE'), (22.5, 26.9, 'GOLDS'), (26.9, 29.7, 'MORN'), (29.7, 30.7, 'LOCU'), (30.7, 33.3, 'SUNSET'), (33.3, 46.9, 'GOLD'), (46.9, 60.0, 'GOLDS'), (60.0, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z). the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling stands in the middle.
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the two homes in the yard south of the dwelling: the home of the mother of the son (H1, east) and the home of the mother of the daughter (H2, west); the mothers sit on their mats
H1 = (5.25, 11.55); H2 = (1.7, 11.0)
# the priest (Aaron) stands south-west of the altar, the woman who makes her offering stands before him
PRP, WMP = (3.75, 10.8), (4.4, 11.3)
# Moses and Aaron before the dwelling (the same places as in Episode 101): Moses west (MP), Aaron east (AP)
AP, MP = (3.75, 11.05), (3.2, 10.95)
