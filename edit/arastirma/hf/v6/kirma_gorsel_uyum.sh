#!/bin/zsh
# Kırma testi (V9-DENETIM 2026-12-08): v9 kaynak dondurması + v9 blok listesi -> denetçinin 5 zamanı yakalanmalı
H=${0:A:h}; K=$H/../kirma_v9b
OUT=$(cd $H && GU_SRC=$K GU_TSV=$K/bloklar.v9.tsv python3 gorsel_uyum.py --no-write 2>&1)
ok=0
for want in "1:22.*R4" "3:18.*R6" "| y3 | render.*R0" "4:23.*R5" "6:27.*R7"; do
  if print -r -- "$OUT" | grep -q -- "$want"; then echo "yakalandı: $want"; else echo "KAÇTI: $want"; ok=1; fi
done
exit $ok
