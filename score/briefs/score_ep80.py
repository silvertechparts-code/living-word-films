"""SCORE BRIEF - Episode 80, Exodus 30 'Everyone Counts' (approved sample, 7 Dec 2026, 00:32).
Brief: census / incense / bronze basin.  Intimate, desert-Near-East, quiet awe turning to personal warmth.  Palette: oud + reed + frame drum + bowed D + glass pad + harp.
Meter 6/8, bar 1.5 s, 60 bars = 90 s.  Mode: D Phrygian-dominant in the story (Eb and C colour), D major in the reflection.  Arc: lone bowed D -> oud only -> heartbeat + reed
-> denser rhythm, bass D-C-Bb-A -> peak bars 30-38 -> near-empty bar 39 -> reflection (harp + pad, no drums) -> question (held chord + two harp notes).
Run:  python3 score_ep80.py OUTDIR/        (seed 80 -> identical to the approved sample)
"""
import sys; sys.path.insert(0, '/home/claude/score')
from scorekit import Score

def compose(S):
    tm, oud, harp, rd, bass, pad, D, K, Z, E = S.tm, S.oud, S.harp, S.rd, S.bass, S.pad, S.D, S.K, S.Z, S.E
    # ---------- story: bars 0-39 ----------
    bass(0.0, 6.0, 38, 1.0, att=3.2)                       # hook: low bowed D, alone
    rd(2.6, 69, 3.2, .45, att=1.1, vdel=.9)                 # a far-away reed A
    D(4.5, .55)                                             # one soft frame-drum heartbeat at the end of the hook
    roots = {}
    for b in range(3, 40):
        roots[b] = 50 if b < 14 else 51 if b in (14, 15) else 50 if b < 23 else 48 if b < 26 else 46 if b < 29 else 45 if b < 30 else 50
    def oud_bar(b, dense, vel):
        r = roots[b]; t0 = tm(b)
        pat = [(0, r), (2, r + 7), (3, r + 12), (5, r + 7)] if not dense else [(0, r), (1, r + 7), (2, r + 12), (3, r + 7), (4, r + 12 if b % 2 else r + 8 + 1 * (b % 4 == 3)), (5, r + 7)]
        for e, m in pat:
            if b % 4 == 3 and e == 4 and not dense: m = r + 1 + 12   # the flat second (Eb) for the Near-East colour
            oud(t0 + e * E, m, 1.3 if not dense else .9, vel * (1.0 if e == 0 else .72 if e in (2, 3) else .6))
    for b in range(3, 39):
        dense = b >= 20; vel = .42 if b < 10 else .52 if b < 20 else .68 if b < 30 else .8
        oud_bar(b, dense, vel)
    segs = [(6.0, 21.0, 38), (21.0, 24.0, 39), (24.0, 34.5, 38), (34.5, 39.0, 36), (39.0, 43.5, 34), (43.5, 45.0, 33), (45.0, 59.0, 38)]
    for a, b_, m in segs: bass(a, b_, m, .85 if a < 30 else 1.0, att=1.0)
    for b in range(6, 10):
        if b % 2 == 0: D(tm(b), .45)
    for b in range(10, 20):
        D(tm(b), .6)
        if b % 2: K(tm(b, 3), .45)
    for b in range(20, 30):
        D(tm(b), .85); K(tm(b, 2), .55); K(tm(b, 4), .6)
        if b % 2 == 0: D(tm(b, 3), .5)
    for b in range(30, 38):
        D(tm(b), 1.0); D(tm(b, 3), .6); K(tm(b, 2), .65); K(tm(b, 4), .7); K(tm(b, 5), .5); Z(tm(b, 1), .55); Z(tm(b, 4), .65)
    S.phrase([(16.5, 62, 1.8), (18.4, 63, .7), (19.2, 66, .7), (20.0, 67, 2.2), (22.6, 66, .7), (23.4, 63, .7), (24.2, 62, 3.0), (27.2, 69, 1.4), (28.7, 67, .7), (29.4, 66, 1.0)], .55)
    S.phrase([(31.5, 69, 1.5), (33.1, 70, .75), (33.9, 73, .75), (34.7, 74, 2.2), (37.3, 73, .7), (38.1, 70, .7), (38.9, 69, 2.4), (41.6, 74, 1.2), (42.9, 75, .7), (43.7, 74, 1.3)], .75)
    S.phrase([(45.2, 74, 1.4), (46.7, 75, .7), (47.5, 78, .7), (48.3, 79, 2.0), (50.6, 78, .7), (51.4, 75, .7), (52.2, 74, 1.0), (53.4, 78, 1.4), (54.9, 79, 1.0), (56.0, 81, 2.9)], .95)
    # ---------- reflection: bars 40-55, D major, no drums ----------
    bass(60.0, 84.5, 38, .7, att=2.4)
    pad(60.0, 72.0, [50, 57, 64, 66, 74], .9); pad(72.0, 78.0, [55, 62, 69, 71, 74], .9); pad(78.0, 85.0, [50, 57, 62, 66, 69, 74], 1.0)
    VOIC = {range(40, 48): [62, 66, 69, 76], range(48, 52): [67, 71, 74, 81], range(52, 56): [69, 73, 76, 81]}
    for b in range(40, 56):
        v = [x for r, x in VOIC.items() if b in r][0]; vel = .42 if b < 44 else .5 if b < 52 else .55
        for e, i in ((0, 0), (1, 1), (2, 2), (3, 3), (4, 2), (5, 1)):
            harp(tm(b, e), v[i], 2.6, vel * (1.0 if e == 0 else .78), pan=.15 + .1 * (i - 1))
    rd(81.9, 78, .9, .7, att=.35); rd(82.9, 76, .9, .65, att=.3); rd(83.9, 74, 1.0, .6, att=.3)   # a small answer after "You count."
    # ---------- question: bars 56-59 ----------
    pad(84.5, 90.5, [50, 57, 62, 66, 69], .8)
    harp(87.8, 81, 3.0, .6, pan=.2); harp(88.35, 78, 3.0, .5, pan=.1)

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep80/'
    S = Score(seed=80, out=out)
    compose(S); S.render(write_stems='--no-stems' not in sys.argv)
