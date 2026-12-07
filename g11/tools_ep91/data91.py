# Shared timing and place data for Episode 91 (Leviticus 1): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep91_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance, where Moses, the priests and the people stand; the herd to the west, the flock to the east).  One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.5, "a2": 6.2, "b1": 14.4, "b2": 22.0, "c1": 28.2, "c2": 37.2, "d1": 47.0, "d2": 53.0, "h1": 62.5, "h2": 67.6, "h3": 74.0, "h4": 78.5, "i": 85.4}
# shots (29): 1 hook (the tent in its cloud, the glory at the door), 2 called (Moses hears), 3 tent (the tent of meeting), 4 tell (Moses speaks to the Israelites), 5 brings (one who brings a gift), 6 herd, 7 flock, 8 led (the bull is led to the tent),
# 9 male (the bull, without blemish), 10 entrance (at the entrance of the tent), 11 accepted (the one who brings it, hopeful), 12 lays (he lays his hand on its head), 13 acc (it is accepted for him), 14 atone (as atonement: the priests come out), 15 slain (the bull is led behind the altar; not shown),
# 16 sons (Aaron's sons), 17 rites (they carry out the rites at the altar), 18 bloodwood (the bowl and the wood), 19 fire (the fire is set), 20 ram (a gift from the flock), 21 blemish (the ram, without blemish), 22 doves (a bird: the turtledove), 23 pigeon (a young pigeon),
# 24 burned (burned on the altar), 25 aroma (the smoke rises to the cloud), 26 gifts (herd, flock or birds), 27 people (every gift brought by one of the people), 28 every (every gift), 29 lord (for the LORD)
B = [0.0, 2.0, 3.5, 5.9, 7.8, 10.6, 11.75, 14.35, 15.4, 17.05, 18.85, 21.9, 24.1, 25.55, 28.15, 29.8, 32.0, 33.6, 34.95, 37.2, 39.1, 41.15, 44.5, 47.0, 49.45, 53.0, 55.2, 57.9, 59.0, 62.9]
SHOT_IDS = ['hook', 'called', 'tent', 'tell', 'brings', 'herd', 'flock', 'led', 'male', 'entrance', 'accepted', 'lays', 'acc', 'atone', 'slain', 'sons', 'rites', 'bloodwood', 'fire', 'ram', 'blemish', 'doves', 'pigeon', 'burned', 'aroma',
            'gifts', 'people', 'every', 'lord']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts
RUNS = [(0.0, 3.5, 'HAZE'), (3.5, 14.35, 'MORN'), (14.35, 34.95, 'GOLD'), (34.95, 49.45, 'GOLDS'), (49.45, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle; Moses' place by the door; the herd to the west, the flock to the east
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'call': 0.97, 'spoke': 2.5, 'tell': 6.51, 'herd': 11.26, 'flock': 12.08, 'bring': 15.41, 'male': 15.73, 'blem': 16.56, 'entr': 17.35, 'acc1': 19.76, 'lays': 22.07, 'hand': 22.55, 'head': 23.26, 'acc2': 24.58, 'atone': 25.78,
     'slain': 28.87, 'priests': 29.98, 'sons': 31.2, 'carry': 32.02, 'altar': 33.24, 'blood': 33.85, 'wood': 34.4, 'fire': 35.04,
     'flock2': 37.84, 'male2': 39.21, 'blem2': 40.06, 'bird': 41.3, 'dove': 43.38, 'pigeon': 44.96, 'burned': 47.88, 'altar2': 48.59, 'aroma': 50.17, 'lord1': 50.84, 'every1': 55.28, 'brought': 56.14, 'every2': 58.14, 'lord2': 59.32}
