"""Military dwarven buildings (siege engineers): Forge, Master Armory (+ animated drill and gear), Warrior Guild, HQ and tower upgrades.  python dwarf_b.py [forge armory addon guild hq tower]"""
from kit_b import *; dwarf(); PAN.update({HULL:(.8,1.5),ACC:(.8,1.5),CONC:(.6,1.2),STEEL:(.8,1.5)}); DR=(-2.75,.75); TURN=40
def chim(m,x,y,z,h,r,mat=HULL):
    """exhaust stack: steel cap, gold band, glowing mouth"""
    m.vert([(z,r*1.45,r*1.45,y),(z+.30,r*1.45,r*1.45,y),(z+.42,r*1.05,r*1.05,y)],B,DARK,x=x,n=10,p=2.); m.vert([(z+.35,r,r,y),(z+h*.45,r*.94,r*.94,y),(z+h*.80,r*.90,r*.90,y)],B,[mat,DARK],x=x,n=10,p=2.,seam=(1,)); m.vert([(z+h*.40,r*1.12,r*1.12,y),(z+h*.46,r*1.12,r*1.12,y)],B,ORNG,x=x,n=10,p=2.,caps=(DARK,DARK))
    m.vert([(z+h*.78,r*1.08,r*1.08,y),(z+h*.82,r*1.32,r*1.32,y),(z+h*.96,r*1.32,r*1.32,y),(z+h,r*1.10,r*1.10,y)],B,[STEEL,STEEL,DARK],x=x,n=10,p=2.,caps=(DARK,GLOW),seam=(1,2)); m.around(1,lambda i:None)
    for a in range(6): t=a*np.pi/3+.3; m.bx((x+np.cos(t)*r*1.33,y+np.sin(t)*r*1.33,z+h*.89),(r*.28,r*.28,h*.045+.05),GLOW,a=0)
def furn(m,O,n,R,spokes=6):
    """round furnace window: gold ring, spokes, fire behind"""
    n=nrm(n); O=np.asarray(O,float); X=nrm(np.cross(UP,n)) if abs(n[2])<.9 else A3(1,0,0); Y=np.cross(n,X); rg=lambda r,z,k=14:O+n*z+(np.cos(np.arange(k)*2*np.pi/k)[:,None]*X+np.sin(np.arange(k)*2*np.pi/k)[:,None]*Y)*r
    m.shell([rg(R*1.22,-.10),rg(R*1.24,R*.14),rg(R*1.05,R*.26),rg(R*.96,R*.26),rg(R*.94,R*.06)],B,[DARK,ORNG,ORNG,DARK],(None,None),crease=30); m.shell([rg(R*.97,R*.02),rg(R*.96,R*.07)],B,GLOW,(None,GLOW))
    for i in range(spokes): t=2*np.pi*(i+.5)/spokes; d=np.cos(t)*X+np.sin(t)*Y; m.rod(O+n*R*.17+d*R*.22,O+n*R*.17+d*R*1.0,R*.075,B,DARK,5)
    m.shell([rg(R*.30,R*.08,8),rg(R*.30,R*.24,8),rg(R*.20,R*.30,8)],B,STEEL,(None,ORNG))
    for i in range(8): t=2*np.pi*(i+.5)/8; q=O+n*R*.17+(np.cos(t)*X+np.sin(t)*Y)*R*1.24; m.rod(q-n*.02,q+n*.03,R*.08,B,STEEL,5) if R>.45 else 0
def gate(m,w,h,y,d,emblem=True):
    """blast door: hazard frame, heavy slats, fire light under the raised door. Front face at y"""
    P=lambda w,h,c:[(-w,0),(w,0),(w,h-c),(w-c*.9,h),(-w+c*.9,h),(-w,h-c)]
    m.prism(P(w*1.45,h*1.26,h*.36),-y-d,-y,fy(),B,HULL,.0,scale1=.96); m.prism(P(w*1.22,h*1.10,h*.28),-y-.03,-y+.10,fy(),B,ORNG,.0,scale1=.97,det='haz'); m.prism(P(w*.98,h*.97,h*.24),-y+.05,-y+.115,fy(),B,DARK,.0); m.prism([(-w*.90,.02),(w*.90,.02),(w*.90,h*.30),(-w*.90,h*.30)],-y+.08,-y+.13,fy(),B,GLOW,.0)
    for i in range(4): z=h*(.30+.155*i); q=w*(.90 if i<3 else .74); m.prism([(-q,z),(q,z),(q,z+h*.125),(-q,z+h*.125)],-y+.10,-y+.19,fy(),B,(STEEL,HULL)[i%2],.0,scale1=.97)
    for x in(-.55,0,.55): m.prism([(x*w-.045,.0),(x*w+.045,.0),(x*w+.045,h*.34),(x*w-.045,h*.34)],-y+.10,-y+.17,fy(),B,DARK,.0)
    for q in(-1,1): m.arm([(q*w*1.52,y+.05,0),(q*w*1.50,y-.05,h*.6),(q*w*1.36,y+.10,h*1.18)],[.20,.17,.15],[.26,.22,.18],HULL,8,3.6,seam=(1,)); m.rod((q*w*1.50,y-.28,h*.60),(q*w*1.50,y-.20,h*.60),.10,B,ORNG,8)
    if emblem: m.prism([(-w*.62,h*1.08),(w*.62,h*1.08),(w*.78,h*1.34),(w*.50,h*1.60),(-w*.50,h*1.60),(-w*.78,h*1.34)],-y-.18,-y+.14,fy(),B,TEAM,.0,scale1=.95,det='panel'); m.prism([(-w*.34,h*1.38),(w*.34,h*1.38),(w*.34,h*1.52),(-w*.34,h*1.52)],-y+.12,-y+.24,fy(),B,ORNG,.0); m.prism([(-w*.07,h*1.14),(w*.07,h*1.14),(w*.07,h*1.40),(-w*.07,h*1.40)],-y+.12,-y+.20,fy(),B,ORNG,.0)
