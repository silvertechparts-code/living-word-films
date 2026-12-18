# Shared timing and place data for Episode 95 (Leviticus 5): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep95_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance; the herd to the west, the flock to the east; the places of the three men of the cases, of the priest and of the three who bring a gift). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.45, "a2": 11.0, "b1": 19.5, "b2": 27.2, "c1": 32.3, "c2": 40.2, "d1": 46.2, "d2": 55.3, "h1": 62.5, "h2": 67.0, "h3": 73.6, "h4": 80.2, "i": 85.4}
# shots (33): 1 hook (a man crosses the yard alone), 2 told (the LORD spoke), 3 sins (sins that burden the conscience), 4 hears (hears a public charge), 5 witness (could witness to it), 6 silent (but stays silent), 7 guilt (he bears the guilt),
# 8 touches (touches something unclean), 9 carcass (a carcass for example), 10 without (without realizing it), 11 later (and later learns of it), 12 rash (a rash oath), 13 harm (to do good or to do harm), 14 forgets (and forgets it), 15 learns2 (and later learns of it),
# 16 each (in each case), 17 confess (must confess), 18 sin (the sin he has committed), 19 brings (then he brings the LORD), 20 lamb (a female lamb or goat), 21 sinoff (as a sin offering), 22 priest (the priest makes atonement), 23 afford (if he cannot afford a lamb),
# 24 bring (he may bring), 25 doves (two turtledoves), 26 pigeons (or two pigeons), 27 beyond (if even that is beyond him), 28 tenth (a tenth of an ephah), 29 flour (of fine flour), 30 nooil (no oil and no frankincense), 31 every (in every case), 32 forgiven (the priest makes atonement, and he is forgiven), 33 reach (pull back to the cloud)
B = [0.0, 1.3, 2.5, 4.4, 6.0, 7.2, 8.6, 10.9, 13.4, 15.4, 17.0, 19.1, 21.5, 23.3, 24.6, 26.8, 28.2, 29.6, 31.8, 33.6, 35.2, 36.8, 39.0, 41.6, 43.0, 44.0, 46.0, 48.2, 50.0, 51.4, 53.9, 56.4, 59.0, 62.9]
SHOT_IDS = ['hook', 'told', 'sins', 'hears', 'witness', 'silent', 'guilt', 'touches', 'carcass', 'without', 'later', 'rash', 'harm', 'forgets', 'learns2', 'each', 'confess', 'sin', 'brings', 'lamb', 'sinoff', 'priest', 'afford', 'bring', 'doves', 'pigeons', 'beyond', 'tenth', 'flour', 'nooil', 'every', 'forgiven', 'reach']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (warm light for the three cases and the confession; the gifts in the low gold light; dusk at the tent of meeting at the end)
RUNS = [(0.0, 2.5, 'HAZE'), (2.5, 31.8, 'GOLD'), (31.8, 46.0, 'GOLDS'), (46.0, 56.4, 'GOLD'), (56.4, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the story: the witness (W) and the two who argue (A1, A2); the man who touches the carcass (U) and the carcass; the man of the oath (O) and his friend (O2); the row of the three before the priest (RW, RU, RO) and the priest (PR) before them;
# the three who bring a gift: the man with the lamb (east), the old man with the basket of doves (west) and the child with the bag of flour (south of the altar)
WP_ = (3.95, 11.8); A1P, A2P = (2.85, 11.6), (3.45, 11.4)
CARC = (5.0, 11.95)
OP, O2P = (5.7, 11.5), (5.0, 11.65)
RW, RU, RO = (4.0, 11.5), (3.3, 11.5), (4.7, 11.5); PR = (4.0, 10.65); WCONF = (4.0, 11.05)
LAMB_P, LAMB_G = (4.95, 10.55), (4.78, 10.68)
OLD_P, BASK = (3.4, 10.6), (3.66, 10.72)
CHILD_P, BAG = (4.15, 10.92), (4.3, 11.0)
PR2 = (4.5, 10.25)
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'spoke': .99, 'sins': 1.96, 'burden': 2.68, 'hears': 4.55, 'charge': 5.37, 'witness': 6.33, 'silent': 7.77, 'guilt': 9.45,
     'touches': 11.72, 'unclean': 12.68, 'carcass': 14.02, 'without': 15.56, 'later': 17.18, 'rash': 20.6, 'oath': 21.14, 'good': 22.18, 'harm': 23.06, 'forgets': 23.68, 'later2': 24.8,
     'each': 27.42, 'confess': 28.98, 'committed': 30.34, 'brings': 32.62, 'lamb': 34.12, 'goat': 34.96, 'sinoff': 35.66, 'priest': 37.32, 'atone': 38.04,
     'afford': 40.84, 'bring2': 42.54, 'doves': 43.12, 'pigeons': 44.22, 'beyond': 47.06, 'bring3': 48.52, 'tenth': 48.94, 'ephah': 49.64, 'flour': 50.56, 'nooil': 51.72, 'frank': 52.88,
     'every': 55.58, 'priest2': 56.34, 'atone2': 56.98, 'him': 57.66, 'forgiven': 58.84}
