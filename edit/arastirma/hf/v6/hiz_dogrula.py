"""check a sped-up v6 file against the 1x file: every 1.0x segment (from hizlandir.json) must match the 1x audio with ~0 lag;
also the A/V stream durations. usage: hiz_dogrula.py IN_1x.mp4 OUT.mp4"""
import subprocess, json, sys
from pathlib import Path
import numpy as np
FF = __import__("os").environ.get("FF", "ffmpeg")
H = Path(__file__).resolve().parent
J = json.loads((H / "hizlandir.json").read_text())
IN, OUT = sys.argv[1], sys.argv[2]
SR = 16000
dec = lambda p, ss, t: np.frombuffer(subprocess.run([FF, "-nostdin", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{t:.3f}", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
gaps = J["gaps_out1x"]; segs, t = [], 0.0
for a, b, k in gaps:
    if a > t: segs.append((t, a, 1.0))
    segs.append((a, b, 1.1)); t = b
segs.append((t, J["dur_in"], 1.0))
rows, pos = [], 0.0
for a, b, r in segs:
    d = (b - a) / r
    if r == 1.0 and b - a > 3:
        probes = [a + 1, (a + b) / 2, b - 2.5]
        for p in probes:
            x = dec(IN, p, 1.5); y = dec(OUT, pos + (p - a) - 0.2, 1.9)
            c = np.correlate(y, x, "valid"); k = int(np.argmax(c))
            cor = float(c[k] / np.sqrt((x ** 2).sum() * (y[k:k + len(x)] ** 2).sum() + 1e-12))
            rows.append((round(p, 2), round(k / SR - 0.2, 4), round(cor, 5)))
    pos += d
pr = lambda s: subprocess.run([FF.replace("ffmpeg", "ffprobe"), "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout.strip()
R = {"probes": len(rows), "max_abs_lag_s": max(abs(r[1]) for r in rows), "min_corr": min(r[2] for r in rows), "rows": rows, "v_dur": pr("v:0"), "a_dur": pr("a:0")}
print(json.dumps(R))
(H / "hiz_dogrula.json").write_text(json.dumps(R, indent=1))
