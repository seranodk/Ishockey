# builds the game's sounds. Every layer is a real recording; this only cuts, filters, pitches, layers and levels them
import subprocess,numpy as np,os,glob,json
from scipy.signal import butter,sosfiltfilt
SR=32000;K='/home/claude/lyd/k/';C='/home/claude/joepio/godot-crowd-sound/addons/crowd_sound/samples/';O='/home/claude/lyd/ud/'
def ld(p,t0=0,t1=None):
    f=p if p[0]=='/' else K+p+'.mp3';x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    return x[int(t0*SR):None if t1 is None else int(t1*SR)].copy()
def flt(x,lo=None,hi=None,o=2):
    if lo:x=sosfiltfilt(butter(o,lo,'high',fs=SR,output='sos'),x)
    if hi:x=sosfiltfilt(butter(o,hi,'low',fs=SR,output='sos'),x)
    return x
def rate(x,r):n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x)
def onset(x,th=.25):# start just before the attack
    e=np.abs(x);i=np.argmax(e>e.max()*th);return x[max(0,i-int(.003*SR)):]
def env(x,a,d,p=1.6):# attack a sec, then decay over d sec
    n=min(len(x),int((a+d)*SR));t=np.arange(n)/SR;e=np.where(t<a,(t/a)**1.3 if a else 1,np.clip(1-(t-a)/d,0,1)**p);return x[:n]*e
def nm(x,pk=1.):return x/(np.abs(x).max()+1e-9)*pk
def mix(*L):
    n=max(len(x)+int(o*SR) for x,g,o in L);y=np.zeros(n)
    for x,g,o in L:i=int(o*SR);y[i:i+len(x)]+=nm(x)*g
    return y
OUT={}
def ud(n,x,br=64,rms=None,pk=.89):
    x=np.concatenate([x,np.zeros(int(.02*SR))]);f=int(.004*SR);x[-f:]*=0
    if rms:x=x/np.sqrt((x**2).mean())*rms;x=np.tanh(x*1.0) if np.abs(x).max()>.95 else x
    else:x=nm(x,pk)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',f'{br}k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',O+n+'.mp3'],input=x.astype(np.float32).tobytes());OUT[n]=(len(x)/SR,os.path.getsize(O+n+'.mp3'))
S=ld('s_skrid');W1,W2=onset(ld('s_klods1')),onset(ld('s_klods2'));CL=onset(ld('s_klodser'));LA=onset(ld('s_land'),.5);DS=onset(ld('door_slam_2'),.3);MW=onset(ld('minigolf__wood'))
GR,HI,NE=ld('handbold__grab'),onset(ld('handbold__hit')),ld('handbold__net');PU=onset(ld('punch'),.3);ME=onset(ld('impact_3'));SW=onset(ld('sword_2'),.3);WH=ld('whoosh_1');PL=onset(ld('car_crash_2'));B3=ld('brake_3')
# --- skates: a blade pushing off (short rising scrape), four takes from different places of the recording
for i,(t,r,a,d) in enumerate([(.05,1.25,.10,.20),(.65,1.42,.08,.17),(1.25,1.32,.12,.22),(1.85,1.5,.09,.18)]):
    x=flt(rate(S[int(t*SR):int((t+.6)*SR)],r),900,9500);y=flt(rate(S[int(((t+.9)%1.8)*SR):][:int(.6*SR)],r*1.5),3200)
    ud(f'sk{i+1}',mix((env(x,a,d),1,0),(env(y,a*1.1,d*.8),.45,.01)),48)
# --- hard stop: long spray of ice
for i,(t,r) in enumerate([(.2,1.2),(1.0,1.35)]):
    x=flt(rate(S[int(t*SR):int((t+1.2)*SR)],r),700,11000);y=flt(rate(B3[int(.2*SR):],1.5),1500);ud(f'stop{i+1}',mix((env(x,.05,.55,1.3),1,0),(env(y,.06,.45,1.5),.55,0)),56)
