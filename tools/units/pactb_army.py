"""Army buildings of the Void Cult. Dark elves: Dark Fortress, Training Grounds + Academy. Gargoyles: Onyx Temple + Silver Dome, Bloodfire + Magma Forge. Shadows: Tower of Faces, Shadow Crystal, Spire of Negation + Shadow Cathedral"""
from pactb_kit import *; from pactb_core import crown
def bladetower(m,x,y,h,r,z=0,q=1):
    """tower of the dark elf army: slim shaft that ends in a huge upright blade"""
    m.stack(ng(r,6)+[x,y],[(z,-.18*r),(z+h*.12,-.12*r),(z+h*.14,.02),(z+h*.42,.12*r),(z+h*.44,-.14*r),(z+h*.50,-.14*r),(z+h*.52,.16*r)],[CONC,DARK,HULL,ORNG,HULL,DARK],crease=20,caps=(None,DARK)); a=z+h*.50; m.arm([(x,y,a),(x,y,a+h*.14),(x,y,a+h*.32),(x,y,a+h*.50)],[r*.62,r*.95,r*.62,.01],[r*.30,r*.34,r*.24,.01],HULL,6,2.,crease=18); [m.arm([(x,y+s*r*.30,a+h*.06),(x,y+s*r*.36,a+h*.15),(x,y+s*r*.25,a+h*.34)],[r*.10,r*.20,.01],[r*.08,r*.08,.01],GLOW,4,2.) for s in(-1,1)]; [horn(m,(x+s*r*.6,y,a),(x+s*r*1.7,y,a+h*.20),r*.28,(s*r*.35,0,-h*.02),ORNG,5) for s in(-1,1)]
    for i in range(6): d=pol(1,60*i); lancet(m,A3(x,y,z+h*.19)+d*r*.83,d,r*.17,h*.17,lean=.05)
def fortress():
    look('elf'); m=BP(); plinth(m,ng(1,8)*[4.9,4.35]+[0,.65],.5); steps(m,-.05,-3.3,3.0,1.0,.5,4)
    # stepped keep with a rune gate
    m.stack(rc(2.55,2.0,.75)+[0,1.5],[(.4,-.12),(.95,-.10),(1.05,.02),(2.75,.18),(2.85,-.02),(3.15,-.04),(3.25,.30)],[CONC,DARK,HULL,ORNG,HULL,DARK],crease=20,caps=(None,DARK)); m.stack(rc(1.65,1.35,.5)+[0,1.75],[(3.2,0),(4.45,.12),(4.55,-.10),(4.85,-.10),(4.95,.20)],[HULL,ORNG,HULL,DARK],crease=20,caps=(None,DARK)); gate(m,0,-.35,.5,.95,2.05,0,.30)
    for q in(-1,1): [lancet(m,(q*.95,-.36+.0,1.35),(0,-1,0),.0001,.0001) for _ in()]; [lancet(m,(q*2.50,y,1.35),(q,0,0),.24,1.0,lean=.08) for y in(.75,1.5,2.25)]; [lancet(m,(x*q,.42,3.45),(0,-1,0),.18,.72,lean=.06) for x in(.45,1.05)]; [lancet(m,(x*q,3.09,3.45),(0,1,0),.18,.72,lean=.06) for x in(.45,1.05)]; [lancet(m,(x*q,3.47,1.35),(0,1,0),.24,1.0,lean=.08) for x in(.6,1.5)]
    # crown of blades on the keep, floating void eye
    for i in range(6): a=60*i+30; d=pol(1,a); m.arm([A3(0,1.75,4.85)+d*1.15,A3(0,1.75,5.7)+d*1.45,A3(0,1.75,7.0)+d*.95],[.24,.22,.01],[.13,.12,.01],HULL,6,2.4,side=tuple(np.cross(UP,d)),crease=26)
    hole(m,(0,1.75,5.75),.42,(.15,-1,.35),20)
    for q in(-1,1): bladetower(m,q*3.35,-.85,6.6,.78,.45); bladetower(m,q*3.15,3.65,5.2,.62,.45); m.stack(rc(.85,.34,.05)+[q*2.05,-.75],[(.4,0),(2.05,.02),(2.15,-.08),(2.35,-.06)],[HULL,ORNG,HULL],crease=20,caps=(None,DARK)); banner(m,q*1.95,-1.12,2.15,.34,1.35); m.stack(rc(.30,1.5,.05)+[q*3.45,1.45],[(.4,0),(1.85,.02),(1.95,-.08),(2.15,-.06)],[HULL,ORNG,HULL],crease=20,caps=(None,DARK)); [shard(m,(q*3.45,y,2.4),UP,.8,.10,HULL,1.) for y in(.5,1.45,2.4)]; horn(m,(q*1.75,-2.65,.4),(q*1.95,-2.35,2.35),.20,(q*.35,-.2,0),HULL,6)
    write(m,'dark_fortress_main',loc={(17,0):(0,1.75,5.75),(10,0):(0,0,8.2),(14,0):(-1.55,-3.4,0),(14,1):(1.55,-3.4,0)})
