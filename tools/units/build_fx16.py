"""Realm spells in the sci-fi style: Field Tech (264 heal), Arc Gunship (263 shock), Breacher (259 thunder strike), Living Star (152 divine bolt).
Every file keeps header, sound and length of the original effect. Helpers are in fxkit.py. Sizes of billboards are full metres."""
from fxkit import *
COL=dict(violet=((104,30,190),(244,214,255)),cyan=((20,120,235),(232,252,255)),orange=((190,46,0),(255,226,130)),gold=((206,120,10),(255,246,196)),black=((8,8,12),(40,42,50)),rock=((44,38,34),(118,104,92)),pink=((190,40,130),(255,214,240)),white=((180,196,214),(255,255,255)))
U={k:(i+.5)/8 for i,k in enumerate(COL)}
y=np.linspace(0,1,64)[:,None,None]; im=np.concatenate([np.broadcast_to(np.array(a)*(1-y)+np.array(b)*y,(64,16,3)) for a,b in COL.values()],1); al=np.full((64,128),255)
for s,k in(('col',1.),('spec',.30)): dds_tools.write_dds(Image.fromarray(np.dstack([im*k,al]).astype('u1')),f'{D}/{TX}_{s}.dds','DXT3')
rng=np.random.default_rng(16)
# ---------------------------------------------------------------- meshes
def tube(g,P,R,u,v=.9,n=4):
    """bent tube through the points P with the radii R"""
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; A=np.cross(T,[.31,.92,.23]); A/=np.linalg.norm(A,axis=1)[:,None]; B=np.cross(T,A)
    rg=lambda i,j:P[i]+R[i]*(np.cos(TAU*j/n)*A[i]+np.sin(TAU*j/n)*B[i])
    for i in range(len(P)-1):
        for j in range(n): o=np.cos(TAU*(j+.5)/n)*A[i]+np.sin(TAU*(j+.5)/n)*B[i]; g.quad([rg(i,j),rg(i,j+1),rg(i+1,j+1),rg(i+1,j)],[(u,v)]*4,o)
def jag(a,b,n,amp,z=1.):
    """broken line from a to b; amp = sideways metres, z = same for the length axis"""
    t=np.linspace(0,1,n+1)[:,None]; P=np.asarray(a,float)*(1-t)+np.asarray(b,float)*t; k=np.sin(np.pi*t[:,0])**.5; P[:,:2]+=rng.normal(0,amp,(n+1,2))*k[:,None]; P[1:-1,2]+=rng.normal(0,.018*z,n-1); return P
LEN=7.                                                                       # typical casting distance: long things get round sections there
def unitlen(g,f): g.V=[np.array([v[0],v[1],v[2]/LEN]) for v in g.V]; g.N=[(lambda q:q/np.linalg.norm(q))(np.array([n[0],n[1],n[2]*LEN])) for n in g.N]; g.save(f)
def arc(name,seed,amp=.24,r=.050,forks=6):
    global rng; rng=np.random.default_rng(seed); g=G(); P=jag((0,0,0),(0,0,LEN),17,amp,8.); tube(g,P,[r*(.6+.4*np.sin(np.pi*min(1,i/12+.12))) for i in range(len(P))],U['cyan'],.93)
    for i in sorted(rng.choice(np.arange(2,15),forks,replace=False)):
        a=rng.uniform(0,TAU); l=rng.uniform(.45,.95); Q=jag(P[i],P[i]+[np.cos(a)*l,np.sin(a)*l,rng.uniform(.5,1.3)],6,.10,3.); tube(g,Q,np.linspace(r*.6,.004,7),U['cyan'],.55,3)
    unitlen(g,name)
for i,q in enumerate((3,11,24)): arc(f'ME_RealmFx_Arc{"ABC"[i]}',q)
def cage(name,seed,n=7):
    """short arcs crawling over a body: capsule of radius .55, 1.7 high, centre 0"""
    global rng; rng=np.random.default_rng(seed); g=G()
    for _ in range(n):
        a,h=rng.uniform(0,TAU),rng.uniform(-.75,.6); da,dh=rng.choice([-1,1])*rng.uniform(.8,1.7),rng.uniform(-.7,.8); t=np.linspace(0,1,8); A=a+da*t+rng.normal(0,.11,8); H=np.clip(h+dh*t+rng.normal(0,.07,8),-.9,.95); rr=(.60+rng.normal(0,.06,8))*np.sqrt(np.clip(1-(np.abs(H)/1.15)**4,.2,1)); tube(g,np.stack([rr*np.cos(A),H,rr*np.sin(A)],1),np.r_[.006,np.full(6,.024),.006],U['cyan'],.95,3)
    g.save(name)
