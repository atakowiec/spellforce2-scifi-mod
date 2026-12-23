"""Building kit of the military elves and dwarves: rounded armour from mil.MP, movable frames, panel lines in world space, one baked texture per building.
Design coords: x, y (= game z), z up; front = -y."""
import makeunit; makeunit.HALF=True
from mil import *; import mil,contextlib,cairocffi as cairo
sys.path.insert(0,os.path.join(HERE,'..','lib')); import drsc,nativemesh,dds_tools,struct
B='pelvis'; CONC,HOT=7,8; UP=A3(0,0,1); D=OUT+'/milb'; os.makedirs(D,exist_ok=True)
REF=os.environ.get('SF2_TOWER_REF',os.path.join(HERE,'..','reference','building_realm_tower_main.drs')); NOW=os.environ.get('SF2_REALM_NOW','')+'/building_realm_'
SIZE=int(os.environ.get('SZ','2048')); tex.BK.update(ao=1.1,bev=.035,ns=1.5,spp=int(os.environ.get('SPP','20')))
def elf(): pal(hull=(84,124,126),dark=(34,41,47),glow=(130,255,224),orng=(158,136,86),steel=(126,134,140),acc=(46,78,86),team=(36,84,196),sp=(32,34,46,58,20)); tex.PAL[CONC]=((92,100,104),16); tex.PAL[HOT]=((255,120,226),10); tex.GLOWS[:]=[GLOW,HOT]
def dwarf(): pal(hull=(118,114,111),dark=(42,40,40),glow=(255,146,42),orng=(208,150,36),steel=(148,146,144),acc=(126,64,38),team=(36,84,196),sp=(36,32,38,60,28)); tex.PAL[CONC]=((98,92,86),14); tex.PAL[HOT]=((255,214,120),10); tex.GLOWS[:]=[GLOW,HOT]
def rz(a): t=np.radians(a); return np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1.]])     # row vectors: 45 turns the front (0,-1) to (-,-)
PAN={}                                                                                              # material -> (panel height, panel length)
def panels(k,P,S,c):
    """plate lines and rivets on big faces, in metres, continuous over neighbouring triangles"""
    V=k['V']
    for f in np.where(np.isin(k['m'],tex.GLOWS))[0]:                                                # crystals: every facet its own tone, bright edges
        a,b,d=V[k['F'][f]]
        if np.linalg.norm(np.cross(b-a,d-a))<.10: continue
        n=k['N'][k['F'][f][0]]; g=(int(abs(n@[13.7,7.3,5.1])*10)%5)/4 if k['isl'][f]%4==2 else 1; col=np.array(tex.PAL[k['m'][f]][0])/255; c.save(); c.move_to(*P[f][0]); c.line_to(*P[f][1]); c.line_to(*P[f][2]); c.close_path(); c.set_source_rgb(*(col*(.72+.28*g))); c.set_line_width(2); c.fill_preserve(); c.clip()
        if k['isl'][f]%4<2: c.restore(); continue
        for i in range(3): c.move_to(*P[f][i]); c.line_to(*P[f][(i+1)%3]); c.set_source_rgba(*np.minimum(col*.5+.55,1),.8 if i!=1 else .0); c.set_line_width(7); c.stroke()
        c.restore()
    for f,t in enumerate(k['F']):
        q=PAN.get(k['m'][f])
        if not q: continue
        a,b,d=V[t]; n=np.cross(b-a,d-a); A=np.linalg.norm(n)/2
        if A<.10: continue
        n=n/(2*A)
        if abs(n[2])>.8: u,v=A3(1,0,0),A3(0,1,0)
        else: u=nrm(np.cross(UP,n)); u=u if (u[0],u[1])>(0,-1) else -u; v=nrm(np.cross(n,u)); v=v if v[2]>0 else -v
        X=np.array([[x@u,x@v] for x in(a,b,d)]); M=np.linalg.solve(np.c_[X,np.ones(3)],P[f]); at=lambda s_,t_:np.array([s_,t_,1.])@M; h,w=q; hull=np.array(tex.PAL[k['m'][f]][0])/255
        c.save(); c.move_to(*P[f][0]); c.line_to(*P[f][1]); c.line_to(*P[f][2]); c.close_path(); c.clip(); lo,hi=X.min(0),X.max(0)
        for r in range(int(np.floor(lo[1]/h)),int(np.ceil(hi[1]/h))+1):
            z=r*h; seg_=[((lo[0]-.1,z),(hi[0]+.1,z))]; of=(r%2)*w/2+((r*7)%3)*w*.12
            for i in range(int(np.floor((lo[0]-of)/w)),int(np.ceil((hi[0]-of)/w))+1):
                x=of+i*w; seg_.append(((x,z),(x,z+h)))
                g=((i*37+r*53+f*0)%7-3)*.018; Q=[at(x,z),at(x+w,z),at(x+w,z+h),at(x,z+h)]; c.move_to(*Q[0]); [c.line_to(*e) for e in Q[1:]]; c.close_path(); c.set_source_rgba(*((1,1,1) if g>0 else (0,0,0)),abs(g)*1.1); c.fill()
                if k['m'][f]!=CONC:
                    for sx in(.09,-.09):
                        e=at(x+sx,z+.09); c.arc(*e,2.6,0,7); c.set_source_rgba(*hull*.45,.8); c.fill()
            for p0,p1 in seg_:
                p0,p1=at(*p0),at(*p1); c.move_to(*p0); c.line_to(*p1); c.set_source_rgba(*np.minimum(hull*1.3,1),.40); c.set_line_width(5.); c.stroke_preserve(); c.set_source_rgba(*hull*.42,.85); c.set_line_width(2.4); c.stroke()
        c.restore()
