"""Human HQ and tower upgrades in the mech style. Overlays: the main building stays visible.  python mech_upgrades.py [hq|tower]
Design coords = game coords with z up: x, y (= game z), z. OCC main models only cast shade in the bake."""
import makeunit; makeunit.HALF=True; from makeunit import *; import fortress as Q, sys; from fortress import slab,ngon,rect,oct_,B,helm,bastion,gun,pod,side
sys.path.insert(0,os.path.join(HERE,'..','lib')); import drsc,nativemesh; from parts import *
SZ=int(os.environ.get('SZ','2048')); D=OUT+'/mechup'; BX=os.environ.get('SF2_REALM_ORIG','/home/claude/bld/orig')+'/'; CUR=os.environ.get('SF2_REALM_NOW','/home/claude/bld/cur')+'/'; REF=os.environ.get('SF2_TOWER_REF','/home/claude/b4/_modding_work/toolkit/reference/building_realm_tower_main.drs')
tex.BK.update(ao=1.0,bev=.035,ns=1.6,spp=24); tex.PAL[TEAM]=((36,84,196),36)
class XP(Parts):
    """Parts with a movable frame: at(x,y,z,angle,scale) places everything drawn afterwards; angle 0 = front along -y, 45 = towards (-x,-y)"""
    def __init__(s): super().__init__(); s.at()
    def at(s,x=0,y=0,z=0,a=0,k=1.): t=np.radians(a); s.M=np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1.]]); s.T=np.array([x,y,z],float); s.k=k; return s
    def prism(s,poly,z0,z1,fr,bone,mat=HULL,cham=.012,shift1=(0,0),**kw):
        O,X_,Y_,Z_=[np.asarray(a,float)@s.M for a in fr]; super().prism(np.asarray(poly,float)*s.k,z0*s.k,z1*s.k,(O*s.k+s.T,X_,Y_,Z_),bone,mat,cham*s.k if cham>=.03 else cham,shift1=tuple(np.array(shift1)*s.k),**kw)
def limb(p,a,b,w,d,m,front=(0,-1,0),s1=1.,**k):
    a,b=np.array(a,float),np.array(b,float); f,L=seg(a,b,front); q=[(-d,-w*.6),(-d*.6,-w),(d*.6,-w),(d,-w*.6),(d,w*.6),(d*.6,w),(-d*.6,w),(-d,w*.6)]; p.prism(q,0,L,f,B,m,.0,scale1=s1,**k); return f,L
