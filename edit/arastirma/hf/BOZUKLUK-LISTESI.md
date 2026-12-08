# BOZUKLUK LİSTESİ — v8c tam tarama (2026-12-08)

Kaynak: `edit/AlperBoraCom3-v8c-hf.mp4` (05:47 teslimi). Tarayıcı: `arastirma/hf/v6/bozukluk.py` — her kare (30 fps, 10 fps şartının üstü), sahne bandı y250-930.
Kırma testi: yapay 1 kare titreme, 1 siyah kare, 2 kare titreme koyuldu → üçü de yakalandı (`flicker 5.00`, `empty/dip 6.67`, `flicker 8.00`).

## Özet

- Toplam **70 olay**: 62 boş geçiş karesi (sahne bandında yalnız karanlık zemin, öncesi ve sonrası dolu), 8 kısa kararma (parlaklık %35+ düşüp 1-3 karede dönüyor).
- 1-3 kare titreme/sıçrama: **0** (kırma testinde yakalanıyor, v8c'de yok).
- Kök neden (tek): sahne geçişinde yeni sahne ilk karesinde boş açılıyor — yazı kelime zamanında, grafik `showAt` ile geliyor; eski sahne aynı karede kapanıyor. Sonuç: her konu geçişinde 1 kare (bazılarında 2-4 kare) boş/karanlık ekran. Örnek 2:43.60: 'Neyle eğitirsen' → [boş] → '02' halkası.
- Uzun boş bekleme (sahnede yalnız ışık lekesi, bir sonraki kelimeye kadar): 5:44.47 gibi; listede `empty` ve süre > 0.05 olanlar.
- v9'da çözüm: her sahne ilk karesinde ana grafiği dolu açılır (grafik sahne açılışında görünür, yalnız yazı kelimeyle gelir); kapı = bu tarayıcı 0 `empty` vermeli.

## DOM kapısı (blok bazında, snap.sh bbox 10 fps) — kalan bulgular

- a1 (açılış): '4' kesik kenar; 57/47 sayaçları 0.1 sn soluk giriş; TOPLAM 4.9 sn soluk; '+1 sipariş' 5.5-6.4 sn çakışma/soluk → v9'da düzeltilecek (team-lead şartı).
- b10: 1 örnekte ham arayüz (1.6 sn yerel) — kısa, sınırda.
- Diğer tüm bloklar: hayalet yazı / yazı×yazı / yazı×UI çakışma / kesik kenar = 0.

## Olaylar (teslim zamanı, küçük resim olay karesi)

| # | zaman | tür | süre | küçük resim |
|---|---|---|---|---|
| 1 | 0:01.57 | boş kare | 1 kare | ![](bozukluk/000_empty_1.57.jpg) |
| 2 | 0:07.47 | boş kare | 1 kare | ![](bozukluk/001_empty_7.47.jpg) |
| 3 | 0:13.70 | boş kare | 1 kare | ![](bozukluk/002_empty_13.70.jpg) |
| 4 | 0:18.40 | kararma | 1 kare | ![](bozukluk/003_dip_18.40.jpg) |
| 5 | 0:31.87 | boş kare | 1 kare | ![](bozukluk/004_empty_31.87.jpg) |
| 6 | 0:37.63 | boş kare | 1 kare | ![](bozukluk/005_empty_37.63.jpg) |
| 7 | 0:41.40 | boş kare | 1 kare | ![](bozukluk/007_empty_41.40.jpg) |
| 8 | 0:43.30 | boş kare | 3 kare | ![](bozukluk/009_empty_43.30.jpg) |
| 9 | 0:50.60 | kararma | 1 kare | ![](bozukluk/010_dip_50.60.jpg) |
| 10 | 0:54.17 | boş kare | 3 kare | ![](bozukluk/012_empty_54.17.jpg) |
| 11 | 0:57.10 | boş kare | 1 kare | ![](bozukluk/014_empty_57.10.jpg) |
| 12 | 1:00.07 | boş kare | 1 kare | ![](bozukluk/016_empty_60.07.jpg) |
| 13 | 1:05.80 | kararma | 1 kare | ![](bozukluk/017_dip_65.80.jpg) |
| 14 | 2:00.00 | boş kare | 1 kare | ![](bozukluk/019_empty_120.00.jpg) |
| 15 | 2:43.60 | boş kare | 1 kare | ![](bozukluk/021_empty_163.60.jpg) |
| 16 | 2:59.00 | boş kare | 1 kare | ![](bozukluk/022_empty_179.00.jpg) |
| 17 | 3:06.90 | boş kare | 2 kare | ![](bozukluk/024_empty_186.90.jpg) |
| 18 | 3:13.50 | boş kare | 1 kare | ![](bozukluk/026_empty_193.50.jpg) |
| 19 | 3:30.40 | boş kare | 1 kare | ![](bozukluk/028_empty_210.40.jpg) |
| 20 | 4:03.70 | boş kare | 2 kare | ![](bozukluk/030_empty_243.70.jpg) |
| 21 | 4:07.60 | boş kare | 2 kare | ![](bozukluk/031_empty_247.60.jpg) |
| 22 | 4:10.10 | boş kare | 2 kare | ![](bozukluk/032_empty_250.10.jpg) |
| 23 | 4:19.20 | boş kare | 1 kare | ![](bozukluk/033_empty_259.20.jpg) |
| 24 | 4:30.40 | boş kare | 1 kare | ![](bozukluk/035_empty_270.40.jpg) |
| 25 | 4:37.73 | boş kare | 1 kare | ![](bozukluk/036_empty_277.73.jpg) |
| 26 | 4:51.10 | kararma | 1 kare | ![](bozukluk/037_dip_291.10.jpg) |
| 27 | 4:55.80 | boş kare | 1 kare | ![](bozukluk/039_empty_295.80.jpg) |
| 28 | 5:08.03 | boş kare | 3 kare | ![](bozukluk/041_empty_308.03.jpg) |
| 29 | 5:11.30 | boş kare | 1 kare | ![](bozukluk/043_empty_311.30.jpg) |
| 30 | 5:16.67 | boş kare | 1 kare | ![](bozukluk/044_empty_316.67.jpg) |
| 31 | 5:26.60 | boş kare | 1 kare | ![](bozukluk/046_empty_326.60.jpg) |
| 32 | 5:34.00 | boş kare | 1 kare | ![](bozukluk/047_empty_334.00.jpg) |
| 33 | 5:44.47 | boş kare | 2 kare | ![](bozukluk/048_empty_344.47.jpg) |
| 34 | 5:47.30 | boş kare | 1 kare | ![](bozukluk/049_empty_347.30.jpg) |
| 35 | 5:53.30 | boş kare | 1 kare | ![](bozukluk/051_empty_353.30.jpg) |
| 36 | 6:20.53 | boş kare | 3 kare | ![](bozukluk/052_empty_380.53.jpg) |
| 37 | 6:27.30 | boş kare | 1 kare | ![](bozukluk/054_empty_387.30.jpg) |
| 38 | 6:33.00 | boş kare | 1 kare | ![](bozukluk/056_empty_393.00.jpg) |
| 39 | 6:43.00 | boş kare | 1 kare | ![](bozukluk/057_empty_403.00.jpg) |
| 40 | 6:51.30 | boş kare | 1 kare | ![](bozukluk/058_empty_411.30.jpg) |
| 41 | 7:04.90 | kararma | 1 kare | ![](bozukluk/059_dip_424.90.jpg) |
| 42 | 7:24.30 | boş kare | 1 kare | ![](bozukluk/061_empty_444.30.jpg) |
| 43 | 7:28.70 | boş kare | 1 kare | ![](bozukluk/062_empty_448.70.jpg) |
| 44 | 7:51.20 | boş kare | 1 kare | ![](bozukluk/064_empty_471.20.jpg) |
| 45 | 8:02.50 | boş kare | 1 kare | ![](bozukluk/066_empty_482.50.jpg) |
| 46 | 8:08.30 | boş kare | 1 kare | ![](bozukluk/068_empty_488.30.jpg) |
| 47 | 8:15.60 | boş kare | 1 kare | ![](bozukluk/070_empty_495.60.jpg) |
| 48 | 8:20.80 | kararma | 1 kare | ![](bozukluk/071_dip_500.80.jpg) |
| 49 | 8:24.10 | boş kare | 1 kare | ![](bozukluk/073_empty_504.10.jpg) |
| 50 | 8:34.40 | boş kare | 1 kare | ![](bozukluk/075_empty_514.40.jpg) |
| 51 | 8:42.90 | boş kare | 1 kare | ![](bozukluk/077_empty_522.90.jpg) |
| 52 | 8:45.50 | boş kare | 1 kare | ![](bozukluk/078_empty_525.50.jpg) |
| 53 | 8:50.50 | boş kare | 1 kare | ![](bozukluk/080_empty_530.50.jpg) |
| 54 | 9:00.80 | boş kare | 1 kare | ![](bozukluk/082_empty_540.80.jpg) |
| 55 | 9:04.00 | boş kare | 1 kare | ![](bozukluk/083_empty_544.00.jpg) |
| 56 | 9:10.10 | boş kare | 1 kare | ![](bozukluk/084_empty_550.10.jpg) |
| 57 | 9:12.40 | boş kare | 1 kare | ![](bozukluk/085_empty_552.40.jpg) |
| 58 | 9:17.50 | kararma | 1 kare | ![](bozukluk/086_dip_557.50.jpg) |
| 59 | 9:26.70 | boş kare | 1 kare | ![](bozukluk/087_empty_566.70.jpg) |
| 60 | 9:30.60 | boş kare | 1 kare | ![](bozukluk/089_empty_570.60.jpg) |
| 61 | 9:43.80 | boş kare | 1 kare | ![](bozukluk/091_empty_583.80.jpg) |
| 62 | 9:45.53 | boş kare | 1 kare | ![](bozukluk/093_empty_585.53.jpg) |
| 63 | 10:00.80 | boş kare | 1 kare | ![](bozukluk/094_empty_600.80.jpg) |
| 64 | 10:06.40 | kararma | 1 kare | ![](bozukluk/095_dip_606.40.jpg) |
| 65 | 10:15.83 | boş kare | 1 kare | ![](bozukluk/097_empty_615.83.jpg) |
| 66 | 10:26.73 | boş kare | 1 kare | ![](bozukluk/099_empty_626.73.jpg) |
| 67 | 10:29.83 | boş kare | 1 kare | ![](bozukluk/101_empty_629.83.jpg) |
| 68 | 10:31.50 | boş kare | 3 kare | ![](bozukluk/103_empty_631.50.jpg) |
| 69 | 10:40.37 | boş kare | 1 kare | ![](bozukluk/105_empty_640.37.jpg) |
| 70 | 11:33.27 | boş kare | 1 kare | ![](bozukluk/107_empty_693.27.jpg) |
