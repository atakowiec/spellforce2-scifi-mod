"""Crystal elf buildings: Elen Shrine, Eldar Grove (overlay on the shrine!), Elven Fortress, HQ and tower elven upgrades (overlays), ground decals.
Design coords = game coords with z up: x, y (= game z, front is negative), z. Static, one mesh, one painted atlas, no baking."""
import crystal; crystal.T=512; from crystal import *; import cairocffi as cairo
sys.path.insert(0,os.path.join(HERE,'..','lib')); import drsc,nativemesh
D=OUT+'/cbuild'; BX=os.environ.get('SF2_REALM_ORIG','/home/claude/bld/orig')+'/'; REF=os.environ.get('SF2_TOWER_REF','/home/claude/b4/_modding_work/toolkit/reference/building_realm_tower_main.drs'); BT='building_realm_crystal'; B='b'
UP=A3(0,0,1); rot=lambda a:A3(np.sin(a),-np.cos(a),0)                                     # rot(0) = front
class Bd(Cr):
    def prof(s,a,b,R,m,n=6,fl=1.,hint=(0,-1,0),v=(0,1),ph=.5):
        """crystal with any profile R=[(position 0..1, radius)...]; a ring at 0 or 1 gives a flat end"""
        a,b=A3(*a),A3(*b); Z,L,X,Y=s._fr(a,b,hint); t=(np.arange(n)+ph)*2*np.pi/n; c=(a+b)/2; G=[[a+Z*L*z+X*np.cos(x)*r+Y*np.sin(x)*r*fl for x in t] for z,r in R]; vv=lambda z:v[0]+(v[1]-v[0])*z
        for i in range(n):
            j=(i+1)%n
            if R[0][0]>0: s.face([a,G[0][i],G[0][j]],[(.5,vv(0)),(0,vv(R[0][0])),(1,vv(R[0][0]))],m,c,B)
            for k in range(len(R)-1): s.face([G[k][i],G[k][j],G[k+1][j],G[k+1][i]],[(0,vv(R[k][0])),(1,vv(R[k][0])),(1,vv(R[k+1][0])),(0,vv(R[k+1][0]))],m,a+Z*L*(R[k][0]+R[k+1][0])/2,B)
            s.face([G[-1][i],G[-1][j],b],[(0,vv(R[-1][0])),(1,vv(R[-1][0])),(.5,vv(1))],m,c if R[-1][0]<1 else b-Z,B)
    def pillar(s,a,b,r,m,n=6,tip=.80,k=.86,**q): s.prof(a,b,[(0,r),(tip,r*k)],m,n,**q)
    def slab(s,x,y,z0,z1,r0,r1,m,n=8,v=(.3,.7),ph=.5): s.prof((x,y,z0),(x,y,z1),[(0,r0),(1,r1)],m,n,v=v,ph=ph)
    def tube(s,P,r,m,n=4):
        P=[A3(*p) for p in P]
        for i in range(len(P)-1): s.rod(P[i],P[i+1],r if np.isscalar(r) else r[i],m,B,n)
    def druse(s,c,d,k,L,r,mats,rng,spread=.9,n=4,w=.42):
        """burst of crystals around direction d"""
        c=A3(*c); d=n_(d)
        for i in range(k):
            u=n_(d+n_(rng.normal(0,1,3))*spread*(0 if i==0 else rng.uniform(.55,1.1))); l=L*(1.15 if i==0 else rng.uniform(.6,1.)); s.bip(c-u*.10*L,c+u*l,r*(l/L)**.5*rng.uniform(.85,1.15),mats[i%len(mats)],B,n,w,.9)
    def halo(s,c,R,k,l,r,mats,tilt=.0,flat=False,a0=0):
        c=A3(*c)
        for i in range(k): a=2*np.pi*(i+a0)/k; d=A3(np.cos(a),np.sin(a),0); p=c+d*R+UP*tilt*np.sin(a+.5)*R; q=(d if flat else UP)*l*(1 if i%2==0 else .72); s.bip(p-q*.42,p+q*.58,r,mats[i%len(mats)],B,4,.42)
    def ringo(s,c,R,r,m=GOLD,n=16,tilt=0):
        P=[A3(*c)+A3(np.cos(a)*R,np.sin(a)*R,tilt*np.sin(a+.5)*R) for a in np.linspace(0,2*np.pi,n+1)]; s.tube(P,r,m,3)
    def arch(s,c,ax,w,h,r,m,k=7,deep=0):
        """pointed arch: ax = horizontal direction of the span"""
        c=A3(*c); ax=n_(ax)
        for q in(-1,1):
            P=[c+ax*q*w*np.cos(t*1.25)**.9*(1+.10*np.sin(t*2))+UP*h*np.sin(t*np.pi/2/1.25*1.0) for t in np.linspace(0,1.25,k)]; P[-1]=c+UP*h; s.tube(P,[r*(1-.45*i/k) for i in range(k)],m,4)
    def base(s,x,y,r,rng,k=12,h=(.35,.9),mats=(CRY,DEEP,CRY,OPAL),skip=None,rr=.17):
        for i in range(k):
            a=2*np.pi*(i+rng.uniform(-.2,.2))/k
            if skip and skip(a): continue
            d=rot(a); l=rng.uniform(*h); o=A3(x,y,0)+d*r; s.pillar(o-UP*.05,o+n_(UP+d*rng.uniform(.25,.7))*l,rr*rng.uniform(.7,1.15),mats[i%len(mats)],5,tip=.62,k=.9)
