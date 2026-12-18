# Shared timing and place data for Episode 101 (Leviticus 11): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep101_words.json), the shot boundaries B, the light runs and the places of the camp
# (the dwelling with the cloud resting on it, Moses and Aaron before it, a family at a low table in the yard to the south, the living creatures of the chapter: ox, sheep and goat (divided hoof, chew the cud), camel, hare and pig (unclean), fish, birds, locusts).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 6.1, "b1": 12.3, "b2": 24.5, "c1": 31.3, "c2": 38.4, "d1": 46.1, "d2": 52.9, "h1": 62.5, "h2": 70.3, "h3": 75.5, "h4": 81.5, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep101_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (40): 1 lord (the LORD told), 2 moses, 3 aaron, 4 living (these are the living creatures), 5 eat (you may eat: the table), 6 land (of land animals), 7 hoof (divided hoof), 8 cud (and chews the cud),
# 9 camel (the camel), 10 hare (and the hare), 11 nohoof (chew the cud but have no divided hoof), 12 uncl1 (so they are unclean), 13 pig (the pig), 14 pighoof (has a divided hoof), 15 nochew (but does not chew the cud), 16 uncl2 (so it is unclean),
# 17 water (of water creatures), 18 fins (all with fins and scales), 19 without (those without are loathsome), 20 birds (some birds), 21 unclean (named as unclean), 22 vulture, 23 kite, 24 crow, 25 owl,
# 26 insects (of winged insects), 27 legs (with jointed legs for hopping), 28 locusts (like locusts), 29 crickets (and crickets), 30 eaten (may be eaten), 31 carcass (touching the carcass), 32 animal (of an unclean animal), 33 person (makes a person unclean),
# 34 evening (until evening), 35 iamlord (I am the LORD your God), 36 make (make yourselves holy), 37 holy (because I am holy), 38 egypt (I brought you up from Egypt), 39 god (to be your God), 40 dusk (the family at the lamp)
B = [0.0, 1.25, 2.15, 3.0, 4.9, 6.0, 8.8, 9.9, 11.6, 13.0, 14.45, 16.1, 18.0, 19.1, 20.0, 21.7, 23.7, 26.5, 28.4, 30.7, 32.5, 34.3, 35.15, 35.95, 36.85, 38.2, 40.3, 42.2, 43.0, 44.3, 45.9, 47.4, 49.1, 50.8, 52.5, 54.6, 56.0, 57.8, 59.4, 60.9, 62.9]
SHOT_IDS = ['lord', 'moses', 'aaron', 'living', 'eat', 'land', 'hoof', 'cud', 'camel', 'hare', 'nohoof', 'uncl1', 'pig', 'pighoof', 'nochew', 'uncl2', 'water', 'fins', 'without', 'birds',
            'unclean', 'vulture', 'kite', 'crow', 'owl', 'insects', 'legs', 'locusts', 'crickets', 'eaten', 'carcass', 'animal', 'person', 'evening', 'iamlord', 'make', 'holy', 'egypt', 'god', 'dusk']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run (golden hour for the words of the LORD, morning light for the land animals, pale haze for the birds, the dusty amber of the insects, sunset for the evening, soft gold for the holy, dusk for the last picture)
RUNS = [(0.0, 6.0, 'GOLD'), (6.0, 30.7, 'MORN'), (30.7, 38.2, 'HAZE'), (38.2, 45.9, 'LOCU'), (45.9, 52.5, 'SUNSET'), (52.5, 60.9, 'GOLDS'), (60.9, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z). the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling stands in the middle.
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# Moses and Aaron before the dwelling (the same places as in Episode 100): Moses west (MP), Aaron east (AP)
AP, MP = (3.75, 11.05), (3.2, 10.95)
