"""Dwarf style concepts: M magma, D drill+steam, R rune stone, X magma+drill. Posed on the original dwarf skeletons."""
import sys; from prev2 import *; from crystal import Cr,A3,n_; import cairocffi as cairo; from PIL import ImageFilter,ImageDraw,ImageFont; from scipy.spatial import Voronoi
E0=os.path.join(HERE,'..','..','extracted')+'/dwarf_'; UP=A3(0,0,1); T=512
BODY,DARK,TEAM,TRIM,GLOW,CRACK,RUNE,ALT=range(8)
PAL={'M':dict(body=(58,56,62),dark=(28,26,30),trim=(150,92,44),glow=[(0,(206,30,2)),(.5,(255,88,6)),(1,(255,184,56))],crack=(46,40,42),cg=(255,62,4),rune=(50,48,54),alt=(84,40,28)),
     'D':dict(body=(186,132,62),dark=(48,50,54),trim=(216,176,96),glow=[(0,(255,214,110)),(1,(255,248,214))],crack=(110,64,40),cg=(255,214,110),rune=(92,100,96),alt=(108,54,34)),
     'R':dict(body=(156,152,142),dark=(84,84,88),trim=(206,162,74),glow=[(0,(40,230,120)),(1,(206,255,214))],crack=(128,124,116),cg=(60,240,130),rune=(136,132,124),alt=(110,100,88))}
PAL['X']=dict(PAL['M'],body=(52,49,54),trim=(188,128,54),alt=(0,0,0)); LAVA=ALT
def noise(r,n,k): a=np.asarray(Image.fromarray((r.random((k,k))*255).astype('u1')).resize((n,n),Image.BICUBIC)).astype(float)/255-.5; return a
def atlas(st):
    P=PAL[st]; C=np.zeros((2*T,4*T,3)); E=np.zeros((2*T,4*T)); r=np.random.default_rng(7)
    def base(c,a=26,scr=30):
        x=np.ones((T,T,3))*np.array(c,float); n=noise(r,T,6)*a+noise(r,T,24)*a*.7+noise(r,T,110)*a*.5; x+=n[...,None]; im=Image.fromarray(np.clip(x,0,255).astype('u1')); d=ImageDraw.Draw(im)
        for _ in range(scr): p=r.uniform(0,T,2); q=p+r.normal(0,26,2); k=r.uniform(.75,1.35); d.line([*p,*q],fill=tuple(int(min(255,v*k)) for v in c),width=1)
        return np.asarray(im).astype(float)
    def panel(x,k=2):
        im=Image.fromarray(x.astype('u1')); d=ImageDraw.Draw(im); s=T//k
        for i in range(k):
            for j in range(k):
                a,b=i*s,j*s; c0=tuple(int(v*.45) for v in x.mean((0,1))); c1=tuple(int(min(255,v*1.35)) for v in x.mean((0,1))); d.rectangle([a+4,b+4,a+s-5,b+s-5],outline=c0,width=5); d.line([a+10,b+10,a+s-12,b+10],fill=c1,width=2)
                for u in(22,s-26):
                    for v in(22,s-26): d.ellipse([a+u-7,b+v-7,a+u+7,b+v+7],fill=c1,outline=c0,width=2)
        return np.asarray(im).astype(float)
    def cracks(x,n,w,seed,ex=None):
        s=cairo.ImageSurface(cairo.FORMAT_A8,T,T); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); c.set_line_cap(cairo.LINE_CAP_ROUND); q=np.random.default_rng(seed); vo=Voronoi(q.uniform(-.2,1.2,(n,2))*T)
        for a,b in vo.ridge_vertices:
            if a<0 or b<0: continue
            A,Bq=vo.vertices[a],vo.vertices[b]; m=(A+Bq)/2+q.normal(0,8,2); c.set_line_width(w*q.uniform(.35,1.3)); c.move_to(*A); c.line_to(*m); c.line_to(*Bq); c.stroke()
        m=Image.fromarray(np.ndarray((T,s.get_stride()),'u1',s.get_data())[:,:T].copy()); g=np.asarray(m).astype(float)/255; h=np.asarray(m.filter(ImageFilter.GaussianBlur(9))).astype(float)/255; cg=np.array(P['cg'],float); x=x*(1-.5*np.clip(h*2,0,1)[...,None])+cg*np.clip(h*1.3,0,.8)[...,None]; core=np.array([255,142,34.]) if st in'MX' else cg*.4+153
        return x*(1-g[...,None])+core*g[...,None],np.clip(g+h*.8,0,1)
    def runes(x):
        s=cairo.ImageSurface(cairo.FORMAT_A8,T,T); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); c.set_line_width(13); q=np.random.default_rng(5); N=3
        G=[[(0,0,0,1),(0,.1,.6,.4),(0,.5,.6,.8)],[(0,0,0,1),(.7,0,.7,1),(0,.3,.7,.7)],[(.35,0,.35,1),(.35,.3,0,0),(.35,.3,.7,0)],[(0,0,.6,.5),(.6,.5,0,1),(0,0,0,1)],[(0,.0,.7,1),(.7,0,0,1)],[(0,0,0,1),(0,0,.6,.3),(.6,.3,0,.6)],[(.35,0,.35,1),(0,.35,.35,.65),(.35,.65,.7,.35)],[(0,1,.35,0),(.35,0,.7,1),(.15,.6,.55,.6)],[(0,0,0,1),(0,1,.6,1),(0,.4,.5,.4)]]
        for i in range(N):
            for j in range(N):
                ox,oy=(i+.24)*T/N,(j+.18)*T/N; k=T/N*.64
                for a,b,e,f in G[(i*N+j)%len(G)]: c.move_to(ox+a*k,oy+b*k); c.line_to(ox+e*k,oy+f*k); c.stroke()
        m=Image.fromarray(np.ndarray((T,s.get_stride()),'u1',s.get_data())[:,:T].copy()); g=np.asarray(m).astype(float)/255; h=np.asarray(m.filter(ImageFilter.GaussianBlur(10))).astype(float)/255; cg=np.array(P['cg'],float); x=x+cg*(h*.7)[...,None]; return x*(1-g[...,None])+(np.array([255,150,44.]) if st in'MX' else cg*.5+127)*g[...,None],np.clip(g+h*.6,0,1)
    def molten():
        """liquid lava: dark crust islands floating on bright rock"""
        s=cairo.ImageSurface(cairo.FORMAT_A8,T,T); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); q=np.random.default_rng(21); vo=Voronoi(q.uniform(-.2,1.2,(60,2))*T); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for g in vo.regions:
            if not g or -1 in g or q.random()<.22: continue
            v=vo.vertices[g]; m=v.mean(0); v=m+(v-m)*q.uniform(.45,.80); c.move_to(*v[0]); [c.line_to(*w) for w in v[1:]]; c.close_path(); c.fill()
        m=Image.fromarray(np.ndarray((T,s.get_stride()),'u1',s.get_data())[:,:T].copy()); g=np.asarray(m.filter(ImageFilter.GaussianBlur(3))).astype(float)/255; h=np.asarray(m.filter(ImageFilter.GaussianBlur(16))).astype(float)/255; n=noise(q,T,18)+noise(q,T,60)*.6; hot=np.clip(1-h*1.15+n*.5,0,1)
        x=np.dstack([np.interp(hot,[0,.45,.8,1],a) for a in((128,226,255,255),(12,52,104,182),(2,4,10,56))]); cr=base((46,34,34),24); return x*(1-g[...,None]*.92)+cr*g[...,None]*.92,1-g*.9
    def put(k,x,e=None): C[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T]=np.clip(x,0,255); E[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T]=0 if e is None else e
    b=base(P['body']); put(BODY,b if st=='R' else panel(b,2)); put(DARK,base(P['dark'],14)); put(TEAM,panel(base((34,84,206),24),1)); put(TRIM,base(P['trim'],34,60)); V=np.mgrid[0:T,0:T][0]/(T-1.); g=np.dstack([np.interp(V,[s[0] for s in P['glow']],[s[1][i] for s in P['glow']]) for i in range(3)]); put(GLOW,g,1)
    x,e=cracks(base(P['crack'],30),dict(R=12,X=30).get(st,26),dict(R=4,X=12).get(st,9),3); put(CRACK,x,e); x,e=runes(base(P['rune'],20)); put(RUNE,x,e)
    if st=='X': put(ALT,*molten())
    else: put(ALT,base(P['alt'],30,60))
    col=np.dstack([C,(E>.55)*255]).astype('u1'); em=np.dstack([C*E[...,None],np.where(E>.04,255,0)]).astype('u1'); return np.ascontiguousarray(col),np.ascontiguousarray(em)
