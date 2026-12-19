# Shared timing and place data for Episode 105 (Leviticus 15): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep105_words.json), the shot boundaries B, the light runs and the places of the camp
# (the dwelling with the cloud resting on it at the middle of the camp, the ring of tents around it with a path of light from the dwelling to each doorway, the tent of the man on the east side with his stool and his bed mat, the tent of the woman on the west side with her stool and her bed mat,
# the washing basin, the pond east of the camp, the priest at the altar, the seven small lamps that count the seven days). One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 6.7, "b1": 17.7, "b2": 23.4, "c1": 29.8, "c2": 37.2, "d1": 42.6, "d2": 50.9, "h1": 62.0, "h2": 69.5, "h3": 74.3, "h4": 78.6, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep105_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (35): 1 lord (the LORD spoke: the dwelling at dusk), 2 spoke (the ring of tents, the light), 3 unclean1 (a person made unclean: the man at his door), 4 worship (he looks toward the dwelling)
# 5 man (a man with a discharge is unclean), 6 stool (whatever he sits on), 7 bed (or lies on), 8 touches (whoever touches it), 9 wash (must wash), 10 evening (unclean until evening)
# 11 cleansed (when he is cleansed), 12 waits (seven days: the seven lamps), 13 washes (his clothes), 14 bathes (in fresh water), 15 eighth (the eighth day: dawn), 16 brings (he brings), 17 doves (two turtledoves or pigeons), 18 priest (to the priest), 19 offers (who offers them for him)
# 20 woman (a woman's monthly period), 21 unclean2 (unclean for seven days), 22 same (the same rules), 23 bedseat (for bed and seat), 24 flow (a flow outside her period), 25 lasts (as long as it lasts), 26 stops (when it stops), 27 waitsw (she waits seven days), 28 brings2 (then brings two turtledoves), 29 pigeons (or pigeons), 30 atone (the priest makes atonement)
# 31 lordsaid (the LORD said), 32 keep (keep the Israelites apart), 33 sothat (so that they do not die through it), 34 defiling (by defiling my dwelling), 35 midst (in their midst: the light on every doorway)
B = [0.0, 1.5, 3.1, 5.1, 6.7, 9.5, 10.9, 12.6, 14.0, 14.9, 17.7, 19.0, 20.3, 21.0, 23.4, 24.3, 25.0, 26.5, 27.5, 29.8, 31.3, 33.7, 35.0, 37.2, 39.1, 42.6, 43.5, 45.3, 47.0, 48.1, 50.9, 52.3, 55.4, 57.5, 58.9, 62.9]
SHOT_IDS = ['lord', 'spoke', 'unclean1', 'worship', 'man', 'stool', 'bed', 'touches', 'wash', 'evening', 'cleansed', 'waits', 'washes', 'bathes', 'eighth', 'brings', 'doves', 'priest', 'offers',
            'woman', 'unclean2', 'same', 'bedseat', 'flow', 'lasts', 'stops', 'waitsw', 'brings2', 'pigeons', 'atone', 'lordsaid', 'keep', 'sothat', 'defiling', 'midst']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the camp at dusk with its lamps lit at the beginning and at the end, the man's days in the golden evening and the morning, the eighth day at dawn, the woman's days at sunset, her eighth day at dawn
RUNS = [(0.0, 6.7, 'DUSK'), (6.7, 17.7, 'GOLDS'), (17.7, 23.4, 'MORN'), (23.4, 27.5, 'DAWN'), (27.5, 29.8, 'MORN'), (29.8, 42.6, 'SUNSET'), (42.6, 45.3, 'DAWN'), (45.3, 50.9, 'MORN'), (50.9, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
AP = (3.75, 11.05)                  # the priest at the altar
EXP = (4.16, 11.12)                 # where a person stands before the priest
TENT1 = (6.25, 10.44); TS = (7.0, 10.3)     # the tent of the man (ring tent 1) and where he sits on his stool
MAT1 = (7.45, 10.62)                # his bed mat
TENT5 = (0.98, 9.07); WS = (1.5, 9.85)      # the tent of the woman (ring tent 5, on the west side) and where she sits on her stool
MAT2 = (1.0, 10.35)                 # her bed mat
BAS1 = (6.55, 11.3)                 # the washing basin near the man's tent
POND = (8.2, 8.4); PONDM = (7.75, 8.9)      # the pond east of the camp and the edge where he washes
