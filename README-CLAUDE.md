# Alper videosu — düzenleme kiti (Claude için)

Bu belge sana, yani Alper'in Claude'una yazıldı. Amaç: "AlperBoraCom3" tanıtım videosunun (yatay 1920×1080, 30 fps, yaklaşık 11:40) istenen bir saniyesini ya da bölümünü düzenleyip videonun tamamını aynı kalitede yeniden üretebilmen. Kullanıcın "şu saniyedeki şunu değiştir" dediğinde buradaki tarifi izle. **Önce `CALISMA-GUNLUGU.md`'yi oku:** neyin denendiği, neyin reddedildiği ve kurucunun birebir geri bildirimleri orada.

## 0. Önce bil
- Video üç katmandan oluşur: **taban kurgu** (Alper'in kesilmiş ekran kaydı + konuşması: `edit/AlperBoraCom3-final-sansurlu.mp4`), onun üstüne **HyperFrames blokları** (HTML → video, kare kare render), en sonda **ses miksi + 1.1x hızlandırma** (yalnız konuşmasız aralıklar).
- Konuşma sesi hiçbir adımda değişmez; yalnız konuşmasız boşluklar 1.1x hızlanır. Kapılar bunu ölçer.
- Ham kayıt `ham/AlperBoraCom3.mov` (13:42, kesilmemiş, sansürsüz; pakette HEVC'ye yeniden kodlanmış hali var: kare sayısı 24678, süre ve çözünürlük orijinalle aynı, ses kayıpsız ALAC ve örnek-tam aynı, görüntü PSNR 44–52 dB). Taban kurgu ondan 15 kesimle çıkarıldı (`edit/EDIT-LISTESI.md`) ve 467,85–488,75 sn (taban saniyesi) aralığı sansürlendi. Ham kayıttan o aralığı yeniden kullanma.
- Claude ses dinleyemez. Teslimden önce videoyu bir ses modeline (ör. Gemini) dinlet: döküm, kesinti, ses dengesi. Bulguyu ölçümle doğrula (LUFS, korelasyon).

## 1. Hızlı tarif: "T. saniyede X'i değiştir" (son videoyu yamalama)
Tam zinciri (bütün blokları render, birleştir, hızlandır) koşmana gerek yok. Yalnız değişen bloğu render edip son videoda o aralığı değiştir:
1. Son videoyu indir (artifact, "Son video") ve `edit/` altına koy.
2. Saniyeyi bloğa çevir: `cd edit/arastirma/hf/v6 && python3 zaman.py 7:32` → hangi blok(lar), blok içi yerel saniye, taban saniyesi F. Listedeki SON blok ekranda en üsttedir; onu düzenle.
3. Blok dosyalarını aç: `<blok>.html` (sahne işaretlemesi) + `<blok>.js` (GSAP zaman çizelgesi) [+ `<blok>.css`]. y90 ve v9 sonrası `y*` blokları `vgen.py` ile üretilir: değişikliği `vgen.py` içindeki sahne listesinde yap, sonra `python3 vgen.py <blok>`.
4. Düzenle. Kurallar: §5. Sahne sarmalayıcılarındaki `data-f="fin,fout"` TABAN saniyesidir (F), blok yereli değil. JS'te zamanlar da F'dir: `L(F)` yerele çevirir.
5. Plaka: `./mkplate.sh <blok>` (yalnız o blok için, taban kurgudan; `b*` blokları hazır `assets/v5/` plakalarını kullanır).
6. Kontrol: `./snap.sh <blok>` (build + `hyperframes check` + bbox kapısı; `issues 0` görmelisin). İstersen kare: `./snap.sh <blok> "1.0,2.5"`.
7. Yalnız o bloğu ham kayıttan render et: `./render.sh <blok>` → `edit/v6-parca/<blok>.mp4`, satır sonunda `frames N want N` eşit olmalı.
8. Son videoda o aralığı değiştir (aynı 1.1x hız oranıyla, ses dokunulmaz):
   `V6DIR=$PWD FF=ffmpeg python3 blok_yama.py ../../../AlperBoraCom3-v9c-hf.mp4 <blok> ../../../v6-parca/<blok>.mp4 ../../../AlperBoraCom3-v9c-yama.mp4`
   - Betik bloğun ekranda göründüğü aralıkları bulur (render'lar opak; sonra başlayan blok üstte kalır), her aralığı `hizlandir.json`'daki 1.1x sınırlarında böler, T eksenine yerleştirir ve son videonun üstüne overlay eder (`trim` + `setpts=(PTS-STARTPTS)/hız + T0` + hızlanan parçada `fps=30:round=near`). Ses `-c:a copy`.
   - Önce `--pencere` ile yalnız değişen aralığı ±2 sn yazdır ve kontrol et, sonra pencere olmadan tam dosyayı yaz.
   - Sınandı: aynı blok yamalanınca değişen aralıkta PSNR ≥48,9 dB (b05 1x aralık, o2 1.1x aralık + üstte p17); 1 kare kaydırılmış blok 22,5 dB'ye düşer (kırma testi); damgalı test bloğu yalnız kendi aralığını değiştirdi.
9. Kapılar: §4'teki bozukluk ve görsel uyum kapıları + değişen aralığın 4 fps kontağı. SFX değiştiyse ya da blok aralığı (`bloklar.tsv`) değiştiyse yama yetmez: tam zincir (§3).

## 2. Dosya haritası
Her şey tek artifact'te (kurucunun "Alper video kiti" sayfası, "İndir" bölümü). İndirme claude.ai oturumu açık tarayıcıda olur, curl çalışmaz. Kullanıcıdan indirdiği klasörün yolunu iste. Üç parça grubu var:
- `proje.part-*.zip` → birleştir: `alper-video-kit-proje.tar` → `tar -xf alper-video-kit-proje.tar` (README, bu günlük, taban kurgu, HyperFrames projesi, assets, betikler, `bloklar.tsv`, `zaman.py`, `blok_yama.py`, `dokum.json`). Blok render'ları (`v6-parca/*.mp4`) pakette YOK, `render.sh` ile üretilir.
- `ham.part-*.zip` → `AlperBoraCom3-hevc.mov` → `alper-video-kit/ham/AlperBoraCom3.mov` olarak koy.
- `son.part-*.zip` → son video → `alper-video-kit/edit/` altına.
Birleştirme: her zip'i aç (`for z in ham.part-??.zip; do unzip -o -q "$z"; done`), parçaları sırayla ekle (`cat ham.part-?? > AlperBoraCom3-hevc.mov`), `shasum -a 256 -c SHA256SUMS.txt` ile doğrula.

| Yol | Ne | Not |
|---|---|---|
| `ham/AlperBoraCom3.mov` | Ham ekran kaydı (HEVC, 288 MiB) | Artifact, `ham.part-*` |
| `edit/AlperBoraCom3-final-sansurlu.mp4` | Taban kurgu (F ekseni) | Her şeyin altı; plaka ve sesin kaynağı |
| `edit/AlperBoraCom3-v9c-hf.mp4` | Teslim edilen son video (T ekseni) | Artifact, `son.part-*` |
| `edit/hf/` | HyperFrames projesi (tek `index.html` yuvası) | `assets/` içinde reel klipleri, ikonlar, fontlar, sfx |
| `edit/hf/assets/v6/` | o/e/x/y/p blok plakaları | Pakette YOK (1 GB; yalnız `balS.mp4` var). `./mkplate.sh <blok>` tabandan üretir. `b*` blokları `assets/v5/` plakalarını kullanır, onlar pakette |
| `edit/arastirma/hf/v6/` | Blok kaynakları + tüm betikler | `bloklar.tsv`, `build.py`, `vgen.py`, kapılar |
| `edit/arastirma/hf/v6/bloklar.tsv` | `blok başlangıç_karesi bitiş_karesi` (F×30) | Birleştirmede başlangıca göre sıralanır, sonra gelen üstte |
| `edit/v6-parca/*.mp4` | Blok render'ları | Pakette YOK. Yama yolu (§1) yalnız değişen bloğu ister; tam zincir (§3) hepsini ister: `./render.sh $(awk '{print $1}' bloklar.tsv) a1` |
| `edit/arastirma/hf/V9-YON.md` | Onaylı stil yönü | §5'te özet |
| `edit/arastirma/hf/GORSEL-UYUM.md`, `BOZUKLUK-LISTESI.md`, `V9-DENETIM.md`, `V9B-DENETIM.md`, `V7-INCELEME.md`, `V8-TAM-INCELEME.md` | Kapı ve denetim raporları | Açık işler V9-DENETIM'de |
| `CALISMA-GUNLUGU.md` | Sürüm sürüm ne yapıldı, kurucu geri bildirimi, reddedilenler, açık işler | İlk okunacak |
| `edit/dokum.json`, `arastirma/hf/v6/kelimeler.json` | Kelime zamanlı döküm (whisper) | Yazı zamanlaması buradan |
| `edit/EDIT-LISTESI.md`, `edit/build/*.py` | Ham → taban kurgu kesim listesi ve betikleri | Taban kurguyu değiştirmek istersen |

## 3. Kurulum ve zincir
- Gerekenler: Node 22+, `npx hyperframes` (bu proje 0.10.23 ile render edildi; `hf/package.json` 0.10.20 der, ikisi de çalışır), ffmpeg/ffprobe, Python 3.9+ ve `numpy`. bbox kapısı için Puppeteer'ın Chrome'u.
- Ortam değişkenleri (pakette betikler bunları okur):
  - `FF` = ffmpeg yolu (yoksa `ffmpeg`), `FP` = ffprobe yolu (yoksa `ffprobe`).
  - `HF_NPX` = hyperframes'in kurulu olduğu `node_modules` klasörü: `dirname $(dirname $(find ~/.npm/_npx -path "*node_modules/hyperframes/package.json" | head -1))`. Bir kez `npx hyperframes --version` çalıştırınca oluşur.
  - `CHROME_BIN` = bbox.mjs için Chrome (Puppeteer'ınki ya da Google Chrome).
  - İsteğe bağlı: `OCR_BREAK` (ocr_v8.py kırma testi için yazı içeren bir jpg), `LUCIDE_DIR` (ikon_uret.mjs, `npm i lucide` sonrası `node_modules/lucide/dist/esm/icons`). İkonlar zaten `ikon.js` içinde hazır.
  - İlk kurulum: tar'ı aç, `cd alper-video-kit/edit/arastirma/hf/v6`, `for n in $(awk '{print $1}' bloklar.tsv); do case $n in b*) ;; *) ./mkplate.sh $n;; esac; done` (plakalar, birkaç dakika). Blok render'ları pakette yok: yama yolunda yalnız değişen bloğu, tam zincirde hepsini render et (52 blok, M serisi Mac'te birkaç saat).
- Tam zincir (`arastirma/hf/v6/run_v9.sh`): plakalar → her blok `snap.sh` + `render.sh` → `python3 ses_miks.py` (konuşma + sfx → `v6-parca/ses-v6.wav`) → `python3 birlestir_video.py` (a1 teaser + taban + bütün bloklar üst üste → `v6-parca/video-sessiz.mp4`) → ffmpeg ile ses+görüntü → `AlperBoraCom3-v9-1x.mp4` → `python3 hizlandir.py <1x> edit/AlperBoraCom3-v9c-hf.mp4`. Tam zincir `hizlandir.json`'u yeniden yazar; `zaman.py` ve `blok_yama.py` o json'u kullanır.
- Tek blok değiştiyse yalnız o bloğu render et, sonra `ses_miks.py` (sfx değiştiyse), `birlestir_video.py`, mux, `hizlandir.py`. Birleştirme ve hızlandırma tüm videoyu yeniden kodlar (Apple M serisinde birkaç dakika).
- Zaman eksenleri: `T` teslim saniyesi; `X = 1x` birleşik video saniyesi; `F` taban saniyesi; kare = F×30. `X = F + 7.5` (a1 teaser 411 kare, taban 186. kareden başlar). `T = X − (T'den önceki 1.1x aralıklarda kazanılan süre)`; aralıklar `hizlandir.json` içinde (`gaps_out1x`). İlk 13.7 sn (teaser + satış sahnesi, `a1.html`) hızlanmaz. `zaman.py` bu çeviriyi yapar.

## 4. Kapılar (hepsi geçmeden teslim yok)
| Kapı | Komut | Geçme ölçütü |
|---|---|---|
| HyperFrames lint | `./snap.sh <blok>` | `check True`, ERR satırı yok |
| Yazı kutusu / taşma / hayalet yazı / boş cihaz | `node bbox.mjs <blok>.bbox.json 0.1` (snap.sh içinde) | `issues 0`; çıktıdaki `program-ani` yüzdesi v9 bloklarında %25–35 hedef |
| Görsel-söz uyumu | `python3 gorsel_uyum.py` | 0 bulgu (çıkış kodu 0); rapor `GORSEL-UYUM.md` |
| Render kare sayısı | `./render.sh <blok>` | `frames N want N` eşit |
| Bozukluk (titreme, boş kare, kararma) | `python3 bozukluk.py edit/AlperBoraCom3-v9c-hf.mp4 <çıktı_klasörü>` | 0 olay |
| Ham arayüz | `python3 ham_ui.py edit/v6-parca/AlperBoraCom3-v9-1x.mp4` | sabit kamera + vurgusuz ham kayıt 4 sn'yi geçmez |
| Ek, dikiş, balon, konuşma | `V6OUT=edit/v6-parca/AlperBoraCom3-v9-1x.mp4 python3 kapilar.py` | `blackdetect 0`, `balloon_bad_frames 0`, blok başına `speech_corr` ≈ 1 (v8c: 0,9996–0,9999), `lufs_out` ≈ −14 |
| v9c kapı seti (hepsi bir arada) | `zsh kapilar_v9c.sh` | soz_yazi, telefon_plan, kesik_kenar, saat_kodu, program_pay, gorsel_uyum R0–R9 → 0 bulgu; kırma testi `zsh kirma_v9c.sh` 13/13 |
| Hızlandırma | `python3 hiz_dogrula.py <1x> <teslim>` | konuşma parçaları 1x ile örtüşür (gecikme ~0), A/V süreleri eşit |

Kırma testi: bir kapıyı değiştirirsen önce bilinen bir kusuru yakaladığını göster (ör. gorsel_uyum eski bloklarda 11:33'teki bebek çemberini bulmalı). Eşik iş geçsin diye gevşetilmez.

## 5. Onaylı stil (V9-YON özeti) ve yasaklar
- **Program görünür:** her 15–25 sn'de 3–6 sn "program anı": gerçek arayüz temiz, karartma ≤%15, sanal kamera konuşulan öğeye 1.3–2.0x yaklaşır, tek vurgu (halka/çizgi/spot), en fazla 1 küçük etiket. Alper "ekranda / şu anda / gördüğünüz gibi" dediğinde mutlaka.
- **Telefon yansıması:** iPhone yansıması + program ekranı birlikte, 30–45 sn'de bir en az 3 sn, kısa Türkçe etiketle ("telefon: algoritma eğitiliyor").
- **Her grafik sahnede bir şey olur:** UI-lift, gerçek değer sayacı, reel→puan geçişi, tarama çizgisi, paralaks reel yığını, bölünmüş ekran. Yazı en fazla 1 anahtar kelime + 1 alt satır. Yalnız yazıdan oluşan sahne art arda en fazla 2.
- **Akış:** konu değişince sert kesim, aynı konuda motive geçiş. Sahne 2–5 sn. Aynı yerleşim üst üste en fazla 2 kez. Yeni konu ilk geçtiğinde önce ne olduğunu gösteren kare.
- **Görsel-söz uyumu:** reel/ürün karesi yalnız konuşma o videoyu ya da ürünü anlatırken. Etiketli çember/kartta ("Yapay zekâ", "E-ticaret", "Öğrenciler") rastgele reel yok; etikete uygun ikon/logo ya da program ekranı. Bebek/çocuk karesine nişangâh, kalp, tik, halka, "doğum" yazısı yok. Reeller zamanla değişir: reelin her karesini kontrol et (bebeksiz döngüler: `hf/assets/v9/c_*.mp4`).
- **Yazı:** kelime söylenmeden görünmez, söylenince bir sonraki karede tam görünür (soluk ön yazı yok). Güvenli alan x 60–1860; Alper'in yuvarlak kamera balonu ve alt altyazı bandı kapanmaz.
- **Yasak:** çizgi ikon kahraman, boş cihaz çerçevesi, gri kart taslağı, degrade ekran, 4 sn'den uzun boş/karanlık ekran, sahne ilk karesinin boş açılması (geçişte boş kare), uydurma sayı (değerler kayıttaki gerçek değerler).
- **Ses:** konuşma örnek-tam korunur; sfx konuşmanın altında (−22…−33 dB). Toplam −14 LUFS.

## 6. Sık hatalar
- `hf/index.html` tek yuvadır: `build.py` her bloğu oraya yazar. İki bloğu aynı anda render etme.
- `data-f` ve JS zamanları taban saniyesi (F). Teslim saniyesini (T) doğrudan yazarsan her şey 7–15 sn kayar; `zaman.py` kullan.
- Plaka eksikse render siyah çıkar: `./mkplate.sh <blok>` (taban kurgudan `hf/assets/v6/<blok>.mp4`).
- Blok süresi `bloklar.tsv`'den gelir; aralığı değiştirirsen plakayı yeniden üret ve komşu bloklarla çakışmaya bak (sonra başlayan üstte kalır).
- `hizlandir.json` her tam render'da yeniden yazılır; `zaman.py` ve `ocr_v8.py` aynı render'ın json'unu ister.
- GSAP CDN'den yüklenir; çevrimdışıysan bbox.mjs onu `HF_NPX/hyperframes/dist/vendor/npm/` altından verir, render için hyperframes kendisi halleder.
- e1 ile x1 aynı aralıkta: o aralıkta yalnız x1'in sfx'i çalar (ses_miks.py).
- Teslim edilen her video için: 1 fps kontak sayfası çıkar ve gözle bak (`ffmpeg -i video.mp4 -vf "fps=1/2,scale=480:-1,tile=6x5" -frames:v 1 sayfa.jpg` ve `-ss` ile ilerle).

## 7. Çalışma günlüğü
`CALISMA-GUNLUGU.md` (paket kökünde): v1→v9c sürümleri, kurucunun her geri bildirimi (birebir), reddedilenler ve nedenleri (v8 aşırı düzeltme, yalnız yazı animasyonu, es yok, bebek/çocuk karesi…), onaylı stil, açık işler, kapıların neyi yakalayıp neyi kaçırdığı. Bir değişikliğe başlamadan önce oku; reddedilmiş bir yolu tekrar deneme.