def barrel(m,L,r,cradle=True):
    """siege howitzer along -y from the trunnion at the origin"""
    f=(0,0,1); T=lambda a,b,pr,mt,n=12,cp=(None,None),p=2.,**k:m.tube((0,-a,0),(0,-b,0),pr,B,mt,n,p,f,cp,**k)
    T(-.42*L,.30*L,[(0,r*1.15,r*1.25),(.06,r*1.65,r*1.80),(.45,r*1.75,r*1.95),(.60,r*1.45,r*1.55),(.95,r*1.40,r*1.50),(1,r*1.1,r*1.1)],HULL,12,(DARK,DARK),3.,seam=(1,3)); T(-.50*L,-.40*L,[(0,r*.85,r*.9),(1,r*1.1,r*1.1)],ORNG,10,(DARK,None)); T(.25*L,L,[(0,r*1.05,r*1.05),(.35,r,r),(.36,r*.84,r*.84),(1,r*.76,r*.76)],[STEEL,DARK,STEEL],12)
    T(.80*L,1.02*L,[(0,r*.9,r*.9),(.10,r*1.30,r*1.30),(.36,r*1.30,r*1.30),(.38,r*.98,r*.98),(.54,r*.98,r*.98),(.56,r*1.30,r*1.30),(.92,r*1.30,r*1.30),(1,r*1.12,r*1.12)],[DARK,DARK,DARK,GLOW,DARK,DARK,DARK],12,(None,DARK),crease=30); T(1.0*L,1.025*L,[(0,r*.86,r*.86),(1,r*.80,r*.80)],GLOW,10,(None,GLOW)); T(.36*L,.42*L,[(0,r*1.18,r*1.18),(1,r*1.18,r*1.18)],ORNG,12,(DARK,DARK))
    if cradle:
        for q in(-1,1): m.tube((q*r*.85,.05*L,r*1.55),(q*r*.85,-.55*L,r*1.45),[(0,r*.30,r*.30),(.06,r*.48,r*.48),(.60,r*.48,r*.48),(.64,r*.28,r*.28),(1,r*.28,r*.28)],B,[DARK,ACC,DARK,STEEL],8,2.,f,(DARK,DARK))
        m.bx((0,-.38*L,r*1.1),(r*2.4,.05*L,r*.7),DARK)
def shell_(m,x,y,z,h,r,a=0): m.vert([(z,r,r,y),(z+h*.12,r*1.06,r*1.06,y),(z+h*.50,r,r,y),(z+h*.62,r*1.02,r*1.02,y),(z+h*.82,r*.72,r*.72,y),(z+h,r*.12,r*.12,y)],B,[ORNG,STEEL,ORNG,ACC,ACC],x=x,n=8,p=2.)
def rack(m,nx,ny,h=.95,r=.17): 
    m.bx((0,0,.10),(nx*r*2.5,ny*r*2.5,.20),DARK); [shell_(m,(i-(nx-1)/2)*r*2.35,(j-(ny-1)/2)*r*2.35,.18,h,r) for i in range(nx) for j in range(ny)]; [m.bx((0,q*ny*r*1.22,.42),(nx*r*2.5,.05,.10),ORNG,det='haz') for q in(-1,1)]
def fire(m,x,y,z,s=.3):
    """molten metal in a vat"""
    m.around(1,lambda i:None); [m.arm([(x+np.cos(a)*s*.35,y+np.sin(a)*s*.35,z),(x+np.cos(a)*s*.45,y+np.sin(a)*s*.45,z+s*.45),(x+np.cos(a)*s*.25,y+np.sin(a)*s*.25,z+s*(1.0+.35*(i%2)))],[s*.28,s*.24,.01],[s*.28,s*.24,.01],(GLOW,HOT)[i%2],5,2.,crease=10) for i,a in enumerate((.3,2.4,4.5))]
def derrick(m,x,y,h,s=1.):
    with m.at(x,y,0,0,1):
        m.stack(ng(1.0*s,8),[(.1,0),(.46,.0),(.58,.12)],HULL,caps=(None,DARK),seam=(1,)); m.ring((0,0,.62),UP,.62*s,.10,.14,ORNG,14); 
        for a in(-1,1):
            for b in(-1,1): m.arm([(a*.80*s,b*.80*s,.3),(a*.56*s,b*.56*s,h*.55),(a*.42*s,b*.42*s,h)],[.15,.12,.11],[.15,.12,.11],HULL,6,4.,seam=(1,)); m.bx((a*.80*s,b*.80*s,.42),(.40,.40,.36),ORNG,.08)
        for t in(.34,.66):
            w=np.interp(t,[0,1],[.80,.42])*s
            for q in(-1,1): m.bx((0,q*w,h*t),(2*w,.10,.13),DARK); m.bx((q*w,0,h*t),(.10,2*w,.13),DARK)
        for q in(-1,1): m.rod((-.72*s,q*.72*s,h*.12),(.55*s,q*.56*s,h*.62),.045,B,STEEL,5); m.rod((.72*s,q*.72*s,h*.12),(-.55*s,q*.56*s,h*.62),.045,B,STEEL,5)
        m.stack(rc(.66*s,.66*s,.18),[(h-.05,.06),(h+.12,0),(h+.50,0),(h+.66,.16)],[DARK,HULL,HULL],caps=(DARK,DARK),seam=(1,2)); [m.panel([(-.34*s,0),(.34*s,0),(.34*s,.26),(-.34*s,.26)],-.66*s,ORNG,.06,'haz',z=h+.18)]; m.bx((-.66*s,0,h+.32),(.06,.6*s,.22),GLOW); m.rod((.2,.2,h+.6),(.2,.2,h+1.0),.10,B,DARK,8); m.rod((.2,.2,h+1.0),(.2,.2,h+1.08),.13,B,GLOW,8)
