"""Realm Titan (unit 80) = Living Star: plates of black armour around a small sun, spinning halo, three planets (crystal, magma, metal) in orbit, two star blades."""
from titan_concepts import *; from magma import fig_drrs,stat,lowseg,dds_tools; import titan_concepts as TC
UD=OUT+'/titan'; UT='texture_realm_livingstar'; os.makedirs(UD,exist_ok=True); HALO='special_1_l'; PLAN=('special_1_r','cloth_rear_1_l','cloth_rear_1_r'); HC=A3(0,.55,3.75); OC=A3(0,0,3.45); OR=2.25; PR=(.27,.30,.25)
GR=[['pelvis','spine_3','spine_5','head',HALO,*PLAN],[b+s for _,s in SD for b in('upper_arm','lower_arm','wrist')],[b+s for _,s in SD for b in('hip','knee','ankle')]+[f'{p}_{i}{s}' for _,s in SD for p in('cloth_front','cloth_side') for i in(1,2,3)],[f'{w}_{b}{s}' for w in('up_wing','low_wing') for _,s in SD for b in('elbow','index_1','index_2','middle_1')]]
def atlas_star():
    """RUNE tile becomes four small tiles: crystal, magma / metal, ring"""
    c,e=[x.copy() for x in DK._A['S']]; T=T2; h=T//2; oy,ox=(RUNE//4)*T,(RUNE%4)*T; q,x_=DK._A['Q'],DK.at('X'); g=lambda A,k:np.asarray(Image.fromarray(A[0][(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]).resize((h,h),Image.BOX)).astype(float); ge=lambda A,k:np.asarray(Image.fromarray(A[1][(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]).resize((h,h),Image.BOX))
    H=DK._A['H']; m=g(H,BODY); y=np.mgrid[0:h,0:h][0]/h; m[(np.abs(y-.5)<.05)]=(110,220,255); me=np.zeros((h,h,3)); me[np.abs(y-.5)<.05]=(110,220,255)
    for (i,j),im,em in(((0,0),g(q,BODY)*1.1,g(q,BODY)*.35),((0,1),g(x_,CRACK),ge(x_,CRACK)),((1,0),m,me),((1,1),g(DK._A['S'],TRIM),np.zeros((h,h,3)))):
        s=(slice(oy+i*h,oy+(i+1)*h),slice(ox+j*h,ox+(j+1)*h)); c[s]=np.dstack([np.clip(im,0,255),np.zeros((h,h))]).astype('u1'); e[s]=np.dstack([np.clip(em,0,255),np.full((h,h),255)]).astype('u1')
    return np.ascontiguousarray(c),np.ascontiguousarray(e)
DK._A['S']=atlas_star()
def textures():
    col,em=DK._A['S']; T=T2; c=col[...,:3].astype(float); sp=np.zeros((2*T,4*T,4)); sp[...,3]=255
    for k,v in {BODY:64,DARK:26,TEAM:36,TRIM:92,GLOW:10,CRACK:46,RUNE:40,ALT:8}.items(): sp[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]=v
    y,x=(TEAM//4)*T,(TEAM%4)*T; t=c[y:y+T,x:x+T].mean(2); u=c.copy(); u[y:y+T,x:x+T]=np.clip(t/np.percentile(t,60)*214,0,255)[...,None]; sp[y:y+T,x:x+T,3]=0; f=lambda a,s:Image.fromarray(np.clip(a,0,255).astype('u1')).resize(s,Image.BOX)
    dds_tools.write_dds(f(u,(2048,1024)),f'{UD}/{UT}_col.dds','DXT1'); dds_tools.write_dds(f(sp,(1024,512)),f'{UD}/{UT}_spec.dds','DXT3')
def ball(m,c,r,sub,n=9,k=5):
    P=lambda i,j:c+r*A3(np.cos(2*np.pi*i/n)*np.sin(np.pi*j/k),np.sin(2*np.pi*i/n)*np.sin(np.pi*j/k),np.cos(np.pi*j/k)); U=lambda i,j:((sub[1]+.04+.92*i/n)/2,(sub[0]+.04+.92*j/k)/2)
    for j in range(k):
        for i in range(n): Q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]; Q=[Q[0],Q[2],Q[3]] if j==0 else Q[:3] if j==k-1 else Q; m.face([P(*a) for a in Q],[U(*a) for a in Q],RUNE,c,m.b)
