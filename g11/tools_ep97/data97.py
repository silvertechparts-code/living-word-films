# Shared timing and place data for Episode 97 (Leviticus 7): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep97_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance; the herd and the flock to the east; the two meal places of the two families, the clean place outside the camp to the west).
# One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.45, "a2": 8.9, "b1": 17.3, "b2": 25.1, "c1": 32.6, "c2": 37.5, "d1": 42.6, "d2": 51.0, "h1": 62.5, "h2": 67.4, "h3": 73.0, "h4": 82.0, "i": 85.4}
# shots (38): 1 hook (a child holds up a loaf), 2 told (the LORD gave Moses), 3 law (the law of the guilt offering), 4 holy (most holy), 5 priests (the priests eat it), 6 place (in a holy place), 7 communion (then came the communion sacrifice), 8 thanks (for a thanksgiving),
# 9 loaves (the giver brings loaves), 10 cakes (and flat cakes), 11 oil (mixed with oil), 12 meat (the meat of the thanksgiving offering), 13 eaten (must be eaten), 14 day (on the day it is offered), 15 none (none may be left), 16 morning (until morning),
# 17 vow (a vow offering), 18 freewill (or a freewill offering), 19 thatday (may be eaten that day), 20 leftover (and what is left over), 21 nextday (the next day), 22 third (anything left over on the third day), 23 burned (must be burned), 24 noteaten (not eaten),
# 25 forbids (again the LORD forbids), 26 fat (the fat), 27 neither (and the blood: you shall eat neither), 28 receive (the priests receive), 29 breastthigh (the breast and the right thigh), 30 sacrifices (of the communion sacrifices), 31 due (a lasting due),
# 32 israelites (from the Israelites), 33 laws (these are the laws), 34 gave (the LORD gave Moses), 35 sinai (on Mount Sinai), 36 commanded (on the day he commanded Israel), 37 offerings (to bring their offerings), 38 reach (pull back to the cloud)
B = [0.0, 1.3, 2.6, 4.0, 5.4, 6.7, 8.7, 10.5, 12.5, 14.1, 15.2, 17.1, 19.2, 20.3, 21.6, 22.9, 24.7, 26.4, 27.6, 28.9, 30.5, 32.4, 34.3, 35.6, 37.3, 38.8, 40.3, 42.4, 43.8, 45.6, 47.6, 49.0, 50.9, 52.0, 53.5, 55.2, 57.1, 59.0, 62.9]
SHOT_IDS = ['hook', 'told', 'law', 'holy', 'priests', 'place', 'communion', 'thanks', 'loaves', 'cakes', 'oil', 'meat', 'eaten', 'day', 'none', 'morning', 'vow', 'freewill', 'thatday', 'leftover', 'nextday', 'third', 'burned', 'noteaten',
            'forbids', 'fat', 'neither', 'receive', 'breastthigh', 'sacrifices', 'due', 'israelites', 'laws', 'gave', 'sinai', 'commanded', 'offerings', 'reach']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (haze for the hook, gold for the law, warm afternoon for the first meal, midday for the eating, night for the walk home, gold for the vow, dusk and dawn for the leftover, morning at the fire, gold for the priests, dusk at the end)
RUNS = [(0.0, 2.6, 'HAZE'), (2.6, 8.7, 'GOLD'), (8.7, 19.2, 'GOLDS'), (19.2, 21.6, 'MORN'), (21.6, 22.9, 'GOLD'), (22.9, 24.7, 'NIGHT'), (24.7, 28.9, 'GOLD'), (28.9, 30.5, 'DUSK'), (30.5, 35.6, 'DAWN'), (35.6, 37.3, 'MORN'),
        (37.3, 42.4, 'GOLDS'), (42.4, 57.1, 'GOLD'), (57.1, 59.0, 'GOLDS'), (59.0, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the story: the cloth of the first family (MA) with the giver (GM), his wife (WA) and their child (CA); the cloth of the second family (MB, west) with the man (M2), his wife (WB) and their child (CB);
# the priest at the altar (PR), the man with the raised hand (XV), the door of the tent (MD) where Moses stands, the clean place outside the camp (BURN) where what is left is burned, the holy place of the priests (HA, HS0, HS1)
MA = (3.35, 11.8); MB = (1.2, 11.8)
GM, WA, CA = (2.95, 11.8), (3.75, 11.8), (3.35, 11.47)       # the giver, his wife and their child sit around the cloth (open to the south)
M2, WB, CB = (0.8, 11.8), (1.6, 11.8), (1.2, 11.47)           # the second family
PR = (4.0, 10.58); XV = (4.45, 10.95); MD = (3.78, 9.42)
BURN = (-1.15, 10.65)
HA, HS0, HS1 = (3.15, 9.95), (4.85, 9.95), (4.55, 10.6)
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'gave': 1.01, 'moses': 1.33, 'law': 2.01, 'guilt': 2.63, 'holy': 4.71, 'priests': 5.89, 'eat': 6.43, 'place': 7.43,
     'communion': 9.56, 'thanks': 11.74, 'giver': 12.68, 'brings': 12.96, 'loaves': 13.34, 'flat': 14.12, 'cakes': 14.50, 'mixed': 15.32, 'oil': 16.02,
     'meat': 17.48, 'eaten': 19.82, 'day': 20.44, 'offered': 21.12, 'none': 22.18, 'left': 22.86, 'morning': 23.64,
     'vow': 25.24, 'freewill': 26.60, 'that': 28.22, 'left2': 29.70, 'next': 30.88, 'third': 33.82, 'burned': 34.82, 'noteaten': 35.80,
     'forbids': 38.40, 'fat': 39.02, 'blood': 39.54, 'neither': 41.12, 'receive': 43.22, 'breast': 43.84, 'thigh': 45.06, 'sacrifices': 46.30, 'due': 48.42, 'israelites': 49.16,
     'laws': 51.62, 'moses2': 52.98, 'sinai': 54.16, 'commanded': 56.10, 'offerings': 57.98}
