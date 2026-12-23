"""Builder drone: drill bursts, welding, laser, rotor hum, clanks, crash. Quiet, because there are many workers."""
from sound5 import *
def Image_noise(r,n): return np.repeat(r.random(n//900+1),900)[:n]
S.D=OUT+'/snd6'; os.makedirs(S.D,exist_ok=True)
for i in(1,2,3,4):
    r,n,t=st(300+i,1.05); en=np.clip((t-.10)/.12,0,1)*np.clip((.92-t)/.12,0,1); f=52+r.uniform(-4,4); ham=np.clip(np.sin(osc(np.full(n,24.+i)))*3-1.6,0,1); p=osc(f*3*(1+.05*en)); save(f'realm_drone_drill{i}',np.tanh(1.5*((np.sin(p)+.6*np.sin(2.02*p)+.4*np.sin(3*p))*en*.45+bp(r.normal(size=n),500,4200)*en*(.35+.9*ham)+rocks(r,n,t,.2,.95,9)*.6)),.74,.02,.12)
for i in(1,2,3,4):
    r,n,t=st(310+i,.9); g=(np.asarray(Image_noise(r,n))>.42).astype(float); g=lp(g,60); save(f'realm_drone_weld{i}',np.tanh(1.5*(bp(r.normal(size=n),2200,11000)*g*.9*np.clip((.8-t)/.1,0,1)+.35*np.sin(osc(np.full(n,100.)))*g+.3*np.sign(np.sin(osc(np.full(n,100.))))*g*.4+ring(t,.02,r.uniform(500,800),.05)*.35)),.62,.01,.12)
for i in(1,2,3): r,n,t=st(320+i,.62); f=900+500*np.sin(np.pi*t/.62)+60*i; p=osc(f); save(f'realm_drone_laser{i}',(np.sin(p+1.5*np.sin(.5*p))*.7+bp(r.normal(size=n),3000,9000)*.5)*np.sin(np.pi*np.clip(t/.55,0,1))**.7,.55,.02,.1)
for nm,d,f0,lv in(('hover',1.0,88,.40),('hoverfast',.67,118,.44)):
    r,n,t=st(330,d); p=osc(np.full(n,float(f0))); save(f'realm_drone_{nm}',sum(np.sin(q*p+r.uniform(0,6))/q for q in(1,2,3,4,6))*(1+.25*np.sin(osc(np.full(n,float(f0)/4))))+bp(r.normal(size=n),400,2200)*.5,lv,.15,.2)
for i in(1,2,3): r,n,t=st(340+i,.35); save(f'realm_drone_hit{i}',np.tanh(1.2*(ring(t,0,r.uniform(420,640),.07)+.5*bp(r.normal(size=n),1500,8000)*np.exp(-t/.02))),.68,.001,.08)
for i in(1,2): r,n,t=st(350+i,.6); save(f'realm_drone_zap{i}',np.tanh(1.4*(bp(r.normal(size=n),1500,9000)*aft(t,.02,.10)*1.1+thud(t,.02,75,.09)+ring(t,.02,320,.1)*.5)),.78,.005,.12)
for i in(1,2):
    r,n,t=st(360+i,2.4); p=osc(260*np.exp(-t/.55)+34); im=1.05; x=np.sin(p)*np.exp(-np.maximum(t-.2,0)/.5)*.5+.4*np.sin(2*np.pi*9*t)*np.sin(p*1.5)*np.exp(-t/.4); save(f'realm_drone_crash{i}',np.tanh(1.3*(x+thud(t,im,48,.16)*1.5+ring(t,im,r.uniform(230,300),.2)*.8+ring(t,im+.30,410,.12)*.5+ring(t,im+.48,520,.08)*.3+rocks(r,n,t,im,1.7,8,800,6000)*.5+bp(r.normal(size=n),2500,9000)*aft(t,im+.05,.25)*.4)),.85,.005,.5)