def tree(p,x,y,s,rng,k=11,mats=(CRY,GLOW,CRY,TEAM,CRY,OPAL),leaf=7):
    """great crystal tree, about 6.6 m * s: twisted trunk around a glowing heart, crystal bursts instead of leaves"""
    c=A3(x,y,0)
    for i in range(7):
        a=2*np.pi*(i+.5)/7; d=rot(a); e=rot(a+.75); g=i in(0,6); p.prof(c+d*.78*s-UP*.1,c+e*.26*s+UP*(3.5+.35*(i%2))*s,[(0,.34*s),(.30,.27*s),(.75,.20*s)],(DARK,DEEP,CRY)[i%3],5,hint=d,v=(.05,.8))
        p.bip(c+d*.55*s+UP*.50*s,c+d*(1.9 if i%2 else 1.5)*s,.21*s,(DEEP,DARK)[i%2],B,4,.32)
    p.shard(c+UP*.35*s,c+UP*4.6*s,.42*s,GLOW,B,6,.36,.75)
    for i in range(k):
        lv=i%3; a=2*np.pi*i/k+.3; d=rot(a); R,h,u=((2.05,3.15,.25),(1.55,4.30,.75),(1.95,3.80,.5))[lv]; e=c+d*R*s+UP*(h+rng.uniform(-.15,.15))*s; p.bip(c+d*.15*s+UP*(2.5+.2*lv)*s,e,.13*s,(DARK,GOLD,DEEP)[lv],B,4,.25); q=i%len(mats); p.druse(e-d*.1*s,n_(d*.8+UP*u),leaf,1.22*s,.29*s,mats[q:]+mats[:q],rng,1.0)
    p.druse(c+UP*4.4*s,UP,leaf+4,1.75*s,.32*s,mats,rng,.8)
def sapling(p,x,y,s,rng,mats):
    c=A3(x,y,0); p.prof(c-UP*.1,c+UP*3.4*s,[(0,.34*s),(.4,.26*s),(.8,.16*s)],DARK,5)
    for i in range(4): d=rot(2*np.pi*(i+.5)/4+x); p.pillar(c+d*.42*s-UP*.05,c+d*.75*s+UP*(1.0+.5*(i%2))*s,.20*s,(DEEP,CRY)[i%2],4,tip=.6)
    for i in range(5): a=2*np.pi*i/5+y; d=rot(a); e=c+d*1.15*s+UP*(2.7+.7*(i%2))*s; p.bip(c+UP*2.1*s,e,.10*s,GOLD,B,3,.3); q=i%len(mats); p.druse(e,n_(d*.8+UP*.5),3,1.25*s,.30*s,mats[q:]+mats[:q],rng,.95)
    p.druse(c+UP*3.2*s,UP,5,1.7*s,.33*s,mats,rng,.75)
