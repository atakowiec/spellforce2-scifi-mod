"""Realm base buildings, round 1: headquarters + tower (mech style), farm, cattle farm, stonemason, smeltery, alchemist, blacksmith, workshop (industrial drone style), hall of heroes. Design coords: x, y (= game z, front negative), z up."""
from base_kit import *
ey=lambda m,P,y0,y1,mat,s1=1.,face=None: m.prism(P,-y1,-y0,FY(),mat,s1,face)      # polygon (x,z) pulled along y; face = front side
ex=lambda m,P,x0,x1,mat,s1=1.,face=None: m.prism(P,x0,x1,FX(),mat,s1,face)        # polygon (y,z) pulled along x
def mir(f): [f(q) for q in(-1,1)]
def vault(x0,x1,z0,h,n=6): c,w=(x0+x1)/2,(x1-x0)/2; return [(c+np.cos(a)*w,z0+np.sin(a)*h) for a in np.linspace(0,np.pi,n+1)]
def hangar(x0,x1,h,c=.4): return [(x0,0),(x0,h-c),(x0+c*1.2,h),(x1-c*1.2,h),(x1,h-c),(x1,0)]
def dish(m,x,y,z,r,ax=(.3,-.7,.6),h=.6): c=A3(x,y,z+h); m.cyl((x,y,z),c,.07,DARK,None,5); d=n_(ax); m.loft(c,c+d*r*.45,[(0,r*.25),(.5,r*.72),(1,r)],WHITE,9,caps=(None,DARK)); m.cyl(c,c+d*r*.95,.035,GOLD,None,4); m.rock(c+d*r*.95,(.08,)*3,CYAN,1,0)
def crate(m,x,y,s=.5,mat=STEEL,a=0,z=0): t=np.radians(a); X=A3(np.cos(t),np.sin(t),0); m.box((0,0,s/2),(s,s,s),mat,(A3(x,y,z),X,A3(-X[1],X[0],0),UP),.97)
# ---------------------------------------------------------------- headquarters
def hq():
    m=B(2.2)
    m.bx(-2.05,2.05,-5.0,5.75,0,.10,DARK,.99,FLOOR); m.bx(-5.9,5.9,-.95,1.92,0,.085,DARK,.99,FLOOR)
    for x,y,c in((-4.1,4.0,BLUE),(4.05,4.05,BLUE),(4.36,-2.95,CYAN),(-4.18,-4.05,HOT)):                                       # one landing pad for every race
        m.loft((x,y,0),(x,y,.07),[(0,1.92),(1,1.88)],DARK,8,caps=(None,c)); m.loft((x,y,.06),(x,y,.095),[(0,1.62),(1,1.60)],DARK,8,caps=(None,FLOOR))
    # command tower
    c=A3(0,.45,0); Z=lambda z:c+UP*z
    m.loft(Z(0),Z(1.65),[(0,2.25),(.16,2.25),(.22,2.05),(1,1.85)],WHITE,8,caps=(None,DARK)); m.loft(Z(.02),Z(.30),[(0,2.32),(1,2.30)],DARK,8); m.loft(Z(1.62),Z(2.15),[(0,1.70),(1,1.66)],WIN,8); m.loft(Z(2.12),Z(2.42),[(0,1.85),(.35,2.12),(1,2.05)],BLUE,8,caps=(DARK,FLOOR)); m.loft(Z(2.40),Z(2.47),[(0,2.10),(1,2.10)],GOLD,8,caps=(None,FLOOR)); m.loft(Z(2.45),Z(3.25),[(0,1.42),(1,1.20)],DARK,8)
    for i in range(8): a=np.pi/4*i; d=A3(np.cos(a),np.sin(a),0); m.prism([(-.16,0),(.16,0),(.12,1.55),(-.12,1.55)],1.72,2.16,(c,A3(-d[1],d[0],0),UP,d),STEEL if i%2 else BLUE,.8)
    # bridge: control room that leans out over the base, floating energy ring and spire on top
    m.loft(Z(3.15),Z(4.35),[(0,1.22),(.18,1.62),(.30,1.66),(.32,1.62),(.74,2.02),(.76,2.10),(1,1.78)],WHITE,8,caps=(DARK,BLUE)); m.loft(Z(3.545),Z(4.035),[(0,1.66),(1,2.045)],WIN,8); m.loft(Z(4.02),Z(4.12),[(0,2.13),(1,2.12)],GOLD,8); m.loft(Z(4.33),Z(5.05),[(0,1.10),(.4,1.02),(1,.62)],WHITE,8,caps=(None,DARK)); m.loft(Z(4.50),Z(4.66),[(0,1.12),(1,1.08)],CYAN,8)
    for i in range(4): a=np.pi/2*i+np.pi/4; d=A3(np.cos(a),np.sin(a),0); fr=(c,d,UP,A3(-d[1],d[0],0)); m.prism([(1.25,4.3),(1.80,4.3),(1.46,5.05),(.95,5.75),(.92,5.30)],-.11,.11,fr,BLUE)
    m.loft(Z(5.0),Z(6.75),[(0,.40),(.12,.22),(.6,.15),(1,.04)],STEEL,6); m.loft(Z(5.30),Z(5.62),[(0,.36),(1,.34)],CYAN,8); k=12
    for i in range(k): a0,a1=2*np.pi*i/k,2*np.pi*(i+1)/k; R=lambda a,r:(np.cos(a)*r,np.sin(a)*r); m.prism([R(a0,.98),R(a1,.98),R(a1,1.22),R(a0,1.22)],-.07,.07,(Z(6.05),A3(1,0,0),n_([0,1,.28]),n_([0,-.28,1])),GOLD if i%3==0 else CYAN)
    ey(m,[(-.46,2.45),(.46,2.45),(.36,3.55),(-.36,3.55)],c[1]-1.75,c[1]-1.0,BLUE,.9); ey(m,[(-.24,2.60),(.24,2.60),(.18,3.30),(0,3.45),(-.18,3.30)],c[1]-1.82,c[1]-1.6,CYAN)
    # mech bays left and right
    for q in(-1,1):
        P=[(q*1.7,0),(q*1.7,1.85),(q*4.7,1.85),(q*5.35,1.35),(q*5.35,0)]; ey(m,P,-.55,1.78,WHITE); ey(m,[(q*2.2,1.8),(q*2.2,2.05),(q*4.5,2.05),(q*4.7,1.8)],-.70,1.70,BLUE); ey(m,[(q*2.35,.08),(q*4.75,.08),(q*4.75,1.25),(q*4.45,1.55),(q*2.65,1.55),(q*2.35,1.25)],-.68,-.4,HAZ); ey(m,[(q*2.55,.09),(q*4.55,.09),(q*4.55,1.2),(q*4.35,1.4),(q*2.75,1.4),(q*2.55,1.2)],-.74,-.4,DARK)
        [ey(m,[(q*2.65,z),(q*4.45,z),(q*4.45,z+.09),(q*2.65,z+.09)],-.77,-.5,CYAN) for z in(.35,.72,1.09)]; ex(m,[(-.2,.35),(1.4,.35),(1.4,1.05),(-.2,1.05)],q*5.3,q*5.40,VENT); m.bx(q*2.6-.35,q*2.6+.35,.2,1.2,2.0,2.35,VENT,.9)
    dish(m,3.75,.6,2.0,.62); m.tank(-3.75,.6,2.0,.42,.55,STEEL,GOLD,BLUE,8)
    # reactor behind
    m.tank(0,4.15,.05,1.28,1.65,WHITE,GOLD,BLUE,10); m.loft((0,4.15,.62),(0,4.15,1.18),[(0,1.33),(1,1.33)],CYAN,10); [m.prism([(-.14,0),(.14,0),(.14,1.9),(-.14,1.9)],1.2,1.52,(A3(0,4.15,0),A3(-np.sin(a),np.cos(a),0),UP,A3(np.cos(a),np.sin(a),0)),DARK,.7) for a in np.radians([18,90,162,234,306])]; m.pipe([(0,3.0,1.45),(0,2.35,1.45)],.24,STEEL,7); m.loft((0,4.15,2.55),(0,4.15,2.95),[(0,.36),(1,.26)],DARK,8,caps=(None,CYAN))
    # gate with room for the team banners
    mir(lambda q:m.bx(min(q*1.72,q*2.02),max(q*1.72,q*2.02),-4.55,-3.75,0,2.95,WHITE,.92)); mir(lambda q:m.bx(min(q*1.62,q*2.12),max(q*1.62,q*2.12),-4.65,-3.65,0,.40,DARK,.96)); mir(lambda q:m.loft((q*1.87,-4.15,2.92),(q*1.87,-4.15,3.30),[(0,.16),(.5,.22),(1,.08)],CYAN,6)); ey(m,[(-2.0,2.42),(2.0,2.42),(1.75,2.86),(.5,2.98),(-.5,2.98),(-1.75,2.86)],-4.36,-3.85,BLUE); ey(m,[(-.42,2.34),(.42,2.34),(.30,3.16),(-.30,3.16)],-4.56,-3.75,GOLD,.9); ey(m,[(-.20,2.55),(.20,2.55),(0,2.98)],-4.62,-4.4,CYAN)
    ey(m,hangar(-1.18,1.18,1.55),-3.9,-1.3,STEEL); ey(m,hangar(-.95,.95,1.35,.3),-3.96,-3.7,DARK); ey(m,hangar(-.72,.72,1.15,.25),-4.0,-3.7,CYAN); [ey(m,[(x-.05,0),(x+.05,0),(x+.05,1.15),(x-.05,1.15)],-4.06,-3.9,DARK) for x in(-.36,0,.36)]; mir(lambda q:m.lamp(q*1.55,-4.95,.55))
    return m
