# post shots: the hard click and the ringing tone (about 2970 Hz) are lifted out of a recording of real matches; voices and crowd lie outside the narrow band that is kept
import numpy as np,subprocess
SR=44100;U='/home/claude/lyd/ud2/'
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
x=ld('a.wav')
def band(y,lo,hi,s):
    Y=np.fft.rfft(y,len(y)+8192);F=np.fft.rfftfreq(len(y)+8192,1/SR);w=1/(1+np.exp(-(F-lo)/s))*(1/(1+np.exp((F-hi)/s)));return np.fft.irfft(Y*w)[:len(y)]
seq=[]
for n,(o,f0) in enumerate([(.755,2971),(6.035,2950),(10.699,2971),(21.961,2966),(28.671,2971)]):
    p=int(.4*SR);a=int(o*SR)-p;y=x[a:a+p+int(1.0*SR)]
    hp=band(y,1700,15000,60);e=np.convolve(hp**2,np.ones(44)/44,'same');q=p-int(.05*SR)+np.argmax(e[p-int(.05*SR):p+int(.05*SR)]);k=q
    while k>q-int(.015*SR) and e[k]>e[q]*.02:k-=1
    L=int(.75*SR);t=np.arange(L)/SR
    click=hp[k:k+L]*np.exp(-np.maximum(0,t-.012)/.011)
    tone=(band(y,f0-60,f0+60,8)+.8*band(y,2.775*f0-60,2.775*f0+60,8)*(n==1))[k:k+L]
    # steady ring: follow the recorded level but never let a voice that passes through the band make it swell
    en=np.sqrt(np.convolve(tone**2,np.ones(900)/900,'same'))+1e-9;ref=en[int(.035*SR)];lim=ref*np.exp(-np.maximum(0,t-.035)/.24);tone=tone*np.minimum(1.15,lim/en)*np.minimum(1,t/.0015)
    f=int(.2*SR);tone[-f:]*=np.linspace(1,0,f)
    c=np.abs(click).max();r=np.abs(tone).max();y2=click/c*.90+tone/r*.25;y2=y2/np.abs(y2).max()*.92
    print(n+1,o,'smaek/tone som optaget %.1f'%(20*np.log10(c/r)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','32000','-c:a','libmp3lame','-b:a','96k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',U+f'stolpe{n+1}.mp3'],input=y2.astype(np.float32).tobytes());seq+=[y2,np.zeros(int(.6*SR))]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k','/home/claude/forslag/stolpeskud.mp3'],input=np.concatenate(seq).astype(np.float32).tobytes())