cage('ME_RealmFx_CageA',5); cage('ME_RealmFx_CageB',9)
g=G(); g.lathe([(-.5,0,.98),(-.46,.5,.80),(.46,.5,.80),(.5,0,.98)],U['violet'],8); g.save('ME_RealmFx_Beam')     # radius .5, length 1
g=G()
for k in(0,.5):                                                              # two threads around the beam
    t=np.linspace(0,1,61); a=TAU*(4*t+k); tube(g,np.stack([.20*np.cos(a)*np.sin(np.pi*np.clip(t*1.02+.02,0,1))**.4,.20*np.sin(a)*np.sin(np.pi*np.clip(t*1.02+.02,0,1))**.4,(t-.5)*LEN],1),np.full(61,.028),U['pink' if k else 'violet'],.50,4)
unitlen(g,'ME_RealmFx_Helix')
def bot(g,c,s,a=0.):
    """nanobot: dark hexagon body, glowing belt, four legs"""
    c=np.asarray(c,float); M_=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
    X_=np.array([[1,0,0],[0,0,1],[0,1,0.]])@M_; g.lathe([(-.5*s,0,.3),(-.42*s,.55*s,.3),(-.12*s,.72*s,.7)],U['black'],6,c,X_); g.lathe([(-.12*s,.74*s,.95),(.12*s,.74*s,.95)],U['violet'],6,c,X_); g.lathe([(.12*s,.72*s,.9),(.42*s,.5*s,.7),(.5*s,0,.7)],U['white'],6,c,X_)
    for i in range(4): e=np.array([np.cos(TAU*(i+.5)/4),0,np.sin(TAU*(i+.5)/4)])@M_; tube(g,[c+e*.6*s,c+e*1.25*s+[0,.25*s,0],c+e*1.6*s-[0,.55*s,0]],[.09*s,.07*s,.02*s],U['black'],.8,3)
g=G()
for i in range(7): a=TAU*i/7; bot(g,(np.cos(a)*(.78+.12*(i%2)),(-.62,.10,.62,-.2,.42,-.45,.75)[i],np.sin(a)*(.78+.12*(i%2))),.085,a)
g.save('ME_RealmFx_Swarm')
g=G(); bot(g,(0,0,0),1.); g.save('ME_RealmFx_Bot')
def band(g,r0,r1,h0,h1,u,v0,v1,a0,a1,n):
    """piece of a flat ring with a box profile, y up"""
    P=lambda a,r,h:np.array([r*np.cos(a),h,r*np.sin(a)])
    for i in range(n):
        a,b=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n; m=(a+b)/2; e=np.array([np.cos(m),0,np.sin(m)])
        for q,o,v in(((P(a,r0,h1),P(b,r0,h1),P(b,r1,h1),P(a,r1,h1)),(0,1,0),v1),((P(a,r0,h0),P(b,r0,h0),P(b,r1,h0),P(a,r1,h0)),(0,-1,0),v0),((P(a,r1,h0),P(b,r1,h0),P(b,r1,h1),P(a,r1,h1)),e,v1),((P(a,r0,h0),P(b,r0,h0),P(b,r0,h1),P(a,r0,h1)),-e,v0)): g.quad(q,[(u,v)]*4,np.array(o,float))
g=G()                                                                         # hologram ring: broken outer band, inner ticks, radius 1
for i in range(6): band(g,.93,1.0,-.018,.018,U['violet'],.30,.50,TAU*(i+.08)/6,TAU*(i+.86)/6,5)
for i in range(24): band(g,.80,.87 if i%4 else .91,-.010,.010,U['pink'],.35,.55,TAU*(i+.36)/24,TAU*(i+.64)/24,1)
g.save('ME_RealmFx_Holo')
def wave(name,u,teeth=0,h=.16):
    """shock wave, radius 1, y up: steep outside, long slope inside, optional flame teeth"""
    g=G(); n=48; T=lambda i:h*(1+(.9 if teeth and i%2 else 0)); P=lambda i,r,y_:np.array([r*np.cos(TAU*i/n),y_,r*np.sin(TAU*i/n)])
    for i in range(n): e=np.array([np.cos(TAU*(i+.5)/n),0,np.sin(TAU*(i+.5)/n)]); g.quad([P(i,.70,0),P(i+1,.70,0),P(i+1,.95,T(i+1)),P(i,.95,T(i))],[(u,.02),(u,.02),(u,.62),(u,.62)],[0,1,0]-.4*e); g.quad([P(i,1.,0),P(i+1,1.,0),P(i+1,.95,T(i+1)),P(i,.95,T(i))],[(u,.25),(u,.25),(u,.80),(u,.80)],e+[0,.3,0])
    g.save(name)
