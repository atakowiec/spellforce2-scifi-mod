"""Military elves: rail shot, armour hits, walker steps and blows, servo, power-down"""
import sound2 as S; from sound2 import *; S.D=OUT+'/snd8'; os.makedirs(S.D,exist_ok=True)
rng=np.random.default_rng; ring=lambda t,f,P,g=1.:g*sum(np.sin(2*np.pi*f*a*t)*np.exp(-t/b)*c for a,b,c in P); T_=lambda d:np.arange(int(d*SR))/SR
def at(x,y,k): k=int(k*SR); m=min(len(y),len(x)-k); x[k:k+m]+=y[:m]; return x
MET=((1,.09,1),(2.76,.05,.6),(5.4,.03,.4))
for i,sd in enumerate((1,2,3,4),1):          # rail shot: charge click, supersonic crack, falling zap, long air tail with a glassy ring
    r=rng(sd); t=T_(1.05); w=r.normal(size=len(t)); u=np.maximum(t-.03,0); on=t>.03; x=on*(bp(w,1500,12000)*np.exp(-u/.010)*1.6+np.sin(osc(140+2600*np.exp(-u/.028)))*np.exp(-u/.075)*.9+np.sin(osc(48+110*np.exp(-u/.03)))*np.exp(-u/.10)*1.2+bp(w,250,2600)*np.exp(-u/.24)*.55+ring(u,(1180,1240,1110,1300)[i-1],((1,.22,.10),(2.71,.12,.06)))); x+=bp(w,4000,9000)*np.exp(-((t-.012)/.008)**2)*.3; save(f'realm_mil_rail{i}',np.tanh(1.5*x),.86,.001,.25)
for i,(f,sd) in enumerate(((520,11),(430,12),(610,13),(370,14)),1): r=rng(sd); t=T_(.32); save(f'realm_mil_hit{i}',ring(t,f,MET)+bp(r.normal(size=len(t)),900,6500)*np.exp(-t/.014)*1.2+np.sin(osc(80+120*np.exp(-t/.02)))*np.exp(-t/.05)*.6,.76,.001,.06)
def servo(d,f0,f1,r): t=T_(d); p=osc(f0+(f1-f0)*np.sin(np.pi*t/d)**2); return (np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3.02*p))*np.sin(np.pi*t/d)**.7*(1+.15*np.sin(2*np.pi*47*t))+bp(r.normal(size=len(t)),1500,5000)*np.sin(np.pi*t/d)*.10
for i,sd in enumerate((21,22,23,24),1):      # walker step: servo, heavy thud, rattling plates
    r=rng(sd); x=np.zeros(int(.62*SR)); at(x,servo(.20,210,330,r)*.16,0); t=T_(.48); at(x,1.5*np.sin(osc(42+75*np.exp(-t/.025)))*np.exp(-t/.11)+bp(r.normal(size=len(t)),120,1500)*np.exp(-t/.05)*1.3+ring(t,r.uniform(240,330),MET,.22),.12); save(f'realm_mil_step{i}',np.tanh(1.3*x),.82,.004,.12)
for i,sd in enumerate((31,32,33),1):         # walker blow
    r=rng(sd); x=np.zeros(int(1.0*SR)); at(x,servo(.26,260,520,r)*.28,0); t=T_(.75); at(x,1.6*np.sin(osc(46+90*np.exp(-t/.03)))*np.exp(-t/.16)+bp(r.normal(size=len(t)),200,4200)*np.exp(-t/.07)*1.5+ring(t,r.uniform(300,460),MET,.5)+ring(t,r.uniform(150,200),MET,.4),.20); save(f'realm_mil_smash{i}',np.tanh(1.5*x),.92,.004,.25)
for i,sd in enumerate((41,42),1): r=rng(sd); x=servo(1.5,150,(300,260)[i-1],r); save(f'realm_mil_servo{i}',x,.42,.05,.4)
for i,(d,sd) in enumerate(((1.5,51),(1.8,52)),1):   # power down and fall
    r=rng(sd); t=T_(d); x=np.sin(osc(520*np.exp(-t/.45)+38))*np.exp(-t/.5)*.5+bp(r.normal(size=len(t)),900,7000)*np.exp(-t/.03)*.8
    for a in(.32,.52,.70,.95): u=T_(.4); at(x,(ring(u,r.uniform(230,560),MET,.55)+np.sin(osc(50+80*np.exp(-u/.03)))*np.exp(-u/.10)*.9+bp(r.normal(size=len(u)),300,3500)*np.exp(-u/.03)*.6)*(1.2-a*.6),a)
    save(f'realm_mil_down{i}',np.tanh(1.3*x),.88,.001,.35)
r=rng(61); t=T_(2.5); x=1.7*np.sin(osc(34+60*np.exp(-t/.08)))*np.exp(-t/.4)+bp(r.normal(size=len(t)),50,900)*np.exp(-t/.35)*2+np.sin(osc(380*np.exp(-t/.6)+30))*np.exp(-t/.7)*.4
for a in(.35,.62,.80,1.2,1.5): u=T_(.6); at(x,(ring(u,r.uniform(140,420),MET,.7)+np.sin(osc(40+70*np.exp(-u/.04)))*np.exp(-u/.16)*1.3+bp(r.normal(size=len(u)),200,3000)*np.exp(-u/.05))*(1.3-a*.5),a)
save('realm_mil_collapse',np.tanh(1.4*x),.95,.001,.5)
