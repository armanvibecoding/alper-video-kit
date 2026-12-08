"""v6 single-encode assembly: a1 (411 fr) + final from frame 186, block renders overlaid frame-exact.
usage: birlestir_video.py [out.mp4] [max_frames]"""
import subprocess, sys
from pathlib import Path
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
blocks = [l.split() for l in (E5 / "arastirma/hf/v6/bloklar.tsv").read_text().split("\n") if l.strip()]
OUTF = sys.argv[1] if len(sys.argv) > 1 else str(E5 / "v6-parca/video-sessiz.mp4")
MAXF = int(sys.argv[2]) if len(sys.argv) > 2 else 0
A1N = 411
blocks.sort(key=lambda x: int(x[1]))
if MAXF: blocks = [x for x in blocks if A1N + int(x[1]) - 186 < MAXF]
inp = ["-i", str(E5 / "AlperBoraCom3-final-sansurlu.mp4"), "-i", str(E5 / "v6-parca/a1.mp4")]
fc = ["[0:v]trim=start_frame=186,setpts=PTS-STARTPTS,format=yuv420p[b0]"]
last = "b0"
for i, (n, fs, fe) in enumerate(blocks):
    inp += ["-i", str(E5 / f"v6-parca/{n}.mp4")]
    k = i + 2
    off = (int(fs) - 186) / 30
    fc.append(f"[{k}:v]format=yuv420p,setpts=PTS-STARTPTS+{off:.6f}/TB[o{i}]")
    fc.append(f"[{last}][o{i}]overlay=0:0:eof_action=pass:eval=init[b{i+1}]")
    last = f"b{i+1}"
fc.append("[1:v]trim=end_frame=411,setpts=PTS-STARTPTS,format=yuv420p[t]")
fc.append(f"[t][{last}]concat=n=2:v=1:a=0" + (f",trim=end_frame={MAXF}" if MAXF else "") + "[v]")
cmd = [FF, "-nostdin", "-v", "error", "-stats", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-r", "30",
       "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
       OUTF]
subprocess.run(cmd, check=True)
