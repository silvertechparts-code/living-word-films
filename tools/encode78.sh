#!/bin/bash
# usage: encode78.sh  -> ep78_out/LivingWord_Ep78_Exodus28_NamesOnHisHeart.mp4 (two-pass ABR 8000k, AAC 256k)
# Joins ep78_render/seg_0..5.mp4 (silent, crf 14) and muxes music/out78/ep78_narrated_mix.wav. Same targets as Ep8.
set -e
cd /home/claude
R=ep78_render; O=ep78_out; N=LivingWord_Ep78_Exodus28_NamesOnHisHeart
printf "file 'seg_%s.mp4'\n" 0 1 2 3 4 5 > $R/list.txt
for k in 0 1 2 3 4 5; do [ -s $R/seg_$k.mp4 ] || { echo "missing seg_$k"; exit 1; }; done
ffmpeg -y -v error -f concat -safe 0 -i $R/list.txt -c copy $R/ep78_joined.mp4
# AAC is 256k for Ep78 (the series uses 192k): at 192k the decoded audio overshot to +0.9 dBFS at 45.9 s (one narration transient, 'table'); at 256k the decoded peak matches the source (measured on a 40-52 s excerpt, then on the whole file).
# the mix is re-levelled to a true peak of -2.8 dBFS first (music/lowtp78.py), because the AAC step raises the peak a little
python3 music/lowtp78.py music/out78/ep78_narrated_mix.wav music/out78/ep78_final_lowtp.wav -2.8
ffmpeg -y -v error -i music/out78/ep78_final_lowtp.wav -c:a aac -b:a 256k -ar 48000 -ac 2 $R/ep78_audio.m4a
X="-c:v libx264 -preset ${PRESET:-medium} -b:v 8000k -maxrate 12000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -g 60 -r 30"
echo "pass1 $(date +%T)"
ffmpeg -y -v error -i $R/ep78_joined.mp4 -an $X -pass 1 -passlogfile $R/ep78_pass -f mp4 /dev/null
echo "pass2 $(date +%T)"
ffmpeg -y -v error -i $R/ep78_joined.mp4 -i $R/ep78_audio.m4a -map 0:v:0 -map 1:a:0 $X -pass 2 -passlogfile $R/ep78_pass -c:a copy -movflags +faststart -t 90 $O/$N.mp4
echo "done $(date +%T)"
ls -l $O/$N.mp4
sha256sum $O/$N.mp4 | tee $O/$N.mp4.sha256
