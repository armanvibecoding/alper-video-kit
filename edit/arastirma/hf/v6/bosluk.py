"""v6 coverage gate: for every second of the program (final F >= 6.2) is any of my layers on screen?
A layer is "on" when the output differs from the source frame (output = F + 7.5) in >= 3 grid cells (mean abs diff > 10),
balloon box and caption band excluded. Prints the longest run without a layer (target <= 15 s) and a 1 fps table."""
import subprocess, json, sys
from pathlib import Path
import numpy as np
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
import os; OUT = Path(os.environ.get("V6OUT", E5 / "v6-parca/AlperBoraCom3-v6-1x.mp4")); FIN = E5 / "AlperBoraCom3-final-sansurlu.mp4"
W, H = 192, 108
def frames(p, ss):
    raw = subprocess.run([FF, "-nostdin", "-v", "error", "-ss", str(ss), "-i", str(p), "-vf", f"fps=2,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
# break test: python3 bosluk.py kir  -> compares the source with itself, must report no layer at all
KIR = len(sys.argv) > 1 and sys.argv[1] == "kir"
fo, ff = (frames(FIN, 0), frames(FIN, 0)) if KIR else (frames(OUT, 7.5), frames(FIN, 0))
n = min(len(fo), len(ff))
mask = np.ones((H, W), bool); mask[:30, 115:146] = False; mask[93:, :] = False
on = []
for i in range(n):
    d = np.abs(fo[i] - ff[i]); d[~mask] = 0
    cells = d[:96, :].reshape(12, 8, 24, 8).mean(axis=(1, 3))
    on.append(int((cells > 10).sum() >= 3))
sec = {}
for i, v in enumerate(on):
    s = i // 2
    sec[s] = max(sec.get(s, 0), v)
S = [s for s in sorted(sec) if s >= 7]
best, cur, start, runs = 0, 0, None, []
for s in S:
    if sec[s] == 0:
        cur += 1; start = s if cur == 1 else start
        if cur > best: best, bs = cur, start
    else:
        if cur: runs.append((start, cur))
        cur = 0
if cur: runs.append((start, cur))
runs.sort(key=lambda r: -r[1])
R = {"seconds_checked": len(S), "seconds_with_layer": int(sum(sec[s] for s in S)), "longest_gap_s": best, "top_gaps_F_start_len": runs[:8]}
print(json.dumps(R))
if KIR: sys.exit(0)
tab = "\n".join(f"{s}\t{sec[s]}" for s in S)
(E5 / "arastirma/hf/v6/bosluk-1fps.tsv").write_text("F_saniye\tkatman\n" + tab + "\n")
(E5 / "arastirma/hf/v6/bosluk.json").write_text(json.dumps(R, indent=1))
