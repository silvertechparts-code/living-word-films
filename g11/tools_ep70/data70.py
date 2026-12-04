# Shared timing data for Episode 70 (Exodus 20): the narration windows (PLACE, forced alignment in /home/claude/vo/align/ep70_words.json),
# the shot boundaries B, the times of the lightning (FLS). One source of truth for the world, the main page, the subtitles and the audio.
PLACE = {'a1': 0.4, 'a2': 6.9, 'b1': 13.4, 'b2': 22.0, 'c1': 28.2, 'c2': 36.2, 'd1': 42.0, 'd2': 49.0, 'h1': 61.8, 'h2': 67.6, 'h3': 72.4, 'h4': 78.4, 'i': 85.3}
# shots: 1 peak, 2 moses, 3 gods, 4 idols, 5 name, 6 sabbath, 7 honor, 8 land, 9 kill, 10 steal, 11 covet, 12 his, 13 thunder, 14 faroff, 15 told, 16 said, 17 end
B = [0.0, 3.1, 6.9, 9.4, 12.7, 16.0, 20.8, 23.8, 27.7, 30.7, 35.4, 38.7, 41.8, 45.4, 48.8, 52.9, 55.8, 60.6]
# the flashes and the thunder: God's voice is only light and sound over the mountain (never a figure). Most of them mark the start of a command.
FLS = [0.55, 1.78, 3.5, 5.2, 7.2, 9.6, 13.7, 16.35, 22.15, 28.3, 31.0, 32.3, 36.4, 38.95, 42.7, 43.75, 44.55, 46.0, 47.3, 50.2, 53.6, 56.5]
BOLT = [[7.4, -0.8], [5.6, -.4], [8.8, .6], [6.4, -1.8], [9.4, -1.6], [4.8, .2], [7.0, -2.4], [8.2, 1.8], [5.8, 1.2], [6.6, -.2], [9.8, 0.0], [7.8, -1.4], [5.2, -1.4], [7.0, .2], [8.0, -.8],
        [6.2, .9], [8.6, -.3], [5.4, -1.0], [9.0, 1.1], [7.2, 1.2], [6.0, -.6], [8.4, -1.2]]
assert len(FLS) == len(BOLT)
assert all(FLS[i + 1] - FLS[i] >= 0.7 for i in range(len(FLS) - 1))
# (t, preset) keys of the light of the sky; the storm of the third day goes on: the fire on the mountain from the start
LKEYS = [(0.0, 'STORM'), (2.0, 'STORM'), (5.0, 'FIRE'), (60.6, 'FIRE')]
# the people who stand with Moses at the foot of the mountain step back when they see the thunder, the lightning and the smoking mountain (20:18)
T_BACK = 45.4      # the cut at which the people are set far off
T_SAB = (16.0, 20.8)   # the sabbath shot: ten of them stand at their tents
T_TENT = (35.4, 38.7)  # the covet shot: ten of them at their tents
