"""Headquarters and tower of the Void Cult with their three stackable upgrades"""
from pactb_kit import *
HC=A3(.55,1.0,0)
def hq():
    look('elf'); m=BP(); cx,cy=HC[:2]; plinth(m,ng(1,8)*[5.95,4.75]+HC[:2],.55); steps(m,-.38,-3.35,2.6,.95,.55,4)
    # nave behind the rift
    drum(m,cx,3.1,.5,2.05,3.0,8,1,roof=0); drum(m,cx,3.1,3.45,1.42,1.5,8,1,roof=2.9); 
    # the two great spires and two lower ones around the court
    for q in(-1,1):
        spire(m,cx+q*2.55,2.75,8.9,.70,(-q*.35,-.1),z=.5); spire(m,cx+q*3.05,-.55,6.3,.56,(-q*.75,.12),z=.5); buttress(m,(cx+q*4.4,3.9,.4),(cx+q*2.75,2.85,4.3),.20); buttress(m,(cx+q*4.55,1.5,.4),(cx+q*2.9,2.35,3.9),.20); buttress(m,(cx+q*1.1,5.45,.2),(cx+q*.8,4.4,3.9),.18)
        # side chapels
        drum(m,cx+q*4.15,.65,.5,.92,1.35,6,1,roof=1.75); m.arm([(cx+q*3.3,.65,1.45),(cx+q*2.6,1.7,1.6)],[.42,.42],[.55,.55],HULL,6,3.4,crease=24); shard(m,(cx+q*4.15,.65,3.75),UP,.75,.08,GLOW,1.)
        banner(m,cx+q*3.05,-1.20,2.95,.30,1.55)
        horn(m,(cx+q*1.55,-2.55,.45),(cx+q*1.75,-2.1,2.7),.26,(q*.55,-.25,0),HULL,7); post(m,cx+q*2.35,-2.75,1.0,.5)
    # dais, open rift, rings
    m.stack(ng(1.75,12)+[cx,-.15],[(.5,0),(.72,.0),(.74,.15),(.92,.18)],CONC,caps=(None,DARK),crease=20); m.ring((cx,-.15,.93),UP,1.42,.06,.05,GLOW,30); m.ring((cx,-.15,.93),UP,1.05,.03,.05,GLOW,24)
    for i in range(10): rune(m,pol(1.24,36*i,.955)+[cx,-.15,0],.10,(.001,0,1))
    c=A3(cx,-.10,4.1); rift(m,c,5.6,1.15); orbit(m,c-UP*.35,(.28,-.34,1),1.95,1.15,HULL,30); orbit(m,c+UP*.15,(-.36,-.18,1),2.38,1.15,ORNG,30,4); floaters(m,(cx,-.1,0),1.2,2.3,2.0,6.6,13,4,1.3)
    for q in(-1,1): m.arm([(cx+q*1.5,-.15,.8),(cx+q*1.75,-.1,2.0),(cx+q*1.25,-.1,2.9)],[.20,.16,.02],[.26,.18,.02],HULL,6,3.,side=(0,1,0),crease=28)
    write(m,'headquarter_main',loc={(10,0):(0,0,9.9),(17,0):(cx-2.35,-2.75,1.45),(17,1):(cx,3.1,8.0)})