# ---------------------------------------------------------------- tower
def tower():
    m=B(1.6); m.loft((0,0,-.05),(0,0,.85),[(0,1.30),(.35,1.28),(.5,1.10),(1,.95)],WHITE,8,caps=(None,DARK)); m.loft((0,0,-.02),(0,0,.16),[(0,1.38),(1,1.36)],DARK,8); [m.prism([(-.17,0),(.17,0),(.10,.95),(-.10,.95)],.95,1.36,(A3(0,0,0),A3(-np.sin(a),np.cos(a),0),UP,A3(np.cos(a),np.sin(a),0)),BLUE,.7) for a in np.arange(4)*np.pi/2]
    m.loft((0,0,.8),(0,0,6.0),[(0,.52),(1,.42)],CYAN,8)                                                                         # energy column
    for a in np.arange(4)*np.pi/2+np.pi/4: d=A3(np.cos(a),np.sin(a),0); fr=(A3(0,0,0),A3(-d[1],d[0],0),UP,d); m.prism([(-.30,.80),(.30,.80),(.22,6.0),(-.22,6.0)],.46,.84,fr,WHITE,.72); m.prism([(-.08,1.0),(.08,1.0),(.06,5.8),(-.06,5.8)],.82,.90,fr,DARK)
    for z,r,h,c in((1.25,.98,.22,DARK),(1.47,1.0,.10,GOLD),(3.05,.98,.75,BLUE),(4.30,.92,.16,DARK),(5.55,.90,.45,BLUE)): m.loft((0,0,z),(0,0,z+h),[(0,r*.96),(.25,r),(.75,r),(1,r*.94)] if h>.3 else [(0,r),(1,r)],c,8)
    [m.prism([(-.16,3.2),(.16,3.2),(.16,3.62),(0,3.74),(-.16,3.62)],.86,1.0,(A3(0,0,0),A3(-np.sin(a),np.cos(a),0),UP,A3(np.cos(a),np.sin(a),0)),CYAN) for a in np.arange(4)*np.pi/2]
    m.loft((0,0,5.98),(0,0,6.32),[(0,.62),(.4,.98),(1,.90)],WHITE,8,caps=(None,DARK)); m.loft((0,0,6.30),(0,0,6.36),[(0,.95),(1,.95)],GOLD,8,caps=(None,DARK)); m.loft((0,0,6.34),(0,0,6.62),[(0,.42),(1,.22)],DARK,8,caps=(None,CYAN)); m.rock((0,0,7.12),(.43,.43,.43),CYAN,3,0); m.loft((0,0,7.06),(0,0,7.18),[(0,.52),(1,.52)],GOLD,10)
    for a in np.arange(4)*np.pi/2+np.pi/4:                                                                                       # claws around the orb
        d=A3(np.cos(a),np.sin(a),0); P=[(.62,6.34),(.86,6.34),(.84,7.35),(.42,8.05),(.34,8.0),(.62,7.25)]; o=A3(0,0,0); w=A3(-d[1],d[0],0); m.prism([P[0],P[1],P[2],P[5]],-.10,.10,(o,d,UP,w),WHITE); m.prism([P[5],P[2],P[3],P[4]],-.09,.09,(o,d,UP,w),BLUE)
    return m
