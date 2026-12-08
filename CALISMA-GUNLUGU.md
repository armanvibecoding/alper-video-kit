# Çalışma günlüğü — AlperBoraCom3 videosu (Claude için)

Bu dosya, bu videoda neyin denendiğini, neyin reddedildiğini ve neden reddedildiğini anlatır. Bu konuşmayı hiç görmeden aynı noktadan devam etmen için yazıldı. Tarihler 2026-12. "Kurucu", videoyu yaptıran ekibin karar vericisidir. "Alper", videodaki kişi ve kanalın sahibidir.
Kaynak dosyalar pakette: `edit/arastirma/hf/` altında V7-INCELEME, V8-TAM-INCELEME, V9-YON, V9-DENETIM, V9B-DENETIM, BOZUKLUK-LISTESI, YANLIS-GORSEL-LISTESI, GORSEL-UYUM*. Ayrıntı orada, bu dosya özettir.

## 1. Tek cümlede durum
Onaylı dil **v9**: büyük 3B nesne grafikleri ve "program anları" (temiz arayüz + yavaş kamera + tek vurgu) dönüşümlü gelir, görsel sözle uyumlu olur. Teslim dosyası **`AlperBoraCom3-v9c-hf.mp4`** (v9 → v9b → v9c: iki bağımsız denetim turunun düzeltmeleri). Sonraki adımlar: v9c denetimi, Gemini ses kontrolü ve kurucu onayı. Sonraki düzenlemeler bu dosyanın üstüne yapılır (README §1).

## 2. Sürüm sürüm

