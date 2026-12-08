#!/bin/zsh
cd "${0:A:h}"
E="${0:A:h}/../../.."
FF="${FF:-ffmpeg}"
PB=(p01 p02 p03 p04 p05 p06 p07 p08 p09 p10 p11 p12 p13 p14 p15 p16 p17 p18 p19)
for n in $PB; do [ -f ../../../hf/assets/v6/$n.mp4 ] || zsh mkplate.sh $n; done
for n in $PB y90 a1 b01 o1 x1 y4 y5 y6 y7 y8 y9 y11 y12 y13 y14 o2 b07 b13; do
  echo "== $n $(date +%H:%M:%S)"
  [ $n = a1 ] || ./snap.sh $n 2>&1 | grep -E "samples|ERR"
  ./render.sh $n
done
echo "== ses_miks $(date +%H:%M:%S)"; python3 ses_miks.py || exit 1
echo "== birlestir $(date +%H:%M:%S)"; python3 birlestir_video.py || exit 1
"$FF" -nostdin -v error -y -i $E/v6-parca/video-sessiz.mp4 -i $E/v6-parca/ses-v6.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart $E/v6-parca/AlperBoraCom3-v9-1x.mp4 || exit 1
echo "== hizlandir $(date +%H:%M:%S)"; python3 hizlandir.py $E/v6-parca/AlperBoraCom3-v9-1x.mp4 $E/AlperBoraCom3-v9-hf.mp4 || exit 1
ls -la $E/AlperBoraCom3-v9-hf.mp4; df -h /System/Volumes/Data | tail -1; echo "DONE $(date +%H:%M:%S)"