# --- stick on puck
def tap(w,r,lo,d,body):return mix((env(flt(rate(w,r),lo),0,d,2.2),1,0),(env(rate(MW,1.3),0,.12,2),body,0))
ud('tap1',tap(W1,1.55,500,.10,.35),48);ud('tap2',tap(W2,1.7,600,.09,.30),48);ud('tap3',tap(W1[int(.004*SR):],1.85,700,.08,.3),48)
ud('pas1',tap(W2,1.22,260,.17,.55),56);ud('pas2',tap(W1,1.3,260,.16,.55),56)
ud('wrist',mix((env(flt(rate(W2,1.08),200),0,.20,2),1,0),(env(rate(MW,1.05),0,.18),.6,0),(env(flt(rate(S[int(.4*SR):],1.3),1400),.04,.10),.30,0),(env(flt(rate(WH,1.3),300),.05,.2),.35,.02)),64)
ud('slap1',mix((env(W1,0,.32,1.8),1,.012),(env(rate(LA,1.15),0,.26,2),.75,.012),(env(rate(HI,1.25),0,.22,1.5),.8,.012),(env(flt(rate(S,1.4),1500),.02,.12),.45,0),(env(rate(WH,1.1),.05,.3),.3,.03)),72)
ud('slap2',mix((env(rate(W2,.92),0,.32,1.8),1,.010),(env(rate(LA,1.0),0,.28,2),.7,.010),(env(rate(HI,1.1),0,.24,1.5),.85,.010),(env(flt(rate(S[int(1.*SR):],1.5),1500),.02,.12),.45,0)),72)
# --- boards: hollow boom with a rattle, and plexiglass
ud('bande1',mix((env(rate(DS,1.12),0,.55,1.6),1,0),(env(rate(W1,.8),0,.16,2),.55,0),(env(rate(CL,1.2),0,.4),.22,.02)),64)
ud('bande2',mix((env(rate(DS,1.3),0,.45,1.6),1,0),(env(rate(W2,.95),0,.14,2),.6,0),(env(rate(PU,1.3),0,.1),.5,0)),64)
ud('bande3',mix((env(rate(DS,.98),0,.6,1.6),1,0),(env(rate(LA,.9),0,.25,2),.6,0),(env(rate(CL,1.05),0,.45),.3,.03)),64)
ud('glas',mix((env(rate(PL,.9),0,.22,1.6),1,0),(env(rate(DS,1.6),0,.35,1.6),.7,0),(env(rate(CL,1.5),0,.35),.35,.03)),64)
# --- post: hard strike and a ring that lasts
ud('stolpe',mix((env(rate(ME,2.05),0,.95,1.5),1,0),(env(rate(ME,3.1),0,.7,1.8),.45,0),(env(flt(rate(SW,.62),1500),0,.6,2),.35,0),(env(rate(W2,1.3),0,.06,2),.5,0)),72)
# --- goalie and net
ud('pude',mix((env(rate(HI,1.5),0,.2,1.4),1,0),(env(flt(rate(LA,.75),None,2600),0,.2,2),.8,0),(env(flt(rate(GR[int(.1*SR):],1.2),200),.004,.2),.55,0)),56)
ud('handske',mix((env(rate(PU,1.15),0,.12,1.4),1,0),(env(flt(rate(W1,.8),None,3500),0,.09,2),.6,0),(env(rate(GR[int(.1*SR):],1.),.004,.26),.8,.01)),56)
ud('net',mix((env(rate(NE,1.05),.01,.42),1,0),(env(flt(rate(NE,1.7),900),.01,.25),.5,.05)),56)
# --- bodies
ud('takl1',mix((env(rate(DS,.86),0,.7,1.5),1,0),(env(rate(PU,.8),0,.18),.9,0),(env(rate(CL,.9),0,.6),.40,.02),(env(GR,.02,.3),.5,.02)),72)
ud('takl2',mix((env(rate(DS,1.0),0,.6,1.5),.9,0),(env(rate(HI,1.0),0,.3),1,0),(env(rate(CL,1.1),0,.5),.45,.05),(env(rate(PL,.7),0,.2),.35,.02)),72)
ud('stoed',mix((env(rate(PU,.95),0,.14),1,0),(env(rate(GR[int(.08*SR):],1.1),.01,.28),.8,0)),48)
ud('fald',mix((env(rate(PU,.85),0,.16),1,0),(env(flt(rate(S[int(.8*SR):],1.05),500,7000),.05,.6,1.2),.55,.05),(env(rate(W1,1.2),0,.1),.4,.09)),56)
# --- whistle: short, and a long one held by repeating the steady middle with soft joins
w=ld('handbold__whistle');mid=w[int(.14*SR):int(.38*SR)];xf=int(.05*SR);L=w[:int(.38*SR)].copy()
for k in range(3):
    f=np.linspace(0,1,xf);L=np.concatenate([L[:-xf],L[-xf:]*np.sqrt(1-f)+mid[:xf]*np.sqrt(f),mid[xf:]])
