#!/bin/zsh
# v9c kırma testi: v9b kaynakları (../kirma_v9c, cp -p) ve v9b teslim videosu üzerinde, V9B-DENETIM'in bulduğu HER zaman kapıda çıkmalı.
cd "${0:A:h}"; K=../kirma_v9c; E=../../..; ok=0; n=0
chk() { n=$((n+1)); if print -r -- "$2" | grep -qE "$3"; then ok=$((ok+1)); echo "  YAKALADI  $1"; else echo "  KAÇIRDI   $1  (beklenen: $3)"; fi; }
G=$(GU_SRC=$K GU_TSV=$K/bloklar.tsv python3 gorsel_uyum.py --no-write 2>&1)
chk "05:11 ABD bayraklı yavru"          "$G" "5:11.*R8"
chk "06:33 ABD bayraklı yavru"          "$G" "6:33.*R8"
chk "10:30 'bu ürünü' üstünde köpek"    "$G" "10:29.*R9"
chk "07:38 telefonda Husky (452-457)"   "$G" "7:38.*R9"
C=$(python3 kesik_kenar.py --src $K --tsv $K/bloklar.tsv 2>&1)
chk "04:23-04:29 sol kenardan kesik panel" "$C" "4:2[3-9].*y5@camShow256"
chk "00:55 telefon başlığı üstten kesik"   "$C" "0:5[4-9].*p30"
chk "02:48-02:55 panel kesik (Y3)"         "$C" "2:(4[89]|5[0-5]).*y90"
chk "03:30 kart kenarı kesik (#25)"        "$C" "3:3[01].*y4@camShow204"
chk "05:32 panel kesik (Y3)"              "$C" "5:3[23].*y6@camShow325"
cp telefon_plan.py $K/_tp.py; T=$(cd $K && python3 _tp.py 2>&1); rm -f $K/_tp.py
chk "09:34-11:41 127 sn telefon yok"       "$T" "BULGU: son telefon"
S=$(python3 saat_kodu.py $E/AlperBoraCom3-v9b-hf.mp4 --from 430 --to 530 2>&1)
chk "07:2x/07:46 ham saat 31:07"           "$S" "BULGU 7:2"
chk "08:05 ham saat 33:20"                 "$S" "BULGU 8:0[5-8]"
chk "08:32-08:36 ham saat 36:22"           "$S" "BULGU 8:3[2-9]"
echo "kırma v9c: $ok/$n yakalandı"; [ $ok = $n ]
