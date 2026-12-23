"""Void Cult kit (Pact units): palettes per race, robe/tail/wing helpers with one bone per vertex, cracks and carved signs in the texture, writers, preview."""
import kit_b,makeunit,tex,mil,parts; from kit_b import *; from pose import *; makeunit.HALF=False; tex.HOOK[:]=[]
PU=os.path.join(HERE,'..','..','extracted','pact_units')+'/'; PD=OUT+'/pact'; os.makedirs(PD,exist_ok=True); BLACK=9; HIDE=CONC
def on(b): kit_b.B=b
pol=lambda r,a,z=0:A3(r*np.cos(np.radians(a)),r*np.sin(np.radians(a)),z)
CW=[.0042]; CR={}                                                                    # material -> (cells across the texture, crack colour or None=dark, share that glows)
def race(n):
    P=dict(elf=dict(hull=(80,72,102),dark=(28,25,36),glow=(150,46,255),orng=(168,158,178),steel=(122,114,132),acc=(62,38,92),hot=(222,150,255),conc=(84,78,94)),
      necro=dict(hull=(74,72,86),dark=(26,27,32),glow=(80,240,150),orng=(176,168,150),steel=(112,112,118),acc=(48,40,66),hot=(205,255,222),conc=(196,188,164)),
      stone=dict(hull=(82,76,98),dark=(34,31,40),glow=(150,46,255),orng=(176,170,164),steel=(140,134,142),acc=(60,46,82),hot=(222,150,255),conc=(104,98,108)),
      fire=dict(hull=(58,46,48),dark=(30,25,27),glow=(255,112,24),orng=(186,120,66),steel=(92,80,80),acc=(78,34,28),hot=(255,206,96),conc=(70,60,62)),
      frost=dict(hull=(92,128,162),dark=(38,50,68),glow=(96,206,255),orng=(196,214,228),steel=(158,182,200),acc=(56,84,122),hot=(222,248,255),conc=(120,146,170)),
      shadow=dict(hull=(66,50,82),dark=(27,20,36),glow=(255,40,140),orng=(196,176,196),steel=(84,70,98),acc=(44,28,58),hot=(255,176,214),conc=(46,35,60)))[n]
    q=dict(P); hot,conc=q.pop('hot'),q.pop('conc'); pal(team=(228,226,234),sp=dict(elf=(46,26,44,30,14),necro=(40,26,40,30,12),stone=(30,20,30,14,12),fire=(26,18,34,14,12),frost=(56,30,60,40,20),shadow=(34,18,40,22,10))[n],**q)
    tex.PAL[HOT]=(hot,10); tex.PAL[CONC]=(conc,14); tex.PAL[BLACK]=((5,3,8),2); tex.GLOWS[:]=[GLOW,HOT]
    CR.clear(); CR.update(dict(elf={},necro={},stone={STEEL:(11,GLOW,.30),CONC:(11,None,0)},fire={STEEL:(12,GLOW,.62),HULL:(10,GLOW,.30)},frost={STEEL:(10,HOT,.35),HULL:(9,None,0)},shadow={HULL:(15,GLOW,.16),HIDE:(17,None,0)})[n]); return [P['glow'],P['hot']]
