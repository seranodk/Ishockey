import numpy as np,subprocess,os,glob
from numpy.fft import rfft,irfft
SR=44100;U='/home/claude/lyd/ud2/'
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
x=ld('a.wav');N=512;h=N//4;W=np.hanning(N+1)[:N]
def rens(t,L):
    # hall hiss is measured in the moment just before the hit and taken out of it, the hit itself is left as recorded
    a=int((t-.012)*SR);pre=x[max(0,a-int(.09*SR)):a];P=np.median([np.abs(rfft(pre[i:i+N]*W))**2 for i in range(0,len(pre)-N,h)],0)*1.45
    s=np.concatenate([np.zeros(N),x[a:a+int((L+.02)*SR)],np.zeros(N)]);y=np.zeros(len(s));g0=None
    for i in range(0,len(s)-N,h):
        S=rfft(s[i:i+N]*W);G=np.clip(1-1.6*P/(np.abs(S)**2+1e-9),.0,1)**.5;G=np.convolve(np.pad(G,2,'edge'),np.ones(5)/5,'valid');G=np.maximum(G,.05)
        g0=G if g0 is None else np.maximum(G,g0*.72);y[i:i+N]+=irfft(S*g0)*W/1.5
    y=y[N:-N]
    F=np.fft.rfftfreq(len(y),1/SR);Y=rfft(y);Y*=1/np.sqrt(1+(90/(F+1e-9))**6);y=irfft(Y,len(y))
    k=np.argmax(np.abs(y)>np.abs(y).max()*.10);y=y[max(0,k-int(.003*SR)):][:int(L*SR)];y=y.copy();n=int(.002*SR);y[:n]*=np.linspace(0,1,n);f=int(len(y)*.6);y[-f:]*=np.linspace(1,0,f)**1.5;return y
AFL=[(1.131,.42),(2.071,.42),(3.875,.42),(4.895,.20),(5.106,.36),(6.822,.40),(8.660,.40)]
TAG=[(4.707,.18),(5.799,.30),(6.186,.36),(7.363,.36),(9.710,.27),(10.063,.36)]
rm=lambda y:np.sqrt((y[:int(.06*SR)]**2).mean())
os.makedirs('klip',exist_ok=True);seq=[]
for n,T,dk in(('pas',AFL,'aflevering'),('tap',TAG,'modtagning')):
    old=np.mean([rm(ld(f)) for f in glob.glob(f'/home/claude/ishockey/../lyd/afl/gl/{n}[0-9].mp3')]);
    for i,(t,L) in enumerate(T):
        y=rens(t,L);y=y/rm(y)*old;p=np.abs(y).max()
        if p>.95:y=y*.95/p
        print(n,i+1,t,'top',round(p,2));raw=y.astype(np.float32).tobytes()
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','32000','-c:a','libmp3lame','-b:a','72k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',U+f'{n}{i+1}.mp3'],input=raw)
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'klip/{dk}-{i+1}.wav'],input=raw);seq+=[y,np.zeros(int(.55*SR))]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k','/home/claude/forslag/afleveringslyde.mp3'],input=(np.concatenate(seq)*1.0).astype(np.float32).tobytes())