g=G()                                                                         # golden orbit: ring with rays, radius 1
for i in range(8): band(g,.94,1.0,-.022,.022,U['gold'],.25,.60,TAU*(i+.05)/8,TAU*(i+.95)/8,5)
for i in range(16):
    a=TAU*i/16; e=np.array([np.cos(a),0,np.sin(a)]); f=np.array([-np.sin(a),0,np.cos(a)]); L_=1.22 if i%2 else 1.12
    for sg in(1,-1): g.tri([e*1.0+f*.035,e*1.0-f*.035,e*L_],[(U['gold'],.5)]*2+[(U['gold'],.95)],np.array([0,sg,0.]))
g.save('ME_RealmFx_Orbit')
wave('ME_RealmFx_WaveSun',U['gold'],1); wave('ME_RealmFx_WaveHot',U['orange'],1,.13)
g=G(); r_=np.random.default_rng(4)
for i in range(11):                                                           # broken ground: slabs leaning out, hot edges below
    a=TAU*i/11+r_.normal(0,.12); d=.62+.42*(i%2)+r_.normal(0,.05); t=r_.uniform(.35,.75); hh=r_.uniform(.38,.72)*(1.1 if i%2==0 else .75); w=r_.uniform(.16,.27); up=np.array([np.cos(a)*np.sin(t),np.cos(t),np.sin(a)*np.sin(t)]); X_=np.cross(up,[0,0,1.]) if abs(up[2])<.9 else np.cross(up,[1.,0,0]); X_/=np.linalg.norm(X_); M_=np.array([X_,np.cross(up,X_),up]); c=np.array([np.cos(a)*d,0,np.sin(a)*d])
    
    def slab(zs,u,vv,top=None):                                               # wedge: wide, thin, broken slanted top
        q=lambda x,y_,z:np.array([x,y_,z])@M_+c; w2,d2=w*1.25,w*.55; Z=lambda x:zs[1]*(1+(sl*x/w2 if top else 0)); C_=[(-w2,-d2),(w2,-d2*.8),(w2*.9,d2),(-w2*.85,d2*.9)]
        for k in range(4): (x0,y0),(x1,y1)=C_[k],C_[(k+1)%4]; tp=.80 if top else 1.; g.quad([q(x0,y0,zs[0]),q(x1,y1,zs[0]),q(x1*tp,y1*tp,Z(x1)),q(x0*tp,y0*tp,Z(x0))],[(u,vv[0])]*2+[(u,vv[1])]*2,np.array([(x0+x1)/2,(y0+y1)/2,0])@M_)
        if top: g.quad([q(x*.8,y_*.8,Z(x)) for x,y_ in C_],[(u,vv[2])]*4,np.array([0,0,1.])@M_)
    sl=r_.uniform(-.35,.35); slab((-.2,hh*.22),U['orange'],(.0,.35)); slab((hh*.20,hh*1.1),U['rock'],(.05,.45,.95),1)
