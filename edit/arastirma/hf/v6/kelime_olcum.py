"""v7: every wordsIn() light-up vs whisper word start measured on the FINAL audio (mlx whisper-large-v3-turbo, word_timestamps).
usage: kelime_olcum.py BLOCK WHISPER.json [--fix]  -> prints table, writes kelime_olcum_BLOCK.tsv; --fix snaps times to the measured start"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
blk, wj = sys.argv[1], sys.argv[2]; fix = "--fix" in sys.argv
norm = lambda w: re.sub(r"[^a-zçğıöşü0-9]", "", w.replace("İ", "i").replace("I", "ı").lower())
W = [(norm(a), b) for a, b, c in json.load(open(wj))]
html = (H / f"{blk}.html").read_text(); js = (H / f"{blk}.js").read_text()
rows, out = [], js
for m in re.finditer(r'wordsIn\("#([A-Za-z0-9]+)", \[([0-9., ]+)\]', js):
    eid, ts = m.group(1), [float(x) for x in m.group(2).split(",")]
    em = re.search(r'id="' + eid + r'"[^>]*>(.*?)</div>', html, re.S)
    words = [re.sub("<[^>]+>", "", s) for s in re.findall(r"<span[^>]*>(.*?)</span>", em.group(1))]
    new = []
    for w, t in zip(words, ts):
        c = [(abs(b - t), b, a) for a, b in W if a == norm(w) and abs(b - t) < 1.2]
        if not c: c = [(abs(b - t), b, a) for a, b in W if (a.startswith(norm(w)[:4]) or norm(w).startswith(a[:4])) and abs(b - t) < 1.2]
        if c: d, b, a = min(c); rows.append((eid, w, t, b, round(t - b, 2))); new.append(b)
        else: rows.append((eid, w, t, None, None)); new.append(t)
    if fix: out = out.replace(m.group(0), f'wordsIn("#{eid}", [{", ".join(f"{x:.2f}" for x in new)}]', 1)
if fix: (H / f"{blk}.js").write_text(out)
bad = [r for r in rows if r[4] is None or abs(r[4]) > 0.1]
(H / f"kelime_olcum_{blk}.tsv").write_text("öğe\tkelime\tyanış_F\tkonuşma_F\tsapma_s\n" + "".join("\t".join(str(x) for x in r) + "\n" for r in rows))
print(blk, "kelime", len(rows), "sapma>0.1 ya da eşleşmeyen", len(bad), "max", max(abs(r[4]) for r in rows if r[4] is not None))
for r in bad: print("  ", r)