FX=lambda x=0:(A3(x,0,0),A3(0,1,0),A3(0,0,1),A3(1,0,0)); FY=lambda y=0:(A3(0,y,0),A3(1,0,0),A3(0,0,1),A3(0,-1,0)); FZ=lambda x=0,y=0,z=0:(A3(x,y,z),A3(1,0,0),A3(0,1,0),A3(0,0,1))
def ng(r,n,o=.5,sx=1,sy=1): t=(np.arange(n)+o)*2*np.pi/n; return [(np.cos(a)*r*sx,np.sin(a)*r*sy) for a in t]
class K(Cr):
    """materials keep their scale: 1 tile = .9 m; GLOW is mapped root -> tip"""
    def __init__(s,J=None,scale=.9): super().__init__(J); s.r=np.random.default_rng(1); s.b='b'; s.sc=scale; s.X=None
    def f(s,P,m,c,uv=None):
        P=[np.asarray(p,float) for p in P]
        if uv is None:
            n=np.cross(P[1]-P[0],P[2]-P[0]); L=np.linalg.norm(n)
            if L<1e-10: return
            n/=L; a=np.cross(UP,n); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-3 else A3(1,0,0); b=np.cross(n,a); q=np.array([[p@a,p@b] for p in P]); q=q-q.min(0); w=max(q.max()/s.sc,1e-6); k=min(1,.98/w); q=q/s.sc*k; o=s.r.uniform(0,1,2)*(1-q.max(0)); uv=[tuple(o+x) for x in q]
            if m==TEAM: q=np.array([[p@a,p@b] for p in P]); q=(q-q.min(0))/(q.max(0)-q.min(0)+1e-9); uv=[tuple(x) for x in q]
        s.face(P,uv,m,c,s.b)
    def loft(s,a,b,R,m,n=8,fl=1.,hint=(0,-1,0),ph=.5,caps=(None,None)):
        a,b=s.P(a),s.P(b); Z,L,X,Y=s._fr(a,b,hint); t=(np.arange(n)+ph)*2*np.pi/n; G=[[a+Z*L*z+X*np.cos(x)*r+Y*np.sin(x)*r*fl for x in t] for z,r in R]; g=m==GLOW
        for k in range(len(R)-1):
            cc=a+Z*L*(R[k][0]+R[k+1][0])/2
            for i in range(n): j=(i+1)%n; s.f([G[k][i],G[k][j],G[k+1][j],G[k+1][i]],m,cc,[(0,R[k][0]),(1,R[k][0]),(1,R[k+1][0]),(0,R[k+1][0])] if g else None)
        for e,(ring,(z,r),mm) in enumerate(((G[0],R[0],caps[0]),(G[-1],R[-1],caps[1]))):
            if r>1e-4: o=a+Z*L*z; s.f(ring,m if mm is None else mm,o+(Z if e==0 else -Z),[(.5+.5*np.cos(x),.5+.5*np.sin(x)) for x in t] if (mm or m)==GLOW else None)
    def cyl(s,a,b,r,m,r1=None,n=8,**k): s.loft(a,b,[(0,r),(1,r if r1 is None else r1)],m,n,**k)
    def prism(s,poly,z0,z1,fr,m,s1=1.,face=None,sh=(0,0)):
        O,X,Y,Z=fr; P=np.asarray(poly,float); c=P.mean(0); g=lambda p,z:O+X*p[0]+Y*p[1]+Z*z; A=[g(p,z0) for p in P]; B=[g((p-c)*s1+c+sh,z1) for p in P]; cc=(sum(A)+sum(B))/(2*len(P)); n=len(P)
        for i in range(n): j=(i+1)%n; s.f([A[i],A[j],B[j],B[i]],m,cc)
        q=(P-P.min(0))/(P.max(0)-P.min(0)); uv=[tuple(x) for x in q]; uv=[(a,1-b) for a,b in uv] if (m if face is None else face) in(RUNE,TEAM) else uv; s.f(A,m,cc); s.f(B,m if face is None else face,cc,uv if (m if face is None else face)in(GLOW,RUNE,TEAM) else None)
    def box(s,c,sz,m,fr=None,s1=1.): O,X,Y,Z=fr or FZ(); O=O+X*c[0]+Y*c[1]+Z*c[2]; a,b=sz[0]/2,sz[1]/2; s.prism([(-a,-b),(a,-b),(a,b),(-a,b)],-sz[2]/2,sz[2]/2,(O,X,Y,Z),m,s1)
    def rock(s,c,R,m,seed=0,j=.16):
        t=(1+5**.5)/2; V=np.array([(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)],float); V/=np.linalg.norm(V[0]); F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]; r=np.random.default_rng(seed); V=V*(1+r.uniform(-j,j,(12,1))); c=s.P(c); W=c+V*np.array(R)
        for f in F: s.f([W[i] for i in f],m,c)
    def flame(s,a,b,r,n=4,m=GLOW): s.bip(a,b,r,m,s.b,n,.35)
    def teeth(s,c,R,k,ax,r,l,m,out=True,a0=0,arc=2*np.pi):
        c=A3(*c); Z=n_(ax); X=n_(np.cross(Z,[.1,.2,1.])); Y=np.cross(Z,X)
        for i in range(k): a=a0+arc*i/k; d=X*np.cos(a)+Y*np.sin(a); s.bip(c+d*(R-l*.4),c+d*(R+l),r,m,s.b,4,.3)