def guardian(p):
    """armoured giant on a plinth, both hands on a planted energy sword"""
    slab(p,oct_(1.62,1.55,.55),0,.24,DARK); slab(p,oct_(1.46,1.38,.50),.22,.62,HULL,scale1=.94,det='panel'); slab(p,oct_(1.42,1.34,.50),.40,.47,GLOW); slab(p,oct_(1.28,1.20,.45),.60,.68,DARK)
    p.prism([(-.42,.30),(.42,.30),(.34,.60),(-.34,.60)],1.36,1.47,fy(),B,TEAM,.0)
    for sx in(-1,1):
        x=sx*.46; X0=(np.array([x,0,0.]),np.array([0,1.,0]),np.array([0,0,1.]),np.array([1.,0,0]))
        p.prism([(-.62,.66),(-.60,.80),(-.22,1.02),(.30,1.0),(.38,.66)],-.25,.25,X0,B,HULL,.0,det='panel'); p.prism([(-.66,.66),(-.64,.77),(-.40,.90),(-.36,.66)],-.27,.27,X0,B,TEAM,.0)
        limb(p,(x,.05,.92),(sx*.42,.0,1.78),.20,.19,DARK); limb(p,(x,.03,.98),(sx*.43,-.03,1.70),.29,.28,HULL,s1=.84,det='panel'); p.prism([(x-.20,1.10),(x+.20,1.10),(x+.17,1.62),(x-.17,1.62)],.25,.33,fy(),B,TEAM,.0); p.prism([(x-.035,1.16),(x+.035,1.16),(x+.035,1.56),(x-.035,1.56)],.32,.36,fy(),B,GLOW,.0)
        p.prism([(sx*.42-.22,1.72),(sx*.42,1.60),(sx*.42+.22,1.72),(sx*.42+.18,2.0),(sx*.42-.18,2.0)],.16,.38,fy(),B,ORNG,.0)                                                # knee
        limb(p,(sx*.42,.0,1.78),(sx*.30,.04,2.55),.25,.25,DARK); limb(p,(sx*.43,-.01,1.92),(sx*.34,.02,2.44),.31,.29,HULL,s1=1.05,det='panel')
        p.prism([(-.34,2.62),(.34,2.62),(.28,1.98),(-.20,1.90)],0,.12,(np.array([sx*.58,0,0]),np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.])),B,TEAM,.0,det='stripe')
    slab(p,oct_(.62,.44,.18),2.36,2.74,DARK); slab(p,oct_(.50,.36,.14),2.70,3.02,DARK,det='vent'); p.prism([(-.26,2.70),(.26,2.70),(.20,2.05),(0,1.90),(-.20,2.05)],.42,.54,fy(),B,TEAM,.0); p.prism([(-.10,2.62),(.10,2.62),(0,2.34)],.53,.58,fy(),B,ORNG,.0)
    p.prism([(-.44,2.96),(-.62,3.40),(-.56,3.86),(-.28,4.08),(.42,4.08),(.60,3.72),(.50,2.96)],-.74,.74,fx(),B,HULL,.06,det='panel')                                          # chest
    for sx in(-1,1):
        O=np.array([0,-.60,3.50]); n=nrm([sx*.20,-1,.08]); Xx=nrm(np.cross(n,[0,0,1.])); Xx=Xx if Xx[0]>0 else -Xx; Zu=nrm(np.array([0,0,1.])-n*n[2])
        p.prism([(sx*.06,.38),(sx*.58,.32),(sx*.68,-.06),(sx*.38,-.36),(sx*.06,-.48)],-.04,.10,(O,Xx,Zu,n),B,TEAM,.0,det='panel'); p.prism([(sx*.06,.46),(sx*.62,.40),(sx*.60,.31),(sx*.06,.37)],-.04,.14,(O,Xx,Zu,n),B,ORNG,.0)
    p.prism([(0,3.72),(.16,3.48),(0,3.16),(-.16,3.48)],.62,.78,fy(),B,GLOW,.0); slab(p,oct_(.34,.30,.10),4.02,4.24,DARK); helm(p,(0,-.02,4.20),3.35)
    p.prism([(.46,3.10),(.46,4.02),(.86,3.90),(.94,3.40),(.80,3.10)],-.46,.46,fx(),B,DARK,.0,det='vent')                                                                     # backpack
    for sx in(-1,1):
        p.prism([(.84,3.20),(.84,3.86),(.97,3.80),(1.0,3.40)],sx*.25-.07,sx*.25+.07,fx(),B,GLOW,.0); p.cyl((sx*.30,.70,3.9),(sx*.34,.78,4.55),.11,B,DARK,8,.0); p.cyl((sx*.34,.78,4.50),(sx*.343,.786,4.62),.13,B,ORNG,8,.0)
        Sx=lambda q:[(sx*a,b) for a,b in q]
        p.prism(Sx([(.62,4.02),(.92,4.30),(1.32,4.18),(1.56,3.80),(1.52,3.36),(1.26,3.42),(1.02,3.62),(.62,3.62)]),-.44,.46,fy(),B,HULL,.05,det='panel'); p.prism(Sx([(.86,4.36),(1.36,4.26),(1.66,3.82),(1.62,3.28),(1.52,3.30),(1.53,3.78),(1.28,4.14),(.86,4.24)]),-.30,.32,fy(),B,TEAM,.0); p.prism(Sx([(1.02,4.33),(1.20,4.72),(1.30,4.24)]),-.07,.07,fy(),B,ORNG,.0)
        e=np.array([sx*1.22,-.34,2.92]); w=np.array([sx*.20,-1.02,2.98]); limb(p,(sx*1.16,.0,3.62),e,.20,.20,DARK); p.cyl(e+[0,-.24,0],e+[0,.24,0],.22,B,STEEL,8,.0); f,L=limb(p,e,w,.17,.17,DARK,(0,0,1)); p.prism([(-.22,-.24),(.22,-.24),(.26,0),(.22,.24),(-.22,.24),(-.26,0)],.14,L-.20,f,B,HULL,.0,scale1=.84,det='panel'); p.box((.0,0,L-.02),(.30,.30,.34),B,DARK,.0,fr=f)
    y=-1.08; p.cyl((0,y,2.62),(0,y,3.34),.075,B,DARK,8,.0); p.cyl((0,y,3.32),(0,y,3.50),.12,B,ORNG,8,.0); p.prism([(-.52,2.62),(-.56,2.44),(-.16,2.36),(0,2.26),(.16,2.36),(.56,2.44),(.52,2.62)],-y-.11,-y+.11,fy(),B,ORNG,.0)       # sword
    p.prism([(-.17,2.36),(.17,2.36),(.17,.98),(0,.66),(-.17,.98)],-y-.045,-y+.045,fy(),B,GLOW,.0); p.prism([(-.05,2.38),(.05,2.38),(.05,1.20),(-.05,1.20)],-y-.07,-y+.07,fy(),B,STEEL,.0)
