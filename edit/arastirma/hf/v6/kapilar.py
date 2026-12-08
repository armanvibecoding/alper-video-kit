"""v6 gates: duration, blackdetect, balloon sharpness, seam alignment, per-block speech correlation."""
import subprocess, json, re
from pathlib import Path
import numpy as np
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
FP = FF.replace("ffmpeg", "ffprobe")
import os; OUT = Path(os.environ.get("V6OUT", E5 / "v6-parca/AlperBoraCom3-v6-1x.mp4")); FIN = E5 / "AlperBoraCom3-final-sansurlu.mp4"
SR = 48000; LEAD = 411 - 186  # output frame = final frame + 225 (output = F + 7.5 s)
R = {}
def probe(p):
    return json.loads(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration:stream=codec_type,nb_frames,duration", "-of", "json", str(p)], capture_output=True, text=True).stdout)
po, pf = probe(OUT), probe(FIN)
R["duration_out"] = float(po["format"]["duration"]); R["duration_final"] = float(pf["format"]["duration"])
R["duration_diff_minus_teaser"] = round(R["duration_out"] - R["duration_final"] - 7.5, 4)
bd = subprocess.run([FF, "-nostdin", "-v", "info", "-i", str(OUT), "-vf", "blackdetect=d=0.1:pix_th=0.06", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
R["blackdetect"] = len(re.findall(r"black_start", bd))
def crop_frames(p, x=1182, y=27, w=240, h=240):
    raw = subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(p), "-vf", f"crop={w}:{h}:{x}:{y},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)
co, cf = crop_frames(OUT), crop_frames(FIN)
yy, xx = np.mgrid[0:240, 0:240]; m = ((yy - 120) ** 2 + (xx - 120) ** 2) < 110 ** 2
def lap(a):
    a = a.astype(np.float32); l = -4 * a[1:-1, 1:-1] + a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:]
    return float(l[m[1:-1, 1:-1]].var())
so = np.array([lap(f) for f in co]); sf = np.array([lap(f) for f in cf])
bad = []
for i, s in enumerate(so):
    k = i - LEAD
    ref = sf[k] if 186 <= k < len(sf) else np.median(so[:411])
    if s < 0.6 * ref: bad.append(i)
R["frames_out"] = int(len(co)); R["balloon_bad_frames"] = len(bad); R["balloon_bad_list"] = bad[:20]
# seams: align balloon crop of output frames around each block edge against final frames
blocks = [l.split() for l in (E5 / "arastirma/hf/v6/bloklar.tsv").read_text().split("\n") if l.strip()]
seam = []
for n, fs, fe in blocks:
    for edge in (int(fs), int(fe)):
        for k in range(max(186, edge - 3), min(len(cf) - 1, edge + 4)):
            o = co[k + LEAD].astype(np.float32)
            d = {s: float(np.abs(o - cf[k + s].astype(np.float32))[m].mean()) for s in (-1, 0, 1) if 0 <= k + s < len(cf)}
            ok = d[0] <= min(d.values()) + 0.05 and d[0] < 3.0
            if not ok: seam.append((n, k, {s: round(v, 2) for s, v in d.items()}))
R["seam_checked_frames"] = sum(len(range(max(186, int(e) - 3), int(e) + 4)) for _, a, b in blocks for e in (a, b))
R["seam_fail"] = seam[:10]; R["seam_fail_n"] = len(seam)
# audio
def dec(p):
    return np.frombuffer(subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).reshape(-1, 2)
ao, af = dec(OUT), dec(FIN)
OFF = 360000
corr = {}
for n, fs, fe in blocks:
    a, b = int(int(fs) / 30 * SR), int(int(fe) / 30 * SR)
    x = ao[a + OFF:b + OFF].ravel(); y = af[a:b].ravel()
    corr[n] = round(float(np.corrcoef(x, y)[0, 1]), 5)
x = ao[OFF:OFF + len(af)]; L = min(len(x), len(af))
corr["whole_final_part"] = round(float(np.corrcoef(x[:L].ravel(), af[:L].ravel())[0, 1]), 5)
R["speech_corr"] = corr
lu = subprocess.run([FF, "-nostdin", "-v", "info", "-i", str(OUT), "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
lf = subprocess.run([FF, "-nostdin", "-v", "info", "-i", str(FIN), "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
R["lufs_out"] = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", lu)[-1]); R["lufs_final"] = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", lf)[-1])
print(json.dumps(R, ensure_ascii=False, indent=1))
(E5 / "arastirma/hf/v6/kapilar.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
