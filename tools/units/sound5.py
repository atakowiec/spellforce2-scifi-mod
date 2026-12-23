"""Magma dwarf sounds: stone, hiss, piston hammer, chain saw, mortar"""
import sound2 as S; from sound2 import *; S.D=OUT+'/snd5'; os.makedirs(S.D,exist_ok=True); V=range(1,5)
def st(sd,d): r=np.random.default_rng(sd); n=int(d*SR); return r,n,np.arange(n)/SR
aft=lambda t,a,d:np.where(t>a,np.exp(-np.maximum(t-a,0)/d),0)
hiss=lambda r,n,t,a,d:bp(r.normal(size=n),3500,12000)*aft(t,a,d)*np.minimum(1,np.maximum(t-a,0)/.03)
def thud(t,a,f=52,d=.14,k=90): u=np.maximum(t-a,0); return np.where(t>a,np.sin(2*np.pi*(f*u-k*.02*(np.exp(-u/.02)-1)))*np.exp(-u/d),0)
def rocks(r,n,t,a,b,m,lo=300,hi=3500):
    x=np.zeros(n)
    for _ in range(m): q=a+(b-a)*r.beta(1.1,2.4); x+=bp(r.normal(size=n),lo*r.uniform(.7,1.6),hi*r.uniform(.6,1.2))*aft(t,q,r.uniform(.012,.05))*r.uniform(.4,1)
    return x
ring=lambda t,a,f,d:sum(np.where(t>a,np.sin(2*np.pi*f*q*np.maximum(t-a,0))*np.exp(-np.maximum(t-a,0)/(d*z)),0)*g for q,z,g in((1,1,1),(2.76,.55,.6),(5.4,.3,.35)))
for i in V: r,n,t=st(100+i,.95); a=.16; save(f'realm_magma_hammer{i}',np.tanh(1.4*(bp(r.normal(size=n),150,1100)*np.exp(-((t-.09)/.07)**2)*.9+thud(t,a)*1.5+rocks(r,n,t,a,a+.03,3)*.9+.40*ring(t,a,r.uniform(240,340),.12)+.45*hiss(r,n,t,a+.04,.22))),.9,.005,.2)
for i in V:                                                                    # chain saw axe: revving motor, burning bite
    r,n,t=st(110+i,.72); a=.17; f=95+75*np.exp(-((t-.15)/.12)**2)+r.uniform(-6,6); p=osc(f); m=np.tanh(2.2*(np.sin(p)+.7*np.sin(2*p+.4)+.5*np.sin(3*p))); save(f'realm_magma_saw{i}',np.tanh(1.3*(lp(m,2600)*np.exp(-((t-.18)/.16)**2)*.8+bp(r.normal(size=n),900,5200)*aft(t,a,.09)*(.6+.4*np.sin(2*p))*1.1+thud(t,a,70,.08)*.8+.35*hiss(r,n,t,a+.03,.16))),.82,.01,.15)
for i in V: r,n,t=st(120+i,.42); save(f'realm_magma_hit{i}',np.tanh(1.3*(thud(t,0,85,.06)*.8+rocks(r,n,t,0,.10,5,500,5200)+.22*hiss(r,n,t,.02,.12))),.76,.001,.1)
for i in(1,2): r,n,t=st(130+i,1.7); save(f'realm_magma_crumble{i}',np.tanh(1.2*(thud(t,.02,46,.28)*1.2+rocks(r,n,t,.02,1.1,24)*.8+.5*hiss(r,n,t,.1,.55))),.88,.002,.45)
for i in V:                                                                    # mortar: deep boom with a long lava roar
    r,n,t=st(140+i,1.6); w=r.normal(size=n); save(f'realm_magma_mortar{i}',np.tanh(1.6*(thud(t,0,38,.30,170)*1.9+bp(w,60,800)*np.exp(-t/.16)*2.2+bp(w,800,5000)*np.exp(-t/.07)*.8+bp(w,120,1300)*(1-np.exp(-t/.05))*np.exp(-t/.5)*.7+.15*ring(t,0,150,.3))),.95,.001,.4)
for i in(1,2): r,n,t=st(150+i,1.6); k=t/1.6; p=osc(48+60*k**2); save(f'realm_magma_charge{i}',(np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3.02*p))*k**1.3*.8+bp(r.normal(size=n),200,1800)*k**2*.7,.55,.1,.05)
for i in(1,2,3): r,n,t=st(160+i,.6); save(f'realm_magma_metal{i}',np.tanh(1.2*(ring(t,0,r.uniform(190,290),.16)+thud(t,0,60,.10)+rocks(r,n,t,0,.15,4)*.6)),.8,.001,.15)
r,n,t=st(170,2.6); save('realm_magma_wreck',np.tanh(1.4*(thud(t,0,34,.4,150)*1.7+bp(r.normal(size=n),50,900)*np.exp(-t/.35)*1.8+rocks(r,n,t,.1,1.7,26)*.7+.3*ring(t,.35,170,.35)+.25*ring(t,.9,230,.3)+.5*hiss(r,n,t,.3,.8))),.95,.001,.7)
r,n,t=st(180,2.0); p=osc(np.full(n,41.)*(1+.02*np.sin(2*np.pi*2.5*t))); x=lp(np.tanh(.6*sum(np.sin(k*p+r.uniform(0,6))/k**.8 for k in range(1,9))),900); c=np.zeros(n)
for k in range(0,n-2600,int(.1*SR)): c[k:k+2600]+=bp(r.normal(size=2600),500,2600)*np.exp(-np.arange(2600)/420)*r.uniform(.5,1)
save('realm_magma_treads',x+.4*c+.25*bp(r.normal(size=n),40,300),.55,.2,.35)
for i in(1,2): r,n,t=st(190+i,1.4); w=r.normal(size=n); save(f'realm_magma_boulder{i}',bp(w,180,1500)*(1-np.exp(-t/.08))*np.exp(-t/.55)*(1+.35*np.sin(2*np.pi*17*t))+.35*bp(w,2500,9000)*np.exp(-t/.3)+rocks(r,n,t,0,.9,12,2000,9000)*.25,.6,.03,.5)