SD=((1,'_l'),(-1,'_r'))
# ------------------------------------------------------------ bodies
def limbs(m,st,big=1.,elite=False):
    rk=st in'MXR'; mg=st in'MX'
    for q,s in SD:
        u,e,w,p=[m.P(n+s) for n in('upper_arm','lower_arm','wrist','palm')]; h,k,a,bl=[m.P(n+s) for n in('hip','knee','ankle','ball')]
        m.b='upper_arm'+s
        if rk: m.rock((u+e)/2,(.125*big,.125*big,.155*big),CRACK if mg else BODY,11+q)
        else: m.cyl(u,e,.085,DARK,.075,7); m.cyl(u+(e-u)*.35,u+(e-u)*.75,.11,TRIM,.11,8)
        m.b='lower_arm'+s
        if st=='M' and elite or st=='R': m.rock((e+w)/2+[q*.01,0,0],(.13*big,.13*big,.17*big),CRACK if mg else BODY,21+q)
        else: m.loft(e+(e-w)*.25,w+(w-e)*.2,[(0,.085*big),(.35,.135*big),(.9,.115*big)],BODY,8); m.loft(e+(w-e)*.55,w+(w-e)*.05,[(0,.142*big),(1,.13*big)],TEAM if st!='D' else TRIM,8)
        if st=='D' or st=='X': m.cyl(e+[0,.13,.02],w+[0,.11,.02],.025,TRIM,.025,5)
        m.b='wrist'+s; m.box((0,0,0),(.17*big,.16*big,.17*big),DARK if st!='R' else BODY,(p+(p-w)*.15,A3(1,0,0),A3(0,1,0),UP))
        m.b='hip'+s
        if rk: m.rock((h+k)/2+[q*.02,0,0],(.14,.14,.18),CRACK if mg else BODY,31+q)
        else: m.cyl(h,k,.105,DARK,.09,8)
        m.b='knee'+s; m.loft(k+[0,0,.05],a-[0,0,.02],[(0,.10),(.4,.145),(1,.16)],BODY,8); m.prism([(-.09,-.10),(.09,-.10),(.07,.09),(0,.13),(-.07,.09)],.10,.18,(k+[0,0,-.02],A3(1,0,0),UP,A3(0,-1,0)),TRIM if st!='M' else TEAM,.7)
        m.b='ankle'+s; m.prism([(.16,0),(.16,.13),(.02,.19),(-.16,.13),(-.27,.07),(-.27,0)],-.125,.125,(A3(a[0]+q*.01,a[1]-.05,0),A3(0,1,0),UP,A3(1,0,0)),DARK if st!='R' else BODY); m.prism([(-.20,0),(-.20,.10),(-.30,.06),(-.30,0)],-.13,.13,(A3(a[0]+q*.01,a[1]-.05,0),A3(0,1,0),UP,A3(1,0,0)),TRIM)
def beard(m,st,elite=False):
    for i,(z,r,l) in enumerate(((1.27,.13,.20),(1.15,.105,.20),(1.03,.075,.22))):
        m.b=f'beard_{i+1}'; y=m.P(m.b)[1]-.03
        if st in'MX':
            for q in(-1,0,1): m.flame((q*r*.8,y,z+.07),(q*r*(1.0 if elite else .7),y-.05,z-l),.055 if elite else .05,4,GLOW if (elite or (i+q)%2==0) else CRACK)
        elif st=='D':
            for q in(-1,1): m.loft((q*r*.45,y,z+.05),(q*r*.35,y-.02,z-l*.8),[(0,.03),(.4,.062),(1,.035)],ALT,6)
            m.cyl((0,y-.02,z-.06),(0,y-.02,z-.10),.085-.015*i,TRIM,None,8,fl=.6)
        else: m.prism([(-r,.06),(r,.06),(r*.75,-l*.7),(0,-l*.9),(-r*.75,-l*.7)],0,.09,(A3(0,y+.03,z),A3(1,0,0),UP,A3(0,-1,0)),BODY if i%2==0 else DARK,.85); 
def pads(m,st,elite=False):
    for q,s in SD:
        m.b='pad_1'+s; o=m.P(m.b)
        if st=='R': m.box((0,0,0),(.34,.36,.20),BODY,(o+[q*.09,0,.0],n_([1,0,-q*.35]),A3(0,1,0),n_([q*.35,0,1])),.72); m.box((0,0,0),(.20,.20,.07),TRIM,(o+[q*.13,0,.13],n_([1,0,-q*.35]),A3(0,1,0),n_([q*.35,0,1]))); m.prism([(-.09,-.06),(.09,-.06),(.09,.06),(-.09,.06)],.18,.20,(o+[q*.09,0,0],n_([1,0,-q*.35]),n_([q*.35,0,1]),A3(0,-1,0)),TEAM)
        elif elite and st in'MX':
            m.rock(o+[q*.09,0,.02],(.20,.19,.15),CRACK,41+q)
            for y,l in((-.10,.26),(.0,.34),(.11,.26)): m.bip(o+[q*.08,y,.06],o+[q*(.16+l*.35),y*1.5,.10+l],.055,DARK,m.b,5,.3)
            m.prism([(-.13,-.10),(.13,-.10),(.10,.10),(-.10,.10)],.13,.19,(o+[q*.07,0,.0],A3(0,-q,0),n_([-q*.4,0,1]),n_([q,0,.4])),TEAM,.8)
        else:
            R=.23 if not elite else .19; m.loft(o+[-q*.02,0,-.10],o+[q*.13,0,.20],[(0,R),(.35,R*1.02),(.75,R*.72),(1,R*.25)],TEAM,8); m.loft(o+[-q*.035,0,-.13],o+[-q*.0,0,-.06],[(0,R*1.1),(1,R*1.1)],TRIM,8)
            if st=='D': m.loft(o+[q*.10,0,.12],o+[q*.13,0,.21],[(0,.05),(1,.05)],TRIM,6)
            else: m.bip(o+[q*.10,0,.10],o+[q*.24,0,.42],.055,DARK,m.b,5,.3)
def chimney(m,x,y,z,h,r,st,glow=True): m.cyl((x,y,z),(x*1.1,y+.04,z+h),r,DARK if st!='D' else BODY,r*.9,8); m.loft((x*1.08,y+.035,z+h*.86),(x*1.1,y+.04,z+h+.03),[(0,r*1.2),(1,r*1.25)],TRIM,8,caps=(None,GLOW if glow else DARK))
def fire_door(m,y,z,w,h,bars=4):
    P=[(-w,-h),(w,-h),(w,h*.35),(w*.6,h*.85),(0,h),(-w*.6,h*.85),(-w,h*.35)]; fr=(A3(0,y,z),A3(1,0,0),UP,A3(0,-1,0)); m.prism([(a*1.22,b*1.16) for a,b in P],-.06,.02,fr,TRIM); m.prism(P,.0,.035,fr,GLOW)
    for i in range(bars): x=-w+2*w*(i+.5)/bars; m.prism([(x-.017,-h),(x+.017,-h),(x+.017,h*.72),(x-.017,h*.72)],.03,.075,fr,DARK)
    m.prism([(-w,-h*.12),(w,-h*.12),(w,h*.06),(-w,h*.06)],.03,.08,fr,DARK)
