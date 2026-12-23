"""Crystal elf sounds: bells with inharmonic partials, cracks, heavy glassy steps"""
import sound2 as S; from sound2 import *; S.D=OUT+'/snd4'; os.makedirs(S.D,exist_ok=True)
PA=((1,1,1),(2.71,.55,.62),(5.15,.33,.40),(8.43,.18,.25),(12.3,.08,.16))
def bell(n,f,d,at=0,g=1.,r=None):
    x=np.zeros(n); k=int(at*SR)
    if k>=n: return x
    u=np.arange(n-k)/SR; r=r or np.random.default_rng(0)
    for a,b,c in PA:
        if f*a<16000: x[k:]+=g*b*np.sin(2*np.pi*f*a*(1+r.normal(0,.003))*u+r.uniform(0,6))*np.exp(-u/(d*c))*np.minimum(1,u/.0015)
    return x
def crack(n,r,at=0,d=.012,lo=2500,hi=14000): t=np.arange(n)/SR-at; return bp(r.normal(size=n),lo,hi)*np.where(t>0,np.exp(-np.maximum(t,0)/d),0)
SC=(880,1046.5,1318.5,1568,2093)
for i,sd in enumerate((1,2,3,4),1):                                         # arrow: string snap, rising air, a clear chime
    r=np.random.default_rng(sd); n=int(.72*SR); t=np.arange(n)/SR; sn=np.sin(osc(190+520*np.exp(-t/.012)))*np.exp(-t/.045); air=bp(r.normal(size=n),1400,6500)*np.exp(-((t-.07)/.07)**2)*.55; save(f'realm_crystal_shot{i}',np.tanh(1.2*(sn*.9+air+crack(n,r)*.5+.42*bell(n,SC[i]*(1.5 if i%2 else 1),.30,.012,1,r)+.18*bell(n,SC[i-1]*3,.18,.05,1,r))),.82,.001,.12)
for i,sd in enumerate((11,12,13,14),1):                                     # hit: glass clink
    r=np.random.default_rng(sd); n=int(.42*SR); save(f'realm_crystal_hit{i}',crack(n,r,0,.009)+.7*bell(n,r.uniform(900,1500),.13,0,1,r)+.4*bell(n,r.uniform(1700,2600),.09,.02,1,r),.74,.001,.08)
def shatter(name,d,base,m,sd,pk,low):
    r=np.random.default_rng(sd); n=int(d*SR); t=np.arange(n)/SR; x=crack(n,r,0,.05,900,13000)*1.3+low*np.sin(osc(45+90*np.exp(-t/.05)))*np.exp(-t/.22)+crack(n,r,.09,.03)*.6
    for _ in range(m): a=r.beta(1.1,2.6)*d*.85; x+=bell(n,base*2**r.uniform(-.6,2.2),r.uniform(.05,.22),a,.42*(1-a/d),r)+.25*crack(n,r,a,.006)*(1-a/d)
    save(name,np.tanh(1.1*x),pk,.001,.35)
shatter('realm_crystal_shatter1',1.3,1200,22,21,.88,.5); shatter('realm_crystal_shatter2',1.5,1050,26,22,.88,.5); shatter('realm_crystal_giant_fall',2.3,420,40,23,.95,1.6)
for i,sd in enumerate((31,32,33),1):                                        # giant's blow: deep whoosh, stone and glass
    r=np.random.default_rng(sd); n=int(.95*SR); t=np.arange(n)/SR; w=bp(r.normal(size=n),120,900)*np.exp(-((t-.10)/.10)**2)*1.2; k=.17; th=np.where(t>k,np.sin(osc(np.full(n,62.)))*np.exp(-np.maximum(t-k,0)/.13),0)*1.3; save(f'realm_crystal_smash{i}',np.tanh(1.3*(w+th+crack(n,r,k,.03,500,9000)*1.1+.5*bell(n,r.uniform(420,640),.28,k,1,r)+.35*bell(n,r.uniform(1100,1700),.16,k+.03,1,r))),.9,.005,.15)
for i,sd in enumerate((41,42,43,44),1):                                     # staff swing: air plus shimmer
    r=np.random.default_rng(sd); n=int(.6*SR); t=np.arange(n)/SR; save(f'realm_crystal_swing{i}',bp(r.normal(size=n),500,3200)*np.exp(-((t-.15)/.08)**2)+.35*bell(n,SC[i],.22,.13,1,r)+.25*crack(n,r,.2,.02)+.22*bell(n,SC[i]*1.5,.18,.19,1,r),.74,.01,.12)
for i,sd in enumerate((51,52,53,54),1):                                     # heavy step
    r=np.random.default_rng(sd); n=int(.45*SR); t=np.arange(n)/SR; save(f'realm_crystal_step{i}',np.tanh(1.3*(np.sin(osc(50+60*np.exp(-t/.02)))*np.exp(-t/.10)*1.3+crack(n,r,0,.02,500,6000)*.7+.22*bell(n,r.uniform(700,1200),.12,.01,1,r))),.8,.001,.1)
for i,sd in enumerate((61,62,63),1):                                        # druid gliding: faint wind chimes
    r=np.random.default_rng(sd); n=int(1.3*SR); x=np.zeros(n)
    for k in range(4): x+=bell(n,SC[r.integers(0,5)]*2,.35,r.uniform(0,.55),r.uniform(.3,.8),r)
    t=np.arange(n)/SR; save(f'realm_crystal_shimmer{i}',x+bp(r.normal(size=n),3000,9000)*np.sin(np.pi*t/1.3)**2*.10,.40,.02,.4)
r=np.random.default_rng(71); n=int(1.8*SR); t=np.arange(n)/SR; f=78+26*np.sin(np.pi*t/1.8)**2; p=osc(f); save('realm_crystal_groan',(np.sin(p)+.6*np.sin(2.01*p)+.45*np.sin(5.4*p+np.sin(p)))*np.sin(np.pi*t/1.8)**1.5+.25*bell(n,523,.7,.35,1,r)+.18*bell(n,784,.6,.8,1,r),.62,.05,.3)