def shrine(p):
    rng=np.random.default_rng(4); x,y=0,.30
    p.slab(x,y,-.05,.16,2.75,2.65,DARK,10); p.slab(x,y,.10,.24,2.40,2.34,OPAL,10,v=(.2,.4)); p.slab(x,y,.20,.30,2.05,2.0,DEEP,10,v=(.05,.3)); p.slab(x,y,.26,.34,1.35,1.3,DARK,10); p.ringo((x,y,.20),2.55,.06); p.ringo((x,y,.30),1.36,.04,GLOW)
    tree(p,x,y,1.0,rng)
    p.base(x,y,2.62,rng,18,(.45,1.25),skip=lambda a:abs((a+np.pi)%(2*np.pi)-np.pi)<.38)
    for q in(-1,1): p.pillar((q*.95,-2.45,0),(q*.95,-2.50,2.05),.20,OPAL,6,tip=.78); p.band((q*.95,-2.46,.55),UP,.215,.05,B,GOLD,6); p.band((q*.95,-2.47,1.45),UP,.20,.05,B,GOLD,6); p.bip((q*.95,-2.5,2.2),(q*.95,-2.5,2.75),.11,GLOW,B,4,.42)
    for i in range(3): p.slab(0,-2.75+.22*i,-.05,.07+.07*i,.62,.60,OPAL,8,v=(.2,.4))
    for bx,by in((-1.13,-2.01),(1.81,2.69)): p.pillar((bx,by,0),(bx,by,1.55),.12,GOLD,5)
def grove(p):
    """drawn TOGETHER with the shrine"""
    rng=np.random.default_rng(9)
    for x,y,s in((-3.35,.30,.56),(-2.55,-2.0,.44),(2.70,-1.95,.48),(3.35,1.1,.54),(-1.9,3.1,.46)): sapling(p,x,y,s,rng,(OPAL,CRY,TEAM,CRY,GLOW,DEEP)); p.slab(x,y,-.05,.09,1.3*s,1.2*s,DARK,7)
    for i in range(5):                                                                      # arches from tree to tree, open at the front
        a0,a1=[(-2.75,-2.0),(-2.0,-1.02),(-3.95,-2.75),(1.02,2.0),(2.0,2.75)][i]; q0,q1=rot(a0)*3.15+A3(0,.3,0),rot(a1)*3.15+A3(0,.3,0); m=(q0+q1)/2; p.arch(m,q1-q0,np.linalg.norm(q1-q0)/2,1.55,.10,GOLD if i%2 else OPAL,6); p.bip(m+UP*1.45,m+UP*2.15,.12,GLOW,B,4,.35)
    p.ringo((0,.3,5.6),3.05,.06,GOLD,20,.10); p.halo((0,.3,5.6),3.05,12,1.05,.17,(GLOW,CRY,OPAL,CRY),.10); p.halo((0,.3,7.2),1.15,6,.70,.11,(GLOW,CRY),.12); p.shard((0,.3,7.2),(0,.3,8.7),.26,GLOW,B,6,.42,.8)
def spire(p,x,y,h,r,m,rng,sat=5,sm=(CRY,DEEP,OPAL),gold=True,ph=0,skip=None):
    p.prof((x,y,0),(x,y,h),[(0,r*1.10),(.30,r),(.66,r*.72),(.82,r*.50)],m,6,ph=ph)
    for i in range(sat):
        a=2*np.pi*(i+.5)/sat+ph
        if skip and skip(a): continue
        d=rot(a); l=h*rng.uniform(.34,.62); p.pillar(A3(x,y,0)+d*r*.95,A3(x,y,0)+d*r*1.35+UP*l,r*rng.uniform(.36,.50),sm[i%len(sm)],5,tip=.74,hint=d)
    if gold: p.band((x,y,h*.67),UP,r*.80,.07,B,GOLD,6)