def defender(st):
    U,J=sk_('defender'); m=K(J); limbs(m,st,1.06); m.b='pelvis'; m.loft((0,0,.60),(0,0,.86),[(0,.24),(.5,.30),(1,.30)],DARK,8,.85); m.cyl((0,0,.80),(0,0,.89),.325,TRIM,.325,8,fl=.85)
    m.prism([(-.12,.82),(.12,.82),(.10,.50),(0,.42),(-.10,.50)],.25,.31,FY(),TEAM,.95)
    m.b='spine_3'
    if st in'MX': m.loft((0,.02,.84),(0,.03,1.42),[(0,.31),(.25,.40),(.62,.42),(1,.30)],BODY,8,.88); fire_door(m,-.33,1.08,.17,.17)
    elif st=='D': m.loft((0,.02,.80),(0,.02,1.44),[(0,.24),(.2,.38),(.5,.45),(.8,.38),(1,.22)],BODY,10,.92); m.b='spine_3'; [m.cyl((np.cos(a)*.40,np.sin(a)*.37,z),(np.cos(a)*.44,np.sin(a)*.41,z),.022,TRIM,None,5) for z in(.95,1.29) for a in np.linspace(3.5,5.9,7)]; m.loft((0,-.36,1.10),(0,-.47,1.10),[(0,.19),(1,.17)],TRIM,12,hint=(0,0,1),caps=(None,GLOW)); [m.box((0,0,0),(.32,.02,.022),DARK,(A3(0,-.48,1.10),n_([np.cos(a),0,np.sin(a)]),A3(0,-1,0),n_([-np.sin(a),0,np.cos(a)]))) for a in(.785,-.785)]
    else: m.prism([(-.33,.84),(.33,.84),(.44,1.18),(.36,1.42),(-.36,1.42),(-.44,1.18)],-.30,.32,FY(),BODY,.94); m.prism([(-.20,.93),(.20,.93),(.24,1.30),(-.24,1.30)],.30,.36,FY(),DARK,.95,RUNE)
    if st!='R': [chimney(m,q*.20,.32,1.10,.52 if st!='D' else .62,.075,st,st!='D') for q in(-1,1)]; m.box((0,.36,1.12),(.44,.18,.42),DARK if st!='D' else TRIM)
    else: m.box((0,.34,1.14),(.40,.12,.40),TRIM)
    pads(m,st); m.b='head'; c=A3(0,-.07,1.44)
    if st in'MX':
        m.prism([(-.17,-.13),(.17,-.13),(.20,.05),(.14,.19),(-.14,.19),(-.20,.05)],-.15,.15,(c,A3(1,0,0),UP,A3(0,-1,0)),BODY,.92); m.prism([(-.14,.0),(.14,.0),(.12,.055),(-.12,.055)],.13,.165,(c,A3(1,0,0),UP,A3(0,-1,0)),GLOW); m.box((0,-.155,.03),(.03,.04,.10),DARK,(c,A3(1,0,0),A3(0,1,0),UP)); m.prism([(-.20,.06),(.20,.06),(.16,.13),(-.16,.13)],.12,.19,(c,A3(1,0,0),UP,A3(0,-1,0)),TRIM)
        for q in(-1,1): m.loft(c+[q*.15,0,.10],c+[q*.36,-.04,.20],[(0,.065),(1,.05)],TRIM,6); m.loft(c+[q*.34,-.04,.18],c+[q*.40,-.10,.44],[(0,.055),(1,.004)],TRIM,6)
        m.prism([(-.13,.17),(-.02,.30),(.13,.26),(.17,.14)],-.025,.025,(c,A3(0,1,0),UP,A3(1,0,0)),TEAM)
    elif st=='D':
        m.loft(c+[0,.02,-.16],c+[0,.03,.22],[(0,.16),(.3,.19),(.7,.17),(.93,.09),(1,.05)],BODY,10); m.loft(c+[0,-.14,.02],c+[0,-.20,.02],[(0,.125),(1,.115)],TRIM,10,hint=(0,0,1),caps=(None,GLOW)); m.box((0,-.21,.02),(.22,.015,.022),DARK,(c,A3(1,0,0),A3(0,1,0),UP)); m.box((0,-.21,.02),(.022,.015,.22),DARK,(c,A3(1,0,0),A3(0,1,0),UP)); m.loft(c+[0,-.12,.20],c+[0,-.20,.21],[(0,.05),(1,.065)],TRIM,8,hint=(0,0,1),caps=(None,GLOW)); m.prism([(-.10,.18),(-.0,.27),(.14,.22),(.18,.08)],-.02,.02,(c,A3(0,1,0),UP,A3(1,0,0)),TEAM)
    else:
        m.prism([(-.16,-.14),(.16,-.14),(.19,.10),(.12,.22),(-.12,.22),(-.19,.10)],-.15,.16,(c,A3(1,0,0),UP,A3(0,-1,0)),BODY,.93); m.prism([(-.17,.05),(.17,.05),(.15,.12),(-.15,.12)],.13,.21,(c,A3(1,0,0),UP,A3(0,-1,0)),DARK); [m.prism([(q*.03,.0),(q*.12,.01),(q*.11,.05),(q*.03,.045)],.15,.175,(c,A3(1,0,0),UP,A3(0,-1,0)),GLOW) for q in(-1,1)]; m.prism([(-.035,-.05),(.035,-.05),(.02,.06),(-.02,.06)],.14,.22,(c,A3(1,0,0),UP,A3(0,-1,0)),BODY); m.box((0,0,.24),(.22,.24,.08),TRIM,(c,A3(1,0,0),A3(0,1,0),UP)); m.box((0,0,.30),(.12,.14,.07),TEAM,(c,A3(1,0,0),A3(0,1,0),UP))
    beard(m,st); W=[(shield(st),'lower_arm_attach_l'),(hammer(st),'palm_r')]; return U,m,W
def shield(st):
    """local: plane x-y, outside = +z"""
    s=K(); f=FZ(.12,-.03,0); O=lambda z:(f[0]+[0,0,z],A3(1,0,0),A3(0,1,0),UP)
    if st=='M': P=[(-.30,-.66),(.30,-.66),(.44,-.30),(.36,.36),(.20,.60),(-.20,.60),(-.36,.36),(-.44,-.30)]; s.prism(P,-.02,.07,O(0),TRIM,.97); s.prism([(a*.87,b*.88) for a,b in P],.06,.12,O(0),BODY,.97,RUNE); s.prism([(-.24,.02),(.24,.02),(.30,.12),(.12,.12),(.10,.26),(.22,.32),(-.22,.32),(-.10,.26),(-.12,.12),(-.30,.12)],.11,.19,(O(0)[0]+[0,-.17,0],A3(1,0,0),A3(0,-1,0),UP),TEAM,.95); [s.bip((.12+a*.40,-.03+b*.52,.04),(.12+a*.46,-.03+b*.60,.26),.06,DARK,'b',5,.3) for a,b in((-1,-.7),(1,-.7),(-.8,.8),(.8,.8))]
    elif st in'DX':
        c=A3(.12,-.03,0); s.loft(c,c+UP*.10,[(0,.60),(1,.58)],DARK if st=='X' else BODY,16,hint=(0,1,0)); s.loft(c+UP*.09,c+UP*.13,[(0,.60),(1,.60)],TRIM,16,hint=(0,1,0),caps=(None,CRACK if st=='X' else DARK)); s.teeth(c+UP*.08,.60,16,(0,0,1),.05,.12,TRIM if st=='D' else DARK)
        for i in range(6): a=np.pi/3*i; d=A3(np.cos(a),np.sin(a),0); s.box((0,0,0),(.44,.10,.07),BODY if st=='X' else TRIM,(c+d*.34+UP*.15,d,A3(-d[1],d[0],0),UP)); [s.bip(c+d*r+UP*.15,c+d*r+UP*.31,.055,TRIM if st=='X' else DARK,'b',4,.3) for r in(.24,.40,.54)]
        s.loft(c+UP*.10,c+UP*.40,[(0,.16),(.35,.14),(1,.01)],TRIM,8,hint=(0,1,0)); [s.prism([(.20,-.09),(.42,-.17),(.42,.17),(.20,.09)],.12,.17,(c,A3(np.cos(a),np.sin(a),0),A3(-np.sin(a),np.cos(a),0),UP),TEAM) for a in(np.pi/6,np.pi*5/6,np.pi*1.5)]
    else: P=[(-.36,-.66),(.36,-.66),(.40,.30),(.20,.62),(-.22,.60),(-.40,.34)]; s.prism(P,-.04,.12,O(0),BODY,.95); s.prism([(-.26,-.56),(.26,-.56),(.28,.26),(-.28,.26)],.11,.15,O(0),DARK,.96,RUNE); s.prism([(-.16,.30),(.16,.30),(.0,.52)],.11,.17,O(0),TEAM); [s.box((0,q*.0-.60*(q<0)+.27*(q>0),.13),(.70,.06,.07),TRIM,O(0)) for q in(-1,1)]
    return s
