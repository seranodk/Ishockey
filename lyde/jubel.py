# goal cheer: free recordings of hockey crowds, two layers, evened out so they last, and given the tone balance measured on a real arena broadcast
import numpy as np,subprocess
SR=32000;H='/home/claude/shiver6am/hockeymanager/match/unity/Assets/Match/Resources/Sounds/';U='/home/claude/lyd/ud2/'
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
B=[(100,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,15000)];M=[-21,-9.5,-4,-5,-9.5,-17,-26]
def lv(y):
    S=np.zeros(4097)
    for i in range(0,len(y)-8192,4096):S+=np.abs(np.fft.rfft(y[i:i+8192]*np.hanning(8192)))**2
    F=np.fft.rfftfreq(8192,1/SR);return np.array([10*np.log10(S[(F>=a)&(F<b)].sum()/S[F>100].sum()) for a,b in B])
def eq(y):
    for _ in range(4):
        g=np.clip(np.array(M)-lv(y),-9,9);F=np.fft.rfftfreq(len(y),1/SR);c=[np.sqrt(a*b) for a,b in B];w=np.interp(np.log(F+1),np.log(np.array(c)+1),g);w[F<80]=-30;y=np.fft.irfft(np.fft.rfft(y)*10**(w/20),len(y))
    return y
T=9.0;n=int(T*SR);t=np.arange(n)/SR
for k,(r,c,a) in enumerate([('Roar 2','Cheer 3',3),('Roar 4','Cheer 2',9)]):
    R=ld(H+r+'.ogg')[:n];R=np.pad(R,(0,n-len(R)));C=ld(H+c+'.ogg')[int(a*SR):int(a*SR)+n]
    e=np.sqrt(np.convolve(R**2,np.ones(SR//2)/(SR//2),'same'))+1e-3;R=R/np.maximum(e,.08)*.2;C=C/np.sqrt((C**2).mean())*.2
    y=R*np.interp(t,[0,.08,.5,3,9],[.3,1,1,.75,.3])+C*np.interp(t,[0,.15,.9,2.5,6.5,9],[0,.35,.95,1.05,.8,.35]);y=eq(y);y*=np.interp(t,[0,.03,.45,1,5,7.2,9],[0,.6,.95,1,.85,.5,0]);y=np.tanh(y/np.sqrt((y[:5*SR]**2).mean())*.25)
    print('maal',k+1,lv(y).round(),[round(20*np.log10(np.sqrt((y[int(i*SR):int((i+1)*SR)]**2).mean())+1e-5)) for i in range(9)]);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','80k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',U+f'maal{k+1}.mp3'],input=y.astype(np.float32).tobytes())