# ---------------------------------------------------------------- farms
def plantbed(m,x0,x1,y0,y1,rows=3):
    m.bx(x0,x1,y0,y1,0,.20,DARK,.99,ROCK); w=(y1-y0)/rows
    for i in range(rows): y=y0+w*(i+.5); P=[(y-w*.32,.18),(y+w*.32,.18),(y+w*.18,.48),(y-w*.18,.48)]; ex(m,P,x0+.12,x1-.12,LEAF)
def greenhouse(m,x0,x1,y0,y1,h,ribs=4,front=True):
    ey(m,[(x0-.06,0),(x1+.06,0),(x1+.06,.42),(x0-.06,.42)],y0-.03,y1+.03,YEL); ey(m,vault(x0,x1,.42,h),y0,y1,GLASS)
    for y in np.linspace(y0,y1,ribs):
        A=vault(x0-.07,x1+.07,.42,h+.07); 
        for a,b in zip(A,A[1:]): ey(m,[a,b,(b[0]*.94+(x0+x1)/2*.06,b[1]*.95),(a[0]*.94+(x0+x1)/2*.06,a[1]*.95)],y-.07,y+.07,WHITE)
    c=(x0+x1)/2
    if front: m.door(c,y0-.02,.05,.75,1.0,CYAN,YEL,1)
def farm():
    m=B(1.9); m.bx(-4.6,5.6,-1.95,5.9,0,.06,DARK,.99); greenhouse(m,-4.5,-1.7,-1.6,3.0,1.75); greenhouse(m,-1.1,1.7,-.6,4.0,1.75)
    # growth dome
    m.loft((3.85,.55,0),(3.85,.55,.55),[(0,1.75),(1,1.62)],YEL,10); m.loft((3.85,.55,.52),(3.85,.55,2.15),[(0,1.55),(.35,1.42),(.7,1.0),(.95,.42)],GLASS,10,caps=(None,HAZ)); m.loft((3.85,.55,.50),(3.85,.55,.62),[(0,1.68),(1,1.66)],WHITE,10); m.loft((3.85,.55,2.05),(3.85,.55,2.40),[(0,.46),(1,.30)],DARK,8,caps=(None,CYAN)); m.door(3.85,-1.05,.05,.7,.95,CYAN,DARK,1)
    # silos, water tower
    for x,y,h in((-3.9,4.6,2.5),(-2.5,5.0,2.1)): m.tank(x,y,.05,.62,h,WHITE,HAZ,YEL,9)
    [m.cyl((3.4+a*.75,4.6+b*.75,0),(3.4+a*.45,4.6+b*.45,2.35),.07,DARK,None,4) for a in(-1,1) for b in(-1,1)]; m.tank(3.4,4.6,2.3,.85,.95,YEL,DARK,STEEL,10,.5); m.pipe([(3.4,4.6,2.4),(3.4,4.6,.25),(1.75,4.6,.25)],.10,STEEL,5); m.pipe([(-2.5,4.4,.6),(-2.5,3.4,.6),(-2.9,3.0,.9)],.10,STEEL,5)
    plantbed(m,-.9,1.7,4.35,5.75,2); plantbed(m,4.6,5.55,2.7,5.7,3); [m.lamp(x,y,.8) for x,y in((-4.45,-2.05),(2.0,-1.7),(5.5,-1.6))]; crate(m,.1,-1.4,.5,YEL,12); crate(m,.75,-1.5,.42,LEAF,-9); crate(m,.15,-1.38,.36,LEAF,30,.5)
    return m
def cow(m,x,y,a,s=1.):
    t=np.radians(a); X=A3(np.cos(t),np.sin(t),0)*s; Y=A3(-X[1],X[0],0); fr=(A3(x,y,.06),X,Y,UP*s); b=lambda c,z,k,q=1.:m.box(c,z,k,fr,q)
    b((0,0,.50),(.95,.46,.42),WHITE,.92); b((.0,0,.74),(.55,.34,.10),DARK,.8); [b((u,v,.16),(.12,.12,.32),DARK,.9) for u in(-.34,.34) for v in(-.15,.15)]; b((.62,0,.66),(.34,.28,.28),YEL,.9); b((.80,0,.68),(.05,.24,.08),CYAN); [b((.58,v,.84),(.06,.06,.16),GOLD,.3) for v in(-.14,.14)]; b((-.50,0,.62),(.06,.06,.30),DARK)
