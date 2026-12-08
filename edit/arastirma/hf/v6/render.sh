#!/bin/zsh
# render blocks into v6-parca: ./render.sh b01 o1 ...
cd "${0:A:h}"
export DO_NOT_TRACK=1
FP="${FP:-ffprobe}"
for n in "$@"; do
  if [ "$n" = a1 ]; then cp a1.html ../../../hf/index.html; else python3 build.py $n >/dev/null || exit 1; fi
  (cd ../../../hf && npx hyperframes render -o ../v6-parca/$n.mp4 --crf 14 </dev/null >/dev/null 2>&1)
  want=$(awk -v n=$n '$1==n{print $3-$2}' bloklar.tsv)
  got=$("$FP" -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 ../../../v6-parca/$n.mp4)
  echo "$n frames $got want $want $(date +%H:%M:%S)"
done
