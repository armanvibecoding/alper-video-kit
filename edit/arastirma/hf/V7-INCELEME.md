# v7 / v7b kusur incelemesi — 2026-12-07 23:55 (team-lead, 3 fps tam kare + otomatik boş/bulanık ölçümü)

Zamanlar örnek dosya saniyesi: `ornek-hf-v7-sesli.mp4` (v7) ve `ornek-hf-v7b-sesli.mp4` (v7b).
Kurucu notları: "ellerim masada çok kötü", "0:18 IG/telefon/bar kötü", "ilk 30 sn hariç animasyon yok/az/manasız".

## SİSTEMİK (tüm videoya kural olarak uygulanmalı)

S1. **Soluk ön-yazı her yerde, çok uzun → çamur ve spoiler.** Bütün cümle saniyelerce gri bekliyor:
  v7 31.7–37.0 "satışı olan ürünleri nasıl bulabiliriz?" (~5 sn gri), 22–24 "yöntem", 25–27 "algoritmalar çok gelişti",
  39–42 "otomasyon tamamen taşıdık", 49.7–53.7 "nişi / video dili", 54–58 "Shopify" (koyu yeşil çamur), 72–75.7;
  v7b 2.3–3.7 "sıfır bir Instagram hesabı", 5.0–6.3 "dokunmayacağım", 7.3–10.7 "nedenleriyle söyleyecek".
  → KALDIR. Kelime söylenince sıfırdan belirsin (≤0,2 sn giriş). Ön-yazı yok.

S2. **Metin üst üste biniyor (geçişlerde ve sahne içinde).**
  v7 13.33 "Ama asıl ilginç" × "videoları"; 61.0 "izliyor" × "linki kopyalıyor"; 62.0 "linki kopyalıyor" × "beğeni bırakıyor";
  45.67 "uzaktan" × "kabloyla"; v7b 9.3–10.7 "hangi ürünü satmamız gerektiğini" × "nedenleriyle söyleyecek".
  → Çıkan metin tamamen gitmeden giren metin başlamaz (metin katmanları arasında crossfade yasak). bbox kapısına
  "aynı anda iki metin kutusu kesişiyor (opaklık >0,05)" kontrolü ekle; kırma testi: bu 5 zamanı yakalamalı.

S3. **Wireframe / boş kalıp (kurucunun "çok kötü tasarım" dediği tür) hâlâ var.**
  v7 12.0–13.3 boş telefon dış çizgisi; 15.0–16.3 gri boş kart ızgarası; 42.7–49.7 çizgi-ikon laptop;
  59.7–62.7 boş arama ekranlı soluk telefon; 63.0–66 boş kişi ikonu; 14.7–17.7 kontur yer imi;
  v7b 4.67 boş çip kutuları; 12.3–13.3 boş telefon.
  → Cihaz/kart çizilecekse İÇİ GERÇEK içerikle dolu olsun (ekran kaydındaki gerçek reel/ürün videoları,
  gerçek panel kırpımı). Çizgi-ikon (line icon) kahraman grafik olamaz; ikon yalnız yardımcı öğe.

S4. **Telefon/kart ekranlarında gerçek görüntü yerine renkli bulanık leke.**
  v7b 5.0–7.3 "0 dokunuş" telefonu (turuncu/mavi/mor/sarı gradyan); v7 30.7–31.3 "alakalı içerikler" kartları;
  32–37 üç mor gradyan kart; 38.7–42 telefonda mavi leke.
  → Kaynak kayıttaki gerçek reel'leri kullan (telefon ekranında gerçek kayan reel'ler, gerçek beğeni).

S5. **Boş / neredeyse boş kareler** (ölçüm: kenar içeriği <%0,15):
  v7 16.0–16.2, 38.7, 49.3, 59.3, 63.0, 66.3, 71.7; v7b 0.0, 4.67, 7.33.
  → Sahne geçişi en fazla 0,15 sn; yeni sahne ilk karesinde kurulu.

S6. **Ölçek kuralın altında.** izle/etkileşim ikonları ~90 px (v7 28–31), kaydet/takip/yorum X satırı ~80 px (66–71),
  radar ~260 px (v7b 7–12), IG profil telefonu ~250 px sağ kenarda (v7 19–21), laptop ~120 px.
  → Kahraman grafik 400–680 px, 3B derinlik (perspektif, gölge, parallax). Düz ikon dizisi yetmez.

S7. **Kaynak UI arkadan sızıyor.** "6:07" saat, "MONEYMAKER" listesi, "Radar hazır", "Algoritma eğitiliyor" başlığı
  ~%20–30 görünür; v7b 2.3–4.0'da "6:07" bizim "Hiçbir" yazımızın üstünde. → Metin/grafik bölgesinde kaynak ≤%8
  (ya da o bölgede yumuşak koyu vinyet); kaynak metin bizim metinle kesişmesin.

S8. **Bulanıktan netleşme çok uzun.** v7 14.0 "attığı." yarım sn bulanık; 61.0, 62.0. → ≤0,2 sn ya da bulanık giriş yok.

## TEKİL

T1. v7b 7.3–12 kilit kartında "KAZANAN ÜRÜN" ~12 px ve bulanık yer tutucu: kart büyüsün, yazı ≥48 px.
T2. v7 28.0 nöral ağ grafiği çıkarken sol kenardan taşıyor (x<0) — kadraj dışına kesik.
T3. v7 54–58 "Shopify" kelimesi koyu yeşil soluk → okunmuyor (S1 ile çözülür), son hali Shopify yeşili ✓.
T4. v7 37.3–38.3 "yazılım geliştirdik" paneli eğik ve küçük; gerçek panel kırpımı ≥900 px genişlik, okunur.
T5. v7 71.7–75.7 "algoritmayı eğitiyor": panel kırpımı küçük (~450 px), yazılar okunmuyor; B modu ise kamera ≥1,6x itsin.

## İYİ (koru)
- v7 16.3–18.7 "20 ürün videosu" gerçek reel kartı + dev 20 → doğru dil (gerçek içerik + büyük rakam).
- v7 39.7–42.3 nişangâh + "avcı metodu", 50–54 "niş" üstü çizili → "video dili", 54–59 gerçek reel + Shopify listesi.
- v7 66–71 X satırı fikri iyi (ölçek küçük).
- v7b 0–2 hız göstergesi "en zor yerden" iyi.
