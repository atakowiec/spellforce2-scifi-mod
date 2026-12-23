"""Synthesised sounds for both units (mono, 16 bit, 44.1 kHz)"""
from cfg import *; import numpy as np,wave; from scipy.signal import butter,sosfilt
SR=44100; D=OUT+'/snd'; os.makedirs(D,exist_ok=True)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def osc(f): return 2*np.pi*np.cumsum(f)/SR
def save(n,x,peak=.88,fi=.002,fo=.06):
    k=len(x); t=np.arange(k)/SR; x=x*np.minimum(1,t/fi)*np.clip((k-np.arange(k))/(fo*SR),0,1); x=x/np.abs(x).max()*peak; w=wave.open(f'{D}/{n}.wav','wb'); w.setparams((1,2,SR,0,'NONE','not compressed')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print(n,round(k/SR,2),'s rms',round(float(np.sqrt((x**2).mean())),3))
def hum(t,f,r): p=osc(f); return .6*np.sin(p)+.45*np.sin(2*p+.3)+.30*np.sin(3*p)+.16*np.sin(5*p)+.10*np.sign(np.sin(p))
for i,(d,c,b,sd) in enumerate(((.62,.20,175,1),(.70,.24,160,2),(.58,.17,190,3),(.75,.27,150,4)),1):     # blade swings: hum bent up as it passes, soft air
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(sd); e=np.exp(-((t-c)/.11)**2); f=95+b*.55*e; x=hum(t,f,r)*(.22+.95*e)*(1+.12*np.sin(2*np.pi*31*t)); air=bp(r.normal(size=n),500,2600)*e*.55; clash=(bp(r.normal(size=n),1800,8000)*np.exp(-np.maximum(t-c-.06,0)/.035)*(t>c+.06)*.55 if i%2==0 else 0); save(f'realm_blade_swing{i}',np.tanh(1.3*(x+air+clash)),.8,.02,.14)
for i,(d,sd) in enumerate(((1.15,11),(1.05,12),(1.25,13)),1):                                              # missile launch: thump, ignition crack, roaring away
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(sd); w=r.normal(size=n); th=np.sin(osc(48+80*np.exp(-t/.035)))*np.exp(-t/.13); roar=(bp(w,90,900)*1.5+bp(w,900,4200)*.8*np.exp(-t/.35))*(1-np.exp(-t/.02))*np.exp(-t/.42); hiss=bp(w,3000,9000)*np.exp(-t/.06)*.5; save(f'realm_missile_launch{i}',np.tanh(1.4*(1.1*th+roar+hiss)),.9,.001,.25)
for nme,d,f0,lv in(('realm_tank_run',.95,52,.62),('realm_tank_walk',1.9,38,.5)):                              # engine + tracks, faded so that repeats overlap softly
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(5); p=osc(f0*(1+.015*np.sin(2*np.pi*3*t))); eng=sum(np.sin(k*p+r.uniform(0,6))/k**.8 for k in range(1,9))*(1+.35*np.sin(p/2)); cl=np.zeros(n); q=int(SR*(.058 if d<1 else .125)); c=bp(r.normal(size=2000),900,3600)*np.exp(-np.arange(2000)/330)
    for k in range(0,n-2000,q): cl[k:k+2000]+=c*r.uniform(.6,1)
    save(nme,lp(np.tanh(.5*eng),1400)+.35*cl+.12*bp(r.normal(size=n),60,500),lv,.18,.25)
n=int(2.2*SR); t=np.arange(n)/SR; r=np.random.default_rng(9); w=r.normal(size=n); x=1.3*np.sin(osc(32+70*np.exp(-t/.06)))*np.exp(-t/.45)+(bp(w,40,700)*2.2+bp(w,700,5000)*.9*np.exp(-t/.12))*np.exp(-t/.38)
for a in(.32,.55,1.12,1.3,1.6): k=int(a*SR); m=n-k; u=np.arange(m)/SR; x[k:]+=(np.sin(2*np.pi*r.uniform(300,900)*u)+.6*np.sin(2*np.pi*r.uniform(1100,2300)*u))*np.exp(-u/.07)*.28
save('realm_tank_explode',np.tanh(1.5*x),.95,.001,.6)
for i,f in enumerate((410,530,350),1):
    n=int(.34*SR); t=np.arange(n)/SR; r=np.random.default_rng(20+i); save(f'realm_tank_hit{i}',sum(np.sin(2*np.pi*f*a*t)*np.exp(-t/b)*g for a,b,g in((1,.09,1),(2.76,.05,.6),(5.4,.03,.4)))+bp(r.normal(size=n),1200,7000)*np.exp(-t/.012),.75)
