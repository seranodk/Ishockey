# trims and levels the recordings from real rinks (cut by Shiver6AM/HockeyManager from Freesound, see lyde/CREDITS.md) for this game
import subprocess,numpy as np,os,json,glob,shutil
SR=32000;H='/home/claude/shiver6am/hockeymanager/match/unity/Assets/Match/Resources/Sounds/';O='/home/claude/lyd/ud2/';OLD='/home/claude/lyd/ud/'
shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
tot={}
def ud(n,x,br):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',f'{br}k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',O+n+'.mp3'],input=x.astype(np.float32).tobytes());tot[n]=os.path.getsize(O+n+'.mp3')
def takes(n,src,sec,br=56,pk=.89,skip=True,fade=.45):
    for i,s in enumerate(src):
        x=ld(H+s+'.ogg')
        if skip:e=np.abs(x);k=np.argmax(e>e.max()*.12);x=x[max(0,k-int(.004*SR)):]
        x=x[:int(sec*SR)];f=int(min(len(x)*fade,.6*SR));x=x.copy();x[-f:]*=np.linspace(1,0,f)**1.6;ud(f'{n}{i+1}',x/np.abs(x).max()*pk,br)
R=lambda b,*k:[f'{b} {i}' for i in k]
takes('sk',R('Stride',1,2,3,4,5,6,7,8),.32,56,skip=False,fade=.15);takes('stop',R('Stop',1,2,3,4,5),.95,64,skip=False)
takes('tap',R('Receive',1,2,3,4,5,6),.34);takes('pas',R('Pass',1,2,3,5,6,7),.5);takes('wrist',R('WristShot',1,2,3,4,5),.7,64);takes('slap',R('SlapShot',1,2,3,4,5),.95,64)
takes('bande',R('Boards',1,2,4,5,6,7),.85,64);takes('bloed',R('Boards Soft',1,2,3),.55);takes('glas',R('Glass',1,2,3,4),1.05,64)
takes('pude',R('Pad Hard',1,2,3,4),.6);takes('handske',R('Glove Hard',1,2,3,4),.6);takes('net',R('Net Hard',1,2,3),.95)
takes('takl',['Hit 1','Hit 2','Hit 3','Hit 4','Crash 3','Crash 4'],1.35,64);takes('stoed',R('Bump',1,2,3),.4,fade=.2);takes('fald',R('Hit Soft',1,2),.8);takes('klik_',R('Clash Hard',1,5,6,7),.4);takes('drop',R('Drop',1,2,3),.5)
takes('floejt',['Whistle 1'],1.7,64);takes('floejtk',R('Whistle',2,3),1.2,64);takes('sirene',['Buzzer 1'],2.6,64,fade=.2)
x=ld(H+'Horn 1.ogg')[int(.22*SR):];x[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR));ud('horn',x/np.abs(x).max()*.92,72)
def crowd(n,f,a,b,fi,fo,rms,br=56):
    x=ld(H+f+'.ogg')[int(a*SR):int(b*SR)].copy();i,j=int(fi*SR),int(fo*SR);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j)**1.3;ud(n,np.tanh(x/np.sqrt((x**2).mean())*rms),br)
for i in(1,2,4,5): crowd(f'aah{[1,2,4,5].index(i)+1}',f'Ooh {i}',0,2.8,.02,.6,.22)
for i in(1,2): crowd(f'stoen{i}',f'Groan {i}',0,2.3,.02,.5,.22)
crowd('buh1','Boo 1',0,4,.05,.8,.2)
for i,k in enumerate((2,3)): crowd(f'maal{i+1}',f'Roar {k}',0,8.6,.02,1.6,.25,64)
def loop(n,f,a,T,xf,rms,br):# seamless: the end melts into the beginning, with a little to spare on both sides for the mp3 edges
    x=ld(H+f+'.ogg');A=int(a*SR);t=int(T*SR);k=int(xf*SR);p=x[A:A+t].copy();q=np.linspace(0,1,k);p[:k]=p[:k]*np.sqrt(q)+x[A+t:A+t+k]*np.sqrt(1-q);y=np.concatenate([p[-int(.15*SR):],p,p[:int(.25*SR)]]);ud(n,np.clip(y/np.sqrt((y**2).mean())*rms,-.98,.98),br);print(n,T)