def bore(m,z0,L,R,n=9):
    """drill along -z at the axis: steel cone with a spiral of cutting plates"""
    m.vert([(z0-L,.02,.02),(z0-L*.55,R*.52,R*.52),(z0-L*.12,R*.90,R*.90),(z0,R*.80,R*.80)],B,[STEEL,STEEL,DARK],n=10,p=2.,caps=(None,DARK)); m.vert([(z0-L*.10,R*1.02,R*1.02),(z0-L*.03,R*1.02,R*1.02)],B,ORNG,n=10,p=2.,caps=(DARK,DARK))
    for i in range(n):
        t=.10+.82*i/n; r=R*np.interp(t,[0,.12,.55,1],[.8,.9,.52,.05]); z=z0-L*t
        with m.at(a=i*52): m.bx((0,-r*1.02,z),(r*1.25,r*.55,L*.045),GLOW if i%3==1 else ORNG)
def gear(m,R,w,k=10):
    """cog around the y axis at the origin"""
    m.tube((0,w/2,0),(0,-w/2,0),[(0,R,R),(1,R,R)],B,HULL,16,2.,(0,0,1),(STEEL,STEEL)); m.tube((0,-w*.4,0),(0,-w*.85,0),[(0,R*.42,R*.42),(1,R*.34,R*.34)],B,ORNG,8,2.,(0,0,1),(None,GLOW))
    for i in range(k): a=2*np.pi*i/k; c,s=np.cos(a),np.sin(a); m.prism([(R*.90,-R*.17),(R*1.22,-R*.11),(R*1.22,R*.11),(R*.90,R*.17)],-w*.45,w*.45,(A3(0,0,0),A3(c,0,s),A3(-s,0,c),A3(0,-1,0)),B,STEEL,.0)
    for i in range(5): a=2*np.pi*i/5; m.tube((np.cos(a)*R*.68,-w*.45,np.sin(a)*R*.68),(np.cos(a)*R*.68,-w*.62,np.sin(a)*R*.68),[(0,R*.13,R*.13),(1,R*.13,R*.13)],B,DARK,6,2.,(0,0,1),(None,DARK))
