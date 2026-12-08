#!/bin/zsh
# extract footage plate for a v6 block: ./mkplate.sh e1  (frames from bloklar.tsv)
cd "${0:A:h}"
FF="${FF:-ffmpeg}"
for n in "$@"; do
  read a b <<< "$(awk -v n=$n '$1==n{print $2, $3}' bloklar.tsv)"
  "$FF" -nostdin -v error -y -ss $(python3 -c "print($a/30)") -i ../../../AlperBoraCom3-final-sansurlu.mp4 -frames:v $((b-a)) -an -c:v libx264 -crf 8 -g 15 -pix_fmt yuv420p ../../../hf/assets/v6/$n.mp4 && echo "$n plate $((b-a))"
done
