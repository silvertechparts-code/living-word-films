# Shared timing and place data for Episode 106 (Leviticus 16): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep106_words.json), the shot boundaries B, the light runs and the places of the story
# (the dwelling with the cloud resting on it at the middle of the camp, the veil and the ark behind it, the laver and the altar, the court with the bull, the two goats and the people, the plain west of the camp where the live goat is led away).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 9.5, "b1": 17.0, "b2": 24.0, "c1": 30.3, "c2": 35.5, "d1": 41.8, "d2": 48.8, "h1": 62.0, "h2": 69.0, "h3": 73.6, "h4": 78.4, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep106_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (34): 1 dawn (after the death of Aaron's sons: the quiet court at dawn), 2 lord (the LORD said: the cloud over the dwelling), 3 must (Aaron must not enter: Aaron stops at the entrance), 4 veil (behind the veil), 5 die (or he will die: Aaron steps back)
# 6 once (He may enter once a year: sunrise), 7 bathed (bathed, in sacred linen: at the laver), 8 bull (with a bull), 9 himself (as a sin offering for himself)
# 10 goats (He takes two goats from the community), 11 lots (and casts lots), 12 forlord (one for the LORD), 13 azazel (one for Azazel)
# 14 incense (Aaron takes incense and coals), 15 inside (inside the veil), 16 blood (and sprinkles blood), 17 cover (before the cover)
# 18 offers (He offers the LORD's goat), 19 people (for the people), 20 purify (and purifies the sanctuary)
# 21 lays (Aaron lays), 22 hands (both hands on the live goat), 23 confess (and confesses), 24 sins (all Israel's sins over it)
# 25 man (A man leads the goat), 26 wild (into the wilderness), 27 carries (and it carries their sins), 28 isolated (to an isolated place), 29 gone (the empty plain)
# 30 law (A lasting law), 31 tenth (on the tenth day of the seventh month), 32 humble (humble yourselves and do no work), 33 cleansed (On this day you are cleansed), 34 before (from all your sins before the LORD)
B = [0.0, 2.45, 3.75, 5.15, 7.6, 9.4, 11.1, 13.0, 15.25, 16.9, 18.9, 20.6, 21.95, 23.9, 26.05, 27.45, 28.6, 30.2, 31.8, 32.8, 35.4, 36.9, 38.2, 39.3, 41.7, 43.1, 44.5, 46.0, 47.7, 48.7, 50.3, 52.5, 55.1, 56.6, 62.9]
SHOT_IDS = ['dawn', 'lord', 'must', 'veil', 'die', 'once', 'bathed', 'bull', 'himself', 'goats', 'lots', 'forlord', 'azazel', 'incense', 'inside', 'blood', 'cover', 'offers', 'people', 'purify',
            'lays', 'hands', 'confess', 'sins', 'man', 'wild', 'carries', 'isolated', 'gone', 'law', 'tenth', 'humble', 'cleansed', 'before']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the court at dawn (the rite begins in the half-light), the rite in the morning, the goat is led away in the low golden light of the sunrise and the people stand in it
RUNS = [(0.0, 9.4, 'DAWN'), (9.4, 30.2, 'MORN'), (30.2, 41.7, 'GOLD'), (41.7, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
AP = (3.75, 11.05)                  # Aaron at the altar
LAV = (4.58, 9.8)                   # where Aaron stands at the laver
EN = (4.55, 9.85)                   # the entrance of the dwelling (Aaron stops there)
BUL = (3.0, 11.6)                   # the bull
AB = (3.55, 11.3)                   # Aaron beside the bull
GL = (4.3, 11.75); GA = (5.0, 11.7) # the LORD's goat and the goat for Azazel (standing side by side in the court)
AL = (4.35, 11.25)                  # Aaron with the lots
GOATA_PATH = [(5.0, 11.6), (3.2, 12.3), (1.0, 12.0), (-1.6, 10.9), (-4.2, 9.2), (-6.6, 7.6)]   # the way of the live goat over the plain to the west
