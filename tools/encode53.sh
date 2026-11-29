#!/bin/bash
# usage: encode53.sh  -> ep53_out/LivingWord_Ep53_Exodus3_TheBurningBush.mp4 (two-pass ABR 8000k, AAC 192k)
# Joins ep53_render/seg_0..5.mp4 (silent, crf 14) and muxes music/out53/ep53_narrated_mix.wav. Same targets as Ep8.
set -e
cd /home/claude
R=ep53_render; O=ep53_out; N=LivingWord_Ep53_Exodus3_TheBurningBush
printf "file 'seg_%s.mp4'\n" 0 1 2 3 4 5 > $R/list.txt
for k in 0 1 2 3 4 5; do [ -s $R/seg_$k.mp4 ] || { echo "missing seg_$k"; exit 1; }; done
ffmpeg -y -v error -f concat -safe 0 -i $R/list.txt -c copy $R/ep53_joined.mp4
# the first Ep52 encode (mix muxed directly) measured -1.1 dBFS true peak after AAC; the mix is re-levelled to TP -2.2 first (music/lowtp53.py), which measured -1.9 dBFS after AAC
python3 music/lowtp53.py music/out53/ep53_narrated_mix.wav music/out53/ep53_final_lowtp.wav
ffmpeg -y -v error -i music/out53/ep53_final_lowtp.wav -c:a aac -b:a 192k -ar 48000 -ac 2 $R/ep53_audio.m4a
X="-c:v libx264 -preset ${PRESET:-medium} -b:v 8000k -maxrate 12000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -g 60 -r 30"
echo "pass1 $(date +%T)"
ffmpeg -y -v error -i $R/ep53_joined.mp4 -an $X -pass 1 -passlogfile $R/ep53_pass -f mp4 /dev/null
echo "pass2 $(date +%T)"
ffmpeg -y -v error -i $R/ep53_joined.mp4 -i $R/ep53_audio.m4a -map 0:v:0 -map 1:a:0 $X -pass 2 -passlogfile $R/ep53_pass -c:a copy -movflags +faststart -t 90 $O/$N.mp4
echo "done $(date +%T)"
ls -l $O/$N.mp4
sha256sum $O/$N.mp4 | tee $O/$N.mp4.sha256
