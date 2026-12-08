"""v6 B: speed up speechless stretches 1.1x (picture + sound) after the full render.
gaps = final-audio silences (silencedetect -40 dB, >= 0.8 s) minus every transcript word padded by 0.15 s, each side trimmed 0.15 s,
only where output time >= 13.7 s (teaser + sales scene untouched). Joins get 5 ms fades on both sides (10 ms crossfade-equivalent).
usage: hizlandir.py IN_1x.mp4 OUT.mp4  -> also writes hizlandir.json (table + speech-segment correlation check)"""
import subprocess, json, re, sys
from pathlib import Path
import numpy as np
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
FIN = E5 / "AlperBoraCom3-final-sansurlu.mp4"
IN, OUTP = Path(sys.argv[1]), Path(sys.argv[2])
LEAD, PAD, RATE, MINGAP, T0 = 7.5, 0.15, 1.1, 0.8, 13.7
fr = lambda t: round(t * 30) / 30
# (1) assistant-only (Radar TTS) stretches, founder decision 2026-12-07; F seconds, edges measured on the 50 ms RMS envelope:
#     o1: Alper "...başla." ends 33.90 (dip -39 dB) -> start 34.62 (dip -37); Alper "Gördüğünüz" starts 48.00 -> end 47.85
#     o2: Alper "...konuşalım." ends ~576.0, silence 576.60-577.08 -> start 576.62; Alper "Hangi ürünü satalım?" 601.40-602.35
#         is kept at 1.0x with 0.15 s margins (601.25-602.50); Alper "İşte" starts 630.35 -> end 630.20
TTS_F = [(34.62, 47.85), (576.62, 601.25), (602.50, 630.20)]
# (2) real speechless gaps (silencedetect -40 dB, >= 0.8 s) shrunk 0.15 s per side
err = subprocess.run([FF, "-nostdin", "-i", str(FIN), "-vn", "-af", "silencedetect=n=-40dB:d=%.2f" % MINGAP, "-f", "null", "-"], capture_output=True, text=True, env={"LC_ALL": "C"}).stderr
st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
SIL_F = [(a + PAD, b - PAD) for a, b in zip(st, en) if b - a >= MINGAP]
gaps = []
for (a, b), kind in [(g, "tts") for g in TTS_F] + [(g, "sessiz") for g in SIL_F]:
    x, y = fr(a + LEAD), fr(b + LEAD)
    if x >= T0 and y - x >= 0.5: gaps.append((x, y, kind))
gaps.sort()
dur = float(subprocess.run([FF.replace("ffmpeg", "ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(IN)], capture_output=True, text=True).stdout)
segs, t = [], 0.0
for a, b, _k in gaps:
    if a > t: segs.append((t, a, 1.0))
    segs.append((a, b, RATE)); t = b
if t < dur: segs.append((t, dur, 1.0))
fc, cat = [], []
for i, (a, b, r) in enumerate(segs):
    vp = "setpts=(PTS-STARTPTS)/%.3f" % r if r != 1 else "setpts=PTS-STARTPTS"
    fc.append(f"[0:v]trim=start={a:.4f}:end={b:.4f},{vp}[v{i}]")
    d = (b - a) / r
    # atempo output length drifts a few ms per segment -> pad/trim every segment to exactly (b-a)/r so picture and sound stay locked
    af = f"[0:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS" + (f",atempo={r}" if r != 1 else "") + f",apad,atrim=duration={d:.6f},asetpts=PTS-STARTPTS"
    af += f",afade=t=in:d=0.005,afade=t=out:st={max(0, d - 0.005):.4f}:d=0.005[a{i}]"
    fc.append(af); cat.append(f"[v{i}][a{i}]")
fc.append("".join(cat) + f"concat=n={len(segs)}:v=1:a=1[cv][ca]")
fc.append("[cv]fps=30[vo]")
(OUTP.parent / "hizlandir.filter").write_text(";\n".join(fc))
subprocess.run([FF, "-nostdin", "-v", "error", "-stats", "-y", "-i", str(IN), "-filter_complex_script", str(OUTP.parent / "hizlandir.filter"),
                "-map", "[vo]", "-map", "[ca]", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", str(OUTP)], check=True)
# speech segments must be untouched: correlate output vs 1x input audio on every 1.0x segment >= 1 s
SR = 48000
dec = lambda p: np.frombuffer(subprocess.run([FF, "-nostdin", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
ai, ao = dec(IN), dec(OUTP)
pos, cors = 0.0, []
for a, b, r in segs:
    d = (b - a) / r
    if r == 1 and d >= 1.0:
        x = ai[int((a + 0.02) * SR):int((b - 0.02) * SR)]; y = ao[int((pos + 0.02) * SR):int((pos + 0.02) * SR) + len(x)]
        if len(y) == len(x) and x.std() > 1e-4: cors.append(float(np.corrcoef(x, y)[0, 1]))
    pos += d
# clicks: largest sample-to-sample jump within +-5 ms of each join vs. the 99.9th percentile of jumps elsewhere
dd = np.abs(np.diff(ao)); joins, pos2 = [], 0.0
for a, b, r in segs[:-1]:
    pos2 += (b - a) / r; joins.append(pos2)
jmax = [float(dd[max(0, int((j - 0.005) * SR)):int((j + 0.005) * SR)].max()) for j in joins]
ref = float(np.percentile(dd, 99.9))
saved = sum((b - a) * (1 - 1 / r) for a, b, r in segs)
R = {"gap_intervals": len(gaps), "gap_total_s": round(sum(b - a for a, b, _ in gaps), 2), "saved_s": round(saved, 2),
     "dur_in": round(dur, 3), "dur_out_expected": round(dur - saved, 3), "speech_segments_checked": len(cors),
     "joins": len(joins), "join_jump_max": round(max(jmax), 4) if jmax else None, "jump_p999_whole": round(ref, 4), "speech_corr_min": round(min(cors), 5) if cors else None, "speech_corr_median": round(float(np.median(cors)), 5) if cors else None,
     "gaps_out1x": [(round(a, 3), round(b, 3), k) for a, b, k in gaps]}
print(json.dumps({k: v for k, v in R.items() if k != "gaps_out1x"}))
(E5 / "arastirma/hf/v6/hizlandir.json").write_text(json.dumps(R, indent=1))