# ------------------------------------------------------------------ Dwarven Forge
def forge_body(m,big=False):
    m.slab(ng(3.95,8,.5),-.05,.16,CONC,.05); m.slab(ng(3.62,8,.5),.14,.24,DARK,.03)
    P=rc(2.35,2.05,.75)+[0,.35]; m.stack(P,[(.2,-.10),(.62,-.10),(.70,0),(1.95,.34),(2.18,.52)],[ACC,ORNG,HULL,DARK],caps=(None,DARK),seam=(1,2,3)); 
    def rib(i): m.arm([(0,-2.35,.2),(0,-2.30,.95),(0,-1.98,2.1),(0,-1.55,3.15),(0,-1.28,4.15)],[.30,.28,.22,.18,.16],[.26,.26,.22,.18,.16],[DARK,HULL,HULL,DARK],8,3.6,seam=(1,2,3)); m.bx((0,-2.22,1.55),(.30,.34,.16),ORNG)
    with m.at(0,.35):
        m.vert([(1.9,1.66,1.66),(2.35,1.76,1.76),(3.10,1.56,1.56),(3.75,1.20,1.20),(4.10,1.08,1.08)],B,[DARK,HULL,ACC,DARK],n=18,p=2.,seam=(1,2,3)); m.vert([(2.28,1.84,1.84),(2.50,1.84,1.84)],B,ORNG,n=18,p=2.,caps=(DARK,DARK)); m.vert([(4.02,1.15,1.15),(4.12,1.36,1.36),(4.42,1.36,1.36),(4.52,1.18,1.18),(4.40,1.02,1.02)],B,[STEEL,STEEL,STEEL,DARK],n=18,p=2.,seam=(1,2)); m.lid(0,0,4.40,1.12,GLOW); [m.bx((q*.5,p_*.4,4.41),(.55,.10,.04),HOT,a=35*q+20*p_) for q in(-1,1) for p_ in(-1,1)]; fire(m,0,0,4.40,.62)
        m.around(12,lambda i:m.bx((0,-1.36,4.27),(.24,.08,.15),GLOW),15); m.around(8,lambda i:m.plate([(-.13,-.24),(.13,-.24),(.10,.24),(-.10,.24)],(0,-1.385,3.44),(1,0,0),(0,.45,1),(0,-1,.45),B,GLOW,.05,0.,None),0); m.around(4,rib,45)
    gate(m,.92,1.55,-2.72,1.3); m.stack([(-1.25,-3.72),(1.25,-3.72),(1.15,-2.7),(-1.15,-2.7)],[(-.04,0),(.26,0)],DARK,caps=(None,STEEL)); m.bx((0,-3.6,.27),(2.2,.16,.03),ORNG,det='haz')
    for q in(-1,1): m.plate([(-.34,-.52),(.34,-.52),(.28,.46),(-.28,.46)],(q*1.78,-1.66,1.30),(1,0,0),(0,.27,1),(0,-1,.27),B,TEAM,.09,0.,'panel')
    # boiler with two exhaust stacks
    m.tube((2.80,-1.45,1.0),(2.80,1.75,1.0),[(0,.40,.40),(.06,.66,.66),(.14,.74,.74),(.36,.74,.74),(.36,.80,.80),(.42,.80,.80),(.42,.74,.74),(.70,.74,.74),(.70,.80,.80),(.76,.80,.80),(.76,.74,.74),(.92,.72,.72),(1,.50,.50)],B,[DARK,ACC,ACC,ORNG,ORNG,ORNG,ACC,ORNG,ORNG,ORNG,ACC,DARK],14,2.,(0,0,1),(DARK,DARK),crease=35); furn(m,(2.80,-1.42,1.0),(0,-1,0),.44); m.stack(rc(.62,1.45,.12)+[2.80,.15],[(.1,0),(.55,.10)],DARK)
    chim(m,2.75,1.65,1.2,2.72 if not big else 3.4,.36); chim(m,3.05,.45,1.45,1.75,.27); m.path([(2.3,.9,1.7),(2.1,.8,2.4),(1.75,.75,2.9),(1.4,.7,3.0)],.12,B,STEEL)
    # vats and ingots on the yard
    with m.at(-2.35,-2.02,.2,30): m.vert([(0,.50,.50),(.42,.60,.60),(.56,.64,.64),(.56,.52,.52),(.44,.50,.50)],B,[ACC,ORNG,ORNG,DARK],n=12,p=2.,crease=30); m.lid(0,0,.50,.56,GLOW); [m.rod((q*.62,0,.40),(q*.80,0,.40),.08,B,STEEL,6) for q in(-1,1)]
    with m.at(1.95,-2.72,.22,-12,.92): rack(m,2,2,.95,.19)
    with m.at(.3,2.95,.2): m.stack(rc(1.15,.42,.15),[(0,0),(.95,0),(1.2,.14)],HULL,caps=(None,DARK),seam=(1,)); [m.panel([(-.40,0),(.40,0),(.40,.55),(-.40,.55)],0,DARK,.06,'vent',x=0,z=0) for _ in()]; [m.plate([(-.40,-.28),(.40,-.28),(.40,.28),(-.40,.28)],(q*.55,.42,.55),(1,0,0),UP,(0,1,0),B,DARK,.05,0.,'vent') for q in(-1,1)]
def forge(m): 
    forge_body(m); derrick(m,*DR,3.75)
    with m.at(*DR): bore(m,3.75,2.95,.46)
def armory(m):
    """replaces the forge: siege howitzer over the gate, taller stacks; drill and gear are the animated addon"""
    forge_body(m,True); derrick(m,*DR,4.45,1.12); chim(m,1.55,2.55,.9,4.3,.40,ACC)
    # gun house in front of the furnace
    with m.at(0,-1.28,2.1,36):
        m.vert([(-.1,1.08,.98),(.14,1.12,1.02),(.24,1.00,.92)],B,DARK,n=14,p=2.2,caps=(None,DARK)); m.vert([(.18,1.06,.96),(.27,1.06,.96)],B,ORNG,n=14,p=2.2)
        for q in(-1,1): m.stack([(q*.58,-.62),(q*.98,-.50),(q*.98,.66),(q*.58,.72)][::q],[(.2,0),(1.05,.02),(1.45,.14)],HULL,caps=(None,DARK),seam=(1,)); m.rod((q*.95,.0,1.0),(q*1.10,.0,1.0),.26,B,ORNG,10); m.rod((q*1.09,.0,1.0),(q*1.14,.0,1.0),.13,B,DARK,8); m.plate([(-.34,-.26),(.34,-.26),(.28,.24),(-.28,.24)],(q*.78,-.60,.62),(1,0,0),(0,.05,1),(0,-1,0),B,TEAM,.10,0.,'panel')
        c,s=np.cos(np.radians(27)),np.sin(np.radians(27))
        with m.at(0,0,1.02,M=np.array([[1.,0,0],[0,c,-s],[0,s,c]])): barrel(m,2.95,.36)
    for q in(-1,1):                                                                                  # corner casemates
        with m.at(q*2.02,-1.05,1.3,q*-24): m.vert([(0,.60,.60),(.75,.58,.58),(1.0,.44,.44)],B,HULL,n=10,p=2.6,caps=(None,DARK),seam=(1,)); m.bx((0,-.50,.52),(.52,.20,.16),GLOW); m.rod((0,-.50,.52),(0,-1.0,.56),.10,B,STEEL,8); m.rod((0,-.90,.555),(0,-1.08,.57),.15,B,DARK,8)
    with m.at(1.95,-2.72,.22,-12,1.): rack(m,2,2,1.45,.23)
def addon(m):
    n0=len(m.V)
    with m.at(*DR): bore(m,4.40,3.55,.56,11); m.vert([(4.35,.62,.62),(4.55,.50,.50)],B,ORNG,n=10,p=2.,caps=(DARK,DARK))
    n1=len(m.V); G=A3(DR[0],DR[1]-1.12,1.62)
    with m.at(*G): gear(m,.72,.24)
    return n1,G
