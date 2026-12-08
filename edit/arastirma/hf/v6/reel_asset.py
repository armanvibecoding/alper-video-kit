"""v8 real reel footage for device screens: crops the phone screen of the program recording (final video,
x 96..396, y 190..890) from reel-only moments (search-screen moments avoided, checked on a 1 fps sheet F40-128)
and writes 352x752 silent clips to hf/assets/v7/. Each asset is a concat of real reel segments (cuts = swipes)."""
import subprocess
from pathlib import Path
E5 = Path(__file__).resolve().parents[3]
FF = __import__("os").environ.get("FF", "ffmpeg")
SRC = E5 / "AlperBoraCom3-final-sansurlu.mp4"
OUT = E5 / "hf/assets/v7"; OUT.mkdir(parents=True, exist_ok=True)
# reel-only source ranges (final seconds): parking 51.6-58.5, baby bath 59.4-66, dog dryer/wrap 78.2-86.8,
# labradors 92.2-96.5, firework puppy + woman 104.1-108, pink umbrella 109.9-111.9 and 113.0-115.9, crying baby 116.0-123.9
A = {
    "f1": [(51.6, 4.5), (59.4, 4.6)],
    "f2": [(78.2, 4.6), (92.2, 4.3), (104.2, 1.2)],
    "f3": [(116.0, 4.0), (110.4, 1.6), (113.0, 2.9)],
    "f4": [(62.0, 3.6), (82.6, 3.6), (106.0, 1.9)],
    "t1": [(52.4, 3.2), (56.0, 2.6), (120.0, 1.6)], "t2": [(60.2, 5.6), (121.0, 1.6)], "t3": [(78.3, 5.6), (114.0, 1.6)],
    "t4": [(83.2, 3.5), (90.0, 2.0), (118.0, 1.6)], "t5": [(92.3, 4.1), (100.7, 0.7), (104.2, 0.9), (57.0, 1.5)],
    "t6": [(104.2, 3.7), (110.4, 1.6), (79.0, 2.0)], "t7": [(113.0, 2.9), (64.0, 2.7), (119.0, 1.6)], "t8": [(117.0, 5.6), (53.0, 1.6)],
}
# search-screen runs (IG search with green buttons, measured at 10 fps on the same crop, F50-125); no segment may touch one
SEARCH = [(67.0, 70.7), (73.2, 76.2), (87.1, 89.8), (97.2, 100.5), (101.6, 104.0), (109.4, 110.2), (112.2, 112.4), (124.1, 124.9)]
for name, segs in A.items():
    for ss, du in segs:
        bad = [r for r in SEARCH if ss < r[1] + 0.15 and ss + du > r[0] - 0.15]
        assert not bad, (name, ss, du, bad)
for name, segs in A.items():
    ins, fl = [], []
    for i, (ss, du) in enumerate(segs):
        ins += ["-ss", str(ss), "-t", str(du), "-i", str(SRC)]
        fl.append(f"[{i}:v]crop=300:700:96:190,scale=352:-2,crop=352:752:0:(ih-752)/2,setsar=1,fps=30,format=yuv420p[v{i}]")
    fl.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[o]")
    subprocess.run([FF, "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[o]", "-an", "-c:v", "libx264", "-crf", "16", "-g", "15", "-pix_fmt", "yuv420p", str(OUT / f"{name}.mp4")], check=True)
    print(name, round(sum(d for _, d in segs), 2))
