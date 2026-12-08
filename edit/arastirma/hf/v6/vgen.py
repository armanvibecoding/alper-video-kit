"""v9 generator (V9-YON.md): program moments + graphic scenes that DO something.
Scene kinds
  P   program moment: the real recording fills the whole stage window (y 250-930), dim <= 15 % (edge vignette only),
      camera pushes a -> b (ease in-out) onto the spoken element, ONE highlight (ring / rect / spot) that moves with
      the plate, at most one small label. Burned balloon, clock, top bar and burned captions are masked on the plate.
  G   graphic scene: real material (reel video, cropped UI, real values) + one action; text = 1 keyword line + 1 subline.
Transitions: "cut" (topic change), "push" (same topic, scenes slide together, no empty frame), "zoom" (graphic -> program).
Every scene is whole on its first frame (bozukluk.py: 0 empty frames).
usage: python3 vgen.py y90"""
import math
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
FPS = 30
WIN = (0, 250, 1920, 680)  # program window in stage px
MASKS = [("c", 1302, 147, 150), ("r", 1630, 50, 290, 140), ("r", 0, 0, 1920, 64), ("r", 0, 928, 1920, 152)]


def W(spec):
    out = []
    for tok in spec.split():
        w, t = tok.rsplit("@", 1)
        out.append((w.lstrip("*"), float(t), w.startswith("*")))
    return out


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chk_cam(sid, cx, cy, z, t0, ph=True, wide=False):
    hw, hh = WIN[2] / 2 / z, WIN[3] / 2 / z
    x0, x1, y0, y1 = cx - hw, cx + hw, cy - hh, cy + hh
    bad = []
    if not wide and (x0 < -1 or x1 > 1921): bad.append(f"x {x0:.0f}..{x1:.0f} leaves plate")
    if y0 < 140: bad.append(f"top {y0:.0f} < 140 (program title bar)")
    if y1 > 930: bad.append(f"bottom {y1:.0f} > 930 (burned captions)")
    if ph and 160 < y0 < 225: bad.append(f"top {y0:.0f} cuts the counter row (y165-220): include it whole or skip it")  # V9-DENETIM #20
    if ph and 95 < x0 < 425: bad.append(f"left edge {x0:.0f} cuts the phone (x90-420): show it whole or not at all")
    if bad: print(f"  CAM {sid} @{t0}: " + "; ".join(bad))


# ---------------------------------------------------------------- spec: F113.70-204.10 (delivered 2:00-3:30)
R = "assets/v9/c_"  # clean reel loops (no baby/child frames, 4 fps scan)
S = [
 dict(k="G", t=(113.70, 117.60), tr="cut", lay="L", g=("stack", ["f1", "t1", "t7"], (1, 116.68)),
      sub="yapay@113.72 zekâyla@113.9 içerik@114.32 üretimine@114.68 uygun@115.08", hero="*problemini@116.68 çözen@117.18"),
 dict(k="G", t=(117.60, 120.20), tr="push", lay="C", g=("lift", "row_sincap.png", 1380, 200, 1.05, [(0, 0, 1380, 200, 119.06)]),
      sub="hayatını@117.64 kolaylaştıran@118.0", hero="*değer@119.06 katan@119.26 ürünler@119.62"),
 dict(k="P", t=(120.20, 123.90), tr="zoom", a=(1120, 385, 1.4), b=(1060, 362, 1.55), hl=("r", 460, 148, 700, 112, 121.96), lab=("yazılım: algoritma eğitiliyor", 120.5)),
 dict(k="G", t=(123.90, 127.70), tr="cut", lay="R", g=("split", "n1", "log_egitim.png", 960, 480, 0.62, 126.22, [(0, 0, 960, 70)]),
      sub="karşınıza@123.16 çıkan@123.64 videoları@123.92", hero="*kalıbın@126.22 içine@126.54 uyduğunu@126.74"),
 dict(k="G", t=(127.70, 131.40), tr="cut", lay="L", g=("count", [(0, 20, 127.8, 0.8)], "/20", "puan", ("row_sincap.png", 1380, 200, 870, 100, 250, 60)),
      sub="özellikle@127.74 de@128.28", hero="video@129.18 *yapımına@129.42 uygun@129.8"),
 dict(k="G", t=(131.40, 134.10), tr="push", lay="R", g=("stack", ["t7", "n2", "n3", "n4"], (2, 132.4)),
      sub="ürünü@132.1 test@132.4 edip@132.64", hero="*hızlı@131.48 bir@131.76 şekilde@131.84"),
 dict(k="G", t=(134.10, 137.70), tr="push", lay="R", g=("pair", [("st0", "influencer", 134.1), ("st12", "UGC video", 134.14)], 136.34),
      sub="markalaşırken@135.2 veya@135.98", hero="*sonraki@136.34 adımlarda@136.66"),
 dict(k="G", t=(137.70, 143.00), tr="push", lay="C", g=("scan", "aday2.png", 1380, 500, 0.88, (0, 30, 1380, 210), 141.28),
      sub="talep@138.70 olduğunu@139.02 bilmediğimiz@139.28", hero="*başarılı@141.28 olanları@141.74"),
 dict(k="P", t=(143.00, 146.40), tr="cut", a=(790, 560, 1.3), b=(700, 580, 1.5), hl=("r", 598, 522, 84, 300, 144.52), lab=("yazılım: her reel kaydediliyor", 143.4)),
 dict(k="G", t=(146.40, 151.10), tr="push", lay="R", g=("lift", "log_egitim.png", 960, 480, 0.98, [(0, 0, 960, 70, 147.0), (0, 405, 960, 70, 149.14)]),
      sub="sıfırdan@146.1 bir@146.62 hesap@146.76", hero="bir@147.46 *saatten@147.68 kısa@148.12"),
 dict(k="G", t=(151.10, 153.85), tr="push", lay="C", g=("stack", ["n6", "n1", "t7"], (1, 152.26)),
      sub="algoritmayı@151.3 eğittiğiniz@151.82", hero="*videolar@152.26 önemli@153.44"),
 dict(k="G", t=(153.85, 157.60), tr="push", lay="L", g=("match", "n2", ["st_n3", "st_n4", "st_n6"], 155.34),
      sub="neyle@154.12 eğitirseniz@154.5", hero="o@155.12 *tarz@155.34 videolar@155.52"),
 dict(k="P", t=(157.60, 160.20), tr="cut", a=(1200, 640, 1.35), b=(1260, 600, 1.7), hl=("r", 1240, 522, 645, 40, 157.64), lab=("yazılım: reel puanlanıyor", 157.7)),
 dict(k="G", t=(160.20, 163.20), tr="push", lay="C", g=("lift", "row_sincap.png", 1380, 200, 1.05, [(105, 100, 250, 60, 160.2), (360, 100, 250, 60, 161.8)]),
      sub="problem@160.98 çözüyor@161.32 mu@161.68", hero="dikkat@162.46 *çekici@162.76 mi@163.1"),
 dict(k="P", t=(163.20, 166.80), tr="zoom", a=(1300, 620, 1.6), b=(1440, 600, 2.0), hl=("r", 1496, 524, 136, 160, 163.94), lab=("yazılım: izlenme puanı", 163.5)),
 dict(k="P", t=(166.80, 169.50), tr="cut", a=(1230, 610, 1.4), b=(1320, 620, 1.6), hl=("r", 1624, 650, 134, 32, 167.86), lab=("yazılım: yapay zeka puanı", 167.0)),
 dict(k="G", t=(169.50, 172.70), tr="push", lay="L", g=("count", [(0, 10, 170.24, 0.6)], "/20", "Ödeme", ("row_sincap.png", 1380, 200, 1125, 100, 250, 60)),
      sub="bu@170.94 kitle@171.1", hero="*ödeme@169.98 yapmaya@170.24 razı@170.54 mı@170.88"),
 dict(k="P", t=(172.70, 176.20), tr="cut", a=(760, 560, 1.3), b=(640, 560, 1.6), hl=("r", 75, 250, 355, 580, 173.32), lab=("telefon: keşfet akışı taranıyor", 173.0)),
 dict(k="G", t=(176.20, 180.60), tr="cut", lay="R", g=("count", [(11, 11, 176.2, 0), (12, 12, 177.64, 0), (13, 13, 179.04, 0)], "reel", "incelendi", ("log_egitim.png", 960, 480, 0, 70, 960, 150)),
      sub="bu@177.16 yazılım@177.32", hero="çok@178.02 *büyük@178.3 işler@178.5"),
 dict(k="G", t=(180.60, 183.30), tr="cut", lay="L", g=("lift", "pdf.png", 1080, 640, 0.85, [(40, 90, 500, 180, 181.62)]),
      sub="şu@180.66 anda@180.92 bile@181.14", hero="ilk@181.32 *PDF@181.62 gelmiş@181.96"),
 dict(k="P", t=(183.30, 187.25), tr="cut", a=(820, 600, 1.25), b=(720, 590, 1.45), hl=("c", 628, 590, 118, 185.6), lab=None),
 dict(k="P", t=(187.25, 190.30), tr="cut", a=(1280, 580, 1.5), b=(1410, 570, 1.9), hl=("r", 1272, 568, 515, 46, 189.28), lab=("yazılım: PDF rapor", 187.6)),
 dict(k="G", t=(190.30, 192.90), tr="cut", lay="L", g=("lift", "uzman.png", 1060, 580, 0.9, [(30, 285, 1000, 80, 191.08)]),
      sub="uzmanlar@190.62", hero="*neden@191.08 bu@191.26 puanları@191.46"),
 dict(k="G", t=(192.90, 197.00), tr="push", lay="R", g=("count", [(0, 563, 194.04, 0.8)], "K", "beğeni", ("stats.png", 1060, 152, 0, 0, 1060, 152)),
      sub="Türkiye'ye@192.78 hangi@193.28", hero="*pazarlama@193.56 açıları@194.04"),
 dict(k="G", t=(197.00, 200.00), tr="cut", lay="C", g=("scan", "aday2.png", 1380, 500, 0.88, (0, 270, 1380, 230), 199.52),
      sub="yazılımın@197.12 en@197.66 güzel@197.9 yanı@198.16", hero="bulup@199.52 *bırakmıyor@199.78"),
 dict(k="P", t=(200.00, 204.10), tr="push", a=(820, 600, 1.25), b=(720, 590, 1.45), hl=("c", 628, 590, 118, 201.3), lab=None),
]

