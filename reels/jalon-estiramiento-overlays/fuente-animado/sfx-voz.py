import json,numpy as np,wave
SR=48000;T=40.9;N=int(SR*T)
rng=np.random.default_rng(7)
def tt(d):return np.arange(int(SR*d))/SR
def lp(x,c):  # one-pole lowpass with per-sample coefficient array or scalar
    y=np.zeros_like(x);a=np.broadcast_to(c,x.shape);s=0.0
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def whoosh(d=0.45,lo=0.02,hi=0.35):
    t=tt(d);n=rng.standard_normal(len(t));c=lo+(hi-lo)*np.sin(np.pi*t/d)**2
    y=lp(n,c);y-=lp(y,0.01);env=np.sin(np.pi*t/d)**1.5;return y*env*0.9
def pop():
    t=tt(0.12);f=900*np.exp(-t*30)+350;ph=2*np.pi*np.cumsum(f)/SR;return np.sin(ph)*np.exp(-t*40)*0.8
def ding(f0=1568):
    t=tt(0.6);return (np.sin(2*np.pi*f0*t)+0.35*np.sin(2*np.pi*f0*2.01*t)+0.15*np.sin(2*np.pi*f0*3*t))*np.exp(-t*7)*0.35
def tick():
    t=tt(0.05);return np.sin(2*np.pi*2400*t)*np.exp(-t*120)*0.4+rng.standard_normal(len(t))*np.exp(-t*200)*0.15
def swipe(g=0.8):
    t=tt(0.3);n=rng.standard_normal(len(t));y=n-lp(n,0.35);c=0.05+0.6*t/0.3;y=lp(y,c);return y*np.sin(np.pi*t/0.3)*g
def rise():
    t=tt(0.6);f=300+700*(t/0.6)**1.5;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/0.6)*0.22
def warn():
    out=np.zeros(int(SR*0.32));
    for st in (0,0.16):
        t=tt(0.12);sq=np.sign(np.sin(2*np.pi*196*t));b=lp(sq,0.15)*np.exp(-t*12)*0.35;i=int(st*SR);out[i:i+len(b)]+=b
    return out
def cta():
    out=np.zeros(int(SR*1.2))
    for j,f in enumerate([1047,1319,1568,2093]):
        d=ding(f)*0.9;i=int(j*0.09*SR);out[i:i+len(d)]+=d
    return out
def cut():
    r=whoosh(0.7,0.01,0.5)[::-1].copy();t=tt(0.25);boom=np.sin(2*np.pi*55*t)*np.exp(-t*14)*0.9
    out=np.zeros(len(r)+len(boom));out[:len(r)]+=r*0.8;out[int(0.68*SR)-int(0.68*SR):]+=0;return np.concatenate([r*0.8,boom])
gen={'whoosh':lambda:whoosh(),'pop':pop,'ding':ding,'tick':tick,'swipe':swipe,'swipe_soft':lambda:swipe(0.45),'rise':rise,'warn':warn,'cta':cta,'cut':cut}
fx=np.zeros(N)
for t,k in json.load(open('events-voz.json')):
    s=gen[k]();i=int(t*SR)
    if k=='cut': i-=int(0.7*SR)   # riser lands on the cut
    if k=='whoosh': i-=int(0.1*SR)
    i=max(i,0);fx[i:i+len(s)]+=s[:N-i]
# beat 100 bpm
bpm=100;beat=60/bpm;mus=np.zeros(N)
def kick():t=tt(0.35);f=50+120*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():t=tt(0.06);n=rng.standard_normal(len(t));return (n-lp(n,0.6))*np.exp(-t*70)*0.25
def clap():t=tt(0.18);n=rng.standard_normal(len(t));y=lp(n-lp(n,0.08),0.5);return y*np.exp(-t*22)*0.45
bassnotes=[55,55,65.4,49]  # A A C G
K,H,C=kick(),hat(),clap()
nb=int(T/beat)+1
for b in range(nb):
    t0=b*beat;i=int(t0*SR)
    def add(x,ii):
        if ii<N: mus[ii:ii+len(x)]+=x[:N-ii]
    add(K*0.9,i)
    if b%4 in (1,3): add(C,i)
    add(H,int((t0+beat/2)*SR))
    f=bassnotes[(b//4)%4];t=tt(beat*0.9);bs=(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*2.5)*0.35;add(bs,i)
# pad chord drone for warmth
t=np.arange(N)/SR
for f in (220,261.6,329.6): mus+=0.03*np.sin(2*np.pi*f*t)*(0.6+0.4*np.sin(2*np.pi*0.1*t))
# duck music around fx, fade in/out
env=np.ones(N);fi=int(0.5*SR);fo=int(1.5*SR);env[:fi]=np.linspace(0,1,fi);env[-fo:]=np.linspace(1,0,fo)
w=wave.open('voice_clean.wav');vo=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)[:,0]/32767
v=np.zeros(N);v[:min(N,len(vo))]=vo[:N]
# sidechain duck music under voice
k=480;ve=np.sqrt(np.convolve(v**2,np.ones(k*10)/(k*10),'same'));duck=1-0.55*np.clip(ve/0.05,0,1)
mix=v*1.0+mus*0.22*env*duck+fx*0.5
mix/=max(1e-9,np.abs(mix).max())/0.89
st=np.stack([mix,mix],1)
with wave.open('audio-voz.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