def hq(p):
    p.at(-4.12,3.98,0,45,1.08); guardian(p)
    p.at(0,0,0); bastion(p,4.15,4.05,4.9,1.22,lambda *a:None); p.at(4.15,4.05,5.06,45,1.18); pod(p,0,0,0); p.cyl((.62,.62,0),(.64,.64,1.9),.035,B,DARK,5,.0); p.at(4.15,4.05,5.06,45,1.18)
    for i,(x,y,a) in enumerate(((-2.55,5.75,45),(2.70,5.60,-20))): p.at(x,y,0,a,1.); slab(p,rect(.44,.20),0,.72,HULL,scale1=.80,det='panel'); slab(p,rect(.47,.23),.0,.14,DARK); slab(p,rect(.36,.19),.72,.80,ORNG); p.prism([(-.24,.24),(.24,.24),(.20,.56),(-.20,.56)],.17,.22,fy(),B,TEAM,.0)      # barriers
def tower(p):
    slab(p,ngon(1.72,8),0,.28,DARK); slab(p,ngon(1.60,8),.24,1.05,HULL,scale1=.88,det='panel'); slab(p,ngon(1.50,8),.86,.96,GLOW)
    for k in range(4):
        p.at(0,0,0,45+90*k); p.prism([(-1.98,0),(-1.90,.55),(-1.30,2.35),(-.86,2.65),(-.86,0)],-.24,.24,fx(),B,HULL,.0,det='panel'); p.prism([(-2.02,.55),(-1.38,2.40),(-1.22,2.36),(-1.84,.50)],-.17,.17,fx(),B,TEAM,.0); p.prism([(-1.42,2.32),(-1.12,3.02),(-.90,2.62)],-.06,.06,fx(),B,ORNG,.0)
        p.at(0,0,0,90*k); p.prism([(-.34,.30),(.34,.30),(.28,.80),(-.28,.80)],1.36,1.50,fy(),B,TEAM,.0)
    p.at(); slab(p,ngon(1.16,8),3.35,3.95,HULL,scale1=1.0); slab(p,ngon(1.19,8),3.58,3.70,GLOW); slab(p,ngon(1.22,8),3.90,4.02,DARK)
    slab(p,ngon(1.02,8),4.55,5.35,HULL,scale1=1.62,det='panel'); slab(p,ngon(1.74,8),5.33,5.50,DARK); slab(p,ngon(1.70,8),5.18,5.27,GLOW)
    for k in range(4):
        p.at(0,0,0,90*k); p.prism([(-.40,5.02),(.40,5.02),(.36,6.02),(-.36,6.02)],1.48,1.72,fy(),B,HULL,.0,det='panel'); p.prism([(-.26,5.30),(.26,5.30),(.20,5.86),(0,5.98),(-.20,5.86)],1.70,1.80,fy(),B,TEAM,.0)
        q=np.array([0,-1.36,0])@np.array([[np.cos(np.radians(45+90*k)),-np.sin(np.radians(45+90*k)),0],[np.sin(np.radians(45+90*k)),np.cos(np.radians(45+90*k)),0],[0,0,1.]])
        if k%2==0: p.at(q[0],q[1],5.48,45+90*k-28,.86); gun(p,0,0,0)
        else: p.at(q[0]*1.03,q[1]*1.03,5.46,45+90*k-20,.80); pod(p,0,0,0)
    p.at()
