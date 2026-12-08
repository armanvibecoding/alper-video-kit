#!/bin/zsh
# v9b: source has an old edit's graphic from F531.33 (Su Püskürten Alarm Saati card) -> freeze plate on the last raw frame
# usage: ./freezeplate.sh NAME CUT_F   (plate assets/v6/NAME.mp4 starts at its bloklar.tsv frame)
cd "${0:A:h}"
FF="${FF:-ffmpeg}"
n=$1; read a b <<< "$(awk -v n=$n '$1==n{print $2, $3}' bloklar.tsv)"
keep=$(python3 -c "print(int($2*30)-$a)"); tot=$((b-a))
P=../../../hf/assets/v6/$n.mp4
"$FF" -nostdin -v error -y -i $P -vf "trim=end_frame=$keep,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop=$((tot-keep))" -frames:v $tot -an -c:v libx264 -crf 8 -g 15 -pix_fmt yuv420p $P.tmp.mp4 && mv $P.tmp.mp4 $P && echo "$n frozen from F$2 ($keep/$tot)"
