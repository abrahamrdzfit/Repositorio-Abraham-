import numpy as np, subprocess, sys, json
SR=48000
def wr(path,x):
    x=np.clip(x,-1,1); subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-',path],input=x.astype(np.float32).tobytes(),check=True)
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); s=0.
    from scipy.signal import lfilter
    return lfilter([a],[1,-(1-a)],x)
rng=np.random.default_rng(7)
def music(T):
    n=int(T*SR); t=np.arange(n)/SR; out=np.zeros(n)
    bpm=100; beat=60/bpm; bar=beat*4
    chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
    f=lambda m:440*2**((m-69)/12)
    for i in range(int(T/bar)+1):
        a=int(i*bar*SR); b=min(n,int((i+1)*bar*SR))
        if a>=n: break
        tt=np.arange(b-a)/SR
        env=np.minimum(1,tt/0.4)*np.minimum(1,(bar-tt)/0.3)
        for m in chords[i%4]:
            out[a:b]+=0.05*env*(np.sin(2*np.pi*f(m)*tt)+0.3*np.sin(2*np.pi*2*f(m)*tt))
        out[a:b]+=0.09*env*np.sin(2*np.pi*f(chords[i%4][0]-24)*tt)
    # pluck arpegio en corcheas
    for k in range(int(T/(beat/2))):
        a=int(k*beat/2*SR); L=int(0.35*SR); 
        if a+L>n: break
        ch=chords[int(k*beat/2/bar)%4]; m=ch[k%3]+12
        tt=np.arange(L)/SR
        out[a:a+L]+=0.035*np.exp(-tt*9)*np.sin(2*np.pi*f(m)*tt)
    # kick suave + hat
    for k in range(int(T/beat)):
        a=int(k*beat*SR); L=int(0.25*SR)
        if a+L>n: break
        tt=np.arange(L)/SR
        out[a:a+L]+=0.22*np.exp(-tt*18)*np.sin(2*np.pi*(50+70*np.exp(-tt*30))*tt)
        h=a+int(beat/2*SR); Lh=int(0.05*SR)
        if h+Lh<n: out[h:h+Lh]+=0.025*np.exp(-np.arange(Lh)/SR*80)*np.diff(np.r_[0,rng.standard_normal(Lh)])
    return out
def whoosh(L=0.5):
    n=int(L*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)
    from scipy.signal import butter, sosfilt
    y=np.zeros(n)
    for j in range(0,n,1024):
        fc=300+3500*(j/n); sos=butter(2,[fc*0.6,fc*1.4],'band',fs=SR,output='sos'); y[j:j+1024]=sosfilt(sos,x[j:j+1024])
    return 0.5*y*np.sin(np.pi*tt/L)**2
def pop():
    L=int(0.09*SR); tt=np.arange(L)/SR
    return 0.28*np.exp(-tt*45)*np.sin(2*np.pi*(900-400*tt/0.09)*tt)
def hit():
    L=int(1.6*SR); tt=np.arange(L)/SR
    return 0.3*np.exp(-tt*3)*(np.sin(2*np.pi*110*tt)+0.5*np.sin(2*np.pi*220*tt)+0.25*np.sin(2*np.pi*330*tt))
v,T,wh,pops,endt=sys.argv[1],float(sys.argv[2]),json.loads(sys.argv[3]),json.loads(sys.argv[4]),float(sys.argv[5])
CUTS=sorted(json.loads(sys.argv[6])) if len(sys.argv)>6 else []
def to_out(t):
    d=0
    for a,b in CUTS:
        if t>=b: d+=b-a
        elif t>a: d+=t-a
    return t-d
T=T-sum(b-a for a,b in CUTS); wh=[to_out(x) for x in wh]; pops=[to_out(x) for x in pops]; endt=to_out(endt)
voice=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{v}.mp4','-af','highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=9','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
if CUTS:
    xf=int(0.012*SR); segs=[]; prev=0.
    for a,b in CUTS+[[len(voice)/SR,None]]:
        segs.append(voice[int(prev*SR):int(a*SR)].copy()); prev=b if b is not None else 0
    segs=[sg for sg in segs if len(sg)>xf*2]
    out=segs[0]
    for sg in segs[1:]:
        r=np.linspace(0,1,xf); out=np.concatenate([out[:-xf],out[-xf:]*(1-r)+sg[:xf]*r,sg[xf:]])
    voice=out
n=int(T*SR); vo=np.zeros(n); vo[:min(n,len(voice))]=voice[:n]
m=music(T); 
# música más presente en el cierre
g=np.full(n,0.32); e=int(endt*SR); g[e:]=np.linspace(0.32,0.85,min(n-e,int(.4*SR))).tolist()+[0.85]*max(0,n-e-int(.4*SR))
fade=np.ones(n); fl=int(0.7*SR); fade[-fl:]=np.linspace(1,0,fl)
mix=m*g*fade
fx=np.zeros(n)
def add(s,t):
    a=int(t*SR); b=min(n,a+len(s)); 
    if a<n: fx[a:b]+=s[:b-a]
for t in wh: add(whoosh(),max(0,t-0.25))
for t in pops: add(pop(),t)
add(hit(),endt+0.25)
L=vo+mix+fx*fade
st=np.stack([L,L],1)
pk=np.abs(st).max(); st=st/max(1,pk/0.95)
wr(f'audio_{v}.wav',st)
print(v,'ok peak',pk)
