# v9 yönü: kurucu geri bildirimi (2026-12-08 ~06:00)
Kurucunun sözü: "çok güzel. Tek sorun şu: hiç es vermiyorsun, yani programın arayüzü hiç gözükmüyor. Bir de animasyonlarda bozukluklar var. Bir de animasyonlar sadece yazı gibi olmuş, 2-3 tık daha gelişebilir. Daha yaratıcı ve daha verimli olalım, aksın gitsin video."
Teşhis: v8 aşırı düzeltti. Satılan şey program, ama program neredeyse hiç görünmüyor. Sahnelerin çoğu "büyük yazı + küçük süs". Ritim tekdüze, her sahne sert kesimle aynı kalıpta.

## 1. Nefes = programın kendisi (ES)
- Her 15–25 sn'de bir, 3–6 sn'lik "program anı" olacak: gerçek arayüz temiz ve okunur görünür. Karartma ≤%15 olur, yalnız kenarlar biraz kararır.
- Sanal kamera yavaşça konuşulan öğeye ilerler (1.3–2.0x, ease-in-out, 3–6 sn): reel sayacı, aday listesi, puan kartı, telefon ekranı. Program başlığı ve kayıt saati çerçevenin dışında kalır.
- Konuşulan öğenin üstünde tek bir vurgu olur: halka, altı çizgi ya da spot ışığı maskesi (öğe parlak, çevresi kararmış).
- Ekrandaki yazı en fazla 1 küçük etikettir. Büyük kahraman yazı YOK, burada program konuşur.
- Mutlaka program anı olacak yerler: Alper "ekranda / şu anda / gördüğünüz gibi / burada" dediğinde, sayaç değiştiğinde, aday bulunduğunda, puan çıktığında.
- Hedef oran: süre içinde %25–35 program anı, %65–75 grafik sahne.
- "Ham kayıt >4 sn" kapısı yalnız kameranın kıpırdamadığı ve vurgu olmayan ham kaydı yakalasın: hareketli kamera + vurgu = program anı, bulgu değil. Kapı bu tanımla yeniden yazılır, kırma testi iki türle yapılır.

## 2. Yazı değil nesne: her grafik sahnede bir şey OLUR
Her sahnede bir aksiyon olur ve yazı en fazla 1 anahtar kelime + 1 alt satırdır. Kullanılacak araçlar:
- **UI-lift:** gerçek arayüzden bir öğe (puan kartı, aday satırı, sayaç) kırpılır, 3B olarak ekrandan kalkar, gölgeyle öne gelir, döner, yerine geri oturur.
- **Gerçek değer sayacı:** UI'daki sayı (18 → 42 → 83 reel) büyük sayaç olarak tıklar; değer kayıttan alınır.
- **Reel → puan akışı:** reel küçük resmi sağa kayar, puan kartına dönüşür (eşleşen geçiş).
- **Tarama çizgisi:** aday listesinin üstünden ışık geçer, kazanan satır kalkar.
- **Paralaks reel yığını:** gerçek reeller derinlikte akar, kamera aralarından geçer.
- **Bölünmüş ekran:** solda reel, sağda o reelin program kaydındaki satırı; bir çizgi ikisini bağlar.
- **Grafik/çubuk:** yalnız gerçek veri ile (adaylar, puanlar).
- Yasak olmaya devam edenler: çizgi ikon, boş cihaz, gri kart taslakları, yalnız yazıdan oluşan sahne (iki sahneden fazla art arda).

## 3. Akış
- Konu değişince sert kesim yapılır. Aynı konu içinde motive geçiş yapılır: eşleşen kesim (bir sahnenin nesnesi sonrakinin nesnesi olur), itme/kaydırma ya da program anına "geri zoom".
- Sahne süresi 2–5 sn olur. Aynı yerleşim (sol grafik + sağ yazı) art arda en fazla 2 kez kullanılır; düzen değiştirilir (ortada, tam ekran, bölünmüş).

