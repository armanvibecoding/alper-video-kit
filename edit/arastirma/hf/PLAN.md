# HyperFrames kurgu planı — AlperBoraCom3 (tam video)

Tarih: 2026-12-07 · Örnek: `edit/ornek-hf-10sn.mp4` (10,7 sn = teaser 4,48 + F 0–6,2) · Proje: `edit/hf/`
Taban: `AlperBoraCom3-final-sansurlu.mp4` (ses her yerde bu dosyadan, dokunulmaz). Büyük yazılı bloklarda görüntü altyazısız `AlperBoraCom3.mov`'dan (outseg ile K→F), çünkü büyük yazı altyazının yerini alır (tek yazı katmanı). Küçük bindirmeli bloklarda görüntü = sansürlü final (altyazı kalır).

## 1. Boş anlar (ölçüm: `bos-anlar.json`, betik `bos_anlar.py`)
Yöntem: 5 fps gri kare farkı. Balon, altyazı bandı, sayaç maskeli; pano değişen piksel <%0,2 VE telefon sütunu <%3 (Reels akmıyor), 1,4 sn medyan, ≥2,5 sn.
**13 aralık, toplam 137 sn.** Program aktifken (Reels akışı, kart sayımı, panel dolması) hiçbir şey bindirilmez.

| # | F (sn) | Süre | Ekranda | O an söylenen |
|---|---|---|---|---|
| 1 | 0,2–32,4 | 32,2 | kilit ekranı + "Radar hazır." (boş pano) | giriş monoloğu (13 cümle) |
| 2 | 184,2–187,2 | 3,0 | Bel Fıtığı Germe Aleti 79 kartı (dolmuş) | "Türkiye pazarında nasıl satarsın? … Bel fıtığı germe aleti, yine puanlamasını yaptı." |
| 3 | 200,8–204,0 | 3,2 | Pembe kapüşonlu 75 kartı | "Bu ürünü kime nasıl satarsın? Hangi pazarlama açılarıyla duyurursun?" |
| 4 | 233,8–237,2 | 3,4 | Ortopedik köpek yatağı 81 kartı | "hem Türkiye'de hem globalde, İspanya'da, Almanya'da, Amerika pazarında, Avustralya'da…" |
| 5 | 434,0–437,8 | 3,8 | Çocuk Böcek Ezme Oyun Matı 81 kartı | "Ekranda da göründüğü gibi şu anda yeni bir ürün bulundu" |
| 6 | 471,2–474,8 | 3,6 | sansür aralığı (467,85–488,75) | "kurguyu, akışı alıp reklam videolarına uyarladığımda" |
| 7 | 479,4–485,0 | 5,6 | Köpek Koklama 75 kartı, sansür aralığı | "Ama adamın kancası çok iyi. Onu alabiliriz." |
| 8 | 486,0–489,2 | 3,2 | sansür aralığı | "Web sitesini çok güzel bir teklif yapmış. Onu alabiliriz." |
| 9 | 514,0–516,6 | 2,6 | kart | "bu çöp demektense neyi alabiliriz, neleri doğru yapmış" |
| 10 | 531,6–534,4 | 2,8 | Su Püskürten Alarm Saati 77 | "Puanlamaları neden aldığı, neden o puanın verildiği" |
| 11 | 553,6–556,6 | 3,0 | kart | "yeni ürünler de bulunmaya devam ediyor" |
| 12 | 571,2–573,8 | 2,6 | Hello Kitty 79 | "nasıl bir video çekilmeli … detaylıca ele alınmış" |
| 13 | 630,2–698,2 | 68,0 | asistan ekranı (orb + rapor dökümü) | kapanış: "Bize sadece ürünü vermedi…" → CTA → "Allah'a emanet olun." |

## 2. Görsel dil (örnekte uygulandı)
- Zemin `#09090A` (kayıtla birebir) · yazı `#F5F5F4` · sessiz `#8A8A8E` · tek vurgu Radar turuncusu `#F4845D` (yalnız nokta, alt çizgi, üstü çizili çizgi, sayaç çubuğu).
- **1 başlık fontu:** SF Pro (SFNS, değişken) 800, izleme −0,045em, satır 0,9; hero 150–250 px, sessiz satır 64–76 px 500.
- **1 metin/etiket fontu:** SF Mono 500, 28 px, BÜYÜK HARF, izleme 0,2em, önünde turuncu nokta.
- Zoom/punch-in yok, balon hiç taşınmaz (karartma olan her sahnede balon dairesi `clip-path` ile karartmanın üstüne aynı yerde yeniden çizilir).

