# Shared timing and place data for Episode 96 (Leviticus 6): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep96_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering and the basin before the entrance; the herd to the west, the flock to the east; the places of the two men, of the priests and of the clean place outside the camp).
# One source of truth for the world, the main page, the subtitles and the audio.
import math
PLACE = {"a1": 0.45, "a2": 9.2, "b1": 14.3, "b2": 20.4, "c1": 29.2, "c2": 37.0, "d1": 46.3, "d2": 53.2, "h1": 62.5, "h2": 70.3, "h3": 75.6, "h4": 82.0, "i": 85.4}
# shots (36): 1 hook (a man carries a bundle across the yard), 2 told (the LORD told Moses), 3 cheats (cheats a neighbor), 4 keeping (keeping what was left in his care), 5 theft (by theft), 6 force (by force), 7 lying (lying under oath), 8 found (something he found),
# 9 guilty (he is guilty), 10 give (give back what he took), 11 fifth (add a fifth), 12 admits (the day he admits his guilt), 13 brings (brings a ram), 14 ram (a ram without blemish), 15 offering (as a guilt offering), 16 atone (the priest makes atonement),
# 17 forgiven (and he is forgiven), 18 dusk (the camp at dusk), 19 burnt (the burnt offering on the altar), 20 night (all night until the morning), 21 fire (the fire is kept burning), 22 first (first light), 23 linen (in linen garments the priest), 24 ashes (takes up the ashes),
# 25 changes (then changes clothes), 26 carries (carries them), 27 outside (to a clean place outside the camp), 28 morning (every morning), 29 wood (he adds wood), 30 altarfire (the altar fire shall be kept burning), 31 notout (it shall not go out),
# 32 grain (the grain offering is most holy), 33 baked (baked without leaven), 34 eat (the priests eat it), 35 place (in a holy place), 36 reach (pull back to the cloud)
B = [0.0, 1.3, 2.5, 4.4, 6.0, 7.2, 9.0, 10.9, 12.4, 14.2, 16.0, 17.4, 19.1, 21.0, 22.5, 24.2, 26.0, 28.2, 29.9, 31.9, 33.8, 35.4, 36.8, 38.3, 40.2, 41.9, 43.4, 45.6, 47.2, 48.5, 50.3, 52.4, 55.5, 57.3, 59.0, 60.9, 62.9]
SHOT_IDS = ['hook', 'told', 'cheats', 'keeping', 'theft', 'force', 'lying', 'found', 'guilty', 'give', 'fifth', 'admits', 'brings', 'ram', 'offering', 'atone', 'forgiven', 'dusk', 'burnt', 'night', 'fire', 'first', 'linen', 'ashes',
            'changes', 'carries', 'outside', 'morning', 'wood', 'altarfire', 'notout', 'grain', 'baked', 'eat', 'place', 'reach']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run; the changes fall on the cuts (warm light for the restitution, dusk and the night of the burnt offering, first light and the morning for the ashes and the wood, the grain in the gold, dusk at the end)
RUNS = [(0.0, 2.5, 'HAZE'), (2.5, 26.0, 'GOLD'), (26.0, 28.2, 'GOLDS'), (28.2, 29.9, 'DUSK'), (29.9, 35.4, 'NIGHT'), (35.4, 40.2, 'DAWN'), (40.2, 52.4, 'MORN'), (52.4, 57.3, 'GOLD'), (57.3, 59.0, 'GOLDS'), (59.0, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the story: the man who wrongs his neighbor (X) and the neighbor (N); the purse lying on the ground (PU1, 6:2 theft) and the purse that is found (PU2); the sack of the force; the priest at the altar (PR) and the man bowing before him (XB); the ram (RAMP);
# the flat stone with the linen (STONE) and the priest at the altar (PL); the clean place outside the camp (CLEAN); the three priests in the holy place (HA, HS0, HS1)
XM, NM = (4.4, 11.9), (3.5, 11.9)            # the man who wrongs his neighbor (east) and the neighbor (west), who face each other (cheats, keeping, lying, give, fifth, admits)
PU1, PU2 = (5.0, 12.4), (2.78, 12.52)
XB = (4.45, 10.95); PR = (4.0, 10.58); RAMP = (4.95, 10.8)
STONE = (5.05, 10.55); PLP = (4.55, 10.5)
CLEAN = (-1.15, 10.65)
HA, HS0, HS1 = (3.15, 9.95), (4.85, 9.95), (4.55, 10.6)
# the times of the story (cinematic interpretation; word times from the forced alignment + PLACE)
T = {'told': .97, 'moses': 1.31, 'cheats': 3.09, 'neighbor': 3.53, 'keeping': 4.57, 'care': 5.81, 'theft': 6.59, 'force': 7.55, 'lying': 9.60, 'oath': 10.38, 'found': 11.34, 'guilty': 12.52,
     'give': 14.68, 'took': 15.44, 'add': 16.36, 'fifth': 16.68, 'admits': 18.18, 'guilt': 18.74, 'brings': 20.76, 'ram': 21.24, 'blemish': 22.08, 'guilt2': 22.86, 'offering': 23.30, 'priest': 24.42, 'atone': 25.10, 'forgiven': 26.62,
     'burnt': 30.00, 'altar': 31.60, 'night': 32.28, 'morning': 33.12, 'fire': 34.32, 'burning': 35.28, 'linen': 37.16, 'priest2': 38.26, 'takes': 38.60, 'ashes': 39.32, 'changes': 40.56, 'clothes': 41.10, 'carries': 41.96, 'clean': 42.88, 'outside': 43.98, 'camp': 44.58,
     'every': 46.30, 'morning2': 46.60, 'adds': 47.28, 'wood': 47.60, 'altar2': 48.76, 'fire2': 49.12, 'burning2': 50.08, 'not': 51.22, 'out': 51.80,
     'grain': 53.32, 'holy': 54.72, 'baked': 55.60, 'leaven': 56.32, 'priests': 57.46, 'eat': 57.92, 'place': 58.90}