def cattle():
    m=B(1.9); m.bx(-5.9,5.6,-2.7,5.9,0,.06,DARK,.99); greenhouse(m,-1.1,1.7,-.2,4.0,1.75); m.loft((3.85,.55,0),(3.85,.55,.55),[(0,1.75),(1,1.62)],YEL,10); m.loft((3.85,.55,.52),(3.85,.55,2.15),[(0,1.55),(.35,1.42),(.7,1.0),(.95,.42)],GLASS,10,caps=(None,HAZ)); m.loft((3.85,.55,.50),(3.85,.55,.62),[(0,1.68),(1,1.66)],WHITE,10); m.loft((3.85,.55,2.05),(3.85,.55,2.40),[(0,.46),(1,.30)],DARK,8,caps=(None,CYAN)); m.door(3.85,-1.05,.05,.7,.95,CYAN,DARK,1)
    # stable with charging bays and a meadow behind an energy fence
    ey(m,hangar(-5.3,-1.6,2.1,.55),1.9,5.6,YEL); ey(m,[(-5.1,1.95),(-1.8,1.95),(-2.35,2.42),(-4.55,2.42)],1.75,5.5,WHITE); ey(m,hangar(-5.0,-1.9,1.75,.4),1.82,2.2,HAZ); ey(m,hangar(-4.8,-2.1,1.55,.35),1.76,2.2,DARK); [ey(m,[(x-.42,.1),(x+.42,.1),(x+.42,1.15),(x-.42,1.15)],1.70,2.0,CYAN) for x in(-4.2,-3.0+.35)]; m.bx(-4.1,-2.8,3.1,4.6,2.4,2.75,VENT,.85); m.chim(-4.9,5.0,0,3.6,.24,STEEL,False)
    m.bx(-5.8,-1.5,-2.55,1.35,0,.13,YEL,.99,LEAF); P=[(-5.7,-2.45),(-3.6,-2.45),(-1.6,-2.45),(-1.6,-.6),(-1.6,1.25),(-5.7,1.25),(-5.7,-.6)]; [m.loft((x,y,0),(x,y,.95),[(0,.12),(.8,.09),(.81,.13),(1,.10)],DARK,5,caps=(None,CYAN)) for x,y in P]; Q=[P[1],P[0],P[6],P[5]],[P[2],P[3],P[4]]
    for L in Q: [m.box((0,0,z),(np.hypot(b[0]-a[0],b[1]-a[1]),.05,.07),CYAN if z>.5 else HAZ,(A3((a[0]+b[0])/2,(a[1]+b[1])/2,0),n_([b[0]-a[0],b[1]-a[1],0]),n_([a[1]-b[1],b[0]-a[0],0]),UP)) for a,b in zip(L,L[1:]) for z in(.38,.70)]
    cow(m,-4.55,-1.35,200,1.35); cow(m,-2.6,-1.5,-50,1.35); cow(m,-3.75,.3,100,1.35); cow(m,-2.4,.45,20,.95); m.bx(-5.35,-4.95,-.4,.9,.1,.42,STEEL,1.,LEAF)
    [m.cyl((3.4+a*.75,4.6+b*.75,0),(3.4+a*.45,4.6+b*.45,2.35),.07,DARK,None,4) for a in(-1,1) for b in(-1,1)]; m.tank(3.4,4.6,2.3,.85,.95,YEL,DARK,STEEL,10,.5); m.pipe([(3.4,4.6,2.4),(3.4,4.6,.25),(1.75,4.6,.25)],.10,STEEL,5); plantbed(m,-.9,1.7,4.35,5.75,2); plantbed(m,4.6,5.55,2.7,5.7,3); m.tank(.0,-1.5,.05,.50,1.5,WHITE,HAZ,YEL,8); m.tank(1.15,-1.5,.05,.50,1.2,WHITE,HAZ,YEL,8); [m.lamp(x,y,.8) for x,y in((2.0,-2.3),(5.5,-1.6))]
    return m
# ---------------------------------------------------------------- stonemason: quarry with a drill gantry
def stonemason():
    m=B(1.9); m.bx(-4.2,4.8,-4.2,3.5,0,.06,DARK,.99); [m.rock((x,y,z),R,ROCK,i,.20) for i,(x,y,z,R) in enumerate(((1.2,1.6,.55,(2.3,1.9,1.35)),(2.9,2.3,.7,(1.6,1.4,1.7)),(-.4,2.6,.5,(1.3,1.2,1.2)),(3.7,.4,.2,(1.2,1.1,.8)),(-1.0,.9,.05,(.8,.7,.5))))]; m.loft((1.25,.95,.05),(1.25,.95,.98),[(0,1.05),(1,.80)],DARK,8,caps=(None,HOT))
    for x in(-.75,3.25): [m.prism([(-.17,0),(.17,0),(.13,1),(-.13,1)],0,1,(A3(x,y,0),A3(1,0,0),A3(0,0,4.45)+A3(0,(0.95-y)*.62,0),A3(0,.24,0)),YEL) for y in(-.75,2.7)]; ey(m,[(x-.22,4.35),(x+.22,4.35),(x+.18,4.75),(x-.18,4.75)],.05,1.85,DARK); m.box((x,.95,2.3),(.14,1.7,.16),HAZ)
    ex(m,[(.60,4.70),(1.30,4.70),(1.30,5.15),(.60,5.15)],-1.25,3.75,YEL); ex(m,[(.52,5.12),(1.38,5.12),(1.38,5.22),(.52,5.22)],-1.25,3.75,HAZ); [m.loft((x,.95,5.2),(x,.95,5.42),[(0,.10),(1,.14)],HOT,6) for x in(-1.1,3.6)]
    # cutter hut and slab stack
    ey(m,hangar(-4.0,-1.7,2.1,.5),-2.6,.1,YEL); ey(m,[(-4.12,1.62),(-3.45,2.22),(-2.25,2.22),(-1.58,1.62),(-1.72,1.60),(-2.32,2.08),(-3.38,2.08),(-3.98,1.60)],-2.75,.2,DARK) if 0 else ey(m,[(-3.55,2.08),(-2.15,2.08),(-2.4,2.32),(-3.3,2.32)],-2.7,.15,DARK); m.door(-2.85,-2.6,.05,1.25,1.35,HAZ,DARK); m.door(-2.85,-2.66,.05,.95,1.12,CYAN,DARK,2); ex(m,[(-2.2,.7),(-.4,.7),(-.4,1.35),(-2.2,1.35)],-1.72,-1.62,WIN); m.chim(-3.6,-.4,1.9,1.7,.2,STEEL,False)
    m.bx(-1.0,3.6,-3.5,-2.3,0,.45,STEEL,.97,DARK); [m.box((x,-2.9,.50),(.10,1.0,.10),HAZ) for x in(-.7,3.3)]; [m.box((x,-2.9,z),(.75,.70,.42),ROCK) for x,z in((.15,.68),)]; [crate(m,x,y,s,ROCK,a,z) for x,y,s,a,z in((4.05,-3.4,.72,4,0),(4.1,-2.55,.72,-3,0),(4.05,-3.0,.66,8,.72),(-3.6,-3.6,.6,15,0),(-2.75,-3.65,.6,-6,0))]; m.lamp(-1.4,-3.9,.8); m.lamp(4.6,-1.5,.8)
    return m
def stone_addon(m):
    m.b='joint1'; m.box((1.25,.95,4.72),(.95,1.05,.55),DARK); m.loft((1.25,.95,4.45),(1.25,.95,2.75),[(0,.34),(1,.30)],STEEL,8); m.b='joint2'; m.loft((1.25,.95,3.1),(1.25,.95,1.0),[(0,.24),(.12,.40),(.3,.40),(1,.05)],GOLD,8); [m.prism([(-.05,0),(.05,0),(.05,.18),(-.05,.18)],-.5,.5,(A3(1.25+np.cos(a)*r,.95+np.sin(a)*r,z),A3(np.cos(a),np.sin(a),0),n_([0,0,1]),A3(-np.sin(a),np.cos(a),0)),STEEL) for a,r,z in((0,.36,2.35),(np.pi/2,.30,2.0),(np.pi,.24,1.65),(4.71,.18,1.35))]
    m.b='joint6'; m.loft((1.6,-3.0,1.25),(1.6,-2.8,1.25),[(0,.62),(1,.62)],STEEL,12,hint=(0,0,1)); m.teeth((1.6,-2.9,1.25),.62,10,(0,1,0),.08,.12,DARK); m.b='joint5'; m.bx(1.35,1.85,-2.78,-2.45,.4,1.45,YEL); m.cyl((1.6,-3.1,1.25),(1.6,-2.5,1.25),.12,HAZ,None,6); m.b='joint3'; m.box((.15,-2.9,.90),(.72,.66,.42),ROCK)