def training():
    """round duelling ground with four blade obelisks"""
    look('elf'); m=BP(); plinth(m,ng(2.95,12),.40); m.stack(ng(2.15,16),[(.38,0),(.50,0),(.52,.10)],CONC,crease=20,caps=(None,DARK)); m.ring((0,0,.53),UP,1.82,.05,.04,GLOW,32); m.ring((0,0,.53),UP,.75,.04,.04,GLOW,20)
    for i in range(12): rune(m,pol(1.55,30*i,.545),.12,(.001,0,1))
    for i in range(4):
        a=45+90*i; p=pol(2.42,a); d=pol(1,a); s=tuple(np.cross(UP,d)); m.stack(ng(.52,6)+p[:2],[(.35,0),(.95,.05),(1.05,-.05),(1.18,.10)],[CONC,ORNG,HULL],crease=20,caps=(None,DARK)); m.arm([p+UP*1.1,p+UP*1.75,p-d*.05+UP*2.75,p-d*.25+UP*3.9],[.30,.42,.30,.01],[.15,.17,.12,.01],HULL,6,2.,side=s,crease=20); [m.arm([p+d*k+UP*1.35,p+d*k*1.12+UP*1.9,p+d*(k*.8-.07)+UP*2.8],[.05,.10,.01],[.03,.05,.03],GLOW,4,2.,side=s) for k in(-.15,.15)]; [horn(m,p+A3(*s)*q*.30+UP*1.30,p+A3(*s)*q*.75+UP*2.15,.13,A3(*s)*q*.15,ORNG,5,s) for q in(-1,1)]
        # low wall with spikes between the obelisks
        for b in(-22,0,22):
            e=pol(2.60,a+45+b); 
            if abs(b)==22: m.bx((e[0],e[1],.68),(.85,.22,.60),HULL,a=-(a+45+b+90),top=.92); shard(m,e+UP*1.05,UP,.55,.075,ORNG,1.)
    # training figures: rune posts with blades
    for x,y,a in((.75,.55,20),(-.85,.35,160),(.05,-.95,270)): m.vert([(.5,.16,.16,y),(1.15,.10,.10,y),(1.25,.20,.16,y),(1.62,.22,.17,y),(1.70,.08,.08,y)],PV,STEEL,x=x,n=7,crease=26); ball(m,(x,y,1.86),.13,HULL,7,k=4); d=pol(1,a); m.rod(A3(x,y,1.48)-d*.5,A3(x,y,1.48)+d*.5,.05,PV,DARK,5); blade(m,A3(x,y,1.48)+d*.45,A3(x,y,2.05)+d*.70,.07,.04,d*.1,ORNG)
    write(m,'training_grounds_main',loc={(17,0):(0,-.95,1.95),(13,0):(2.12,-2.12,2.5)})
