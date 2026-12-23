"""Realm base buildings (HQ, tower, working buildings): one shared 4x4 atlas, builder class, writers for buildings and animated addons."""
from titan_concepts import *; import dwarf_kit as DK, magma; from magma import write_building,locators,decal,lowseg,drsc,idx,struct,dds_tools,NODE,mesh_bytes,mesh_parse; from skaw import write_ska,order_of
WHITE,DARK,BLUE,GOLD,CYAN,FLOOR,VENT,WIN,YEL,STEEL,HAZ,HOT,ROCK,LEAF,GLASS,PURP=range(16); T=512; BD=OUT+'/base'; os.makedirs(BD,exist_ok=True); magma.BD=BD; BT='building_realm_mechbase'; OB='/home/claude/ob/'; OO,OC,OS=[os.environ.get(e,OB+d)+'/building_realm_' for e,d in(('SF2_REALM_ORIG2','orig'),('SF2_REALM_CUR2','cur'),('SF2_REALM_SKA','ska'))]
def atlas_base():
    C=np.zeros((4*T,4*T,3)); E=np.zeros((4*T,4*T)); r=np.random.default_rng(31); y,x=np.mgrid[0:T,0:T]
    def put(k,im,e=0): s=(slice((k//4)*T,(k//4+1)*T),slice((k%4)*T,(k%4+1)*T)); C[s]=np.clip(im,0,255); E[s]=e
    def g(st,k): c,e=DK.at(st); s=(slice((k//4)*T,(k//4+1)*T),slice((k%4)*T,(k%4+1)*T)); return c[s][...,:3].astype(float)
    n=lambda a,b=0:(noise(r,T,6)*a+noise(r,T,70)*b)[...,None]
    def plates(col,seed,lines=(30,34,40),rust=None):
        """irregular armour panels with seams, bolts, streaks"""
        q=np.random.default_rng(seed); im=np.ones((T,T,3))*np.array(col,float); R=[(0,0,T,T)]
        for _ in range(9):
            R.sort(key=lambda a:-(a[2]-a[0])*(a[3]-a[1])); a=R.pop(0); w,h=a[2]-a[0],a[3]-a[1]; t=q.uniform(.35,.65)
            if w>h: m=int(a[0]+w*t); R+=[(a[0],a[1],m,a[3]),(m,a[1],a[2],a[3])]
            else: m=int(a[1]+h*t); R+=[(a[0],a[1],a[2],m),(a[0],m,a[2],a[3])]
        for a in R: im[a[1]:a[3],a[0]:a[2]]*=q.uniform(.90,1.07)
        p=Image.fromarray(np.clip(im,0,255).astype('u1')); d=ImageDraw.Draw(p); hi=tuple(int(min(255,v*1.22)) for v in col)
        for a in R:
            d.rectangle([a[0]+2,a[1]+2,a[2]-3,a[3]-3],outline=lines,width=4); d.line([a[0]+8,a[1]+8,a[2]-10,a[1]+8],fill=hi,width=2)
            if min(a[2]-a[0],a[3]-a[1])>70: [d.ellipse([u-5,v-5,u+5,v+5],fill=hi,outline=lines,width=2) for u in(a[0]+20,a[2]-20) for v in(a[1]+20,a[3]-20)]
        im=np.asarray(p).astype(float); st=noise(r,T,90); st=np.asarray(Image.fromarray(((st[:12]+.5)*255).clip(0,255).astype('u1')).resize((T,T),Image.BICUBIC)).astype(float)/255-.5; im*=(1+st*.16)[...,None]
        if rust: w=np.clip(noise(r,T,9)+noise(r,T,40)*.7-.22,0,1)*2.2; im=im*(1-w[...,None])+np.array(rust,float)*w[...,None]
        return im+n(16,14)
    put(WHITE,plates((166,173,184),3)); put(DARK,plates((50,54,62),5,(24,26,30))); put(BLUE,plates((36,86,206),7,(14,34,92))); put(GOLD,g('H',TRIM)); put(YEL,plates((214,152,34),9,(60,42,16),(96,64,40))); put(STEEL,plates((124,130,138),11,(52,56,62),(104,78,58)))
    V=y/(T-1.); put(CYAN,np.dstack([np.interp(V,[0,.45,1],a) for a in((30,90,240),(96,206,253),(220,255,255))]),1)
    f=np.ones((T,T,3))*np.array((62,67,76.)); gx=((x%128<5)|(y%128<5)); f+=n(16,20); f[gx]*=.55; l=((np.abs(x-T//2)<9)|(np.abs(y-T//2)<9)); f[l]=(70,190,240); d_=(x+y)%22<3; f[d_&~l]*=1.12; put(FLOOR,f,l*1.)
    v=(y%64<34); f=np.where(v[...,None],np.array((22,24,28.)),np.array((104,110,120.)))+n(10,12); fr=(x<26)|(x>T-27)|(y<26)|(y>T-27); f[fr]=(120,126,136); put(VENT,f)
    f=np.ones((T,T,3))*np.array((34,38,46.)); e=np.zeros((T,T)); q=np.random.default_rng(4)
    for i in range(4):
        for j in range(3):
            a,b=int((i+.14)*T/4),int((j+.18)*T/3); w,h=int(T/4*.72),int(T/3*.62); on=q.random()<.72; f[b:b+h,a:a+w]=(104,214,255) if on else (52,84,112); f[b:b+h,a:a+w]*=(1.05-.35*(np.mgrid[0:h,0:w][0]/h))[...,None]; e[b:b+h,a:a+w]=on
    put(WIN,f+n(8),e); s=(((x+y)//(T//6))%2)[...,None]; put(HAZ,np.where(s,np.array([226,164,30.]),np.array([34,34,38.]))+n(26,22)); h=np.clip(.52+noise(r,T,4)*.7+noise(r,T,11)*.55+noise(r,T,30)*.25,0,1); rd_=np.clip(np.abs(noise(r,T,7)+noise(r,T,18)*.45)/.055,0,1); im=np.dstack([np.interp(h,[0,.35,.7,1],q) for q in((214,250,255,255),(48,104,170,232),(4,10,34,130))]); im*=(.45+.55*rd_)[...,None]; put(HOT,im,1)   # flowing metal; dark islands looked like fur in the game
    
    a=np.clip(.5+noise(r,T,5)*.8+noise(r,T,16)*.8+noise(r,T,60)*.6,0,1); put(ROCK,np.array((96,90,84.))*(.55+.9*a[...,None])+n(0,26))
    f=np.ones((T,T,3))*np.array((30,52,24.)); p=Image.fromarray(f.astype('u1')); d=ImageDraw.Draw(p)
    for _ in range(900): u,w=q.uniform(0,T,2); k=q.uniform(8,26); t=q.uniform(0,6.28); c=(int(q.uniform(40,120)),int(q.uniform(120,214)),int(q.uniform(30,70))); d.polygon([(u,w),(u+np.cos(t+.5)*k*.5,w+np.sin(t+.5)*k*.5),(u+np.cos(t)*k,w+np.sin(t)*k),(u+np.cos(t-.5)*k*.5,w+np.sin(t-.5)*k*.5)],fill=c)
    put(LEAF,np.asarray(p).astype(float)); f=np.asarray(Image.fromarray(np.asarray(p)).filter(ImageFilter.GaussianBlur(9))).astype(float)*.55+np.array((58,112,116.))*.75; f*=(1+.45*np.clip(1-np.abs(((x*.7+y)%300)/300-.3)*7,0,1))[...,None]; m=(x%128<9)|(y%170<9); f[m]=(196,204,210); put(GLASS,f)
    b=np.clip(.5+noise(r,T,5)*1.1+noise(r,T,14)*.6,0,1); f=np.dstack([np.interp(b,[0,.5,1],a) for a in((74,176,250),(10,60,190),(150,236,255))]); p=Image.fromarray(np.clip(f,0,255).astype('u1')); d=ImageDraw.Draw(p); [d.ellipse([u-k,w-k,u+k,w+k],outline=(250,214,255),width=2) for u,w,k in np.c_[q.uniform(0,T,(60,2)),q.uniform(4,20,60)]]; put(PURP,np.asarray(p).astype(float),1)
    return np.ascontiguousarray(np.dstack([C,(E>.55)*255]).astype('u1')),np.ascontiguousarray(np.dstack([C*E[...,None],np.where(E>.04,255,0)]).astype('u1'))
DK._A['B']=atlas_base()
def textures():
    c=DK._A['B'][0]; sp=np.zeros((4*T,4*T,3))
    for k,v in {WHITE:30,DARK:24,BLUE:28,GOLD:44,CYAN:10,FLOOR:26,VENT:28,WIN:24,YEL:22,STEEL:34,HAZ:26,HOT:8,ROCK:16,LEAF:12,GLASS:16,PURP:10}.items(): sp[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T]=v
    sp[c[...,3]>0]=10; f=lambda a,s:Image.fromarray(np.clip(a,0,255).astype('u1')).resize(s,Image.BOX); dds_tools.write_dds(f(c[...,:3],(2048,2048)),f'{BD}/{BT}_col.dds','DXT1'); dds_tools.write_dds(f(sp,(1024,1024)),f'{BD}/{BT}_spec.dds','DXT1')
class B(K):
    """buildings: 4 atlas rows; windows and vents are stretched over the whole face"""
    def __init__(s,sc=2.0,J=None): super().__init__(J,sc)
    def face(s,P,uv,m,c,b):
        i=len(s.UV); super().face(P,uv,m,c,b); r=m//4; s.UV[i:]=[((m%4+.02+.96*(u*4-m%4-.03)/.94)/4,(r+.02+.96*(v*2-r-.03)/.94)/4) for u,v in s.UV[i:]]
    def f(s,P,m,c,uv=None):
        if uv is None and m in(WIN,VENT,PURP,HOT) and len(P)>2:
            P=[np.asarray(p,float) for p in P]; n=np.cross(P[1]-P[0],P[2]-P[0]); L=np.linalg.norm(n)
            if L<1e-10: return
            n/=L; a=np.cross(UP,n); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-3 else A3(1,0,0); b=np.cross(n,a); q=np.array([[p@a,-(p@b)] for p in P]); w=q.max(0)-q.min(0); k=np.minimum(1,np.maximum(w/(s.sc*.8),(.25,.33))) if m==WIN else np.minimum(1,w/s.sc*1.2) if m in(PURP,HOT) else (1,1); q=(q-q.min(0))/(w+1e-9)
            if m==WIN: k=(np.ceil(k[0]*4)/4,np.ceil(k[1]*3)/3)
            uv=[tuple(x*k) for x in q]
        super().f(P,m,c,uv)
    # --- parts
    def bx(s,x0,x1,y0,y1,z0,z1,m,s1=1.,top=None): s.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,FZ(),m,s1,top)
    def tank(s,x,y,z,r,h,m,band=GOLD,cap=None,n=10,dome=.35): s.loft((x,y,z),(x,y,z+h),[(0,r),(1,r)],m,n,caps=(None,None)); s.loft((x,y,z+h),(x,y,z+h+r*dome*2),[(0,r*1.02),(.55,r*.78),(1,r*.25)],cap or m,n); [s.loft((x,y,z+h*q),(x,y,z+h*q+.12),[(0,r*1.06),(1,r*1.06)],band,n) for q in(.12,.80)]
    def pipe(s,P,r,m=STEEL,n=6):
        for a,b in zip(P,P[1:]): s.cyl(a,b,r,m,None,n)
        for p in P[1:-1]: s.rock(p,(r*1.25,)*3,m,1,0)
    def chim(s,x,y,z,h,r,m=DARK,hot=True): s.loft((x,y,z),(x,y,z+h),[(0,r*1.2),(.12,r),(1,r*.88)],m,8); [s.loft((x,y,z+h*q),(x,y,z+h*q+.16),[(0,r*1.1),(1,r*1.08)],HAZ if q>.8 else STEEL,8) for q in(.45,.86)]; s.loft((x,y,z+h),(x,y,z+h+.10),[(0,r*1.05),(1,r*1.0)],STEEL,8,caps=(None,HOT if hot else DARK))
    def lamp(s,x,y,h=1.0,m=CYAN): s.loft((x,y,0),(x,y,h),[(0,.13),(.1,.06),(1,.05)],DARK,5); s.loft((x,y,h-.04),(x,y,h+.20),[(0,.10),(.5,.14),(1,.05)],m,6)
    def rail(s,P,h=.45,m=HAZ):
        for a,b in zip(P,P[1:]): a,b=A3(*a),A3(*b); d=n_(b-a); s.box((0,0,0),(np.linalg.norm(b-a),.07,.10),m,((a+b)/2+UP*h,d,np.cross(UP,d),UP)); [s.cyl(p,p+UP*h,.04,DARK,None,4) for p in(a,b)]
    def door(s,x,y,z,w,h,m=CYAN,fr=GOLD,bars=0):
        o=(A3(x,y,z),A3(1,0,0),UP,A3(0,-1,0)); c=.22*w; P=lambda a,b:[(-a,0),(a,0),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c)]; s.prism(P(w*.62,h*1.12),-.05,.10,o,fr); s.prism(P(w*.5,h),.08,.13,o,m); [s.prism([(-w*.5,h*q),(w*.5,h*q),(w*.5,h*q+.06),(-w*.5,h*q+.06)],.10,.17,o,DARK) for q in np.linspace(.25,.75,bars)] if bars else None
def turnY(m,ang): return magma.turned(m,ang)
def build(m,name,loc={},add=(),tex=BT,src=None): write_building(m,name,out=f'{BD}/building_realm_{name}.drs',loc=loc,add=add,src=src or OO+name+'.drs',tex=tex)
G=lambda x,y,z:(x,z,y)                                                                       # design -> game
def addon(name,ska,make,pivots,tracks,N=65,sc=2.0):
    """animated addon on the original joints. pivots: joint -> design point, make(m): set m.b to a joint name; tracks: joint -> f(t in 0..1) = (design offset, axis (design), degrees)"""
    p=drsc.parse(rd(OO+name+'.drs')); raw=bytearray(p['payload'][idx(NODE['skel'],p)]); s0=Skel(bytes(raw))
    for i,n in enumerate(s0.name):
        q=A3(*pivots.get(n,(0,0,0)))[[0,2,1]]
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),-q)): struct.pack_into('<3f',raw,12+64*i+16*r,*v)
    sk=Skel(bytes(raw)); m=B(sc,{n:sk.bind[i][3,[0,2,1]] for n,i in sk.idx.items()}); make(m)
    for b in sorted(set(m.B)): V=np.array([v for v,x in zip(m.V,m.B) if x==b]); c=V.mean(0); lowseg(m,A3(c[0],c[1],V[:,2].min()),A3(c[0],c[1],V[:,2].max()+.01),.3,b)
    a=m.arrays(sk.idx); u=np.unique(a['b']); a['lb']=np.zeros((len(a['V']),4),int); a['lb'][:,0]=np.searchsorted(u,a['b']); a['lw']=np.tile([255,0,0,0],(len(a['V']),1)); pl=dict(p['payload']); mi=idx(NODE['mesh'],p); pl[mi]=mesh_bytes(mesh_parse(pl[mi]),[a],BT+'_col',BT+'_spec'); pl[idx(NODE['skel'],p)]=bytes(raw)
    pl[idx(NODE['join'],p)]=struct.pack('<ii',1,1)+struct.pack('<i',len(u))+u.astype('<i2').tobytes(); LV,LF,LB=a['lowV'],a['lowF'],a['lowb']; pl[idx(NODE['geom'],p)]=struct.pack('<ii',1,LF.size)+LF.astype('<u2').tobytes()+struct.pack('<i',len(LV))+np.c_[LV,np.zeros(len(LV))].astype('<f4').tobytes(); w=np.zeros((len(LV),8),'<u4'); w[:,0]=struct.unpack('<I',struct.pack('<f',1))[0]; w[:,4]=LB; pl[idx(NODE['skin'],p)]=struct.pack('<ii',1,len(LV))+w.tobytes()
    open(f'{BD}/building_realm_{name}.drs','wb').write(drsc.build(p,pl)); from scipy.spatial.transform import Rotation as Ro
    o=rd(OS+ska+'.ska'); od=order_of(o); dur=Anim(o).dur; ts=np.linspace(0,.9995,N); tr={}
    for i,n in enumerate(sk.name):
        h=sk.hash[i]; b0=sk.local[i][3,:3]; f=tracks.get(n)
        if not f: tr[(h,0)]=(np.zeros(1),np.r_[b0,1][None]); tr[(h,1)]=(np.zeros(1),np.array([[0,0,0,1.]])); continue
        Q=[f(t) for t in ts]; P=np.array([np.r_[b0+A3(*q[0])[[0,2,1]],1] for q in Q]); R=np.array([Ro.from_rotvec(np.radians(q[2])*n_(A3(*q[1])[[0,2,1]])).as_quat() for q in Q])
        for j in range(1,N):
            if R[j]@R[j-1]<0: R[j]*=-1
        for ty,v in((0,P),(1,R)): tr[(h,ty)]=(np.zeros(1),v[:1]) if np.abs(v-v[0]).max()<1e-6 else (ts,v,np.gradient(v,ts,axis=0,edge_order=2))
    assert set(od)==set(tr); write_ska(f'{BD}/building_realm_{ska}.ska',od,tr,dur,1); print(name,'addon tris',len(a['F']),'dur',round(dur,2),'joints',list(tracks))