def stone_anim():
    s=lambda t,k=1,p=0:np.sin(2*np.pi*(k*t+p)); up=lambda t:.42*(.5+.5*np.cos(2*np.pi*3*t)); Y=(0,1,0); Zz=(0,0,1); sl=lambda t:2.7*(.5-.5*np.cos(2*np.pi*t))
    return dict(joint1=lambda t:((0,0,up(t)*.0),Zz,0),joint2=lambda t:((0,0,up(t)),Zz,360*8*t),joint6=lambda t:((.45*s(t),0,0),Y,360*10*t),joint5=lambda t:((.45*s(t),0,0),Y,0),joint3=lambda t:((sl(t),0,0),Zz,0))
# ---------------------------------------------------------------- smeltery
def smeltery():
    m=B(1.9); m.bx(-3.35,3.35,-3.7,3.7,0,.06,DARK,.99); f=A3(.75,1.55,0); m.loft(f,f+UP*3.7,[(0,1.75),(.10,1.75),(.14,1.55),(.55,1.60),(.80,1.15),(1,.95)],YEL,10); [m.loft(f+UP*z,f+UP*(z+.18),[(0,r),(1,r)],DARK,10) for z,r in((.55,1.66),(2.0,1.70),(3.0,1.22))]; m.loft(f+UP*3.65,f+UP*3.95,[(0,1.08),(1,1.15)],DARK,10,caps=(None,HOT)); m.loft(f+UP*1.05,f+UP*1.75,[(0,1.64),(1,1.66)],HOT,10); [m.prism([(-.16,0),(.16,0),(.16,2.0),(-.16,2.0)],1.5,1.86,(f,A3(-np.sin(a),np.cos(a),0),UP,A3(np.cos(a),np.sin(a),0)),DARK,.8) for a in np.radians([-120,-60,0,60,120,180])]
    m.chim(2.45,2.55,0,4.95,.34); m.chim(2.75,1.2,0,4.0,.28); m.pipe([(1.6,1.9,3.2),(2.45,2.55,3.4)],.20,STEEL,6)
    # pouring channel and moulds
    m.bx(.20,1.30,-1.2,.2,0,.95,DARK,.97); m.bx(.42,1.08,-1.5,.1,.93,1.0,STEEL,1.,HOT); m.prism([(-1.52,.98),(-1.42,1.0),(-1.62,.42),(-1.72,.42)],.48,1.02,FX(),HOT); m.bx(-2.9,2.4,-2.5,-1.6,0,.38,STEEL,.98,DARK); [m.bx(x-.02,x+.05,-2.55,-1.55,.02,.46,HAZ) for x in(-2.85,2.35)]
    ey(m,hangar(-3.2,-1.15,2.25,.5),.65,3.4,YEL); ey(m,[(-2.85,2.2),(-1.5,2.2),(-1.75,2.45),(-2.6,2.45)],.5,3.45,DARK); m.door(-2.18,.62,.05,1.1,1.35,HOT,DARK,2); ex(m,[(1.2,.8),(2.9,.8),(2.9,1.4),(1.2,1.4)],-3.2,-3.28,WIN)
    [crate(m,x,y,s,c,a,z) for x,y,s,c,a,z in((2.9,-3.2,.55,ROCK,10,0),(2.3,-3.35,.5,ROCK,-20,0),(2.6,-3.25,.42,ROCK,30,.5))]; [m.box((-2.75+.36*i,-3.3,.12+.2*j),(.30,.60,.16),GOLD) for i in range(3) for j in range(2) if i+j<3]; m.lamp(-3.15,-2.9,.9,HOT); m.lamp(3.1,-1.2,.9,HOT)
    return m
def smelt_addon(m):
    """ladle on a gantry arm"""
    m.b='joint1'; m.loft((-.95,-.6,.05),(-.95,-.6,2.9),[(0,.30),(.1,.18),(1,.14)],DARK,6); m.b='joint2'; m.box((-.1,-.6,2.95),(2.2,.24,.28),YEL); m.box((.95,-.6,2.7),(.14,.14,.4),DARK); m.b='joint3'; m.loft((.95,-.6,1.75),(.95,-.6,2.5),[(0,.30),(.3,.42),(1,.46)],STEEL,8,caps=(None,HOT)); m.cyl((.45,-.6,2.38),(1.45,-.6,2.38),.05,HAZ,None,5)
def smelt_addon2(m):
    """ingots on the belt"""
    for i in range(1,7): m.b=f'joint{i}'; x=-2.6+(i-1)*.8; m.box((x,-2.05,.47),(.36,.62,.18),HOT if i>3 else GOLD,None,.85)
def smelt_anim():
    def k(t): return .5-.5*np.cos(np.pi*np.clip(t,0,1))
    def sw(t): t=(t*2)%1; return 0 if t<.1 else 88*k((t-.1)/.2) if t<.3 else 88 if t<.6 else 88*(1-k((t-.6)/.2)) if t<.8 else 0
    c=A3(-.95,-.6)
    def tr(t):
        a=np.radians(-sw(t)); d=A3(1.9,0); r=A3(np.cos(a)*d[0]-np.sin(a)*d[1],np.sin(a)*d[0]+np.cos(a)*d[1])-d; return (r[0],r[1],0)
    return dict(joint2=lambda t:((0,0,0),(0,0,1),-sw(t)),joint3=lambda t:(tr(t),(0,0,1),-sw(t)))
def belt(i):
    """ingots travel along the belt and dive into it at the end, so the jump back stays hidden"""
    def f(t): x0=-2.6+(i-1)*.8; u=-2.6+((x0+2.6+4.8*2*t)%4.8); d=min(u+2.6,2.2-u); return ((u-x0,0,-.32*float(np.clip(1-d/.32,0,1))),(0,0,1),0)
    return f