tex.HOOK[:]=[panels]
class BP(MP):
    @contextlib.contextmanager
    def at(s,x=0,y=0,z=0,a=0,k=1.,mir=False,M=None):
        """everything drawn inside is scaled, mirrored in x, turned (45 = front to -x,-y) and moved. Frames nest"""
        v,l,c=len(s.V),len(s.lowV),len(s.caps); yield s
        R=rz(a) if M is None else np.asarray(M,float); X=np.diag([-1. if mir else 1.,1,1]); T=A3(x,y,z)
        for i in range(v,len(s.V)): s.V[i]=np.asarray(s.V[i])*k@X@R+T; s.N[i]=np.asarray(s.N[i])@X@R
        for i in range(l,len(s.lowV)): s.lowV[i]=np.asarray(s.lowV[i])*k@X@R+T
        for q in s.caps[c:]:
            for w in('c0','c1'):
                if q[w][2] is not None: q[w]=(*q[w][:2],np.asarray(q[w][2])@X@R)
    def both(s,f):
        with s.at(): f()
        with s.at(mir=True): f()
    def around(s,n,f,a0=0):
        for i in range(n):
            with s.at(a=a0+360/n*i): f(i)
    def stack(s,poly,zs,mat=HULL,crease=28,caps=(None,None),**k):
        """prismoid: polygon rings. zs: (z, inset, dx, dy) or (z, inset, dx, dy, sx, sy)"""
        R=[]
        for q in zs:
            z,i,dx,dy=(*q,0,0,0)[:4]; P=inset(np.asarray(poly,float),i) if i>0 else outset(poly,-i) if i<0 else np.asarray(poly,float)
            if len(q)>4: P=P*np.array(q[4:6])
            R.append(np.c_[P+[dx,dy],np.full(len(P),z)])
        s.shell(R,B,mat,caps,crease=crease,**k)
    def slab(s,poly,z0,z1,mat=HULL,ins=0,cap=None,**k): s.stack(poly,[(z0,0),(z1,ins)],mat,caps=(None,mat if cap is None else cap),**k)
    def arm(s,pts,w,d,mat=HULL,n=8,p=3.,side=(1,0,0),caps=None,**k):
        """curved tapering limb along points; side: direction of the width"""
        P=[np.asarray(q,float) for q in pts]; R=[]; m=len(P); W=np.broadcast_to(w,(m,)) if np.ndim(w)==0 else w; H=np.broadcast_to(d,(m,)) if np.ndim(d)==0 else d
        for i,q in enumerate(P):
            Z=nrm(P[min(i+1,m-1)]-P[max(i-1,0)]); X=nrm(np.asarray(side,float)-Z*(np.asarray(side,float)@Z)); Y=np.cross(Z,X); o=oval(W[i],H[i],n,p); R.append(q+o[:,:1]*X+o[:,1:]*Y)
        c=mat if not isinstance(mat,(list,tuple)) else None; s.shell(R,B,mat,(c if c is not None else mat[0],c if c is not None else mat[-1]) if caps is None else caps,**k)
    def ring(s,c,ax,R,r,h,mat=ORNG,n=20,r2=None):
        """flat ring (annulus) of width r, height h around axis ax"""
        c=np.asarray(c,float); Z=nrm(ax); X=nrm(np.cross([0,1.,0] if abs(Z[1])<.9 else [1.,0,0],Z)); Y=np.cross(Z,X); t=np.arange(n)*2*np.pi/n; C=np.cos(t)[:,None]*X+np.sin(t)[:,None]*Y; pr=[(R-r,-h/2),(R+r,-h/2),(R+r,h/2),(R-r,h/2)]
        Q={}
        for i in range(4):
            (a,b),(e,f)=pr[i],pr[(i+1)%4]
            for j in range(n): q=(j+1)%n; Q[(i,j)]=(c+C[j]*a+Z*b,c+C[q]*a+Z*b,c+C[j]*e+Z*f,c+C[q]*e+Z*f)
        cen=lambda j:c+(C[j]+C[(j+1)%n])/2*R; (a,b,d,e)=Q[(1,0)]; 
        if (np.cross(b-a,e-a))@(a-cen(0))<0: Q={k:(v[1],v[0],v[3],v[2]) for k,v in Q.items()}
        p=s.ni; s.ni+=1; s._emit(Q,(lambda k:mat[k[0]]) if isinstance(mat,(list,tuple)) else (lambda k:mat),2,40,B,p)
        s._low([c+C[::max(1,n//5)][:5]*R-Z*h/2,c+C[::max(1,n//5)][:5]*R+Z*h/2],B)
    def lid(s,x,y,z,r,mat,h=.03,n=12): s.vert([(z-h,r,r,y),(z,r*.98,r*.98,y)],B,mat,x=x,n=n,p=2.,caps=(None,mat))
    def bx(s,c,sz,mat=HULL,ch=.0,a=0,det=None,top=1.):
        w,d,h=sz; q=min(w,d)*.5; ch=min(ch,q*.9); P=[(-w/2+ch,-d/2),(w/2-ch,-d/2),(w/2,-d/2+ch),(w/2,d/2-ch),(w/2-ch,d/2),(-w/2+ch,d/2),(-w/2,d/2-ch),(-w/2,-d/2+ch)] if ch else [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
        R=rz(a); fr=(np.asarray(c,float),R[0],R[1],UP); s.prism(P,-h/2,h/2,fr,B,mat,0.,det=det,scale1=top)
    def panel(s,poly,y,mat=HULL,th=.06,det='panel',x=0,z=0,lean=0,s1=.94):
        """plate on a front wall at depth y, poly in (x,z). lean: degrees backwards"""
        t=np.radians(lean); s.plate([(a,b) for a,b in poly],(x,y,z),(1,0,0),(0,np.sin(t),np.cos(t)),(0,-np.cos(t),np.sin(t)),B,mat,th,0.,det,s1)
def outset(P,c):
    P=np.asarray(P,float); A=np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); s=1 if A>0 else -1; out=[]
    for i in range(len(P)):
        a,b,d=P[i-1],P[i],P[(i+1)%len(P)]; e1,e2=nrm(b-a),nrm(d-b); n1,n2=s*np.array([e1[1],-e1[0]]),s*np.array([e2[1],-e2[0]]); m=n1+n2; out.append(b+m*(2*c/max(m@m,.35)))
    return np.array(out)
def ng(r,n=8,ph=.5,sy=1.): t=(np.arange(n)+ph)*2*np.pi/n; return np.c_[np.cos(t)*r,np.sin(t)*r*sy]
def rc(w,d,c): return np.array([(-w+c,-d),(w-c,-d),(w,-d+c),(w,d-c),(w-c,d),(-w+c,d),(-w,d-c),(-w,-d+c)],float)
idx=lambda g,p:[i for i,x in enumerate(p['infos']) if x['magic']==g][0]
def write(m,name,tx,turn=0,ox=0,oy=0,loc={},src=None,size=None,occ=None):
    """bake, paint, put the mesh in the container of the installed file. loc: {(type,n):(x,y,z)} design coords (before the turn)"""
    size=size or SIZE; C=fin(m); print(name,'design tris',len(C['F'])); G=dict(V=np.array([[-12,-12,0],[12,-12,0],[12,12,0],[-12,12,0.]]),F=np.array([[0,1,2],[0,2,3]]))
    if occ: G=dict(V=np.r_[G['V'],occ['V']],F=np.r_[G['F'],occ['F']+4])
    uv=bakeset(C,size,tx,G); q=conv(dict(split(C,uv),lowV=C['lowV'],lowF=C['lowF'],lowb=C['lowb'])); R=rz(turn)[:,[0,2,1]][[0,1,2]]; T=A3(ox,0,oy)
    g2=lambda P:(np.asarray(P,float)[:,[0,2,1]]@rz(turn))[:,[0,2,1]]
    V=np.c_[g2(q['V'])+T,g2(q['N']),q['UV']].astype('<f4'); F=np.array(q['F']); a,b,d=V[F[:,0],:3],V[F[:,1],:3],V[F[:,2],:3]; bad=(np.cross(b-a,d-a)*V[F,3:6].mean(1)).sum(1)<0; F[bad]=F[bad][:,::-1]; assert len(V)<65535 and np.isfinite(V).all()
    tw=drsc.parse(rd(REF)); tm=tw['payload'][idx(-1900395636,tw)]; s=nativemesh.split_mesh(tm,36); mn,mx=V[:,:3].min(0),V[:,:3].max(0); bb=struct.pack('<6f',*mn,*mx); t=lambda i,n:struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    mf=struct.pack('<iii',1314189598,0,1)+bb+struct.pack('<ii',len(V),len(F))+F.astype('<u2').tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+tm[s['mat_start']:s['tex_start']]+struct.pack('<i',2)+t(1684432499,tx+'_col')+t(1936745324,tx+'_spec')+tm[s['tex_end']:]
    p=drsc.parse(rd(src or f'{NOW}{name}.drs')); pl=dict(p['payload']); pl[idx(-1900395636,p)]=mf; gb=bytearray(tw['payload'][idx(100449016,tw)]); ob=bytearray(tw['payload'][idx(-933519637,tw)]); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv): x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>.1 else max(0,mn[1]),mx[2] if z>0 else mn[2],w)
    c,hh=(mn+mx)/2,(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-hh[2],hh[0],0,0,0,-hh[1],0,*c); pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    if loc:
        li=idx(-196433635,p); lb=bytearray(pl[li]); seen={}; hit=set()
        for i in range(struct.unpack_from('<i',lb,8)[0]):
            k=struct.unpack_from('<i',lb,60+52*i)[0]; j=seen.get(k,0); seen[k]=j+1
            if (k,j) in loc: l=A3(*loc[(k,j)])@rz(turn); struct.pack_into('<3f',lb,48+52*i,l[0]+ox,l[2],l[1]+oy); hit.add((k,j))
        assert hit==set(loc),(hit,loc); pl[li]=bytes(lb)
    open(f'{D}/building_realm_{name}.drs','wb').write(drsc.build(p,pl)); textures(tx,size); print(name,'tris',len(F),'verts',len(V),'box',mn.round(2),mx.round(2)); return V,F
def textures(tx,size):
    im=Image.open(f'{WORK}/{tx}_col.png').convert('RGB'); a=np.array(im).astype(int); dds_tools.write_dds(im,f'{D}/{tx}_col.dds','DXT1'); s=np.array(Image.open(f'{WORK}/{tx}_spec.png').convert('RGB')).astype(float); s=np.clip(s*.8,0,58)
    for g_ in tex.GLOWS: s[np.abs(a-np.array(tex.PAL[g_][0])).max(2)<14]=20
    dds_tools.write_dds(Image.fromarray(s.astype('u1')).resize((size//2,size//2),Image.BOX),f'{D}/{tx}_spec.dds','DXT1')
# ---------------------------------------------------------------- ground decals
def decal(name,tx,k=1.):
    """other texture; k: scale of the quad, so that the pad shows around the wider plinths"""
    p=drsc.parse(rd(f'{NOW}{name}.drs')); mi=idx(-1900395636,p); mf=p['payload'][mi]; st=mf.index(b'\x02\x00\x00\x00sffd')+4; o=st; tb=b''
    for n in(tx+'_col','building_realm_future_decal_spec'): i,L=struct.unpack_from('<ii',mf,o); o+=8+L+4; tb+=struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    mf=mf[:st]+tb+mf[o:]; V=load_static(f'{NOW}{name}.drs')[0]['V'].astype('<f4')
    if k!=1:
        for v in V: a=v.tobytes(); assert mf.count(a)>=1,name; mf=mf.replace(a,(v*np.array([k,1,k],'f4')).astype('<f4').tobytes())
        bb=np.r_[V.min(0),V.max(0)]; mf=bytearray(mf); n=0
        for o in range(0,len(mf)-23): 
            q=np.frombuffer(bytes(mf[o:o+24]),'<f4')
            if np.isfinite(q).all() and np.abs(q-bb).max()<.05: mf[o:o+24]=(bb*np.array([k,1,k]*2)).astype('<f4').tobytes(); n+=1
        print(name,'boxes',n); mf=bytes(mf)
    pl=dict(p['payload']); pl[mi]=mf; open(f'{D}/building_realm_{name}.drs','wb').write(drsc.build(p,pl))
def decal_tex(tx,kind,N=1024):
    """landing pad: plates, light lines (elves) or hazard edge, tread plates and oil (dwarves); the rim fades into the ground"""
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s); r=np.random.default_rng(5); e=kind=='elf'; C=N/2; base=np.array((.115,.145,.155) if e else (.150,.142,.135)); c.set_source_rgb(*base*.55); c.paint(); gl=np.array((130,255,224) if e else (255,146,42))/255; met=np.array((158,136,86) if e else (208,150,36))/255
    def cell(P,k):
        c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); c.set_source_rgb(*np.clip(base*k,0,1)); c.fill_preserve(); c.set_source_rgba(1,1,1,.05); c.set_line_width(2); c.stroke()
    if e:
        a=46
        for i in range(-2,int(N/(a*1.5))+2):
            for j in range(-2,int(N/(a*1.732))+2): x,y=i*a*1.5,j*a*1.732+(i%2)*a*.866; cell([(x+np.cos(t)*a*.94,y+np.sin(t)*a*.94) for t in np.arange(6)*np.pi/3],r.uniform(.85,1.35))
    else:
        a=84
        for i in range(-1,N//a+2):
            for j in range(-1,N//a+2):
                x,y=i*a+(j%2)*a/2,j*a; k=r.uniform(.80,1.30); cell([(x+2,y+2),(x+a-2,y+2),(x+a-2,y+a-2),(x+2,y+a-2)],k); [(c.arc(x+q,y+w,3,0,7),c.set_source_rgba(0,0,0,.45),c.fill()) for q in(10,a-10) for w in(10,a-10)]
                if (i+j)%3==0:
                    for q in range(5): c.move_to(x+14,y+18+q*12); c.line_to(x+a-14,y+18+q*12); c.set_source_rgba(1,1,1,.06); c.set_line_width(4); c.stroke()
    for rad,w,cl,al in(((.440,20,base*.45,1),(.440,12,met*.72,1),(.405,5,gl*.85,.95),(.300,5,gl*.7,.8),(.285,3,met*.6,.9)) if e else ((.435,34,(.05,.05,.05),1),(.300,10,met*.6,.9))): c.set_line_width(w); c.set_source_rgba(*cl,al); c.arc(C,C,rad*N,0,7); c.stroke()
    if e:
        for i in range(12): t=i*np.pi/6; c.set_line_width(5 if i%3 else 9); c.set_source_rgba(*(gl*.8 if i%3 else met*.7),.9); c.move_to(C+np.cos(t)*.31*N,C+np.sin(t)*.31*N); c.line_to(C+np.cos(t)*.40*N,C+np.sin(t)*.40*N); c.stroke()
    else:
        for i in range(60):
            t=i*np.pi/30; c.set_line_width(28); c.set_source_rgb(*met*.80); c.arc(C,C,.435*N,t,t+np.pi/60); c.stroke()
        for i in range(8): t=(i+.5)*np.pi/4; x,y=C+np.cos(t)*.365*N,C+np.sin(t)*.365*N; c.arc(x,y,21,0,7); c.set_source_rgb(.05,.05,.05); c.fill(); [(c.move_to(x-13,y+q),c.line_to(x+13,y+q),c.set_line_width(4),c.set_source_rgb(*gl*.9),c.stroke()) for q in(-9,0,9)]
        for i in range(14): x,y=r.uniform(.12,.88,2)*N; [(c.arc(x,y,q,0,7),c.set_source_rgba(.02,.02,.02,.13),c.fill()) for q in np.linspace(6,r.uniform(20,46),5)]
    b=np.frombuffer(s.get_data(),'u1').reshape(N,N,4)[...,[2,1,0]].astype('f4'); nz=np.kron(r.normal(0,1,(64,64)),np.ones((N//64,N//64))); from scipy.ndimage import gaussian_filter as G; nz=G(nz,14); nz/=nz.std(); b*=(1+.09*nz)[...,None]; b=np.clip(b,0,255).astype('u1')
    y,x=np.mgrid[0:N,0:N]; q=np.hypot(x-C,y-C)/C*(1+.012*nz); al=(np.clip((.975-q)/.07,0,1)*255).astype('u1'); dds_tools.write_dds(Image.fromarray(np.dstack([b,al]),'RGBA'),f'{D}/{tx}_col.dds','DXT5')