| Sürüm | Ne yapıldı | Sonuç |
|---|---|---|
| edit-v1…v4 (6→7 Ara gece) | Ham kayıttan 15 kesim (dolgu, tekrar), kutulu altyazı, müzik. Gemini 3 tur dinledi | "nde / ille / da" hece artıkları 3 turda tam gitmedi, kesim listesi `EDIT-LISTESI.md` |
| final (7 Ara 05:53) | "Alper stili": Alper'in 4 YouTube + 3 reel videosu incelendi; koyu kutu #1C1C1C, kırmızı vurgu, 6 bölüm kartı, kutulu altyazı (445 öbek), zoom yok. Gemini 2 tur: K06 hece yutması düzeltildi, ~35 altyazı düzeltmesi | Teslim edildi (11:39,9) |
| v2-dinamik (13:05) | Alper'in isteği: "ilk 30 sn çok dinamik, siyah-beyaz, ekstra motion grafik" (son 2 YouTube videosu gibi). HyperFrames ile 12 sahnelik giriş | Ara adım |
| v3 (13:26) | Teaser ("Hangi ürünü satalım?"), gerçek ekran b-roll, sansür (bir site adı) | Ara adım |
| giriş v4 (14:37) | 7 videonun ilk 30 sn'si incelendi, SPEC'e birebir giriş | **REDDEDİLDİ**, kurucu: "genel animasyonlar, tipografi, efektler acayip kötü" |
| final-sansürlü (15:02) | Kurucu kararı: hareketli giriş yok, sade final + sansür (467,85–488,75 sn) | **Bugünkü taban kurgu** (`AlperBoraCom3-final-sansurlu.mp4`) |
| HF örnek v1/v2/v3 (17:56–18:26) | HyperFrames registry bileşenleriyle 10–18 sn örnek | v1 "güzel ama geliştir", v2 "gözle görülür fark yok", v3 **"aşırı beğendim"** |
| v5 (19:43) | v3 dili tam videoya: 13 blok, kahraman grafik + takeover karartma + SFX | Ara adım |
| v4-satış (19:50) | a1 teaser'a Shopify satış kanıtı sahnesi | Korundu (a1) |
| v6 (21:21) | İlk 30 sn kahraman dili, sonrası ham kayıt + köşede küçük eşlik kartları | **REDDEDİLDİ**, kurucu: "ilk 30 sn hariç animasyon yok/az/manasız". Tel çerçeve kart ve ince çizgi "bar" = "çok kötü tasarım" |
| v7 / v7b örnek (23:13–23:47) | Animasyon tüm videoya; 3B telefon, masa+eller | **REDDEDİLDİ**, kurucu: "ellerim masada çok kötü", "0:18 IG/telefon/bar kötü" → V7-INCELEME.md (soluk ön-yazı, çakışan metin, boş kalıp, renkli leke, küçük ölçek) |
| v8 örnek (8 Ara 00:32) | V7 incelemesi uygulandı: ön-yazı yok, cihazlarda gerçek reel, ≥400 px kahraman, yeni bbox kapıları | **ONAY**, kurucu: "tamamı böyle yap, sonra her şeyini kontrol et" |
| v8 tam (03:00) | Tam video | **REDDEDİLDİ** (ekip içi denetim): 2:00 sonrası e-bloklar = ham kayıt + alt kart. Kapılar yakalamadı → `ham_ui.py` eklendi |
| v8-e örneği x2 (03:22) | 2:00–2:45 A/B kuralıyla | Onay + 2 düzeltme (gri ön-yazı, çizgi ikon → gerçek reel) |
| v8b / v8c (05:13 / 05:47) | y1–y14 üreteci (`ygen.py`), tekil düzeltmeler | Kurucuya gösterildi |
| kurucu v8 geri bildirimi (~06:00) | — | Kurucu: **"çok güzel. Tek sorun şu: hiç es vermiyorsun, yani programın arayüzü hiç gözükmüyor. Bir de animasyonlarda bozukluklar var. Bir de animasyonlar sadece yazı gibi olmuş, 2-3 tık daha gelişebilir. Daha yaratıcı ve daha verimli olalım, aksın gitsin video."** → V9-YON.md |
| v9 örnek 2:00–3:30 (06:15) | `vgen.py`: program anı (P) + 7 grafik türü; `bozukluk.py`; ham_ui'nin v9 tanımı | **ONAY** (16:45) + ek şartlar (V9-YON §7) |
| bebek/çocuk şikâyeti | Sondaki teşekkür çemberinde bebek reeli | Kurucu: "çok yanlış anlaşılıyor". Kurucunun örnekleri: "Yapay zekâ" çemberinde çocuk, "E-ticaret" çemberinde köpek → `gorsel_uyum.py` kapısı, bebeksiz döngüler `hf/assets/v9/c_*.mp4` |
| v9 tam (18:01) | 19 yeni program bloğu p01–p19 (telefon + program geniş planı, Türkçe etiket), görsel uyum 0 bulgu | Bağımsız denetim: **27 bulgu** (V9-DENETIM.md) |
| v9b (19:15–20:00) | V9-DENETIM düzeltmeleri. Kök nedenler: birleştirme başlangıç karesine göre üst üste koyduğu için y2/b02/y3/b03/x2 y90'ın üstünde kalmıştı; y3 eski içerikle render edilmişti (ABD bayrağı, ağlayan bebek). Taban kurguda bazı anlarda eski kart vardı, `freezeplate.sh` ile plaka donduruldu. Yeni kapılar: gorsel_uyum R0/R4–R7, `soz_yazi.py`, `telefon_plan.py` | V9B-DENETIM: 27 bulgudan 16'sı kapandı, 5'i kısmen, 6'sı açık; 6 yeni bulgu |
| v9c (20:40–22:20) | V9B-DENETIM'in 11 açık bulgusu + kapsam dışı kalanlar. 10:30 köpek kartları → ürün reelleri `c_n1-6` (kaynak telefondan: bel korsesi, pembe kapüşon, buz kazıyıcı, su tabancası, pijama, yatak); kayıt saati maskesi tüm eski render'lara; kesik kenar (kamera kaynak yazı satırını ortadan kesiyordu); son 127 sn'ye 3 telefon planı p33–35; a1 0:01,5 ve 0:07,47; b13/k5 kapı "açmıyoruz"u örtmüyor; b05 hayalet kart. Yeni kapılar: `kesik_kenar.py`, `saat_kodu.py`, `program_pay.py`, gorsel_uyum R8/R9, `kapilar_v9c.sh`, kırma testi `kirma_v9c.sh` 13/13 | **Bugünkü teslim.** Sırada: denetim → Gemini ses → kurucu |

