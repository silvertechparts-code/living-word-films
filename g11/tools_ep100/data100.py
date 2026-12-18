# Shared timing and place data for Episode 100 (Leviticus 10): the narration windows (PLACE; forced alignment in /home/claude/vo/align/ep100_words.json), the shot boundaries B, the light runs and the stations of the yard of the camp
# (the dwelling with the cloud resting on it before the camp, the altar of burnt offering and the basin in front of it; Aaron south of the altar with his sons, the two sons with their censers before the door of the tent, Moses, the bearers, the community).
# One source of truth for the world, the main page, the subtitles and the audio.
import json, math
PLACE = {"a1": 0.45, "a2": 10.6, "b1": 16.4, "b2": 24.0, "c1": 28.2, "c2": 37.4, "d1": 48.9, "d2": 54.1, "h1": 62.5, "h2": 70.3, "h3": 76.3, "h4": 80.4, "i": 85.4}
_W = json.load(open('/home/claude/vo/align/ep100_words.json'))
def words(line):
    """[(word, start, end)] in absolute seconds without the silences"""
    return [(w, round(PLACE[line] + a, 2), round(PLACE[line] + b, 2)) for w, a, b in _W[line] if w not in ('<s>', '<sil>')]
def W(line, n, end=False):
    """absolute start (or end) of the n-th spoken word of a line"""
    w = words(line)[n]; return w[2] if end else w[1]
def F(line, word, nth=0, end=False):
    """absolute start (or end) of the nth occurrence of a word in a line"""
    h = [x for x in words(line) if x[0] == word]; return h[nth][2 if end else 1]
# shots (43): 1 hook (Nadab), 2 abihu (and Abihu), 3 sons (Aaron's sons), 4 took (each took a censer), 5 fire (with fire), 6 incense (and incense), 7 offered (and offered), 8 lord (before the LORD), 9 strange (a fire he had not commanded), 10 pause (the quiet before),
# 11 fireL (fire came out from the LORD), 12 consumed (and consumed them), 13 died (and they died before the LORD; Moses comes), 14 moses (Moses told Aaron), 15 aaron (Aaron), 16 meant (this is what the LORD meant), 17 near (among those who are near me), 18 holy (I will be shown holy),
# 19 silent (and Aaron was silent), 20 still (the stillness), 21 cousins (their cousins), 22 carried (carried the bodies), 23 camp (out of the camp), 24 aaron3 (Aaron and his sons were told), 25 mourning (not to show mourning), 26 israel (but all Israel could mourn),
# 27 spoke (then the LORD spoke), 28 aaron4 (to Aaron), 29 wine (drink no wine or strong drink), 30 tent (when you enter the tent), 31 holy2 (the holy), 32 common (from the common), 33 clean (and the clean), 34 unclean (from the unclean),
# 35 teach (teach the Israelites), 36 laws (all the laws), 37 moses3 (through Moses), 38 later (later), 39 questioned (Moses questioned), 40 sin (how a sin offering had been handled), 41 aaron5 (Aaron answered), 42 moses4 (and Moses), 43 accepted (accepted it)
B = [0.0, 1.25, 2.2, 3.5, 4.7, 5.4, 6.7, 7.55, 8.15, 9.75, 10.6, 12.3, 13.7, 16.3, 17.4, 18.0, 20.2, 22.2, 23.9, 26.6, 28.2, 29.3, 30.2, 31.3, 33.6, 34.6, 36.45, 38.6, 39.9, 42.5, 43.9, 45.1, 46.15, 47.1, 48.9, 50.7, 52.3, 54.0, 55.0, 55.9, 58.3, 59.7, 60.9, 62.9]
SHOT_IDS = ['hook', 'abihu', 'sons', 'took', 'fire', 'incense', 'offered', 'lord', 'strange', 'pause', 'fireL', 'consumed', 'died', 'moses', 'aaron', 'meant', 'near', 'holy', 'silent', 'still',
            'cousins', 'carried', 'camp', 'aaron3', 'mourning', 'israel', 'spoke', 'aaron4', 'wine', 'tent', 'holy2', 'common', 'clean', 'unclean', 'teach', 'laws', 'moses3', 'later', 'questioned', 'sin', 'aaron5', 'moses4', 'accepted']
assert len(SHOT_IDS) == len(B) - 1, (len(SHOT_IDS), len(B) - 1)
assert all(B[i] < B[i + 1] for i in range(len(B) - 1))
INTER = []
# the light of the sky: one preset per run (gold for the offering of the censers, the pale haze for the fire and the loss, soft gold when the LORD speaks, gold for the questions, dusk for the last picture)
RUNS = [(0.0, 9.75, 'GOLD'), (9.75, 36.45, 'HAZE'), (36.45, 54.0, 'GOLDS'), (54.0, 60.9, 'GOLD'), (60.9, 62.9, 'DUSK')]
for r in RUNS: assert r[0] < r[1]
for r0, r1 in zip(RUNS, RUNS[1:]): assert r0[1] <= r1[0] + 1e-9
for (a, b, p) in RUNS: assert a in B and b in B, (a, b)
# the places (x, z); the camp (4.0, 8.9) with its ten tents on an ellipse (the three on the south side are not drawn); the dwelling (open front to the south) stands in the middle
CAMP = (4.0, 8.9)
DW = {'x': 4.0, 'back': 7.7, 'front': 9.2, 'w': 1.0, 'h': .62, 'veil': 8.3}
ST = {'ARK': (4.0, 7.98), 'TAB': (3.64, 8.95), 'LAM': (4.36, 8.95), 'INC': (4.0, 8.52), 'BAS': (4.0, 9.62), 'ALT': (4.0, 10.15), 'VEIL': (4.0, 8.3)}
# the places of the story (x, z): Aaron south of the altar (AP) with Eleazar beside him (EZ); Nadab (NS0) and Abihu (AB0) west of them walk to the door of the tent (ND, AD) and stand before it with their censers; Moses comes from the west to the place west of Aaron (MP);
# Aaron stands west of the altar when the LORD speaks (AS2), goes to the door of the tent (DS) and to the basin (BS2) and comes back; Moses at the door (MD) when the LORD gives the laws; the two bodies lie before the door (BODY) under cloth until the cousins carry them west
AP, EZ, MP = (3.75, 11.05), (4.25, 11.25), (3.2, 10.95)
NS0, AB0 = (3.05, 10.95), (2.55, 11.0)
ND, AD = (3.62, 9.52), (3.22, 9.62)
BODY = [(3.62, 9.44), (3.22, 9.54)]
CENP = [(3.8, 9.6), (3.04, 9.7)]          # where the censers lie after the fall
AS2, DS, BS2, MD = (3.62, 10.1), (3.85, 9.5), (3.72, 9.8), (3.78, 9.42)
JAR = (3.3, 10.25)
ROWZ = [12.4, 12.9]