g.save('ME_RealmFx_Slabs')
# ---------------------------------------------------------------- pictures: white shapes, tinted by the Color track
N=256; Y,X2=np.mgrid[0:N,0:N]; P=(X2-127.5)/127.5; Q=(Y-127.5)/127.5; R=np.hypot(P,Q); A=np.arctan2(Q,P); gs=lambda d,s:np.exp(-(d/s)**2)
def pic(f,a): a=np.clip(a,0,1); im=Image.fromarray(np.dstack([np.clip(a*1.25,0,1)*255]*3+[a*255]).astype('u1')); dds_tools.write_dds(im,f'{D}/{f}.dds','DXT5'); im.save(f'{D}/{f}.png')
IN=R<.985
pic('BB_RealmFx_Ring',(gs(R-.88,.024)+.40*gs(R-.82,.09)*(R<.90)+.7*gs(R-.70,.012)*(np.abs(((A/(TAU/16))%1)-.5)<.30)+.12*np.clip((R-.3)/.5,0,1)*(R<.88))*IN)
pic('BB_RealmFx_Star',(gs(R,.10)+.40*gs(R,.24)+sum(np.clip(1-np.abs(P*np.cos(t)+Q*np.sin(t))/L,0,1)**1.4*gs(P*np.sin(t)-Q*np.cos(t),.022*np.clip(1-R,.05,1)) for t,L in [(0,.97),(np.pi/2,.80)]+[(np.pi/6*k,.5) for k in(1,2,4,5)]))*IN)
bx=lambda w,l:np.clip((w-np.abs(P))/.05,0,1)*np.clip((l-np.abs(Q))/.05,0,1); by=lambda w,l:np.clip((w-np.abs(Q))/.05,0,1)*np.clip((l-np.abs(P))/.05,0,1); cr=np.maximum(bx(.19,.62),by(.19,.62)); ci=np.maximum(bx(.09,.52),by(.09,.52)); pic('BB_RealmFx_Cross',(cr-.45*ci+.30*gs(np.minimum(np.hypot(np.maximum(np.abs(P)-.19,0),np.maximum(np.abs(Q)-.62,0)),np.hypot(np.maximum(np.abs(Q)-.19,0),np.maximum(np.abs(P)-.62,0))),.14))*IN)
def cut(a0,o): c,s=np.cos(a0),np.sin(a0); u,v=P*c+Q*s,-P*s+Q*c-o-.10*(P*c+Q*s)**2; w=.055*np.clip(1-(u/.92)**2,0,1); t=1+.55*(((u*13)%1)-.5)*2; return gs(v,w*t+1e-3)*(np.abs(u)<.92)+.35*gs(v,.13)*np.clip(1-(u/.9)**2,0,1)
pic('BB_RealmFx_Cut',(cut(.78,0.)+cut(-.78,0.))*IN)
V=(1-Q)/2; pic('BB_RealmFx_Sunbeam',np.clip(V*40,0,1)*np.clip((1-V)*3.5,0,1)*(gs(P,.09)+.55*gs(P,.24)+.22*gs(P,.45)+.35*gs(np.abs(P)-.42,.018)+.22*gs(np.abs(P)-.62,.012))*np.clip((1-np.abs(P))*6,0,1))
hx=lambda s:np.minimum.reduce([np.abs(((P*np.cos(t)+Q*np.sin(t))*s)%1-.5) for t in(0,np.pi/3,2*np.pi/3)])
sect=lambda n,w:np.abs(((A/(TAU/n))%1)-.5)<w
pic('DE_RealmFx_Med',(gs(R-.93,.014)+.8*gs(R-.84,.030)*sect(24,.22)+gs(R-.60,.012)+.9*np.maximum(np.clip((.095-np.abs(P))/.02,0,1)*np.clip((.36-np.abs(Q))/.02,0,1),np.clip((.095-np.abs(Q))/.02,0,1)*np.clip((.36-np.abs(P))/.02,0,1))+.45*np.clip(1-hx(6)/.035,0,1)*(R>.62)*(R<.80)+.14*gs(R,.6))*IN)
pic('DE_RealmFx_Sun',(gs(R-.94,.012)+gs(R-.42,.014)+.45*gs(R-.30,.10)+np.clip(1-np.abs(((A/(TAU/16))%1)-.5)*TAU/16*R/(.075*np.clip((.90-R)/.42,0,1)+1e-3),0,1)**.5*(R>.46)*(R<.90)+.6*gs(R-.83,.02)*sect(48,.25)+.18*gs(R,.6))*IN)
def lines(seed,n,wd,rough,fork):
    """radial cracks or lightning burnt into the ground"""
    from PIL import ImageDraw
    r=np.random.default_rng(seed); im=Image.new('L',(512,512)); q=ImageDraw.Draw(im)
    def go(x,yy,a,l,w):
        while l>0 and w>.8:
            s=r.uniform(14,26); a+=r.normal(0,rough); u,v=x+np.cos(a)*s,yy+np.sin(a)*s; q.line((x,yy,u,v),fill=255,width=int(round(w))); x,yy=u,v; l-=s; w*=.93
            if r.random()<fork: go(x,yy,a+r.choice([-1,1])*r.uniform(.5,1.),l*.55,w*.65)
    for i in range(n): go(256,256,TAU*(i+r.uniform(-.25,.25))/n,r.uniform(190,238),wd)
    b=np.asarray(im.filter(ImageFilter.GaussianBlur(1)).resize((256,256))).astype(float)/255; g_=np.asarray(im.filter(ImageFilter.GaussianBlur(14)).resize((256,256))).astype(float)/255; return b+1.1*g_