def hq_elf():
    """rune gate in front, two blade spires at the corners (Dark Fortress)"""
    look('elf'); m=BP(); 
    for q in(-1,1):
        x=.55+q*4.35; m.stack(ng(.85,6)+[x,-2.05],[(-.2,0),(.75,.0),(.85,.12),(1.05,.14)],CONC,crease=20,caps=(None,DARK)); m.arm([(x,-2.05,.9),(x,-2.05,2.2),(x-q*.05,-2.05,3.7),(x-q*.35,-2.0,5.3)],[.42,.50,.36,.015],[.16,.18,.13,.015],HULL,6,2.,crease=20); m.arm([(x,-2.16,1.2),(x,-2.20,2.2),(x-q*.05,-2.17,3.6)],[.06,.12,.02],[.10,.10,.06],GLOW,4,2.); horn(m,(x+q*.35,-2.05,1.5),(x+q*1.0,-2.05,3.0),.20,(q*.25,0,0),ORNG,5); horn(m,(x-q*.30,-2.05,1.5),(x-q*.70,-2.05,2.6),.16,(-q*.2,0,0),ORNG,5); orbit(m,(x,-2.05,2.6),(0,.2,1),.72,.8,ORNG,16,3)
    for q in(-1,1): m.arm([(-.38+q*1.62,-3.15,-.2),(-.38+q*1.72,-3.15,1.5),(-.38+q*1.30,-3.15,2.75),(-.38+q*.35,-3.15,3.35)],[.30,.26,.24,.18],[.34,.30,.26,.20],[HULL,HULL,ORNG],6,3.2,side=(0,1,0),crease=26); shard(m,(-.38+q*1.62,-3.15,2.35),(q*.8,0,1),1.2,.13,HULL,1.); post(m,-.38+q*2.25,-3.2,.95)
    m.plate([(-.55,0),(0,-.55),(.55,0),(0,.95)],(-.38,-3.35,3.35),(1,0,0),UP,(0,-1,0),PV,HULL,.35,det=None,s1=.8); ball(m,(-.38,-3.72,3.40),.17,BLACK,10,k=5); m.ring((-.38,-3.73,3.40),(0,1,0),.26,.05,.05,GLOW,16); shard(m,(-.38,-3.2,4.35),UP,1.1,.13,ORNG,1.); write(m,'headquarter_upgrade_darkelves',size=SIZE//2)
def hq_garg():
    """stone buttresses with gargoyles on them around the walls (Onyx Temple)"""
    look('stone'); m=BP()
    for q in(-1,1):
        for x,y,a,h in((5.15,-.95,45,1.55),(5.45,2.45,100,2.1),(2.4,5.35,160,2.3)):
            X=.55+q*x; m.stack(rc(.62,.62,.18)+[X,y],[(-.3,-.12),(h*.30,-.10),(h*.34,.02),(h*.84,.07),(h*.87,-.08),(h,-.08)],[STEEL,DARK,STEEL,ORNG,STEEL],crease=20,caps=(None,DARK)); d=pol(1,-90-q*-a) if 0 else None
            with m.at(X,y,h+.33,a=-q*a): statue(m,1.22)
            with m.at(X,y,0,a=-q*a): rune(m,(0,-.60,h*.58),.20,(0,-1,0)); lancet(m,(0,-.50,h*.0+.0),(0,-1,0),.0001,.0001) if 0 else None
    # stone collar with cracks on the nave
    m.stack(ng(2.42,8)+[.55,3.1],[(3.10,0),(3.18,-.08),(3.42,-.08),(3.55,.12)],STEEL,crease=20,caps=(STEEL,STEEL)); 
    for i in range(8):
        a=45*i+22.5
        if abs(a-270)<50: continue
        with m.at(*(pol(2.45,a)[:2]+[.55,3.1]),3.35,a=-a-90): demon(m,(0,-.05,.10),.85,PV,None,.75,1.,GLOW,STEEL)
    write(m,'headquarter_upgrade_gargoyles',size=SIZE//2)
def crown(m,k=1.):
    """magenta rift with a crown of horns"""
    rift(m,(0,0,1.25*k),2.0*k,1.1); [horn(m,pol(.42*k,a,.05*k),pol(1.05*k,a,2.1*k),.17*k,pol(.55*k,a),HULL,6,tuple(pol(1,a+90))) for a in range(30,390,60)]; [shard(m,pol(.62*k,a,.35*k),pol(.8,a,1),.65*k,.07*k,ORNG,1.) for a in range(0,360,60)]; m.ring((0,0,.10*k),UP,.50*k,.14*k,.26*k,HULL,16); m.ring((0,0,.24*k),UP,.50*k,.05*k,.06*k,GLOW,16)
def hq_shadow():
    """horned magenta rift that turns above the nave, with drifting shards (Shadow Crystal)"""
    look('shadow'); p=(.55,3.1,8.15)
    def make(m):
        on('joint')
        with m.at(*p): crown(m,1.15); orbit(m,(0,0,1.0),(.25,.1,1),1.75,1.1,HULL,24,4); floaters(m,(0,0,0),1.3,2.0,.1,2.4,8,5,1.5,(HULL,GLOW))
    addon('headquarter_upgrade_shadows','headquarter_upgrade_shadows_animation',make,{'joint':p},{'joint':spin(1,(0,0,1),.18)})
def tower():
    look('elf'); m=BP(); plinth(m,ng(2.05,8),.40); m.stack(ng(1.05,8),[(.38,-.15),(.75,-.10),(.85,.05),(1.35,.16),(1.45,.05),(1.62,.05),(1.70,.24)],[CONC,DARK,HULL,ORNG,HULL,DARK],crease=22,caps=(None,DARK))
    m.shell([np.c_[ng(r,8),np.zeros(8)]+[0,y,z] for z,r,y in((1.6,.80,0),(2.5,.66,.03),(3.3,.60,.06),(3.42,.74,.06),(3.62,.74,.06),(3.72,.56,.06),(4.45,.52,.05),(4.70,.74,.02),(4.92,.78,0),(5.02,.55,0))],PV,[HULL,HULL,ORNG,HULL,ORNG,HULL,HULL,ORNG,DARK],crease=26,caps=(None,DARK))
    for i in range(4):
        a=45+90*i; d=pol(1,a); s=tuple(np.cross(UP,d)); m.arm([d*1.72+UP*.3,d*1.45+UP*1.3,d*.80+UP*2.55],[.17,.15,.03],[.32,.25,.04],HULL,6,3.2,side=s,crease=26); shard(m,d*1.60+UP*1.35,(d[0]*.15,d[1]*.15,1),1.25,.12,ORNG,1.); a=90*i; d=pol(1,a); lancet(m,d*.66+UP*1.95,d,.15,.95,lean=.12); lancet(m,d*.51+UP*3.80,d,.10,.50,lean=.05)
    # claws that hold the eye
    for i in range(4): a=45+90*i; d=pol(1,a); m.arm([d*.55+UP*4.75,d*1.12+UP*5.35,d*1.10+UP*6.15,d*.52+UP*6.95],[.17,.19,.14,.01],[.22,.22,.16,.01],HULL,6,3.,side=tuple(np.cross(UP,d)),crease=28); shard(m,d*1.05+UP*5.15,d+UP*.35,.55,.08,ORNG,1.)
    ball(m,(0,0,5.80),.50,HOT,14,k=7)
    for i in range(4): d=pol(1,90*i-90); m.arm([d*.475+UP*5.42,d*.55+UP*5.80,d*.475+UP*6.18],[.01,.12,.01],[.03,.05,.03],BLACK,6,2.,side=tuple(np.cross(UP,d)))
    m.ring((0,0,5.80),(.12,-.12,1),.74,.055,.07,GLOW,22); m.ring((0,0,5.80),(-.2,-.2,1),.87,.04,.10,ORNG,22); [banner(m,q*.0,-.74,4.55,.22,1.05,a) for q,a in((0,0),)] if 0 else None
    write(m,'tower_main',loc={(17,0):(0,0,5.80),(17,1):(0,-.72,2.45),(13,0):(-.60,0,4.45),(13,1):(.60,0,4.45),(10,0):(0,0,8.6)})
def tower_elf():
    look('elf'); m=BP(); c=(0,.04,2.95); orbit(m,c,UP,1.35,1.1,ORNG,24); 
    for i in range(6): a=60*i+30; d=pol(1,a); X=np.cross(UP,d); m.plate([(-.30,-.55),(.30,-.55),(.36,.20),(0,.85),(-.36,.20)],A3(*c)+d*1.42,X,UP,d,PV,HULL,.12,det=None,s1=.86); m.plate([(-.24,-.48),(.24,-.48),(.29,.17),(0,.70),(-.29,.17)],A3(*c)+d*1.53,X,UP,d,PV,ORNG,.04,det=None,s1=.95); m.plate([(-.19,-.42),(.19,-.42),(.235,.14),(0,.58),(-.235,.14)],A3(*c)+d*1.56,X,UP,d,PV,HULL,.03,det=None,s1=.96); rune(m,A3(*c)+d*1.62+UP*.02,.20,d); shard(m,A3(*c)+d*1.45-UP*.62,-UP+d*.15,.55,.09,GLOW,.6,tuple(d))
    write(m,'tower_upgrade_darkelves',size=1024)
def tower_garg():
    look('stone'); m=BP(); m.stack(ng(1.42,8),[(.30,-.25),(.55,-.22),(.62,-.05),(1.12,.02),(1.20,-.10),(1.38,-.06),(1.42,.10)],[STEEL,DARK,STEEL,ORNG,STEEL,STEEL],crease=20,caps=(None,STEEL))
    for i in range(4):
        with m.at(a=90*i): demon(m,(0,-1.52,.98),1.45,PV,None,.8,1.05,GLOW,STEEL); m.stack(rc(.42,.34,.12)+[0,-1.62],[(-.2,-.05),(.48,-.03),(.55,.08)],STEEL,crease=20,caps=(None,DARK)); [m.arm([(q*.34,-1.52,.50),(q*.38,-1.98,.44),(q*.36,-2.10,.02)],[.14,.12,.10],[.15,.13,.11],STEEL,6,2.6,crease=26) for q in(-1,1)]; [shard(m,(q*.36+x,-2.18,.05),(0,-1,-.15),.30,.045,HULL,1.) for q in(-1,1) for x in(-.09,0,.09)]
    write(m,'tower_upgrade_gargoyles',size=1024)
def tower_shadow():
    look('shadow')
    def make(m):
        on('joint1')
        with m.at(0,0,7.05): crown(m,.66); orbit(m,(0,0,.55),(.2,.1,1),1.12,.75,HULL,18,3)
    addon('tower_upgrade_shadows','tower_upgrade_shadows_animation',make,{'joint1':(0,0,7.05)},{'joint1':spin(1,(0,0,1),.12)},size=1024)
U=dict(hq=hq,hq_elf=hq_elf,hq_garg=hq_garg,hq_shadow=hq_shadow,tower=tower,tower_elf=tower_elf,tower_garg=tower_garg,tower_shadow=tower_shadow)
if __name__=='__main__':
    for n in sys.argv[1:] or U: on_(); U[n]()
