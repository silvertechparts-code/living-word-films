# Shared timing and place data for Episode 108 (Leviticus 18): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep108_words.json), the shot boundaries B, the light runs and the places of the story
# (the camp at the foot of the mountain with the dwelling and the cloud resting on it; the family's stone house in the yard south of the camp, with its neighbour's house; the plains of Egypt in the west and the walled town of Canaan in the north-east).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 10.4, "b1": 17.0, "b2": 27.5, "c1": 32.85, "c2": 39.8, "d1": 47.2, "d2": 54.15, "h1": 62.0, "h2": 69.4, "h3": 74.3, "h4": 80.0, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep108_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (34): 1 camp (the LORD told Moses: the camp at golden hour), 2 moses (I am your God), 3 live (do not live as they live), 4 egypt (in Egypt, where you lived: the plain in the west), 5 canaan (or in Canaan, where I am taking you: the walled town in the north-east),
# 6 keep (keep my laws: the people listen), 7 statutes (and my statutes), 8 person (the person who keeps them), 9 life (will find life through them: the door of the house glows), 10 protects (the LORD protects the family: the family at the lamp),
# 11 noone (no one is to have), 12 relations (sexual relations with a close relative: the circle of light), 13 mother (a mother), 14 sister (a sister), 15 grand (a granddaughter), 16 aunt (an aunt),
# 17 neighbor (nor is anyone to take a neighbor's wife: the two houses), 18 adultery (adultery is forbidden: the husband and wife at their door), 19 give (do not give your children), 20 sacrificed (to be sacrificed), 21 molech (to Molech: the father turns to the door),
# 22 profane (that would profane the name of your God: the lamp flame), 23 chapter (the chapter names other sexual wrongs: Moses speaks), 24 wrongs (too), 25 defile (such practices defile a person), 26 land (and the land: the plain in the haze),
# 27 nations (the nations living there before you: the walled town), 28 defiled (defiled themselves), 29 castout (and the land cast out: the gate), 30 inhab (its inhabitants: the empty road), 31 keep2 (keep my laws: the father rises), 32 soland (so the land will not cast you out: the threshold),
# 33 asit (as it cast out the nations before you: the father in the doorway looks out), 34 end (the house in the dusk with the lamp steady)
B = [0.0, 1.75, 3.55, 5.2, 6.9, 9.4, 11.45, 13.05, 14.5, 16.9, 19.2, 20.3, 23.0, 23.9, 24.85, 25.8, 27.3, 29.75, 32.7, 34.2, 35.3, 36.45, 38.8, 40.8, 42.75, 44.7, 46.9, 48.9, 50.6, 52.25, 54.1, 55.7, 57.7, 59.8, 62.9]
SHOT_IDS = ['camp', 'moses', 'live', 'egypt', 'canaan', 'keep', 'statutes', 'person', 'life', 'protects', 'noone', 'relations', 'mother', 'sister', 'grand', 'aunt', 'neighbor', 'adultery', 'give', 'sacrificed', 'molech',
            'profane', 'chapter', 'wrongs', 'defile', 'land', 'nations', 'defiled', 'castout', 'inhab', 'keep2', 'soland', 'asit', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: the LORD speaks in golden light, the laws in the lower sun, the family at its lamp at sunset, the neighbours, the children and the name at dusk, the nations in a pale haze, the threshold in a warm sunset
RUNS = [(0.0, 9.4, 'GOLD'), (9.4, 16.9, 'GOLDS'), (16.9, 27.3, 'SUNSET'), (27.3, 42.75, 'DUSK'), (42.75, 54.1, 'HAZE'), (54.1, 62.9, 'SUNSET')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the family's home (a lean-to awning on four poles, open toward the south, as in Episode 102 but larger: a back cloth, a mat, a clay lamp) and the home of the neighbours, both in the yard south of the altar
HA = (5.3, 11.0); KA = 1.55      # centre and scale of the family's home
HBN = (1.5, 11.0); KB = 1.2      # centre and scale of the home of the neighbours
HIDDEN_TENTS = [1, 2, 3, 4]      # ring tents that are not drawn (the yard south of the dwelling is free)