# ---------------------------------------------------------------- v9 tam: program/telefon geniş planları (V9-YON §7.2), blok pNN = tek P sahne
PBLK = {}
WIDE_A, WIDE_B = (960, 539, 0.87), (944, 541, 0.88)  # v9c: source y148-930 = phone (y160-910) + title (y184-272) whole
PLATE_SRC = {"p33": 556.70, "p34": 170.00, "p35": 188.40, "p04": 223.60, "p24": 499.50, "p13": 377.60}  # p04/p24/p13: source phone showed dogs (DOG_SRC)  # v9c: no phone in source after F576.5 -> phone b-roll from these source times (no dog/child/old card)
FREEZE = {"p15": 531.30, "y10": 531.30, "p05": 214.95, "p29": 552.95}
WIDE_MASK = (440, 896, 1480, 40)
PHONE_B = {(860, 540, 1.15), (880, 545, 1.12), (820, 540, 1.2), (800, 560, 1.2)}
# v9b (V9-DENETIM #21): tiny panel text -> one big sentence (>=48 px) from the screen/speech itself
QUOTE = {"p02": ("20 marka videosuyla kazanan ürünlerin video dilini öğreteceğim.", 37.3),
         "p15": ("Ne satıyor · Neden değerli · Ne yapmalısın", 528.2),
         "p17": ("Stres ve sıkılma gibi her gün yaşanan bir derdi çözüyor.", 608.8),
         "p18": ("Çalışan açısıyla satardım.", 630.6),
         "p19": ("Ben olsam bu ürünü yarın test ederim.", 665.2),
         "p31": ("Seksen beş reel inceledik, panoda dört aday kaldı.", 578.4),
         "p32": ("En güçlü aday şu an 83 puanla Çocuk Böcek Ezme Oyun Matı.", 585.3),
         "p20": ("Kazanan ürün belli: pelüş stres rahatlatıcı.", 603.0),
         "p22": ("Masada sıkılan, dikkatini toplamakta zorlanan çalışan açısıyla satardım.", 619.6)}