def fortress(p):
    """built with the front along -y, turned 45 degrees at the end like the original"""
    rng=np.random.default_rng(12)
    p.slab(0,0,-.05,.30,3.65,3.50,DARK,8); p.slab(0,0,.25,.40,3.28,3.20,OPAL,8,v=(.2,.4)); p.slab(0,0,.36,.46,2.75,2.7,DEEP,8,v=(.05,.3)); p.ringo((0,0,.34),3.42,.07,GOLD,8*2)
    spire(p,0,.75,8.2,.98,CRY,rng,7,ph=np.pi/6); p.shard((0,.75,7.1),(0,.75,9.0),.22,GLOW,B,6,.4,.8); p.halo((0,.75,6.5),1.35,8,.85,.13,(GLOW,CRY),.12); p.ringo((0,.75,6.5),1.35,.05,GOLD,16,.12)
    for sx in(-1,1):
        spire(p,sx*1.45,1.55,5.6,.62,DEEP,rng,5); spire(p,sx*2.55,-1.05,4.5,.58,OPAL,rng,5,(CRY,DEEP,TEAM)); p.bip((sx*2.55,-1.05,4.75),(sx*2.55,-1.05,5.7),.17,GLOW,B,4,.4); p.halo((sx*2.55,-1.05,4.2),.85,5,.55,.09,(CRY,GLOW),.1)
        for i in range(7):                                                                  # curtain wall of crystals
            t=i/6; o=A3(sx*(1.25+1.95*np.sin(t*1.9)),-2.35+4.6*t,.25) if i<6 else A3(sx*1.2,2.9,.25); h=(1.75,2.15)[i%2]+.35*t; d=n_(o*[1,1,0]); p.pillar(o,o+UP*h+d*.12,.36,(CRY,TEAM,CRY,DEEP)[i%4],5,tip=.76,hint=d)
        p.prof((sx*1.02,-2.55,.1),(sx*.10,-2.75,4.15),[(0,.40),(.30,.44),(.62,.30),(.85,.13)],OPAL,5,.75,hint=(sx,0,0)); p.prof((sx*1.52,-2.35,.1),(sx*.95,-2.45,3.35),[(0,.30),(.35,.32),(.75,.18)],CRY,5,hint=(sx,0,0)); p.band((sx*1.00,-2.56,.72),(-sx*.2,0,1),.46,.07,B,GOLD,6)
        p.pillar((sx*1.25,-3.35,0),(sx*1.25,-3.35,1.25),.20,DEEP,6,tip=.7); p.bip((sx*1.25,-3.35,1.35),(sx*1.25,-3.35,1.95),.13,GLOW,B,4,.4); p.band((sx*1.25,-3.35,.6),UP,.21,.05,B,GOLD,6)
    P=[A3(-.72,-2.38,.4),A3(.72,-2.38,.4),A3(.72,-2.38,1.55),A3(.42,-2.38,2.45),A3(0,-2.38,3.05),A3(-.42,-2.38,2.45),A3(-.72,-2.38,1.55)]; p.face(P,[(.2,.2),(.8,.2),(.9,.5),(.7,.8),(.5,1),(.3,.8),(.1,.5)],GLOW,A3(0,0,1.5),B); p.slab(0,-1.45,.2,3.3,1.0,.50,DARK,6)
    p.arch((0,-2.62,.35),(1,0,0),.80,2.95,.10,GOLD,8); p.shard((0,-2.70,2.95),(0,-2.95,4.75),.20,CRY,B,5,.35,.75)
    for i in range(4): p.slab(0,-3.05-.20*(3-i),-.05,.08+.08*i,.80,.78,OPAL,8,v=(.2,.4))
    p.pillar((0,2.55,0),(0,2.65,3.6),.55,TEAM,6,tip=.8); p.slab(-1.45,1.55,5.3,5.42,.26,.26,GOLD,6)
def turn45(p,ox,oy):
    h=.5**.5; M=np.array([[h,-h,0],[h,h,0],[0,0,1.]])                                        # row vectors: (0,-1) -> (-h,-h)
    p.V=[v@M+A3(ox,oy,0) for v in p.V]; p.N=[v@M for v in p.N]
def hq(p):
    rng=np.random.default_rng(21); x,y=4.35,-3.25
    p.slab(x,y,-.05,.18,1.62,1.54,DARK,8); p.slab(x,y,.12,.28,1.30,1.25,OPAL,8,v=(.2,.5)); p.ringo((x,y,.2),1.46,.05)
    p.prof((x,y,.2),(x,y,6.0),[(0,.52),(.28,.62),(.62,.42),(.80,.28)],CRY,6)
    for i in range(6): a=2*np.pi*(i+.5)/6; d=rot(a); l=(3.5,2.3,3.0)[i%3]; p.prof(A3(x,y,.15)+d*.55,A3(x,y,.15)+d*.88+UP*l,[(0,.24),(.45,.27),(.78,.17)],(OPAL,TEAM,DEEP)[i%3],5,hint=d)
    p.base(x,y,1.38,rng,12,(.4,.95),rr=.14); p.band((x,y,3.75),UP,.50,.07,B,GOLD,6); p.ringo((x,y,4.65),1.15,.05,GOLD,16,.14); p.halo((x,y,4.65),1.15,8,.85,.12,(GLOW,CRY,OPAL,CRY),.14); p.shard((x,y,6.15),(x,y,7.1),.17,GLOW,B,6,.42,.8)
    for i,(dx,dz,l,r,m) in enumerate(((3.6,1.0,1.5,.22,CRY),(4.15,1.5,1.9,.25,OPAL),(4.75,1.1,1.6,.22,DEEP),(5.25,.6,1.3,.20,CRY),(4.45,2.3,1.35,.17,GLOW),(3.75,2.2,1.1,.15,TEAM),(5.2,1.9,1.15,.16,CRY))): o=A3(dx,-1.25+.45*max(0,(dx-4.6)),dz); u=n_(A3((dx-4.4)*.45,-.62,1)); p.prof(o-u*.35,o+u*l*1.12,[(.12,r*1.1),(.45,r*1.25),(.78,r*.75)],m,5)   # crystals growing out of the HQ wall