# ------------------------------------------------------------------ Warrior Guild: a buried war helmet
def guild(m):
    m.slab(ng(5.85,12),-.05,.18,CONC,.06); m.slab(ng(5.45,12),.16,.26,DARK,.03)
    with m.at(0,.75):
        m.vert([(.2,2.62,2.40),(.8,2.72,2.48),(.95,2.60,2.38),(2.15,2.62,2.40),(3.25,2.60,2.38),(4.25,2.25,2.10),(5.05,1.55,1.48),(5.40,.95,.92)],B,[ACC,ACC,HULL,HULL,HULL,HULL,HULL],n=22,p=2.4,caps=(None,DARK),seam=(1,2,4))
        for a in(32,-32,78,-78,125,-125): m.arm([A3(*(np.array([np.sin(np.radians(a)),-np.cos(np.radians(a))])*r),z) for z,r in((3.3,2.72),(4.25,2.36),(5.05,1.66),(5.42,1.0))],[.17,.16,.13,.10],[.10,.10,.09,.08],ORNG,6,4.,side=(np.cos(np.radians(a)),np.sin(np.radians(a)),0)); [m.rod(A3(*(np.array([np.sin(np.radians(a)),-np.cos(np.radians(a))])*r),z),A3(*(np.array([np.sin(np.radians(a)),-np.cos(np.radians(a))])*(r+.09)),z+.05),.07,B,STEEL,6) for z,r in((3.75,2.62),(4.6,2.14))]
        def ar(R,a0,a1,z,k=13,ey=.93,p=2.4):
            t=np.radians(np.linspace(a0,a1,k)); c,s_=np.cos(t),np.sin(t); return np.c_[np.sign(c)*np.abs(c)**(2/p)*R,np.sign(s_)*np.abs(s_)**(2/p)*R*ey,np.full(k,z)]
        # burning eyes under a heavy brow
        for a0,a1 in((-152,-101),(-79,-28)): m.sheet([ar(2.80,a0,a1,2.36,7),ar(2.76,a0,a1,3.16,7)],B,GLOW,.05,away=(0,0,2.5))
        for a in(-140,-127,-114,-66,-53,-40): q=ar(2.80,a,a+1,2.76,2)[0]; m.bx(q,(.09,.14,.80),DARK)
        m.sheet([ar(2.72,-164,-16,2.14),ar(2.98,-162,-18,2.24),ar(2.98,-162,-18,2.42),ar(2.72,-160,-20,2.46)],B,STEEL,.1,away=(0,0,2.3),rim=DARK)
        m.sheet([ar(2.40,-172,-8,3.82),ar(2.68,-172,-8,3.62),ar(2.98,-168,-12,3.38),ar(3.00,-166,-14,3.10)],B,HULL,.16,away=(0,0,2),rim=ORNG,back=DARK,seam=(1,2),mats=lambda q:ORNG if q[0]==2 else HULL)
        m.arm([(0,-2.72,1.75),(0,-2.98,2.55),(0,-2.92,3.45),(0,-2.42,4.45),(0,-1.55,5.35),(0,0,5.85),(0,1.6,5.35),(0,2.45,4.0)],[.22,.30,.34,.32,.30,.28,.26,.20],[.20,.24,.28,.30,.34,.36,.34,.2],[STEEL,STEEL,ORNG,TEAM,TEAM,TEAM,TEAM],8,3.6,seam=(1,2,3,4,5,6))
        m.vert([(5.36,1.02,1.0),(5.50,.95,.95)],B,ORNG,n=14,p=2.2,caps=(None,DARK))
        def side():
            # cheek armour and beard of steel plates
            for i,(x,w,y0,L) in enumerate(((1.42,.34,-2.62,1.75),(2.02,.31,-2.28,1.62),(2.52,.27,-1.74,1.45))):
                a=(0,17,38)[i]; 
                with m.at(x,y0,0,-a): m.arm([(0,-.02,2.22),(0,-.32,1.72),(0,-.50,1.12),(0,-.62,.42),(0,-.70,.16)],[w*1.02,w*1.10,w,w*.72,w*.35],[.17,.20,.19,.15,.08],[STEEL,HULL,STEEL,HULL] if i!=1 else [HULL,STEEL,HULL,STEEL],8,4.,seam=(1,2,3)); m.arm([(0,-.55,.92),(0,-.60,.66)],[w*1.12,w*1.02],[.22,.21],ORNG,8,4.); m.bx((0,-.58,1.42),(.10,.10,.42),GLOW)
            # exhaust horns
            m.rod((2.40,.1,3.35),(3.02,.05,3.48),.52,B,ORNG,12,r1=.46); m.arm([(2.8,.06,3.44),(3.42,.02,3.62),(3.82,.0,4.18),(3.92,.0,4.95),(3.86,.0,5.62)],[.42,.40,.36,.32,.30],[.42,.40,.36,.32,.30],[DARK,HULL,HULL,DARK],10,2.,side=(0,1,0),seam=(1,2,3)); m.vert([(5.45,.36,.36),(5.55,.44,.44),(5.88,.44,.44),(5.98,.36,.36)],B,STEEL,x=3.86,n=10,p=2.,caps=(DARK,GLOW),seam=(1,))
            m.around(1,lambda i:None); [m.bx((3.86+np.cos(t)*.445,np.sin(t)*.445,5.72),(.12,.12,.20),GLOW) for t in np.arange(6)*np.pi/3]
        m.both(side)
    # mouth gate
    gate(m,.92,1.62,-2.42,1.2,False); m.stack([(-1.25,-3.5),(1.25,-3.5),(1.2,-2.4),(-1.2,-2.4)],[(.0,0),(.30,0)],DARK,caps=(None,STEEL)); m.bx((0,-3.4,.31),(2.3,.15,.03),ORNG,det='haz')
    def flank():
        # gun bastion
        with m.at(4.25,-.55,0):
            m.stack(ng(1.42,8),[(.2,-.08),(.75,-.08),(.85,.02),(2.35,.24),(2.50,.10),(2.80,.10),(2.86,.2)],[ACC,ORNG,HULL,DARK,HULL,DARK],caps=(None,DARK),seam=(1,2,3,4)); [m.around(1,lambda i:m.plate([(-.36,-.50),(.36,-.50),(.30,.46),(-.30,.46)],(0,-1.24,1.60),(1,0,0),(0,.15,1),(0,-1,.15),B,t,.10,0.,d_),a) for a,t,d_ in((22.5-22.5,TEAM,'panel'),(90,TEAM,'panel'),(-90,DARK,'vent'))]; m.around(8,lambda i:m.bx((0,-1.20,2.65),(.34,.12,.14),GLOW),0)
            with m.at(0,0,2.84,-10):
                m.vert([(0,.78,.78),(.16,.86,.86),(.62,.74,.74),(.86,.46,.46)],B,[DARK,HULL,HULL],n=12,p=2.6,caps=(None,DARK),seam=(1,2)); m.vert([(.86,.30,.30),(.98,.26,.26)],B,ORNG,n=8,p=2.,caps=(None,DARK)); m.panel([(-.42,.10),(.42,.10),(.34,.52),(-.34,.52)],-.74,TEAM,.08,lean=12) if 0 else None
                for q in(-1,1):
                    with m.at(q*.27,-.45,.44,M=np.array([[1.,0,0],[0,.98,-.2],[0,.2,.98]])): barrel(m,1.35,.135,False)
        # rear barrack block and wall
        m.stack(rc(1.15,1.35,.30)+[3.55,2.35],[(.2,-.05),(.7,-.05),(.8,.0),(1.75,.10),(2.15,.42)],[ACC,ORNG,HULL,HULL],caps=(None,DARK),seam=(1,2,3)); chim(m,3.55,2.9,1.9,1.7,.26); [m.plate([(-.26,-.20),(.26,-.20),(.26,.20),(-.26,.20)],(4.66,2.35+y,1.25),(0,1,0),(-.1,0,1),(1,0,.1),B,GLOW,.05,0.,None) for y in(-.55,.35)]
        m.stack([(2.4,-.95),(3.3,-1.10),(3.3,-.15),(2.4,.0)],[(.2,0),(1.75,.08),(1.95,.16)],HULL,caps=(None,DARK),seam=(1,))
        # brazier and shield post on the yard
        m.vert([(.1,.42,.42,-4.15),(.35,.42,.42,-4.15),(.45,.28,.28,-4.15),(1.45,.20,.20,-4.15),(1.62,.42,.42,-4.15),(1.92,.52,.52,-4.15),(1.92,.42,.42,-4.15),(1.80,.40,.40,-4.15)],B,[DARK,DARK,HULL,ORNG,STEEL,ORNG,DARK],x=2.35,n=10,p=2.4,crease=35); m.lid(2.35,-4.15,1.86,.46,GLOW); fire(m,2.35,-4.15,1.82,.40)
        with m.at(4.05,-2.95,.24,-30,1.): rack(m,3,2,1.05,.21)
    m.both(flank); mast=(0,1.7); m.rod((0,1.75,5.4),(0,1.75,7.1),.06,B,DARK,6); m.rod((0,1.75,7.05),(0,1.75,7.22),.10,B,ORNG,6)
    m.stack(rc(1.5,.55,.2)+[0,3.55],[(.2,0),(1.7,.0),(2.1,.25)],ACC,caps=(None,DARK),seam=(1,)); [m.plate([(-.5,-.42),(.5,-.42),(.5,.42),(-.5,.42)],(q*.72,4.10,1.0),(1,0,0),UP,(0,1,0),B,DARK,.05,0.,'vent') for q in(-1,1)]