pic('DE_RealmFx_Cracks',(lines(2,9,13,.34,.22)+.9*gs(R,.16))*np.clip((.98-R)/.12,0,1)); pic('DE_RealmFx_Volt',(lines(8,13,5,.42,.34)+.5*gs(R,.12))*np.clip((.98-R)/.12,0,1))
# ---------------------------------------------------------------- shared
VI,PK,VW=(.62,.26,1.),(1.,.42,.86),(.95,.84,1.); CY,BL,CW=(.22,.78,1.),(.06,.26,1.),(.90,.98,1.); OR,RD,OW=(1.,.44,.06),(.85,.12,.0),(1.,.88,.56); GO,AM,GW=(1.,.70,.16),(1.,.42,.04),(1.,.95,.72)
HR,HL,B='SpellCastHand_R','SpellCastHand_L','SpellHit'; seen=lambda t0,t1,s:[(0,Z3)]+([(t0,Z3)] if t0>0 else [])+[(t0+.012,s),(t1,s),(t1+.012,Z3)]
smoke=lambda n,L,t0,t1,s0,s1,num=8,p=(0,.2,0),geo=(.3,.15,.3),a=.35,c=(.10,.09,.09):em(n,L,c,num,24,t0,t1,s0,s1,p,geo,2,(0,.35,0),(.1,.05,.1),sp=.7,a=a,bm=5)
# ---------------------------------------------------------------- Field Tech, heal
TIP=(0,0,-1.25)
put('Repair_Cast','rts_heal_cast',[decal('sign','DE_RealmFx_Med',VI,.0,.97,3.0,turn=1.),mesh('holo','ME_RealmFx_Holo',S(''),[(0,(0,.15,0)),(.5,(0,1.9,0)),(.99,(0,.15,0))],[(0,(e0,)*3),(.12,(.95,1,.95)),(.88,(.95,1,.95)),(.98,Z3)],turn=TAU/2,t=.9),
 ring('gather',S(HR),VI,.05,.55,1.5,.2,TIP),ring('gather2',S(HR),PK,.40,.92,1.5,.2,TIP),flash('core',S(HR),VW,.40,.98,1.2,TIP),em('glow',S(HR),VI,5,4,0,.98,.45,.70,TIP,a=.7,sp=.6),em('crosses',S('',1),VI,7,0,0,.95,.20,.34,(0,.3,0),(.75,.1,.75),3,(0,.40,0),(.04,.05,.04),sp=.7,c2=PK,res='BB_RealmFx_Cross.dds',div=0),lamp(S(HR),VI,0,.98,4.,TIP)])
bt=lambda n,t0,t1,x,y_:mesh(n,'ME_RealmFx_Bot',fl(HR),[(0,(x,y_,.10)),(t0+.001,(x,y_,.10)),(t1,(x*.3,y_*.3,.95))],[(0,Z3),(t0+.001,Z3),(t0+.02,(.10,.10,.018)),(t1,(.10,.10,.018)),(t1+.02,Z3)],TAU,t=.6)
put('Repair_Beam','rts_heal_resolve',[mesh('beam','ME_RealmFx_Beam',fl(HR),[(0,(0,0,.5))],[(0,(e0,e0,.98)),(.06,(.10,.10,.98)),(.20,(.075,.075,.98)),(.40,(.11,.11,.98)),(.60,(.075,.075,.98)),(.78,(.10,.10,.98)),(.88,(e0,e0,.98))]),mesh('helix','ME_RealmFx_Helix',fl(HR),[(0,(0,0,.5))],[(0,(e0,e0,.96)),(.08,(1,1,.96)),(.76,(1,1,.96)),(.88,(e0,e0,.96))],TAU,t=.45),
 em('halo',fl(HR),VI,30,4,0,.86,.42,.62,(0,0,.02),(.02,.02,0),5,(0,0,.19),a=.50,sp=1.6,c2=PK),em('stream',fl(HR),VW,20,55,0,.86,.26,.12,(0,0,.02),(.16,.16,0),5,(0,0,.19),a=.9,sp=2.2,c2=PK)]+[bt(f'bot{i}',.02+.11*i,.34+.11*i,x,q) for i,(x,q) in enumerate(((.34,.16),(-.30,.24),(.05,.40),(.32,-.06),(-.22,.34)))]+[flash('muzzle',S(HR),VW,.0,.80,1.1,TIP),ring('recoil',S(HR),PK,.0,.35,.3,1.7,TIP),lamp(S(HR),VI,0,.85,4.,TIP)])