def pface(m,P,sub,c): m.face(P,[((sub[1]+a)/2,(sub[0]+b)/2) for a,b in((.06,.06),(.94,.06),(.94,.94),(.06,.94))[:len(P)]],RUNE,c,m.b)
def pc(i): a=2*np.pi*i/3; return OC+A3(np.sin(a)*OR,-np.cos(a)*OR,0)
def feather(m,p,an,L,i,q):
    a=np.radians(an); d=A3(np.cos(a),0,np.sin(a)); u=A3(-d[2],0,d[0])*q; o=p+d*.22+A3(0,.02*(i-2),0); fr=(o,d,u,A3(0,-1,0)); L*=.98; w=.31
    m.prism([(0,-w*.35),(L*.25,-w*.5),(L*.75,-w*.42),(L,0),(L*.75,w*.42),(L*.2,w*.5),(0,w*.3)],-.045,.045,fr,CRACK if i in(1,3) else BODY,.8); m.prism([(L*.06,w*.54),(L*.76,w*.47),(L*1.04,0),(L*.76,w*.30),(L*.08,w*.36)],-.06,.06,fr,TRIM,.9); m.prism([(-.12,-.05),(L*.62,-.035),(L*.80,0),(L*.62,.035),(-.12,.05)],-.07,.07,fr,GLOW,.9)