# ---------------------------------------------------------------- alchemist: laboratory
def alchemist():
    m=B(1.9); m.loft((-.5,.2,0),(-.5,.2,.07),[(0,4.0),(1,3.95)],DARK,12,caps=(None,FLOOR)); c=A3(-.7,.5,0); m.loft(c,c+UP*1.55,[(0,2.15),(.12,2.15),(.18,2.0),(1,1.85)],YEL,10); m.loft(c,c+UP*.24,[(0,2.22),(1,2.2)],DARK,10); m.loft(c+UP*.95,c+UP*1.32,[(0,1.95),(1,1.92)],WIN,10); m.loft(c+UP*1.5,c+UP*1.72,[(0,2.0),(1,1.98)],WHITE,10); m.loft(c+UP*1.7,c+UP*2.95,[(0,1.75),(.4,1.52),(.75,1.05),(.98,.45)],GLASS,10); m.loft(c+UP*2.88,c+UP*3.25,[(0,.52),(1,.36)],DARK,8,caps=(None,PURP)); m.door(-.7,-1.55,.05,1.0,1.25,CYAN,DARK,1); m.bx(-1.35,-.05,-2.6,-1.5,0,.16,DARK,.96,FLOOR)
    # reactor sphere held by three arms
    p=A3(1.7,1.6,0); m.loft(p,p+UP*1.0,[(0,.95),(.25,.90),(1,.55)],DARK,8); s=p+UP*2.15; m.loft(s-UP*.95,s+UP*.95,[(0,.30),(.15,.68),(.38,.93),(.62,.93),(.85,.68),(1,.30)],PURP,10); [m.loft(s+UP*z,s+UP*(z+.14),[(0,r),(1,r)],HAZ if z else GOLD,10) for z,r in((-.07,1.02),)]
    for a in np.radians([30,150,270]): d=A3(np.cos(a),np.sin(a),0); w=A3(-d[1],d[0],0); m.prism([(.60,.3),(.95,.3),(1.22,1.9),(1.05,1.9)],-.11,.11,(p,d,UP,w),YEL); m.prism([(1.05,1.9),(1.22,1.9),(.62,3.35),(.45,3.25)],-.10,.10,(p,d,UP,w),YEL)
    m.loft(p+UP*3.1,p+UP*3.45,[(0,.66),(1,.58)],WHITE,8); m.cyl(p+UP*3.4,p+UP*4.9,.10,STEEL,.05,5); [m.loft(p+UP*z,p+UP*(z+.10),[(0,r),(1,r)],CYAN,8) for z,r in((3.7,.34),(4.05,.27),(4.4,.20))]
    for i,(x,y,h) in enumerate(((-3.55,-.9,1.55),(-3.75,.35,1.9),(-3.45,1.6,1.55))): m.loft((x,y,0),(x,y,.35),[(0,.50),(1,.46)],DARK,8); m.cyl((x,y,.32),(x,y,.35+h),.40,PURP,None,8); m.loft((x,y,.3+h),(x,y,.72+h),[(0,.46),(.6,.44),(1,.24)],WHITE,8); m.box((x-.41,y,.35+h/2),(.08,.14,h),DARK); m.pipe([(x+.1,y,.62+h),(x+.75,y*.8+.1,.62+h),(x+1.1,y*.7+.15,1.62)],.09,STEEL,5)
    m.tank(-1.6,3.35,.05,.62,1.9,YEL,DARK,STEEL,9); m.tank(-.2,3.6,.05,.52,1.4,WHITE,HAZ,YEL,8); m.pipe([(-1.6,2.8,1.4),(-1.3,2.2,1.4)],.12,STEEL,6); m.pipe([(1.7,.8,.5),(1.5,-.1,.5),(1.0,.1,.5)],.15,STEEL,6); [crate(m,x,y,s,c_,a) for x,y,s,c_,a in((1.55,-2.0,.55,YEL,8),(2.2,-1.7,.45,WHITE,-14))]; m.lamp(.45,-3.2,.85,PURP); m.lamp(-1.85,-3.2,.85,PURP)
    return m
# ---------------------------------------------------------------- blacksmith + workshop
def arm(m,x,y,z,a,k=1.,tool=HOT,b=None):
    """robot arm with a welding tip"""
    t=np.radians(a); d=A3(np.cos(t),np.sin(t),0); o=A3(x,y,z); m.loft(o,o+UP*.35*k,[(0,.34*k),(1,.26*k)],DARK,8); e=o+UP*1.35*k-d*.25*k; w=o+UP*1.55*k+d*.85*k; h=w+d*.28*k-UP*.55*k; m.box((0,0,0),(.24*k,.26*k,np.linalg.norm(e-o)),YEL,((o+e)/2+UP*.1*k,n_(np.cross(n_(np.cross(e-o,d)),n_(e-o))),n_(np.cross(e-o,d)),n_(e-o))); m.rock(e,(.22*k,)*3,DARK,1,0); m.cyl(e,w,.12*k,YEL,.09*k,6); m.rock(w,(.16*k,)*3,DARK,2,0); m.cyl(w,h,.08*k,STEEL,.06*k,5); m.bip(h+UP*.05,h-UP*.22*k,.09*k,tool,m.b,4,.3)
def blacksmith():
    m=B(1.9); m.bx(-3.9,4.5,-3.7,3.3,0,.06,DARK,.99); ey(m,hangar(-3.7,.95,2.75,.75),-1.5,3.1,YEL); ey(m,[(-3.05,2.70),(.30,2.70),(-.25,3.12),(-2.5,3.12)],-1.65,3.0,DARK); ey(m,hangar(-3.05,.30,2.25,.55),-1.62,-1.2,HAZ); ey(m,hangar(-2.8,.05,2.05,.45),-1.70,-1.2,DARK); ey(m,[(-2.6,.1),(-.15,.1),(-.15,1.7),(-2.6,1.7)],-1.74,-1.4,WIN); ey(m,[(-2.45,.08),(-.3,.08),(-.3,.55),(-2.45,.55)],-1.78,-1.5,HOT)
    for y in(-.4,.8,2.0): ex(m,[(y-.13,0),(y+.13,0),(y+.09,2.05),(y-.09,2.05)],-3.86,-3.6,DARK); ex(m,[(y-.13,0),(y+.13,0),(y+.09,2.05),(y-.09,2.05)],.85,1.12,DARK)
    m.bx(-2.3,-.5,-.5,.7,3.1,3.42,VENT,.9); m.chim(-.05,2.3,2.5,1.9,.32); m.chim(-1.2,2.3,2.6,1.45,.26)
    # forging place in front: press with glowing blade
    m.loft((-1.5,-2.75,0),(-1.5,-2.75,.55),[(0,.62),(.3,.56),(1,.60)],DARK,8,caps=(None,STEEL)); m.box((-1.5,-2.75,.62),(1.5,.20,.09),HOT); arm(m,-2.9,-2.7,0,-2,1.0); arm(m,-.1,-2.85,0,182,1.0)
    # yard on the right (the Workshop stands here later)
    [m.box((3.2,.2+.42*i,.14),(1.9,.26,.16),STEEL) for i in range(3)]; [m.box((3.2,.4+.42*i,.32),(1.7,.24,.16),STEEL) for i in range(2)]; [crate(m,x,y,s,c,a,z) for x,y,s,c,a,z in((2.4,-2.1,.62,YEL,5,0),(3.15,-2.2,.55,STEEL,-12,0),(2.5,-2.1,.45,HAZ,20,.62))]; m.tank(3.7,2.4,.05,.48,1.0,STEEL,HAZ,YEL,8); [m.lamp(x,y,.85,HOT) for x,y in((-3.75,-3.5),(4.3,-2.9))]
    return m