_paint=tex.paint
def paint2(k,uv,size):
    """cracks in stone and hide (some glow), carved signs on rune armour, cloth weave"""
    col,idm=_paint(k,uv,size); r=np.random.default_rng(11); from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter as G,zoom
    col=col.copy(); idm=idm.copy(); n=lambda s,sd:(lambda a:a/a.std())(G(np.random.default_rng(sd).normal(size=(size//2,size//2)),s*size/1024/2,mode='wrap'))
    up=lambda a:zoom(a,2,order=1,grid_mode=True,mode='nearest')
    if CR:
        y,x=np.mgrid[0:size:2,0:size:2]/size; wx,wy=n(26,1)*.006,n(26,2)*.006; hotm=up(n(70,3))
        for mt,(c,gl,sh) in CR.items():
            S=r.uniform(-.05,1.05,(int(c*c*1.3),2)); d,_=cKDTree(S).query(np.c_[(x+wx).ravel(),(y+wy).ravel()],k=2); e=up((d[:,1]-d[:,0]).reshape(x.shape)); w=CW[0]*np.maximum(1+.5*up(n(30,4)),.3); m=idm==mt; b=np.array(tex.PAL[mt][0],float)
            t=np.clip(e/(w*2.6),0,1)[...,None]; q=col*(.50+.50*t); lip=np.exp(-((e-w*3.2)/(w*1.2))**2)[...,None]; q=q+lip*b*.22; col=np.where(m[...,None],np.clip(q,0,255),col).astype('u1')
            if gl is not None:
                th=np.quantile(hotm,1-sh); g_=m&(e<w*1.15)&(hotm>th); hal=(np.exp(-np.maximum(e-w,0)/(w*2.2))*np.clip((hotm-th)*3+.3,0,1)*(hotm>th-.2))[...,None]; col=np.where(m[...,None],np.clip(col*(1-hal*.55)+np.array(tex.PAL[gl][0])*hal*.55,0,255),col).astype('u1'); col[g_]=tex.PAL[gl][0]; idm[g_]=gl
    else:
        S=size*2; sf=cairo.ImageSurface(cairo.FORMAT_A8,S,S); c=cairo.Context(sf); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(260):
            a,b=r.uniform(0,S,2); q=r.uniform(13,24)*S/2048; c.set_line_width(q*.16); c.save(); c.translate(a,b); c.rotate(r.integers(0,4)*np.pi/2)
            for _ in range(r.integers(2,5)): p=r.integers(-1,2,(3,2))*q*.6; c.move_to(*p[0]); c.line_to(*p[1]); c.line_to(*p[2])
            c.stroke(); c.restore()
        a=np.ndarray((S,sf.get_stride()),'u1',sf.get_data())[:,:S].astype(float); a=(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/1020; hi=np.roll(np.roll(a,1,0),1,1); m=(idm==HULL)[...,None]; col=np.where(m,np.clip(col*(1-.50*a[...,None])+np.clip(hi-a,0,1)[...,None]*46,0,255),col).astype('u1')
    m=(idm==ACC)|(idm==TEAM); y,x=np.mgrid[0:size,0:size]; fold=(1+.13*up(n(22,6)))*(1+.05*(((x+y)%6<3)*2.-1)); col=np.where(m[...,None],np.clip(col*fold[...,None],0,255),col).astype('u1'); return col,idm
makeunit.paint=paint2
# ---------------------------------------------------------------- shapes
def ball(m,c,r,mat,n=12,sq=(1,1,1),k=7):
    a=np.linspace(-86,86,k); x,y,z=c; m.vert([(z+np.sin(np.radians(q))*r*sq[2],np.cos(np.radians(q))*r*sq[0],np.cos(np.radians(q))*r*sq[1],y) for q in a],kit_b.B,mat,x=x,n=n,p=2.,caps=(mat,mat),crease=80)
def blade(m,a,b,w,t,bend,mat=HULL,edge=None,side=(1,0,0),n=6,k=6):
    a,b,bend=A3(*a),A3(*b),A3(*bend); T=np.linspace(0,1,k); P=[a+(b-a)*q+bend*4*q*(1-q) for q in T]; W=np.interp(T,[0,.2,.4,.6,.8,1],[w*.55,w*.95,w,w*.85,w*.5,.004]); H=np.interp(T,[0,.4,.6,.8,1],[t,t,t*.8,t*.6,.003]); m.arm(P,W,H,mat,n,2.,side=side,crease=24)
    if edge is not None: s=nrm(np.asarray(side,float)); m.arm([p+s*W[i]*.86 for i,p in enumerate(P)],W*.20,H*1.25,edge,4,2.,side=side)
def shard(m,c,d,L,w,mat=HULL,t=.35,front=(0,-1,0)):
    c=A3(*c); d=nrm(d); front=front if abs(d@A3(*front))<.95 else (1,0,0); m.tube(c-d*L*.35,c+d*L*.65,[(0,.004,.004),(.32,w,w*t),(.5,w*.92,w*t),(1,.003,.003)],kit_b.B,mat,6,2.,front,crease=14)
def rune(m,c,s,n,mat=GLOW,up=UP):
    n=nrm(n); X=nrm(np.cross(up,n)); Z=np.cross(n,X); c=A3(*c)
    for a,b in(((-.5,-.8),(0,.8)),((0,.8),(.5,-.8)),((-.62,.05),(.62,.05)),((0,-.25),(0,-1.1))): m.rod(c+X*a[0]*s+Z*a[1]*s,c+X*b[0]*s+Z*b[1]*s,s*.10,kit_b.B,mat,4,caps=(None,None),low=False)
def hole(m,c,r,ax=(.35,-1,.35),n=18):
    """black hole: dark ball in a burning ring"""
    ball(m,c,r,BLACK,12); m.ring(c,ax,r*1.62,r*.26,r*.05,GLOW,n); m.ring(c,ax,r*1.24,r*.09,r*.07,HOT,n); m.ring(c,(ax[0],ax[1],ax[2]*-2.2),r*1.14,r*.07,r*.06,GLOW,n)
def bones(m,f,s0):
    """gives every vertex made since s0=mark(m) its own bone: f(design point)->name"""
    for i in range(s0[0],len(m.vb)): m.vb[i]=parts.sk.idx[f(np.asarray(m.V[i],float))]
    o=sum(len(a) for a in m.lowV[:s0[1]]); L=[f(np.asarray(v,float)) for a in m.lowV[s0[1]:] for v in a]; m.lowb[o:]=[parts.sk.idx[b] for b in L]
mark=lambda m:(len(m.vb),len(m.lowV))
def near(*names):
    """bone whose joint is closest"""
    P=np.array([J[n] for n in names]); return lambda v:names[int(np.argmin(((P-v)**2).sum(1)))]
def along(names,ax,s=1):
    """bone chain: the last joint passed along the direction ax"""
    d=nrm(ax); T=[J[n]@d for n in names]; return lambda v:names[max([0]+[i for i,t in enumerate(T) if v@d>=t-.01])]
def cuff(m,A,E,t0,t1,w,d,bone,mat=HULL,n=8,**k): m.tube(A,E,[(t0,w*.80,d*.80),(t0+(t1-t0)*.3,w,d),(t0+(t1-t0)*.7,w*.97,d*.97),(t1,w*.78,d*.78)],bone,mat,n,2.5,caps=(DARK,DARK),**k)
def cape(m,rows,a0,a1,mat,bone,rag=.0,k=10,sq=.7,rim=ORNG,front=(0,-.3,1),freq=3.5,th=.014,mats=None):
    """rows: (z, radius, y); open cloth around the back, a0..a1 in degrees (90 = back)"""
    m.sheet([[A3(np.cos(t)*R*1.05,y+np.sin(t)*R*sq,z-(rag*abs(np.sin(freq*t+.4)) if i==len(rows)-1 else 0)) for t in np.radians(np.linspace(a0,a1,k))] for i,(z,R,y) in enumerate(rows)],bone,mat,th,away=front,rim=rim,back=True,mats=mats)
def robe(m,rows,mat,bone,n=14,rag=0,freq=3.5,fold=.06,sq=.86,caps=(None,DARK),mats=None):
    """closed bell. rows from top to bottom: (z, radius, y)"""
    R=[]
    for i,(z,r,y) in enumerate(rows):
        t=(np.arange(n)+.5)*2*np.pi/n; f=1+fold*(i/len(rows))*np.sin(5*t+.7); R.append(np.c_[np.cos(t)*r*f,y+np.sin(t)*r*f*sq,(z+rag*np.sin(freq*2*t) if i==len(rows)-1 else np.full(n,z))])
    m.shell(R,bone,mats or mat,caps,crease=60)
def tabard(m,z0,L,w,y,bone,mat=TEAM,lean=.0,trim=ORNG,s=-1,wb=1.25):
    """player-colour cloth with a metal border and a sign"""
    Z=nrm(A3(0,-s*lean,1)); O=A3(0,y,z0); n=A3(0,s,0)
    m.plate([(-w,0),(w,0),(w*wb,-L*.72),(0,-L),(-w*wb,-L*.72)],O,(1,0,0),Z,n,bone,trim,.018,det=None,s1=1.); m.plate([(-w*.80,-.0),(w*.80,-.0),(w*wb*.80,-L*.69),(0,-L*.92),(-w*wb*.80,-L*.69)],O+n*.016,(1,0,0),Z,n,bone,mat,.012,det=None,s1=1.)
def hand_s(m,sc,mat=DARK,plate=HULL,claw=None):
    hand_r(m,sc,mat,plate)
    if claw:
        for o in(0,-.044): f,L=seg('index_1_r','index_2_r'); d=f[3]; A=J['index_2_r']+f[0]*0+f[1]*(-.018*sc+o*sc); m.tube(A,A+d*.15*sc,[(0,.022*sc,.022*sc),(1,.002,.002)],'index_2_r',claw,5)
# ---------------------------------------------------------------- output and preview
def save(name,ref,c,r,size=1024,bk=None):
    raw=fig_chunks(PU+f'figure_{ref}.drs')['skel']; d=f'{PD}/{name}'; os.makedirs(d,exist_ok=True); figs(d,f'figure_{name}',c,r,parts.sk,raw,size,bk=bk or dict(ao=.16,bev=.007,ns=12,spp=28))
def weapon(name,wname,m,size=512):
    if os.environ.get('DRAFT'): size=256
    d=f'{PD}/{name}'; static(d,wname,wname,m,size)
def start(ref): raw=fig_chunks(PU+f'figure_{ref}.drs')['skel']; use(raw); return BP(),BP()
class U2(UM):
    """UM with several glow colours"""
    def __init__(s,d,fig,weapons=(),glow=((150,46,255),),team=(.05,.16,.80)):
        UM.__init__(s,d,fig,weapons,glow[0],team)
        for k in s.fig+[a for a,_ in s.att]:
            c,p=k['tex'][0][1],k['tex'][1][1]; a=np.array(Image.open(f'{d}/{c}.dds').convert('RGBA')).astype(float); gl=np.zeros(a.shape[:2],bool)
            for g_ in glow: gl|=np.abs(a[...,:3]-np.array(g_)).max(2)<22
            t=s.tx[c].copy(); t[...,3]=gl*255; s.tx[c]=np.ascontiguousarray(t); s.gx[c]=np.ascontiguousarray(np.dstack([np.where(gl[...,None],a[...,:3],0),np.full(gl.shape,255)]).astype('u1'))
