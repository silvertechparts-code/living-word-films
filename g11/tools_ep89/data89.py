# Shared timing and place data for Episode 89 (Exodus 39): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep89_words.json),
# the shot boundaries B, the light runs and the stations of the workyard in the camp (the loom, the stand on which the garments hang, the bench with the breastpiece, the plate and the turbans; the display of the finished work
# in a row before Moses). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.5, "a2": 7.49, "b1": 18.37, "b2": 25.23, "c1": 31.1, "c2": 37.85, "d1": 46.16, "d2": 53.77, "h1": 62.5, "h2": 69.2, "h3": 72.6, "h4": 77.4, "i": 85.4}
# shots (33): 1 beat (the hook: gold thread on a loom; "The skilled workers made the sacred garments"), 2 aaron (for Aaron), 3 moses (just as the LORD had commanded Moses), 4 ephod (the ephod was woven of), 5 gold (gold thread), 6 yarns (colored yarns),
# 7 linen (fine linen), 8 shoulders (on its shoulders, onyx stones), 9 engraved (engraved with the names of Israel's sons), 10 breast (the breastpiece held twelve gems), 11 rows (in four rows, one for each tribe), 12 name (each engraved with a name),
# 13 robe (the robe was woven of violet), 14 hemwork (pomegranates and golden bells), 15 hem (around its hem), 16 tunics, 17 turbans, 18 sashes, 19 plate (a pure gold plate, engraved), 20 sacred (Sacred to the LORD),
# 21 finished (all the work on the tent of meeting was finished), 22 people (the Israelites had done it just as the LORD had commanded Moses), 23 brought (they brought everything to Moses), 24 tent, 25 ark, 26 table, 27 lamp, 28 altars, 29 basin, 30 garments,
# 31 inspect (Moses inspected the work), 32 done (it was done just as the LORD had commanded), 33 blessed (and Moses blessed them)
B = [0.0, 3.2, 5.35, 7.45, 8.7, 10.0, 11.15, 12.35, 14.9, 18.3, 20.2, 23.4, 25.15, 27.55, 30.0, 31.05, 32.12, 32.78, 33.52, 35.8, 37.75, 41.4, 46.1, 48.3, 49.0, 49.5, 50.15, 50.95, 51.7, 52.35, 53.7, 55.8, 59.2, 62.9]
SHOT_IDS = ['beat', 'aaron', 'moses', 'ephod', 'gold', 'yarns', 'linen', 'shoulders', 'engraved', 'breast', 'rows', 'name', 'robe', 'hemwork', 'hem', 'tunics', 'turbans', 'sashes', 'plate', 'sacred', 'finished', 'people',
            'brought', 'tent', 'ark', 'table', 'lamp', 'altars', 'basin', 'garments', 'inspect', 'done', 'blessed']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 7.45, 'MORN'), (7.45, 25.15, 'GOLD'), (25.15, 37.75, 'GOLDS'), (37.75, 53.7, 'GOLD'), (53.7, 62.9, 'GOLDS')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse; the camera is south of the camp
CAMP = (4.0, 8.9)
# LOM the loom, STD the stand on which the garments hang, BCH the bench (the breastpiece, the turbans, the sashes, the plate), TNT the tent of meeting, ENG the engraver's place, MOS where Moses stands, ROW the display (z) and its x places
ST = {'LOM': (3.4, 9.3), 'STD': (4.2, 9.25), 'BCH': (4.62, 9.3), 'TNT': (2.4, 9.0), 'ENG': (4.4, 9.1), 'MOS': (4.15, 9.55), 'ROW': (4.15, 9.95)}
ROWX = {'tent': 2.75, 'ark': 3.15, 'table': 3.55, 'lamp': 3.95, 'inc': 4.35, 'altar': 4.75, 'basin': 5.15, 'gar': 5.55}
ROWZ = 9.95
# the times of the work (cinematic interpretation of the verbs of the chapter; word times from the forced alignment)
T = {'gold': 8.79, 'yarn': 10.08, 'linen': 11.2, 'strap': 12.5, 'onyx': 13.9, 'eng': 14.95, 'sons': 16.5, 'brk': 18.43, 'gem': 19.28, 'row': 20.24, 'tribe': 21.65, 'name': 23.44, 'robe': 25.29, 'violet': 26.51,
     'pom': 27.61, 'bell': 28.68, 'hem': 30.07, 'tun': 31.46, 'tur': 32.19, 'sash': 32.82, 'plate': 33.59, 'pengr': 34.73, 'sacred': 35.89, 'fin': 38.44, 'isr': 41.52, 'cmd': 42.83, 'brought': 46.24, 'moses': 47.17,
     'tent': 48.37, 'ark': 49.06, 'table': 49.56, 'lamp': 50.2, 'altar': 51.02, 'basin': 51.74, 'gar': 52.41, 'insp': 53.77, 'done': 56.16, 'bless': 59.29}
