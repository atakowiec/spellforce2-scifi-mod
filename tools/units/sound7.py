"""Living Star: burning blade swings, armour like a great bell, heavy hot steps, plasma wings, charge, slam, collapse of a star"""
from sound5 import *; S.D=OUT+'/snd7'; os.makedirs(S.D,exist_ok=True)
fire=lambda r,n,t,e:(bp(r.normal(size=n),70,650)*1.3+bp(r.normal(size=n),650,3800)*.6*(1+.5*np.sin(osc(np.full(n,13.)))))*e
bel=lambda t,a,f,d:sum(np.where(t>a,np.sin(2*np.pi*f*q*np.maximum(t-a,0))*np.exp(-np.maximum(t-a,0)/(d*z)),0)*g for q,z,g in((.5,1.3,.5),(1,1,1),(1.19,.8,.6),(1.5,.7,.5),(2.0,.55,.55),(2.74,.4,.35),(4.1,.25,.2)))
for i in V:
    r,n,t=st(400+i,1.5); c=.30; e=np.exp(-((t-c)/.17)**2); f=70+90*e+i*4; h=np.sin(osc(f))+.6*np.sin(osc(2*f))+.4*np.sin(osc(3.01*f)); save(f'realm_star_swing{i}',np.tanh(1.5*(h*e*.75+fire(r,n,t,e*1.1)+thud(t,c+.14,40,.22,140)*1.5+bel(t,c+.14,r.uniform(210,280),.35)*.28+rocks(r,n,t,c+.14,.95,8)*.45)),.94,.02,.35)
for i in V: r,n,t=st(410+i,1.0); save(f'realm_star_hit{i}',np.tanh(1.2*(bel(t,0,r.uniform(260,360),.35)*.8+thud(t,0,70,.08)*.7+bp(r.normal(size=n),1800,8000)*np.exp(-t/.015)*.7)),.78,.001,.3)
for i in V: r,n,t=st(420+i,.9); save(f'realm_star_step{i}',np.tanh(1.5*(thud(t,0,36+i,.17,150)*1.6+rocks(r,n,t,0,.18,4,150,1800)*.6+.28*hiss(r,n,t,.04,.25)+bel(t,0,150,.18)*.12)),.88,.001,.25)
for i in V: r,n,t=st(430+i,1.0); e=np.sin(np.pi*np.clip(t/.85,0,1))**2; save(f'realm_star_wing{i}',fire(r,n,t,e)*.7+.35*np.sin(osc(120+90*e))*e,.50,.05,.2)
r,n,t=st(440,2.0); q=t/2.0; p=osc(55*2**(2.2*q**1.5)); save('realm_star_charge',np.tanh(1.3*((np.sin(p)+.5*np.sin(1.5*p)+.4*np.sin(2.01*p))*q**1.2*.8+fire(r,n,t,q**2)*.7+bel(t,.0,440,1.5)*q*.15)),.80,.15,.05)
for i in(1,2): r,n,t=st(450+i,2.6); save(f'realm_star_slam{i}',np.tanh(1.7*(thud(t,0,31,.45,200)*2.2+fire(r,n,t,np.exp(-t/.30))*1.6+bp(r.normal(size=n),900,7000)*np.exp(-t/.06)*.9+bel(t,.0,130,.8)*.35+rocks(r,n,t,.05,1.6,20)*.6+.4*hiss(r,n,t,.15,.7))),.97,.001,.8)
r,n,t=st(460,4.2); p=osc(200*np.exp(-t/1.1)+28); im=2.32; save('realm_star_die',np.tanh(1.5*((np.sin(p)+.5*np.sin(2.02*p)+.3*np.sin(3.1*p))*np.exp(-t/1.3)*.7+fire(r,n,t,np.exp(-((t-.5)/.5)**2)+1.3*aft(t,im,.5))+thud(t,im,30,.6,190)*2.0+bel(t,im,120,1.0)*.5+bel(t,im+.25,300,.5)*.3+bel(t,im+.45,390,.4)*.22+rocks(r,n,t,im,3.8,22)*.6)),.97,.02,1.0)