## 3. Neyin reddedildiği ve dersi
1. **Elle PIL/ffmpeg animasyonu** (4 deneme): amatör göründü. → HyperFrames registry + 3B kahraman grafik.
2. **Küçük süs, ince iyileştirme** (HF v2): "gözle görülür fark yok". Fark ölçek (400–680 px), derinlik (perspektif, gölge, paralaks) ve hareketten geliyor.
3. **Yalnız girişte animasyon, sonrası ham kayıt** (v6): "ilk 30 sn hariç animasyon yok". Kahraman dili videonun sonuna kadar sürer.
4. **Tel çerçeve / boş cihaz / gri kart taslağı / çizgi ikon kahraman** (v6, v7): "çok kötü tasarım". Cihaz ya da kart çizilirse içi gerçek içerikle (kayıttaki reel, gerçek panel) dolu olur.
5. **Soluk ön-yazı, bulanıktan netleşme, metin crossfade'i** (v7): çamur ve spoiler gibi görünüyor. Kelime söylenince bir sonraki karede tam görünür.
6. **v8 aşırı düzeltme**: "ham kayıt çok" denince program tamamen kapatıldı. Kurucu: "hiç es vermiyorsun, programın arayüzü hiç gözükmüyor". Satılan şey program. Sürenin %25–35'i program anı olur.
7. **Sadece yazı animasyonu** (v8): "animasyonlar sadece yazı gibi olmuş". Her grafik sahnede bir nesne bir şey yapar: UI-lift, gerçek sayaç, reel→puan, tarama çizgisi, paralaks reel yığını, bölünmüş ekran.
8. **Es yok, tekdüze ritim** (v8): her sahne aynı kalıpta sert kesimle geliyordu. Konu değişince sert kesim, aynı konuda motive geçiş. Aynı yerleşim en çok 2 kez üst üste.
9. **Bebek/çocuk/hayvan karesi yanlış anlamda** (v8c, v9): bebek fotoğrafı teşekkür çemberinde, nişangâh köpeğin yüzünde, "Yapay zekâ" çemberinde çocuk. Reel karesi yalnız söz o videoyu ya da ürünü anlatırken kullanılır. Reeller zamanla değişir, her karesine bakılır.
10. **Tam video kurucuya örneksiz gitmez**: her yön değişikliğinde önce 10–90 sn örnek, onay, sonra tam render.

## 4. Onaylı stil (kısa; tam hali README §5 ve V9-YON.md)
- Zemin #09090A, yazı #F5F5F4, tek vurgu Radar turuncusu #F4845D. Başlık SF Pro 800, etiket SF Mono büyük harf.
- Program anı her 15–25 sn'de 3–6 sn: karartma ≤%15, kamera 1.3–2.0x, tek vurgu, en fazla 1 küçük etiket. Telefon yansıması + program geniş planı 30–45 sn'de bir, ≥3 sn, "telefon: …" / "yazılım: …" etiketli.
- Grafik sahne: 400–680 px 3B nesne + en fazla 1 anahtar kelime + 1 alt satır. Sahne 2–5 sn.
- Alper'in yuvarlak kamera balonu ve alt altyazı bandı hiç kapanmaz. Uydurma sayı yok; sayılar kayıttaki gerçek değerler.
- Ses: konuşma örnek-tam korunur; SFX −22…−33 dB; toplam −14 LUFS. Konuşmasız aralıklar 1.1x hızlanır.

## 5. Kapılar: neyi yakalıyor, neyi kaçırdı