for _n, _a, _b, _ca, _cb, _hl, _lab, _lt in [
    ("p01", 10.90, 13.90, (960, 492, 1.0), (900, 468, 1.1), ("u", 480, 228, 190, 11.6), "yazılım: Radar hazır", 11.0),
    ("p02", 35.95, 42.00, (960, 630, 1.15), (960, 680, 1.45), ("r", 626, 655, 680, 80, 37.3), "sesli asistan: görevi aldı", 36.1),
    ("p03", 59.50, 62.51, (1120, 385, 1.4), (1060, 362, 1.55), ("r", 528, 166, 604, 112, 60.2), "yazılım: algoritma eğitiliyor", 59.7),
    ("p04", 80.24, 87.05, (960, 570, 1.0), (800, 560, 1.2), ("r", 75, 250, 355, 580, 81.2), "telefon: yazılıma uzaktan bağlı", 80.5),
    ("p05", 212.90, 215.76, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 213.4), "yazılım: Instagram ve TikTok'ta", 213.1),
    ("p06", 252.86, 256.96, (1170, 520, 1.3), (1180, 600, 1.45), ("r", 530, 470, 640, 330, 253.5), "yazılım: zayıf ürünler eleniyor", 253.1),
    ("p07", 289.50, 292.70, (960, 570, 1.0), (880, 545, 1.12), ("r", 75, 250, 355, 580, 290.0), "yazılım: videonun kurgusu çözülüyor", 289.7),
    ("p08", 310.30, 315.20, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 311.0), "telefon: reeller kendi kendine akıyor", 310.6),
    ("p09", 343.70, 347.00, (960, 570, 1.0), (960, 565, 1.04), ("r", 1190, 470, 700, 300, 344.4), "yazılım: adaylar listeleniyor", 343.9),
    ("p10", 369.10, 374.20, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 369.8), "telefon: yeni reeller geliyor", 369.3),
    ("p11", 393.50, 396.70, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 395.0), "telefon: süreç otomatik", 393.7),
    ("p12", 438.00, 442.40, (1170, 520, 1.3), (1240, 560, 1.45), ("r", 1190, 470, 700, 300, 438.6), "yazılım: ürün aday listesinde", 438.2),
    ("p13", 451.70, 458.00, (960, 570, 1.0), (820, 540, 1.2), ("r", 75, 250, 355, 580, 452.0), "telefon: reel ekranda tutuyor mu?", 451.9),
    ("p14", 489.30, 494.50, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 490.0), "telefon: yazılım yönetiyor", 489.5),
    ("p15", 527.40, 532.50, (1230, 560, 1.4), (1350, 640, 1.7), ("r", 1270, 560, 520, 250, 530.0), "PDF rapor: puanın gerekçesi", 527.6),
    ("p16", 564.30, 568.40, (960, 570, 1.0), (1200, 640, 1.35), ("r", 1265, 770, 540, 115, 564.6), "yazılım: pazarlama açıları@tl", 564.5),
    ("p17", 606.25, 612.65, (960, 600, 1.1), (960, 640, 1.3), ("r", 626, 610, 700, 80, 608.8), "sesli asistan: cevabı okuyor", 606.5),
    ("p18", 629.90, 638.85, (960, 615, 1.1), (950, 690, 1.5), ("r", 626, 640, 640, 82, 630.6), "sesli asistan: çalışan açısı", 630.1),  # v9b: also covers b13/k2 (dog stills)
    ("p20", 602.30, 606.30, (900, 560, 1.5), (900, 548, 1.9), ("r", 626, 522, 545, 48, 603.0), "sesli asistan: kazanan ürün", 602.5),  # v9b winner = assistant screen (no reel exists)
    ("p22", 619.30, 624.70, (940, 640, 1.4), (940, 680, 1.75), ("r", 626, 642, 620, 80, 619.6), "sesli asistan: satış açısı", 619.5),
    ("p30", 49.00, 52.60, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 49.6), "telefon: 20 eğitim videosu izleniyor", 49.2),  # v9b phone wide gap<=45s
    ("p24", 97.00, 100.60, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 97.6), "telefon: radar videoyu izliyor", 97.2),  # v9b phone wide gap<=45s
    ("p25", 238.40, 241.60, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 239.0), "telefon: sistem ürün arıyor", 238.6),  # v9b phone wide gap<=45s
    ("p26", 271.60, 274.80, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 272.2), "telefon: tarama arka planda sürüyor", 271.8),  # v9b phone wide gap<=45s
    ("p27", 410.00, 413.60, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 410.6), "telefon: radar çalışmaya devam ediyor", 410.2),  # v9b phone wide gap<=45s
    ("p28", 503.60, 506.90, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 504.2), "telefon: yeni reeller taranıyor", 503.8),  # v9b phone wide gap<=45s
    ("p29", 550.30, 553.60, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 550.9), "telefon: aday bulundu, açılar çıkıyor", 550.5),  # v9b phone wide gap<=45s
    ("p31", 577.00, 583.30, (960, 590, 1.15), (960, 620, 1.45), ("r", 626, 600, 720, 90, 577.6), "sesli asistan: durum raporu", 577.2),  # v9b program share
    ("p32", 583.80, 591.60, (960, 590, 1.15), (960, 620, 1.45), ("r", 626, 600, 720, 90, 584.2), "sesli asistan: en güçlü aday", 584.0),
    ("p33", 596.30, 600.80, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 596.9), "telefon: adaylar arka planda inceleniyor", 596.5),  # v9c tail phone (b-roll plate F556.7 Hello Kitty reel)
    ("p34", 644.45, 648.35, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 644.9), "telefon: ürünler radara kendisi geliyor", 644.6),  # v9c tail phone (b-roll plate F170 back brace reel)
    ("p35", 688.55, 692.20, (960, 570, 1.0), (860, 540, 1.15), ("r", 75, 250, 355, 580, 689.0), "telefon: radar yeni ürünleri tarıyor", 688.7),  # v9c tail phone (b-roll plate F188.4 pink hoodie reel)
    ("p19", 664.55, 670.50, (900, 725, 1.7), (880, 735, 1.9), ("r", 626, 775, 470, 44, 665.2), "sesli asistan: önerisi ekranda", 664.8),
]:
    _wide = _ca == (960, 570, 1.0)  # v9c (V9B-DENETIM #20): phone wide = whole phone + program title, never cut at the top
    if _wide:
        _ca = WIDE_A
        if _cb in PHONE_B: _cb = WIDE_B
        if _hl[1:3] == (75, 250): _hl = ("r", 78, 158, 350, 755, _hl[5])
    S.append(dict(k="P", t=(_a, _b), tr="cut", a=_ca, b=_cb, hl=_hl, lab=(_lab, _lt), ph=not _lab.startswith("sesli"), wide=_wide))
    PBLK[_n] = (math.floor(_a * 30 + 1e-6), math.ceil(_b * 30 - 1e-6))