# ------------------------------------------------------------------ HQ corner: siege howitzer
def hq(m):
    m.slab(ng(1.98,8),-.05,.16,CONC,.05); m.stack(ng(1.82,8),[(.14,0),(.50,.0),(.62,.14)],[HULL,ORNG],caps=(None,DARK),seam=(1,)); m.around(8,lambda i:m.panel([(-.42,.0),(.42,.0),(.42,.26),(-.42,.26)],-1.68,(ORNG,DARK)[i%2],.05,('haz','vent')[i%2],z=.19),0)
    m.vert([(.55,1.30,1.30),(.85,1.30,1.30),(.95,1.16,1.16)],B,[DARK,HULL],n=16,p=2.,caps=(None,DARK),seam=(1,)); m.vert([(.66,1.34,1.34),(.76,1.34,1.34)],B,GLOW,n=16,p=2.)
    with m.at(a=48):
        for q in(-1,1):
            m.stack([(q*.56,-.60),(q*1.04,-.46),(q*1.04,.70),(q*.56,.82)][::q],[(.9,0),(1.95,.02),(2.45,.18)],HULL,caps=(None,DARK),seam=(1,)); m.rod((q*1.0,.05,1.95),(q*1.18,.05,1.95),.34,B,ORNG,12); m.rod((q*1.17,.05,1.95),(q*1.23,.05,1.95),.18,B,DARK,8)
            m.sheet([[(q*.50,-1.02,1.05),(q*.98,-.90,1.05),(q*1.45,-.50,1.10)],[(q*.50,-1.08,1.85),(q*1.02,-.98,1.90),(q*1.55,-.55,1.90)],[(q*.50,-.92,2.70),(q*.95,-.82,2.62),(q*1.38,-.45,2.40)]],B,HULL,.09,away=(0,.6,1.8),rim=ORNG,back=DARK,seam=(1,),mats=lambda k:TEAM if k[1]==1 else HULL)
            m.arm([(q*1.15,.75,1.0),(q*1.42,1.18,.72),(q*1.55,1.42,.45)],[.16,.14,.10],[.16,.14,.10],ACC,6,3.); chim(m,q*.92,1.05,.75,1.85,.20)
        c,s=np.cos(np.radians(32)),np.sin(np.radians(32))
        with m.at(0,.05,1.95,M=np.array([[1.,0,0],[0,c,-s],[0,s,c]])): barrel(m,3.0,.37)
    with m.at(a=48):
        m.stack(rc(.60,.34,.10)+[0,1.22],[(.6,0),(1.45,.0),(1.65,.12)],ACC,caps=(None,DARK),seam=(1,)); furn(m,(0,1.55,1.05),(0,1,0),.26,4)
    with m.at(1.25,-.95,.60,-45,1.05): rack(m,2,1,.85,.17)
    m.lid(-.2,-1.45,.66,.01,DARK)
