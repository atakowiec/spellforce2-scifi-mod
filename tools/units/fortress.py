"""Realm Castle, Order Stronghold and Citadel in the mech style. Design coords: x right, -y front (towards the default camera), z up, metres.
right() parts are mirrored. Buildings have no team colour: TEAM is painted blue, the game's own flags carry the player colour."""
from cfg import *; import parts; from parts import *
B='pelvis'; GOLD=ORNG
def ngon(r,n,o=.5): t=(np.arange(n)+o)*2*np.pi/n; return np.c_[np.cos(t)*r,np.sin(t)*r]
def flat(x=0,y=0,z=0): return (np.array([x,y,z],float),np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.]))
def side(sx=1): return (np.zeros(3),np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.]))
def slab(p,poly,z0,z1,m,ch=.0,at=(0,0),**k): p.prism(poly,z0,z1,flat(at[0],at[1],0),B,m,ch,**k)
def oct_(a,b,c): return [(-a,-b+c),(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c)]
def rect(a,b): return [(-a,-b),(a,-b),(a,b),(-a,b)]
# ------------------------------------------------------------------ castle
KY=.75                                                                                    # the giant stands here
def helm(p,c,s,crest=True,eyes='T'):
    """knight helmet, c = chin height point, s = scale (1 = soldier size)"""
    O=np.array(c,float); f=lambda x0=0:(O+[x0,0,0],np.array([0,1.,0]),np.array([0,0,1.]),np.array([1.,0,0])); fr=(O,np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,-1.,0])); q=lambda L:[(a*s,b*s) for a,b in L]
    p.prism(q([(-.105,.0),(-.140,.065),(-.142,.155),(-.110,.235),(-.03,.280),(.055,.270),(.115,.205),(.125,.095),(.09,.01)]),-.100*s,.100*s,f(),B,HULL,.026*s,det='panel')
    p.prism(q([(-.066,.150),(.066,.150),(.076,.100),(.040,.0),(0,-.02),(-.040,.0),(-.076,.100)]),.110*s,.158*s,fr,B,DARK,.0)
    p.prism(q([(-.070,.130),(.070,.130),(.062,.103),(-.062,.103)]),.125*s,.168*s,fr,B,GLOW,.0); p.prism(q([(-.012,.105),(.012,.105),(.009,.015),(-.009,.015)]),.130*s,.168*s,fr,B,GLOW,.0)
    p.prism(q([(-.090,.150),(.090,.150),(.080,.190),(0,.222),(-.080,.190)]),.118*s,.160*s,fr,B,ORNG,.0)
    p.prism(q([(-.135,.215),(-.105,.345),(-.01,.405),(.12,.375),(.21,.245),(.23,.05),(.17,.05),(.14,.185),(.05,.275),(-.04,.270)]),-.020*s,.020*s,f(),B,TEAM,.0)
    for sx in(-1,1): p.cyl(O+[sx*.092*s,.0,.12*s],O+[sx*.120*s,.0,.12*s],.045*s,B,DARK,8,.0); p.prism(q([(-.02,.10),(.03,.10),(.05,.30),(.02,.30)]),.102*s,.118*s,(O,np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.])),B,ORNG,.0)
