import json,subprocess,sys,re
FF="/Users/armanmac/Library/Application Support/OmniVoice/media_tools/ffbin-df95abcb0ce6/darwin_arm64/ffmpeg"
ver=sys.argv[1]
dur=json.load(open("meta.json"))["OUT_DUR"]
g=10**(-16.2/20)
pre=f"[1:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={g:.5f},afade=t=in:st=0:d=3,afade=t=out:st={dur-4:.3f}:d=4[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[mx]"
def run(extra,out=None):
    c=[FF,"-hide_banner","-nostats","-y","-i","speech.wav","-i","musik_ham.wav","-filter_complex",pre+extra,"-map","[o]" if out else "[mx]"]
    return c
# pass 1
c=[FF,"-hide_banner","-nostats","-y","-i","speech.wav","-i","musik_ham.wav","-filter_complex",pre+";[mx]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[o]","-map","[o]","-f","null","-"]
r=subprocess.run(c,capture_output=True,text=True)
j=json.loads(re.search(r"\{[^{}]*\}",r.stderr[r.stderr.rindex('"input_i"')-30:],re.S).group(0))
print(j)
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
c=[FF,"-hide_banner","-nostats","-y","-i","speech.wav","-i","musik_ham.wav","-filter_complex",pre+f";[mx]{ln},alimiter=limit=0.89:level=disabled[o]","-map","[o]","-ar","48000","-c:a","pcm_s16le",f"audio_{ver}.wav"]
r=subprocess.run(c,capture_output=True,text=True);print("rc",r.returncode,r.stderr[-300:])
r=subprocess.run([FF,"-hide_banner","-nostats","-i",f"audio_{ver}.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True)
print(r.stderr[-700:])