# ------------------------------------------------------------------ tower: armoured ring wall with four mortar forts
def tower(m):
    """r 2.1 to 3.3. Inside stand the human buttresses and the elven exo-frame"""
    P=lambda r:ng(r,8); w=lambda r,z:np.c_[P(r),np.full(8,z)]; R=[w(3.02,0),w(3.02,.34),w(2.90,.42),w(2.66,1.22),w(2.74,1.28),w(2.74,1.50),w(2.12,1.50),w(2.12,.50)]; m.shell(R,B,[DARK,ORNG,HULL,DARK,HULL,DARK,ACC],(None,DARK),crease=25,seam=(2,3,4)); m.slab(ng(2.16,8),-.04,.05,DARK); m.ring((0,0,.055),UP,1.98,.05,.04,GLOW,16)
    def face(i):
        m.plate([(-.62,-.30),(.62,-.30),(.50,.30),(-.50,.30)],(0,-2.60,.80),(1,0,0),(0,.27,1),(0,-1,.27),B,DARK,.08,0.,None); [m.plate([(-.075,-.22),(.075,-.22),(.075,.22),(-.075,.22)],(x,-2.67,.80),(1,0,0),(0,.27,1),(0,-1,.27),B,GLOW,.04,0.,None) for x in(-.42,-.14,.14,.42)]
        for x in(-.62,0,.62): m.stack(rc(.20,.17,.05)+[x,-2.38],[(1.48,0),(1.80,.03),(1.86,.07)],HULL,caps=(None,DARK),seam=(1,)); 
    def fort(i):
        m.stack([(-.66,-2.55),(-.44,-3.22),(.44,-3.22),(.66,-2.55),(.56,-2.14),(-.56,-2.14)],[(-.02,-.06),(.50,-.06),(.60,.02),(1.75,.10),(1.86,.0),(2.12,.0),(2.18,.08)],[ACC,ORNG,HULL,DARK,ORNG,DARK],caps=(None,DARK),seam=(1,2,3,4,5)); m.plate([(-.27,-.50),(.27,-.50),(.27,.22),(0,.46),(-.27,.22)],(0,-3.16,1.18),(1,0,0),(0,.09,1),(0,-1,.09),B,TEAM,.10,0.,'panel'); m.bx((0,-3.20,1.99),(.5,.07,.12),GLOW)
        m.vert([(2.12,.42,.42,-2.66),(2.30,.46,.46,-2.66),(2.46,.38,.38,-2.66)],B,HULL,n=10,p=2.2,caps=(None,DARK),seam=(1,)); c,s=np.cos(np.radians(48)),np.sin(np.radians(48))
        with m.at(0,-2.62,2.46,M=np.array([[1.,0,0],[0,c,-s],[0,s,c]])): barrel(m,1.05,.19,False)
        for q in(-1,1): m.arm([(q*.60,-2.78,.0),(q*.66,-2.80,.8),(q*.50,-2.66,1.8)],[.10,.11,.08],[.16,.15,.11],DARK,6,3.6); m.path([(q*.50,-2.3,1.9),(q*.85,-2.25,1.75),(q*1.05,-2.18,1.5)],.07,B,STEEL)
    m.around(4,face,0); m.around(4,fort,45)
