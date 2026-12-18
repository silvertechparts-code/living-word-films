# Shared timing and place data for Episode 94 (Leviticus 4): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep94_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance; the herd to the west, the flock to the east; the places of the anointed priest, the elders, the ruler and the ordinary person). One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.45, "a2": 9.1, "b1": 17.35, "b2": 23.0, "c1": 31.1, "c2": 36.2, "d1": 44.6, "d2": 52.5, "h1": 62.5, "h2": 69.0, "h3": 74.2, "h4": 81.3, "i": 85.4}
# shots (32): 1 hook (a man crosses the yard alone), 2 told (the LORD told Moses), 3 anyone (anyone who sins without meaning to), 4 forbids (doing what the LORD forbids), 5 right (it must be put right), 6 anointed (the anointed priest), 7 brings (he brings a young bull),
# 8 sinoff (without blemish, a sin offering), 9 hand (hand on its head), 10 blood (its blood), 11 before (brought before the LORD), 12 fat (all the fat), 13 burn (is burned on the altar), 14 comm (the whole community), 15 unk (sins unknowingly), 16 elders (the elders),
# 17 lay (lay hands on a young bull), 18 rite (the same rite is done), 19 ruler (a ruler sins), 20 goat (a male goat without blemish), 21 ord (an ordinary person sins), 22 brings2 (he brings a female goat or lamb), 23 lamb (a lamb without blemish), 24 chand (a hand on its head),
# 25 comm2 (for the community and the ruler), 26 alike (and the ordinary person alike), 27 priest (the priest makes atonement), 28 forgiven (they are forgiven), 29 anp (from the anointed priest), 30 hum (to the humblest neighbor), 31 none (no one beyond the need), 32 reach (or beyond its reach)
B = [0.0, 1.3, 2.7, 4.3, 6.4, 9.0, 11.2, 12.8, 14.8, 17.3, 18.4, 19.7, 20.6, 22.6, 24.6, 26.0, 27.4, 28.7, 30.6, 32.7, 35.6, 38.2, 40.2, 41.9, 43.9, 46.3, 48.3, 50.1, 52.4, 54.2, 55.6, 59.0, 62.9]
SHOT_IDS = ['hook', 'told', 'anyone', 'forbids', 'right', 'anointed', 'brings', 'sinoff', 'hand', 'blood', 'before', 'fat', 'burn', 'comm', 'unk', 'elders', 'lay', 'rite', 'ruler', 'goat', 'ord', 'brings2', 'lamb', 'chand', 'comm2', 'alike', 'priest', 'forgiven', 'anp', 'hum', 'none', 'reach']
assert len(SHOT_IDS) == len(B) - 1
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (the same warm light for the four gifts; dusk at the tent of meeting at the end)
RUNS = [(0.0, 2.7, 'HAZE'), (2.7, 30.6, 'GOLD'), (30.6, 48.3, 'GOLDS'), (48.3, 52.4, 'GOLD'), (52.4, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the four who bring a gift: the anointed priest and his young bull (west of the altar), the elders and the bull of the community (the same place), the ruler and his male goat (east), the ordinary person and his lamb (east)
BULL_P, BULL_G = (3.45, 10.58), (3.78, 10.32)
GOAT_P, GOAT_G = (4.98, 10.62), (4.84, 10.46)
LAMB_P, LAMB_G = (4.62, 10.55), (4.88, 10.42)
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'told': .99, 'anyone': 2.75, 'forbids': 6.21, 'right': 7.41, 'anointed': 9.82, 'brings': 11.38, 'sinoff': 13.8, 'hand': 15.22, 'blood': 17.59, 'before': 18.45, 'fat': 19.85, 'burn': 20.71,
     'comm': 23.3, 'unk': 24.7, 'elders': 26.14, 'lay': 26.5, 'rite': 28.88, 'ruler': 31.42, 'goat': 33.48, 'ord': 36.66, 'brings2': 38.7, 'lamb': 40.24, 'chand': 42.5, 'comm2': 44.88,
     'alike': 46.68, 'priest': 48.7, 'forgiven': 50.96, 'anp': 52.9, 'hum': 54.22, 'none': 55.7, 'reach': 59.0}
