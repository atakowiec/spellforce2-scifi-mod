"""Void Cult building kit: gothic parts (spires, pointed gates, rifts, floating rings), writers for buildings, overlays, building sites, ground and animated addons.
Design coords: x, y (= game z, front negative), z up."""
import inspect; import pactkit,makeunit,kit_b; from pactkit import *; from pact_beasts import demon,oval; from magma import mesh_bytes,mesh_parse,NODE; from skaw import write_ska,order_of; from scipy.spatial.transform import Rotation as Ro
DR=bool(os.environ.get('DRAFT')); makeunit.HALF=True; makeunit.paint=paint2; FAC=[True]; tex.HOOK[:]=[lambda k,P,S,c:kit_b.panels(k if FAC[0] else dict(k,m=np.where(np.isin(k['m'],tex.GLOWS),-1,k['m'])),P,S,c)]; pactkit.CW[0]=.0017; tex.BK.update(ao=1.0,bev=.03,ns=1.4,spp=6 if DR else 20); SIZE=1024 if DR else 2048
PB=OUT+'/pactb'; os.makedirs(PB,exist_ok=True); SRC_=os.path.join(HERE,'..','..','extracted','pact_clan')+'/building_pact_'; SKA_=os.path.join(HERE,'..','..','extracted','pact_bska')+'/building_pact_'; kit_b.D=PB; kit_b.NOW=SRC_
_w=dict(vars(kit_b)); exec(inspect.getsource(kit_b.write).replace('building_realm_','building_pact_')+'\n'+inspect.getsource(kit_b.textures),_w)
PV='pelvis'
def look(n):
    """palette of a race for buildings: darker masonry, bigger cracks"""
    FAC[0]=n!='fire'; g=race(n); tex.PAL[CONC]=({'elf':(74,69,84),'necro':(72,72,78),'stone':(112,106,116),'fire':(66,56,56),'frost':(110,130,150),'shadow':(52,41,66)}[n],12); PAN.clear(); PAN.update({CONC:(.42,.95),HULL:(1.05,1.6)} if n!='fire' else {CONC:(.42,.95)})
    if n=='stone': tex.PAL[STEEL]=((108,101,114),14)
    for m,(c,q,s) in list(CR.items()): CR[m]=(c*2.6,q,s*.75)
    return g
def write(m,name,turn=0,ox=0,oy=0,loc=None,size=None,src=None,occ=None):
    """loc: {(type,n):(x,y,z)}. Fire and smoke spots of damaged buildings (types 7, 8) snap to the nearest wall of the new model"""
    loc=dict(loc or {}); p=drsc.parse(rd(src or SRC_+name+'.drs')); mg=[i['magic'] for i in p['infos']]; lb=p['payload'][mg.index(-196433635)]; C=np.array(m.V)[np.array(m.F)].mean(1); T=np.array(m.V)[np.array(m.F)]; A=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); C=C[A>.06]; seen={}
    for i in range(struct.unpack_from('<i',lb,8)[0]):
        k=struct.unpack_from('<i',lb,60+52*i)[0]; j=seen.get(k,0); seen[k]=j+1
        if k in(7,8) and (k,j) not in loc: x,h,z=struct.unpack_from('<3f',lb,48+52*i); q=(A3(x-ox,z-oy,h))@rz(-turn); d=np.linalg.norm((C-q)*[1,1,1.3],axis=1); loc[(k,j)]=tuple(C[int(np.argmin(d))])
    loc={k:v for k,v in loc.items() if k[1]<seen.get(k[0],0)}; return _w['write'](m,name,f'building_pact_void_{name}',turn,ox,oy,loc,src,size or SIZE,occ)