def workshop():
    """added to the blacksmith: open assembly bay with a walker frame under a gantry crane. It stands on the yard, nothing touches the main hall"""
    m=B(1.9); m.bx(1.35,4.62,-1.3,3.75,.05,.58,DARK,.985,FLOOR); m.bx(1.30,4.66,-1.36,-1.24,.06,.62,HAZ); [m.bx(4.55,4.68,y,y+.9,.06,.66,HAZ) for y in(-1.2,.9,2.8)]
    for y in(-.95,3.35): [m.prism([(-.17,0),(.17,0),(.13,1),(-.13,1)],-.15,.15,(A3(x,y,.55),A3(1,0,0),A3(0,0,3.35),A3(0,1,0)),YEL) for x in(1.68,4.32)]; ex(m,[(y-.24,3.85),(y+.24,3.85),(y+.20,4.35),(y-.20,4.35)],1.35,4.62,YEL); m.loft((3.0,y,4.3),(3.0,y,4.55),[(0,.12),(1,.18)],HOT,6)
    [m.bx(x-.13,x+.13,-1.05,3.45,4.33,4.50,DARK) for x in(1.9,4.1)]
    # half built walker, armour still missing on the right side
    o=A3(2.95,.75,.58); k=1.22; W=lambda x,y,z:o+A3(x,y,z)*k; F_=(o,A3(k,0,0),UP*k,A3(0,-k,0)); F3=(o,A3(k,0,0),A3(0,k,0),UP*k)
    mir(lambda q:m.loft(W(q*.45,0,0),W(q*.42,0,.95),[(0,.28),(.2,.20),(1,.24)],DARK,6)); mir(lambda q:m.box((q*.45,-.15,.11),(.42,.85,.22),STEEL,F3,.8)); m.box((0,0,1.0),(1.05,.62,.30),DARK,F3); m.prism([(-.70,1.12),(.70,1.12),(.92,1.88),(.55,2.28),(-.55,2.28),(-.92,1.88)],-.45,.50,F_,WHITE,.86); m.prism([(-.20,1.45),(.20,1.45),(.20,1.80),(0,1.92),(-.20,1.80)],.44,.54,F_,CYAN)
    m.loft(W(-.90,0,1.78),W(-1.22,0,1.78),[(0,.36),(1,.28)],BLUE,8,hint=(0,0,1)); m.cyl(W(-1.08,0,1.7),W(-1.12,-.25,.95),.15*k,WHITE,.18*k,6); m.loft(W(.90,0,1.78),W(1.05,0,1.78),[(0,.28),(1,.26)],DARK,8,hint=(0,0,1),caps=(None,CYAN)); m.box((0,-.12,2.42),(.44,.44,.30),DARK,F3,.8); m.box((0,-.33,2.42),(.32,.06,.08),CYAN,F3)
    arm(m,4.15,.55,.55,165,1.05,HOT); arm(m,2.0,2.75,.55,-42,1.15,CYAN); crate(m,3.1,3.0,.5,STEEL,10,.57); crate(m,2.05,-.75,.5,YEL,-8,.57)
    return m
def work_addon(m): m.b='joint1'; m.box((3.0,1.3,4.62),(2.7,.5,.26),HAZ); m.box((2.55,1.3,4.35),(.55,.6,.45),DARK); m.cyl((2.55,1.3,3.45),(2.55,1.3,4.2),.04,STEEL,None,4); m.loft((2.55,1.3,3.2),(2.55,1.3,3.5),[(0,.12),(1,.22)],GOLD,6)
work_anim=lambda:dict(joint1=lambda t:((0,1.15*np.sin(2*np.pi*t),0),(0,0,1),0))
# ---------------------------------------------------------------- hall of heroes
def hologram(m,x,y,z,kind):
    """guardian made of light on a projector"""
    o=A3(x,y,z); m.loft(o,o+UP*.55,[(0,.72),(.5,.66),(.6,.50),(1,.46)],DARK,8,caps=(None,CYAN)); m.loft(o+UP*.10,o+UP*.24,[(0,.75),(1,.74)],GOLD,8); h=o+UP*.62; mt=CYAN
    if kind: # knight with a sword
        mir(lambda q:m.loft(h+A3(q*.17,0,0),h+A3(q*.12,0,.85),[(0,.13),(1,.16)],mt,5)); m.loft(h+UP*.8,h+UP*1.55,[(0,.22),(.7,.36),(1,.24)],mt,6,.75); m.rock(h+UP*1.75,(.17,.18,.20),mt,4,0); mir(lambda q:m.rock(h+A3(q*.42,0,1.45),(.19,.19,.17),mt,5,0)); mir(lambda q:m.cyl(h+A3(q*.45,0,1.4),h+A3(q*.10,-.32,1.0),.085,mt,None,5)); m.bip(h+A3(0,-.34,1.35),h+A3(0,-.34,-.02),.10,WHITE,'b',4,.25); m.box((0,-.34,1.12),(.42,.09,.08),GOLD,(h,A3(1,0,0),A3(0,1,0),UP))
    else: # crystal guardian with a staff
        m.loft(h,h+UP*1.0,[(0,.40),(1,.15)],mt,6); m.loft(h+UP*.95,h+UP*1.5,[(0,.15),(.8,.30),(1,.15)],mt,6,.7); m.rock(h+UP*1.72,(.15,.16,.20),mt,4,0); [m.bip(h+A3(q*.10,.10,1.4),h+A3(q*.75,.28,2.15-.35*k),.09,mt,'b',4) for q in(-1,1) for k in(0,1)]; m.cyl(h+A3(.42,-.2,0),h+A3(.42,-.2,1.9),.045,WHITE,None,4); m.bip(h+A3(.42,-.2,1.8),h+A3(.42,-.2,2.35),.13,GOLD,'b',4); mir(lambda q:m.cyl(h+A3(q*.28,0,1.38),h+A3(q*.42,-.2,1.05),.07,mt,None,5))