## 3. Seçilen registry bileşenleri (hepsi `hf/compositions/components/` altında kurulu)
| Bileşen | Nerede | Neden |
|---|---|---|
| `focus-blur-resolve` | her başlık kelimesi, konuşulan kelime anında | kelime başına 16px bulanıklıktan net + 1,08→1 ölçek: kinetik ama "kayıp-gelen PowerPoint" değil |
| `number-pop-in` | "4" aday, puan sayıları | rakam bulanık + 40px kalkışla oturur, tek kare vurgu |
| `text-state-swap` | soru → cevap ("Hangi ürünü satalım?" → "Alper,") | aynı sahnede durum değişimi, siyah ara yok |
| `scramble-reveal` (LCG tablosu) | mono etiketler (VİDEONUN SONUNDA, PANODA) | Radar = yazılım hissi; deterministik |
| `yt-feather-highlight` | gerçek UI'de söylenen öğeye spot ("Radar hazır.", puan kartı) | dikkat gerçek ekrana çekilir, yeni çizim yok |
| `transitions-blur` → "Blur Through" (ölçeksiz) | teaser → video, beat geçişleri | siyah ara olmadan dünya değişimi; ölçek kaldırıldı (zoom yasağı) |
| (motion.md) gri→mürekkep kelime, harf harf isim | "Instagram'da ürün aramıyorum.", "Radar" | aynı girişin tekrarını kırmak için |
Elle yazılan tek şey düzen/konumlar; animasyon tarifleri registry'nin kendi tarifleri.

