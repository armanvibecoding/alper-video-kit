#!/bin/zsh
# v9c kapı turu: hepsi teslim dosyası ya da güncel kaynak üzerinde ölçer; kırma testi önce.
cd "${0:A:h}"
E=../../..; S="${TMPDIR:-/tmp}/alper-kit"; mkdir -p "$S"
OUT=$E/AlperBoraCom3-v9c-hf.mp4; X1=$E/v6-parca/AlperBoraCom3-v9c-1x.mp4
echo "== kirma v9c"; ./kirma_v9c.sh | tail -1
echo "== kirma v9 (eski 5)"; ./kirma_gorsel_uyum.sh | tail -1
echo "== hiz"; python3 hiz_dogrula.py $X1 $OUT 2>&1 | tail -2
echo "== lufs"; V6OUT=$X1 python3 kapilar.py 2>&1 | grep -i lufs | tail -3
echo "== gorsel_uyum"; python3 gorsel_uyum.py 2>&1 | head -1
echo "== soz_yazi"; python3 soz_yazi.py | tail -1
echo "== telefon"; python3 telefon_plan.py | tail -3
echo "== program_pay"; python3 program_pay.py
echo "== kesik_kenar"; python3 kesik_kenar.py | tail -1
echo "== saat_kodu"; python3 saat_kodu.py $OUT | tail -4
echo "== ham_ui"; python3 ham_ui.py $X1 2>&1 | tail -2
echo "== bozukluk"; rm -rf "${S:?}"/boz9c; python3 bozukluk.py $OUT $S/boz9c > $S/k_boz9c.txt 2>&1; grep -cE "^(empty|dip)" $S/k_boz9c.txt; python3 boz_sinif.py $S/k_boz9c.txt > $S/boz_v9c_sinif.md; grep -c "GERÇEK" $S/boz_v9c_sinif.md
echo "== bos_kare"; python3 bos_kare.py $OUT 2 2>&1 | tail -2
