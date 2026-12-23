"""Plasma rifle shot, 4 variants. Same names, length and format (mono, 16 bit, 44.1 kHz) as arm_crossbow_shoot1-4.wav.
The engine plays these for EVERY crossbow bolt (effect_misc_bolttrail_sound.xml is hard-coded in the exe)."""
from cfg import *; import numpy as np,wave
from scipy.signal import butter,sosfilt
SR=44100; D=OUT+'/step3'; os.makedirs(D,exist_ok=True)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def shot(n,seed,f0,f1,th,siz):
    r=np.random.default_rng(seed); t=np.arange(n)/SR; w=r.normal(size=n)
    f=f1+(f0-f1)*np.exp(-t/.042); ph=2*np.pi*np.cumsum(f)/SR; zap=np.sin(ph+2.2*np.exp(-t/.06)*np.sin(ph*1.507))*np.exp(-t/.085)          # falling FM zap
    zap+=.35*np.sin(ph*2.01+.4)*np.exp(-t/.045)
    fb=th*(.42+.58*np.exp(-t/.03)); thump=np.sin(2*np.pi*np.cumsum(fb)/SR)*np.exp(-t/.095)                                               # weight
    crack=bp(w,1800,9000)*np.exp(-t/.007); ion=bp(w,900,4200)*np.exp(-t/.13)*(.6+.4*np.sin(2*np.pi*(38+9*np.sin(9*t))*t))*siz              # ionised-air sizzle
    x=.80*zap+.95*thump+.55*crack+ion; e=int(.071*SR); x[e:]+=.16*x[:-e]; x=np.tanh(1.5*x)
    x*=np.minimum(1,t/.0012)*np.clip((n-np.arange(n))/(.12*SR),0,1)**1.5; return x
V=[(11,1900,210,150,.30),(22,2150,240,165,.26),(33,1750,190,140,.34),(44,2020,225,158,.30)]
for i,p in enumerate(V,1):
    o=wave.open(X+f'arm_crossbow_shoot{i}.wav'); a=shot(o.getnframes(),*p); a*=.88/np.abs(a).max(); q=wave.open(f'{D}/arm_crossbow_shoot{i}.wav','wb'); q.setparams((1,2,SR,0,'NONE','not compressed')); q.writeframes((a*32767).astype('<i2').tobytes()); q.close()
    k=np.abs(np.fft.rfft(a)); fr=np.fft.rfftfreq(len(a),1/SR); print(i,len(a)==o.getnframes(),'peak',round(np.abs(a).max(),2),'rms',round(float(np.sqrt((a**2).mean())),3),'end',abs(a[-1]).round(4),'centroid Hz',int((k*fr).sum()/k.sum()),'env',[round(float(np.sqrt((a[j:j+4410]**2).mean())),3) for j in range(0,len(a),4410)])
