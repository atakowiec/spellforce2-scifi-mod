"""Void Thrall sounds: dark hum, rune weld, drill, sickle beam, clanks, collapse into the rift"""
from sound6 import *
S.D=OUT+'/snd9'; os.makedirs(S.D,exist_ok=True)
bell=lambda t,a,f,d:sum(np.where(t>a,np.sin(2*np.pi*f*q*np.maximum(t-a,0))*np.exp(-np.maximum(t-a,0)/(d*z)),0)*g for q,z,g in((1,1,1),(1.19,.9,.6),(2.02,.6,.45),(2.98,.4,.3)))
for i in(1,2,3,4):
    r,n,t=st(400+i,1.05); en=np.clip((t-.10)/.12,0,1)*np.clip((.92-t)/.12,0,1); p=osc(np.full(n,44.+2*i)); ham=np.clip(np.sin(osc(np.full(n,17.+i)))*3-1.4,0,1); save(f'pact_thrall_drill{i}',np.tanh(1.5*((np.sin(p)+.5*np.sin(3.01*p)+.35*np.sin(5.02*p))*en*.5+bp(r.normal(size=n),300,2600)*en*(.3+.9*ham)+rocks(r,n,t,.2,.95,9)*.6+.10*bell(t,.12,520+30*i,.35))),.74,.02,.12)
for i in(1,2,3,4): r,n,t=st(410+i,.9); g=lp((np.asarray(Image_noise(r,n))>.5).astype(float),50); save(f'pact_thrall_weld{i}',np.tanh(1.4*(bp(r.normal(size=n),1500,7000)*g*.7*np.clip((.8-t)/.1,0,1)+.30*bell(t,.02,r.uniform(330,470),.30)+.22*np.sin(osc(140+60*np.sin(2*np.pi*5*t)))*g)),.60,.01,.12)
for i in(1,2,3): r,n,t=st(420+i,.62); f=520-260*t/.62+40*i; p=osc(f); save(f'pact_thrall_beam{i}',(np.sin(p+2.2*np.sin(.5*p))*.6+.4*bell(t,.02,780+60*i,.2)+bp(r.normal(size=n),1800,6000)*.35)*np.sin(np.pi*np.clip(t/.55,0,1))**.7,.55,.02,.1)
for nm,d,f0,lv in(('hover',1.0,55,.40),('hoverfast',.66667,72,.44)): r,n,t=st(430,d); p=osc(np.full(n,round(f0*d)/d)); q=osc(np.full(n,round(f0*1.5*d)/d)); save(f'pact_thrall_{nm}',np.sin(p)+.6*np.sin(q)+.35*np.sin(2*p+1)+.25*np.sin(3*q)*(1+.4*np.sin(2*np.pi*2/d*t))+bp(r.normal(size=n),200,900)*.35,lv,.15,.2)
for i in(1,2,3): r,n,t=st(440+i,.40); save(f'pact_thrall_hit{i}',np.tanh(1.2*(bell(t,0,r.uniform(240,360),.09)+.5*bp(r.normal(size=n),900,5000)*np.exp(-t/.025))),.68,.001,.08)
for i in(1,2): r,n,t=st(450+i,.6); save(f'pact_thrall_zap{i}',np.tanh(1.4*(bp(r.normal(size=n),700,5000)*aft(t,.02,.10)+thud(t,.02,62,.10)+bell(t,.02,300,.14)*.5)),.78,.005,.12)
for i in(1,2):
    r,n,t=st(460+i,2.4); p=osc(180*np.exp(-t/.6)+28); im=1.05; x=np.sin(p)*np.exp(-np.maximum(t-.2,0)/.6)*.6+bp(r.normal(size=n),150,1200)*np.clip(t/im,0,1)**2*(t<im)*.5; save(f'pact_thrall_crash{i}',np.tanh(1.3*(x+thud(t,im,44,.2)*1.5+bell(t,im,r.uniform(150,200),.35)*.6+bell(t,im+.32,330,.15)*.4+rocks(r,n,t,im,1.7,10,600,4500)*.55)),.85,.005,.5)
