# Shared timing and place data for Episode 92 (Leviticus 2): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep92_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance, where the priests stand; the offering board to the west, the row of the oven, griddle and pan to the east). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.45, "a2": 9.16, "b1": 20.18, "b2": 27.67, "c1": 34.16, "c2": 39.5, "d1": 46.3, "d2": 54.05, "h1": 62.5, "h2": 69.36, "h3": 73.27, "h4": 80.53, "i": 85.4}
# shots (28): 1 hook (the thread of smoke from the altar up to the cloud), 2 told (the LORD told Moses), 3 grain (the sheaf of new grain), 4 flour (fine flour into the bowl), 5 oil (oil poured on it), 6 frank (frankincense on top),
# 7 brings (the giver brings the bowl to Aaron's sons), 8 sons (the priests), 9 handful (one takes a handful of flour and oil), 10 frank2 (with all the frankincense), 11 altar (laid on the altar as a token), 12 rest (the rest is for Aaron and his sons),
# 13 holy (most holy), 14 fire (from the LORD's offerings by fire), 15 oven, 16 griddle, 17 pan (the three ways to cook it), 18 unleav (unleavened, with oil), 19 noleav (no grain offering with ...), 20 leaven (leaven or honey: set aside),
# 21 salt (season with salt), 22 covenant (the salt of the covenant), 23 first (the first of the harvest), 24 roasted (new grain roasted from the ear), 25 crushed (crushed, with oil and frankincense), 26 priest (the priest burns the token portion),
# 27 frank3 (with all the frankincense), 28 lord (an offering to the LORD)
B = [0.0, 1.3, 2.55, 3.65, 5.0, 6.5, 9.1, 10.25, 12.65, 15.85, 17.4, 20.1, 23.05, 24.4, 27.55, 29.5, 30.75, 31.8, 33.9, 36.45, 39.4, 42.15, 45.9, 47.9, 50.5, 53.9, 56.55, 58.3, 62.9]
SHOT_IDS = ['hook', 'told', 'grain', 'flour', 'oil', 'frank', 'brings', 'sons', 'handful', 'frank2', 'altar', 'rest', 'holy', 'fire', 'oven', 'griddle', 'pan', 'unleav', 'noleav', 'leaven', 'salt', 'covenant', 'first', 'roasted', 'crushed', 'priest', 'frank3', 'lord']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 2.55, 'HAZE'), (2.55, 12.65, 'MORN'), (12.65, 31.8, 'GOLD'), (31.8, 50.5, 'GOLDS'), (50.5, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the offering board (west of the altar, where the giver prepares the gift), the oven, the griddle and the pan (east), the sheaf of new grain
BP = (2.35, 10.75)
OVEN, GRID, PAN = (5.15, 11.05), (5.8, 11.05), (6.4, 11.05)
SHEAF = (4.75, 10.7)
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'told': 1.0, 'flour': 3.69, 'oil': 5.45, 'frank': 6.57, 'brings': 9.54, 'sons': 10.3, 'handful': 13.38, 'frank2': 16.0, 'altar': 17.5, 'rest': 20.34, 'holy': 23.4, 'fire': 24.8,
     'oven': 28.15, 'griddle': 30.2, 'pan': 31.05, 'unleav': 31.87, 'noleav': 34.2, 'leaven': 37.4, 'salt': 40.9, 'covenant': 43.0, 'first': 46.5, 'roasted': 49.0, 'crushed': 50.58, 'priest': 54.2, 'frank3': 56.8, 'lord': 59.0}