def tower(p):
    """stacks with the human upgrade (mech_upgrades.tower): crystals stand between its four buttresses, small shards float in the gap under its gun deck, the ring floats above its missile boxes"""
    rng=np.random.default_rng(33)
    for k in range(4):
        for q,l,r,m in((0,3.05,.27,(CRY,OPAL)[k%2]),(-1,2.05,.21,(TEAM,DEEP)[k%2]),(1,2.35,.22,(OPAL,CRY)[k%2])):
            d=rot(np.pi/2*k+q*.40); o=d*1.20; p.prof(o-UP*.1,o*(1.0 if q==0 else 1.18)+UP*l,[(0,r*.92),(.42,r),(.78,r*.62)],m,5,hint=d)
        for q,z,l,m in((-.16,2.35,1.05,GLOW),(.20,2.75,.80,(DEEP,CRY)[k%2])): d=rot(np.pi/2*k+q); o=d*.85+UP*z; p.bip(o,o+n_(d*.95+UP)*l,.13,m,B,4,.36)
    p.halo((0,0,4.32),1.42,10,.62,.095,(GLOW,CRY,OPAL),.0,a0=.5)
    p.ringo((0,0,7.38),1.85,.06,GOLD,20,.09); p.halo((0,0,7.38),1.85,12,1.05,.15,(GLOW,CRY,OPAL,CRY),.09); p.halo((0,0,8.25),.72,5,.80,.12,(CRY,GLOW),.1); p.shard((0,0,8.75),(0,0,9.75),.17,GLOW,B,6,.42,.8)
idx=lambda m,p:[i for i,x in enumerate(p['infos']) if x['magic']==m][0]
def write(a,name,loc={}):
    V=np.c_[a['V'],a['N'],a['UV']].astype('<f4'); F=a['F']; e=V[:,:3]; f=np.cross(e[F[:,1]]-e[F[:,0]],e[F[:,2]]-e[F[:,0]]); assert ((f*V[F[:,0],3:6]).sum(1)>0).all() and len(V)<65535
    tw=drsc.parse(rd(REF)); tm=tw['payload'][idx(-1900395636,tw)]; s=nativemesh.split_mesh(tm,36); mn,mx=e.min(0),e.max(0); bb=struct.pack('<6f',*mn,*mx); t=lambda i,n:struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    mf=struct.pack('<iii',1314189598,0,1)+bb+struct.pack('<ii',len(V),len(F))+F.astype('<u2').tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+tm[s['mat_start']:s['tex_start']]+struct.pack('<i',2)+t(1684432499,BT+'_col')+t(1936745324,BT+'_spec')+tm[s['tex_end']:]
    p=drsc.parse(rd(f'{BX}building_realm_{name}.drs')); pl=dict(p['payload']); pl[idx(-1900395636,p)]=mf; gb=bytearray(tw['payload'][idx(100449016,tw)]); ob=bytearray(tw['payload'][idx(-933519637,tw)]); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv): x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>.1 else max(0,mn[1]),mx[2] if z>0 else mn[2],w)
    c,hh=(mn+mx)/2,(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-hh[2],hh[0],0,0,0,-hh[1],0,*c); pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    li=idx(-196433635,p); lb=bytearray(pl[li]); seen={}; ls=[]
    for i in range(struct.unpack_from('<i',lb,8)[0]):
        k=struct.unpack_from('<i',lb,60+52*i)[0]; j=seen.get(k,0); seen[k]=j+1
        if (k,j) in loc: struct.pack_into('<3f',lb,48+52*i,*loc[(k,j)]); ls.append((k,j))
    assert set(ls)==set(loc),(ls,loc); pl[li]=bytes(lb); open(f'{D}/building_realm_{name}.drs','wb').write(drsc.build(p,pl)); print(name,'tris',len(F),'verts',len(V),'box',mn.round(2),mx.round(2))