def castle_center(p):
    slab(p,oct_(4.75,4.0,1.1),0,.20,DARK,at=(0,.05)); slab(p,oct_(4.45,3.7,1.05),.20,.32,HULL,at=(0,.05),det='panel')
    # rear wall
    p.prism([(3.95,.3),(3.75,2.5),(3.25,2.5),(3.2,.3)],-2.9,2.9,side(),B,HULL,.0); p.prism([(3.80,2.45),(3.80,2.66),(3.20,2.66),(3.20,2.45)],-2.9,2.9,side(),B,DARK,.0); p.prism([(3.80,1.25),(3.93,1.25),(3.91,1.42),(3.80,1.42)],-2.6,2.6,side(),B,GLOW,.0)
    # gatehouse
    p.prism([(-1.35,.3),(-1.35,2.55),(-.85,3.1),(.85,3.1),(1.35,2.55),(1.35,.3)],3.0,3.75,fy(),B,HULL,.055)
    p.prism([(-.86,.2),(-.86,1.75),(-.50,2.15),(.50,2.15),(.86,1.75),(.86,.2)],3.70,3.79,fy(),B,DARK,.0)
    for x in(-.52,-.26,0,.26,.52): p.prism([(x-.045,.28),(x+.045,.28),(x+.045,1.86),(x-.045,1.86)],3.77,3.83,fy(),B,GLOW,.0)
    p.prism([(-.86,.98),(.86,.98),(.86,1.12),(-.86,1.12)],3.77,3.86,fy(),B,STEEL,.0)
    p.prism([(-1.0,2.52),(0,2.22),(1.0,2.52),(.72,2.98),(-.72,2.98)],3.74,3.90,fy(),B,TEAM,.0,det='panel'); p.prism([(-.24,2.70),(0,2.90),(.24,2.70),(0,2.45)],3.88,3.97,fy(),B,ORNG,.0)
    p.prism([(-4.75,.02),(-4.75,.06),(-3.6,.34),(-3.6,.02)],-.95,.95,side(),B,DARK,.0,det='vent')                                                                        # ramp
    slab(p,ngon(.40,8),3.05,3.30,ORNG,at=(0,-3.38),scale1=1.25); slab(p,ngon(.38,8),3.28,3.33,DARK,at=(0,-3.38))                                                     # signal bowl over the gate
    # torso of the giant
    slab(p,oct_(2.05,1.55,.65),.3,1.75,DARK,at=(0,KY+.25),scale1=.90,det='vent'); 
    p.prism([(-.70,.75),(.70,.75),(.95,1.75),(-.95,1.75)],.62-KY+.55,.66-KY+.75,fy(),B,HULL,.0,det='panel')
    p.prism([(KY-1.05,1.70),(KY-1.45,2.75),(KY-1.30,3.75),(KY-.70,4.45),(KY+1.45,4.50),(KY+2.0,3.6),(KY+1.75,1.75)],-1.72,1.72,side(),B,HULL,.14,det='panel')
    for sx in(-1,1):
        O=np.array([0,KY-1.42,3.05]); n=nrm([sx*.22,-1,.10]); Xx=nrm(np.cross(n,[0,0,1.])); Xx=Xx if Xx[0]>0 else -Xx; Zu=nrm(np.array([0,0,1.])-n*n[2])
        p.prism([(sx*.13,.85),(sx*1.25,.72),(sx*1.50,-.10),(sx*.85,-.72),(sx*.13,-1.10)],-.05,.22,(O,Xx,Zu,n),B,TEAM,.0,det='panel'); p.prism([(sx*.13,1.02),(sx*1.32,.88),(sx*1.27,.70),(sx*.13,.84)],-.05,.30,(O,Xx,Zu,n),B,ORNG,.0)
    p.prism([(-.10,1.95),(.10,1.95),(.10,4.05),(-.10,4.05)],1.40-KY,1.58-KY+.18,fy(),B,DARK,.0); p.prism([(0,3.72),(.34,3.22),(0,2.62),(-.34,3.22)],1.6-KY,1.94-KY,fy(),B,GLOW,.0)
    p.prism([(KY-.95,4.35),(KY-1.02,4.75),(KY-.40,4.95),(KY+.70,4.95),(KY+.85,4.40)],-.78,.78,side(),B,DARK,.0)
    helm(p,(0,KY-.05,4.78),6.3)
    # reactor on its back
    p.prism([(KY+1.6,1.9),(KY+1.6,4.55),(KY+2.35,4.35),(KY+2.55,3.2),(KY+2.4,1.9)],-.95,.95,side(),B,DARK,.0,det='vent')
    for x in(-.45,.45): p.prism([(x-.13,2.4),(x+.13,2.4),(x+.13,3.9),(x-.13,3.9)],-(KY+2.62),-(KY+2.42),fy(),B,GLOW,.0)
    slab(p,ngon(.42,8),4.35,4.80,HULL,at=(0,KY+1.75)); slab(p,ngon(.30,8),4.80,4.92,ORNG,at=(0,KY+1.75))                                                                # flag socket
