# Shared timing and place data for Episode 90 (Exodus 40): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep90_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the veil, the burnt-offering altar and the basin in front of it, where Moses and the priests stand). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.5, "a2": 8.1, "b1": 17.9, "b2": 23.8, "c1": 31.5, "c2": 36.7, "d1": 45.2, "d2": 50.8, "h1": 62.5, "h2": 68.2, "h3": 72.6, "h4": 77.9, "i": 85.4}
# shots (30): 1 hook (the camp at dawn, the empty place), 2 day1 (on the first day of the first month), 3 setup (set up the dwelling, the tent of meeting), 4 ark (put the ark behind the veil), 5 veil (the four posts of the veil), 6 table, 7 lamp (the lampstand, inside),
# 8 altar (the burnt-offering altar at the entrance), 9 basin (the basin with water), 10 anoint (anoint it all), 11 wash (and wash), 12 dress (dress), 13 priests (and anoint Aaron and his sons as priests), 14 obey (Moses did just as the LORD had commanded him),
# 15 tablets (he put the tablets in the ark), 16 hung (and hung the veil before it), 17 bread (he set the bread on the table), 18 lamps (lit the lamps), 19 incense (and burned incense), 20 finished (so Moses finished the work), 21 covers (then the cloud covered the tent of meeting),
# 22 glory (and the glory of the LORD), 23 filled (filled the dwelling), 24 cannot (Moses could not enter the tent), 25 rested (because the cloud rested on it), 26 lifts (whenever the cloud lifted), 27 setsout (Israel set out), 28 daycloud (by day the cloud),
# 29 nightfire (and by night fire), 30 sight (stayed in the sight of all Israel)
B = [0.0, 2.1, 4.35, 7.9, 9.25, 10.2, 10.9, 12.7, 15.4, 17.8, 18.8, 19.7, 20.65, 23.6, 26.8, 28.9, 30.6, 32.95, 34.2, 36.4, 39.0, 41.6, 43.3, 44.6, 47.2, 50.0, 52.4, 54.0, 55.4, 58.8, 62.9]
SHOT_IDS = ['hook', 'day1', 'setup', 'ark', 'veil', 'table', 'lamp', 'altar', 'basin', 'anoint', 'wash', 'dress', 'priests', 'obey', 'tablets', 'hung', 'bread', 'lamps', 'incense', 'finished', 'covers', 'glory', 'filled', 'cannot', 'rested', 'lifts',
            'setsout', 'daycloud', 'nightfire', 'sight']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 4.35, 'DAWN'), (4.35, 17.8, 'MORN'), (17.8, 36.4, 'GOLD'), (36.4, 41.6, 'GOLDS'), (41.6, 50.0, 'HAZE'), (50.0, 55.4, 'GOLD'), (55.4, 62.9, 'NIGHT')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse; the camera is south of the camp.  The dwelling (an open-front house of boards: width DW_W, height DW_H) stands in the middle of the camp, its front (open) side to the south
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the times of the work (cinematic interpretation of the verbs of the chapter; word times from the forced alignment)
T = {'ark': 8.45, 'veil': 9.28, 'table': 10.32, 'lamp': 10.94, 'inside': 11.63, 'altar': 13.79, 'basin': 15.51, 'water': 16.26, 'anoint': 17.9, 'wash': 18.85, 'dress': 19.74, 'anoint2': 20.24, 'aaron': 20.71, 'sons': 21.31, 'priests': 21.9,
     'obey': 23.8, 'tablets': 27.37, 'inark': 28.35, 'hung': 28.95, 'before': 29.94, 'bread': 31.5, 'ontable': 32.22, 'lit': 33.33, 'lamps': 33.7, 'incense': 34.12, 'fin': 36.7, 'cloud': 39.1, 'tent': 40.4, 'glory': 41.89, 'filled': 43.28,
     'cannot': 45.2, 'rested': 47.46, 'lifted': 50.8, 'setout': 52.55, 'day': 54.12, 'night': 55.35, 'sight': 56.61}
