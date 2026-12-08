"""v7: word-locked events that are not wordsIn() (icons, swaps, strikes, counters) vs the measured whisper word start."""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
S = sys.argv[1]
norm = lambda w: re.sub(r"[^a-zçğıöşü0-9]", "", w.replace("İ", "i").replace("I", "ı").lower())
EV = {"x1": [("göz ikonu", "lightIc(\"#xe1\", ", "izlersek"), ("kalp ikonu", "lightIc(\"#xe2\", ", "etkileşim"), ("satış etiketi", "tl.to(\"#xff2 .xtag, #xff3 .xtag\", { opacity: 1, duration: 0.2, stagger: 0.25 }, L(", "satışı"),
    ("nişangâh", "tl.fromTo(\"#xhx\", { scale: 1.7, rotation: -40, opacity: 0, transformOrigin: \"50% 50%\" }, { scale: 1, rotation: 0, opacity: 1, duration: 0.5, ease: \"expo.out\" }, L(", "avcı"),
    ("uzaktan", "swap([\"#xiw1\", \"#xiw2\", \"#xiw3\"], [", "uzaktan"), ("kablo çizgisi", "tl.to(\"#xicab\", { strokeDashoffset: 0, duration: 0.6, ease: \"power2.inOut\" }, L(", "kabloyla"),
    ("niş kartı", "tl.to(\"#xjn\", { opacity: 1, duration: 0.25 }, L(", "nişe"), ("niş çizgisi", "tl.to(\"#xjstrike\", { scaleX: 1, duration: 0.3, ease: \"power3.out\" }, L(", "öğretmiyorum"),
    ("Shopify", "tl.fromTo(\"#xk4\", { opacity: 0.15, scale: 0.92, transformOrigin: \"0% 80%\" }, { opacity: 1, scale: 1, duration: 0.35, ease: \"back.out(1.8)\", immediateRender: false }, L(", "shopify"),
    ("izle ikonu", "lightIc(\"#xl1\", ", "izliyor"), ("link ikonu", "lightIc(\"#xl2\", ", "linkini"), ("kalp ikonu 2", "lightIc(\"#xl3\", ", "beğeni"),
    ("etiket yapışır", "tl.fromTo(\"#xmtag\", { scale: 1 }, { scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: \"power2.out\", immediateRender: false }, L(", "etiketliyor"),
    ("kaydet çarpı", "[[0, ", "kaydetme"), ("link ikonu 3", "lightIc(\"#xn4\", ", "bağlantıyı"), ("beğeni ikonu", "lightIc(\"#xn5\", ", "beğeni"), ("sadece", "swap([\"#xnw1\", \"#xnw2\"], [106.04, ", "sadece")],
    "b01": [("0 sayaç çipleri", "x: 0, duration: 0.5, ease: \"back.out(1.5)\" }, L(", "sıfır"), ("parmak uzanır", "tl.fromTo(\"#s3pt\", { y: -200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: \"power2.out\" }, L(", "telefona"),
    ("yasak damgası", "tl.fromTo(\"#s3ring\", { strokeDashoffset: 1232 }, { strokeDashoffset: 0, duration: 0.32, ease: \"power3.out\" }, L(", "dokunmayacağım"), ("radar yakalar", "tl.to(\"#s4hit\", { opacity: 1, duration: 0.15 }, L(", "radar"),
    ("nedenleriyle", "tl.fromTo(\"#s4n\", { color: \"#f5f5f4\" }, { color: \"#f4845d\", duration: 0.25, immediateRender: false }, L(", "nedenleriyle")]}
rows = []
for blk, wj in [("x1", "w_x1"), ("b01", "w_b01")]:
    js = (H / f"{blk}.js").read_text(); W = [(norm(a), b) for a, b, c in json.load(open(f"{S}/{wj}.json"))]
    for name, key, word in EV[blk]:
        i = js.rindex(key) + len(key); t = float(re.match(r"\s*([0-9.]+)", js[i:]).group(1))
        b = min((abs(bb - t), bb) for a, bb in W if a == norm(word))[1]
        rows.append((blk, name, word, t, b, round(t - b, 2)))
for r in rows: print("\t".join(str(x) for x in r))
print("max |sapma|", max(abs(r[5]) for r in rows))
(H / "olay_olcum.tsv").write_text("blok\tolay\tkelime\tolay_F\tkonuşma_F\tsapma_s\n" + "".join("\t".join(str(x) for x in r) + "\n" for r in rows))