def bastion(p,x,y,h,r,top):
    slab(p,ngon(r*1.18,8),.2,.75,DARK,at=(x,y),scale1=.93); slab(p,ngon(r,8),.7,h*.52,HULL,at=(x,y),scale1=.86); slab(p,ngon(r*.76,8),h*.50,h*.80,DARK,at=(x,y)); slab(p,ngon(r*.80,8),h*.60,h*.68,GLOW,at=(x,y))
    slab(p,ngon(r*.86,8),h*.76,h,HULL,at=(x,y),scale1=1.22,shift1=(0,0)); slab(p,ngon(r*1.06,8),h,h+.16,DARK,at=(x,y))
    for k in range(8):
        if k%2: continue
        a=np.pi/4*k+(np.pi/4 if False else 0); d=np.array([np.cos(a),np.sin(a),0]); t=np.array([-d[1],d[0],0]); O=np.array([x,y,0])+d*r*.80
        p.prism([(-r*.30,.95),(r*.30,.95),(r*.24,h*.46),(-r*.24,h*.46)],0,r*.24,(O,t,np.array([0,0,1.]),d),B,TEAM,.0,det='panel'); O2=np.array([x,y,0])+d*r*.90; p.prism([(-r*.30,h-.18),(r*.30,h-.18),(r*.26,h+.42),(-r*.26,h+.42)],0,r*.24,(O2,t,np.array([0,0,1.]),d),B,HULL,.0)
    top(p,x,y,h+.16)
def gun(p,x,y,z):
    slab(p,ngon(.42,8),z,z+.20,DARK,at=(x,y)); a=nrm([-.55,-1,0]); X_=nrm(np.cross([0,0,1.],a)); fr=(np.array([x,y,z]),a,np.array([0,0,1.]),X_)
    p.prism([(-.55,.18),(-.50,.62),(.10,.78),(.52,.52),(.52,.24)],-.34,.34,fr,B,HULL,.0,det='panel'); O=np.array([x,y,z+.42])
    for s in(-1,1): q=O+X_*s*.17; p.cyl(q+a*.45,q+a*1.25,.075,B,STEEL,8,.0); p.cyl(q+a*1.22,q+a*1.42,.105,B,DARK,8,.0); p.cyl(q+a*1.41,q+a*1.45,.06,B,GLOW,8,.0)
    p.prism([(-.30,.66),(.12,.76),(.06,.86),(-.28,.80)],-.16,.16,fr,B,TEAM,.0)
def pod(p,x,y,z):
    slab(p,ngon(.42,8),z,z+.22,DARK,at=(x,y)); a=nrm([-.35,-1,.22]); X_=nrm(np.cross([0,0,1.],a)); U=np.cross(a,X_); O=np.array([x,y,z+.62]); p.cyl((x,y,z+.15),(x,y,z+.5),.16,B,STEEL,8,.0)
    p.prism([(-.52,-.34),(.52,-.34),(.52,.34),(-.52,.34)],-.62,.62,(O,X_,U,a),B,HULL,.0); p.prism([(-.56,-.38),(.56,-.38),(.56,.38),(-.56,.38)],.60,.68,(O,X_,U,a),B,DARK,.0)
    for i in(-1,0,1):
        for j in(-1,1): p.prism(ngon(.115,6)+[i*.33,j*.165],.66,.80,(O,X_,U,a),B,ORNG,.0,scale1=.3)
    for s in(-1,1): p.prism([(-.50,-.20),(.30,-.20),(.42,.20),(-.34,.20)],.515,.555,(O,a,U,X_*s),B,TEAM,.0,det='stripe')