def hammer(st):
    s=K(); y=-.86
    s.cyl((0,.28,0),(0,y,0),.035,ALT if st!='R' else DARK,.035,6); s.loft((0,.24,0),(0,.34,0),[(0,.05),(1,.05)],TRIM,6)
    if st in'MX': s.box((0,y,0),(.40,.26,.24),BODY); [s.box((q*.22,y,0),(.07,.30,.28),TRIM) for q in(-1,1)]; [s.box((q*.265,y,0),(.05,.24,.22),GLOW) for q in(-1,1)]; s.box((0,y,.13),(.16,.18,.04),RUNE); s.box((0,y-.15,0),(.12,.06,.12),TRIM)
    if st=='X': s.cyl((-.05,y+.10,.10),(-.05,.0,.06),.03,TRIM,None,6); s.cyl((.05,y+.10,-.10),(.05,.0,-.06),.03,TRIM,None,6)
    if st=='D': s.loft((-.30,y,0),(.26,y,0),[(0,.13),(.12,.15),(.55,.15),(.56,.10),(.85,.10),(.86,.17),(1,.17)],BODY,8,hint=(0,0,1)); s.cyl((-.10,y,0),(-.02,y,0),.165,TRIM,None,8,hint=(0,0,1)); s.cyl((-.16,y+.16,.0),(-.02,.02,.05),.025,TRIM,None,5); s.loft((-.12,y,.14),(-.12,y,.19),[(0,.06),(1,.06)],TRIM,8,caps=(None,GLOW))
    if st=='R': s.box((0,y-.03,0),(.50,.30,.30),BODY,None,.92); [s.box((q*.17,y-.03,0),(.05,.33,.33),TRIM) for q in(-1,1)]; s.box((0,y-.03,.155),(.24,.22,.02),RUNE); s.box((0,y-.03,-.155),(.24,.22,.02),RUNE); s.box((0,y+.17,0),(.12,.05,.12),GLOW)
    return s
def axe(st,q):
    """q: +1 left, -1 right; blade on -x at the far end (-y)"""
    s=K(); s.cyl((0,.34,0),(0,-.72,0),.03,ALT if st in'DX' else DARK,.03,6); s.loft((0,.30,0),(0,.40,0),[(0,.04),(1,.045)],TRIM,6); z=(A3(0,0,0),A3(1,0,0),A3(0,1,0),UP)
    if st=='M': s.prism([(.05,-.72),(.05,-.44),(-.12,-.46),(-.30,-.28),(-.24,-.58),(-.30,-.88),(-.12,-.70)],-.035,.035,z,BODY,.9); s.prism([(-.20,-.40),(-.30,-.24),(-.44,-.40),(-.46,-.62),(-.40,-.82),(-.28,-.94),(-.20,-.76),(-.24,-.58)],-.024,.024,z,GLOW,.95); s.prism([(.05,-.66),(.05,-.50),(.18,-.58)],-.03,.03,z,TRIM)
    elif st in'DX':
        P=[(.05,-.40),(-.10,-.34),(-.32,-.44),(-.40,-.62),(-.32,-.82),(-.08,-.90),(.05,-.84)]; s.prism(P,-.045,.045,z,BODY if st=='X' else TRIM,.96); s.prism([(a*.6-.05,(b+.62)*.6-.62) for a,b in P],-.065,.065,z,CRACK if st=='X' else DARK)
        L=[np.array(P[i]) for i in(1,2,3,4,5)]; seg=[(L[i],L[i+1]) for i in range(4)]
        for a,b in seg:
            d=b-a; n=np.array([d[1],-d[0]])/np.linalg.norm(d); n=n if n@(a-np.array([0,-.62]))>0 else -n
            for t in(.12,.45,.78): c=a+d*t; s.bip((*(c-n*.02),0),(*(c+n*.10+d*.10),0),.05,GLOW if st=='X' else DARK,'b',4,.3)
        s.cyl((.03,-.36,0),(.03,-.12,0),.065,BODY,.065,7); s.box((.10,-.24,0),(.08,.12,.08),TRIM)
    else: s.prism([(.05,-.72),(.05,-.44),(-.10,-.46),(-.16,-.58),(-.10,-.70)],-.05,.05,z,BODY,.9); s.prism([(-.20,-.34),(-.36,-.40),(-.46,-.60),(-.38,-.80),(-.20,-.88),(-.27,-.60)],-.02,.02,z,GLOW,.9); s.box((0,-.58,0),(.08,.32,.12),TRIM); s.prism([(.07,-.66),(.07,-.50),(.20,-.58)],-.02,.02,z,GLOW)
    return s
def elite(st):
    U,J=sk_('elite'); m=K(J); limbs(m,st,1.0,True); m.b='pelvis'; m.loft((0,0,.60),(0,0,.84),[(0,.20),(.5,.27),(1,.26)],DARK,8,.85); m.cyl((0,0,.78),(0,0,.86),.285,TRIM,.285,8,fl=.85); m.prism([(-.12,.80),(.12,.80),(.09,.46),(0,.38),(-.09,.46)],.23,.28,FY(),TEAM,.95); [m.prism([(-.10,.78),(.10,.78),(.08,.52),(-.08,.52)],.0,.05,(A3(q*.27,0,0),A3(0,1,0),UP,A3(q,0,0)),TEAM,.95) for q in(-1,1)]
    m.b='spine_3'
    if st in'MX': m.rock((0,.02,1.08),(.37,.29,.34),CRACK,3); m.rock((0,-.23,1.10),(.13,.09,.15),GLOW,5,.1); m.rock((-.17,-.20,1.20),(.15,.10,.12),CRACK,6); m.rock((.17,-.20,1.20),(.15,.10,.12),CRACK,7)
    if st=='X': m.box((0,.33,1.14),(.36,.16,.36),DARK); [chimney(m,q*.15,.33,1.20,.44,.065,st) for q in(-1,1)]; [m.prism([(-.035,-.28),(.035,-.28),(.035,.34),(-.035,.34)],.30,.36,(A3(q*.15,0,1.08),n_([1,0,-q*.3]),n_([q*.3,0,1]),A3(0,-1,0)),TRIM) for q in(-1,1)]
    if st=='D': m.loft((0,.01,.82),(0,.02,1.38),[(0,.24),(.4,.33),(.8,.32),(1,.2)],BODY,9,.85); m.prism([(-.18,.90),(.18,.90),(.22,1.26),(-.22,1.26)],.26,.32,FY(),DARK,.94); [m.loft((q*.09,-.31,1.12),(q*.09,-.36,1.12),[(0,.06),(1,.055)],TRIM,8,hint=(0,0,1),caps=(None,GLOW)) for q in(-1,1)]; m.box((0,.32,1.12),(.36,.20,.40),DARK); [chimney(m,q*.14,.34,1.22,.40,.055,st,False) for q in(-1,1)]; m.cyl((-.2,.40,.92),(.2,.40,.92),.09,TRIM,None,8)
    if st=='R': m.rock((0,.02,1.22),(.36,.27,.20),BODY,3,.1); m.rock((0,.01,.97),(.24,.20,.11),BODY,4,.1); m.rock((0,-.02,1.09),(.16,.14,.10),GLOW,5,.05); m.prism([(-.14,-.10),(.14,-.10),(.16,.09),(-.16,.09)],.24,.29,(A3(0,0,1.23),A3(1,0,0),UP,A3(0,-1,0)),DARK,.95,RUNE)
    pads(m,st,True); m.b='head'; c=A3(0,-.08,1.42); fr=(c,A3(1,0,0),UP,A3(0,-1,0))
    if st in'MX':
        m.rock(c+[0,.02,.02],(.17,.17,.19),CRACK,8,.1); [m.prism([(q*.03,.02),(q*.13,.055),(q*.11,.0),(q*.04,-.01)],.13,.19,fr,GLOW) for q in(-1,1)]; m.prism([(-.16,.06),(.16,.06),(.10,.12),(-.10,.12)],.10,.19,fr,DARK)
        for a,l in((-.10,.26),(-.03,.38),(.05,.42),(.13,.32)): m.flame(c+[0,a,.10],c+[0,a+.12,.12+l],.062)
        for q in(-1,1): m.flame(c+[q*.08,.02,.12],c+[q*.17,.14,.36],.05); m.bip(c+[q*.14,0,.08],c+[q*.32,-.02,.34],.045,DARK,'head',5,.3)
    elif st=='D':
        m.loft(c+[0,.02,-.14],c+[0,.03,.20],[(0,.14),(.4,.165),(.8,.13),(1,.05)],ALT,9); m.loft(c+[0,.02,.05],c+[0,.03,.24],[(0,.185),(.6,.17),(1,.06)],TRIM,9); [m.loft(c+[q*.065,-.13,.02],c+[q*.07,-.20,.02],[(0,.065),(1,.06)],DARK,8,hint=(0,0,1),caps=(None,GLOW)) for q in(-1,1)]; m.loft(c+[0,-.15,.14],c+[0,-.23,.15],[(0,.05),(1,.07)],TRIM,8,hint=(0,0,1),caps=(None,GLOW)); [m.loft(c+[q*.13,.04,.10],c+[q*.30,.06,.40],[(0,.045),(1,.012)],TEAM,5) for q in(-1,1)]
    else:
        m.prism([(-.15,-.13),(.15,-.13),(.17,.10),(.0,.24),(-.17,.10)],-.14,.15,fr,BODY,.93); [m.prism([(q*.03,.0),(q*.12,.04),(q*.11,.0),(q*.04,-.03)],.14,.17,fr,GLOW) for q in(-1,1)]; m.prism([(-.16,.05),(.16,.05),(.12,.11),(-.12,.11)],.12,.20,fr,DARK); [m.rock(c+[q*.24,.02,.20],(.05,.05,.12),BODY,50+q) for q in(-1,1)]; m.rock(c+[0,.02,.36],(.06,.06,.08),GLOW,55,.05)
    beard(m,st,True); return U,m,[(axe(st,1),'palm_l'),(axe(st,-1),'palm_r')]