t=np.linspace(0,1,len(L));L*=1-.12*np.sin(t*9);L[-int(.06*SR):]*=np.linspace(1,0,int(.06*SR));ud('floejt',L,64);ud('floejtk',env(w,.004,.36,.35),56)
# --- arena horn: one real horn, sounded in three pitches at once as the big horns under the roof are
h=ld('handbold__horn');st=h[int(.45*SR):int(1.38*SR)]
def hold(r,sec):
    a=rate(h[:int(1.38*SR)],r);m=rate(st,r);xf=int(.12*SR)
    while len(a)<sec*SR:
        f=np.linspace(0,1,xf);a=np.concatenate([a[:-xf],a[-xf:]*np.sqrt(1-f)+m[:xf]*np.sqrt(f),m[xf:]])
    return a[:int(sec*SR)]
for n,sec in(('horn',3.1),('hornk',1.5)):
    y=mix((flt(hold(.50,sec),None,5200),1,0),(flt(hold(.63,sec),None,5200),.75,0),(flt(hold(.375,sec),None,4200),.8,0));r=int(.28*SR);y[-r:]*=np.linspace(1,0,r)**1.5;y[:int(.03*SR)]*=np.linspace(0,1,int(.03*SR));ud(n,y,64)
ud('tromme',env(ld('handbold__drum'),0,.6,1.2),48)
ud('klik',env(flt(rate(W2,2.1),900),0,.05,2),48,pk=.6)
# --- crowd
def cr(n,f,t0,t1,fi,fo,rms,br=64):
    x=ld(C+f+'.ogg',t0,t1);a,b=int(fi*SR),int(fo*SR);x[:a]*=np.linspace(0,1,a)**1.2;x[-b:]*=np.linspace(1,0,b)**1.4;ud(n,x,br,rms)
bed=ld(C+'cheer_loop.ogg');b2=ld(C+'chant_4.ogg');n=min(len(bed),int(11.8*SR));T=int(9.6*SR);xf=int(1.6*SR);b=bed[:n]+.5*flt(b2[int(2*SR):int(2*SR)+n],None,3500)
# even out the level so no single shout gives the loop away
e=np.sqrt(np.convolve(b**2,np.ones(int(.5*SR))/int(.5*SR),'same'));b=b/(e+e.mean()*.25)*e.mean()
f=np.linspace(0,1,xf);p=b[:T].copy();p[:xf]=p[:xf]*np.sqrt(f)+b[T:T+xf]*np.sqrt(1-f);loop=np.concatenate([p[-int(.15*SR):],p,p[:int(.25*SR)]]);x=loop/np.sqrt((loop**2).mean())*.16;OUT['LOOP']=(.15,T/SR);ud('hal',x,64,.16)
cr('sus','surge',.8,6.6,.8,1.6,.2);cr('aah','ooh_1',.0,4.2,.05,1.5,.2);cr('maal1','goal_1',.2,9.0,.05,2.6,.24,72);cr('maal2','goal_3',.2,9.0,.05,2.6,.24,72);cr('broel','roar_2',.0,5.0,.05,1.8,.21);cr('sang','chant_3',.5,9.5,.8,2.0,.18);cr('stemning','chant_4',4,12,1.2,2.2,.17)
c=ld('handbold__clap');c[:int(.3*SR)]*=np.linspace(0,1,int(.3*SR));c[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR));ud('klap',c,64,.16)
json.dump(OUT,open(O+'ud.json','w'));tot=sum(v[1] for k,v in OUT.items() if k!='LOOP');print(len(OUT)-1,'filer',tot/1024,'KB');print(' '.join(f"{k}:{v[0]:.2f}s/{v[1]/1024:.0f}K" for k,v in OUT.items() if k!='LOOP'),OUT['LOOP'])
