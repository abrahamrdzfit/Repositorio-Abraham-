import sys
from faster_whisper import WhisperModel
m=WhisperModel("/tmp/claude-0/s/701278637209/scratchpad/wm/model",device="cpu",compute_type="int8")
for v in sys.argv[1:]:
    import numpy as np,subprocess
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",v,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language="es",word_timestamps=True)
    print("=====",v)
    with open(v+".words.txt","w") as f:
        for s in segs:
            print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}")
            for w in s.words: f.write(f"{w.start:.2f}\t{w.end:.2f}\t{w.word}\n")
