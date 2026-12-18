# Shared timing and place data for Episode 103 (Leviticus 13): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep103_words.json), the shot boundaries B, the light runs and the places of the camp
# (the dwelling with the cloud resting on it, the altar of burnt offering, the priest's place south of the altar where a person is examined, the shelter where a person is kept apart with seven stones that count the days, the trough where clothes are washed, the lone shelter outside the camp).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 11.0, "b1": 17.2, "b2": 24.1, "c1": 32.6, "c2": 36.3, "d1": 43.2, "d2": 53.1, "h1": 62.0, "h2": 67.9, "h3": 72.4, "h4": 78.6, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep103_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (44): 1 lord (the LORD spoke), 2 moses (to Moses), 3 aaron (and Aaron), 4 skin (about skin diseases), 5 anyone (anyone with a...: the yard), 6 swelling, 7 rash, 8 spot, 9 serious (that may be serious), 10 brought (is brought to the priest),
# 11 examines (the priest examines), 12 mark (the mark), 13 looks (if it looks like the disease), 14 declares (he declares him), 15 unclean (unclean), 16 unclear (if it is not clear: a second man), 17 keeps (the priest keeps the person...), 18 apart (apart: the shelter),
# 19 seven (for seven days: the seven stones), 20 again (then examines him again), 21 mark2 (if the mark has...), 22 faded (faded and not spread), 23 clean (the priest declares him clean), 24 scab (it was only a scab), 25 washes (he washes his clothes),
# 26 spread (if it has spread: a third man), 27 declares2 (the priest declares him), 28 unclean2 (unclean), 29 same (the same careful examination), 30 boils, 31 burns, 32 sores (sores on the head), 33 beard (or beard), 34 person (a person with the disease),
# 35 torn (torn clothes), 36 hair (hair hang loose), 37 lip (cover his upper lip), 38 cry (cry out), 39 unc2 (unclean, unclean), 40 aslong (as long as he has the disease), 41 isunc (he is unclean), 42 alone (he lives alone), 43 outside (outside the camp), 44 end (dusk)
B = [0.0, 1.3, 2.2, 2.95, 4.5, 5.4, 6.45, 7.3, 8.1, 9.2, 10.9, 12.2, 13.2, 14.8, 15.7, 17.1, 18.7, 20.0, 20.7, 21.95, 23.5, 24.9, 26.3, 27.95, 29.8, 32.4, 33.5, 34.75, 36.2, 38.1, 39.7, 40.5, 41.8, 43.1, 44.6, 46.6, 48.1, 49.3, 50.55, 52.6, 54.6, 56.2, 57.3, 59.0, 62.9]
SHOT_IDS = ['lord', 'moses', 'aaron', 'skin', 'anyone', 'swelling', 'rash', 'spot', 'serious', 'brought', 'examines', 'mark', 'looks', 'declares', 'unclean', 'unclear', 'keeps', 'apart', 'seven', 'again', 'mark2', 'faded', 'clean', 'scab', 'washes',
            'spread', 'declares2', 'unclean2', 'same', 'boils', 'burns', 'sores', 'beard', 'person', 'torn', 'hair', 'lip', 'cry', 'unc2', 'aslong', 'isunc', 'alone', 'outside', 'end']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run (the days pass in the changes of light: the seven days of waiting at sunset, locust-yellow haze, the eighth morning at dawn; the sentences about spreading in haze; the last picture at dusk)
RUNS = [(0.0, 4.5, 'GOLD'), (4.5, 10.9, 'MORN'), (10.9, 17.1, 'GOLDS'), (17.1, 20.0, 'HAZE'), (20.0, 20.7, 'SUNSET'), (20.7, 21.95, 'LOCU'), (21.95, 23.5, 'DAWN'), (23.5, 32.4, 'MORN'), (32.4, 36.2, 'HAZE'), (36.2, 43.1, 'GOLD'),
        (43.1, 52.6, 'GOLDS'), (52.6, 57.3, 'SUNSET'), (57.3, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z). the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling stands in the middle.
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# Moses and Aaron before the dwelling (the same places as in Episode 102): Moses west (MP), Aaron east (AP); Aaron stays there as the priest, the person being examined stands before him (EXP)
AP, MP = (3.75, 11.05), (3.2, 10.95)
EXP = (4.16, 11.12)
# the shelter where a person is kept apart (west of the yard), the seven stones before it, the trough and the line of the washing (east of the yard), the lone shelter outside the camp (east of the ring of tents)
APT = (1.3, 11.1); STONES = [(0.75 + .2 * k, 12.05) for k in range(7)]
WSH = (6.3, 11.95)
LS = (8.4, 10.45); LSM = (7.7, 10.55)
