#!/bin/bash
# usage: encode54.sh  -> ep54_out/LivingWord_Ep54_Exodus4_SendSomeoneElse.mp4 (two-pass ABR 8000k, AAC 192k)
# Joins ep54_render/seg_0..5.mp4 (silent, crf 14) and muxes music/out54/ep54_narrated_mix.wav. Same targets as Ep8.
set -e
cd /home/claude
R=ep54_render; O=ep54_out; N=LivingWord_Ep54_Exodus4_SendSomeoneElse
printf "file 'seg_%s.mp4'\n" 0 1 2 3 4 5 > $R/list.txt
for k in 0 1 2 3 4 5; do [ -s $R/seg_$k.mp4 ] || { echo "missing seg_$k"; exit 1; }; done
ffmpeg -y -v error -f concat -safe 0 -i $R/list.txt -c copy $R/ep54_joined.mp4
# the first Ep54 encode (mix muxed directly) measured -1.1 dBFS true peak after AAC; the mix is re-levelled to TP -2.2 first (music/lowtp54.py), which measured -1.9 dBFS after AAC
python3 music/lowtp54.py music/out54/ep54_narrated_mix.wav music/out54/ep54_final_lowtp.wav
ffmpeg -y -v error -i music/out54/ep54_final_lowtp.wav -c:a aac -b:a 192k -ar 48000 -ac 2 $R/ep54_audio.m4a
X="-c:v libx264 -preset ${PRESET:-medium} -b:v 8000k -maxrate 12000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -g 60 -r 30"
echo "pass1 $(date +%T)"
ffmpeg -y -v error -i $R/ep54_joined.mp4 -an $X -pass 1 -passlogfile $R/ep54_pass -f mp4 /dev/null
echo "pass2 $(date +%T)"
ffmpeg -y -v error -i $R/ep54_joined.mp4 -i $R/ep54_audio.m4a -map 0:v:0 -map 1:a:0 $X -pass 2 -passlogfile $R/ep54_pass -c:a copy -movflags +faststart -t 90 $O/$N.mp4
echo "done $(date +%T)"
ls -l $O/$N.mp4
sha256sum $O/$N.mp4 | tee $O/$N.mp4.sha256
