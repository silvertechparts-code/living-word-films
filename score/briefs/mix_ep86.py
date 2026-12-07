"""MIX BRIEF - Episode 86, Exodus 36 'More Than Enough'.  Run: python3 mix_ep86.py [OUTDIR]
PLACE = the narration windows of the shot plan (living-word-films/tools/build_subs86.py PLACE).  Effects are earshot designs (ep86_audio/sfx_commands.sh), each answer line said "clean".
Rare and quiet by design: birds at dawn under the hook (they are gone by the first words of the gifts), a rustle of cloth on "curtains", a few wooden knocks on "frames", one small coin clink on "gold".
Nothing under "Moses had a message sent through the camp" and the hush (the silence IS the stop), nothing under the reflection or the question."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit
PLACE = {'a1': 0.5, 'a2': 8.5, 'b1': 16.1, 'b2': 22.7, 'c1': 30.5, 'c2': 36.0, 'd1': 43.7, 'd2': 52.6, 'h1': 62.4, 'h2': 68.4, 'h3': 75.4, 'h4': 79.5, 'i': 85.4}
CUES = [
    dict(name='birds at dawn (the hook, the first words)', file='birds', kind='amb', at=0.0, gain=2.4, fade_in=1.2, fade_out=3.5),
    dict(name='rustle of cloth on "curtains" (the linen curtains)', file='cloth', at=('c2', 'curtains', 0, -.25), gain=.5, pan=-.15),
    dict(name='wooden knocks on "frames" (the acacia frames)', file='hammer', at=('d1', 'frames', 0, -.1), gain=.42, pan=.2),
    dict(name='small coin clink on "gold" (overlaid with gold)', file='clink', at=('d1', 'gold', 0, -.02), gain=.5, pan=.15),
]
def cfg(out): return dict(ep=86, vo_dir='/home/claude/vo/out_ep86/', asr_json='/home/claude/ep86_audio/asr.json', music='/home/claude/score/out/ep86/music.wav',
                          sfx_dir='/home/claude/ep86_audio/sfx/', out_dir=out, final='ep86_audio_mix.wav', place=PLACE, cues=CUES, duck_db=8.0, music_gain=.47)
if __name__ == '__main__':
    mixkit.build_mix(cfg(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/score/out/ep86_mix/'))