put('Repair_Hit','rts_heal_hit',[decal('sign','DE_RealmFx_Med',VI,.0,.95,3.0,turn=1.2)]+[mesh(f'holo{i}','ME_RealmFx_Holo',S(''),[(0,(0,h0,0)),(.25,(0,h1,0)),(.5,(0,h0,0)),(.75,(0,h1,0)),(.98,(0,h0,0))],[(0,Z3),(.05,(s,1.2,s)),(.86,(s,1.2,s)),(.97,Z3)],turn=TAU/2*d,t=.6) for i,(h0,h1,s,d) in enumerate(((.12,2.0,1.0,1),(2.0,.12,.82,-1)))]+[
 mesh('swarm','ME_RealmFx_Swarm',S(B),[(0,(0,-.5,0)),(.5,(0,.15,0)),(.98,(0,-.2,0))],[(0,(2.2,)*3),(.12,(1.,1.,1.)),(.80,(.92,)*3),(.97,Z3)],turn=TAU,t=.75),em('crosses',S('',1),VI,10,0,0,.92,.24,.40,(0,.2,0),(.60,.1,.60),4,(0,.42,0),(.03,.06,.03),sp=.55,c2=PK,res='BB_RealmFx_Cross.dds',div=0),
 em('weld',S(B),VW,9,55,.04,.85,.24,.06,geo=(.35,.6,.35),F=3,var=(.3,.3,.3),grav=(0,-.2,0),sp=1.6,c2=PK),em('glow',S(B),VI,6,4,0,.92,1.1,1.5,geo=(.15,.4,.15),a=.32,sp=.5),ring('done',S(B),VW,.80,.97,.5,2.8),lamp(S(''),VI,0,.95,4.5)]); stretch('Repair_Hit',2)
# ---------------------------------------------------------------- Arc Gunship, shock
CT=(0,0,.30)
def flick(f,L,T,s,p=(0,0,0),r0=0.,ax=2):
    """mesh that is only there during the time slots T, turned to another angle each time"""
    K=[(0,Z3)]
    for a,b in T: K+=[(max(a,.001),Z3),(max(a,.001)+.008,s),(b,s),(b+.008,Z3)]
    m=mesh('arc'+f[-1]+str(int(T[0][0]*100)),f,L,[(0,p)],K); r=lambda k:tuple(r0+2.1*k if j==ax else 0. for j in range(3)); return key(m,'Rotate',[(0,r(0))]+[q for k,(a,b) in enumerate(T[1:],1) for q in((a-.004,r(k-1)),(a,r(k)))])
put('Arc_Cast','rts_shock_cast',[flick('ME_RealmFx_CageA',S(HR),[(.0,.12),(.26,.38),(.52,.62),(.74,.98)],(.80,.60,.80),CT,ax=1),flick('ME_RealmFx_CageB',S(HR),[(.12,.26),(.38,.52),(.62,.74),(.82,.98)],(.95,.70,.95),CT,1.,1),ring('gather',S(HR),CY,.03,.48,2.4,.3,CT),ring('gather2',S(HR),CY,.38,.92,2.8,.3,CT),flash('core',S(HR),CW,.35,.98,2.6,CT),em('glow',S(HR),CY,7,4,0,.98,.9,1.6,CT,a=.8,sp=.6,c2=BL),em('sparks',S(HR),CW,14,55,0,.98,.05,.24,CT,(.7,.7,.7),2,sp=1.1,c2=CY),lamp(S(HR),CY,0,.98,5.,CT)])
F_=fl(HR); put('Arc_Bolt','rts_shock_resolve',[flick('ME_RealmFx_ArcA',F_,[(0,.07),(.20,.27),(.40,.45)],(1.,1.,1.)),flick('ME_RealmFx_ArcB',F_,[(.05,.14),(.27,.34),(.48,.54)],(1.1,1.1,1.),r0=1.2),flick('ME_RealmFx_ArcC',F_,[(.12,.22),(.33,.41)],(1.1,1.1,1.),r0=2.6),
 em('halo',F_,CY,40,4,0,.58,.55,.85,(0,0,.02),(.05,.05,0),5,(0,0,.20),a=.50,sp=2.6,c2=BL),em('beads',F_,CW,24,55,0,.62,.30,.10,(0,0,.02),(.18,.18,0),5,(0,0,.20),(.05,.05,.02),a=.9,sp=2.8,c2=CY),flash('muzzle',S(HR),CW,.0,.50,2.4,CT),ring('recoil',S(HR),CY,.0,.36,.4,2.6,CT),lamp(S(HR),CY,0,.6,6.,CT)])
put('Arc_Hit','rts_shock_hit',[decal('burn','DE_RealmFx_Volt',CY,.0,.90,4.2,turn=0.),flick('ME_RealmFx_CageA',S(B),[(.02,.12),(.22,.32),(.44,.52),(.66,.72)],(1.25,1.15,1.25),ax=1),flick('ME_RealmFx_CageB',S(B),[(.10,.22),(.32,.44),(.54,.62),(.76,.82)],(1.35,1.2,1.35),r0=1.4,ax=1),
 flash('flash',S(B),CW,.0,.32,3.6),flash('flash2',S(B),CY,.30,.62,2.2),ring('ring',S(B),CY,.0,.26,.6,3.2,k=.6),em('sparks',S(B,1),CW,20,55,0,.85,.30,.07,geo=(.25,.4,.25),F=6,dr=(0,.12,0),var=(.42,.35,.42),grav=(0,-.35,0),sp=1.3,c2=CY),em('glow',S(B),BL,6,4,0,.80,1.3,1.8,geo=(.1,.3,.1),a=.55,sp=.7),smoke('smoke',S(B,1),.25,.95,.5,1.2,6),lamp(S(''),CY,0,.85,6.)])