JOBS={'forge':(forge,'dwarven_forge_main','building_realm_mildwarf_forge',TURN,0,0,{(17,0):(0,.35,4.75),(17,1):(0,-3.1,.7),(18,0):(2.75,1.65,3.95)}),
'armory':(armory,'dwarven_forge_upgrade_main','building_realm_mildwarf_armory',TURN,0,0,{}),
'guild':(guild,'warrior_guild_main','building_realm_mildwarf_guild',45,-.2,.1,{(17,0):(-2.35,-4.15,2.1),(17,1):(2.35,-4.15,2.1),(17,2):(0,-2.9,.7),(12,0):(0,1.75,6.8),(13,0):(3.6,-2.35,2.9)}),
'hq':(hq,'headquarter_upgrade_dwarves','building_realm_mildwarf_hq',45,-4.15,-4.0,{}),'tower':(tower,'tower_upgrade_dwarves','building_realm_mildwarf_tower',0,0,0,{})}
def export_addon(tx='building_realm_mildwarf_addon'):
    """spinning drill and gear of the Master Armory on the skeleton of the original addon (joint1 turns around z, joint2 around the gear axis)"""
    from model import NODE,Skel,mesh_parse; from sf2fig import mesh_bytes; from skaw import write_ska,order_of
    n='building_realm_dwarven_forge_upgrade_addon'; src=os.environ['SF2_REALM_ORIG']+'/'+n+'.drs'; m=BP(); n1,G=addon(m); I=parts.sk.idx; ia,ib=I['pelvis'],I['spine_1']; m.vb[n1:]=[ib]*(len(m.V)-n1); k=len(m.lowV); nl=0; C=fin(m); size=SIZE//2; uv=bakeset(C,size,tx); q=conv(split(C,uv)); R=rz(TURN)
    g2=lambda P:(np.asarray(P,float)[:,[0,2,1]]@R)[:,[0,2,1]]; V,N,F=g2(q['V']).astype('f4'),g2(q['N']).astype('f4'),np.array(q['F']); a,b,d=V[F[:,0]],V[F[:,1]],V[F[:,2]]; bad=(np.cross(b-a,d-a)*N[F].mean(1)).sum(1)<0; F[bad]=F[bad][:,::-1]
    p=drsc.parse(rd(src)); raw=bytearray(p['payload'][idx(NODE['skel'],p)]); s0=Skel(bytes(raw)); PV={x:A3(0,0,0) for x in s0.name}; PV['joint1']=A3(*DR,2.0)@R; PV['joint2']=G@R
    for i,x in enumerate(s0.name):
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),-PV[x][[0,2,1]])): struct.pack_into('<3f',raw,12+64*i+16*r,*v)
    sk=Skel(bytes(raw)); u=sorted((sk.idx['joint1'],sk.idx['joint2'])); bi=np.where(q['b']==ib,sk.idx['joint2'],sk.idx['joint1']); A=dict(V=V,N=N,UV=q['UV'],F=F,b=bi,lb=np.zeros((len(V),4),int),lw=np.tile([255,0,0,0],(len(V),1))); A['lb'][:,0]=np.searchsorted(u,bi); A['w']=A['lw']
    LV=g2(q['lowV']).astype('f4'); LF=np.array(q['lowF']); LB=np.where(np.linalg.norm(LV-np.r_[PV['joint2']][[0,2,1]],axis=1)<1.0,sk.idx['joint2'],sk.idx['joint1']); pl=dict(p['payload']); mi=idx(NODE['mesh'],p); pl[mi]=mesh_bytes(mesh_parse(pl[mi]),[A],tx+'_col',tx+'_spec'); pl[idx(NODE['skel'],p)]=bytes(raw)
    pl[idx(NODE['join'],p)]=struct.pack('<ii',1,1)+struct.pack('<i',len(u))+np.array(u,'<i2').tobytes(); pl[idx(NODE['geom'],p)]=struct.pack('<ii',1,LF.size)+LF.astype('<u2').tobytes()+struct.pack('<i',len(LV))+np.c_[LV,np.zeros(len(LV))].astype('<f4').tobytes(); w=np.zeros((len(LV),8),'<u4'); w[:,0]=struct.unpack('<I',struct.pack('<f',1))[0]; w[:,4]=LB; pl[idx(NODE['skin'],p)]=struct.pack('<ii',1,len(LV))+w.tobytes()
    open(f'{D}/{n}.drs','wb').write(drsc.build(p,pl)); textures(tx,size); print('addon tris',len(F),'verts',len(V),'box',V.min(0).round(2),V.max(0).round(2))
    o=rd(f'{NOW}dwarven_forge_upgrade_addon_animation_1.ska'); od=order_of(o); K_=65; ts=np.linspace(0,.9995,K_); tr={}; ax=(A3(0,-1,0)@R)[[0,2,1]]
    for i,x in enumerate(sk.name):
        h=sk.hash[i]; tr[(h,0)]=(np.zeros(1),np.r_[sk.local[i][3,:3],1][None]); tr[(h,1)]=(np.zeros(1),np.array([[0,0,0,1.]])); k={'joint1':((0,1,0),-3),'joint2':(ax,1)}.get(x)
        if k: th=2*np.pi*k[1]*ts/2; Q=np.c_[np.sin(th)[:,None]*np.array(k[0]),np.cos(th)]; tr[(h,1)]=(ts,Q,np.gradient(Q,ts,axis=0,edge_order=2))
    assert set(od)==set(tr); write_ska(f'{D}/{n}_animation_1.ska',od,tr,4.0416665,1)
def decals(): decal_tex('building_realm_mildwarf_decal','dwarf'); [decal(n,'building_realm_mildwarf_decal',k) for n,k in(('dwarven_forge_decal',1.28),('warrior_guild_decal',1.),('tower_decal_dwarves',1.55))]
if __name__=='__main__':
    for j in(sys.argv[1:] or [*JOBS,'addon','decals']):
        if j in('addon','decals'): (export_addon if j=='addon' else decals)(); continue
        f,n,tx,a,ox,oy,loc=JOBS[j]; m=BP(); f(m); write(m,n,tx,a,ox,oy,loc)