# ---------------------------------------------------------------- parts
def on_(b='pelvis'): kit_b.B=b
def P2(P): return np.asarray(P,float)
def spire(m,x,y,h,r,lean=(0,0),mat=HULL,z=0,lit=True,thorns=True,foot=True):
    """gothic pinnacle: buttressed shaft, lancet lights, crown of thorns, needle"""
    B=kit_b.B
    with m.at(x,y,z):
        lx,ly=lean; at=lambda t:A3(lx*t*t,ly*t*t,h*t); pr=[(0,1.25),(.10,1.2),(.12,1.),(.40,.86),(.42,.98),(.46,.98),(.48,.78),(.66,.62),(.68,.80),(.71,.80),(.73,.50),(1,.01)]
        m.shell([np.c_[ng(1,8)*r*k,np.zeros(8)]+at(t) for t,k in pr],B,[CONC,DARK,mat,ORNG,mat,DARK,mat,ORNG,mat,DARK,mat],crease=26,caps=(None,mat))
        for i in range(4):
            a=45+90*i; d=pol(1,a)
            if foot: m.arm([d*r*2.0,d*r*1.75+at(.16),d*r*1.0+at(.42)],[r*.18,r*.15,.02],[r*.36,r*.26,.02],mat,6,3.,side=np.cross(d,UP))
            if thorns: shard(m,d*r*.92+at(.73),(d[0]*.6,d[1]*.6,1),h*.13,r*.15,mat,1.)
            a=90*i; d=pol(1,a); X=np.cross(UP,d)
            if lit: [m.plate([(-r*.13*k,-h*.09*k),(r*.13*k,-h*.09*k),(r*.13*k,h*.04*k),(0,h*.09*k),(-r*.13*k,h*.04*k)],d*r*q+at(t),X,nrm(UP-d*.10),nrm(d+UP*.10),B,GLOW,.05,det=None) for t,q,k in((.27,.90,1.),(.57,.67,.62))]
def ogive(w,h,b=.52,k=4):
    """pointed arch outline (x,z)"""
    t=np.linspace(0,1,k+1); R=[(w*(1-q**2.0),h*b+h*(1-b)*(q if q==1 else q**.85)) for q in t]; return [(-w,0),(w,0)]+R+[(-x,z) for x,z in R[-2::-1]]
def gate(m,x,y,z,w,h,a=0,d=.5,fr=HULL,rim=ORNG,void=True,horns=True):
    """pointed gate with a rift inside; its outer face lies at distance d in front of (x,y)"""
    B=kit_b.B
    with m.at(x,y,z,a):
        X,n=(1,0,0),(0,-1,0); m.plate(ogive(w*1.45,h*1.28),(0,0,0),X,UP,n,B,fr,d,det=None,s1=.95); m.plate(ogive(w*1.18,h*1.10),(0,-d,0),X,UP,n,B,rim,.07,det=None,s1=.97); m.plate(ogive(w,h),(0,-d-.055,0),X,UP,n,B,GLOW,.05,det=None,s1=.97); m.plate(ogive(w*.84,h*.90),(0,-d-.10,0),X,UP,n,B,BLACK if void else ACC,.03,det=None,s1=1)
        for q in(-1,1): m.arm([(q*w*1.42,-d*.5,0),(q*w*1.46,-d*.5,h*.62),(q*w*1.36,-d*.5,h*.86)],[w*.20,w*.15,w*.12],[d*.85,d*.72,d*.5],CONC,6,3.4,crease=24); shard(m,(q*w*1.40,-d*.5,h*.98),(q*.25,0,1),h*.42,w*.12,HULL,1.)
        if horns: shard(m,(0,-d*.5,h*1.32),(0,-.1,1),h*.45,w*.15,ORNG,.6)
def lancet(m,O,n,w,h,mat=GLOW,rim=ORNG,lean=.0):
    O,n=A3(*O),nrm(n); X=np.cross(UP,n); Z=nrm(UP-n*lean); B=kit_b.B; m.plate(ogive(w*1.35,h*1.12,.6,3),O-Z*h*.05,X,Z,n,B,rim,.05,det=None,s1=.96); m.plate(ogive(w,h,.6,3),O+n*.045,X,Z,n,B,mat,.03,det=None,s1=1)
def rift(m,c,h,w=1.,a=0,big=True):
    """tear in space: black slit in a burning rim"""
    k=h/5.2; B=kit_b.B
    with m.at(*c,a=a):
        W=lambda s:[(0,0,-2.5*k*s),(.22*k,0,-1.3*k*s),(-.12*k,0,0),(.18*k,0,1.3*k*s),(0,0,2.6*k*s)]; n=8
        m.arm(W(1.),[.01,.55*k*w,.95*k*w,.50*k*w,.01],[.01,.14*k,.22*k,.14*k,.01],BLACK,n,2.,crease=60); m.arm(W(1.06),[.01,.60*k*w,1.02*k*w,.56*k*w,.01],[.01,.10*k,.16*k,.10*k,.01],HOT,n,2.,crease=60); m.arm(W(1.13),[.01,.70*k*w,1.15*k*w,.65*k*w,.01],[.01,.06*k,.10*k,.06*k,.01],GLOW,n,2.,crease=60)