def hall():
    m=B(2.1); W_=lambda x,y0,y1,z0,z1,mat,s=.97,t=None:m.bx(-x,x,y0,y1,z0,z1,mat,s,t)
    W_(4.1,-1.55,4.1,0,.55,DARK,.985,FLOOR); W_(3.2,-.2,4.0,.5,1.55,WHITE,.96,FLOOR); W_(3.26,-.26,4.06,.55,.78,BLUE); W_(2.3,.75,3.9,1.5,2.55,WHITE,.95,DARK); W_(2.36,.69,3.96,1.55,1.75,GOLD); W_(1.45,1.25,3.6,2.5,3.36,WHITE,.96,DARK); m.loft((.05,2.16,3.30),(.05,2.16,3.43),[(0,.98),(1,.92)],GOLD,10,caps=(None,FLOOR)); m.loft((.05,2.16,3.35),(.05,2.16,3.44),[(0,.70),(1,.70)],DARK,10,caps=(None,CYAN))
    n=9
    for i in range(n): z=3.36*(i+1)/n; y=-3.1+4.35*i/n; m.bx(-.82,.82,y,1.5,3.36*i/n,z,STEEL,1.,FLOOR if i%2 else STEEL)
    for q in(-1,1): m.prism([(-3.25,0),(1.5,3.62),(1.5,3.3),(-2.6,0)],q*.82,q*1.06,FX(),BLUE); m.prism([(-3.28,.0),(-3.28,.12),(1.45,3.72),(1.5,3.60),(-3.1,.0)],q*.90,q*.98,FX(),CYAN)
    # hero gate: hexagon of light with crystal-sharp crown
    g=A3(0,3.45,4.55); H=lambda r,k:A3(np.sin(k*np.pi/3)*r,0,np.cos(k*np.pi/3)*r); fr=(g,A3(1,0,0),UP,A3(0,-1,0)); q2=lambda v:(v[0],v[2])
    for i in range(6): m.prism([q2(H(1.22,i)),q2(H(1.22,i+1)),q2(H(1.66,i+1)),q2(H(1.66,i))],-.24,.24,fr,WHITE if i%2 else BLUE,.94)
    m.prism([q2(H(1.24,i)) for i in range(6)],-.06,.06,fr,PURP); [m.prism([q2(H(1.55,i)+A3(-w,0,0)),q2(H(1.55,i)+A3(w,0,0)),q2(H(1.55,i)*1.0+H(l,i))],-.14,.14,fr,GOLD,.6) for i,w,l in((0,.26,.72),(1,.22,.55),(5,.22,.55))]; mir(lambda q:m.prism([(q*.95,3.3),(q*1.95,3.3),(q*1.75,4.3),(q*1.40,4.0)],-3.8,-3.1,FY(),DARK,.9))
    # four monoliths and two guardians
    for x,y,h in((-3.6,-1.0,3.3),(3.6,-1.0,3.3),(-3.55,3.45,4.3),(3.55,3.45,4.3)): m.loft((x,y,.5),(x,y,.95),[(0,.52),(1,.46)],DARK,4,ph=.5); m.loft((x,y,.9),(x,y,h),[(0,.42),(.85,.30),(1,.05)],WHITE,4,ph=.5); m.prism([(-.09,1.15),(.09,1.15),(.06,h*.80),(-.06,h*.80)],.24,.33,(A3(x,y,0),A3(1,0,0),UP,A3(0,-1,0)),CYAN)
    hologram(m,-2.25,-1.05,.55,1); hologram(m,2.25,-1.05,.55,0); mir(lambda q:ey(m,[(q*1.35,.75),(q*2.9,.75),(q*2.9,1.35),(q*1.35,1.35)],-.24,.1,WIN)); mir(lambda q:m.lamp(q*1.5,-3.0,.9,CYAN))
    return m
# ---------------------------------------------------------------- building site: floor, corner cranes, outline of light
def frame(x0,x1,y0,y1,h,full=True):
    m=B(1.9); cx,cy=(x0+x1)/2,(y0+y1)/2; m.bx(x0,x1,y0,y1,0,.10,DARK,.985,FLOOR); [m.bx(a,b,c,d,.04,.2,HAZ) for a,b,c,d in((x0,x1,y0,y0+.16),(x0,x1,y1-.16,y1),(x0,x0+.16,y0,y1),(x1-.16,x1,y0,y1))]; i=.55; C=[(x0+i,y0+i),(x1-i,y0+i),(x1-i,y1-i),(x0+i,y1-i)]
    for x,y in C: m.bx(x-.24,x+.24,y-.24,y+.24,0,.42,DARK,.9); m.bx(x-.11,x+.11,y-.11,y+.11,.4,h,YEL); m.loft((x,y,h),(x,y,h+.3),[(0,.12),(.5,.18),(1,.08)],HOT,6)
    for a,b in zip(C,C[1:]+C[:1]):
        d=n_([b[0]-a[0],b[1]-a[1],0]); L=np.hypot(b[0]-a[0],b[1]-a[1]); fr=(A3((a[0]+b[0])/2,(a[1]+b[1])/2,0),d,A3(-d[1],d[0],0),UP); m.box((0,0,h-.12),(L,.16,.20),YEL,fr); m.box((0,0,h*.5),(L,.09,.10),CYAN,fr)
        o=A3(a[0],a[1],.5); e=A3(b[0],b[1],h*.5); m.cyl(o,e,.05,DARK,None,4)
    if full: ex(m,[(cy-.16,h),(cy+.16,h),(cy+.16,h+.26),(cy-.16,h+.26)],x0+i,x1-i,HAZ); m.box((cx+.6,cy,h-.05),(.5,.55,.35),DARK); m.cyl((cx+.6,cy,h-.75),(cx+.6,cy,h-.1),.035,STEEL,None,4); m.box((cx+.6,cy,h-.85),(.26,.26,.22),HOT)   # nothing inside: the real building grows here
    return m
