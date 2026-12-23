"""Working buildings and farm of the Void Cult: stonemason, smeltery, alchemist, beetle breeder (farm) with its brood tower, hall of heroes"""
from pactb_kit import *
def block(m,x,y,z,w,d,h,a=0,mat=STEEL): m.at; m.bx((x,y,z+h/2),(w,d,h),mat,.0,a)
def stonemason():
    """quarry: a raw block floats between four claws while a ring of light cuts it"""
    look('elf'); m=BP(); plinth(m,ng(1,8)*[4.35,3.55]+[-.25,.05],.35); 
    # cutting pit with claws
    c=A3(1.25,.2,0); m.stack(ng(1.95,10)+c[:2],[(.35,0),(.62,0),(.64,.14),(.50,.30)],CONC,crease=20,caps=(None,BLACK)); m.ring(c+UP*.65,UP,1.72,.06,.05,GLOW,28)
    for i in range(4): a=45+90*i; d=pol(1,a); m.arm([c+d*2.05+UP*.3,c+d*2.35+UP*1.5,c+d*2.05+UP*2.9,c+d*1.15+UP*4.0],[.26,.24,.18,.02],[.36,.30,.22,.02],[HULL,HULL,ORNG],6,3.2,side=tuple(np.cross(UP,d)),crease=28); shard(m,c+d*2.30+UP*1.9,d*.8+UP,1.0,.11,HULL,1.); shard(m,c+d*1.25+UP*3.85,-d+UP*-.3,.5,.07,GLOW,1.)
    # raw rock floating in two halves
    r=np.random.default_rng(3)
    for s,z in((-1,1.55),(1,2.55)):
        P=ng(.95,7,.2)*(1+r.uniform(-.16,.16,(7,1)))+c[:2]; m.stack(P,[(z-.42,.30 if s<0 else .05),(z-.20,.02),(z+.20,.0),(z+.42,.05 if s<0 else .38)],STEEL,crease=14,caps=(STEEL if s<0 else GLOW,GLOW if s<0 else STEEL))
    # tool chapel and cut stone
    drum(m,-2.85,1.15,.35,1.12,1.8,6,1,roof=2.1); gate(m,-2.85,.25,.35,.38,1.15,0,.25,horns=False); spire(m,-3.55,2.35,4.9,.36,z=.3); buttress(m,(-1.35,2.2,.3),(-2.0,1.6,1.9),.12)
    for x,y,z,w,a in((-2.9,-1.75,.35,.62,8),(-2.15,-1.95,.35,.62,-6),(-2.55,-1.85,.97,.60,20),(-1.35,-2.35,.35,.55,30)): block(m,x,y,z,w,w*.9,.60,a); m.bx((x,y,z+.61),(w*.6,w*.5,.02),GLOW,a=a) if z>.9 else None
    for x,y in((-3.85,-.55),(1.3,-3.0),(3.1,2.2)): post(m,x,y,1.05,.3)
    write(m,'stonemason_main',loc={(14,0):(-4.15,-1.2,0),(17,0):(1.3,-3.0,1.2),(17,1):(-3.85,-.55,1.2),(10,0):(0,0,6.6)})
def stonemason_ring():
    look('elf'); c=(1.25,.2,2.05)
    def make(m):
        on('root') if 0 else on('joint1')
        with m.at(*c):
            m.ring((0,0,0),UP,1.42,.10,.10,HULL,24); m.ring((0,0,0),UP,1.29,.035,.05,GLOW,24)
            for i in range(10): a=36*i; d=pol(1,a); t=pol(1,a+90); shard(m,d*1.56,d+t*.9,.42,.09,ORNG,.4,(0,0,1))
            for i in range(5): d=pol(1.18,72*i); shard(m,d,-d,.34,.05,GLOW,1.)
    addon('stonemason_addon','stonemason_animation_1',make,{'joint1':c},{'joint1':lambda t:((0,0,.10*np.sin(4*np.pi*t)),(0,0,1),1080*t)})