def castle_right(p):
    bastion(p,-3.85,-3.00,2.75,.92,gun); bastion(p,-3.85,3.05,3.95,1.00,pod)
    # side wall with the banner block in the middle
    for y0,y1 in((-2.3,-1.25),(-.10,2.3)):
        p.prism([(-4.45,.3),(-4.15,2.05),(-3.60,2.05),(-3.55,.3)],-y1,-y0,fy(),B,HULL,.0); p.prism([(-4.20,2.0),(-4.20,2.2),(-3.55,2.2),(-3.55,2.0)],-y1,-y0,fy(),B,DARK,.0); p.prism([(-4.40,1.0),(-4.37,1.16),(-4.20,1.16),(-4.20,1.0)],-y1+.05,-y0-.05,fy(),B,GLOW,.0)
    for y in(-1.95,.35,1.15,1.95): p.prism([(-4.26,2.18),(-4.16,2.62),(-3.84,2.62),(-3.80,2.18)],-y-.24,-y+.24,fy(),B,HULL,.0)
    p.prism([(-1.30,.3),(-1.20,3.0),(-.15,3.0),(-.05,.3)],3.55,4.24,side(-1),B,HULL,.0,det='panel'); p.prism([(-1.32,2.95),(-1.18,3.16),(-.17,3.16),(-.03,2.95)],3.5,4.30,side(-1),B,ORNG,.0)
    # front wall
    p.prism([(-3.62,.3),(-3.42,2.05),(-2.90,2.05),(-2.85,.3)],1.3,3.15,side(-1),B,HULL,.0); p.prism([(-3.50,2.0),(-3.50,2.2),(-2.85,2.2),(-2.85,2.0)],1.3,3.15,side(-1),B,DARK,.0); p.prism([(-3.00,.65),(-1.55,.65),(-1.70,1.65),(-2.85,1.65)],3.44,3.64,fy(),B,TEAM,.0,det='stripe')
    for x in(-1.75,-2.45): p.prism([(-3.54,2.18),(-3.46,2.62),(-3.14,2.62),(-3.10,2.18)],-x-.22,-x+.22,side(-1),B,HULL,.0)
    # rear wall teeth
    for x in(-.45,-1.25,-2.05): p.prism([(3.84,2.62),(3.74,3.05),(3.42,3.05),(3.36,2.62)],-x-.24,-x+.24,side(-1),B,HULL,.0)
    # shoulder, arm and fist that rests beside the gate
    Y=-KY; p.prism([(-1.45,4.55),(-2.05,4.95),(-2.85,4.75),(-3.25,4.05),(-3.20,3.30),(-2.70,3.40),(-2.20,3.75),(-1.45,3.80)],Y-1.05,Y+1.10,fy(),B,HULL,.12,det='panel')
    p.prism([(-2.00,5.05),(-2.92,4.84),(-3.38,4.08),(-3.34,3.22),(-3.16,3.24),(-3.20,4.02),(-2.82,4.68),(-2.00,4.88)],Y-.60,Y+.65,fy(),B,TEAM,.0); p.prism([(-2.25,5.02),(-2.62,5.75),(-2.80,4.88)],Y-.14,Y+.14,fy(),B,ORNG,.0)
    a,b=np.array([-2.45,KY-.05,3.5]),np.array([-2.42,-.75,2.35]); p.cyl(a,b,.42,B,DARK,8,.0); p.cyl(b+[-.52,0,0],b+[.48,0,0],.42,B,STEEL,8,.0)
    c=np.array([-1.95,-2.55,2.62]); f,L=seg(b,c,(0,0,1)); p.prism([(-.42,-.46),(.42,-.46),(.50,0),(.42,.46),(-.42,.46),(-.50,0)],.15,L-.10,f,B,HULL,.0,scale1=.86,det='panel'); p.prism([(-.26,.35),(.26,.35),(.34,.95),(0,1.45),(-.34,.95)],.44,.58,(f[0],f[2],f[3],f[1]),B,TEAM,.0)
    d=(c-b)/L; p.box((0,0,L+.18),(.62,.74,.62),B,DARK,.0,fr=f); 
    for k in(-.27,-.09,.09,.27): p.box((-.10,k,L+.55),(.44,.15,.34),B,DARK,.0,fr=f)
    # exhaust stacks behind the giant: the game's flames burn here
    p.cyl((-1.55,3.05,2.4),(-1.62,3.10,5.35),.30,B,DARK,8,.0,r1=.25); p.cyl((-1.62,3.10,5.25),(-1.625,3.105,5.50),.33,B,ORNG,8,.0); p.cyl((-1.585,3.075,3.85),(-1.592,3.08,4.05),.31,B,ORNG,8,.0)