## 4. Teaser (4,48 sn, video başına eklenir; kazanan ürün adı YOK)
| T | Süre | Görüntü | Bindirme | Ses |
|---|---|---|---|---|
| A | 0–1,60 | K 685,50 canlı asistan ekranı, %86 karartma (orb deliği açık) + K 676,2 "Adaylar 4" kartı kendi pikselinde/yerinde (x1190,y455) alttan `clip-path` ile açılır | "● PANODA" (scramble) · **4** (number-pop-in, 230 px) **aday** / **kaldı.** (gri) kelime anlarında | final F 579,6–581,2 |
| B | 1,60–4,48 | K 707,10 orb ekranı; transkript bandı %98,5 ile tamamen kapalı (K 708,4'ten sonra "pelüş stres rahatlatıcı" yazıyor) — bant, ekranın değiştiği ölçülen 1,20. sn'de yukarı atlar (orb yarım kalmasın) | **Hangi ürünü satalım?** 150 px kelime kelime → text-state-swap → "Alper," + **kazanan ürün belli.** | final F 601,2–604,08 |
| — | 0–4,48 | sol üst "● VİDEONUN SONUNDA" + 4,3 sn'de dolan turuncu çizgi (teaser olduğu belli) | | |
| geçiş | 4,18–4,88 | B bulanıklaşır (0→16px), video bulanıktan netleşir; **siyah kare yok** | | dikiş 15 ms fade |
SFX: yerel/ücretsiz kaynak bulunamadı, örnekte yok. Öneri: geçişte −22 dB whoosh, "4"te −26 dB tık (kurucu SFX dosyası verirse).

## 5. İlk 32,4 sn (blok 1) — 13 beat, ses birebir final
Beat düzeni her seferinde değişir (aynı kompozisyon tekrar etmez):
| # | F | Cümle | Düzen / bileşen |
|---|---|---|---|
| C1 ✔ | 0–2,34 | Ürün bulma derdini sonsuza kadar çözdüm. | sol yığın x600 + dikey ince çizgi; "çözdüm." altına turuncu çizgi |
| C2 ✔ | 2,38–4,8 | Artık saatlerce Instagram'da ürün aramıyorum. | dev "saatlerce" 230 px; alt satır gri→mürekkep; "aramıyorum"da turuncu üstü çizili + kelime söner |
| C3 ✔ | 4,88–6,2 | Bunu benim yerime Radar yapıyor. | ortalı; "Radar" harf harf + turuncu nokta; gerçek "Radar hazır." etiketine feather spot |
| C4 | 6,22–8,46 | Kanıtlamak için en zor yerden başlıyorum. | sağa yaslı büyük "en zor yerden"; mono etiket "KANIT" |
| C5 | 8,46–10,96 | Hiçbir geçmişi olmayan sıfır bir Instagram hesabıyla. | dev "sıfır" (300 px) + altında "bir Instagram hesabıyla." gri; "Hiçbir geçmişi olmayan" mono etiket |
| C6 | 10,96–13,54 | Ellerim masada, telefona bir kez bile dokunmayacağım. | feather spot telefona (kilit ekranı), sağda "dokunmayacağım." |
| C7 | 13,54–18,42 | Videonun sonunda Radar… nedenleriyle bize söyleyecek. | teaser'ın "VİDEONUN SONUNDA" etiketi geri gelir (geri çağırma), "nedenleriyle" vurgulu |
| C8 | 18,42–21,08 | Ama asıl ilginç olan şu, videoları neden attığı. | soru tipografisi ortada, "neden" turuncu nokta |
| C9 | 21,08–24,42 | Ürün diye kaydettiğiniz videoların çoğu Amazon komisyoncuları. | "çoğu" + "Amazon komisyoncuları." iki satır, kicker "KAYDETTİKLERİN" |
| C10 | 24,42–27,75 | Bu sisteme şu an sadece birebir danışmanlık öğrencilerim erişiyor. | cam (koyu glass) kart: "BİREBİR DANIŞMANLIK" mono + "öğrencilerim" |
| C11 | 27,75–30,21 | Gerçekten herkes kafayı yedi ve inanılmaz beğendi. | kinetic-type-swap tarzı tek kelime vurgu |
| C12 | 30,21–32,35 | Bugün ilk kez bu sistemi dışarıya gösteriyorum. | "ilk kez" dev; sonunda blur-through ile gerçek panele açılış |
| — | 32,35 | "Radar, ürün bulmaya başla." | program başlıyor → bindirme biter, altyazı geri gelir |

## 6. Orta bloklar (2–12): küçük bindirme, altyazı kalır, program anı boş
Kural: puan kartı sayarken bindirme yok; kart durunca (ölçülen aralık) gelir, aralık bitmeden 0,2 sn önce çıkar. Bindirme yalnız kartın sağındaki boş koyu alanda (x1250–1850, y380–820), balon ve altyazı bandına girmez.
| # | Bindirme (söylenen metinden) | Bileşen |
|---|---|---|
| 2 | soru kartı "Türkiye pazarında nasıl satarsın?" + puana spot | glass kart + feather spot |
| 3 | "Kime nasıl satarsın?" → "Hangi açılarla?" | text-state-swap |
| 4 | ülke listesi TÜRKİYE · İSPANYA · ALMANYA · AMERİKA · AVUSTRALYA kelime anında | mono liste, scramble |
| 5 | "YENİ ÜRÜN BULUNDU" etiketi + karta spot | scramble + feather |
| 6–8 | sansür aralığı: yalnız sağ tarafta "KANCA → AL" mini etiket; bulanık bölgeye (x148–252,y678–728) dokunmaz | mono etiket |
| 9 | "neyi alabiliriz?" | focus-blur-resolve |
| 10 | puan satırlarına sırayla spot ("neden o puan") | feather spot kayması |
| 11 | "YENİ ÜRÜNLER BULUNMAYA DEVAM EDİYOR" | scramble |
| 12 | "nasıl bir video çekilmeli" | focus-blur-resolve |

## 7. Kapanış bloğu 13 (630,2–698,2, 68 sn)
Asistan ekranı 68 sn durgun → 6–8 sn'de bir sahne (overlays.md yoğunluğu): "Bize sadece ürünü vermedi." / "nasıl anlatacağımızı" (dökümdeki ilgili satıra spot) / "İşin özü bu." / "Ürünler benim ayağıma geliyor." / CTA: "AÇIKLAMA + SABİTLİ YORUM" mono kart (söylenen) / "500 beğeni" gelirse… (söylenen rakam) / kapanış 2 sn tutulur. Transkriptte kazanan adı burada artık serbest (video sonu).

## 8. Uygulama ve süre tahmini
- Her blok ayrı sub-composition (`compositions/b01.html` …), kök yalnız mount eder (check'in nested/dense uyarıları kalkar).
- Render: tam 11:40'ı değil yalnız 13 bloğu (toplam ~140 sn + teaser) HyperFrames ile, gerisi final'den `-c copy`; ffmpeg concat + ses = final + teaser. Örnek ölçümü 10,7 sn = 20 sn render → bloklar ~5 dk.
- İş: blok 1 kalan 9 beat ~1,5 sa · orta 11 blok ~1,5 sa · kapanış ~45 dk · QC (check, kontak, OCR sansür + kazanan adı, ses korelasyonu, Gemini ses) ~45 dk → **toplam ~4,5–5 sa**.
- QC kapıları: `check` 0 hata · blackdetect 0 · OCR "bulldozer"/"pelüş" 0 (kırma testi kaynakta 1 isabet) · ses korelasyonu ≥0,999 kayma 0 · kontakta yarım şekil yok.