## 4. Bozukluk avı (kurucu "bozukluklar var" dedi)
Tam videoda 10 fps ile otomatik tarama yapılır:
- giriş/çıkışta soluk "hayalet" yazı;
- yazı × yazı ve yazı × UI çakışması;
- 1–3 karelik sıçrama ya da titreme;
- yarım görünen nesne veya kesik kenar;
- geçişte boş ya da siyah kare;
- sahne sonunda erken kaybolan ya da geç gelen öğe.

Satış sahnesindeki (a1) soluk girişler de düzelir: onay sahnenin dilineydi, kusura değil. Her bulgunun zamanı + küçük resmi BOZUKLUK-LISTESI.md'ye yazılır.

## Örnek önce
Önce 2:00–3:30 aralığı bu dille hazırlanır (program anları + yeni sahne araçları + akış). team-lead bakar, kurucu onaylar, sonra tam video.

## 6. Görsel uyum (team-lead 2026-12-08, kurucu şikâyeti: bebek fotoğrafı yanlış anlaşılıyor)
1. Reel ya da ürün karesi yalnız konuşma o videodan ya da üründen bahsederken kullanılır.
2. Soyut etiketli çember/kartlarda (Yapay zekâ, Öğrenciler, Doğum günü, Teşekkür, Açıklama…) rastgele reel kırpması yok; etikete uygun görsel ya da program arayüzü.
3. Bebek/çocuk karesinin üstüne nişangâh, kalp, tik, halka ya da "doğum" yazısı gelmez. Kapanış teşekkür çemberinde bebek olmaz.
Kapı: `v6/gorsel_uyum.py` — her sahnede görsel kaynağı ↔ o anki söz yan yana (`GORSEL-UYUM.md`); R1 söz video/ürün anlatmıyor, R2 bebek/çocuk karesi + vurgu/çember, R3 bebek karesi + soyut etiket. Kırma testi: v8c bloklarında (`--exclude y90`) 28 bulgu, 11:33 b13/k12 (st3 bebek, teşekkür çemberi) yakalanıyor. Bebek/çocuk envanteri: f3 f4 t2 t8 st2 st3 st11 st13 st14 st15 st20 st21 st22.

## 7. Tam v9 ek kuralları (kurucu onayı sonrası, 2026-12-08 16:4x)
1. **Görsel-söz uyumu, tüm video.** `gorsel_uyum.py` 0 bulgu vermeden render yok. Etiketli çember/kartta rastgele reel yok; etiketin anlamını gösteren görsel: program ekranı, ilgili ürün ya da gerçek ikon/logo. (Kurucu örneği: "Yapay zekâ" çemberinde çocuk, "E-ticaret" çemberinde köpek = yanlış.) Reel videolar zamanla değişir: reelin HER karesi taranır, bebek/çocuk görünen reel ürün sahnesinde kullanılmaz.
2. **Telefon yansıması + program geniş planı.** Kaynaktaki iPhone yansıması ile program ekranı birlikte, 30–45 sn'de bir en az 3 sn. Kısa Türkçe etiket ne olduğunu söyler ("telefon: algoritma eğitiliyor", "yazılım: reel puanlanıyor"). Program anı payı %25–35, geniş planlar bunun içinde.
3. **Anlaşılırlık ve akış.** Yeni konu (radar, puanlama, PDF rapor, sesli asistan, teklif) ilk geçtiğinde önce ne olduğunu gösteren kare, sonra detay. Aynı yerleşim en çok 2 kez üst üste. 4 sn'den uzun boş/karanlık ekran yok.
4. **Örnek kusurları:** 0:16 "yapay zeka" iki kez · 0:30 sol kenar kesik · 0:06 bebek reeli → ürün reeli · 0:26, 1:04, 1:24 boşlukları.
5. **Disk:** ara dosya biriktirilmez; blok render'ı birleştirmeden sonra gerekmezse silinmez ama örnek/kare dosyaları scratchpad'de tutulup temizlenir.
