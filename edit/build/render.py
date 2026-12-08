import json,subprocess,sys,os
FF="/Users/armanmac/Library/Application Support/OmniVoice/media_tools/ffbin-df95abcb0ce6/darwin_arm64/ffmpeg"
ver=sys.argv[1]
args=json.load(open("ovargs.json"))
dur=json.load(open("meta.json"))["OUT_DUR"]
cmd=[FF,"-hide_banner","-y","-f","concat","-safe","0","-i","list.txt"]+args+["-filter_complex_script","graph.txt","-map","[v]","-an","-t",f"{dur:.3f}","-r","30","-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",f"video_{ver}.mp4"]
r=subprocess.run(cmd,capture_output=True,text=True)
open(f"render_{ver}.log","w").write(r.stderr[-3000:])
print("video rc",r.returncode)
