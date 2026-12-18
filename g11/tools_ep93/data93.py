# Shared timing and place data for Episode 93 (Leviticus 3): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep93_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance, where the priests stand; the herd to the west, the flock to the east, the families who come with their gifts). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.45, "a2": 11.7, "b1": 18.6, "b2": 25.4, "c1": 34.2, "c2": 42.6, "d1": 48.6, "d2": 56.2, "h1": 62.5, "h2": 71.65, "h3": 76.1, "h4": 81.65, "i": 85.4}
# shots (30): 1 hook (the thread of smoke), 2 told (the LORD told Moses), 3 comm (the communion sacrifice), 4 herd (an animal from the herd), 5 mf (male or female), 6 blem (without blemish: the calf is led), 7 giver (the giver), 8 hand (lays his hand on its head),
# 9 slay (slaughters it: not shown, the calf is led away), 10 entr (at the entrance of the tent of meeting), 11 sons (Aaron's sons, the priests), 12 splash (splash the blood), 13 every (against the altar on every side), 14 fat (the fat around the inner parts),
# 15 kid (and the kidneys), 16 burn (is burned on the altar), 17 byfire (as an offering by fire to the LORD), 18 law (the same law: the flock), 19 lamb (a sheep or a lamb), 20 lhand (a hand on its head), 21 lblood (the blood on the altar), 22 lfat (the fat burned),
# 23 goat (a goat may be offered too), 24 rites (with the same rites), 25 gfat (the fat is the LORD's), 26 allfat (all fat belongs to the LORD), 27 lasting (a lasting law for every generation), 28 wherever (wherever you live), 29 nofat (never eat any fat), 30 noblood (never eat any blood)
B = [0.0, 1.3, 2.8, 4.2, 6.2, 8.5, 11.55, 12.6, 14.1, 15.3, 17.9, 20.6, 22.2, 24.7, 27.55, 28.8, 30.4, 32.9, 35.5, 37.0, 38.5, 39.9, 42.4, 44.0, 45.6, 48.3, 50.9, 53.8, 56.0, 57.9, 62.9]
SHOT_IDS = ['hook', 'told', 'comm', 'herd', 'mf', 'blem', 'giver', 'hand', 'slay', 'entr', 'sons', 'splash', 'every', 'fat', 'kid', 'burn', 'byfire', 'law', 'lamb', 'lhand', 'lblood', 'lfat', 'goat', 'rites', 'gfat', 'allfat', 'lasting', 'wherever', 'nofat', 'noblood']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (dusk at the tent of meeting at the end)
RUNS = [(0.0, 2.8, 'HAZE'), (2.8, 17.9, 'GOLD'), (17.9, 37.0, 'GOLDS'), (37.0, 50.9, 'GOLD'), (50.9, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the stations of the three gifts (the calf west of the altar, the lamb east of it, the goat south-west) and of the families who watch
CALF_P, CALF_G = (3.45, 10.58), (3.78, 10.32)
LAMB_P, LAMB_G = (4.62, 10.55), (4.88, 10.32)
GOAT_P, GOAT_G, GOAT_K = (3.3, 10.82), (3.62, 10.52), (3.9, 10.6)
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'told': 1.03, 'comm': 2.27, 'herd': 5.69, 'mf': 6.63, 'blem': 9.11, 'giver': 11.86, 'hand': 12.7, 'slay': 14.36, 'entr': 15.34, 'sons': 18.6, 'splash': 20.78, 'every': 22.92,
     'fat': 25.58, 'kid': 27.8, 'burn': 28.94, 'byfire': 31.02, 'law': 34.36, 'lamb': 36.22, 'lhand': 37.22, 'lblood': 38.82, 'lfat': 40.1, 'goat': 42.74, 'rites': 44.5, 'gfat': 45.9,
     'allfat': 48.6, 'lasting': 51.6, 'wherever': 54.1, 'nofat': 56.62, 'noblood': 59.1}
