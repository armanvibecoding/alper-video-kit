"""Söz-yazı kapısı (V9-DENETIM 2026-12-08 bulgu 7: 08:44 söz 'hızlı yol', ekranda 'az yol').
Ekrana sözle senkron basılan her kelime (js wordsIn("#id", [t...]) + html'de o id'nin <span>'ları) o anki
DÜZELTİLMİŞ altyazıyla (arastirma/minimal/is3_alper/altyazi.json, insan düzeltmeli; whisper kelimeler.json
'az' diye yanlış duymuş) karşılaştırılır. Kelime t±1.6 sn içindeki altyazı kelimelerinde yoksa BULGU.
Yalnız üstte görünen sahneler (birlestir_video sırası: başlangıç karesine göre, sonraki üstte).
usage: soz_yazi.py   -> çıkış 1 = bulgu var"""
import json, re, sys, difflib
from pathlib import Path
H = Path(__file__).resolve().parent
CAP = json.loads((H.parents[1] / "minimal/is3_alper/altyazi.json").read_text())
FPS = 30
WH = [tuple(x) for x in json.loads((H / "kelimeler.json").read_text())]  # whisper: only where no caption (assistant TTS)


# voice-assistant TTS = the text on its own screen (OCR of the program panel, 2026-12-08); whisper drops words there
ASSIST = [(602.3, 606.3, "Alper, kazanan ürün belli: pelüş stres rahatlatıcı."),
          (606.3, 612.6, "Elinde oynanan küçük bir nesneyle stres ve sıkılma gibi her gün yaşanan bir derdi çözüyor."),
          (612.6, 619.3, "Reklamda fayda tek karede gözle görülür, parmakla bastırma sahnesi ilk saniyede kaydırmayı durduruyor."),
          (619.3, 624.6, "Ben olsam masada sıkılan, dikkatini toplamakta zorlanan çalışan açısıyla satardım."),
          (624.6, 627.4, "Videosu da yapay zekayla rahatça üretilebilir."),
          (627.4, 629.6, "Ben olsam bu ürünü yarın test ederim.")]


def norm(w):
    w = w.replace("İ", "i").replace("I", "ı").lower().replace("â", "a").replace("î", "i").replace("û", "u")
    return re.sub(r"[^0-9a-zçğıöşü]", "", w)


def blocks():
    out = []
    for l in (H / "bloklar.tsv").read_text().split("\n"):
        p = l.split()
        if len(p) >= 3 and p[1].isdigit(): out.append((p[0], int(p[1]) / FPS, int(p[2]) / FPS))
    return out


def cap_words(t0, t1):
    p = [norm(x) for c in CAP if c["t1"] >= t0 and c["t0"] <= t1 for x in c["txt"].split()]
    # whisper only outside human-caption spans (assistant TTS is not captioned; inside captions the human text wins)
    p += [norm(x) for a, b, s in ASSIST if b >= t0 and a <= t1 for x in s.split()]
    return p + [norm(w[2]) for w in WH if w[1] >= t0 and w[0] <= t1 and not any(c["t0"] <= (w[0] + w[1]) / 2 <= c["t1"] for c in CAP)]


def match(w, pool):
    pool = [{"real": "reel"}.get(p, p) for p in pool]  # whisper hears 'reel' as 'real'
    if not w or w in pool: return True
    NUM = {"1": "bir", "2": "iki", "3": "üç", "4": "dört", "5": "beş", "6": "altı", "7": "yedi", "8": "sekiz", "9": "dokuz", "10": "on", "20": "yirmi"}
    if w.isdigit(): return any(w in p or NUM.get(w) == p for p in pool)
    for p in pool:
        if len(w) >= 4 and len(p) >= 4 and (w[:4] == p[:4]): return True  # Türkçe ek farkı
        if len(w) >= 5 and w in p: return True  # bileşik yazım (alametifarikası)
        if difflib.SequenceMatcher(None, w, p).ratio() >= 0.8: return True
    return False


def main():
    bl = blocks()
    order = {b[0]: i for i, b in enumerate(sorted(bl, key=lambda b: b[1]))}
    bad, rows = 0, []
    for name, F0, F1 in bl:
        hp, jp = H / f"{name}.html", H / f"{name}.js"
        if not (hp.exists() and jp.exists()): continue
        html, js = hp.read_text(), jp.read_text()
        for m in re.finditer(r'wordsIn\("#([\w-]+)", \[([\d., ]+)\]', js):
            eid, ts = m.group(1), [float(x) for x in m.group(2).split(",") if x.strip()]
            e = re.search(r'id="%s"[^>]*>(.*?)</div>' % re.escape(eid), html, re.S)
            if not e: continue
            spans = [re.sub(r"<[^>]+>", "", s) for s in re.findall(r"<span[^>]*>(.*?)</span>", e.group(1), re.S)]
            spans = [s for s in spans if s.strip()]
            for w, t in zip(spans, ts):
                if not (F0 - 0.05 <= t <= F1): continue
                if any(order[o[0]] > order[name] and o[1] <= t <= o[2] for o in bl): continue  # covered
                pool = cap_words(t - 1.6, t + 1.6)
                for part in w.split():
                    n = norm(part)
                    if len(n) < 2 and not n.isdigit(): continue
                    if not match(n, pool):
                        bad += 1
                        rows.append(f"| F{t:.2f} | {name}/{eid} | {part} | {' '.join(pool)[:110]} |")
    return bad, rows


if __name__ == "__main__":
    bad, rows = main()
    print(f"söz-yazı bulgu {bad}")
    for r in rows: print(" ", r)
    sys.exit(1 if bad else 0)