def orbit(m,c,ax,R,k=1.,mat=HULL,n=28,broken=0,edge=GLOW):
    """floating ring with a light line; broken = number of pieces"""
    c=A3(*c); B=kit_b.B
    if not broken: m.ring(c,ax,R,.11*k,.20*k,mat,n); m.ring(c,ax,R-.12*k,.025*k,.08*k,edge,n); return
    Z=nrm(ax); X=nrm(np.cross([0,1.,0] if abs(Z[1])<.9 else [1.,0,0],Z)); Y=np.cross(Z,X)
    for i in range(broken):
        g=360/broken; T=np.radians(np.linspace(i*g+g*.10,(i+1)*g-g*.10,max(4,int(n/broken)+1))); pt=lambda r:[c+X*np.cos(t)*r+Y*np.sin(t)*r for t in T]; q=np.interp(np.linspace(0,1,len(T)),[0,.2,.8,1],[.45,1,1,.45]); m.arm(pt(R),.12*k*q,.10*k*q,mat,6,3.,side=X*.3+Y*.7+Z*.01 if 0 else tuple(nrm(pt(R)[len(T)//2]-c)),crease=30) if 0 else m.shell([p+np.array([[np.cos(a)*.13*k*s,np.sin(a)*.11*k*s] for a in np.arange(6)*np.pi/3+.52])@np.array([nrm(p-c),Z]) for p,s in zip(pt(R),q)],B,mat,(mat,mat),crease=30); m.shell([p+np.array([[np.cos(a)*.03*k,np.sin(a)*.05*k] for a in np.arange(4)*np.pi/2+.78])@np.array([nrm(p-c),Z]) for p in pt(R-.13*k)],B,edge,(edge,edge),crease=30,low=False)
def floaters(m,c,r0,r1,z0,z1,n,seed=4,k=1.,mats=(STEEL,HULL,GLOW)):
    r=np.random.default_rng(seed); c=A3(*c)
    for i in range(n): p=c+pol(r.uniform(r0,r1),360*i/n+r.uniform(-15,15),r.uniform(z0,z1)); q=r.uniform(.14,.30)*k; m.arm([p-UP*q*1.3,p,p+UP*q*1.1],[q*.12,q*.50,q*.08],[q*.12,q*.42,q*.08],mats[i%len(mats)],5,2.,crease=14)
def plinth(m,poly,h=.5,mat=CONC,glow=True,st=2,top=DARK,z0=-.3):
    """stepped base; the light line runs along the edge"""
    Z=[(z0,0)]
    for i in range(st): Z+=[(h*(i+1)/st-.03,.22*i),(h*(i+1)/st,.22*i+.05),(h*(i+1)/st,.22*(i+1))]
    m.stack(poly,Z[:-1],mat,crease=20,caps=(None,top))
    if glow: P=inset(np.asarray(poly,float),.22*(st-1)+.24); [m.rod((*a,h+.015),(*b,h+.015),.035,kit_b.B,GLOW,4,low=False) for a,b in zip(P,np.roll(P,-1,0))]
def steps(m,x,y,w,d,h,n=4,a=0):
    with m.at(x,y,0,a): [m.bx((0,-d*(1-(i+.5)/n)*1.0,(h*(i+1)/n-.3)/2),(w*(1-.06*i),d*(1-i/n)*.0+d/n*1.05,h*(i+1)/n+.3),CONC) for i in range(n)]
def banner(m,x,y,z,w,L,a=0,mat=ACC):
    with m.at(x,y,z,a): m.plate([(-w,0),(w,0),(w,-L*.8),(0,-L),(-w,-L*.8)],(0,0,0),(1,0,0),UP,(0,-1,0),kit_b.B,ORNG,.03,det=None,s1=1); m.plate([(-w*.84,-.05),(w*.84,-.05),(w*.84,-L*.77),(0,-L*.93),(-w*.84,-L*.77)],(0,-.03,0),(1,0,0),UP,(0,-1,0),kit_b.B,mat,.02,det=None,s1=1); rune(m,(0,-.06,-L*.42),w*.42,(0,-1,0)); m.rod((-w*1.2,-.02,.02),(w*1.2,-.02,.02),.05,kit_b.B,ORNG,6)
def post(m,x,y,h=1.,z=0):
    """light post: claw with a floating flame crystal"""
    m.vert([(z-.2,.17,.17,y),(z+.08,.18,.18,y),(z+h*.45,.09,.09,y),(z+h*.62,.13,.13,y)],kit_b.B,HULL,x=x,n=6,crease=26,caps=(None,DARK)); [m.arm([A3(x,y,z+h*.55)+pol(.09,a),A3(x,y,z+h*.80)+pol(.20,a),A3(x,y,z+h*1.12)+pol(.07,a)],[.035,.035,.008],[.035,.035,.008],ORNG,4,2.) for a in(30,150,270)]; shard(m,(x,y,z+h*.86),UP,.34,.085,GLOW,1.)
def drum(m,x,y,z,r,h,n=8,lit=1,mat=HULL,roof=0,ph=.5,win=None):
    """round or octagonal hall with ribs, pointed windows and a steep roof"""
    B=kit_b.B
    with m.at(x,y,z):
        m.stack(ng(r,n,ph),[(-.3,-.12),(h*.10,-.12),(h*.13,0),(h*.86,.05*r),(h*.88,-.10),(h*.95,-.14),(h,-.02)],[CONC,DARK,mat,ORNG,mat,DARK],crease=20,caps=(None,DARK))
        for i in range(n):
            a=360*(i+ph)/n; d=pol(1,a); m.arm([d*r*1.16,d*r*1.12+UP*h*.55,d*r*1.0+UP*h*1.02],[.13*r**.5,.11*r**.5,.07*r**.5],[.20*r**.5,.17*r**.5,.10*r**.5],mat,6,3.4,side=tuple(np.cross(UP,d)),crease=24); shard(m,d*r*1.02+UP*h*1.10,d*.25+UP,h*.34,.07*r**.5+.02,ORNG,1.)
            if lit and i%lit==0:
                a=360*(i+ph+.5)/n; d=pol(1,a); w=r*np.sin(np.pi/n); lancet(m,d*r*np.cos(np.pi/n)*.985+UP*h*.24,d,min(w*.42,.34),h*.50,win or GLOW,lean=.0)
        if roof: m.stack(ng(r,n,ph),[(h,.06),(h+roof*.12,.10*r),(h+roof*.5,.52*r),(h+roof*.55,.46*r),(h+roof*.62,.60*r),(h+roof,.985*r)],[DARK,mat,ORNG,mat,mat],crease=24,caps=(None,mat))
def buttress(m,p,q,w=.16,mat=HULL,sag=.5):
    """flying buttress from the ground point p up to q"""
    p,q=A3(*p),A3(*q); d=q-p; s=nrm(np.cross(UP,d)); m.arm([p,p+UP*d[2]*.45,p+d*A3(.35,.35,0)+UP*d[2]*.80,q],[w,w*.9,w*.75,w*.55],[w*1.9,w*1.5,w*1.05,w*.7],mat,6,3.4,side=tuple(s),crease=26,caps=(None,mat)); shard(m,p+UP*d[2]*.62,(-d*A3(1,1,0))*.2+UP*max(1,np.hypot(d[0],d[1])),d[2]*.42,w*.62,ORNG,1.)
def horn(m,a,b,w,bend,mat=HULL,n=6,side=(1,0,0),k=5): blade(m,a,b,w,w*.9,bend,mat,None,side,n,k)
def statue(m,k=1.,mat=STEEL):
    """crouching gargoyle with folded wings, looks to -y"""
    B=kit_b.B
    with m.at(k=k):
        m.arm([(0,.12,.10),(0,.05,.42),(0,-.10,.78),(0,-.16,.98)],[.24,.27,.33,.20],[.22,.24,.24,.16],mat,7,2.6,crease=26); m.shell([[(q[0]*w,-.24+y,1.10+z+q[1]*h) for q in oval(1,1,8,2.5)] for y,z,w,h in((.14,.02,.10,.11),(.02,.03,.16,.15),(-.14,-.02,.12,.10),(-.26,-.05,.06,.055))],B,mat,(mat,DARK),crease=26)
        for q in(-1,1):
            m.rod((q*.075,-.345,1.12),(q*.080,-.40,1.11),.03,B,HOT,5); horn(m,(q*.10,-.20,1.20),(q*.30,-.05,1.52),.06,(q*.08,.02,0),HULL,5); m.arm([(q*.20,-.02,.22),(q*.36,-.30,.38),(q*.33,-.32,.02)],[.16,.13,.10],[.18,.13,.13],mat,6,2.6,crease=26); m.arm([(q*.33,-.12,.84),(q*.42,-.26,.50),(q*.24,-.46,.10)],[.13,.10,.08],[.13,.10,.08],mat,6,2.6,crease=26); [shard(m,(q*.24+x,-.50,.06),(0,-1,-.2),.18,.03,HULL,1.) for x in(-.06,0,.06)]
            W=[A3(q*.18,.18,.85),A3(q*.55,.30,1.62),A3(q*.80,.42,.95),A3(q*.62,.48,.20)]; m.arm([W[0],W[1]],[.06,.05],[.06,.05],HULL,5); m.sheet([[W[0],W[1]],[A3(q*.24,.30,.55),W[2]],[A3(q*.22,.34,.15),W[3]]],B,mat,.05,away=(0,-1,.8),rim=HULL,back=True); shard(m,W[1],(q*.3,.1,1),.30,.05,ORNG,1.)
        m.stack(rc(.42,.42,.10),[(-.35,-.08),(-.20,-.08),(-.16,0),(.02,0)],CONC,crease=20,caps=(None,DARK))
# ---------------------------------------------------------------- ground, building site, animated addons
def ground(tx='building_pact_void_ground',N=1024,col=(150,46,255)):
    """rune circle in dark slabs that fades into the soil"""
    import cairocffi as cairo; from scipy.ndimage import gaussian_filter as G
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s); r=np.random.default_rng(8); C=N/2; c.set_source_rgb(.09,.08,.11); c.paint(); g=np.array(col)/255
    for i,(r0,r1,n) in enumerate(((0,.10,5),(.10,.19,11),(.19,.28,17),(.28,.37,23),(.37,.50,29))):
        o=r.uniform(0,6)
        for j in range(n): a,b=o+j*2*np.pi/n,o+(j+1)*2*np.pi/n; k=r.uniform(.8,1.3); c.new_path(); c.arc(C,C,r1*N-2,a+.006/max(r1,.1),b-.006/max(r1,.1)); c.arc_negative(C,C,max(r0*N,1)+2,b-.006/max(r0,.1),a+.006/max(r0,.1)); c.close_path(); c.set_source_rgb(.165*k,.150*k,.190*k); c.fill_preserve(); c.set_source_rgba(1,1,1,.05); c.set_line_width(3); c.stroke()
    for R,w,al in((.415,7,.9),(.385,3,.8),(.25,4,.7)): c.arc(C,C,R*N,0,7); c.set_source_rgba(*g*.8,al); c.set_line_width(w); c.stroke()
    c.set_line_cap(1)
    for i in range(36):
        a=i*np.pi/18; q=N*.0105; c.save(); c.translate(C+np.cos(a)*.40*N,C+np.sin(a)*.40*N); c.rotate(a+np.pi/2); c.set_line_width(3.2); c.set_source_rgba(*g,.9)
        for _ in range(3): p=r.integers(-1,2,(3,2))*q*.7; c.move_to(*p[0]); c.line_to(*p[1]); c.line_to(*p[2])
        c.stroke(); c.restore()
    for i in range(7): a=i*2*np.pi/7; b=a+3*2*np.pi/7; c.move_to(C+np.cos(a)*.25*N,C+np.sin(a)*.25*N); c.line_to(C+np.cos(b)*.25*N,C+np.sin(b)*.25*N); c.set_source_rgba(*g*.6,.6); c.set_line_width(3); c.stroke()
    b=np.frombuffer(s.get_data(),'u1').reshape(N,N,4)[...,[2,1,0]].astype('f4'); nz=G(np.random.default_rng(1).normal(size=(N,N)),18,mode='wrap'); nz/=nz.std(); n2=G(np.random.default_rng(2).normal(size=(N,N)),2.2,mode='wrap'); n2/=n2.std(); b*=(1+.13*nz+.07*n2)[...,None]; y,x=np.mgrid[0:N,0:N]; q=np.hypot(x-C,y-C)/C; al=(np.clip((.93-q+.05*nz)/.12,0,1)*255).astype('u1'); dds_tools.write_dds(Image.fromarray(np.dstack([np.clip(b,0,255).astype('u1'),al]),'RGBA'),f'{PB}/{tx}_col.dds','DXT5'); dds_tools.write_dds(Image.new('RGB',(64,64),(14,12,16)),f'{PB}/{tx}_spec.dds','DXT1')
def decal(name,tx='building_pact_void_ground'):
    p=drsc.parse(rd(SRC_+name+'.drs')); mi=idx(-1900395636,p); mf=p['payload'][mi]; st=mf.index(b'\x02\x00\x00\x00sffd')+4; o=st; tb=b''
    for n in(tx+'_col',tx+'_spec'): i,L=struct.unpack_from('<ii',mf,o); o+=8+L+4; tb+=struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    pl=dict(p['payload']); pl[mi]=mf[:st]+tb+mf[o:]; open(f'{PB}/building_pact_{name}.drs','wb').write(drsc.build(p,pl)); print(name,'decal triangles 2')
def site(name,x0,x1,y0,y1,h,turn=0):
    """building site: rune foundation, ribs that grow around a small rift, floating blocks"""
    look('elf'); m=BP(); c=A3((x0+x1)/2,(y0+y1)/2,0); a,b=(x1-x0)/2*.92,(y1-y0)/2*.92; P=ng(1,8)*[a,b]*1.05+c[:2]; plinth(m,P,.28,st=1); h=min(h,5.)
    for i in range(6): t=np.radians(60*i+30); d=A3(np.cos(t)*a,np.sin(t)*b,0); f=(1.,.72,.88,.6,.95,.78)[i]; m.arm([c+d*.93,c+d*1.0+UP*h*.42*f,c+d*.80+UP*h*.78*f,c+d*.48+UP*h*f],[.20,.17,.13,.02],[.30,.24,.17,.02],[HULL,HULL,ORNG],6,3.2,side=tuple(nrm(np.cross(UP,d))),crease=28); m.stack(ng(.36,6)+(c+d*.95)[:2],[(.2,0),(.75,.05),(.85,.14)],CONC,caps=(None,DARK),crease=20)
    s=min(1.,a/3); rift(m,c+UP*(.35+h*.36),h*.55,.7); orbit(m,c+UP*h*.36,(.2,-.2,1),max(.9,min(a,b)*.55),1.,HULL,20,3); floaters(m,c,min(a,b)*.35,min(a,b)*.85,h*.2,h*.85,10,3,1.5,(CONC,STEEL,HULL)); r=np.random.default_rng(2)
    for i in range(5): q=c+A3(r.uniform(-.6,.6)*a,r.uniform(-.6,.6)*b,.28); k=r.uniform(.35,.6); m.bx(q+UP*k*.35,(k*1.3,k,k*.7),CONC,a=r.uniform(0,90))
    write(m,name,turn=turn,size=512 if DR else 1024)
def addon(name,ska,make,pivots,tracks,N=49,size=1024,src=None,part='pact_clan'):
    """animated part on the original joints. pivots: joint -> design point; make(m): on(joint) before drawing; tracks: joint -> f(t 0..1) = (offset, axis, degrees)"""
    p=drsc.parse(rd(src or SRC_+name+'.drs')); raw=bytearray(p['payload'][idx(NODE['skel'],p)]); s0=Skel(bytes(raw))
    for i,n in enumerate(s0.name):
        q=A3(*pivots.get(n,(0,0,0)))[[0,2,1]]
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),-q)): struct.pack_into('<3f',raw,12+64*i+16*r,*v)
    sk=Skel(bytes(raw)); old=parts.sk; parts.sk=sk; m=BP(); make(m); kit_b.B='pelvis'; C=fin(m); tx=f'building_pact_void_{name}'; size=size//2 if DR else size; uv=makeunit.bakeset(C,size,tx,None); q=makeunit.conv(dict(tex.split(C,uv),lowV=C['lowV'],lowF=C['lowF'],lowb=C['lowb'])); parts.sk=old
    F=np.array(q['F']); V=np.asarray(q['V']); a,b,d=V[F[:,0]],V[F[:,1]],V[F[:,2]]; bad=(np.cross(b-a,d-a)*np.asarray(q['N'])[F].mean(1)).sum(1)<0; F[bad]=F[bad][:,::-1]; u=np.unique(q['b']); A=dict(V=V,N=q['N'],UV=q['UV'],F=F,lb=np.zeros((len(V),4),int),lw=np.tile([255,0,0,0],(len(V),1))); A['lb'][:,0]=np.searchsorted(u,q['b'])
    pl=dict(p['payload']); mi=idx(NODE['mesh'],p); T=mesh_parse(pl[mi]); pl[mi]=mesh_bytes(T,[A],tx+'_col',tx+'_spec'); pl[idx(NODE['skel'],p)]=bytes(raw); pl[idx(NODE['join'],p)]=struct.pack('<ii',1,1)+struct.pack('<i',len(u))+u.astype('<i2').tobytes(); LV,LF,LB=np.asarray(q['lowV']),np.asarray(q['lowF']),np.asarray(q['lowb'])
    pl[idx(NODE['geom'],p)]=struct.pack('<ii',1,LF.size)+LF.astype('<u2').tobytes()+struct.pack('<i',len(LV))+np.c_[LV,np.zeros(len(LV))].astype('<f4').tobytes(); w=np.zeros((len(LV),8),'<u4'); w[:,0]=struct.unpack('<I',struct.pack('<f',1))[0]; w[:,4]=LB; pl[idx(NODE['skin'],p)]=struct.pack('<ii',1,len(LV))+w.tobytes(); mn,mx=V.min(0),V.max(0); c,hh=(mn+mx)/2,(mx-mn)/2+.15; oi=idx(-933519637,p)
    if pl.get(oi) and len(pl[oi])>=60: ob=bytearray(pl[oi]); struct.pack_into('<12f',ob,12,0,0,-hh[2],hh[0],0,0,0,-hh[1],0,*c); pl[oi]=bytes(ob)
    open(f'{PB}/building_pact_{name}.drs','wb').write(drsc.build(p,pl)); kit_b.D=PB; kit_b.textures(tx,size); o=rd(SKA_+ska+'.ska'); od=order_of(o); dur=Anim(o).dur; ts=np.linspace(0,.9995,N); tr={}
    for i,n in enumerate(sk.name):
        h=sk.hash[i]; b0=sk.local[i][3,:3]; f=tracks.get(n)
        if not f: tr[(h,0)]=(np.zeros(1),np.r_[b0,1][None]); tr[(h,1)]=(np.zeros(1),np.array([[0,0,0,1.]])); continue
        Q=[f(t) for t in ts]; P=np.array([np.r_[b0+A3(*g[0])[[0,2,1]],1] for g in Q]); R=np.array([Ro.from_rotvec(np.radians(g[2])*nrm(A3(*g[1])[[0,2,1]])).as_quat() for g in Q])
        for j in range(1,N):
            if R[j]@R[j-1]<0: R[j]*=-1
        for ty,v in((0,P),(1,R)): tr[(h,ty)]=(np.zeros(1),v[:1]) if np.abs(v-v[0]).max()<1e-6 else (ts,v,np.gradient(v,ts,axis=0,edge_order=2))
    for k in set(od)-set(tr): print('track without joint',k); tr[k]=(np.zeros(1),np.array([[0,0,0,1.]]))
    tr={k:v for k,v in tr.items() if k in od}; write_ska(f'{PB}/building_pact_{ska}.ska',od,tr,dur,1); print(name,'addon triangles',len(F),'seconds',round(dur,2),'joints',list(tracks),'box',mn.round(2),mx.round(2))
spin=lambda turns=1,ax=(0,0,1),bob=0,ph=0:(lambda t:((0,0,bob*np.sin(2*np.pi*(t+ph))),ax,360*turns*t))
