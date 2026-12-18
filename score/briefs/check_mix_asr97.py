"""Ep97: machine-only ASR check of the finished mix against the approved English lines (a person still has to listen once)."""
import sys, json; sys.path.insert(0, '/home/claude/score')
import mixkit, soundfile as sf
L = json.load(open('/home/claude/living-word-films/episodes/ep97/lines.json'))
texts = {s['id']: s['en'] for s in L['story'] + L['reflection']}; texts['i'] = L['question']['en']
sys.path.insert(0, '/home/claude/score/briefs'); import mix_ep97
dur = {k: len(sf.read(f'/home/claude/vo/out_ep97/{k}.wav')[0]) / sf.info(f'/home/claude/vo/out_ep97/{k}.wav').samplerate for k in mix_ep97.PLACE}
full, res = mixkit.check_mix_asr('/home/claude/score/out/ep97_mix/ep97_audio_mix.wav', texts, mix_ep97.PLACE, dur, '/home/claude/ep97_audio/mix_asr.json')
for k, v in res.items(): print(k, v['ratio'], '|', v['heard'])
print('min ratio', min(v['ratio'] for v in res.values()))
