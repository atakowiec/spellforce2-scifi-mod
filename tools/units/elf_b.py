"""Military elven buildings (stealth forces): Elen Shrine, Eldar Grove (overlay), Elven Fortress, HQ and tower upgrades.  python elf_b.py [shrine grove fortress hq tower]"""
from kit_b import *; elf(); PAN.update({HULL:(.85,1.7),ACC:(.85,1.7),CONC:(.55,1.1)})
pol=lambda r,a,z=0:A3(r*np.cos(np.radians(a)),r*np.sin(np.radians(a)),z)
def claw(m,r,z,h,w=.30,a=0,bulge=1.35,tip=.35,mat=HULL,band=True):
    """curved armoured prong standing at radius r, bending back to the axis"""
    with m.at(a=a):
        P=[A3(0,-r*f,z+h*t) for t,f in((0,1.),(.22,bulge),(.50,bulge*1.02),(.76,bulge*.80),(1.,tip))]; m.arm(P,[w,w*1.05,w*.92,w*.62,w*.12],[w*.62,w*.72,w*.60,w*.42,w*.10],[DARK,mat,mat,ORNG],8,3.2,seam=(1,2,3))
        if band: m.arm([P[1]+[0,-w*.60,0],P[2]+[0,-w*.62,0],P[2]*.35+P[3]*.65+[0,-w*.52,0]],[w*.30,w*.34,w*.10],.05,GLOW,4,2.,low=False)
def reactor(m,r,h,n=3,a0=0,big=1.,mat=GLOW,claws=True,**k):
    """crystal core in a bronze socket, held by armoured prongs. Base at z = 0"""
    m.vert([(-.1,r*1.15,r*1.15),(.10,r*1.25,r*1.25),(.30,r*1.10,r*1.10)],B,DARK,n=14,p=2.,caps=(None,DARK)); m.vert([(.26,r*.95,r*.95),(.34,r*1.02,r*1.02),(.50,r*.98,r*.98),(.62,r*.72,r*.72)],B,ORNG,n=14,p=2.,caps=(None,DARK),seam=(1,))
    m.arm([(0,0,.45),(0,0,.45+h*.28),(0,0,.45+h*.62),(0,0,.45+h)],[r*.34*big,r*.60*big,r*.46*big,.01],[r*.34*big,r*.60*big,r*.46*big,.01],mat,6,2.,crease=10)
    for i in range(3): q=pol(r*.55,a0+60+120*i,.5); m.arm([q,q*[1.25,1.25,1]+UP*h*.22,q*[1.35,1.35,1]+UP*h*.42],[r*.13,r*.20,.01],[r*.13,r*.20,.01],mat,5,2.,crease=10,low=False)
    if claws: m.around(n,lambda i:claw(m,r*1.02,.05,h*1.0,r*.42,**k),a0)
def dish(m,o,d,R):
    """radar dish looking along d"""
    d=nrm(d); o=np.asarray(o,float); X=nrm(np.cross(d,UP)); Y=np.cross(X,d); t=np.arange(12)*np.pi/6; rg=lambda r,z:o+d*z+np.cos(t)[:,None]*r*X+np.sin(t)[:,None]*r*Y
    m.shell([rg(R*.20,-R*.30),rg(R*.30,-R*.22),rg(R*.78,.02),rg(R,R*.26),rg(R*1.03,R*.32)],B,[DARK,HULL,HULL,ORNG],(DARK,None),seam=(2,)); cl=lambda r,z:np.r_[rg(r,z),rg(r,z)[:1]]; m.sheet([cl(R*1.02,R*.32),cl(R*.72,R*.12),cl(R*.40,.02),cl(R*.02,-R*.02)],B,STEEL,.02,away=o-d*20,mats=lambda q:(ACC,STEEL,GLOW)[q[0]] if q[0]<2 or R<.4 else ORNG)
    for i in range(3): m.rod(rg(R*.92,R*.26)[i*4],o+d*R*.78,.025*R/.6,B,DARK,5)
    m.rod(o+d*R*.62,o+d*R*.90,.09*R,B,ORNG,6); m.rod(o+d*R*.90,o+d*R*.98,.055*R,B,GLOW,6)
def mast(m,x,y,z,h,r=.05,yards=((.55,.30),(.72,.20))):
    m.rod((x,y,z),(x,y,z+h),r,B,DARK,6,r1=r*.45); m.rod((x,y,z),(x,y,z+h*.12),r*2,B,ORNG,6); m.rod((x,y,z+h),(x,y,z+h+.12),r*1.3,B,GLOW,6)
    for t,w in yards: m.rod((x-w,y,z+h*t),(x+w,y,z+h*t),r*.55,B,STEEL,5)
