#!/bin/bash
# usage: encode98.sh  -> ep98_out/LivingWord_Ep98_Leviticus8_PreparedBeforeTheyServed.mp4 (two-pass ABR 8000k, AAC 256k)
# Joins ep98_render/seg_0..5.mp4 (silent, crf 14) and muxes the Ep98 mix from the per-story score system (score/briefs/mix_ep98.py -> score/out/ep98_mix/ep98_audio_mix.wav, -14.1 LUFS, TP -1.8). Same targets as Ep8.
set -e
cd /home/claude
R=ep98_render; O=ep98_out; N=LivingWord_Ep98_Leviticus8_PreparedBeforeTheyServed
printf "file 'seg_%s.mp4'\n" 0 1 2 3 4 5 > $R/list.txt
for k in 0 1 2 3 4 5; do [ -s $R/seg_$k.mp4 ] || { echo "missing seg_$k"; exit 1; }; done
# (no joined copy of the segments: the disk is nearly full, so both passes read the concat list directly)
# AAC is 256k (the series uses 192k), as chosen for Ep78: at 192k the Ep78 decode overshot to +0.9 dBFS at one narration transient; at 256k the decoded peak matched the source. The Ep98 mix is checked again after the encode (qc98_video.sh).
# the mix is re-levelled to a true peak of -2.8 dBFS first (music/lowtp98.py), because the AAC step raises the peak a little
mkdir -p music/out98
python3 music/lowtp98.py /home/claude/score/out/ep98_mix/ep98_audio_mix.wav music/out98/ep98_final_lowtp.wav -2.8
ffmpeg -y -v error -i music/out98/ep98_final_lowtp.wav -c:a aac -b:a 256k -ar 48000 -ac 2 $R/ep98_audio.m4a
X="-c:v libx264 -preset ${PRESET:-medium} -b:v 8000k -maxrate 12000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -g 60 -r 30"
echo "pass1 $(date +%T)"
ffmpeg -y -v error -f concat -safe 0 -i $R/list.txt -an $X -pass 1 -passlogfile $R/ep98_pass -f mp4 /dev/null
echo "pass2 $(date +%T)"
ffmpeg -y -v error -f concat -safe 0 -i $R/list.txt -i $R/ep98_audio.m4a -map 0:v:0 -map 1:a:0 $X -pass 2 -passlogfile $R/ep98_pass -c:a copy -movflags +faststart -t 90 $O/$N.mp4
echo "done $(date +%T)"
ls -l $O/$N.mp4
sha256sum $O/$N.mp4 | tee $O/$N.mp4.sha256
