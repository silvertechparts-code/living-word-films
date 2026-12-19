# Shared timing and place data for Episode 104 (Leviticus 14): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep104_words.json), the shot boundaries B, the light runs and the places of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering, the priest's place south of the altar, the lone shelter of Episode 103 at the east edge where the healed man waits on a low rock, the flat stone with the cage, the basin, the cedar, the scarlet yarn and the hyssop,
# the washing pond east of the camp, the tent of the healed man, the eighth-day offering at the altar). One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 8.9, "b1": 16.1, "b2": 27.0, "c1": 32.9, "c2": 40.8, "d1": 49.8, "d2": 55.9, "h1": 62.0, "h2": 67.5, "h3": 72.0, "h4": 78.4, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep104_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (44): 1 lord (the LORD gave), 2 law (the law: Aaron listens), 3 healed (a skin disease is healed: the man on the rock), 4 priest (the priest goes out to the person), 5 outside (outside the camp: the priest arrives)
# 6 ifhealed (if he is healed), 7 orders (the priest orders), 8 birds (two live clean birds: the cage), 9 cedar, 10 yarn (scarlet yarn), 11 hyssop
# 12 onebird (one bird), 13 killed (is killed over fresh water: the basin), 14 dips (the priest dips the live bird), 15 bundle (with cedar, yarn and hyssop), 16 blood (in the blood), 17 sprinkles (sprinkles him), 18 seven (seven times)
# 19 declares (he declares him clean), 20 lets (and lets the living bird), 21 fly (fly: the bird takes off), 22 open (into the open country)
# 23 washes (the pond), 24 shaves, 25 bathes, 26 enters (he may enter the camp), 27 stay (stay outside his tent), 28 sevendays (for seven days: seven shoots)
# 29 eighth (on the eighth day), 30 lambs, 31 flour, 32 oil, 33 puts (the priest puts), 34 bloodoil (blood and oil: the bowl), 35 ear, 36 thumb, 37 toe
# 38 poor (if he is poor), 39 lamb1 (one lamb), 40 doves (two turtledoves or pigeons), 41 instead
# 42 atone (the priest makes atonement), 43 clean (and he is clean), 44 end (welcomed: the camp in the evening light)
B = [0.0, 1.3, 2.45, 4.55, 6.75, 8.9, 9.75, 10.55, 12.5, 13.4, 14.35, 16.1, 17.2, 18.8, 20.6, 22.9, 24.15, 25.3, 27.0, 28.7, 29.65, 30.6, 32.9, 33.85, 34.55, 35.7, 36.85, 38.2, 40.8, 41.65, 42.65, 43.5, 44.35, 45.25, 46.3, 47.4, 48.0, 49.8, 51.0, 52.4, 54.3, 55.9, 58.5, 59.7, 62.9]
SHOT_IDS = ['lord', 'law', 'healed', 'priest', 'outside', 'ifhealed', 'orders', 'birds', 'cedar', 'yarn', 'hyssop', 'onebird', 'killed', 'dips', 'bundle', 'blood', 'sprinkles', 'seven',
            'declares', 'lets', 'fly', 'open', 'washes', 'shaves', 'bathes', 'enters', 'stay', 'sevendays', 'eighth', 'lambs', 'flour', 'oil', 'puts', 'bloodoil', 'ear', 'thumb', 'toe',
            'poor', 'lamb1', 'doves', 'instead', 'atone', 'clean', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run (the ceremony in the morning light, the bird released in gold, the washing in the morning, the seven days at sunset, the eighth morning at dawn, the offering in the morning, the atonement in gold, the evening of welcome at sunset)
RUNS = [(0.0, 4.55, 'GOLD'), (4.55, 16.1, 'MORN'), (16.1, 32.9, 'GOLD'), (32.9, 36.85, 'MORN'), (36.85, 38.2, 'GOLDS'), (38.2, 40.8, 'SUNSET'), (40.8, 42.65, 'DAWN'), (42.65, 55.9, 'MORN'), (55.9, 59.7, 'GOLD'), (59.7, 62.9, 'SUNSET')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z). the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling stands in the middle.
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
AP = (3.75, 11.05)                  # Aaron the priest at the altar (the same place as in Episodes 99-103)
EXP = (4.16, 11.12)                 # where a person stands before the priest at the altar (the eighth-day offering)
LS = (8.4, 10.45); LSM = (7.7, 10.55)     # the lone shelter outside the camp (Episode 103), opening west
RK = (7.95, 10.85)                  # the low rock where the healed man sits before the shelter
PRI = (7.2, 11.12)                  # where the priest stands outside the camp (he faces the flat stone, south of him, for the rite)
MAN = (7.85, 11.0)                   # where the healed man stands before the priest (east of him)
SL = (7.2, 11.4)                    # the flat stone with the cage, the basin and the bundle
POND = (8.2, 8.4)                   # the washing pond east of the camp (WASH of the earlier chapters)
TENT1 = (6.25, 10.44)               # the tent of the healed man (ring tent 1, on the east side of the camp)
TS = (7.0, 10.3)                    # where he sits outside his tent
