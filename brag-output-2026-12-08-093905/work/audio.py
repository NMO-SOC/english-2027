import numpy as np,wave
sr=44100;dur=30.5;bpm=120;beat=60/bpm
N=int(sr*dur);L=np.zeros(N);R=np.zeros(N)
rng=np.random.default_rng(7)
def add(sig,t0,pan=0.0,g=1.0):
    i=int(t0*sr);j=min(N,i+len(sig))
    if i>=N:return
    s=sig[:j-i]*g
    L[i:j]+=s*(1-max(0,pan));R[i:j]+=s*(1+min(0,pan))
def env(n,a=0.005,d=0.2):
    t=np.arange(n)/sr;return np.minimum(1,t/a)*np.exp(-t/d)
def kick():
    n=int(.28*sr);t=np.arange(n)/sr;f=110*np.exp(-t*18)+42
    return np.sin(2*np.pi*np.cumsum(f)/sr)*env(n,.002,.11)
def hat():
    n=int(.06*sr);x=rng.standard_normal(n);x=np.diff(x,prepend=0);return x*env(n,.001,.018)
def bass(f,length):
    n=int(length*sr);t=np.arange(n)/sr
    return (np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*env(n,.01,length*.9)
def pluck(f,length=.6):
    n=int(length*sr);t=np.arange(n)/sr
    s=np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t+.3)+.15*np.sin(6*np.pi*f*t)
    return s*env(n,.004,.22)
def pad(fs,length):
    n=int(length*sr);t=np.arange(n)/sr;s=0
    for f in fs: s=s+np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.003*t)
    e=np.minimum(1,t/.8)*np.minimum(1,(length-t)/.8);return s*e/len(fs)
def whoosh(length=.5,up=True):
    n=int(length*sr);x=rng.standard_normal(n)
    # simple moving-average lowpass sweeping via cumulative blend
    y=np.zeros(n);a=0
    for k in range(n):
        c=(k/n if up else 1-k/n);cut=.02+.35*c*c
        a+=cut*(x[k]-a);y[k]=a
    t=np.arange(n)/sr;e=np.sin(np.pi*np.clip(t/length,0,1))**2
    return y*e
def tick():
    n=int(.12*sr);t=np.arange(n)/sr
    return (np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*1980*t))*env(n,.001,.04)
# A minor: Am - F - C - G, bar = 4 beats = 2s
chords=[(110.0,[220,261.6,329.6]),(87.3,[174.6,220,261.6]),(130.8,[196,261.6,329.6]),(98.0,[196,246.9,293.7])]
arp_notes={0:[440,523.3,659.3,523.3],1:[349.2,440,523.3,440],2:[523.3,659.3,784,659.3],3:[392,493.9,587.3,493.9]}
nbeats=int(dur/beat)
for b in range(nbeats):
    t=b*beat;bar=b//4;ci=bar%4
    root,pf=chords[ci]
    if t>=1.0:  # drums enter at beat 2
        add(kick(),t,0,.75)
        add(hat(),t+beat/2,.25,.10)
    if b%4==0 and t<dur-1:add(pad(pf,2.0),t,0,.10)
    if t>=1.0:
        add(bass(root,beat*.9),t,0,.30)
        add(bass(root,beat*.45),t+beat*.5,0,.22) if b%2==1 else None
    if t>=3.0:
        for k in range(2):
            f=arp_notes[ci][(b*2+k)%4]
            add(pluck(f,.5),t+k*beat/2,(-.3 if k else .3),.10)
# one-shot fx on cuts (beat aligned) and lesson open
for c in [3.0,8.5,20.0,24.0,27.0]:
    w=whoosh(.5,True);add(w,c-.45,0,.10)
for tc in (9.5,12.5,15.0,21.5):add(tick(),tc,0,.12)
add(whoosh(.5,True),14.6,.2,.08)
for i in range(10):add(tick(),3.5+i*.13,.2,.025)
# soft end: fade
fade=np.minimum(1,(dur-np.arange(N)/sr)/1.5);fi=np.minimum(1,np.arange(N)/sr/.3)
m=max(abs(L).max(),abs(R).max());L=L/m*.85*fade*fi;R=R/m*.85*fade*fi
# gentle lowpass for softness
def lp(x,a=.55):
    y=np.zeros_like(x);s=0
    for i in range(len(x)):
        s+=a*(x[i]-s);y[i]=s
    return y
L=lp(L);R=lp(R)
pcm=(np.stack([L,R],1)*32767).astype('<i2')
with wave.open('music.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm.tobytes())
print('ok',nbeats)