| Kapı | Yakalıyor | Kaçırdı / sınır |
|---|---|---|
| `bbox.mjs` (snap.sh içinde) | Hayalet/soluk yazı, yazı×yazı ve yazı×UI çakışması, kesik kenar, boş cihaz, küçük kahraman, gri ön-yazı, kaynak UI sızması | Tam videoda ham kayıt oranını görmez (v8 tam 2:00 sonrası ham kayıttı, geçti). Blok bazlıdır, birleşik videoya bakmaz |
| `ham_ui.py` | Kamera kıpırdamadan ve vurgu olmadan >4 sn ham kayıt (v8-1x'te 9 bulgu, kırma testi geçti) | Kısa (≤2 sn) ham parçalar ve köşede sızan kayıt saati (V9-DENETIM #19) |
| `bozukluk.py` (her kare) | 1–3 kare titreme, boş geçiş karesi, kısa kararma (v8c'de 70 olay; kök neden: sahne ilk karesi boş açılıyordu) | Anlam hatalarını görmez |
| `gorsel_uyum.py` | Kural tabanlı: reel karesi + söz video/ürün anlatmıyor, bebek karesi + vurgu, bebek + soyut etiket | Anlamsal uyumsuzlukları kaçırdı (V9-DENETIM): "çalışan" derken köpek, "Türkiye" derken ABD bayrağı, ciddi uyarıda sevimli köpek, "YouTube" derken alakasız reel |
| `kapilar.py` | blackdetect, balon bozuk kare, blok başına konuşma korelasyonu, LUFS | Görsel kaliteyi ölçmez |
| `hiz_dogrula.py` | 1.1x sonrası konuşmanın 1x ile birebir olması, A/V süre eşitliği | — |
| Gemini (ses) | Hece yutma (K06), kesinti, ses dengesi | "nde/ille/da" artıklarını 3 turda tam çözdürmedi; bulguyu ölçümle doğrula |
| `soz_yazi.py` (v9b) | Ekran yazısı ↔ insan düzeltmeli altyazı çelişkisi ("az yol" / "hızlı yol" yakalandı, 23 → 0) | — |
| `telefon_plan.py` (v9b, v9c'de kuyruk + örtülme) | Telefon + program geniş planları arası boşluk ≤45 sn | — |
| `kesik_kenar.py`, `saat_kodu.py`, `program_pay.py` (v9c) | Kaynak yazı satırını ortadan kesen kamera, sızan kayıt saati, program anı payı | Birleşik videoda değil, kaynak OCR ve teslim OCR ile; yeni kusur türüne yeni kapı gerekir |
| `gorsel_uyum.py` R0–R9 (v9b/v9c) | Eski render, nişangâh, kaynak telefonda çocuk, Türkiye+ABD bayrağı, karamsar söz+sevimli reel, köpek kaynakları | Hâlâ kural tabanlı; yeni anlam hatası türü insan gözüyle bulunur |
| **Hâlâ kapısı olmayanlar** | — | Panel yazılarının okunamayacak kadar küçük olması, ritim/tutma, "kazanan ürün" pelüşün görsel karşılığı (kaynakta reel/kart yok; sesli asistan ekranı + büyük cümleyle çözüldü) |

Ders: kapılar kusuru ölçer, beğeniyi ölçmez. v6 tüm kapılardan geçti ve reddedildi. Her teslimden önce 1 fps kontak sayfasına gözle bak ve bağımsız bir denetçiye (soğuk izleyici) izlet.

## 6. Açık işler (v9c sonrası)
1. v9c için bağımsız denetim (V9B-DENETIM.md gibi: 1 fps kontak + şüpheli anlarda 4 fps) ve `kapilar_v9c.sh`.
2. Gemini ses kontrolü (konuşma örnek-tam korunuyor ama SFX dengesi dinlenmeli).
3. Kurucu onayı.
4. Bilinen sınırlar: pelüş stres rahatlatıcının gerçek reeli ya da kartı kaynakta yok; aday/PDF panellerinde küçük yazı (V9B-DENETIM #21); köpek reelleri "örnek reel" bağlamında hâlâ sık (#14).
5. Kullanıcı yeni bir değişiklik isterse: README §1 yama yolu (yalnız o blok), kapılar, Gemini, teslim adı `AlperBoraCom3-v9d-hf.mp4` gibi yeni bir sürüm; eskiye yazma.

## 7. Çalışma kuralları (bu projede öğrenilen)
- Önce örnek, sonra tam video. Yön değişince eski tam render'ı yedekle (`v8a`, `v8c` gibi), üzerine yazma.
- Değişikliği yalnız ilgili blokta yap. Tek blok için tam yeniden birleştirme gerekmez: `blok_yama.py` (README §1).
- Zaman her zaman `zaman.py` ile çevrilir. Elle hesaplanan saniye 7–15 sn kayar.
- Bir kapıyı değiştirirsen kırma testi yap: bilinen bir kusuru yakaladığını göster. Eşik gevşetilmez.
- Kaynak kayıttaki sansür aralığı (taban 467,85–488,75 sn) ham kayıttan yeniden kullanılmaz.
- Disk dolu olabilir: ara kare ve örnek dosyalarını geçici klasörde tut, iş bitince temizle.