def tracks(m,st,x=.92,L=1.75,h=.62):
    for q in(-1,1):
        P=[(-L,.22),(-L+.18,.02),(L-.18,.02),(L,.22),(L-.05,h-.10),(L-.35,h),(-L+.35,h),(-L+.05,h-.10)]; m.prism(P,-.22,.22,(A3(q*x,.1,0),A3(0,1,0),UP,A3(1,0,0)),DARK)
        for i in range(5): y=.1-L+.42+i*(2*L-.84)/4; m.cyl((q*(x-.25),y,.26),(q*(x+.27),y,.26),.20,BODY if st!='D' else TRIM,None,9); m.cyl((q*(x+.26),y,.26),(q*(x+.31),y,.26),.08,GLOW if st in'MX' else TRIM,None,6)
        for i in range(14): y=.1-L+.25+i*(2*L-.5)/13; m.box((q*x,y,.02),(.50,.10,.06),TRIM if st=='D' else BODY); m.box((q*x,y,h+.01),(.50,.10,.06),TRIM if st=='D' else BODY) if .3<i/13<.8 or 1 else 0
        m.prism([(-L+.35,h+.02),(L-.35,h+.02),(L-.5,h+.12),(-L+.5,h+.12)],-.27,.27,(A3(q*x,.1,0),A3(0,1,0),UP,A3(1,0,0)),TEAM)
def drill(m,a,d,R,L,st,mt=TRIM):
    a=A3(*a); d=n_(d); hh=(0,0,1) if abs(d[2])<.9 else (0,-1,0); m.loft(a,a+d*L,[(0,R),(.12,R),(.55,R*.55),(1,.01)],mt,9,hint=hh); X=n_(np.cross(d,hh)); Y=np.cross(X,d)
    for i in range(22): t=i/22; th=i*.95; r=R*(1.02 if t<.12 else np.interp(t,[.12,.55,1],[1,.55,.02])); p=a+d*L*t+(X*np.cos(th)+Y*np.sin(th))*r; m.bip(p-(X*np.cos(th)+Y*np.sin(th))*.05,p+(X*np.cos(th)+Y*np.sin(th))*.13+d*.05,.07,DARK if st!='X' else (GLOW if i%4==0 else DARK),'b',4,.35)