loop('hal','Murmur 1',10,20,2.5,.16,56);loop('jubel','Cheer 1',2,12,2.5,.20,56)
# puck on stick: the takes are thin and bright with nothing below 500 Hz and sound like table tennis. Tuned down, the click rounded off,
# and the soft thud of a puck in a pad (also a recording) laid underneath for weight
def flt(x,lo,hi,p=2):
    X=np.fft.rfft(x,len(x)+4096);F=np.fft.rfftfreq(len(x)+4096,1/SR)+1e-9
    if hi:X=X/np.sqrt(1+(F/hi)**(2*p))
    if lo:X=X/np.sqrt(1+(lo/F)**(2*p))
    return np.fft.irfft(X)[:len(x)]
def rate(x,r): return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
def cut(f):
    x=ld(H+f+'.ogg');e=np.abs(x);k=np.argmax(e>e.max()*.12);return x[max(0,k-int(.004*SR)):]
def puck(n,src,body,sec,r,hi,w,br=56,att=.0025):
    for i,s in enumerate(src):
        x=flt(rate(cut(s),r),110,hi);x=x/np.abs(x).max();x=np.tanh(1.8*x)/np.tanh(1.8)
        b=flt(rate(cut(body[i%len(body)]),1.12-.06*(i%3)),170,820);b=b/np.abs(b).max()
        L=int(sec*SR);y=np.zeros(L);y[:min(L,len(x))]+=x[:L]*(1-w);m=min(L,len(b));y[:m]+=b[:m]*w
        k=int(att*SR);y[:k]*=np.linspace(0,1,k);f=int(L*.55);y[-f:]*=np.linspace(1,0,f)**1.6;ud(f'{n}{i+1}',y/np.abs(y).max()*.85,br)
PS=R('Pad Soft',1,2,3,4);BS=R('Block Soft',1,2,3)
puck('tap',R('Receive',1,2,3,4,5,6),PS,.34,.66,1500,.58)
puck('drib',R('Receive',3,4,5,6),PS,.22,.62,900,.5,48,.006)
puck('pas',R('Pass',1,2,3,5,6,7),PS+BS,.5,.68,1500,.55)
puck('klik_',R('Clash Hard',1,5,6,7),PS,.4,.68,1900,.48)
puck('drop',R('Drop',1,2,3),PS,.5,.70,1600,.52)
puck('bande',R('Boards',1,2,4,5,6,7),R('Boards Soft',1,3),.85,.90,3200,.35,64)
# the post: only the real recording of a puck on a goalpost (the other takes were loose pipes that rang like a bell). A hard knock first, then a short dead clang
def post(n,src,r,knock,T,hi):
    x=rate(cut(src),r);x=flt(x,260,hi);t=np.arange(len(x))/SR;x=x/np.abs(x).max()*np.exp(-np.maximum(0,t-.03)/T)
    b=flt(cut(knock),160,3800);m=int(.11*SR);b=b[:m]/np.abs(b[:m]).max()*np.linspace(1,0,m)**1.5
    L=int(.62*SR);y=np.zeros(L);y[:min(L,len(x))]+=x[:L]*.62;y[:m]+=b*.55;f=int(.25*SR);y[-f:]*=np.linspace(1,0,f)**1.5;ud(n,y/np.abs(y).max()*.92,64)
post('stolpe1','Post 2',1.0,'SlapShot 2',.17,6500);post('stolpe2','Post 3',1.07,'SlapShot 1',.15,6500);post('stolpe3','Post 2',.92,'Boards 2',.19,6000);post('stolpe4','Post 3',.98,'SlapShot 4',.16,6500)
for n in('klap','tromme','sang','klik'): shutil.copy(OLD+n+'.mp3',O);tot[n]=os.path.getsize(O+n+'.mp3')
print(len(tot),sum(tot.values())/1024,'KB')