# ---------------------------------------------------------------- Breacher, thunder strike
def saw(sl): L=S(sl); p=(0,0,-.55); return [em('hot'+sl[-1],L,OR,8,4,.0,.98,.45,.75,p,(.05,.05,.42),a=.75,sp=.8,c2=RD),em('spray'+sl[-1],S(sl,1),OW,18,55,.05,.98,.26,.05,p,(.06,.06,.40),6,(0,.20,0),(.34,.30,.34),(0,-.45,0),sp=1.7,c2=OR),flash('flare'+sl[-1],L,OW,.55,.98,1.5,p)]
put('Slam_Start','effect_thunderstrike_initial',saw(HR)+saw(HL)+[decal('heat','DE_RealmFx_Cracks',OR,.10,.98,2.6,turn=0.),em('heatup',S('',1),OR,10,26,.15,.98,.35,.75,(0,.1,0),(.45,.05,.45),4,(0,.32,0),(.05,.05,.05),sp=.9,a=.6,c2=RD,rot=.3),smoke('exhaust',S(B,1),.0,.95,.35,1.0,10,(0,.7,.25),(.25,.05,.1),.45),lamp(S(''),OR,0,.98,4.5)])
put('Slam_Hit','effect_divinebolt_hit',[board('cut','BB_RealmFx_Cut',S(B),[(0,(0,0,0))],[(0,(1.6,)*3),(.06,(3.0,)*3),(.40,(3.4,)*3)],[(0,OW),(.10,OW),(.20,OR),(.42,(0,0,0))]),flash('flash',S(B),OW,.0,.26,3.4),em('sparks',S(B,1),OW,26,55,0,.85,.34,.07,geo=(.12,.12,.12),F=7,dr=(0,.18,0),var=(.45,.38,.45),grav=(0,-.42,0),sp=1.2,c2=OR),em('fire',S(B,1),OR,10,26,.0,.60,.7,1.3,geo=(.2,.25,.2),F=3,dr=(0,.25,0),var=(.12,.1,.12),sp=1.,a=.75,c2=RD,rot=.3)])
put('Slam_Impact','effect_divinebolt_impact',[decal('cracks','DE_RealmFx_Cracks',OR,.0,.98,5.2,turn=0.),mesh('slabs','ME_RealmFx_Slabs',S(''),[(0,(0,-.9,0)),(.07,(0,.05,0)),(.66,(0,0,0)),(.98,(0,-1.1,0))],[(0,(1.15,1.,1.15)),(.10,(1.3,1.1,1.3)),(.94,(1.3,1.1,1.3)),(.98,Z3)]),mesh('wave','ME_RealmFx_WaveHot',S(''),[(0,(0,.03,0))],[(0,(.4,1.6,.4)),(.30,(2.5,1.3,2.5)),(.42,(2.9,e0,2.9)),(.43,Z3)]),
 em('fire',S('',1),OR,16,26,.0,.70,.8,1.6,(0,.25,0),(.7,.1,.7),4,(0,.32,0),(.14,.12,.14),sp=.9,a=.75,c2=RD,rot=.3),em('embers',S('',1),OW,20,55,.0,.95,.24,.06,(0,.2,0),(.9,.1,.9),5,(0,.45,0),(.18,.2,.18),(0,-.12,0),sp=.9,c2=OR),smoke('smoke',S('',1),.15,.98,.9,2.2,10,geo=(.8,.1,.8)),lamp(S(''),OR,0,.95,8.)])