def catapult(st):
    m=K(None,1.3)
    if st!='R':
        tracks(m,st); m.prism([(-1.45,.35),(-1.75,.62),(-1.15,1.02),(1.35,1.05),(1.6,.70),(1.5,.35)],-.70,.70,FX(),BODY); m.prism([(-.48,-.18),(.48,-.18),(.40,.16),(-.40,.16)],0,.06,(A3(0,-1.47,.84),A3(1,0,0),n_([0,.6,.4]),n_([0,-.4,.6])),TEAM,.95)
        d=n_([0,-1,1.15]); o=A3(0,.35,1.15); m.loft((0,.35,.98),(0,.35,1.18),[(0,.62),(1,.58)],TRIM,10)
        R=.42 if st!='D' else .34; L=1.75 if st!='D' else 2.2; m.loft(o-d*.35,o+d*L,[(0,R*.8),(.12,R*1.15),(.40,R*1.1),(.45,R*.85),(.86,R*.85),(.88,R*1.08),(1,R*1.08)],BODY if st!='D' else TRIM,12,hint=(1,0,0),caps=(None,DARK)); m.loft(o+d*(L-.02),o+d*(L+.015),[(0,R*.86),(1,R*.80)],GLOW if st in'MX' else DARK,12,hint=(1,0,0))
        [m.loft(o+d*L*t,o+d*(L*t+.10),[(0,R*k),(1,R*k)],TRIM if st!='D' else DARK,12,hint=(1,0,0)) for t,k in((.10,1.24),(.36,1.2),(.62,.98))]; [m.box((q*(R+.16),.35,1.35),(.16,.70,.75),DARK if st!='D' else BODY,None,.8) for q in(-1,1)]
        if st in'MX': m.rock(o+d*(L+.10),(.30,.30,.30),CRACK,9,.12); m.loft((0,1.30,.95),(0,1.32,1.55),[(0,.42),(.7,.50),(1,.50)],BODY,9,caps=(None,GLOW)); m.loft((0,1.32,1.47),(0,1.32,1.60),[(0,.54),(1,.54)],TRIM,9,caps=(None,GLOW)); [m.rock((x,1.32+y,1.62),(.12,.12,.08),CRACK,i) for i,(x,y) in enumerate(((.15,.1),(-.18,-.05),(.0,-.22)))]; [m.box((q*.71,.2,.80),(.03,1.7,.10),GLOW) for q in(-1,1)]
        if st=='D': m.loft((-.62,1.15,1.45),(.62,1.15,1.45),[(0,.30),(.08,.42),(.92,.42),(1,.30)],BODY,12,hint=(0,0,1)); [m.cyl((x,1.15,1.45),(x+.06,1.15,1.45),.45,TRIM,None,12,hint=(0,0,1)) for x in(-.4,0,.34)]; [chimney(m,q*.32,1.25,1.75,.95,.12,st,False) for q in(-1,1)]; m.loft((.63,1.15,1.45),(.67,1.15,1.45),[(0,.14),(1,.13)],TRIM,8,hint=(0,0,1),caps=(None,GLOW))
        if st=='X': [chimney(m,q*.56,1.35,1.0,1.15,.11,st) for q in(-1,1)]
        if st in'DX': drill(m,(0,-1.62,.62),(0,-1,-.08),.46,1.05,st); m.loft((0,-1.5,.62),(0,-1.68,.61),[(0,.52),(1,.50)],DARK,10,hint=(0,0,1))
        else: [m.bip((x,-1.55,.42),(x*1.15,-2.05,.50),.12,DARK,'b',5,.3) for x in(-.55,-.2,.2,.55)]
    else:
        [m.loft((q*1.02,y,.48),(q*1.30,y,.48),[(0,.48),(1,.48)],BODY,12,hint=(0,0,1)) or m.cyl((q*1.28,y,.48),(q*1.34,y,.48),.20,TRIM,None,8,hint=(0,0,1)) for q in(-1,1) for y in(-1.0,1.2)]; m.box((0,.1,.72),(1.9,3.2,.34),BODY); m.prism([(-.95,.55),(.95,.55),(.80,1.55),(-.80,1.55)],1.35,1.62,FY(),BODY,.95); m.prism([(-.60,.75),(.60,.75),(.55,1.38),(-.55,1.38)],1.61,1.67,FY(),DARK,.96,RUNE); [m.prism([(q*.66,.7),(q*.84,.7),(q*.76,1.4),(q*.66,1.4)],1.61,1.67,FY(),TEAM) for q in(-1,1)]
        for i in range(4): a=np.pi/2*i+np.pi/4; d=A3(np.cos(a),np.sin(a),0); c=A3(0,.55,.85); m.loft(c+d*.95,c+d*.62+UP*1.7,[(0,.17),(.75,.13),(1,.02)],BODY,4,hint=d); m.loft(c+d*.80+UP*.85,c+d*.78+UP*.98,[(0,.18),(1,.17)],TRIM,4,hint=d)
        m.rock((0,.55,2.15),(.46,.46,.44),CRACK,9,.12); m.loft((0,.55,.88),(0,.55,1.02),[(0,.62),(1,.56)],TRIM,10,caps=(None,GLOW)); [m.rock((np.cos(a)*.92,.55+np.sin(a)*.92,2.25+.2*np.sin(3*a)),(.13,.13,.13),BODY,70+i,.15) for i,a in enumerate(np.arange(6)*np.pi/3)]; [m.flame((np.cos(a)*.5,.55+np.sin(a)*.5,1.0),(np.cos(a)*.3,.55+np.sin(a)*.3,1.75),.06) for a in np.arange(5)*1.256]
    return m
