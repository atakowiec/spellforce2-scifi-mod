"""Craftsman (unit 69) = hover drone. Meshes: figure, 4 tools (workertools.xml), 3 cargo models (paths fixed in the exe, shared by all races), textures."""
from worker_concepts import *; from magma import fig_drrs,stat,lowseg,dds_tools; import magma
UD=OUT+'/drone'; UT='texture_realm_builderdrone'; os.makedirs(UD,exist_ok=True); SILV,LEAF,ROCK=CRACK,8,9; BX=['spine_5','pelvis','neck_1','ball_l','ball_r','eyelid_l_END','eyelid_r_END']; BONES=[BX,[b+s for _,s in SD for b in('upper_arm','lower_arm','wrist')]]
FAN={'ball_l':(.43,-.24,1.00,.17),'ball_r':(-.43,-.24,1.00,.17),'eyelid_l_END':(.52,.40,1.24,.21),'eyelid_r_END':(-.52,.40,1.24,.21)}; SHO=A3(.40,-.12,1.48); FLAME=A3(0,.03,1.00)
class D(K):
    """bone_at: where a bone's origin sits in the model (the clips put it there too)"""
    def f(s,P,m,c,uv=None):
        if m==LEAF: s.face([np.asarray(p,float) for p in P],[(.64+.34*a,.02+.96*b) for a,b in ((0,0),(1,0),(1,1),(0,1))[:len(P)]],CRACK,c,s.b); return
        if m==CRACK and uv is None:
            n=len(s.F); super().f(P,m,c); return
        super().f(P,m,c,uv)