# v9c (V9B-DENETIM #20/#25/Y2/Y3): camera ends that cut a source text line -> nearest clean camera (camfix.py, kesik_kenar.py)
CAMFIX = {
    (10.90, 'a'): (960, 482, 1),
    (59.50, 'b'): (1120, 372, 1.472),
    (120.20, 'a'): (1120, 385, 1.4),
    (120.20, 'b'): (1120, 385, 1.4),
    (143.00, 'a'): (930, 600, 1.05),
    (143.00, 'b'): (930, 600, 1.05),
    (157.60, 'a'): (1200, 630, 1.35),
    (157.60, 'b'): (1200, 630, 1.35),
    (163.20, 'a'): (1100, 650, 1.52),
    (163.20, 'b'): (1100, 650, 1.611),
    (166.80, 'a'): (1150, 670, 1.4),
    (166.80, 'b'): (1150, 670, 1.484),
    (172.70, 'a'): (860, 540, 1.17),
    (172.70, 'b'): (860, 545, 1.15),
    (183.30, 'a'): (800, 610, 1.25),
    (183.30, 'b'): (800, 610, 1.325),
    (187.25, 'a'): (1280, 590, 1.575),
    (187.25, 'b'): (1250, 600, 1.71),
    (200.00, 'a'): (820, 590, 1.25),
    (200.00, 'b'): (740, 590, 1.45),
    (252.86, 'a'): (1130, 680, 1.365),
    (252.86, 'b'): (1130, 680, 1.447),
    (343.70, 'b'): (944, 541, 0.88),
    (438.00, 'a'): (1170, 530, 1.3),
    (438.00, 'b'): (1170, 530, 1.3),
    (527.40, 'a'): (1210, 600, 1.4),
    (527.40, 'b'): (1210, 600, 1.4),
    (564.30, 'b'): (1200, 650, 1.35),
    (602.30, 'a'): (900, 550, 1.5),
    (602.30, 'b'): (900, 550, 1.59),
    (629.90, 'b'): (950, 680, 1.5),
    (664.55, 'a'): (900, 705, 1.7),
    (664.55, 'b'): (900, 705, 1.802),
}
for _sc in S:
    for _e in ("a", "b"):
        if _sc["k"] == "P" and (round(_sc["t"][0], 2), _e) in CAMFIX: _sc[_e] = CAMFIX[(round(_sc["t"][0], 2), _e)]

GX = {"L": (80, 300, 960, 600), "R": (880, 300, 960, 600), "C": (110, 470, 1750, 440)}  # graphic box
TXL = {"L": (1090, 330, 770), "R": (110, 330, 740), "C": (110, 300, 950)}  # text x, top, width


def text_block(sid, sc, gjs, body):
    x, top, wd = TXL[sc["lay"]]
    sub, hero = W(sc["sub"]), W(sc["hero"])
    t0 = sc["t"][0]
    hs = " ".join(w for w, _, _ in hero)
    hsz = min(150 if sc["lay"] != "C" else 120, int(wd / (0.56 * max(4, len(hs)))))
    ss = " ".join(w for w, _, _ in sub)
    ssz = min(60, int(wd / (0.5 * max(4, len(ss)))))
    if sc["lay"] == "C":
        body.append(f'<div class="quiet fbr" id="{sid}ts" style="left: {x}px; top: {top}px; font-size: {ssz}px">' + "".join(f'<span>{esc(w)}</span>' for w, _, _ in sub) + "</div>")
        body.append(f'<div class="hero fbr" id="{sid}th" style="left: {x}px; top: {top + ssz + 18}px; font-size: {hsz}px">' + "".join(f'<span{" class=acc" if a else ""}>{esc(w)}</span>' for w, _, a in hero) + "</div>")
    else:
        body.append(f'<div class="quiet fbr" id="{sid}ts" style="left: {x}px; top: {top + 60}px; font-size: {ssz}px">' + "".join(f'<span>{esc(w)}</span>' for w, _, _ in sub) + "</div>")
        body.append(f'<div class="hero fbr" id="{sid}th" style="left: {x}px; top: {top + 60 + ssz + 30}px; font-size: {hsz}px">' + "".join(f'<span{" class=acc" if a else ""}>{esc(w)}</span>' for w, _, a in hero) + "</div>")
    for el, ws in ((f"{sid}ts", sub), (f"{sid}th", hero)):
        dl = 0.45 if sc["tr"] == "push" else 0.02
        gjs.append(f'wordsIn("#{el}", [{", ".join(f"{max(t, t0 + dl):.2f}" for _, t, _ in ws)}]);')
    acc = [t for _, t, a in hero if a]
    if acc: gjs.append(f'sfx({max(acc[0], t0 + 0.05):.2f}, "pop", -31);')


def vid(sid, k, a, df):
    return f'<video id="{sid}v{k}" class="clip rv" src="{R}{a}.mp4" muted playsinline data-f="{df}" data-track-index="8"></video>'


