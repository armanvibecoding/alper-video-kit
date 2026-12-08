"""OCR gate at 2 fps on the whole v6 video (+ break test) and contact sheets."""
import subprocess, re, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
OUT = E5 / "AlperBoraCom3-v6-hf.mp4"
S = (Path(__import__("os").environ.get("TMPDIR", "/tmp")) / "v6ocr"); shutil.rmtree(S, ignore_errors=True); S.mkdir()
subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(OUT), "-vf", "fps=2", "-q:v", "3", str(S / "f_%05d.jpg")], check=True)
files = sorted(S.glob("f_*.jpg"))
BREAK = __import__("os").environ.get("OCR_BREAK", "")  # kırma testi karesi: metin içeren herhangi bir jpg
pat = re.compile(r"pel[üu][sş]|stres|bulldozer", re.I)
hits = []; lines = 0
for i in range(0, len(files), 150):
    o = subprocess.run([str(E5 / "ocrbin"), *map(str, files[i:i + 150])], capture_output=True, text=True).stdout
    for ln in o.splitlines():
        lines += 1
        if pat.search(ln):
            m = re.search(r"f_(\d+)", ln); t = (int(m.group(1)) - 1) / 2 if m else -1
            hits.append((t, ln[:160]))
bo = subprocess.run([str(E5 / "ocrbin"), BREAK], capture_output=True, text=True).stdout
# v6: the winner may be named in the orb2 reveal (F604.66+ = output 612.2+); never in the teaser/hook (a1 = output 0-13.7 s)
tz = [h for h in hits if 0 <= h[0] < 13.7]; early = [h for h in hits if 13.7 <= h[0] < 612.0]
print("ocr frames", len(files), "lines", lines, "hits_all", len(hits), "teaser_hits", len(tz), "hits_before_reveal", len(early), "break_test_hits", len(pat.findall(bo)))
for h in (tz + early)[:12]: print("  HIT", h)
# 1 fps contact sheet of the whole video
C = S / "c1"; C.mkdir()
subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(OUT), "-vf", "fps=1,scale=192:108", str(C / "c_%04d.png")], check=True)
th = sorted(C.glob("c_*.png")); cols = 20; rows = (len(th) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 192, rows * 122), (20, 20, 20)); d = ImageDraw.Draw(sheet)
for i, p in enumerate(th):
    x, y = (i % cols) * 192, (i // cols) * 122
    sheet.paste(Image.open(p), (x, y + 14)); d.text((x + 3, y + 1), f"{i}s", fill=(230, 230, 230))
sheet.save(E5 / "arastirma/hf/v6-kontak.jpg", quality=82)
print("kontak", sheet.size)
# per-block start sheets: 8 frames from start-0.5s through +2.8s, output time = F + 7.5
blocks = [l.split() for l in (E5 / "arastirma/hf/v6/bloklar.tsv").read_text().split("\n") if l.strip()]
outdir = E5 / "arastirma/hf/v6-blok-kontak"; outdir.mkdir(exist_ok=True)
for n, fs, fe in blocks:
    t0 = int(fs) / 30 + 7.5
    if True:
        dur = (int(fe) - int(fs)) / 30
        ts = [t0 - 0.4 + k * (dur + 0.8) / 7 for k in range(8)]
    ims = []
    for t in ts:
        r = subprocess.run([FF, "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(OUT), "-frames:v", "1", "-vf", "scale=480:270", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        p = S / f"{n}_{t:.2f}.png"; p.write_bytes(r); ims.append((t, Image.open(p)))
    sh = Image.new("RGB", (4 * 480, 2 * 290), (20, 20, 20)); d = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(ims):
        x, y = (i % 4) * 480, (i // 4) * 290
        sh.paste(im, (x, y + 20)); d.text((x + 4, y + 3), f"{n} out {t:.2f}s", fill=(230, 230, 230))
    sh.save(outdir / f"{n}.jpg", quality=85)
print("blok kontak", outdir)