def atlas_():
    c,e=[x.copy() for x in DK._A['W']]; T=T2; y,x=np.mgrid[0:T,0:T]/T; r=np.random.default_rng(5); oy,ox=(CRACK//4)*T,(CRACK%4)*T
    s=138+88*np.clip(1-np.abs(y-.42)*3.2,0,1)+22*np.sin(y*2*np.pi*1.5)+noise(r,T,60)*34+noise(r,T,8)*30; S=np.dstack([s*.93,s*.98,s*1.08]); v=np.abs(y-.5)*2; g=np.clip(1-v,0,1); L=np.dstack([40+50*g,120+90*g,36+40*g]); L*=(1-.35*(np.abs(((x-.64)/.34*6+v*1.5)%1-.5)>.42))[...,None]; L[np.abs(y-.5)<.03]=(170,226,130)
    Rk=np.array([112,104,96.])+(noise(r,T,50)*70+noise(r,T,140)*40)[...,None]; t=np.where((x>.61)[...,None],L,np.where((y>.77)[...,None],Rk,S)); c[oy:oy+T,ox:ox+T,:3]=np.clip(t,0,255); c[oy:oy+T,ox:ox+T,3]=0; e[oy:oy+T,ox:ox+T]=0; return np.ascontiguousarray(c),np.ascontiguousarray(e)
_f=K.f
def _face(s,P,m,c,uv=None):
    """silver uses only the left 58 % of its tile"""
    if m==ROCK: return _f(s,P,BODY+DARK,c,uv) if False else s.face([np.asarray(p,float) for p in P],[(.02+.55*a,.80+.17*b) for a,b in((0,0),(1,0),(.5,1),(0,1))[:len(P)]],CRACK,c,s.b)
    if m!=CRACK or uv is not None: return _f(s,P,m,c,uv)
    n=len(s.UV) if hasattr(s,'UV') else None; P=[np.asarray(p,float) for p in P]; k=np.cross(P[1]-P[0],P[2]-P[0]); L=np.linalg.norm(k)
    if L<1e-10: return
    k/=L; a=np.cross(UP,k); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-3 else A3(1,0,0); b=np.cross(k,a); q=np.array([[p@a,p@b] for p in P]); q=(q-q.min(0))/(q.max(0)-q.min(0)+1e-9); s.face(P,[(.02+.55*u,.02+.70*w) for u,w in q],CRACK,c,s.b)
K.f=_face
def textures():
    col,em=DK._A['W']; T=T2; c=col[...,:3].astype(float); sp=np.zeros((2*T,4*T,4)); sp[...,3]=255
    for k,v in {BODY:38,DARK:20,TEAM:34,TRIM:60,GLOW:10,CRACK:70,RUNE:28,ALT:10}.items(): sp[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]=v
    y,x=(TEAM//4)*T,(TEAM%4)*T; t=c[y:y+T,x:x+T].mean(2); u=c.copy(); u[y:y+T,x:x+T]=np.clip(t/np.percentile(t,60)*214,0,255)[...,None]; sp[y:y+T,x:x+T,3]=0; f=lambda a,s:Image.fromarray(np.clip(a,0,255).astype('u1')).resize(s,Image.BOX)
    dds_tools.write_dds(f(u,(1024,512)),f'{UD}/{UT}_col.dds','DXT1'); dds_tools.write_dds(f(sp,(1024,512)),f'{UD}/{UT}_spec.dds','DXT3')
def drone_():
    J=dict(SKW[1]); m=D(J,.8); m.b='spine_5'; Y=.03
    m.loft((0,Y,1.12),(0,Y,1.84),[(0,.17),(.20,.34),(.46,.42),(.74,.37),(1,.24)],BODY,8,.95); m.loft((0,Y,1.42),(0,Y,1.505),[(0,.435),(1,.43)],HAZ,8,.95); m.loft((0,Y,1.70),(0,Y,1.90),[(0,.37),(.55,.31),(1,.27)],TEAM,8,.95); [m.box((q*.15,Y,1.92),(.045,.50,.045),TRIM) for q in(-1,1)]
    d=A3(0,-1,0); c=A3(0,-.33,1.55); m.loft(c,c+d*.12,[(0,.19),(1,.185)],TRIM,8,hint=(0,0,1),caps=(None,DARK)); m.loft(c+d*.11,c+d*.15,[(0,.135),(1,.10)],GLOW,8,hint=(0,0,1)); m.prism([(-.20,.09),(.20,.09),(.15,.20),(-.15,.20)],.0,.19,(c,A3(1,0,0),UP,d),BODY,.96); m.prism([(-.13,-.32),(.13,-.32),(.10,-.21),(-.10,-.21)],.02,.10,(c,A3(1,0,0),UP,d),DARK)
    m.box((0,.46,1.50),(.40,.20,.36),DARK); m.box((0,.57,1.50),(.30,.05,.26),TEAM); [m.loft((q*.15,.48,1.60),(q*.17,.54,1.84),[(0,.05),(1,.055)],TRIM,5,caps=(None,HOT)) for q in(-1,1)]; m.cyl((0,.50,1.66),(0,.52,2.04),.014,DARK,None,3); m.loft((0,.52,2.02),(0,.52,2.12),[(0,.05),(1,.03)],HOT,5)
    for b,(x,y,z,r) in FAN.items(): m.cyl((x*.45,y*.6+.02,z+.12),(x*.75,y*.85,z+.01),.032,DARK,None,4); m.loft((x,y,z-.055),(x,y,z+.055),[(0,r*1.02),(.5,r*1.16),(1,r*1.04)],TRIM if y<0 else HAZ,8,caps=(DARK,DARK))
    m.b='pelvis'; m.loft((0,Y,1.02),(0,Y,1.15),[(0,.22),(1,.19)],TRIM,8,caps=(GLOW,None)); m.b='neck_1'; m.loft(FLAME-UP*.30,FLAME+UP*.02,[(0,.015),(1,.14)],GLOW,6)
    for b,(x,y,z,r) in FAN.items(): m.b=b; [m.prism([(-r*.93,-.022),(r*.93,-.032),(r*.93,.032),(-r*.93,.022)],.060,.072,(A3(x,y,z),A3(np.cos(t),np.sin(t),0),A3(-np.sin(t),np.cos(t),0),UP),BODY) for t in(0,np.pi/2)]; m.loft((x,y,z+.05),(x,y,z+.095),[(0,.05),(1,.03)],DARK,5)
    for q,s in SD:
        u,e,w=[m.P(n+s) for n in('upper_arm','lower_arm','wrist')]; m.b='upper_arm'+s; m.rock(u,(.135,.135,.135),TEAM,2,0); m.cyl(u,e,.05,DARK,.045,6); m.b='lower_arm'+s; m.loft(e-(w-e)*.12,w+(w-e)*.08,[(0,.065),(.3,.10),(1,.105)],BODY,6); m.loft(e+(w-e)*.72,w,[(0,.112),(1,.112)],HAZ,6); hand(m,s,q); lowseg(m,u,e,.1,'upper_arm'+s); lowseg(m,e,w,.11,'lower_arm'+s)
    lowseg(m,(0,Y,1.0),(0,Y,1.95),.48,'spine_5'); return m
def tl(): return D(None,.6)
def Lf(m,a,b,R,mt,n=6,**k): m.loft(a,b,R,mt,n,hint=(0,0,1),**k)
def weldgun():
    m=tl(); m.box((0,0,0),(.05,.10,.12),DARK); Lf(m,(0,.12,.05),(0,-.34,.05),[(0,.055),(.12,.085),(.85,.085),(1,.06)],BODY,7); Lf(m,(0,-.20,.05),(0,-.27,.05),[(0,.095),(1,.095)],HAZ,7); Lf(m,(0,-.33,.05),(0,-.52,.05),[(0,.042),(1,.03)],TRIM,6); Lf(m,(0,-.51,.05),(0,-.58,.05),[(0,.034),(1,.008)],HOT,5); Lf(m,(0,.03,.14),(0,-.22,.14),[(0,.045),(1,.045)],TRIM,6); return m
def rockdrill2():
    m=tl(); m.cyl((-.13,.04,0),(.13,.04,0),.028,DARK,None,5); Lf(m,(0,.05,0),(0,-.12,0),[(0,.05),(1,.10)],DARK,7); Lf(m,(0,-.11,0),(0,-.46,0),[(0,.115),(1,.105)],BODY,7); Lf(m,(0,-.40,0),(0,-.48,0),[(0,.125),(1,.12)],HAZ,7); m.cyl((0,-.22,.0),(.0,-.22,.19),.026,DARK,None,5,hint=(0,1,0)); Lf(m,(0,-.46,0),(0,-.56,0),[(0,.075),(1,.10)],TRIM,7); Lf(m,(0,-.56,0),(0,-1.02,0),[(0,.095),(.5,.065),(1,.004)],TRIM,6); [m.bip((np.cos(i*2.1)*(.07-.012*i),-.61-.075*i,np.sin(i*2.1)*(.07-.012*i)),(np.cos(i*2.1)*(.13-.017*i),-.65-.075*i,np.sin(i*2.1)*(.13-.017*i)),.032,HOT,'b',3,.3) for i in range(5)]; return m
def lasercut():
    m=tl(); Lf(m,(0,.12,0),(0,-.20,0),[(0,.035),(.5,.05),(1,.05)],BODY,6); m.box((0,-.23,0),(.20,.08,.07),TRIM); [m.box((q*.085,-.33,0),(.028,.16,.05),TRIM) for q in(-1,1)]; Lf(m,(0,-.26,0),(0,-.74,0),[(0,.026),(.8,.02),(1,.003)],GLOW,5); return m
def chainsaw(): return saw()
cz=.13
def skid(m): [m.box((-.04,-.07+q*.33,.11),(.46,.055,.25),HAZ) for q in(-1,1)]; [m.box((-.04+q*.205,-.07,.11),(.035,.62,.05),DARK) for q in(-1,1)]     # open frame: the drone shows one side, the other races the other side
def g_stone(): m=tl(); skid(m); [m.rock((x,y,z),(.155,.155,.14),TRIM if i in(0,3) else ROCK,i+3,.2) for i,(x,y,z) in enumerate(((-.14,-.22,.12),(.07,-.02,.12),(-.12,.08,.09),(.05,-.22,.08),(-.03,-.09,.16)))]; return m
def g_iron():
    m=tl(); skid(m)
    for x,z in((-.15,.055),(.07,.055),(-.15,.175),(.07,.175)): u=1 if z>.1 else -1; m.prism([(-.10,-.055*u),(.10,-.055*u),(.075,.055*u),(-.075,.055*u)],-.27,.27,(A3(x,-.07,z),A3(1,0,0),UP,A3(0,-1,0)),SILV)
    return m
def g_lenya():
    m=tl(); skid(m); Lf(m,(-.04,-.36,.11),(-.04,.22,.11),[(0,.10),(1,.10)],GLOW,6)
    for i in range(12):
        a=2*np.pi*(i*5%12+.5)/12; y=-.31+.043*i; d=A3(np.cos(a),0,np.sin(a)); o=A3(-.04,y,.11)+d*.085; e=d*.17+A3(0,.08*(-1)**i,0); w=A3(0,.075,0); [m.f([o,o+e*.5-w,o+e,o+e*.5+w],LEAF,o+np.cross(d,A3(0,1,0))*q) for q in(-1,1)]
    return m
TOOLS={'weldgun':weldgun,'rockdrill':rockdrill2,'lasercutter':lasercut,'chainsaw':chainsaw}; GOODS={'iron':g_iron,'lenya':g_lenya,'stone':g_stone}
DK._A['W']=atlas_()
def skel_():
    """fan bones get their pivot in the middle of the fan, all other bind poses stay"""
    raw=bytearray(fig_chunks(WD+'figure_human_worker.drs')['skel']); k=Skel(bytes(raw))
    for b,(x,y,z,r) in FAN.items():
        for j,v in enumerate(((1,0,0),(0,1,0),(0,0,1),(-x,-z,-y))): struct.pack_into('<3f',raw,12+64*k.idx[b]+16*j,*v)
    return bytes(raw)
if __name__=='__main__':
    raw=skel_(); textures(); fig_drrs(drone_(),Skel(raw),UD+'/figure_realm_builderdrone.drs',BONES,raw,UT)
    for n,f in TOOLS.items(): stat(f(),f'{UD}/weapon_realm_{n}.drs',UT+'_col',UT+'_spec')
    for n,f in GOODS.items(): stat(f(),f'{UD}/good_human_worker_{n}.drs',UT+'_col',UT+'_spec')
