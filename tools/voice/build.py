import sys, os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from scripts import S
voice, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
def chime(sr):
    out=[]
    for f,d in ((659.25,.55),(523.25,.85)):
        t=np.arange(int(sr*d))/sr
        tone=(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)+.12*np.sin(2*np.pi*3*f*t))*np.exp(-t*4.2)
        tone[:int(sr*.005)]*=np.linspace(0,1,int(sr*.005))
        out.append(tone)
    c=np.concatenate(out); return .35*c/np.abs(c).max()
for name, text in S.items():
    a, sr = k.create(text, voice=voice, speed=0.97, lang="en-us")
    a = a/np.abs(a).max()*0.89
    full = np.concatenate([np.zeros(int(sr*.15)), chime(sr), np.zeros(int(sr*.35)), a, np.zeros(int(sr*.4))]).astype(np.float32)
    wav=f"{outdir}/{name}.wav"; sf.write(wav, full, sr)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",wav,"-af","highpass=f=90","-ac","1","-ar","44100","-b:a","96k",f"{outdir}/{name}.mp3"],check=True)
    os.remove(wav)
    print(f"{name}: {len(full)/sr:.1f}s {os.path.getsize(f'{outdir}/{name}.mp3')//1024}KB")