def railgun(m,L=2.3,k=1.):
    """long rifle barrel along -y from the origin"""
    m.tube((0,.35*k,0),(0,-.75*k,0),[(0,.17*k,.20*k),(.15,.24*k,.28*k),(.75,.22*k,.25*k),(1,.15*k,.16*k)],B,HULL,10,3.2,(0,0,1),(DARK,DARK),seam=(1,2)); m.bx((0,-.15*k,.26*k),(.14*k,.75*k,.10*k),DARK); m.tube((0,-.7*k,0),(0,-L,0),[(0,.105*k,.105*k),(1,.075*k,.075*k)],B,STEEL,8,2.,(0,0,1))
    for i in range(4): y=-(.88*k+(L-.75*k)*.20*i); m.rod((0,y,0),(0,y-.10*k,0),.155*k,B,(GLOW,ORNG)[i%2],8)
    m.tube((0,-L+.42*k,0),(0,-L-.08*k,0),[(0,.12*k,.12*k),(.2,.18*k,.18*k),(1,.17*k,.17*k)],B,DARK,8,2.6,(0,0,1),(DARK,GLOW)); [m.bx((q*.13*k,-(.75*k+(L-.75*k)*.38),0),(.045*k,(L-.75*k)*.75,.09*k),DARK) for q in(-1,1)]
def portal(m,w,h,y,d,lintel=True):
    """armoured gate: chamfered frame, dark door leaves with light strips. Front face at y"""
    P=lambda w,h,c:[(-w,0),(w,0),(w,h-c*1.15),(w-c,h),(-w+c,h),(-w,h-c*1.15)]
    m.prism(P(w*1.34,h*1.20,w*.62),-y-d,-y,fy(),B,HULL,.0,scale1=.95,det=None); m.prism(P(w*1.08,h*1.03,w*.52),-y-.02,-y+.06,fy(),B,DARK,.0,scale1=.98)
    m.prism(P(w*.94,h*.95,w*.46),-y+.055,-y+.075,fy(),B,GLOW,.0); m.prism(P(w*.86,h*.90,w*.42),-y+.07,-y+.10,fy(),B,ACC,.0,det='panel')
    for q in(-1,1):
        m.prism([(q*.07*w,h*.06),(q*.72*w,h*.06),(q*.72*w,h*.34),(q*.07*w,h*.34)],-y+.095,-y+.125,fy(),B,DARK,.0,det='vent'); m.prism([(q*.07*w,h*.46),(q*.60*w,h*.46),(q*.60*w,h*.53),(q*.07*w,h*.53)],-y+.095,-y+.12,fy(),B,GLOW,.0); m.prism([(q*.07*w,h*.60),(q*.42*w,h*.60),(q*.42*w,h*.67),(q*.07*w,h*.67)],-y+.095,-y+.12,fy(),B,GLOW,.0)
        m.prism([(q*w*1.10,.10),(q*w*1.30,.10),(q*w*1.30,h*.70),(q*w*1.10,h*.78)],-y-.05,-y+.10,fy(),B,ORNG,.0,det='panel')
    if lintel: m.prism([(-w*.72,h*1.06),(w*.72,h*1.06),(w*.52,h*1.30),(0,h*1.40),(-w*.52,h*1.30)],-y-.10,-y+.12,fy(),B,TEAM,.0,det='panel'); m.prism([(-w*.16,h*1.14),(0,h*1.05),(w*.16,h*1.14),(0,h*1.30)],-y+.10,-y+.17,fy(),B,GLOW,.0)