# ---------------------------------------------------------------- Living Star, divine bolt
def blade(sl): L=S(sl); p=(0,0,-1.9); return [em('blade'+sl[-1],L,GO,14,4,0,.98,.75,1.1,p,(.12,.05,1.6),a=.55,sp=.7,c2=AM),em('motes'+sl[-1],S(sl,1),GW,14,55,0,.98,.30,.06,p,(.2,.1,1.7),3,(0,.3,0),(.15,.15,.15),sp=1.,c2=GO)]
SU=(0,2.2,0); put('Sun_Cast','effect_divinebolt_cast_titan',[decal('sign','DE_RealmFx_Sun',GO,.0,.98,8.5,turn=1.2)]+blade(HR)+blade(HL)+[]+[mesh(f'orbit{i}','ME_RealmFx_Orbit',S(''),[(0,(0,y0,0)),(t1,(0,3.4,0)),(.99,(0,3.4,0))],[(0,Z3)]+([(t0,Z3)] if t0 else [])+[(t0+.05,(3.4,2.5,3.4)),(t1,(.9,2.,.9)),(t1+.02,Z3)],turn=TAU/3*(-1)**i,t=.8) for i,(t0,t1,y0) in enumerate(((0,.42,.2),(.22,.66,.2),(.46,.93,.2)))]+[flash('core',S(B),GW,.45,.98,5.2),em('rise',S('',1),GW,26,55,0,.98,.34,.08,(0,.2,0),(2.6,.1,2.6),5,(0,.62,0),(.04,.08,.04),sp=.6,c2=GO),lamp(S(''),GO,0,.98,11.,(0,3.,0))]); stretch('Sun_Cast',2)
put('Sun_Release','effect_divinebolt_resolve_titan',[decal('sign','DE_RealmFx_Sun',GO,.0,.80,9.5,turn=.5),mesh('wave','ME_RealmFx_WaveSun',S(''),[(0,(0,.04,0))],[(0,(.8,2.6,.8)),(.38,(4.6,1.8,4.6)),(.52,(5.4,e0,5.4)),(.53,Z3)]),flash('flash',S(B),GW,.0,.42,7.),em('embers',S('',1),GW,24,55,0,.95,.36,.08,(0,.2,0),(1.2,.1,1.2),7,(0,.25,0),(.5,.2,.5),(0,-.15,0),sp=.9,c2=AM),lamp(S(''),GO,0,.8,12.,(0,3.,0))])
W_,H_=4.6,26.; bm=lambda n,w,c,K:board(n,'BB_RealmFx_Sunbeam',S(''),[(0,(0,H_/2-.2,0))],[(t,(w*k,H_,1.)) for t,k in K],c,0,1)
put('Sun_Beam','effect_divinebolt_impact',[bm('beam',W_,[(0,GO),(.30,GO),(.55,AM),(.80,(0,0,0))],((0,.12),(.08,1.),(.45,.85),(.80,.10))),bm('core',W_*.42,[(0,GW),(.40,GW),(.68,(0,0,0))],((0,.2),(.08,1.),(.45,.9),(.70,.10))),decal('sign','DE_RealmFx_Sun',GO,.0,.98,7.2,turn=.8),
 mesh('wave','ME_RealmFx_WaveSun',S(''),[(0,(0,.04,0))],[(0,Z3),(.05,(.5,2.2,.5)),(.40,(3.6,1.6,3.6)),(.54,(4.3,e0,4.3)),(.55,Z3)]),mesh('wave2','ME_RealmFx_WaveSun',S(''),[(0,(0,.04,0))],[(0,Z3),(.24,Z3),(.25,(.5,1.4,.5)),(.60,(2.8,1.1,2.8)),(.74,(3.3,e0,3.3)),(.75,Z3)]),flash('flash',S(''),GW,.03,.40,6.5,(0,1.0,0)),
 em('column',S('',1),GW,26,55,.05,.95,.40,.10,(0,.3,0),(1.1,.2,1.1),8,(0,.70,0),(.08,.15,.08),sp=.9,c2=GO),em('fire',S('',1),GO,16,26,.05,.75,1.1,2.0,(0,.4,0),(1.0,.2,1.0),4,(0,.40,0),(.15,.1,.15),sp=.9,a=.75,c2=AM,rot=.3),lamp(S(''),GO,0,.95,13.,(0,2.5,0))])
put('Sun_Hit','effect_divinebolt_hit',[flash('flash',S(B),GW,.0,.34,3.4),em('sparks',S(B,1),GW,22,55,0,.85,.34,.08,geo=(.15,.2,.15),F=6,dr=(0,.2,0),var=(.40,.35,.40),grav=(0,-.28,0),sp=1.2,c2=GO),em('flames',S(B,1),GO,10,26,.05,.85,.75,.30,(0,-.3,0),(.28,.3,.28),4,(0,.40,0),(.08,.05,.08),sp=.9,a=.75,c2=AM,rot=.2)])
print({f[15:-4]:sum(int(x) for x in re.findall(r'particles="(\d+)"',open(D+'/'+f,encoding='latin1').read())) for f in sorted(os.listdir(D)) if f.endswith('.xml')}); print('files',len([f for f in os.listdir(D) if not f.endswith('.png')]))