CASTLE_LOC={(12,0):(0,KY+1.75,4.90),(17,0):(1.625,3.105,5.45),(17,1):(-1.625,3.105,5.45),(13,0):(4.64,3.79,3.6),(13,1):(-4.64,3.79,3.6),(13,2):(0,-4.0,3.0)}   # 17 = torch flame, 13 = hanging banner
# ------------------------------------------------------------------ order stronghold / citadel
TY=1.75
def hall(p):
    slab(p,oct_(3.25,4.1,1.0),0,.18,DARK); slab(p,oct_(2.98,3.85,.95),.18,.30,HULL,det='panel')
    # nave: armoured shell with a glowing spine
    p.prism([(-1.95,.28),(-2.10,1.75),(-1.35,2.75),(0,3.35),(1.35,2.75),(2.10,1.75),(1.95,.28)],.2,3.45,fy(),B,HULL,.0); p.prism([(-.16,3.20),(.16,3.20),(.13,3.52),(-.13,3.52)],.3,3.40,fy(),B,GLOW,.0)
    # facade
    p.prism([(-2.25,.2),(-2.40,1.95),(-1.55,3.05),(0,3.85),(1.55,3.05),(2.40,1.95),(2.25,.2)],3.40,3.80,fy(),B,HULL,.05,det='panel'); p.prism([(-2.52,1.92),(-1.62,3.12),(0,3.98),(1.62,3.12),(2.52,1.92),(2.40,1.72),(1.50,2.82),(0,3.62),(-1.50,2.82),(-2.40,1.72)],3.74,3.98,fy(),B,GOLD,.0) if False else None
    for sx in(-1,1):
        for a,b in(((sx*2.52,1.90),(sx*1.62,3.12)),((sx*1.62,3.12),(0,3.98))):
            a,b=np.array(a),np.array(b); d=nrm(b-a); n=np.array([-d[1],d[0]]); n=n if n[1]>0 else -n; p.prism([a-n*.16,b-n*.16,b+n*.05,a+n*.05],3.72,3.98,fy(),B,GOLD,.0)
    p.prism([(-.62,.2),(-.62,1.55),(0,2.30),(.62,1.55),(.62,.2)],3.76,3.90,fy(),B,DARK,.0)
    for x,z in((-.38,1.62),(-.13,1.95),(.13,1.95),(.38,1.62)): p.prism([(x-.045,.26),(x+.045,.26),(x+.045,z),(x-.045,z)],3.88,3.94,fy(),B,GLOW,.0)
    p.prism([(0,3.45),(.26,3.02),(0,2.52),(-.26,3.02)],3.78,3.96,fy(),B,GLOW,.0); p.prism([(-4.95,.02),(-4.95,.06),(-3.95,.32),(-3.95,.02)],-.75,.75,side(),B,DARK,.0,det='vent')
    # drum under the saber
    slab(p,ngon(2.45,8),.28,1.95,HULL,at=(0,TY),scale1=.95,det='panel'); slab(p,ngon(2.38,8),1.90,2.06,DARK,at=(0,TY)); slab(p,ngon(2.42,8),1.35,1.47,GLOW,at=(0,TY)); slab(p,ngon(2.40,8),2.04,2.85,TEAM,at=(0,TY),scale1=.60,det='panel')
    # hilt
    H=(0,TY); slab(p,ngon(1.32,8),2.70,3.02,GOLD,at=H,scale1=.88); slab(p,ngon(.80,12),2.9,5.05,DARK,at=H); 
    for z in(3.25,3.72,4.19): slab(p,ngon(.93,12),z,z+.24,HULL,at=H)
    slab(p,ngon(.98,12),4.66,4.92,GOLD,at=H)
def hall_right(p):
    for y in(-1.0,-2.0,-3.0):                                                       # roof plates and ribs
        a,b=np.array([-2.10,1.75]),np.array([-1.35,2.75]); c=np.array([0,3.35])
        for u,v,m in((a,b,TEAM),(b,c,TEAM)):
            d=nrm(v-u); n=np.array([-d[1],d[0]]); n=n if n[1]>0 else -n; L=np.linalg.norm(v-u); O=np.array([u[0],y,u[1]]); p.prism([(.07,-.40),(L-(.05 if m==TEAM and v is b else .18),-.40),(L-(.05 if v is b else .18),.40),(.07,.40)],.0,.085,(O,np.array([d[0],0,d[1]]),np.array([0,1.,0]),np.array([n[0],0,n[1]])),B,m,.0,det='panel')
    for y in(-.75,-1.75,-2.75): p.prism([(-2.62,.25),(-2.42,1.55),(-2.02,1.80),(-1.9,.25)],-y-.16,-y+.16,fy(),B,DARK,.0); p.prism([(-2.50,.95),(-2.40,1.40),(-2.34,1.40),(-2.42,.95)],-y-.20,-y-.02 if False else -y+.20,fy(),B,GLOW,.0)
    # gate pylons with the flames, banner wall between them
    x,y=-2.72,-3.55; slab(p,rect(.42,.42),.2,2.6,HULL,at=(x,y),scale1=.84,det='panel'); slab(p,rect(.46,.46),2.55,2.75,DARK,at=(x,y)); slab(p,ngon(.34,8),2.74,3.05,GOLD,at=(x,y),scale1=1.3); slab(p,ngon(.40,8),3.03,3.08,DARK,at=(x,y)); p.prism([(x-.06,.5),(x+.06,.5),(x+.06,2.2),(x-.06,2.2)],3.93,4.02,fy(),B,GLOW,.0)
    # drum fins
    for a in(200,160,115): 
        t=np.radians(a); d=np.array([np.cos(t),np.sin(t),0]); w=np.array([-d[1],d[0],0]); p.prism([(1.95,.25),(2.75,.25),(2.62,1.55),(2.05,2.75),(1.75,2.75)],-.14,.14,(np.array([0,TY,0]),d,np.array([0,0,1.]),w),B,HULL,.0); p.prism([(2.30,1.95),(2.66,1.55),(2.02,3.05),(1.80,2.98)],-.17,.17,(np.array([0,TY,0]),d,np.array([0,0,1.]),w),B,GOLD,.0)