def visor(m,cy,R,z,h,a0,a1,k=11,ey=1.,hood=.60,mull=5,p=2.5):
    """glowing window band in a round wall with an armoured brow over it; the wall is a superellipse like in vert()"""
    def ar(R,a0,a1,z):
        t=np.radians(np.linspace(a0,a1,k)); c,s_=np.cos(t),np.sin(t); return np.c_[np.sign(c)*np.abs(c)**(2/p)*R,cy+np.sign(s_)*np.abs(s_)**(2/p)*R*ey,np.full(k,z)]
    A=(0,cy,z); m.sheet([ar(R*1.03,a0,a1,z),ar(R*1.0,a0,a1,z+h)],B,GLOW,.05,away=A); m.sheet([ar(R*1.03,a0-3,a1+3,z-.26),ar(R*1.09,a0-3,a1+3,z-.10),ar(R*1.07,a0-3,a1+3,z+.03)],B,ORNG,.16,away=A,rim=DARK)
    m.sheet([ar(R*.80,a0-9,a1+9,z+h+.40),ar(R*1.02,a0-9,a1+9,z+h+.24),ar(R*1.03+hood*.72,a0-5,a1+5,z+h+.08),ar(R*1.03+hood*.86,a0-3,a1+3,z+h-.05)],B,HULL,.12,away=(0,cy,z-1),rim=DARK,back=True,seam=(1,2),mats=lambda q:TEAM if q[0]==1 and q[1] in(k//2-1,k//2-2,k//2) else HULL)
    for q in ar(R*1.03,a0,a1,z+h/2)[1:-1:2]: m.bx(q,(.07,.12,h),DARK)
def vent(m,w,h,O,X,Z,n,mat=DARK): m.plate([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],O,X,Z,n,B,mat,.05,0.,'vent',.94)
def lampost(m,x,y,h=1.0): m.arm([(x,y,.0),(x,y,h*.55),(x,y,h)],[.17,.12,.09],[.17,.12,.09],[DARK,HULL],6,2.6,caps=(None,DARK)); m.rod((x,y,h),(x,y,h+.10),.13,B,ORNG,6); m.arm([(x,y,h+.08),(x,y,h+.24),(x,y,h+.48)],[.05,.10,.01],[.05,.10,.01],GLOW,5,2.,crease=10)
# ------------------------------------------------------------------ Elen Shrine: stealth operations dome
def shrine(m):
    m.slab(ng(3.15,14),-.15,.16,CONC,.06); m.slab(ng(2.92,14),.14,.26,DARK); m.ring((0,0,.255),UP,2.66,.05,.05,GLOW,28)
    m.stack([(-.95,-3.30),(.95,-3.30),(.95,-2.4),(-.95,-2.4)],[(-.12,0),(.20,.0)],DARK,caps=(None,STEEL)); [m.bx((0,-3.18+.18*i,.215),(1.5,.05,.03),ORNG if i==0 else DARK) for i in range(4)]
    m.vert([(.2,2.02,1.98,.12),(.62,2.24,2.18,.12),(1.25,2.30,2.24,.12),(2.05,2.12,2.06,.14),(2.75,1.72,1.68,.18),(3.18,1.30,1.28,.20),(3.42,1.02,1.02,.22)],B,[ACC,ACC,HULL,HULL,HULL,DARK],n=20,p=2.5,caps=(None,DARK),seam=(2,3,4,5)); m.vert([(1.12,2.33,2.27,.12),(1.24,2.36,2.30,.12),(1.34,2.33,2.27,.12)],B,ORNG,n=20,p=2.5)
    visor(m,.13,2.13,1.80,.52,-158,-22,13,ey=.975,hood=.14)
    portal(m,.86,1.72,-2.62,1.1)
    def side():
        # barracks capsule
        m.tube((2.42,-1.55,.98),(2.42,1.95,.98),[(0,.36,.38),(.05,.58,.62),(.16,.70,.74),(.40,.72,.76),(.60,.72,.76),(.84,.70,.74),(.95,.58,.62),(1,.36,.38)],B,[DARK,HULL,HULL,TEAM,HULL,HULL,DARK],14,2.8,(0,0,1),(GLOW,DARK),seam=(2,3,4,5)); m.stack(rc(.62,1.62,.25)+[2.42,.2],[(.1,0),(.62,.12)],DARK)
        for y in(-.75,.0,.95): m.arm([(2.05,y,1.68),(2.45,y,1.80),(2.86,y,1.62),(3.10,y,1.15),(3.10,y,.72),(2.95,y,.2)],[.12]*6,[.05,.06,.07,.07,.07,.10],ORNG if y else DARK,6,4.,side=(0,1,0))
        vent(m,.62,.34,(3.13,.48,1.06),(0,1,0),(0,0,1),(1,0,.05)); m.plate([(-.20,0),(.20,0),(.20,.09),(-.20,.09)],(3.145,-.38,1.10),(0,1,0),(0,0,1),(1,0,0),B,GLOW,.03,0.,None)
        # swept stealth fin
        m.sheet([[(1.80,-.10,2.20),(1.86,.75,2.15),(1.70,1.75,1.95)],[(2.12,.55,3.15),(2.10,1.20,3.02),(1.95,1.95,2.80)],[(2.42,1.45,4.15),(2.38,1.80,4.02),(2.30,2.20,3.90)]],B,HULL,.09,away=(-6,1,3),rim=ORNG,back=ACC,mats=lambda q:TEAM if q==(1,0) else HULL if q[1]==0 else ACC,seam=(1,)); m.plate([(-.12,-.42),(.12,-.42),(.05,.40),(-.05,.40)],(2.13,.93,2.70),(0,.95,-.1),(.18,.45,.9),(1,0,-.2),B,GLOW,.05,0.,None)
        lampost(m,1.62,-2.86,.95); m.plate([(-.20,-.62),(.20,-.62),(.20,.45),(0,.62),(-.20,.45)],(1.50,-2.36,1.25),(.93,.36,0),(0,0,1),(.36,-.93,0),B,TEAM,.06,0.,'panel')
    m.both(side)
    with m.at(0,.22,3.38): reactor(m,.72,2.45,3,60,bulge=1.42,tip=.42)
    # power unit at the back: two shielded cells and cables
    m.stack(rc(1.25,.62,.22)+[0,2.42],[(.1,0),(1.25,.0),(1.62,.22)],HULL,caps=(None,DARK),seam=(1,)); [m.vert([(1.0,.22,.22,2.62),(1.2,.27,.27,2.62),(1.95,.27,.27,2.62),(2.1,.2,.2,2.62)],B,[ORNG,GLOW,ORNG],x=q*.55,n=8,p=2.,caps=(None,DARK)) for q in(-1,1)]; [vent(m,.8,.55,(q*.55,3.05,.72),(1,0,0),UP,(0,1,0)) for q in(-1,1)]
    m.path([(.98,2.6,1.3),(1.55,2.55,1.45),(1.75,2.05,1.9),(1.5,1.4,2.4)],.075,B,DARK); m.path([(-.98,2.6,1.3),(-1.55,2.55,1.45),(-1.75,2.05,1.9),(-1.5,1.4,2.4)],.075,B,DARK)
    mast(m,0,1.42,2.7,3.3,.055); m.rod((-1.30,.95,2.7),(-1.42,1.05,3.35),.11,B,DARK,6); dish(m,(-1.45,1.05,3.48),(-.6,-.45,.55),.50)
# ------------------------------------------------------------------ Eldar Grove: mechanical trees over the shrine, laboratory tanks
def leaf(m,o,d,L,w,up=UP,mats=(HULL,ACC),vein=GLOW):
    """armoured leaf: curved pointed panel with a glowing vein"""
    d=nrm(d); s=nrm(np.cross(d,up)); n=nrm(np.cross(s,d)); o=np.asarray(o,float); P=[]
    for t,f,b in((0,.22,0),(.18,.72,.10),(.45,1.,.15),(.75,.62,.05),(1.,.04,-.16)): P.append([o+d*L*t+n*(L*b-abs(x)**1.5*w*.35)+s*x*w*f for x in(-1,-.5,0,.5,1)])
    m.sheet(P,B,mats[0],.07,away=o+d*L*.5-n*3,rim=ORNG,back=DARK,mats=lambda q:mats[0] if q[1] in(0,3) else mats[1],seam=(1,2,3)); V=[np.asarray(p[2])+n*.035 for p in P]; m.arm(V[:4],[.05,.06,.05,.02],.035,vein,4,2.,low=False,side=s)
def tank(m,x,y,h=1.9,r=.42,mat=HOT):
    with m.at(x,y): m.vert([(.0,r*1.35,r*1.35),(.22,r*1.35,r*1.35),(.34,r*1.1,r*1.1)],B,DARK,n=10,p=2.4,caps=(None,DARK)); m.vert([(.30,r*1.12,r*1.12),(.48,r*1.12,r*1.12)],B,ORNG,n=10,p=2.); m.vert([(.44,r*.9,r*.9),(h*.6,r*.95,r*.95),(h*.92,r*.9,r*.9)],B,mat,n=10,p=2.); m.vert([(h*.88,r*1.12,r*1.12),(h,r*1.12,r*1.12),(h*1.12,r*.8,r*.8),(h*1.18,r*.35,r*.35)],B,[ORNG,HULL,HULL],n=10,p=2.,caps=(None,DARK)); m.around(3,lambda i:m.arm([(0,-r*1.10,.3),(0,-r*1.20,h*.6),(0,-r*1.08,h*.95)],.07,.06,HULL,6,4.),20)
def grove(m):
    def tree(i):
        # trunk grows outwards and bends over the dome
        T=[A3(0,-4.05,0),A3(0,-4.12,1.1),A3(0,-4.02,2.5),A3(0,-3.62,3.9),A3(0,-2.85,5.2),A3(0,-1.95,6.25),A3(0,-1.42,6.95)]; m.arm(T,[.44,.34,.31,.27,.23,.19,.13],[.40,.31,.28,.25,.21,.17,.12],[ACC,HULL,HULL,DARK,HULL,HULL],10,2.8,caps=(None,DARK),seam=(1,2,3,4,5))
        m.slab(ng(.62,8)+[0,-4.05],-.05,.30,DARK,.08); m.ring((0,-4.05,.32),UP,.50,.07,.10,ORNG,12)
        for k,(t,w) in enumerate(((1.0,.40),(3.9,.33))): j=[q for q in range(6) if T[q][2]<=t+1.2][-1]; 
        for q in(1,3): d=nrm(T[q+1]-T[q-1]); m.tube(T[q]-d*.09,T[q]+d*.09,[(0,.30+.11*(q==1),.28+.11*(q==1)),(.5,.42-.04*q,.40-.04*q),(1,.30+.08*(q==1),.28+.08*(q==1))],B,ORNG,10,2.6,(0,-1,.01))
        for sx in(-1,1): m.arm([(sx*.30,-4.45,.0),(sx*.26,-4.40,.75),(sx*.10,-4.32,1.45)],[.12,.11,.05],[.12,.10,.05],DARK,6,3.); m.path([(sx*.36,-3.85,.2),(sx*.42,-3.95,1.2),(sx*.36,-3.85,2.3),(sx*.24,-3.5,3.3)],.05,B,DARK)
        m.arm([T[1]+[0,-.32,.1],T[2]+[0,-.30,-.2],T[2]+[0,-.27,.55]],[.07,.09,.03],.05,GLOW,4,2.)
        # canopy
        def shield(off,w,z0,z1,mats,gl=True,bend=.42):
            Tz=[t[2] for t in T]; G=[]
            for t,f in((0,.10),(.14,.62),(.36,1.),(.62,.92),(.84,.55),(1.,.05)):
                z=z0+(z1-z0)*t; y=np.interp(z,Tz,[q[1] for q in T]); dy=(np.interp(z+.1,Tz,[q[1] for q in T])-y)/.1; n=nrm([0,-1,dy]); G.append([A3(0,y,z)+n*(off+.10*np.sin(np.pi*t)-bend*abs(x)**1.7*w*f)+A3(x*w*f,0,0) for x in(-1,-.5,-.16,.16,.5,1)])
            m.sheet(G,B,HULL,.09,away=T[3]+[0,6,0],rim=ORNG,back=DARK,mats=mats,seam=(2,4)); 
            if gl: [m.arm([np.asarray(G[r][i])+[0,-.03,0] for r in(1,2,3,4)],[.04,.05,.05,.02],.035,GLOW,4,2.,low=False) for i in(2,3)]
        shield(.44,.86,1.75,5.75,lambda q:TEAM if q[1]==2 else HULL if q[1] in(1,3) else ACC)
        for q in(-1,1):
            with m.at(a=q*7.5): shield(.20,.62,2.5,5.0,lambda q:ACC,False,.2)
        for z in(2.4,3.7): m.rod((0,-3.85,z),(0,-4.35+.25*(z>3),z),.13,B,ORNG,6)
    m.around(3,tree,85)
    m.ring((0,0,7.02),UP,1.42,.13,.17,[ORNG,DARK,ORNG,DARK],28); m.ring((0,0,7.02),UP,1.28,.03,.11,GLOW,28)
    def pr(i): m.arm([(0,-1.42,7.05),(0,-1.30,7.55),(0,-.80,8.15)],[.13,.12,.02],[.09,.08,.02],HULL,6,3.); m.arm([(0,-1.30,6.95),(0,-1.18,6.55),(0,-.95,6.25)],[.10,.08,.02],[.07,.06,.02],HOT,4,2.,crease=10)
    m.around(4,pr,0)
    for a,h in((50,1.55),(118,1.85),(140,1.55),(-70,1.85),(-93,1.85),(-116,1.55)): x,y,_=A3(0,-3.78,0)@rz(a); tank(m,x,y,h,.36); q=A3(0,-3.55,.1)@rz(a+9); m.path([(x,y,.12),q*[1.05,1.05,1],A3(0,-3.1,.12)@rz(a+14)],.08,B,DARK)
    tank(m,-.55,3.72,2.2,.46)
# ------------------------------------------------------------------ Elven Fortress: stealth command bastion
def fortress(m):
    P=[(-1.5,-3.05),(1.5,-3.05),(3.35,-1.55),(3.35,1.75),(1.9,3.25),(-1.9,3.25),(-3.35,1.75),(-3.35,-1.55)]
    m.slab(outset(P,.12),-.15,.22,CONC,.05); m.stack(P,[(.2,.05),(.55,0),(1.45,.42),(1.62,.62)],[DARK,HULL,DARK],caps=(None,ACC),seam=(1,2)); m.stack(P,[(.62,-.03),(.74,.02)],GLOW)
    m.both(lambda:[m.plate([(-w,-.42),(w,-.42),(w*.82,.40),(-w*.82,.40)],o,X,(0,0,1) if 0 else Z,n,B,mt,.08,0.,dt) for w,o,X,Z,n,mt,dt in((.95,(3.13,.1,1.05),(0,1,0),(-.42,0,.9),(1,0,.46),TEAM,'panel'),(.75,(2.28,-2.12,1.05),(.78,.63,0),(-.26,.33,.9),(.63,-.78,.46),ACC,'vent'),(.75,(2.50,2.38,1.05),(-.7,.7,0),(-.3,-.3,.9),(.7,.7,.46),HULL,'panel'))])
    # command tower: a tall sail, leaning back
    m.vert([(1.5,1.72,1.80,.25),(2.3,1.62,1.72,.28),(3.5,1.52,1.62,.32),(4.7,1.36,1.50,.40),(5.55,1.18,1.36,.48),(6.3,.92,1.16,.60),(6.85,.60,.86,.72)],B,[DARK,HULL,HULL,HULL,HULL,HULL],n=18,p=2.7,caps=(None,DARK),seam=(1,2,3,4,5)); m.vert([(3.42,1.58,1.68,.32),(3.56,1.60,1.70,.32),(3.68,1.55,1.65,.33)],B,ORNG,n=18,p=2.7)
    visor(m,.40,1.37,4.55,.62,-162,-18,11,ey=1.11,hood=.12,p=2.7)
    # reactor chamber in the chest
    m.prism([(-.72,2.35),(.72,2.35),(.86,2.75),(.70,4.25),(-.70,4.25),(-.86,2.75)],1.10,1.56,fy(),B,DARK,.0); 
    with m.at(0,-1.52,2.28,k=1.): m.arm([(0,0,.12),(0,0,.75),(0,0,1.35),(0,0,2.0)],[.18,.40,.30,.01],[.18,.40,.30,.01],GLOW,6,2.,crease=10); [m.arm([(q*.62,.05,-.05),(q*.74,-.32,.75),(q*.62,-.30,1.45),(q*.22,-.02,2.15)],[.12,.13,.11,.05],[.13,.13,.12,.05],ORNG if 0 else HULL,8,3.,seam=(1,2)) for q in(-1,1)]; m.stack(rc(.60,.34,.12)+[0,-.02],[(-.22,.0),(.10,.08)],ORNG,caps=(None,DARK))
    portal(m,.98,1.80,-3.16,1.4); m.stack([(-1.05,-3.75),(1.05,-3.75),(1.05,-3.0),(-1.05,-3.0)],[(-.12,0),(.20,0)],DARK,caps=(None,STEEL)); [m.bx((0,-3.62+.2*i,.215),(1.7,.055,.03),ORNG if i==0 else DARK) for i in range(3)]
    def side():
        # pauldron over the tower shoulder
        dome(m,(1.32,.35,4.02),(.62,0,.80),(1,0,-.4),(1.15,1.28,.72),B,HULL,0,96,-180,180,r=5,k=14,th=.10,rim=ORNG,seam=(2,3),mats=lambda q:(TEAM,HULL,HULL,ACC)[q[0]])
        # sniper turret
        with m.at(2.45,-1.30,0):
            m.vert([(1.3,.86,.86),(1.6,.80,.80),(2.7,.66,.66),(2.95,.82,.82),(3.12,.84,.84)],B,[DARK,HULL,ORNG,DARK],n=12,p=2.4,caps=(None,DARK),seam=(1,)); m.around(4,lambda i:m.arm([(0,-.86,1.45),(0,-.80,2.1),(0,-.80,2.9)],[.13,.10,.12],[.09,.08,.09],ACC,6,3.),45); vent(m,.34,.62,(0,-.75,2.12),(1,0,0),(0,.12,1),(0,-1,.12))
            with m.at(0,0,3.12,-14): m.vert([(.0,.56,.60),(.14,.74,.82,.05),(.42,.70,.80,.08),(.66,.42,.52,.14)],B,[DARK,HULL,HULL],n=12,p=2.6,caps=(None,DARK),seam=(1,2)); m.bx((0,-.68,.28),(.34,.18,.14),GLOW)
            with m.at(0,-.35,3.44,-14,M=np.array([[1.,0,0],[0,.985,-.17],[0,.17,.985]])@rz(-14)): railgun(m,1.95,1.1)
        # rear reactor pylon
        with m.at(2.32,1.72,0): m.stack(ng(.84,8),[(1.3,0),(2.35,.14),(2.62,-.02),(2.80,.04)],[HULL,ORNG,DARK],caps=(None,DARK),seam=(1,)); vent(m,.46,.60,(.76,0,1.85),(0,1,0),(-.12,0,1),(1,0,.12))
        with m.at(2.32,1.72,2.78): reactor(m,.52,2.25,3,20,bulge=1.4,tip=.45)
        # swept tail fin
        m.sheet([[(.55,1.75,3.6),(.75,2.35,3.4),(.95,2.95,3.0)],[(.55,1.85,5.2),(.85,2.45,5.0),(1.10,3.05,4.7)],[(.50,1.75,6.5),(.88,2.55,6.6),(1.22,3.30,6.7)],[(.42,1.75,7.0),(.86,2.70,7.5),(1.28,3.55,7.95)]],B,HULL,.10,away=(-6,2,5),rim=ORNG,back=ACC,mats=lambda q:TEAM if q==(1,1) else ACC if q[1]==1 else HULL,seam=(1,2)); lampost(m,1.62,-3.28,1.0)
    m.both(side)
    m.arm([(0,-.62,5.85),(0,-.22,6.75),(0,.55,7.35),(0,1.75,7.85)],[.13,.13,.11,.03],[.22,.30,.30,.05],[HULL,TEAM,HULL],8,3.,seam=(1,2)); m.vert([(6.55,.80,1.04,.66),(6.72,.80,1.04,.68),(6.84,.68,.92,.70)],B,ORNG,n=18,p=2.7); mast(m,0,.80,6.8,2.05,.06,((.50,.38),(.68,.26),(.84,.15))); m.rod((-.35,1.1,6.7),(-.40,1.15,8.1),.03,B,DARK,5)
    m.stack(rc(1.35,.50,.2)+[0,2.65],[(1.5,0),(2.9,.05),(3.3,.25)],HULL,caps=(None,DARK),seam=(1,)); [vent(m,.95,.80,(q*.62,3.14,2.15),(1,0,0),(0,-.03,1),(0,1,.03)) for q in(-1,1)]; dish(m,(0,2.5,3.9),(-.35,.75,.55),.62); m.rod((0,2.55,3.2),(0,2.5,3.8),.14,B,DARK,6)
# ------------------------------------------------------------------ HQ corner: recon post
def hq(m):
    m.slab(ng(1.66,8),-.05,.20,CONC,.05); m.slab(ng(1.50,8),.18,.34,DARK,.04); m.ring((0,0,.34),UP,1.42,.04,.06,GLOW,16)
    m.vert([(.3,1.22,1.22),(.9,1.30,1.30),(1.55,1.14,1.14),(1.80,.90,.90)],B,[ACC,HULL,DARK],n=14,p=2.6,caps=(None,DARK),seam=(1,2)); m.vert([(1.7,.80,.80),(2.6,.70,.70),(3.7,.60,.60),(4.15,.72,.72)],B,[HULL,HULL,DARK],n=12,p=2.4,seam=(1,2)); m.vert([(2.55,.76,.76),(2.68,.76,.76)],B,ORNG,n=12,p=2.4)
    def rib(i): m.arm([(0,-1.34,.3),(0,-1.40,1.15),(0,-1.06,2.0),(0,-.86,3.0),(0,-.98,4.1)],[.20,.20,.16,.13,.14],[.12,.13,.11,.09,.10],HULL,8,3.2,seam=(1,2,3)); m.arm([(0,-1.51,.75),(0,-1.45,1.35),(0,-1.24,1.85)],[.05,.07,.03],.05,GLOW,4,2.)
    m.around(4,rib,45); m.panel([(-.42,.0),(.42,.0),(.36,.62),(-.36,.62)],-1.26,TEAM,.08,z=.62,lean=4); [m.around(1,lambda i:m.panel([(-.40,.0),(.40,.0),(.34,.58),(-.34,.58)],-1.26,t,.08,d_,z=.62,lean=4),a) for a,t,d_ in((90,DARK,'vent'),(-90,DARK,'vent'),(180,TEAM,'panel'))]
    m.vert([(4.10,.75,.75),(4.28,1.18,1.18),(4.62,1.22,1.22),(4.78,1.08,1.08)],B,[DARK,HULL,ORNG],n=14,p=2.5,caps=(None,DARK),seam=(1,)); m.around(8,lambda i:m.bx((0,-1.20,4.45),(.40,.06,.16),GLOW),22.5)
    # radar dish on a yoke, looking out over the wall
    m.both(lambda:m.arm([(.42,.15,4.7),(.62,.10,5.15),(.50,-.02,5.55)],[.10,.10,.08],[.18,.17,.12],HULL,8,3.)); m.rod((-.62,-.02,5.52),(.62,-.02,5.52),.14,B,ORNG,8); dish(m,(0,-.10,5.55),(0,-.86,.52),1.22); m.stack(rc(.34,.26,.08)+[0,.42],[(4.7,0),(5.7,.04),(5.95,.14)],HULL,caps=(None,DARK),seam=(1,)); vent(m,.4,.5,(0,.68,5.25),(1,0,0),UP,(0,1,0))
    mast(m,.0,.75,4.7,2.2,.05,((.62,.28),(.78,.18)))
    # crystal cells at the foot
    for q in(-1,1):
        with m.at(q*1.0,.98,1.0): reactor(m,.30,1.25,3,q*20,claws=False)
def tower(m):
    """exo-frame: four armoured arms outside the gun deck of the human upgrade carry the sensor ring; feet stand between its buttresses (and inside the dwarven ring wall)"""
    def arm(i):
        T=[A3(0,-2.02,-.1),A3(0,-2.14,.9),A3(0,-2.04,2.1),A3(0,-1.92,3.35),A3(0,-2.02,4.7),A3(0,-2.02,5.9),A3(0,-1.80,7.0),A3(0,-1.22,8.0)]
        m.arm(T,[.42,.38,.30,.25,.30,.27,.21,.03],[.20,.21,.17,.15,.15,.14,.12,.03],[ACC,HULL,HULL,DARK,HULL,HULL,ORNG],8,3.2,caps=(None,DARK),seam=(1,2,3,4,5,6)); [m.tube(T[q]+UP*-.09,T[q]+UP*.09,[(0,.30+.11*(q==1),.19+.05*(q==1)),(1,.30+.11*(q==1),.19+.05*(q==1))],B,ORNG,8,3.2) for q in(1,3)]
        m.arm([T[1]+[0,-.17,.25],T[2]+[0,-.17,-.2],T[2]+[0,-.15,.75]],[.06,.09,.03],.05,GLOW,4,2.); m.arm([T[4]+[0,-.13,-.1],T[4]+[0,-.15,.6],T[5]+[0,-.13,.25]],[.05,.07,.03],.04,GLOW,4,2.)
        m.sheet([[(-.34,-2.26,.25),(0,-2.44,.18),(.34,-2.26,.25)],[(-.42,-2.28,.95),(0,-2.52,.95),(.42,-2.28,.95)],[(-.26,-2.22,1.70),(0,-2.40,1.90),(.26,-2.22,1.70)]],B,TEAM,.07,away=(0,-1,1),rim=ORNG)       # foot shield
        for z,r0 in((2.45,.85),(4.28,.80)): m.rod((0,-r0,z),(0,-1.98,z+(.12 if z>3 else -.1)),.085,B,DARK,6); m.rod((0,-1.0,z),(0,-1.18,z),.14,B,ORNG,6)
        for q in(-1,1):                                                                              # crystal cells beside the feet
            with m.at(a=q*21): m.vert([(-.05,.20,.18,-2.10),(.30,.20,.18,-2.10),(.42,.14,.13,-2.10)],B,[DARK,ORNG],n=8,p=2.4,caps=(None,DARK)); m.arm([(0,-2.10,.38),(0,-2.10,.62),(0,-2.06,1.18)],[.09,.14,.01],[.09,.14,.01],GLOW,5,2.,crease=10)
        with m.at(a=45): m.arm([(0,-1.72,6.98),(0,-1.78,7.25),(0,-1.70,7.75)],[.16,.18,.03],[.10,.11,.03],HULL,6,3.); m.arm([(0,-1.72,6.98),(0,-1.70,6.78),(0,-1.60,6.45)],[.08,.10,.01],[.08,.10,.01],GLOW,5,2.,crease=10)
    m.around(4,arm); m.ring((0,0,7.0),UP,1.72,.10,.15,[ORNG,DARK,ORNG,DARK],28); m.ring((0,0,7.0),UP,1.61,.03,.09,GLOW,28)
JOBS={'shrine':(shrine,'elf_elen_shrine_main','building_realm_milelf_shrine',0,0,0,{(12,0):(0,1.42,6.0),(17,0):(-1.62,-2.86,1.3),(17,1):(1.62,-2.86,1.3)}),
'grove':(grove,'elf_elen_shrine_upgrade','building_realm_milelf_grove',0,0,0,{}),
'fortress':(fortress,'elvenfortress_main','building_realm_milelf_fortress',45,.10,.35,{(12,0):(0,.80,8.4)}),
'hq':(hq,'headquarter_upgrade_elves','building_realm_milelf_hq',45,4.35,-3.25,{}),'tower':(tower,'tower_upgrade_elves','building_realm_milelf_tower',0,0,0,{})}
def decals(): decal_tex('building_realm_milelf_decal','elf'); [decal(n,'building_realm_milelf_decal',1.28) for n in('elf_elen_shrine_decal','elvenfortress_decal')]
if __name__=='__main__':
    for j in(sys.argv[1:] or [*JOBS,'decals']):
        if j=='decals': decals(); continue
        f,n,tx,a,ox,oy,loc=JOBS[j]; m=BP(); f(m); write(m,n,tx,a,ox,oy,loc)