def decal(name):
    """same geometry and corners, only other textures"""
    p=drsc.parse(rd(f'{BX}building_realm_{name}.drs')); mi=idx(-1900395636,p); mf=p['payload'][mi]; st=mf.index(b'\x02\x00\x00\x00sffd')+4; o=st; tb=b''
    for i_,n in((0,BT+'_decal_col'),(1,'building_realm_future_decal_spec')): i,L=struct.unpack_from('<ii',mf,o); o+=8+L+4; tb+=struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    pl=dict(p['payload']); pl[mi]=mf[:st]+tb+mf[o:]; open(f'{D}/building_realm_{name}.drs','wb').write(drsc.build(p,pl))
def decal_tex(N=1024):
    """dark rock, crystal veins, gold ring"""
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s); r=np.random.default_rng(8); c.set_source_rgb(.10,.115,.17); c.paint(); from scipy.spatial import Voronoi
    P=r.uniform(-.1,1.1,(170,2))*N; vo=Voronoi(P)
    for q in vo.regions:
        if not q or -1 in q: continue
        g=r.uniform(-.03,.045); v=vo.vertices[q]; m=v.mean(0); v=m+(v-m)*.93; c.move_to(*v[0]); [c.line_to(*w) for w in v[1:]]; c.close_path(); c.set_source_rgb(.135+g,.155+g,.225+g*1.4); c.fill()
    for w,al in((26,.07),(12,.16),(4,.75)):
        c.set_line_width(w); c.set_source_rgba(.25,.95,.85,al)
        for a,b in vo.ridge_vertices:
            if a<0 or b<0: continue
            A,Bq=vo.vertices[a],vo.vertices[b]; m=(A+Bq)/2-N/2; k=np.hypot(*m)/N
            if (int(A[0]*7+Bq[1]*3)%5<2) and .12<k<.47: c.move_to(*A); c.line_to(*Bq); c.stroke()
    for rad,w in((.445,16),(.415,5)): c.set_source_rgb(.62,.46,.17); c.set_line_width(w); c.arc(N/2,N/2,rad*N,0,7); c.stroke()
    b=np.frombuffer(s.get_data(),'u1').reshape(N,N,4)[...,[2,1,0]].copy(); y,x=np.mgrid[0:N,0:N]; q=np.hypot(x-N/2,y-N/2)/(N/2); al=(np.clip((.98-q)/.10,0,1)**1.4*255).astype('u1'); dds_tools.write_dds(Image.fromarray(np.dstack([b,al]),'RGBA'),f'{D}/{BT}_decal_col.dds','DXT5')
JOBS={'elf_elen_shrine_main':(shrine,{(12,0):(0,6.0,.3)}),'elf_elen_shrine_upgrade':(grove,{}),'elvenfortress_main':(fortress,{(12,0):(0,5.45,3.0)}),'headquarter_upgrade_elves':(hq,{}),'tower_upgrade_elves':(tower,{})}
def main():
    os.makedirs(D,exist_ok=True); atlas(D); os.replace(f'{D}/{TX}_col.dds',f'{D}/{BT}_col.dds'); a=np.array(Image.open(f'{D}/{TX}_spec.dds').convert('RGB')); os.remove(f'{D}/{TX}_spec.dds')
    dds_tools.write_dds(Image.fromarray(np.clip(a*.62,0,60).astype('u1')).resize((1024,512),Image.BOX),f'{D}/{BT}_spec.dds','DXT1'); decal_tex(); decal('elf_elen_shrine_decal'); decal('elvenfortress_decal')
    c=np.array(Image.open(f'{D}/{BT}_col.dds').convert('RGB')).astype(float); t=c[:crystal.T,2*crystal.T:3*crystal.T]; c[:crystal.T,2*crystal.T:3*crystal.T]=np.clip(t/255*np.array([62,128,255])*1.05,0,255); dds_tools.write_dds(Image.fromarray(c.astype('u1')),f'{D}/{BT}_col.dds','DXT1')      # no team colour on buildings: sapphire
    for n,(f,loc) in JOBS.items():
        p=Bd(); f(p)
        if f is fortress: turn45(p,.10,.45)
        write(p.arrays(),n,loc)
if __name__=='__main__': main()