def forge(st):
    m=K(None,1.8); r=np.random.default_rng(4); m.loft((0,0,-.05),(0,0,.22),[(0,4.0),(1,3.85)],DARK if st!='R' else BODY,10)
    if st in'MX':
        n=11; Rz=[(.2,3.0),(1.3,2.45),(2.7,1.75),(4.1,1.12),(4.7,.95)]; J=r.uniform(-.24,.24,(len(Rz),n)); G=[[A3(np.cos(a)*(R+J[k][i]),.35+np.sin(a)*(R+J[k][i]),z+J[k][i]*.6) for i,a in enumerate(np.arange(n)*2*np.pi/n)] for k,(z,R) in enumerate(Rz)]
        for k in range(len(Rz)-1):
            for i in range(n): j=(i+1)%n; P=(G[k][i],G[k][j],G[k+1][j],G[k+1][i]); cc=A3(0,.35,(Rz[k][0]+Rz[k+1][0])/2-.8); m.f([P[0],P[1],P[2]],CRACK,cc); m.f([P[0],P[2],P[3]],CRACK if (i+k)%3 else DARK,cc)
        m.f([g-UP*.25 for g in G[-1]],GLOW,A3(0,.35,0),[(.5+.4*np.cos(a),.5+.4*np.sin(a)) for a in np.arange(n)*2*np.pi/n]); [m.flame((.4*np.cos(a),.35+.4*np.sin(a),4.4),(.75*np.cos(a),.35+.75*np.sin(a),5.3+.4*(i%2)),.16) for i,a in enumerate(np.arange(6)*1.05)]
        for a in(-1.0,-2.35,.6): d=A3(np.cos(a),np.sin(a),0); P=[(.95,4.72),(1.35,3.95),(1.95,2.75),(2.6,1.45),(3.2,.30),(3.7,.26)]; [m.prism([(-.16,0),(.16,0),(.16,.14),(-.16,.14)],0,np.linalg.norm(np.subtract(P[i+1],P[i]))+.05,(A3(0,.35,0)+d*P[i][0]+UP*(P[i][1]-.02),A3(-d[1],d[0],0),n_(d*(P[i][1]-P[i+1][1])+UP*(P[i+1][0]-P[i][0])),n_(d*(P[i+1][0]-P[i][0])+UP*(P[i+1][1]-P[i][1]))),GLOW) for i in range(5)]
        m.prism([(-1.05,.2),(1.05,.2),(1.05,1.7),(.6,2.3),(-.6,2.3),(-1.05,1.7)],1.4,2.95,FY(),BODY,.97); m.prism([(-.62,.2),(.62,.2),(.62,1.25),(.3,1.75),(-.3,1.75),(-.62,1.25)],2.92,3.02,FY(),GLOW); [m.prism([(x-.05,.2),(x+.05,.2),(x+.05,1.6),(x-.05,1.6)],3.0,3.08,FY(),DARK) for x in(-.4,-.13,.13,.4)]; m.prism([(-1.15,1.65),(-.65,2.42),(.65,2.42),(1.15,1.65),(.95,1.62),(.55,2.18),(-.55,2.18),(-.95,1.62)],2.9,3.12,FY(),TRIM); m.box((0,-3.05,2.66),(.9,.36,.30),TRIM); m.box((0,-3.05,2.9),(1.3,.44,.20),DARK); [m.prism([(q*1.25-.25,.5),(q*1.25+.25,.5),(q*1.25+.25,1.9),(q*1.25-.25,1.9)],2.35,2.55,FY(),TEAM) for q in(-1,1)]
        if st=='M': [chimney(m,q*2.75,1.6,.1,3.4,.34,st) for q in(-1,1)]
        else:
            [chimney(m,2.7,1.6+.0*q,.1,3.9,.36,st) for q in(1,)]; chimney(m,3.0,.5,.1,2.9,.28,st); c=A3(-2.75,.6,0); [m.loft(c+A3(a*.62,b*.62,0),c+A3(a*.28,b*.28,4.6),[(0,.11),(1,.08)],TRIM,5) for a in(-1,1) for b in(-1,1)]; [m.box((c[0],c[1],z),(1.3-.13*z,1.3-.13*z,.12),DARK) for z in(1.3,2.6,3.9)]; m.box((c[0],c[1],4.75),(1.0,1.0,.4),BODY); drill(m,c+[0,0,3.7],(0,0,-1),.42,3.3,st); m.cyl((2.05,-2.1,1.5),(2.05,-2.35,1.5),.85,TRIM,None,14,hint=(0,0,1)); m.teeth((2.05,-2.22,1.5),.88,12,(0,1,0),.12,.18,TRIM); m.cyl((2.05,-2.3,1.5),(2.05,-2.45,1.5),.28,GLOW,None,8,hint=(0,0,1))
    elif st=='D':
        m.prism([(-2.5,.2),(2.5,.2),(2.5,2.2),(0,3.7),(-2.5,2.2)],-2.2,2.2,FY(),ALT); m.prism([(-2.75,2.05),(0,3.72),(2.75,2.05),(2.75,2.3),(0,3.98),(-2.75,2.3)],-2.35,2.35,FY(),DARK); m.prism([(-.8,.2),(.8,.2),(.8,1.3),(.5,1.8),(-.5,1.8),(-.8,1.3)],2.18,2.3,FY(),TRIM); m.prism([(-.62,.2),(.62,.2),(.62,1.25),(.38,1.62),(-.38,1.62),(-.62,1.25)],2.29,2.36,FY(),DARK); [m.loft((q*1.55,-2.18,1.45),(q*1.55,-2.32,1.45),[(0,.42),(1,.40)],TRIM,12,hint=(0,0,1),caps=(None,GLOW)) for q in(-1,1)]; m.loft((0,-2.3,2.55),(0,-2.5,2.55),[(0,.62),(1,.62)],TRIM,14,hint=(0,0,1)); m.teeth((0,-2.4,2.55),.64,12,(0,1,0),.10,.16,TRIM); m.cyl((0,-2.48,2.55),(0,-2.58,2.55),.2,GLOW,None,8,hint=(0,0,1))
        m.loft((3.05,.3,.2),(3.05,.3,3.0),[(0,.85),(.75,.85),(.92,.55),(1,.15)],BODY,12); [m.cyl((3.05,.3,z),(3.05,.3,z+.12),.89,TRIM,None,12) for z in(.5,1.4,2.2)]; [chimney(m,x,1.4,1.5,h,.32,st,False) for x,h in((-1.6,4.4),(-.6,3.7),(.5,3.1))]; c=A3(-3.0,-.4,0); [m.loft(c+A3(a*.6,b*.6,0),c+A3(a*.26,b*.26,4.4),[(0,.10),(1,.07)],DARK,5) for a in(-1,1) for b in(-1,1)]; [m.box((c[0],c[1],z),(1.25-.13*z,1.25-.13*z,.10),DARK) for z in(1.3,2.6,3.8)]; m.box((c[0],c[1],4.5),(.9,.9,.4),TRIM); drill(m,c+[0,0,3.5],(0,0,-1),.40,3.2,st,BODY); [m.prism([(q*1.55-.32,.4),(q*1.55+.32,.4),(q*1.55+.32,.95),(q*1.55-.32,.95)],2.19,2.26,FY(),TEAM) for q in(-1,1)]; m.cyl((2.4,.3,1.0),(1.9,.3,2.6),.12,TRIM,None,7)
    else:
        m.prism([(-2.7,.2),(2.7,.2),(2.45,3.0),(1.5,4.2),(-1.5,4.2),(-2.45,3.0)],-2.1,1.9,FY(),BODY,.96); m.prism([(-1.6,3.05),(-1.2,3.55),(1.2,3.55),(1.6,3.05),(1.0,2.80),(0,2.95),(-1.0,2.80)],1.85,2.16,FY(),DARK); [m.prism([(q*.32,2.22),(q*1.2,2.40),(q*1.15,2.78),(q*.32,2.62)],1.85,2.17,FY(),GLOW) for q in(-1,1)]; m.prism([(-.32,1.5),(.32,1.5),(.2,2.9),(-.2,2.9)],1.85,2.55,FY(),BODY,.8); m.prism([(-1.35,1.65),(1.35,1.65),(1.25,1.35),(-1.25,1.35)],1.85,2.4,FY(),BODY)
        for q in(-1,1): m.prism([(q*.75,1.4),(q*1.5,1.4),(q*1.35,.2),(q*.75,.2)],1.85,2.5,FY(),BODY); m.prism([(q*.82,1.2),(q*1.30,1.2),(q*1.22,.35),(q*.82,.35)],2.49,2.55,FY(),DARK,.98,RUNE); m.loft((q*2.95,-1.6,.1),(q*2.85,-1.6,4.3),[(0,.42),(.8,.32),(1,.05)],BODY,4,hint=(1,1,0)); m.prism([(-.18,.8),(.18,.8),(.15,2.9),(-.15,2.9)],.36,.42,(A3(q*2.92,-1.6,0),A3(1,0,0),UP,A3(0,-1,0)),DARK,1,RUNE); m.prism([(q*2.0-.25,2.2),(q*2.0+.25,2.2),(q*2.0+.2,3.0),(q*2.0-.2,3.0)],1.9,2.12,FY(),TEAM)
        m.prism([(-.7,.2),(.7,.2),(.62,1.3),(-.62,1.3)],1.85,2.15,FY(),GLOW); m.box((0,-1.9,3.65),(2.6,.5,.35),TRIM); m.box((0,0,4.35),(2.2,2.6,.3),TRIM); m.loft((0,0,4.45),(0,0,4.8),[(0,.8),(1,.7)],BODY,8,caps=(None,GLOW)); m.rock((0,0,5.6),(.5,.5,.55),CRACK,9,.12); [m.rock((np.cos(a)*1.15,np.sin(a)*1.15,5.5+.2*np.sin(2*a)),(.17,.17,.2),BODY,80+i) for i,a in enumerate(np.arange(6)*np.pi/3)]
    return m
_S={}
def sk_(u):
    if u not in _S: k=Skel(fig_chunks(f'{E0}{u}/figure_dwarf_{u}.drs')['skel']); _S[u]=k
    k=_S[u]; return k,{n:k.bind[i][3,[0,2,1]] for n,i in k.idx.items()}
def items(model,anim,t,off=(0,0,0),yaw=0):
    y=math.radians(yaw); Rr=np.array([[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]); off=np.array(off,float); out=[]
    if isinstance(model,K): a=model.arrays(); return [(a['V']@Rr+off,a['N']@Rr,a['UV'],a['F'])]
    sk,m,W=model; a=m.arrays(sk.idx); P=world(sk,anim,t) if anim else sk.bind; M=np.einsum('nij,njk->nik',sk.ib,P)[a['b']]; V=np.einsum('vi,vij->vj',np.c_[a['V'],np.ones(len(a['V']))],M)[:,:3]; N=np.einsum('vi,vij->vj',a['N'],M[:,:3,:3]); out.append((V@Rr+off,N@Rr,a['UV'],a['F']))
    for w,b in W: q=w.arrays(); H=P[sk.idx[b]]; out.append(((q['V']@H[:3,:3]+H[3,:3])@Rr+off,q['N']@H[:3,:3]@Rr,q['UV'],q['F']))
    return out
_A={}
def at(st):
    if st not in _A: _A[st]=atlas(st)
    return _A[st]
def render(L,w,h,extra=None,**k):
    """L: [(style, items)]"""
    c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)})
    for st,it in L: [c.shadow(V.astype('f4'),F) for V,N,U,F in it]
    if extra: extra(c,g)
    for st,it in L:
        col,em=at(st); 
        for V,N,U,F in it: c.mesh(V.astype('f4'),N,U,F,col); g.mesh(V.astype('f4'),N,U,F,em)
    a=np.asarray(c.img()).astype(float); s=g.img(); b=sum(np.asarray(s.filter(ImageFilter.GaussianBlur(r))).astype(float)*q for r,q in((3,.35),(9,.4),(26,.45))); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
AN=lambda u,n:Anim(rd(f'{E0}{u}/figure_dwarf_{u}_{n}.ska'))