def graphic(sid, sc, gjs, body):
    t0, t1 = sc["t"]
    gx, gy, gw, gh = GX[sc["lay"]]
    df = f"{t0:.2f},{t1 + 0.1:.2f}"
    g = sc["g"]
    T = g[0]
    if T == "stack":
        n = len(g[1]); cw_, ch_ = (330, 587) if sc["lay"] != "C" else (236, 420)
        step = min(420, (gw - cw_ - (120 if sc["lay"] != "C" else 0)) // max(1, n - 1))
        cards = ""
        for i, a in enumerate(g[1]):
            cards += f'<div class="vcard" id="{sid}c{i}" style="left: {i * step}px; top: {(gh - ch_) // 2 + (i % 2) * 10}px; width: {cw_}px; height: {ch_}px; transform: translateZ({-abs(i - (n - 1) / 2) * 90:.0f}px) rotateY({(i - (n - 1) / 2) * -9:.0f}deg)">{vid(sid, i, a, df)}</div>'
        body.append(f'<div id="{sid}h" class="hero3" style="position: absolute; left: {gx}px; top: {gy}px; width: {gw}px; height: {gh}px; transform-style: preserve-3d">{cards}</div>')
        for i in range(n):  # parallax: nearer cards travel further
            gjs.append(f'tl.fromTo("#{sid}c{i}", {{ x: {40 + 30 * i} }}, {{ x: {-20 - 30 * i}, duration: {t1 - t0:.2f}, ease: "none", immediateRender: false }}, L({t0:.2f}));')
        li, lt = g[2]
        gjs.append(f'tl.to("#{sid}c{li}", {{ z: 160, boxShadow: "inset 0 0 0 6px #f4845d, 0 50px 110px rgba(0,0,0,0.85)", duration: 0.35, ease: "expo.out" }}, L({lt}));')
        gjs.append(f'tl.to([{", ".join(f"{chr(34)}#{sid}c{i}{chr(34)}" for i in range(n) if i != li)}], {{ filter: "brightness(0.45)", duration: 0.3 }}, L({lt}));')
    elif T in ("lift", "split", "scan", "count", "r2s", "match", "pair"):
        pass
    if T == "lift":
        _, img, iw, ih, s, foc = g
        w, h = iw * s, ih * s
        left = gx + (gw - w) / 2; top = gy + max(0, (gh - h) / 2)
        rects = "".join(f'<div id="{sid}f{i}" class="vfoc" style="left: {fx * s - 8:.0f}px; top: {fy * s - 8:.0f}px; width: {fw * s + 16:.0f}px; height: {fh * s + 16:.0f}px"></div>' for i, (fx, fy, fw, fh, _) in enumerate(foc))
        body.append(f'<div id="{sid}h" class="vlift" style="left: {left:.0f}px; top: {top:.0f}px; width: {w:.0f}px; height: {h:.0f}px; background-image: url(assets/v9/{img})">{rects}</div>')
        gjs.append(f'tl.fromTo("#{sid}h", {{ rotationX: 0, rotationY: 0, z: 0 }}, {{ rotationX: 7, rotationY: {-10 if sc["lay"] != "R" else 10}, z: 120, duration: 0.8, ease: "expo.out", immediateRender: false }}, L({t0 + 0.05:.2f}));')
        gjs.append(f'tl.to("#{sid}h", {{ rotationX: 0, rotationY: 0, z: 30, duration: 0.6, ease: "power2.inOut" }}, L({t1 - 0.7:.2f}));')
        for i, (*_, ft) in enumerate(foc):
            gjs.append(f'showAt("#{sid}f{i}", {ft});')
            if i: gjs.append(f'tl.set("#{sid}f{i - 1}", {{ opacity: 0 }}, L({ft}));')
    elif T == "split":
        _, reel, img, iw, ih, s, tl_, foc = g
        rw, rh = 280, 498
        w, h = iw * s, ih * s
        rx = gx; ry = gy + (gh - rh) / 2; ix = gx + gw - w; iy = gy + (gh - h) / 2
        body.append(f'<div class="vcard" id="{sid}r" style="left: {rx}px; top: {ry:.0f}px; width: {rw}px; height: {rh}px">{vid(sid, 0, reel, df)}</div>')
        rects = "".join(f'<div id="{sid}f{i}" class="vfoc" style="left: {fx * s - 6:.0f}px; top: {fy * s - 6:.0f}px; width: {fw * s + 12:.0f}px; height: {fh * s + 12:.0f}px"></div>' for i, (fx, fy, fw, fh) in enumerate(foc))
        body.append(f'<div id="{sid}h" class="vlift" style="left: {ix:.0f}px; top: {iy:.0f}px; width: {w:.0f}px; height: {h:.0f}px; background-image: url(assets/v9/{img})">{rects}</div>')
        x0, y0 = rx + rw, ry + rh / 2; x1, y1 = ix, iy + (foc[0][1] + foc[0][3] / 2) * s if foc else iy + h / 2
        body.append(f'<svg style="position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; overflow: visible"><path id="{sid}ln" d="M{x0:.0f} {y0:.0f} C{x0 + 90:.0f} {y0:.0f} {x1 - 90:.0f} {y1:.0f} {x1:.0f} {y1:.0f}" fill="none" stroke="#f4845d" stroke-width="6" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>')
        gjs.append(f'tl.to("#{sid}ln", {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.inOut" }}, L({tl_}));')
        gjs.append(f'showAt("#{sid}f0", {tl_ + 0.4:.2f});')
        gjs.append(f'tl.fromTo("#{sid}h", {{ z: 0, rotationY: 0 }}, {{ z: 110, rotationY: -8, duration: 0.6, ease: "expo.out", immediateRender: false }}, L({tl_ + 0.35:.2f}));')
    elif T == "r2s":
        _, reel, lab, val, ts = g
        rw, rh = 300, 533
        rx = gx + (0 if sc["lay"] == "L" else gw - rw); ry = gy + (gh - rh) / 2
        px = gx + (rw + 40 if sc["lay"] == "L" else 0)
        body.append(f'<div class="vcard" id="{sid}r" style="left: {rx}px; top: {ry:.0f}px; width: {rw}px; height: {rh}px">{vid(sid, 0, reel, df)}</div>')
        body.append(f'<div id="{sid}p" class="vscore" style="left: {px}px; top: {gy + 150}px; width: {gw - rw - 40}px"><b>{esc(lab)}</b><em id="{sid}n">0</em><i>/20</i><div class="bar"><div id="{sid}bf"></div></div></div>')
        gjs.append(f'tl.to("#{sid}r", {{ scale: 0.86, boxShadow: "inset 0 0 0 5px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.3, ease: "power2.out" }}, L({ts}));')
        gjs.append(f'gsap.set("#{sid}bf", {{ scaleX: 0 }}); tl.to("#{sid}bf", {{ scaleX: {val / 20:.2f}, duration: 0.6, ease: "power2.out" }}, L({ts}));')
        gjs.append(f'count("#{sid}n", 0, {val}, L({ts}), 0.6, "");')
    elif T == "count":
        _, steps, suf, lab, img = g
        body.append(f'<div id="{sid}p" class="vcount" style="left: {gx + 20}px; top: {gy + 40}px"><em id="{sid}n">{steps[0][0]}</em><i>{esc(suf)}</i><b>{esc(lab)}</b></div>')
        for a, b, ts, d in steps:
            if d: gjs.append(f'count("#{sid}n", {a}, {b}, L({ts}), {d}, "");')
            else: gjs.append(f'tl.set("#{sid}n", {{ textContent: "{b}" }}, L({ts})); tl.fromTo("#{sid}n", {{ scale: 1.12 }}, {{ scale: 1, duration: 0.25, ease: "power2.out", immediateRender: false }}, L({ts}));')
        if img:
            f, iw, ih, cx, cy, cw_, ch_ = img
            s = min(2.0, (gw - 40) / cw_)
            body.append(f'<div id="{sid}h" class="vlift" style="left: {gx + 20}px; top: {gy + gh - ch_ * s - 20:.0f}px; width: {cw_ * s:.0f}px; height: {ch_ * s:.0f}px; background-image: url(assets/v9/{f}); background-size: {iw * s:.0f}px {ih * s:.0f}px; background-position: {-cx * s:.0f}px {-cy * s:.0f}px"></div>')
            gjs.append(f'tl.fromTo("#{sid}h", {{ z: 0, rotationX: 0 }}, {{ z: 100, rotationX: 10, duration: 0.7, ease: "expo.out", immediateRender: false }}, L({steps[0][2]}));')
    elif T == "scan":
        _, img, iw, ih, s, (rx_, ry_, rw_, rh_), tl_ = g
        w, h = iw * s, ih * s
        left = gx + (gw - w) / 2; top = gy + (gh - h) / 2
        body.append(f'<div id="{sid}h" class="vlift" style="left: {left:.0f}px; top: {top:.0f}px; width: {w:.0f}px; height: {h:.0f}px; background-image: url(assets/v9/{img})"><div class="vscan" id="{sid}sc"></div></div>')
        body.append(f'<div id="{sid}row" class="vlift" style="left: {left + rx_ * s:.0f}px; top: {top + ry_ * s:.0f}px; width: {rw_ * s:.0f}px; height: {rh_ * s:.0f}px; background-image: url(assets/v9/{img}); background-size: {w:.0f}px {h:.0f}px; background-position: {-rx_ * s:.0f}px {-ry_ * s:.0f}px; opacity: 0"></div>')
        gjs.append(f'tl.fromTo("#{sid}sc", {{ y: 0 }}, {{ y: {h - 6:.0f}, duration: {max(0.6, tl_ - t0 - 0.1):.2f}, ease: "none", repeat: 0, immediateRender: false }}, L({t0:.2f}));')
        gjs.append(f'tl.set("#{sid}sc", {{ opacity: 0 }}, L({tl_}));')
        gjs.append(f'tl.set("#{sid}row", {{ opacity: 1 }}, L({tl_})); tl.fromTo("#{sid}row", {{ z: 0 }}, {{ z: 140, boxShadow: "inset 0 0 0 5px #f4845d, 0 50px 110px rgba(0,0,0,0.9)", duration: 0.45, ease: "expo.out", immediateRender: false }}, L({tl_}));')
        gjs.append(f'tl.to("#{sid}h", {{ filter: "brightness(0.4)", duration: 0.3 }}, L({tl_}));')
    elif T == "match":
        _, reel, sts, tm = g
        rw, rh = 330, 587
        rx = gx + (gw - rw) / 2; ry = gy + (gh - rh) / 2
        grp = []
        for i, st in enumerate(sts):
            px_ = [-130, 130, 0][i % 3]
            grp.append(f'<div class="vcard" id="{sid}m{i}" style="left: {rx}px; top: {ry:.0f}px; width: {rw}px; height: {rh}px; background: url(assets/v8/{st}.jpg) center / cover; transform: translateX({px_}px) translateZ(-160px); filter: brightness(0.5)"></div>')
            gjs.append(f'tl.to("#{sid}m{i}", {{ filter: "brightness(1)", duration: 0.2 }}, L({tm})); tl.fromTo("#{sid}m{i}", {{ x: {px_}, z: -160, rotation: 0, scale: 1 }}, {{ x: {[-330, 330, 0][i % 3]}, z: {[-80, -80, -200][i % 3]}, rotation: {[-5, 5, 0][i % 3]}, scale: 0.92, duration: 0.55, ease: "expo.out", immediateRender: false }}, L({tm + i * 0.06:.2f}));')
        gjs.append(f'tl.to("#{sid}r", {{ boxShadow: "inset 0 0 0 6px #f4845d, 0 30px 70px rgba(0,0,0,0.7)", duration: 0.15 }}, L({tm}));')
        grp.append(f'<div class="vcard" id="{sid}r" style="left: {rx}px; top: {ry:.0f}px; width: {rw}px; height: {rh}px">{vid(sid, 0, reel, df)}</div>')
        body.append('<div class="hero3" style="position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-style: preserve-3d">' + ''.join(grp) + '</div>')
    elif T == "pair":
        _, items, tdim = g
        cw_, ch_ = 330, 587
        grp = []
        for i, (st, lab, tl_) in enumerate(items):
            x = gx + 60 + i * 400; y = gy + i * 10
            grp.append(f'<div class="vcard" id="{sid}c{i}" style="left: {x}px; top: {y}px; width: {cw_}px; height: {ch_}px; background: url(assets/v8/{st}.jpg) center / cover"></div>')
            grp.append(f'<div class="vtag" id="{sid}l{i}" style="left: {x + 14}px; top: {y + ch_ - 70}px">{esc(lab)}</div>')
            gjs.append(f'showAt("#{sid}l{i}", {max(tl_, t0 + 0.02):.2f});')
        ids = ", ".join(f'"#{sid}c{i}", "#{sid}l{i}"' for i in range(len(items)))
        gjs.append(f'tl.to([{ids}], {{ x: 120, filter: "brightness(0.45)", duration: 0.5, ease: "power2.inOut" }}, L({tdim}));')
        gjs.append(f'tl.set("#{sid}sn", {{ opacity: 1 }}, L({tdim}));')
        grp.append(f'<div class="vtag acc2" id="{sid}sn" style="left: {gx + 330}px; top: {gy + 260}px; opacity: 0">sonraki adım</div>')
        body.append('<div class="hero3" style="position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-style: preserve-3d">' + ''.join(grp) + '</div>')


def gen(name):
    fs, fe = [int(x) for l in (H / "bloklar.tsv").read_text().split("\n") if l.split()[:1] == [name] for x in l.split()[1:3]]
    F0, F1 = fs / FPS, fe / FPS
    html = [f"<!--takeover-->\n      <!-- {name}: generated by vgen.py (V9-YON) F{F0:.2f}-{F1:.2f} -->"]
    masks = ""
    for m in MASKS:
        if m[0] == "c": masks += f'<div class="vmask" style="left: {m[1] - m[3]}px; top: {m[2] - m[3]}px; width: {2 * m[3]}px; height: {2 * m[3]}px; border-radius: 50%"></div>'
        else: masks += f'<div class="vmask" style="left: {m[1]}px; top: {m[2]}px; width: {m[3]}px; height: {m[4]}px"></div>'
    if any(sc.get("wide") and sc["t"][0] >= F0 - 0.01 and sc["t"][1] <= F1 + 0.01 for sc in S):  # v9c: wide plan shows y<=930 -> hide the half program line above the burned captions
        masks += f'<div class="vmask" style="left: {WIDE_MASK[0]}px; top: {WIDE_MASK[1]}px; width: {WIDE_MASK[2]}px; height: {WIDE_MASK[3]}px"></div>'
    hls, labs = "", ""
    js = [f"// {name}: generated by vgen.py (V9-YON). Word times = blok-whisper",
          'gsap.set("#dim", { opacity: 1, background: "rgba(9,9,10,0.97)" }); tl.set("#dim", { opacity: 1 }, 0);',
          'const CW = $("#cw"), PW = $("#pw"); gsap.set(CW, { opacity: 0 });',
          '''const showAt = (sel, t) => { gsap.set(sel, { opacity: 0 }); tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.01, ease: "none", immediateRender: false }, L(t)); tl.fromTo(sel, { scale: 1.08 }, { scale: 1, duration: 0.2, ease: "power2.out", immediateRender: false }, L(t)); };
function count(sel, a, b, at, d, suf) { const n = Math.max(2, Math.round(d * 30)); for (let f = 0; f <= n; f++) { const k = 1 - Math.pow(1 - f / n, 3); tl.set(sel, { textContent: Math.round(a + (b - a) * k) + suf }, at + f / 30); } }
const camPos = ([cx, cy, z]) => ({ x: 960 - cx * z, y: 340 - cy * z, scale: z });''']
    W_ = WIN
    ids, kinds = [], []
    P_total = 0
    for si, sc in enumerate(S):
        t0, t1 = sc["t"]
        if t0 < F0 - 0.01 or t1 > F1 + 0.01: continue
        sid = f"{name}s{si}"
        ids.append(sid); kinds.append(sc["k"])
        gjs = []
        if sc["k"] == "P":
            P_total += t1 - t0
            chk_cam(sid, *sc["a"], t0, sc.get("ph", True), sc.get("wide", False)); chk_cam(sid, *sc["b"], t1, sc.get("ph", True), sc.get("wide", False))
            h = sc["hl"]
            if h[0] == "r":
                hls += f'<svg id="{sid}hl" class="vhl" style="left: {h[1] - 10}px; top: {h[2] - 10}px; width: {h[3] + 20}px; height: {h[4] + 20}px"><rect x="5" y="5" width="{h[3] + 10}" height="{h[4] + 10}" rx="14" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>'
            elif h[0] == "c":
                hls += f'<svg id="{sid}hl" class="vhl" style="left: {h[1] - h[3] - 10}px; top: {h[2] - h[3] - 10}px; width: {2 * h[3] + 20}px; height: {2 * h[3] + 20}px"><circle cx="{h[3] + 10}" cy="{h[3] + 10}" r="{h[3]}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>'
            elif h[0] == "u":
                hls += f'<svg id="{sid}hl" class="vhl" style="left: {h[1] - 10}px; top: {h[2] - 10}px; width: {h[3] + 20}px; height: 30px"><path d="M10 15 H{h[3] + 10}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>'
            elif h[0] == "s":
                hls += f'<div id="{sid}hl" class="vspot" style="left: {h[1] - 2000}px; top: {h[2] - 2000}px; background: radial-gradient(circle {h[3]}px at 2000px 2000px, rgba(0,0,0,0) 92%, rgba(0,0,0,0.5) 100%)"><i style="left: {2000 - h[3]}px; top: {2000 - h[3]}px; width: {2 * h[3]}px; height: {2 * h[3]}px"></i></div>'
            th = h[-1]
            gjs.append(f'tl.set(PW, camPos({list(sc["a"])}), L({t0:.2f}) - 0.001); tl.to(PW, Object.assign(camPos({list(sc["b"])}), {{ duration: {t1 - t0:.2f}, ease: "sine.inOut" }}), L({t0:.2f}));')
            gjs.append(f'gsap.set("#{sid}hl", {{ opacity: 0 }}); tl.set("#{sid}hl", {{ opacity: 1 }}, L({th})); tl.set("#{sid}hl", {{ opacity: 0 }}, L({t1:.2f}));')
            if h[0] in "rcu": gjs.append(f'tl.to("#{sid}hl > *", {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.inOut" }}, L({th}));')
            else: gjs.append(f'tl.fromTo("#{sid}hl", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, L({th}));')
            if sc["lab"]:
                lt_, _, lp_ = sc["lab"][0].partition("@")
                labs += f'<div class="vlab" id="{sid}lb"' + (' style="left: 70px; right: auto; top: 40px"' if lp_ == "tl" else "") + f'><i></i>{esc(lt_)}</div>'
                gjs.append(f'gsap.set("#{sid}lb", {{ opacity: 0 }}); tl.set("#{sid}lb", {{ opacity: 1 }}, L({sc["lab"][1]})); tl.set("#{sid}lb", {{ opacity: 0 }}, L({t1:.2f}) - 0.034);')
            q = QUOTE.get(name) if name.startswith("p") else None
            if q:
                labs += f'<div id="{sid}q" style="position: absolute; left: 70px; bottom: 40px; max-width: 1240px; padding: 16px 30px; border-radius: 18px; background: rgba(9,9,10,0.9); box-shadow: inset 0 0 0 2px rgba(244,132,93,0.55); color: #f5f5f4; font-size: 58px; font-weight: 700; line-height: 1.18; letter-spacing: -0.01em">{esc(q[0])}</div>'
                gjs.append(f'gsap.set("#{sid}q", {{ opacity: 0 }}); tl.fromTo("#{sid}q", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, L({q[1]})); tl.set("#{sid}q", {{ opacity: 0 }}, L({t1:.2f}) - 0.034);')
            html.append(f'      <div id="{sid}" class="clip gfull" data-f="{t0:.2f},{t1 + 0.1:.2f}" data-track-index="{2 + si % 2}" style="z-index: 5"><div class="wh"></div></div>')
        else:
            body = ['<div class="glow" style="left: 60px; top: 250px; width: 900px; height: 720px"></div>']
            graphic(sid, sc, gjs, body)
            text_block(sid, sc, gjs, body)
            html.append(f'      <!-- {sid} G {sc["g"][0]} {sc["lay"]} {t0:.2f}-{t1:.2f} -->')
            html.append(f'      <div id="{sid}" class="clip gfull" data-f="{t0:.2f},{t1 + 0.1:.2f}" data-track-index="{2 + si % 2}" style="z-index: 5"><div class="wh"><div class="stage"><div class="cam"><div class="fly">\n        ' + "\n        ".join(body) + "\n      </div></div></div></div></div>")
            gjs.append(f'tl.fromTo("#{sid} .cam", {{ rotationY: {4 if si % 2 else -4} }}, {{ rotationY: {-2 if si % 2 else 2}, duration: {t1 - t0:.2f}, ease: "sine.inOut", immediateRender: false }}, L({t0:.2f}));')
        js.append(f"// {sid} {sc['k']} {t0}-{t1} {sc['tr']}")
        js.extend(gjs)
    # transitions
    CX = {"L": 560, "R": 1360, "C": 960}
    def cx(i): return 960 if kinds[i] == "P" else CX[S_[i]["lay"]]
    def pdir(i):  # push direction that keeps content on screen at mid-push (bozukluk: no empty frame)
        vis_ = lambda d: sum(max(0, 600 - abs(c - 960)) for c in (cx(i - 1) - d * 960, cx(i) + d * 960))
        return 1 if vis_(1) >= vis_(-1) else -1
    def mover(i):
        return "CW" if kinds[i] == "P" else f'"#{ids[i]} .wh"'
    def vis(i):
        return "CW" if kinds[i] == "P" else f'"#{ids[i]}"'
    S_ = [sc for sc in S if sc["t"][0] >= F0 - 0.01 and sc["t"][1] <= F1 + 0.01]
    for i, sc in enumerate(S_):
        t0 = sc["t"][0]
        tr = sc["tr"] if i else "cut"
        if i and kinds[i] == "P" and kinds[i - 1] == "P": tr = "cut"
        show = f'tl.set({vis(i)}, {{ opacity: 1 }}, L({t0:.2f}));'
        if not i: js.append(show)
        if i:
            prev = ids[i - 1]
            js.append(f'tl.set(textsOf("{prev}"), {{ visibility: "hidden" }}, L({t0:.2f}));' if kinds[i - 1] == "G" else "")
            if tr == "push":
                if kinds[i] == "G": js.append(f'tl.set(textsOf("{ids[i]}"), {{ visibility: "hidden" }}, L({t0:.2f})); tl.set(textsOf("{ids[i]}"), {{ visibility: "visible" }}, L({t0:.2f}) + 0.43);')
                d = pdir(i)
                js.append(f'tl.fromTo({mover(i)}, {{ x: {1920 * d} }}, {{ x: 0, duration: 0.42, ease: "power3.inOut", immediateRender: false }}, L({t0:.2f}));')
                js.append(f'tl.fromTo({mover(i - 1)}, {{ x: 0 }}, {{ x: {-1920 * d}, duration: 0.42, ease: "power3.inOut", immediateRender: false }}, L({t0:.2f}));')
                js.append(f'tl.set({vis(i - 1)}, {{ opacity: 0 }}, L({t0:.2f}) + 0.43); tl.set({mover(i - 1)}, {{ x: 0 }}, L({t0:.2f}) + 0.44);')
                js.append(f'sfx({t0:.2f}, "whoosh-short", -31);')
            elif tr == "zoom":
                js.append(f'tl.fromTo(CW, {{ scale: 0.86, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.45, ease: "expo.out", immediateRender: false }}, L({t0:.2f}));')
                js.append(f'tl.set({vis(i - 1)}, {{ opacity: 0 }}, L({t0:.2f}));')
                js.append(f'sfx({t0:.2f}, "whoosh-short", -33);')
            else:
                js.append(f'tl.set({vis(i - 1)}, {{ opacity: 0 }}, L({t0:.2f}));')
            js.append(show)
    js.append(f'tl.set({vis(len(S_) - 1)}, {{ opacity: 0 }}, L({S_[-1]["t"][1]:.2f}) - 0.02);')
    js.insert(4, f'{json_ids(ids)}.forEach((id) => gsap.set("#" + id, {{ opacity: 0 }}));')
    html.insert(1, f'''      <div id="camL" class="clip layer" data-f="{F0:.2f},{F1:.2f}" data-track-index="7" style="z-index: 7; clip-path: polygon(0px 250px, 1150px 250px, 1150px 290px, 1450px 290px, 1450px 250px, 1920px 250px, 1920px 930px, 0px 930px)">
        <div class="vwin" id="cw" style="left: {W_[0]}px; top: {W_[1]}px; width: {W_[2]}px; height: {W_[3]}px">
          <div id="pw" class="vpw"><video id="pv" class="clip" src="assets/v6/{name}.mp4" muted playsinline data-f="{F0:.2f},{F1:.2f}" data-track-index="8"></video>{masks}{hls}</div>
          <div class="vvig"></div>{labs}
        </div>
      </div>''')
    def wr(f, txt):  # v9c: write only on change -> mtime marks real changes (gorsel_uyum R0 / affected-block list)
        if not f.exists() or f.read_text() != txt: f.write_text(txt); print(f"  yazıldı {f.name}")
    wr(H / f"{name}.html", "\n".join(html) + "\n")
    wr(H / f"{name}.js", "\n".join(l for l in js if l) + "\n")
    wr(H / f"{name}.css", "/* generated by vgen.py */\n" + CSS)
    dur = F1 - F0
    print(name, "scenes", len(ids), f"program {P_total:.1f}s = {100 * P_total / dur:.0f}%")


def json_ids(ids):
    return "[" + ", ".join(f'"{i}"' for i in ids) + "]"


CSS = """.vwin { position: absolute; overflow: hidden; background: #0a0a0b; }
.vpw { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; }
.vpw video { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; }
.vmask { position: absolute; background: #0b0b0d; filter: blur(10px); }
.vvig { position: absolute; inset: 0; pointer-events: none; background: radial-gradient(ellipse 75% 80% at 50% 50%, rgba(0,0,0,0) 62%, rgba(0,0,0,0.15) 100%); }
.vhl { position: absolute; overflow: visible; }
.vhl rect, .vhl circle, .vhl path { fill: none; stroke: #f4845d; stroke-width: 6; stroke-linecap: round; filter: drop-shadow(0 0 10px rgba(244,132,93,0.6)); }
.vspot { position: absolute; width: 4000px; height: 4000px; }
.vspot i { position: absolute; border-radius: 50%; box-shadow: 0 0 0 6px #f4845d, 0 0 30px rgba(244,132,93,0.6); }
.vlab { position: absolute; right: 70px; top: 560px; padding: 12px 24px 12px 18px; border-radius: 999px; background: rgba(9,9,10,0.82); box-shadow: inset 0 0 0 2px rgba(244,132,93,0.7); font-size: 36px; font-weight: 700; color: #f5f5f4; display: flex; align-items: center; gap: 14px; white-space: nowrap; }
.vlab i { width: 14px; height: 14px; border-radius: 50%; background: #f4845d; display: block; }
.vlift { position: absolute; border-radius: 22px; background-size: 100% 100%; background-repeat: no-repeat; background-color: #0c0c0e;
  box-shadow: inset 0 0 0 2px rgba(255,255,255,0.12), 0 50px 110px rgba(0,0,0,0.85); transform-style: preserve-3d; }
.vfoc { position: absolute; border-radius: 14px; box-shadow: inset 0 0 0 5px #f4845d, 0 0 26px rgba(244,132,93,0.55); opacity: 0; }
.vscan { position: absolute; left: -10px; right: -10px; top: 0; height: 6px; border-radius: 3px; background: #f4845d; box-shadow: 0 0 24px 6px rgba(244,132,93,0.6); }
.vscore { position: absolute; color: #f5f5f4; }
.vscore b { display: block; font-size: 64px; font-weight: 800; letter-spacing: -0.03em; }
.vscore em { font-style: normal; font-size: 190px; font-weight: 800; letter-spacing: -0.05em; color: #f4845d; line-height: 1; }
.vscore i { font-style: normal; font-size: 64px; font-weight: 600; color: #e4e4e2; margin-left: 10px; }
.vscore .bar { margin-top: 26px; width: 100%; height: 22px; border-radius: 11px; background: #2a2a2e; overflow: hidden; }
.vscore .bar div { width: 100%; height: 100%; background: linear-gradient(90deg, #f6a04d, #f4845d, #e8506a); transform-origin: 0 50%; }
.vcount { position: absolute; color: #f5f5f4; white-space: nowrap; }
.vcount em { display: inline-block; font-style: normal; font-size: 260px; font-weight: 800; letter-spacing: -0.06em; color: #f4845d; line-height: 0.9; }
.vcount i { font-style: normal; font-size: 90px; font-weight: 800; color: #f5f5f4; margin-left: 14px; }
.vcount b { display: block; font-size: 60px; font-weight: 600; color: #e4e4e2; margin-top: 10px; }
.vtag { position: absolute; padding: 10px 22px; border-radius: 999px; background: rgba(9,9,10,0.85); font-size: 40px; font-weight: 800; color: #f5f5f4; white-space: nowrap; }
.vtag.acc2 { background: #f4845d; color: #09090a; font-size: 52px; }
"""

if __name__ == "__main__":
    for n in sys.argv[1:]:
        gen(n)