JOB={'hq':(hq,'headquarter_upgrade_human','building_realm_mechhq','headquarter_main',SZ),'tower':(tower,'tower_upgrade_human','building_realm_mechtower','tower_main',SZ)}
idx=lambda m,p:[i for i,x in enumerate(p['infos']) if x['magic']==m][0]
def main(job):
    f,name,tx,occn,size=JOB[job]; os.makedirs(D,exist_ok=True); p=XP(); f(p); C=fin(p); oc=load_static(f'{CUR}building_realm_{occn}.drs'); V=[np.array([[-9,-9,0],[9,-9,0],[9,9,0],[-9,9,0.]])]; F=[np.array([[0,1,2],[0,2,3]])]; o=4
    for k in oc: V.append(k['V'][:,[0,2,1]].astype(float)); F.append(k['F'][:,::-1].astype(int)+o); o+=len(k['V'])
    if job=='tower': V,F=V[:1],F[:1]                                                                    # our parts enclose the shaft: only the ground shades
    uv=bakeset(C,size,tx,dict(V=np.concatenate(V),F=np.concatenate(F))); m=conv(dict(split(C,uv),lowV=C['lowV'],lowF=C['lowF'],lowb=C['lowb']))
    V=np.c_[m['V'],m['N'],m['UV']].astype('<f4'); F=np.array(m['F']); a,b,d=V[F[:,0],:3],V[F[:,1],:3],V[F[:,2],:3]; bad=(np.cross(b-a,d-a)*V[F,3:6].mean(1)).sum(1)<0; F[bad]=F[bad][:,::-1]; print(job,'tris',len(F),'verts',len(V),'flipped',bad.sum(),'box',V[:,:3].min(0).round(2),V[:,:3].max(0).round(2)); assert len(V)<65535
    tw=drsc.parse(rd(REF)); tm=tw['payload'][idx(-1900395636,tw)]; s=nativemesh.split_mesh(tm,36); mn,mx=V[:,:3].min(0),V[:,:3].max(0); bb=struct.pack('<6f',*mn,*mx); t=lambda i,n:struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    mf=struct.pack('<iii',1314189598,0,1)+bb+struct.pack('<ii',len(V),len(F))+F.astype('<u2').tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+tm[s['mat_start']:s['tex_start']]+struct.pack('<i',2)+t(1684432499,tx+'_col')+t(1936745324,tx+'_spec')+tm[s['tex_end']:]
    q=drsc.parse(rd(f'{BX}building_realm_{name}.drs')); pl=dict(q['payload']); pl[idx(-1900395636,q)]=mf; gb=bytearray(tw['payload'][idx(100449016,tw)]); ob=bytearray(tw['payload'][idx(-933519637,tw)]); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv): x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>.1 else max(0,mn[1]),mx[2] if z>0 else mn[2],w)
    c,hh=(mn+mx)/2,(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-hh[2],hh[0],0,0,0,-hh[1],0,*c); pl[idx(100449016,q)]=bytes(gb); pl[idx(-933519637,q)]=bytes(ob); open(f'{D}/building_realm_{name}.drs','wb').write(drsc.build(q,pl))
    im=Image.open(f'{WORK}/{tx}_col.png').convert('RGB'); dds_tools.write_dds(im,f'{D}/{tx}_col.dds','DXT1'); s=np.array(Image.open(f'{WORK}/{tx}_spec.png').convert('RGB')).astype(float); s=np.clip(s*.8,0,58); s[(np.array(im)[...,2]>225)&(np.array(im)[...,0]<120)]=20
    dds_tools.write_dds(Image.fromarray(s.astype('u1')).resize((size//2,size//2),Image.BOX),f'{D}/{tx}_spec.dds','DXT1')
if __name__=='__main__': [main(j) for j in(sys.argv[1:] or JOB)]
