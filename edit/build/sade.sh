set -e
FF="$HOME/Library/Application Support/OmniVoice/media_tools/ffbin-df95abcb0ce6/darwin_arm64/ffmpeg"
python3 assemble.py
"$FF" -hide_banner -nostats -y -f f32le -ar 48000 -ac 2 -i speech.f32 -af "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=disabled" -ar 48000 -c:a pcm_s16le audio_sade.wav
python3 - <<'P'
import json
S="/Users/armanmac/Documents/alper-lead-ekibi/video-inceleme-2026-12-06/AlperBoraCom3.mov"
segs=json.load(open('segs.json'))
open('list_sade.txt','w').write(''.join(f"file '{S}'\ninpoint {a:.4f}\noutpoint {b:.4f}\n" for a,b in segs))
P
"$FF" -hide_banner -nostats -y -f concat -safe 0 -i list_sade.txt -i audio_sade.wav -map 0:v -map 1:a -r 30 -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ../AlperBoraCom3-sade-v5.mp4
echo BITTI