def star_():
    S=star()[0][1]; keep=[i for i,b in enumerate(S.B)]
    M=N_(); 
    # reuse every concept face except wings, ring and breast plates, which are rebuilt below
    skip=[]; F=[]; 
    for f in S.F:
        b=S.B[f[0]]; V=np.array([S.V[i] for i in f]); 
        if 'wing' in b: continue
        if b=='spine_5' and V[:,1].min()>.50 and np.hypot(V[:,0],V[:,2]-3.75).min()>.80: continue
        F.append(f)
    M.V,M.N,M.B,M.UV,M.F=S.V,S.N,S.B,S.UV,F; m=M
    for w,s,q in ALLW:
        A=((86,1.6),(66,1.85),(45,1.9),(24,1.7),(4,1.4)) if w=='up_wing' else ((20,1.6),(0,1.75),(-20,1.75),(-42,1.55),(-64,1.3))
        for i,((an,L),b) in enumerate(zip(A,('index_2','index_1','index_1','middle_1','elbow'))): m.b=f'{w}_{b}{s}'; feather(m,m.P(m.b),an if q>0 else 180-an,L,i,q)
    m.b='spine_5'
    for q in(-1,1): m.prism([(q*.22,3.36),(q*.46,3.46),(q*.68,3.80),(q*.46,4.02),(q*.26,3.86)],.56,.63,FYz(0,0,0),CRACK,.9); m.prism([(q*.17,3.92),(q*.46,4.09),(q*.74,3.81),(q*.68,3.74),(q*.45,3.99),(q*.20,3.84)],.52,.66,FYz(0,0,0),TRIM,.97)
    m.prism([(-.30,3.36),(.30,3.36),(.40,3.80),(0,4.0),(-.40,3.80)],.58,.66,(A3(0,0,0),A3(-1,0,0),UP,A3(0,1,0)),TEAM,.9); m.b=HALO
    for i in range(16):
        a=i*np.pi/8; R=1.12; m.shard(HC+A3(np.sin(a)*R,0,np.cos(a)*R)*1.,HC+A3(np.sin(a)*(R+(.52 if i%2==0 else .26)),0,np.cos(a)*(R+(.52 if i%2==0 else .26))),.10,TRIM if i%2==0 else GLOW,HALO,4,fl=.6); a2=a+np.pi/8; m.prism([(-.17,-.035),(.17,-.035),(.17,.035),(-.17,.035)],-.03,.03,(HC+A3(np.sin((a+a2)/2)*R,0,np.cos((a+a2)/2)*R),A3(np.cos((a+a2)/2),0,-np.sin((a+a2)/2)),A3(np.sin((a+a2)/2),0,np.cos((a+a2)/2)),A3(0,-1,0)),TRIM if i%2 else BODY)
    for i,b in enumerate(PLAN):
        m.b=b; c=pc(i); r=PR[i]
        if i==0:
            ball(m,c,r*.86,(0,0),8,4)
            for k,(x,y,z) in enumerate(((0,0,1),(.9,.2,.3),(-.8,.4,.4),(.2,-.9,.3),(-.3,-.5,-.8),(.5,.6,-.6),(-.2,.9,.1))): d=n_((x,y,z)); s=n_(np.cross(d,A3(.3,.5,.8))); t=np.cross(d,s); o=c+d*r*.7; [pface(m,[o+(s*np.cos(g)+t*np.sin(g))*r*.30,o+(s*np.cos(g+2.09)+t*np.sin(g+2.09))*r*.30,o+d*r*(.95 if k else 1.25)],(0,0),o) for g in(0,2.09,4.19)]
        if i==1: ball(m,c,r,(0,1),9,5)
        if i==2:
            ball(m,c,r,(1,0),9,5); X=n_((1,0,.35)); Y=A3(0,1,0); ang=[2*np.pi*k/12 for k in range(12)]
            for a,a2 in zip(ang,ang[1:]+ang[:1]): Q=[c+(X*np.cos(g)+Y*np.sin(g))*rr for g,rr in((a,r*1.35),(a2,r*1.35),(a2,r*1.95),(a,r*1.95))]; [pface(m,Q,(1,1),c+n_(np.cross(X,Y))*z) for z in(-1,1)]
    lowseg(m,(0,0,2.5),(0,0,4.6),.62,'spine_5')
    for q,s in SD: lowseg(m,'hip'+s,'knee'+s,.26,'hip'+s); lowseg(m,'knee'+s,'ankle'+s,.26,'knee'+s); lowseg(m,'upper_arm'+s,'lower_arm'+s,.22,'upper_arm'+s); lowseg(m,'lower_arm'+s,'wrist'+s,.22,'lower_arm'+s); [lowseg(m,f'{w}_elbow{s}',f'{w}_index_2{s}',.3,f'{w}_index_1{s}') for w in('up_wing','low_wing')]
    return m
def blade_():
    m=sword(3.7,.25,(DARK,TRIM),BODY,GLOW,ALT,.50); z=FZ(); [m.prism([(q*.30,-.30),(q*.62,-.52),(q*.70,-.86),(q*.50,-.60),(q*.26,-.46)],-.05,.05,z,GLOW,.8) for q in(-1,1)]; m.rock((0,-.26,0),(.13,.13,.15),ALT,2,.05); return m
def skel_():
    raw=bytearray(fig_chunks(TD+'figure_human_titan.drs')['skel']); k=Skel(bytes(raw))
    for b,p in((HALO,HC),*((b,OC) for b in PLAN)):
        for j,v in enumerate(((1,0,0),(0,1,0),(0,0,1),(-p[0],-p[2],-p[1]))): struct.pack_into('<3f',raw,12+64*k.idx[b]+16*j,*v)
    return bytes(raw)
if __name__=='__main__':
    raw=skel_(); textures(); m=star_(); fig_drrs(m,Skel(raw),UD+'/figure_realm_livingstar.drs',GR,raw,UT); stat(blade_(),UD+'/weapon_realm_starblade.drs',UT+'_col',UT+'_spec')