def academy():
    """floating rune dome carried by four arches over the ground"""
    look('elf'); m=BP()
    for i in range(4): a=45+90*i; d=pol(1,a); s=tuple(np.cross(UP,d)); m.arm([d*2.75+UP*1.0,d*2.62+UP*2.7,d*2.0+UP*3.75,d*1.10+UP*4.15],[.17,.22,.22,.18],[.24,.26,.24,.18],[HULL,HULL,ORNG],6,3.2,side=s,crease=28); shard(m,d*2.55+UP*3.25,d*.8+UP,1.0,.12,HULL,1.); m.arm([d*2.60+UP*1.4,d*2.44+UP*2.6,d*1.95+UP*3.45],[.05,.07,.02],[.05,.07,.02],GLOW,4,2.,side=s)
    m.stack(ng(1.45,8),[(3.95,.25),(4.10,0),(4.35,-.05),(4.45,.12),(5.05,.55),(5.15,.42),(5.30,.62),(6.4,1.43)],[DARK,HULL,ORNG,HULL,HULL,ORNG,HULL],crease=24,caps=(GLOW,HULL)); [shard(m,pol(1.35,45*i,4.65),pol(.4,45*i,1),.8,.085,ORNG,1.) for i in range(8)]; [lancet(m,pol(1.02,45*i+22.5-22.5,4.50),pol(1,45*i),.16,.50,lean=.62) for i in range(8)]; orbit(m,(0,0,3.7),(.1,-.12,1),1.95,.9,ORNG,28,4); shard(m,(0,0,3.25),-UP,1.0,.17,HOT,1.); write(m,'training_grounds_upgrade',size=SIZE//2)
def onyx():
    """stepped stone pyramid with a gargoyle head around the gate; front turned by 45 degrees like the original"""
    look('stone'); m=BP(); K=[STEEL,DARK,STEEL,ORNG]
    m.stack(rc(2.55,2.55,.45),[(-.3,-.05),(.32,-.05),(.36,.05)],CONC,crease=20,caps=(None,DARK)); m.stack(rc(2.25,2.05,.40)+[0,.25],[(.3,0),(.42,0),(.50,.08),(1.55,.20),(1.62,.02),(1.80,.05)],[STEEL,DARK,STEEL,ORNG,STEEL],crease=20,caps=(None,DARK)); m.stack(rc(1.65,1.55,.35)+[0,.45],[(1.75,0),(2.75,.18),(2.82,0),(3.0,.03)],[STEEL,ORNG,STEEL],crease=20,caps=(None,DARK)); m.stack(rc(1.05,1.0,.28)+[0,.55],[(2.95,0),(3.7,.12),(3.8,-.04),(4.0,0)],[STEEL,ORNG,STEEL],crease=20,caps=(None,DARK))
    # gate in the open mouth
    gate(m,0,-1.75,.32,.58,1.35,0,.25,fr=STEEL,horns=False)
    with m.at(0,-1.75,2.35): demon(m,(0,-.20,.05),2.1,PV,None,1.05,1.25,GLOW,STEEL)
    steps(m,0,-2.35,1.9,.65,.32,3)
    for q in(-1,1):
        for y,h in((-1.95,1.15),(2.05,1.35)):
            with m.at(q*2.05,y,h+.05,a=q*-20 if y<0 else 180+q*40): statue(m,1.0)
            m.stack(rc(.50,.50,.14)+[q*2.05,y],[(-.2,-.08),(h*.35,-.05),(h*.40,.03),(h*.85,.05),(h,-.04)],[STEEL,DARK,STEEL,ORNG],crease=20,caps=(None,DARK))
        [lancet(m,(q*2.10,y,.65),(q,0,0),.20,.70,lean=.12) for y in(-.45,.35,1.15)]; [horn(m,(q*1.05,y,2.95),(q*1.55,y*1.1,4.15),.15,(q*.30,0,0),HULL,5) for y in(-.35,1.35)]
    rift(m,(0,.55,4.75),1.45,1.1,a=45) if 0 else ball(m,(0,.55,4.35),.36,GLOW,10,k=5); m.ring((0,.55,4.35),(.2,-.2,1),.60,.05,.10,ORNG,18)
    write(m,'onyx_temple_main',turn=45,loc={(17,0):(0,.55,4.35),(13,0):(0,-2.05,3.25),(10,0):(0,0,6.1)})
def dome():
    """silver ribs over the temple and a silver ring of plates"""
    look('stone'); m=BP(); c=A3(0,.50,0)
    for i in range(8): a=45*i+22.5; d=pol(1,a); s=tuple(np.cross(UP,d)); m.arm([c+d*2.10+UP*1.70,c+d*2.15+UP*2.7,c+d*1.75+UP*3.9,c+d*.95+UP*4.85,c+d*.25+UP*5.25],[.14,.15,.13,.10,.07],[.16,.17,.15,.12,.08],ORNG,6,2.8,side=s,crease=34); shard(m,c+d*2.0+UP*3.45,d*.7+UP,.75,.085,HULL,1.)
    T=lambda R,z:[c+pol(R,q,z) for q in np.linspace(-68,248,15)]; m.sheet([T(1.86,3.62),T(1.42,4.30),T(.90,4.86),T(.30,5.18)],PV,STEEL,.07,away=(0,.5,2.5),rim=ORNG,back=True,crease=40); m.ring(c+UP*3.6,UP,1.95,.09,.16,ORNG,28); m.ring(c+UP*1.75,UP,2.20,.10,.18,ORNG,28); m.vert([(5.10,.30,.30,.5),(5.25,.36,.36,.5),(5.40,.22,.22,.5),(5.75,.18,.18,.5),(6.55,.01,.01,.5)],PV,ORNG,n=8,p=2.,crease=26); ball(m,c+UP*5.62,.24,GLOW,8,k=5)
    for q in(-1,1):
        with m.at(q*1.55,-1.20,1.80,a=-q*25): statue(m,.78,ORNG)
    write(m,'onyx_temple_upgrade',turn=45,size=SIZE//2)
def bloodfire():
    """crater forge: basalt horns around a lake of fire"""
    look('fire'); m=BP(); K=np.random.default_rng(5)
    P=ng(5.15,12)*(1+K.uniform(-.05,.05,(12,1))); m.stack(P,[(-.3,-.1),(.35,0),(.40,.30)],[CONC,CONC],crease=16,caps=(None,DARK)); R=lambda r,z,s:np.c_[ng(r,14)*(1+K.uniform(-s,s,(14,1))),np.full(14,z)]
    m.shell([R(3.75,.35,.04),R(3.35,1.0,.05),R(2.85,1.75,.05),R(2.55,2.35,.06),R(2.15,2.45,.05),R(1.95,2.0,.02),R(1.9,1.7,.0)],PV,STEEL,crease=16); m.stack(ng(2.0,14),[(1.5,0),(1.78,.0)],GLOW,crease=20,caps=(None,HOT)); [m.stack(ng(q,6)+pol(r_,a)[:2],[(1.70,0),(1.88,.08)],STEEL,crease=16,caps=(None,STEEL)) for r_,a,q in((1.2,40,.30),(.9,170,.38),(1.35,265,.26),(.3,310,.22))]
    for i,a in enumerate((35,75,118,160,200,340)): d=pol(1,a); h=(3.3,4.1,4.3,3.5,2.9,2.9)[i]; m.arm([d*3.35+UP*.3,d*3.55+UP*h*.40,d*3.05+UP*h*.78,d*1.95+UP*h],[.52,.44,.30,.02],[.60,.48,.32,.02],[STEEL,HULL,HULL],7,2.6,side=tuple(np.cross(UP,d)),crease=22); shard(m,d*3.55+UP*h*.62,d+UP*.5,1.0,.14,HULL,1.)
    # lava runs out through two throats beside the gate way
    for q in(-1,1): m.arm([pol(2.2,-90+q*38,2.28),pol(2.75,-90+q*38,1.95),pol(3.3,-90+q*38,1.05),pol(3.75,-90+q*38,.48),pol(4.6,-90+q*42,.45)],[.26,.28,.34,.40,.55],[.10,.10,.10,.08,.05],GLOW,6,2.6,side=tuple(pol(1,q*38)),crease=50)
    m.stack(rc(1.5,1.35,.35)+[0,-3.55],[(.3,0),(.45,0),(.52,.08),(2.35,.18),(2.45,-.02),(2.70,0)],[CONC,DARK,STEEL,ORNG,STEEL],crease=20,caps=(None,DARK)); gate(m,0,-4.60,.40,.72,1.65,0,.30,fr=STEEL,horns=False)
    with m.at(0,-4.75,2.75): demon(m,(0,-.10,.10),2.1,PV,None,1.15,1.15,GLOW,HULL)
    for q in(-1,1):
        with m.at(q*2.75,-4.15,.42,a=-q*12): m.stack(rc(.55,.55,.14),[(0,-.05),(.75,.02),(.85,-.06),(1.0,.04)],[STEEL,ORNG,STEEL],crease=20,caps=(None,DARK))
        with m.at(q*2.75,-4.15,1.62,a=-q*18): statue(m,1.15)
        m.arm([(q*1.7,-5.3,.0),(q*1.95,-5.55,1.0),(q*1.75,-5.45,2.0)],[.22,.18,.02],[.24,.20,.02],HULL,6,2.6,crease=26)
    for x,y in((1.75,4.75),(-1.85,4.65),(4.35,-1.4),(-4.35,-1.2)): m.stack(ng(.34,6)+[x,y],[(.2,0),(.9,.06),(1.0,-.05),(1.12,.08)],[HULL,ORNG,HULL],crease=20,caps=(None,HOT)); shard(m,(x,y,1.35),UP,.65,.13,GLOW,1.)
    steps(m,0,-5.05,2.2,.8,.4,3); write(m,'bloodfire_main',loc={(17,0):(1.75,4.75,1.35),(17,1):(-1.85,4.65,1.35),(12,0):(-1.3,3.5,4.2)})
def magma():
    """magma forge: a great anvil hangs on claws over the lake of fire"""
    look('fire'); m=BP(); m.stack(ng(1.25,8),[(1.6,-.2),(2.55,0),(2.62,-.12),(2.85,-.10),(2.95,.12)],[STEEL,ORNG,STEEL,HULL],crease=20,caps=(None,HULL)); m.stack(rc(1.15,.62,.2),[(2.9,.25),(3.35,.30),(3.45,.0),(3.85,-.05),(3.95,.05)],[HULL,HULL,ORNG,HULL],crease=20,caps=(None,HOT)); m.arm([(1.0,0,3.65),(1.6,0,3.70),(2.05,0,3.85)],[.32,.20,.02],[.20,.13,.02],HULL,6,2.4,side=(0,1,0),crease=24); m.arm([(-1.0,0,3.65),(-1.6,0,3.70),(-2.05,0,3.85)],[.32,.20,.02],[.20,.13,.02],HULL,6,2.4,side=(0,1,0),crease=24)
    for i in range(3): a=90+120*i; d=pol(1,a); s=tuple(np.cross(UP,d)); m.arm([d*2.35+UP*2.1,d*2.75+UP*3.6,d*2.15+UP*5.0,d*.75+UP*5.75],[.30,.30,.24,.16],[.36,.34,.28,.18],[STEEL,HULL,HULL],7,2.6,side=s,crease=26); shard(m,d*2.70+UP*4.2,d+UP*.7,1.1,.14,ORNG,1.); m.arm([d*2.50+UP*2.6,d*2.52+UP*3.6,d*2.0+UP*4.7],[.06,.09,.02],[.06,.09,.02],GLOW,4,2.,side=s)
    m.stack(ng(.95,8),[(5.35,.25),(5.55,0),(5.85,-.03),(5.95,.15),(6.3,.45)],[HULL,ORNG,STEEL,HULL],crease=22,caps=(HOT,GLOW)); [horn(m,pol(.75,a,5.75),pol(1.35,a,6.9),.17,pol(.30,a),HULL,6,tuple(pol(1,a+90))) for a in range(30,390,60)]
    write(m,'bloodfire_upgrade_main',size=SIZE//2)
def magma_ham():
    look('fire'); c=(0,0,4.85)
    f=lambda t:((0,0,-.55*(1-min(1,(t*4%1)/.72)) if 0 else .42*np.cos(2*np.pi*(t*4%1))-.10),(0,0,1),0)
    import drsc as D_; p=drsc.parse(rd(SKA_+'bloodfire_upgrade_addon_1.drs')); s=Skel(bytes(p['payload'][idx(NODE['skel'],p)])); j=[n for i,n in enumerate(s.name) if s.par[i]>=0][0]; print('joints',[(n,s.par[i]) for i,n in enumerate(s.name)],'uses',j)
    def make(m):
        on(j)
        with m.at(*c): m.stack(rc(.42,.42,.12),[(-.42,.05),(-.32,0),(.15,0),(.28,.12)],[ORNG,HULL,ORNG],crease=20,caps=(GLOW,DARK)); m.rod((0,0,.2),(0,0,.95),.09,j,DARK,6); m.ring((0,0,-.10),UP,.62,.05,.08,GLOW,16)
    addon('bloodfire_upgrade_addon_1','bloodfire_upgrade_addon_animation_1',make,{j:c},{j:f},N=65,size=512,src=SKA_+'bloodfire_upgrade_addon_1.drs')
def magma_pool():
    """second part of the magma forge: fresh lava on the crater floor (container with one static mesh)"""
    look('fire'); m=BP(); m.stack(ng(1.93,14),[(1.60,0),(1.78,.02)],GLOW,crease=20,caps=(None,HOT)); [shard(m,pol(1.55,a,1.85),UP,.35,.16,STEEL,1.) for a in range(0,360,45)]; write(m,'bloodfire_upgrade_addon_2',size=512,src=SKA_+'bloodfire_upgrade_addon_2.drs')
def mask(m,k=1.,mat=STEEL,mouth=True,eye=HOT):
    """pale face without a body, looks to -y"""
    B=kit_b.B
    with m.at(k=k):
        m.shell([[(q[0]*w,y,z+q[1]*h) for q in oval(1,1,10,2.3)] for y,z,w,h in((.10,0,.40,.56),(-.05,0,.44,.62),(-.20,-.01,.36,.52),(-.30,-.03,.20,.32))],B,mat,(DARK,mat),crease=50); m.arm([(0,-.30,.22),(0,-.37,-.02),(0,-.31,-.12)],[.03,.06,.07],[.03,.05,.03],mat,5,2.); m.plate([(-.34,.12),(0,.0),(.34,.12),(.26,.24),(0,.12),(-.26,.24)],(0,-.24,.13),(1,0,0),(0,.3,1),(0,-1,.2),B,HULL,.07,det=None)
        for q in(-1,1): m.arm([(q*.07,-.315,.07),(q*.17,-.31,.12),(q*.28,-.235,.20)],[.012,.055,.01],[.03,.045,.02],eye,5,2.,side=(0,0,1)); m.arm([(q*.19,-.30,.02),(q*.20,-.29,-.15),(q*.17,-.26,-.32)],[.028,.02,.004],[.02,.02,.01],GLOW,4,2.)
        if mouth: m.arm([(0,-.29,-.16),(0,-.31,-.28),(0,-.24,-.44)],[.06,.11,.05],[.03,.04,.03],BLACK,6,2.)
def faces():
    """pillar of masks: three stories of faces that look in every direction"""
    look('shadow'); m=BP(); c=A3(-.35,-.05,0); plinth(m,ng(1.95,8)+c[:2],.35); gate(m,c[0]-.62,c[1]-1.05,.3,.40,1.15,30,.25,horns=False) if 1 else None
    m.shell([np.c_[ng(r,8)*(1+.03*(i%2)),np.zeros(8)]+c+[0,0,z] for i,(z,r) in enumerate(((.3,1.25),(.9,1.05),(1.0,1.18),(1.25,1.18),(1.4,.90),(2.9,.78),(3.0,1.0),(3.2,1.0),(3.3,.72),(4.6,.62),(4.7,.84),(4.9,.84),(5.0,.58),(6.0,.50),(6.1,.72),(6.3,.70),(6.4,.40)))],PV,[HULL,DARK,ORNG,HULL,HULL,DARK,ORNG,HULL,HULL,DARK,ORNG,HULL,HULL,DARK,ORNG,HULL],crease=26,caps=(None,DARK))
    for z,r,n,o,k in((2.15,.76,4,45,1.05),(3.95,.60,4,0,.95),(5.50,.48,4,45,.78)):
        for i in range(n):
            a=o+360*i/n; d=pol(1,a)
            with m.at(*(c+d*(r+.10*k)+UP*z),a=-a-90): mask(m,k,ORNG if i%2 else STEEL)
    for i in range(8): a=45*i+22.5; d=pol(1,a); m.arm([c+d*1.55+UP*.3,c+d*1.40+UP*1.2,c+d*.98+UP*2.2],[.12,.10,.02],[.22,.17,.02],HULL,6,3.,side=tuple(np.cross(UP,d)),crease=28) if i%2 else None
    [horn(m,c+pol(.55,a,6.2),c+pol(1.05,a,7.7),.15,pol(.42,a),HULL,6,tuple(pol(1,a+90))) for a in range(0,360,60)]; ball(m,c+UP*6.75,.30,GLOW,10,k=5)
    write(m,'tower_of_faces_main',loc={(17,0):tuple(c+UP*6.75),(13,0):(c[0]-.55,c[1]-.75,5.0),(10,0):(0,0,8.6)})
def faces_deco():
    """masks that float around the pillar"""
    look('shadow'); m=BP(); c=A3(-.35,-.05,0)
    for a,z,k in((-100,4.8,.52),(20,3.2,.60),(150,5.9,.50),(-20,6.4,.42),(200,2.9,.55),(80,4.9,.50)):
        with m.at(*(c+pol(1.55,a,z)),a=-a-90): mask(m,k,ORNG); shard(m,(0,.05,-.62*k-.18),-UP,.4*k,.05,GLOW,1.); [shard(m,(q*.40*k,.05,.45*k),(q*.7,0,1),.45*k,.07*k,HULL,1.) for q in(-1,1)]
    write(m,'tower_of_faces_decoration',size=512)
def crystal():
    """huge magenta crystal over a claw, shards circle it"""
    look('shadow'); f_=(0,0,1)
    def make(m):
        on('root'); m.stack(ng(1.45,8),[(-.2,0),(.30,0),(.34,.15),(.70,.22),(.80,.12),(.95,.40)],[CONC,DARK,HULL,ORNG,HULL],crease=20,caps=(None,DARK)); m.ring((0,0,.36),UP,1.30,.03,.05,GLOW,24)
        for i in range(5): a=72*i+18; d=pol(1,a); s=tuple(np.cross(UP,d)); m.arm([d*1.15+UP*.3,d*1.55+UP*1.5,d*1.35+UP*2.9,d*.72+UP*4.0+UP*.5*(i%2)],[.24,.20,.15,.01],[.30,.24,.17,.01],[HULL,HULL,HULL],6,2.8,side=s,crease=26); shard(m,d*1.5+UP*1.9,d*.8+UP,.85,.10,ORNG,1.)
        on('joint1')
        with m.at(0,0,3.75): m.arm([(0,0,-2.6),(0,0,-1.2),(0,0,.5),(0,0,1.7),(0,0,3.0)],[.01,.62,.80,.52,.01],[.01,.55,.70,.46,.01],GLOW,6,2.,crease=10); m.arm([(.62,.1,-.9),(.72,.1,.1),(.80,.1,1.3)],[.02,.24,.01],[.02,.22,.01],HOT,5,2.,crease=10); m.arm([(-.55,-.2,-.6),(-.66,-.25,.5),(-.72,-.3,1.7)],[.02,.27,.01],[.02,.24,.01],HOT,5,2.,crease=10)
        on('joint2'); orbit(m,(0,0,3.3),(.15,-.1,1),1.62,.9,HULL,24,4)
        for i in range(6): p=pol(1.9,60*i+30,3.6+.5*(-1)**i); m.arm([p-UP*.45,p,p+UP*.40],[.02,.17,.02],[.02,.14,.02],(HULL,GLOW)[i%2],5,2.,crease=14)
    q=drsc.parse(rd(SRC_+'shadow_crystal_main.drs')); s=Skel(bytes(q['payload'][idx(NODE['skel'],q)])); print([(n,s.name[s.par[i]] if s.par[i]>=0 else None) for i,n in enumerate(s.name)])
    addon('shadow_crystal_main','shadow_crystal_animation_1',make,{'joint1':(0,0,3.75),'joint2':(0,0,3.3)},{'joint1':spin(1,f_,.12),'joint2':spin(-1,f_,.10,.3)},size=2048)
def negation():
    """twin spire that swallows light: leaning halves with a rift between them"""
    look('shadow'); m=BP(); plinth(m,ng(1,8)*[3.75,3.2],.40); c=A3(-1.35,-1.3,0); 
    m.stack(ng(1.60,8)+c[:2],[(.35,-.05),(.85,0),(.95,.14),(1.75,.22),(1.85,.04),(2.1,.08)],[CONC,DARK,HULL,ORNG,HULL],crease=20,caps=(None,DARK))
    for q in(-1,1): d=nrm(A3(1,-1,0))*q; s=tuple(nrm(A3(1,1,0))); m.arm([c+d*.72+UP*2.0,c+d*1.10+UP*3.4,c+d*1.0+UP*5.0,c+d*.62+UP*6.3,c+d*.10+UP*7.6],[.78,.70,.55,.34,.01],[.36,.34,.28,.20,.01],[HULL,HULL,HULL,HULL],8,2.8,side=s,crease=28); [shard(m,c+d*(1.25-.1*i)+UP*(3.2+1.2*i),d+UP*.8,1.0,.12,ORNG,1.) for i in range(3)]; [m.plate(ogive(.13,.75,.6,3),c+d*(1.10+.33-.05*i)+UP*(3.1+1.1*i),A3(*s),UP,d,PV,GLOW,.04,det=None) for i in range(2)]
    rift(m,c+UP*4.4,4.6,.75,a=-45); [lancet(m,A3(*c)+pol(1.33,a,1.0),pol(1,a),.18,.62,lean=.1) for a in range(0,360,45)]
    # court with a gate house on the right and a small shrine
    drum(m,1.95,-1.05,.40,.95,1.55,6,1,roof=1.7); gate(m,2.15,-1.80,.40,.42,1.15,0,.25,horns=False)
    m.stack(ng(1.25,8)+[1.3,1.3],[(.35,0),(.75,.05),(.80,.18),(2.6,.35),(2.72,.18),(2.9,.20)],[CONC,DARK,HULL,ORNG,HULL],crease=20,caps=(None,DARK)); [lancet(m,A3(1.3,1.3,1.0)+pol(.92,a),pol(1,a),.20,1.15,lean=.1) for a in range(0,360,45)]; shard(m,(1.3,1.3,3.25),UP,1.0,.18,GLOW,1.)
    for x,y,e,z in((-3.1,.75,(-2.0,-.55),2.0),(.2,2.5,(.75,1.75),2.4),(2.75,2.3,(1.85,1.75),2.4),(-2.6,2.3,(-1.3,.2),1.9)): buttress(m,(x,y,.3),(*e,z),.14)
    for x,y in((3.35,.75),(-3.35,-.1),(.55,-2.6)): post(m,x,y,1.05,.35)
    steps(m,2.15,-2.55,1.5,.55,.40,3); write(m,'spire_of_negation_main',loc={(17,0):(3.35,.75,1.25),(17,1):(-3.35,-.1,1.25),(12,0):(-1.35,-1.3,7.2),(10,0):(0,0,8.9)})
def neg_rings():
    look('shadow'); c=(-1.35,-1.3)
    def make(m): on('joint1'); orbit(m,(*c,3.1),UP,1.95,1.,HULL,28,3); on('joint2'); orbit(m,(*c,5.3),UP,1.60,.9,ORNG,24,4); [shard(m,A3(*c,5.3)+pol(1.60,90*i+45),UP,.7,.12,GLOW,1.) for i in range(4)]
    addon('spire_of_negation_addon','spire_of_negation_addon_animation_1',make,{'joint1':(*c,3.1),'joint2':(*c,5.3)},{'joint1':spin(1,(0,0,1),.12),'joint2':spin(-1,(0,0,1),.12,.4)})
def cathedral():
    """shadow cathedral: horned hall on the second base"""
    look('shadow'); m=BP(); x,y=1.3,1.3; m.stack(ng(1.35,8)+[x,y],[(2.85,.35),(3.05,.05),(3.25,0),(3.35,.14),(4.55,.24),(4.65,.06),(4.85,.08),(4.95,.30),(6.2,.95),(6.3,.80),(6.42,.98),(7.6,1.33)],[DARK,HULL,ORNG,HULL,DARK,ORNG,HULL,HULL,HULL,ORNG,HULL],crease=22,caps=(DARK,HULL)); [lancet(m,A3(x,y,3.45)+pol(1.12,a),pol(1,a),.24,.95,lean=.07) for a in range(0,360,45)]
    for i in range(8): a=45*i+22.5; d=pol(1,a); m.arm([A3(x,y,3.0)+d*1.30,A3(x,y,4.2)+d*1.48,A3(x,y,5.0)+d*1.40,A3(x,y,6.1)+d*(1.75 if i%2 else 1.3)],[.10,.13,.12,.01],[.14,.17,.15,.01],HULL,6,2.8,side=tuple(np.cross(UP,d)),crease=28)
    for a in(-135,45,135,-45):
        with m.at(*(A3(x,y,5.35)+pol(.88,a)),a=-a-90): mask(m,.62,ORNG)
    write(m,'spire_of_negation_upgrade_main',size=SIZE//2)
def cath_rings():
    look('shadow'); c=(1.3,1.3)
    def make(m): on('joint1'); orbit(m,(*c,6.75),(.12,0,1),1.15,.8,HULL,20,3); on('joint2'); [shard(m,A3(*c,4.0)+pol(2.0,72*i),UP,.8,.13,(GLOW,HULL)[i%2],1.) for i in range(5)]; orbit(m,(*c,3.8),UP,1.85,.7,ORNG,26,5)
    q=drsc.parse(rd(SRC_+'spire_of_negation_upgrade_addon.drs')); s=Skel(bytes(q['payload'][idx(NODE['skel'],q)])); print([(n,s.name[s.par[i]] if s.par[i]>=0 else None) for i,n in enumerate(s.name)])
    addon('spire_of_negation_upgrade_addon','spire_of_negation_upgrade_addon_animation',make,{'joint1':(*c,6.75),'joint2':(*c,3.9)},{'joint1':spin(1,(0,0,1),.10),'joint2':spin(-1,(0,0,1),.10,.4)})
U=dict(fortress=fortress,training=training,academy=academy,onyx=onyx,dome=dome,bloodfire=bloodfire,magma=magma,magma_ham=magma_ham,magma_pool=magma_pool,faces=faces,faces_deco=faces_deco,crystal=crystal,negation=negation,neg_rings=neg_rings,cathedral=cathedral,cath_rings=cath_rings)
if __name__=='__main__':
    for n in sys.argv[1:] or U: on_(); U[n]()