def strong_center(p):
    hall(p); H=(0,TY); slab(p,ngon(.72,12),5.0,5.45,HULL,at=H,scale1=1.15); slab(p,ngon(.60,12),5.45,5.56,DARK,at=H); slab(p,ngon(.34,8),5.50,6.15,GLOW,at=H,scale1=.75); slab(p,ngon(.255,8),6.15,6.65,GLOW,at=H,scale1=.05)
def strong_right(p):
    hall_right(p); p.prism([(-.60,4.95),(-1.15,5.05),(-1.35,5.40),(-1.10,5.42),(-.60,5.40)],-TY-.20,-TY+.20,fy(),B,GOLD,.0)
def ring(p,z,r,w,h,n=16):
    """right half of a ring"""
    for i in range(n//2):
        a0,a1=[np.pi/2+2*np.pi*(i+j)/n for j in(0,1)]; p.prism([(np.cos(a)*q,np.sin(a)*q) for a,q in((a0,r),(a1,r),(a1,r-w),(a0,r-w))],z,z+h,flat(0,TY,0),B,GLOW if h<.12 else HULL,.0)
def citadel_center(p):
    hall(p); H=(0,TY); slab(p,ngon(.85,12),5.0,5.70,HULL,at=H,scale1=1.12); slab(p,ngon(.70,12),5.70,5.86,GOLD,at=H); slab(p,ngon(.52,12),5.84,6.02,DARK,at=H); slab(p,ngon(.36,8),6.0,10.6,GLOW,at=H,scale1=.80); slab(p,ngon(.288,8),10.6,11.5,GLOW,at=H,scale1=.05)
    p.prism([(0,5.62),(.30,5.32),(0,4.98),(-.30,5.32)],-TY+.80,-TY+1.02,fy(),B,GLOW,.0)
def citadel_right(p):
    hall_right(p); p.prism([(-.70,5.02),(-1.9,5.10),(-2.75,5.45),(-3.10,6.05),(-2.85,6.12),(-2.45,5.78),(-1.8,5.60),(-.70,5.62)],-TY-.26,-TY+.26,fy(),B,GOLD,.0); p.prism([(-1.0,5.22),(-1.95,5.28),(-2.45,5.48),(-1.9,5.45),(-1.0,5.44)],-TY-.31,-TY+.31,fy(),B,GLOW,.0)
    # four armoured pylons with energy tips
    for x,y,h in((-3.20,-1.55,4.1),(-3.05,3.45,4.9)):
        slab(p,rect(.42,.48),.2,h*.55,HULL,at=(x,y),scale1=.82,det='panel'); slab(p,rect(.36,.42),h*.53,h*.60,DARK,at=(x,y)); slab(p,rect(.36,.42),h*.60,h,TEAM,at=(x,y),scale1=.55); slab(p,rect(.24,.28),h,h+.12,GOLD,at=(x,y)); slab(p,rect(.13,.13),h+.1,h+.95,GLOW,at=(x,y),scale1=.05)
        a=np.array([x+.25,y,h*.55]); b=np.array([-1.7,y+(TY-y)*(.12 if y<0 else .35),2.15]); f,L=seg(a,b,(0,0,1)); p.prism([(-.13,-.11),(.13,-.11),(.13,.11),(-.13,.11)],0,L,f,B,STEEL,.0)
    ring(p,7.3,1.15,.16,.10); ring(p,9.0,.85,.13,.10)
STRONG_LOC={(12,0):(0,-.35,3.45),(17,0):(2.72,-3.55,3.05),(17,1):(-2.72,-3.55,3.05),(13,0):(1.45,-3.92,2.55),(13,1):(-1.45,-3.92,2.55),(10,0):(0,0,8.2)}