def smeltery():
    """horned skull furnace, molten light runs from its jaw into the moulds"""
    look('elf'); FAC[0]=False; m=BP(); plinth(m,ng(1,8)*[4.25,3.45]+[1.0,-.75],.35)
    m.stack(ng(2.0,8)+[-.55,.3],[(.3,-.15),(.8,-.1),(.95,.05),(1.9,.12),(2.05,-.02),(2.3,-.02),(2.45,.22)],[CONC,DARK,HULL,ORNG,HULL,HULL],crease=22,caps=(None,DARK))
    with m.at(-.55,.0,3.05,a=-20): demon(m,(0,-.55,.25),3.4,PV,None,.95,1.1,HOT,HULL); m.stack(ng(1.05,8)+[0,.35],[(-.7,-.25),(.2,-.05),(.9,.10),(1.15,.40)],[HULL,DARK,HULL],crease=24,caps=(None,GLOW))
    for i,a in enumerate((60,120,180,240)): d=pol(1,a); buttress(m,A3(-.55,.3,.3)+d*2.5,A3(-.55,.3,2.5)+d*1.6,.16)
    # chimneys
    for x,y,h in((-1.95,1.35,5.2),(.70,1.75,4.6)): m.shell([np.c_[ng(r,7),np.zeros(7)]+[x+q*.0,y+q,z] for z,r,q in((.3,.52,0),(1.2,.42,0),(h*.62,.34,.03),(h*.64,.44,.03),(h*.69,.44,.03),(h*.71,.31,.03),(h*.96,.28,.10),(h,.38,.11))],PV,[HULL,HULL,ORNG,HULL,ORNG,HULL,ORNG],crease=26,caps=(None,HOT))
    # channel and moulds with bright metal
    with m.at(-.55,.0,0,a=-20):
        m.arm([(0,-1.6,1.75),(0,-2.05,1.55),(0,-2.35,.75)],[.34,.32,.30],[.10,.10,.10],HOT,6,3.,side=(1,0,0)); m.bx((0,-2.55,.55),(1.05,.9,.5),HULL); m.bx((0,-2.55,.80),(.82,.68,.04),HOT)
    for i in range(3): y=-2.3+.95*i; m.bx((3.55,y,.55),(1.9,.70,.42),HULL); m.bx((3.55,y,.76),(1.66,.46,.04),(HOT,GLOW,HOT)[i]); [m.bx((3.55+q*1.0,y,.62),(.12,.80,.60),ORNG) for q in(-1,1)]
    for i in range(6): m.prism([(-.13,-.08),(.13,-.08),(.09,.08),(-.09,.08)],-.42,.42,(A3(2.1+(i%3)*.32,1.35,.45+(i//3)*.18),A3(1,0,0),UP,A3(0,-1,0)),PV,ORNG,0.)
    for x,y in((4.75,-1.0),(-2.4,-2.6)): post(m,x,y,1.05,.3)
    spire(m,3.3,1.35,3.9,.32,z=.3); write(m,'smeltery_main',loc={(17,0):(4.75,-1.0,1.2),(17,1):(-2.4,-2.6,1.2),(12,0):(-1.95,1.45,5.5),(13,0):(3.3,1.0,2.9),(10,0):(0,0,6.4)})
def smeltery_ham():
    """rune hammer that beats the metal in the front mould"""
    look('elf'); c=(1.35,-2.75,1.9)
    def make(m):
        on('joint1')
        with m.at(*c): m.stack(rc(.34,.34,.10),[(-.55,.04),(-.45,0),(.05,0),(.15,.10)],[ORNG,HULL,ORNG],crease=20,caps=(GLOW,DARK)); m.rod((0,0,.1),(0,0,.95),.07,'joint1',DARK,6); shard(m,(0,0,1.15),UP,.7,.12,GLOW,1.); [horn(m,(q*.30,0,-.1),(q*.70,0,.55),.12,(q*.18,0,0),HULL,5,(0,1,0)) for q in(-1,1)]; m.ring((0,0,-.18),UP,.52,.05,.08,GLOW,14)
        on('root'); m.stack(rc(.62,.52,.14)+[c[0],c[1]],[(.2,-.05),(.62,.0),(.72,.05)],HULL,crease=20,caps=(None,HOT)); [m.arm([(c[0]+q*.72,c[1],.3),(c[0]+q*.88,c[1],1.5),(c[0]+q*.70,c[1],2.8)],[.12,.11,.02],[.16,.14,.02],HULL,6,3.,side=(0,1,0),crease=28) for q in(-1,1)]
    f=lambda t:((0,0,(lambda u:.55*(3*u*u-2*u**3) if u<1 else 0)(min(1,(t*4%1)/.75)) if (t*4%1)<.75 else .55*(1-((t*4%1)-.75)/.25)**2*1.0 if 0 else (.55*(1-np.cos(2*np.pi*(t*4%1)))/2)**1.0-.62),(0,0,1),0)
    addon('smeltery_main_addon','smeltery_main_addon_animation',make,{'joint1':c},{'joint1':f},N=65)
def vessel(m,x,y,z,r,h,mat=GLOW):
    """soul vessel: light in a silver cage"""
    B=kit_b.B; m.vert([(z-.05,r*1.05,r*1.05,y),(z+.12,r*1.2,r*1.2,y),(z+.20,r*.9,r*.9,y)],B,HULL,x=x,n=8,p=2.,crease=26,caps=(DARK,DARK)); m.vert([(z+.18,r*.55,r*.55,y),(z+h*.35,r*.95,r*.95,y),(z+h*.65,r*.85,r*.85,y),(z+h*.88,r*.40,r*.40,y)],B,mat,x=x,n=8,p=2.,crease=30); m.vert([(z+h*.84,r*.55,r*.55,y),(z+h*.92,r*.70,r*.70,y),(z+h*1.0,r*.30,r*.30,y),(z+h*1.25,.01,.01,y)],B,ORNG,x=x,n=8,p=2.,crease=26,caps=(DARK,None)); [m.arm([A3(x,y,z+.15)+pol(r*1.08,a),A3(x,y,z+h*.5)+pol(r*1.16,a),A3(x,y,z+h*.90)+pol(r*.62,a)],[.05*r**.5+.01]*3,[.05*r**.5+.01]*3,ORNG,4,2.) for a in range(0,360,90)]
def alchemist():
    """crooked tower with green soul vessels and a bubbling cauldron"""
    look('necro'); m=BP(); plinth(m,ng(1,8)*[3.55,3.55]+[-.3,.25],.35); x,y=-.75,.75
    m.shell([np.c_[ng(r,8),np.zeros(8)]+[x+dx,y+dy,z] for z,r,dx,dy in((.3,1.55,0,0),(.8,1.45,0,0),(.95,1.20,0,0),(2.3,1.02,.05,.03),(2.4,1.22,.05,.03),(2.65,1.22,.05,.03),(2.75,.95,.05,.03),(3.6,.88,-.02,.05),(3.75,1.25,-.02,.05),(3.95,1.30,-.02,.05),(4.1,1.05,-.02,.05),(5.0,.42,-.15,.05),(5.9,.02,-.45,-.05))],PV,[CONC,DARK,HULL,ORNG,HULL,DARK,HULL,ORNG,DARK,HULL,HULL,HULL],crease=24,caps=(None,HULL))
    for i in range(8):
        a=45*i; d=pol(1,a); lancet(m,A3(x+.04,y+.03,1.15)+d*1.04,d,.24,.95,lean=.13); lancet(m,A3(x,y+.04,2.90)+d*.84,d,.17,.55,lean=.06) if i%2==0 else None
        if i%2: buttress(m,A3(x,y,.3)+pol(1.95,a),A3(x,y,2.5)+pol(1.15,a),.13)
    gate(m,x,y-1.0,.35,.40,1.2,0,.35,horns=False)
    for px,py,r,h in((1.55,1.95,.52,1.9),(2.35,.55,.42,1.5),(-3.1,-.3,.42,1.5),(-2.6,2.65,.46,1.7),(.55,2.95,.38,1.3)): m.stack(ng(r*1.5,6)+[px,py],[(.3,0),(.55,0),(.62,.08)],CONC,crease=20,caps=(None,DARK)); vessel(m,px,py,.60,r,h)
    for P in(([1.55,1.95,2.6],[.9,1.8,3.1],[.05,1.1,2.5]),([-2.6,2.65,2.4],[-2.2,2.2,2.9],[-1.4,1.5,2.5])): m.path(P,.07,PV,ORNG,6)
    # cauldron
    c=(1.55,-1.35); m.vert([(.55,.35,.35,c[1]),(.75,.72,.72,c[1]),(1.10,.85,.85,c[1]),(1.35,.74,.74,c[1]),(1.42,.86,.86,c[1]),(1.50,.84,.84,c[1])],PV,HULL,x=c[0],n=12,p=2.,crease=34,caps=(DARK,HOT)); m.ring((*c,1.46),UP,.84,.06,.08,ORNG,18); [ball(m,(c[0]+a,c[1]+b,1.50),q,GLOW,6,k=4) for a,b,q in((.2,.1,.16),(-.3,.2,.12),(-.05,-.3,.14))]; [m.arm([A3(*c,.3)+pol(.95,a),A3(*c,.8)+pol(.98,a),A3(*c,1.15)+pol(.80,a)],[.09,.08,.03],[.09,.08,.03],HULL,5,2.6) for a in(30,150,270)]
    for px,py in((-2.55,-2.0),(3.0,-.75)): post(m,px,py,1.05,.3)
    write(m,'alchemist_main',loc={(12,0):(x-.45,y-.05,5.7),(18,0):(c[0],c[1],1.55),(18,1):(-3.1,-.3,2.3),(10,0):(0,0,7.3)})
def alchemist_vials():
    look('necro'); c=(-.75,.8,3.2)
    def make(m):
        on('tip')
        with m.at(*c):
            for i in range(3):
                d=pol(1.95,120*i)
                with m.at(*d,a=0): vessel(m,0,0,-.35,.22,.75); shard(m,(0,0,-.55),-UP,.35,.07,HOT,1.)
            m.ring((0,0,0),UP,1.95,.03,.05,ORNG,30)
    addon('alchemist_addon','alchemist_addon_animation',make,{'tip':c},{'tip':spin(1,(0,0,1),.10)},size=512)
def shellhut(m,r,h,n=5,a=0,mat=HULL,open_=True):
    """beetle shell: overlapping ribbed plates, a row of thorns, glow in the opening (front -y)"""
    B=kit_b.B
    with m.at(a=a):
        for i in range(n):
            t0=i/n; y=lambda t:-r*1.05+2.1*r*t; f=lambda t:np.sqrt(max(1-(2*t-1.0)**2*.80,.05)); T=np.radians(np.linspace(-4,184,9)); L=[]
            for t,k in((t0-.02,1.0),(t0+.5/n,1.06),(t0+1.28/n,.92)): L.append([A3(np.cos(q)*r*f(min(max(t,0),1))*k,y(t),np.sin(q)*h*f(min(max(t,0),1))*k-.05) for q in T])
            m.sheet(L,B,mat,.10,away=(0,0,0),rim=ORNG,back=True,crease=40); q=y(t0+.55/n); z=h*f(t0+.55/n)*1.02; shard(m,(0,q,z+.05),(0,.5,1),.30*h**.5+.2,.075,ORNG,1.); [shard(m,(s*r*f(t0+.5/n)*.80,q,h*f(t0+.5/n)*.68),(s,.35,.6),.34,.06,HULL,1.) for s in(-1,1)]
        if open_: m.vert([(-.1,r*.60,r*.72,0),(h*.45,r*.58,r*.70,0),(h*.72,r*.36,r*.60,0)],B,BLACK,n=8,crease=60,caps=(None,BLACK)); m.plate(ogive(r*.40,h*.62,.4),(0,-r*.74,0),(1,0,0),UP,(0,-1,0),B,GLOW,.04,det=None,s1=1); [horn(m,(s*r*.38,-r*1.0,h*.42),(s*r*.20,-r*1.75,h*.62),.09*r+.03,(s*r*.35,0,.05),ORNG,6,(0,0,1)) for s in(-1,1)]
def egg(m,x,y,z,r,mat=GLOW):
    B=kit_b.B; m.vert([(z+r*(np.sin(q)*1.25+1.1),r*np.cos(q),r*np.cos(q),y) for q in np.radians(np.linspace(-85,85,6))],B,mat,x=x,n=8,p=2.,crease=60,caps=(mat,mat)); [m.arm([A3(x,y,z)+pol(r*1.15,a),A3(x,y,z+r*.9)+pol(r*1.08,a),A3(x,y,z+r*1.8)+pol(r*.78,a)],[r*.24,r*.18,.01],[r*.16,r*.12,.01],HULL,5,2.4,side=tuple(pol(1,a+90))) for a in range(20,380,72)]
def breeder():
    """farm: nest of beetle shells around glowing eggs"""
    look('elf'); m=BP(); plinth(m,ng(1,9,.2)*[2.95,2.95]+[.30,.32],.25,st=1)
    with m.at(-.95,-.95,.25,a=45): shellhut(m,1.25,1.75,5)
    with m.at(1.75,1.55,.25,a=-20): shellhut(m,1.0,1.35,4)
    with m.at(-1.15,1.95,.25,a=100): shellhut(m,.85,1.15,4)
    for x,y,r in((1.15,-.55,.36),(1.75,-1.05,.28),(2.25,-.25,.30),(.45,.75,.40),(.35,2.35,.30),(-.25,1.55,.26),(1.95,-.45,.22)): egg(m,x,y,.22,r)
    # feeding troughs with glowing fungus
    for x,y,a in((.75,-2.05,12),(2.55,.45,80)):
        with m.at(x,y,.22,a=a): m.bx((0,0,.18),(1.25,.45,.36),HULL); m.bx((0,0,.36),(1.08,.30,.03),ACC); [(m.rod((q,0,.34),(q,0,.50+.08*(i%2)),.035,PV,ORNG,5),m.vert([(.48+.08*(i%2),.13,.13,0),(.56+.08*(i%2),.10,.10,0),(.64+.08*(i%2),.02,.02,0)],PV,(GLOW,HOT)[i%2],x=q,n=6,p=2.,caps=(HULL,HULL))) for i,q in enumerate((-.40,-.13,.14,.40))]
    for x,y in((-1.25,1.0),(2.65,2.15)): horn(m,(x,y,.2),(x*.9,y*.9,2.9),.16,(.30*np.sign(x),.2,0),HULL,6)
    for x,y in((.85,-2.55),(-2.3,.9)): post(m,x,y,.95,.2)
    write(m,'beetle_breeder_main',loc={(17,0):(.85,-2.55,1.02),(17,1):(-2.3,.9,1.02)})
def breeder_addon():
    """larva egg that hovers over the nest, with a slow ring of small eggs"""
    look('elf'); c=(.45,.75,1.75)
    def make(m):
        on('joint1')
        with m.at(*c):
            for i in range(6): d=pol(.95,60*i); shard(m,d,UP,.42,.10,(GLOW,HULL)[i%2],1.)
            orbit(m,(0,0,0),UP,.72,.7,ORNG,16,3); m.vert([(-.42,.02,.02,0),(-.22,.24,.24,0),(.05,.31,.31,0),(.30,.20,.20,0),(.48,.02,.02,0)],'joint1',HOT,n=8,p=2.,crease=60)
    addon('beetle_breeder_addon','beetle_breeder_addon_animation',make,{'joint1':c},{'joint1':spin(1,(0,0,1),.12)},size=512)
def breeder_up():
    """brood tower: a great shell on a hive column"""
    look('elf'); m=BP(); x,y=1.75,1.55; 
    m.shell([np.c_[ng(r,8,.5)*(1+.05*(i%2)),np.zeros(8)]+[x+dx,y,z] for i,(z,r,dx) in enumerate(((.1,1.25,0),(.7,1.10,0),(1.3,1.28,0),(1.9,.98,.03),(2.4,1.12,.05),(2.9,.86,.05),(3.3,1.0,.04),(3.6,1.35,0)))],PV,[CONC,HULL,HULL,HULL,HULL,ORNG,HULL],crease=30,caps=(None,DARK))
    for z,r,n,o in((1.02,1.16,6,0),(2.15,1.03,6,30),(3.08,.91,6,0)): [ (lambda d:(m.vert([(z-.20,.03,.03,(A3(x+.03,y,0)+d*r)[1]),(z-.08,.19,.19,(A3(x+.03,y,0)+d*r)[1]),(z+.10,.19,.19,(A3(x+.03,y,0)+d*r)[1]),(z+.24,.03,.03,(A3(x+.03,y,0)+d*r)[1])],PV,(GLOW,HOT)[i%3==0],x=(A3(x+.03,y,0)+d*r)[0],n=7,p=2.,crease=60)))(pol(1,o+360*i/n)) for i in range(n)]
    with m.at(x,y,3.55,a=20): shellhut(m,1.35,1.55,6)
    for a in(20,140,260): d=pol(1,a); m.arm([A3(x,y,-.1)+d*1.75,A3(x,y,1.6)+d*1.85,A3(x,y,3.3)+d*1.30],[.17,.15,.05],[.26,.22,.08],HULL,6,3.,side=tuple(np.cross(UP,d)),crease=28); shard(m,A3(x,y,1.9)+d*1.80,d*.8+UP,.75,.09,ORNG,1.)
    egg(m,-.2,-2.2,.22,.30); egg(m,.25,-1.75,.22,.36); write(m,'beetle_breeder_upgrade',size=SIZE//2)
def guard(m,h=2.6):
    """hooded stone knight with a rune sword"""
    B=kit_b.B; k=h/2.6
    with m.at(k=k):
        m.stack(rc(.50,.45,.12),[(-.3,0),(.25,0),(.32,.07)],CONC,crease=20,caps=(None,DARK)); m.stack(ng(.42,8,sy=.85),[(.3,0),(1.0,.06),(1.6,.10),(1.95,-.03),(2.15,.12),(2.22,.24)],STEEL,crease=30,caps=(None,STEEL)); m.vert([(2.10,.16,.16,-.03),(2.30,.24,.24,-.05),(2.52,.18,.20,0),(2.78,.01,.01,.10)],B,STEEL,n=8,crease=34); ball(m,(0,-.20,2.32),.135,BLACK,8,k=5); [m.rod((q*.055,-.325,2.34),(q*.055,-.35,2.34),.026,B,HOT,5) for q in(-1,1)]
        for q in(-1,1): dome(m,A3(q*.42,-.02,1.92),(q*.5,0,1),(q,0,-.2),(.24,.24,.20),B,HULL,0,94,-150,150,3,8,.04); m.arm([(q*.45,-.05,1.85),(q*.42,-.34,1.45),(q*.10,-.52,1.35)],[.12,.11,.09],[.12,.11,.09],STEEL,6,2.4,crease=30)
        m.arm([(0,-.54,1.55),(0,-.54,1.35),(0,-.54,1.05),(0,-.54,.34)],[.05,.05,.13,.02],[.05,.05,.03,.02],[DARK,ORNG,HULL],6,2.,side=(1,0,0),crease=20); m.bx((0,-.54,1.12),(.62,.09,.09),ORNG); m.arm([(0,-.575,1.02),(0,-.575,.42)],[.04,.01],[.012,.01],GLOW,4,2.)
def hall():
    look('elf'); m=BP(); plinth(m,ng(1,8)*[4.55,4.05]+[.05,.45],.5); steps(m,0,-3.1,2.7,.95,.5,4); n=0
    # nave with ribs and a steep roof
    P=[(-1.55,0),(-1.55,1.9),(-.95,3.0),(0,4.05),(.95,3.0),(1.55,1.9),(1.55,0)]; Y=lambda a,b,s,mat:m.prism([(x*s,z*s**.5+.5) for x,z in P],-b,-a,fy(),PV,mat,0.,det=None)
    Y(-.6,3.75,1.,HULL); [Y(y-.13,y+.13,1.10,CONC if i%2 else ORNG) for i,y in enumerate((-.55,.55,1.6,2.65,3.7))]
    for q in(-1,1): [lancet(m,(q*1.555,y,.95),(q,0,0),.22,1.1) for y in(.0,1.07,2.12,3.17)]; [buttress(m,(q*3.1,y,.3),(q*1.62,y,2.6),.16) for y in(.55,1.6,2.65)]
    [shard(m,(0,y,4.75),UP,.9,.10,HULL,1.) for y in(.0,1.07,2.12,3.17)]; gate(m,0,-.65,.5,.80,2.35,0,.35); 
    for q in(-1,1):
        spire(m,q*1.95,-.75,5.6,.46,z=.45); spire(m,q*3.45,2.95,3.9,.36,z=.45)
        with m.at(q*2.85,-1.75,.5,a=-q*8): guard(m,2.7)
        with m.at(q*3.55,.15,.5,a=-q*35): guard(m,2.3)
        post(m,q*1.45,-2.75,.95,.5)
    # great sword behind the nave
    m.arm([(0,3.95,7.4),(0,3.95,6.5),(0,3.95,3.4),(0,3.95,.6)],[.10,.10,.42,.30],[.10,.10,.14,.12],[DARK,HULL,HULL],6,2.,side=(1,0,0),crease=20) if 0 else spire(m,0,4.0,7.0,.62,z=.45)
    write(m,'hall_of_heroes_main',loc={(14,0):(-1.45,-3.35,0),(14,1):(1.45,-3.35,0),(17,0):(1.45,-2.75,1.42),(17,1):(-1.45,-2.75,1.42),(10,0):(0,0,8.3)})
U=dict(stonemason=stonemason,stonemason_ring=stonemason_ring,smeltery=smeltery,smeltery_ham=smeltery_ham,alchemist=alchemist,alchemist_vials=alchemist_vials,breeder=breeder,breeder_addon=breeder_addon,breeder_up=breeder_up,hall=hall)
if __name__=='__main__':
    for n in sys.argv[1:] or U: on_(); U[n]()
