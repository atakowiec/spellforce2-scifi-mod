"""Pact magic (Void Cult): void bolts, soul fire, frost shards, ember bolts, shadow strikes, rifts. Every file keeps header, sound and length of the original effect.
Flight between caster and target: Link span="1" stretches local z from 0 (caster) to 1 (target); x and y stay metres. Time of a key = index * track length."""
from fx import *; import fx,sys; from sf2fig import *; import dds_tools; from PIL import Image,ImageFilter
D=OUT+'/fx14'; os.makedirs(D,exist_ok=True); PF=os.path.join(HERE,'..','..','extracted','pactfx')+'/'; fx.FX=PF; TAU=2*np.pi
# ---------------------------------------------------------------- meshes, all along z, centre 0, tip symmetrical
class G:
    def __init__(s): s.V=[];s.N=[];s.U=[];s.F=[]
    def tri(s,p,uv,out):
        p=np.asarray(p,float); n=np.cross(p[1]-p[0],p[2]-p[0]); l=np.linalg.norm(n)
        if l<1e-9: return
        n/=l; fl=n@out<0; n=-n if fl else n; b=len(s.V); s.V+=list(p); s.N+=[n]*3; s.U+=list(uv); s.F.append([b,b+2,b+1] if fl else [b,b+1,b+2])
    def quad(s,q,uv,out): s.tri([q[0],q[1],q[2]],[uv[0],uv[1],uv[2]],out); s.tri([q[0],q[2],q[3]],[uv[0],uv[2],uv[3]],out)
    def lathe(s,P,u,n=8,c=(0,0,0),M=np.eye(3)):
        """P = (z, radius, v)"""
        for a in range(len(P)-1):
            for i in range(n):
                q=[np.array([r*np.cos(TAU*j/n),r*np.sin(TAU*j/n),z])@M+c for z,r,j in((P[a][0],P[a][1],i),(P[a][0],P[a][1],i+1),(P[a+1][0],P[a+1][1],i+1),(P[a+1][0],P[a+1][1],i))]
                o=np.array([np.cos(TAU*(i+.5)/n),np.sin(TAU*(i+.5)/n),0.])@M; s.quad(q,[(u,P[a][2])]*2+[(u,P[a+1][2])]*2,o)
    def blade(s,a0,u,r0,r1,L,tw,n=7,th=.018):
        """curved crescent fin around the core"""
        for i in range(n):
            def ring(k): t=k/n; z=(t-.5)*L; w=np.sin(np.pi*t)**.8; a=a0+tw*(t-.5); e=np.array([np.cos(a),np.sin(a),0]); f=np.array([-np.sin(a),np.cos(a),0]); I=e*r0*(.35+.65*w)+[0,0,z]; O=e*(r0*.35+(r1-r0*.35)*w)+[0,0,z]; return I-f*th*w,O,I+f*th*w,f
            A,B=ring(i),ring(i+1); s.quad([A[0],A[1],B[1],B[0]],[(u,.55),(u,.98),(u,.98),(u,.55)],-A[3]); s.quad([A[2],A[1],B[1],B[2]],[(u,.55),(u,.98),(u,.98),(u,.55)],A[3])
    def save(s,f):
        V=np.array(s.V,'f4'); F=np.array(s.F); write_static(X+'me_arrow.drs',f'{D}/{f}.drs',dict(V=V,N=np.array(s.N,'f4'),UV=np.clip(np.array(s.U,'f4'),.02,.98),F=F,lowV=V,lowF=F),'TX_PactFx_col','TX_PactFx_spec')
        w=load_static(f'{D}/{f}.drs')[0]; a,b,c=(w['V'][w['F'][:,q]] for q in range(3)); print(f,'tris',len(w['F']),'winding ok',((np.cross(b-a,c-a)*w['N'][w['F'][:,0]]).sum(1)>0).mean(),w['V'].min(0).round(2),w['V'].max(0).round(2))
U=dict(void=.0625,soul=.1875,ice=.3125,ember=.4375,shadow=.5625,black=.6875); COL=dict(void=((58,10,120),(236,196,255)),soul=((6,84,44),(214,255,232)),ice=((44,120,200),(236,252,255)),ember=((150,24,0),(255,226,130)),shadow=((120,6,60),(255,190,224)),black=((4,1,8),(26,8,44)))
y=np.linspace(0,1,64)[:,None,None]; im=np.concatenate([np.broadcast_to(np.array(COL[k][0])*(1-y)+np.array(COL[k][1])*y,(64,16,3)) for k in U]+[np.zeros((64,32,3))],1); al=np.full((64,128),255)
for s,k in(('col',1.),('spec',.35)): dds_tools.write_dds(Image.fromarray(np.dstack([im*k,al]).astype('u1')),f'{D}/TX_PactFx_{s}.dds','DXT3')
def bolt(kind,f,core=True,nb=3):
    g=G(); u=U[kind]
    if core: g.lathe([(-.5,0,.2),(-.30,.075,.2),(0,.105,.6),(.30,.075,.2),(.5,0,.2)],U['black'],8)
    for i in range(nb): g.blade(TAU*i/nb,u,.095,.215,1.0,1.9)
    g.save(f)
bolt('void','ME_PactFx_VoidBolt')
g=G(); g.lathe([(-.5,0,.9),(-.2,.5,.9),(.2,.5,.9),(.5,0,.9)],U['void'],5); g.save('ME_PactFx_VoidThread')
g=G(); g.lathe([(-.5,0,.9),(-.2,.5,.9),(.2,.5,.9),(.5,0,.9)],U['soul'],5); g.save('ME_PactFx_SoulThread')
g=G(); g.lathe([(np.sin(a)*.5,np.cos(a)*.5,.3) for a in np.linspace(-np.pi/2,np.pi/2,8)],U['black'],14); g.save('ME_PactFx_Hole')
g=G(); g.lathe([(-.5,0,.98),(-.16,.105,.55),(.10,.125,.35),(.5,0,.98)],U['ice'],5); g.save('ME_PactFx_IceShard')
g=G(); rng=np.random.default_rng(8)
for i in range(9):                                                            # crown of ice, y up
    a=TAU*i/9+rng.normal(0,.12); t=.62 if i%2 else .30; h=(.95 if i%2 else 1.5)*(.85+.3*rng.random()); r=.13+.04*rng.random(); up=np.array([np.cos(a)*np.sin(t),np.cos(t),np.sin(a)*np.sin(t)]); X_=np.cross(up,[0,0,1.]); X_/=np.linalg.norm(X_); M_=np.array([X_,np.cross(up,X_),up]); g.lathe([(-.1,r*.8,.05),(h*.62,r,.55),(h,0,1)],U['ice'],5,np.array([np.cos(a)*.42,0,np.sin(a)*.42]),M_)
g.save('ME_PactFx_IceCrown')
g=G(); g.lathe([(-.62,0,.98),(-.36,.10,.75),(-.05,.13,.25),(.55,0,.05)],U['ember'],6)
for i in range(3): g.blade(TAU*i/3,U['ember'],.11,.24,1.0,1.3)
g.save('ME_PactFx_EmberBolt')
# ---------------------------------------------------------------- pictures: white shapes, tinted by the Color track
N=256; Y,X2=np.mgrid[0:N,0:N]; P=(X2-127.5)/127.5; Q=(Y-127.5)/127.5; R=np.hypot(P,Q); A=np.arctan2(Q,P); gs=lambda d,s:np.exp(-(d/s)**2)
def pic(f,a,n=N): a=np.clip(a,0,1)*(R<.985); im=Image.fromarray(np.dstack([np.clip(a*1.25,0,1)*255]*3+[a*255]).astype('u1')); dds_tools.write_dds(im,f'{D}/{f}.dds','DXT5'); im.save(f'{D}/{f}.png')
pic('BB_PactFx_Ring',gs(R-.86,.028)+.42*gs(R-.80,.10)*(R<.88)+.16*np.clip((R-.35)/.5,0,1)*(R<.86))
pic('BB_PactFx_Star',gs(R,.10)+.35*gs(R,.26)+sum(np.clip(1-np.abs(P*np.cos(t)+Q*np.sin(t))/L,0,1)**1.5*gs(P*np.sin(t)-Q*np.cos(t),.020*np.clip(1-R,0.05,1)) for t,L in [(0,.97),(np.pi/2,.97)]+[(np.pi/4,.55),(-np.pi/4,.55)]))
def cres(cx,cy,r,w,a0,span): d=np.hypot(P-cx,Q-cy); a=(np.arctan2(Q-cy,P-cx)-a0+np.pi)%TAU-np.pi; k=np.clip(1-(a/span)**2,0,1); return gs(np.maximum(d-r,0)*1.,.012)*gs(np.minimum(d-r,0),w*k+1e-3)*(k>0)*k**.35
pic('BB_PactFx_Slash',sum(cres(-.75+o*.24,.55+o*.06,1.05,.075,-.62,.62-.08*abs(o-1)) for o in(0,1,2)))
soul=gs(np.hypot(P/.40,(Q+.30)/.36),.95)+np.clip(1-np.abs(P-.10*np.sin(Q*5))/np.clip(.36*(1-(Q+.2)/1.1),.01,1),0,1)**.7*(Q>-.3)*np.clip(1-(Q+.2)/1.05,0,1); eyes=sum(gs(np.hypot((P-o)/.095,(Q+.32)/.13),.8) for o in(-.15,.15))+gs(np.hypot(P/.075,(Q+.04)/.13),.8); pic('BB_PactFx_Soul',soul*(1-.95*np.clip(eyes,0,1)))
k9=np.abs(((A/(TAU/9))%1)-.5)*TAU/9*R; blade9=np.clip(1-k9/(.062*np.clip((R-.24)/.16,0,1)*np.clip((.66-R)/.26,0,1)+1e-3),0,1)**.35*(R>.24)*(R<.66); tick=gs(R-.81,.040)*(np.abs(((A/(TAU/27))%1)-.5)<.17)   # nine blades around the void
pic('DE_PactFx_Rune',gs(R-.93,.014)+gs(R-.71,.011)+.7*tick+.85*blade9+gs(R-.20,.012)+.30*gs(R-.93,.06)+.16*gs(R,.45))
# ---------------------------------------------------------------- elements
raw=lambda f:open(PF+f+'.xml',encoding='latin1',newline='').read(); ELT=lambda f,p:[e for e in elements(raw(f)) if re.search(p,e)][0]
def nm(b,n): return re.sub(r'name="[^"]*"',f'name="{n}"',b,count=1)
def key(b,n,K,length=1.,mode='Clamp'):
    v=lambda x:' '.join(f'value{i+1}="{q:.8f}"' for i,q in enumerate(x)) if isinstance(x,(tuple,list)) else f'value="{x:.8f}"'
    o=f'<Track type="{n}" length="{length:.8f}" dim="TimeElapsed" mode="{mode}">'+''.join(f'\r\n      <Entry index="{t:.8f}" {v(x)} />' for t,x in K)+'\r\n    </Track>'
    b,c=re.subn(r'<Track type="'+re.escape(n)+r'"[^>]*>.*?</Track>',lambda m:o,b,flags=re.S); assert c==1,(n,c); return b
def lk(b,parent='',slot='',dest='None',world=0,aim=0,span=0,floor=0): b,c=re.subn(r'<Link [^>]*/>',f'<Link parent="{parent}" slot="{slot}" destinationslot="{dest}" world="{world}" floor="{floor}" node="0" aim="{aim}" span="{span}" />',b); assert c==1; return b
S=lambda slot,world=0:dict(parent='Source' if slot else '',slot=slot,world=world)
fl=lambda slot,parent='Source':dict(parent=parent,slot=slot,dest='SpellHit',aim=int(parent!='Source'),span=1)
e0=1e-4; Z3=(e0,)*3; mu=lambda c,k:tuple(q*k for q in c)
ME=ELT('effect_lifetap_cast','name="spirale 1"'); BB=ELT('effect_lifetap_hit','name="skull"'); DE=ELT('effect_lifetap_cast','name="floor"'); LI=ELT('effect_pain_tower_hit','type="Light"'); EM=ELT('effect_lifetap_cast','name="hand left"')
def mesh(n,f,L,Tk,Sk,spin=0,rot=(0,0,0),t=.5):
    b=nm(lk(ME.replace('ME_Spirale.drs',f+'.drs'),**L),n); b=key(b,'Translate',Tk); b=key(b,'Scale',Sk); b=key(b,'Color',[(0,(1,1,1))]); return key(b,'Rotate',[(0,rot),(.99,(rot[0],rot[1],rot[2]+spin))],t,'Loop' if spin else 'Clamp')
def board(n,f,L,Tk,Sk,Ck,rot=0):
    b=nm(lk(BB.replace('BB_Skull.dds',f+'.dds'),**L),n); b=tr(b,Shape=0,Rotate=(0,0,rot),AlignY=0. if f.endswith('Soul') else 1.); Sk=[(t,tuple(x*.55 for x in v)) for t,v in Sk]   # Scale = half the size in metres; AlignY 1 = faces the camera
    return key(key(key(b,'Translate',Tk),'Scale',Sk),'Color',Ck)
def ring(n,L,c,t0,t1,s0,s1,p=(0,0,0),k=1.): return board(n,'BB_PactFx_Ring',L,[(0,p)],[(0,(s0,)*3),(t0,(s0,)*3),(t1,(s1,)*3)],[(0,(0,0,0)),(t0,(0,0,0)),(t0+.02,mu(c,k)),(t0+(t1-t0)*.4,mu(c,k*.8)),(t1,(0,0,0))])
def flash(n,L,c,t0,t1,s,p=(0,0,0)): return board(n,'BB_PactFx_Star',L,[(0,p)],[(0,(s*.4,)*3),(t0,(s*.4,)*3),(t0+.05,(s,)*3),(t1,(s*.55,)*3)],[(0,(0,0,0)),(max(t0-.01,.001),(0,0,0)),(t0+.02,c),(t1,(0,0,0))])
def decal(n,c,t0,t1,size,p=(0,0,0),floor=0,turn=1.5): b=nm(lk(DE.replace('DE_Lifetap.dds','DE_PactFx_Rune.dds'),floor=floor),n); b=tr(b,Color=c,Translate=p); b=key(b,'Rotate',[(0,(0,0,0)),(.99,(0,-turn,0))]); b=key(b,'Alpha',[(0,0.),(max(t0,.001),0.),(t0+.10,1.),(t1-.2,1.),(t1,0.)]); return key(b,'Size',[(0,size*.35),(t0+.18,size),(.99,size)])
def lamp(L,c,t0,t1,rng,p=(0,1.2,0)): b=tr(lk(LI,**L),Color=c,Translate=p,Radiance=1.); b=re.sub(r'range="[^"]*"',f'range="{rng:.8f}"',b,1); q='Light Range' if 'type="Light Range"' in b else None; return key(b,q,[(0,0.),(max(t0,.001),0.),(t0+.06,rng),(t1,0.)]) if q else b
def em(n,L,c,num,sh,t0,t1,s0,s1,p=(0,0,0),geo=(.02,.02,.02),F=0,dr=(0,0,0),var=(0,0,0),grav=(0,0,0),a=1.,sp=.9,bm=1,c2=None,rot=0,Tk=None,trail=0,res='std_particles.dds',div=3,sizes=None):
    """num particles; visible only between t0 and t1"""
    b=nm(lk(EM.replace('std_particles.dds',res),**L),n); b=re.sub(r'particles="\d+"',f'particles="{num}"',b,1)
    b=tr(b,Particles=num,Start_Color=c,End_Color=c2 or c,Shape=sh,Shape2=sh,Shape3=sh,Particle_Texture_Division=div,Particle_BlendMode=bm,Start_Size=s0,End_Size=s1,Force=F,Force_Direction=dr,Force_Variance=var,Force_Gravity=grav,Emitter_Geometry=geo,Speed_Factor=sp,Rotation_Speed=rot,Trail_Length=trail,Translate=p)
    b=key(b,'Start Alpha ',[(0,0. if t0>0 else a)]+([(t0,0.),(t0+.02,a)] if t0>0 else [])+[((t0+t1)/2,a),(t1,0.),(.99,0.)] if t1<9 else [(0,a)]); return key(b,'Translate',Tk) if Tk else b
def put(name,orig,els,root=None):
    s=raw(orig); h=s[:s.index('<Element')]
    if root: h,c=re.subn(r'(<Track type="Translate"[^>]*>\s*)<Entry [^>]*/>',lambda m:m[1]+'<Entry index="0.00000000" '+' '.join(f'value{i+1}="{q:.8f}"' for i,q in enumerate(root))+' />',h); assert c==1
    o=h+'\r\n  '.join(els)+'\r\n</Effect>'; M.parseString(o.encode('latin1')); open(f'{D}/Effect_PactFx_{name}.xml','w',encoding='latin1',newline='').write(o)
V1,V2,VH=(.62,.24,1),(.30,.05,.70),(.92,.74,1); G1,G2,GH=(.20,1,.52),(.03,.50,.24),(.80,1,.90); I1,I2,IH=(.36,.78,1),(.10,.36,.95),(.90,.98,1); F1,F2,FH=(1,.46,.08),(.90,.14,.0),(1,.86,.50); M1,M2,MH=(1,.18,.55),(.60,.02,.30),(1,.76,.90)
# ---------------------------------------------------------------- flight
def flight(L,f,c,ch,t0=.0,t1=.24,sc=1.,ln=.075,thread=None,tag='',spin=TAU,lane=(0,0)):
    """mesh flies from z=0 to z=1, glow head and two fading echoes behind it, thin thread that closes after the shot"""
    a,b=(lane[0],lane[1],.05),(0,0,.97); z=lambda t:tuple(np.array(a)+(np.array(b)-a)*min(max((t-t0)/(t1-t0),0),1)); T=lambda d:[(0,a)]+([(t0+d,a)] if t0+d>0 else [])+[(t1+d,b)]
    o=[mesh('bolt'+tag,f,L,T(0),[(0,Z3 if t0>0 else (sc,sc,ln))]+([(t0,Z3),(t0+.01,(sc,sc,ln))] if t0>0 else [])+[(t1,(sc,sc,ln)),(t1+.01,Z3)],spin,t=.35)]
    for i,(d,s,k) in enumerate(((0,.95,.75),(.025,.70,.5),(.05,.48,.32))): o.append(em(f'glow{i}{tag}',L,c if i else tuple((np.array(c)+ch)/2),3,4,t0+d,t1+d+.015,s*sc,s*sc*.8,Tk=T(d),geo=(0,0,0),a=k,sp=.5))
    if thread: o.append(mesh('thread'+tag,thread,L,[(0,(0,0,.05))]+([(t0,(0,0,.05))] if t0>0 else [])+[(t1,(0,0,.5))],[(0,(.05*sc,.05*sc,.02)),(max(t0,.001),(.05*sc,.05*sc,.02)),(t1,(.05*sc,.05*sc,.95)),(t1+.16,(e0,e0,.95))]))
    return o
def void_hit(k=1.,t=.22,hole=.8): L=S('SpellHit'); return [lamp(S(''),V1,t,.75,5.*k),mesh('hole','ME_PactFx_Hole',L,[(0,(0,0,0))],[(0,Z3),(t,Z3),(t+.07,(hole*k,)*3),(t+.20,(hole*.85*k,)*3),(t+.36,Z3)]),ring('ring',L,V1,t,t+.42,.5*k,2.6*k),ring('rim',L,VH,t,t+.38,1.0*k,.25*k,k=.8),flash('flash',L,VH,t,t+.20,2.3*k),em('shards',L,V1,16,55,t,.80,.34*k,.10*k,geo=(.12,.12,.12),F=5,var=(.42*k,.42*k,.42*k),sp=1.3,c2=V2)]
HR='SpellCastHand_R'; HL='SpellCastHand_L'; tip=(0,0,-.93)
gather=lambda L,c,ch,p=(0,0,0),k=1.:[ring('gather',L,c,.05,.55,1.7*k,.2*k,p),ring('gather2',L,c,.40,.92,1.7*k,.2*k,p),flash('core',L,ch,.45,.98,1.1*k,p),em('glow',L,c,5,4,.0,.98,.55*k,.80*k,p,a=.7,sp=.6),em('motes',S(L['slot'],0),c,14,55,.0,.98,.05,.22*k,p,geo=(.5*k,.5*k,.5*k),F=3,dr=(0,.15,0),sp=.8,c2=ch)]
# Void Oracle (158): bolt out of the staff
put('Oracle_Cast','rts_pain_sorceress_cast',gather(S(HR),V1,VH,tip)+[lamp(S(HR),V1,0,.98,4.,tip)])
put('Oracle_Resolve','rts_pain_sorceress_resolve',flight(fl(HR),'ME_PactFx_VoidBolt',V1,VH,sc=1.4,ln=.085,thread='ME_PactFx_VoidThread')+[flash('muzzle',S(HR),VH,0.02,.22,1.7,tip),ring('recoil',S(HR),V1,.0,.30,.3,1.4,tip),lamp(S(HR),V1,0,.35,4.,tip)])
put('Void_Hit','rts_pain_hit',void_hit())
# Void Spire (102, with the Rune Ring 176): bigger bolt from the crystal, with the upgrade three of them
TW=fl('','Destination'); mz=lambda k:[flash('muzzle',S(''),VH,.02,.26,2.6*k),ring('recoil',S(''),V1,.0,.42,.6*k,3.0*k),em('charge',S(''),V1,5,4,0,.5,1.1*k,1.5*k,a=.7,sp=.6),lamp(S(''),V1,0,.5,8.,(0,0,0))]
put('Spire_Resolve','effect_pain_tower_resolve',flight(TW,'ME_PactFx_VoidBolt',V1,VH,sc=1.7,ln=.065,thread='ME_PactFx_VoidThread')+mz(1.),(0,5.8,0))
put('Spire_Hit','effect_pain_tower_hit',void_hit(1.2))
put('SpirePlus_Resolve','effect_pain_tower_resolve',flight(TW,'ME_PactFx_VoidBolt',V1,VH,sc=1.7,ln=.065,thread='ME_PactFx_VoidThread')+sum((flight(TW,'ME_PactFx_VoidBolt',V1,VH,t0=.05,t1=.30,sc=1.1,ln=.05,tag=t,lane=q)[:2] for t,q in(('L',(-.75,.35)),('R',(.75,.35)))),[])+mz(1.15),(0,5.8,0))
put('SpirePlus_Hit','effect_pain_tower_hit',void_hit(1.5,hole=.9))
# Void Herald (153): the void gathers in front of the mouth, then a heavy bolt
MO='Fig_mouth_EFFECT_END_tskel_a'; put('Herald_Cast','effect_pain_cast_titan',gather(S(MO),V1,VH,k=2.0)+[mesh('hole','ME_PactFx_Hole',S(MO),[(0,(0,0,0))],[(0,Z3),(.8,(.8,)*3),(.99,(.9,)*3)],t=1.),lamp(S(MO),V1,0,.98,8.,(0,0,0))])
q=D+'/Effect_PactFx_Herald_Cast.xml'; h=open(q,encoding='latin1',newline='').read(); open(q,'w',encoding='latin1',newline='').write(re.sub(r'length="1.00000000" (dim="TimeElapsed")',r'length="2.00000000" \1',h))   # this cast lasts 2 s
put('Herald_Resolve','effect_pain_resolve_titan',flight(fl(MO),'ME_PactFx_VoidBolt',V1,VH,sc=2.6,ln=.10,thread='ME_PactFx_VoidThread')+[flash('muzzle',S(MO),VH,.02,.30,3.4),ring('recoil',S(MO),V1,.0,.45,.8,4.0),lamp(S(MO),V1,0,.5,9.,(0,0,0))])
put('Herald_Hit','effect_pain_hit',void_hit(1.9))
# Soul Binder (257 drains life: souls fly from the target to the caster; 267 raises the dead)
def souls(L):
    o=[]
    for i,(t0,lx,ly) in enumerate(((.10,.35,.35),(.24,-.40,.15),(.38,.05,.55))):
        t1=t0+.42; K=[(0,(0,0,.97)),(t0,(0,0,.97)),((t0+t1)/2,(lx,ly,.5)),(t1,(0,0,.05))]
        o+=[em(f'soul{i}',L,GH,1,0,t0,t1+.03,.95,.75,Tk=K,geo=(0,0,0),sp=.25,res='BB_PactFx_Soul.dds',div=0,a=1.),em(f'wake{i}',L,G1,4,4,t0,t1+.04,.75,.95,Tk=[(a+(.02 if a else 0),b) for a,b in K],geo=(.03,.03,0),sp=.5,a=.45)]
    return o
gl=lambda k=1.:[em('hl',S(HL),G1,5,4,0,.9,.4*k,.6*k,a=.8,sp=.6),em('hr',S(HR),G1,5,4,0,.9,.55*k,.8*k,(0,0,-.95),a=.8,sp=.6)]
put('Soul_Cast','effect_lifetap_cast',[decal('rune',G1,.0,.95,3.6),lamp(S(''),G1,0,.95,5.)]+gl()+[em('motes',S('SpellHit',1),G1,14,55,0,.95,.26,.06,(0,-.6,0),(.7,.1,.7),3,(0,.35,0),(.05,.05,.05),sp=.7,c2=GH)])
put('Soul_Resolve','effect_lifetap_resolve',[mesh('thread','ME_PactFx_SoulThread',fl(HL),[(0,(0,0,.5))],[(0,(e0,e0,.95)),(.10,(.05,.05,.95)),(.70,(.04,.04,.95)),(.85,(e0,e0,.95))])]+souls(fl(HL))+gl(1.2))
put('Soul_Hit','effect_lifetap_hit',[ring('ring',S('SpellHit'),G1,.05,.60,2.3,.4),flash('flash',S('SpellHit'),GH,.05,.35,1.5),em('flames',S('SpellHit',1),G1,12,26,.05,.80,.75,.25,(0,-.4,0),(.28,.2,.28),4,(0,.40,0),(.06,.05,.06),sp=.9,a=.75,c2=G2,rot=.2),lamp(S(''),G1,.05,.8,4.)])
put('Raise_Cast','rts_raisedead_cast',[decal('rune',G1,.0,.95,4.4),lamp(S(''),G1,0,.95,6.)]+gl(1.2)+[em('motes',S('SpellHit',1),G1,16,55,0,.95,.28,.06,(0,-.6,0),(.9,.1,.9),3,(0,.40,0),(.05,.05,.05),sp=.7,c2=GH)])
put('Raise_Resolve','rts_raisedead_resolve',[decal('rune',G1,.0,.90,6.0,turn=.8),lamp(S(''),G1,0,.8,7.),ring('wave',S('SpellHit'),G1,.0,.55,.5,4.0),flash('flash',S('SpellHit'),GH,.02,.30,2.2)]+gl(1.4))
put('Raise_Hit','rts_resurrect_hit',[decal('rune',G1,.0,.95,2.8),lamp(S(''),G1,0,.95,4.),board('soul','BB_PactFx_Soul',S(''),[(0,(0,2.6,0)),(.70,(0,.9,0))],[(0,(1.3,)*3),(.70,(.8,)*3)],[(0,(0,0,0)),(.15,G1),(.55,GH),(.72,(0,0,0))]),em('flames',S('',1),G1,16,26,0,.95,.8,.25,(0,.15,0),(.40,.05,.40),5,(0,.42,0),(.05,.06,.05),sp=.8,a=.7,c2=G2,rot=.2)])
# Rime Fiend (268): three shards, then a crown of ice around the target
SC='SpellCast'; put('Frost_Cast','rts_freeze_cast',gather(S(SC),I1,IH,k=1.1)+[em('flakes',S(SC),IH,8,30,0,.98,.10,.30,geo=(.45,.45,.45),F=2,dr=(0,.1,0),sp=.7,rot=.3),lamp(S(''),I1,0,.98,5.)])
put('Frost_Resolve','rts_freeze_resolve',sum((flight(fl(SC),'ME_PactFx_IceShard',mu(I1,.6),mu(IH,.6),t0=t,t1=t+.22,sc=s,ln=.09,tag=str(i),lane=q)[:3] for i,(t,s,q) in enumerate(((0.,1.5,(0,0)),(.05,1.1,(-.45,.25)),(.09,1.1,(.45,.30))))),[])+[flash('muzzle',S(SC),IH,.02,.22,1.7),ring('recoil',S(SC),I1,0,.35,.3,1.8),lamp(S(''),I1,0,.4,5.)])
put('Frost_Hit','rts_freeze_hit',[mesh('crown','ME_PactFx_IceCrown',S('',1),[(0,(0,-.05,0))],[(0,Z3),(.20,Z3),(.28,(1.15,1.2,1.15)),(.34,(1.,1.,1.)),(.82,(1.,1.,1.)),(.96,(.9,e0,.9))]),ring('ring',S('SpellHit'),I1,.20,.58,.5,2.8),flash('flash',S('SpellHit'),IH,.20,.42,2.2),em('chips',S('SpellHit',1),IH,14,14,.20,.80,.20,.10,geo=(.1,.1,.1),F=5,var=(.45,.35,.45),grav=(0,-.25,0),sp=1.1,rot=1.),em('flakes',S('SpellHit',1),I1,8,30,.25,.95,.25,.18,geo=(.6,.5,.6),F=1,dr=(0,-.2,0),sp=.6,rot=.3),lamp(S(''),I1,.2,.8,5.)])
# Ember Fiend (157): a real projectile, tip towards -z
put('Ember_Cast','rts_fireball_gargoyle_cast',gather(S(SC),F1,FH,k=1.1)+[lamp(S(''),F1,0,.98,5.)])
put('Ember_Resolve','rts_fireball_gargoyle_resolve',[flash('muzzle',S(SC),FH,.02,.24,2.0),ring('recoil',S(SC),F1,0,.38,.4,2.2),em('sparks',S(SC),FH,12,55,0,.6,.24,.06,F=5,var=(.35,.35,.35),sp=1.3,c2=F2),lamp(S(''),F1,0,.45,5.)])
K9=lambda b:key(b,'Start Alpha ',[(0,b)]) ; T0='effect_fireball_trajectory'; pe=lambda pat,**k:tr(ELT(T0,f'name="{pat}"'),**k)
nn=lambda b,n:re.sub(r'particles="\d+"',f'particles="{n}"',tr(b,Particles=n),1)
MA=ELT(T0,'type="Light"'); mb=mesh('bolt','ME_PactFx_EmberBolt',S(''),[(0,(0,0,-.35))],[(0,(1.35,1.35,1.25))],TAU,t=.4)
put('Ember_Flight',T0,[nn(pe('Rauch',Start_Size=.22,End_Size=.75,Start_Color=(.12,.05,.02)),26),nn(pe('Feuertrail',Start_Size=.80,End_Size=.16,Start_Color=F1,End_Color=F2,Scale=(1.,1.,1.)),90),nn(pe('Kern Hell',Start_Size=.85,End_Size=.40,Shape=4,Shape2=4,Shape3=4,Start_Color=F1,End_Color=F2),18),tr(MA,Color=F1),mb])
put('Ember_Hit','rts_fireball_hit',[ring('ring',S('SpellHit'),F1,.0,.45,.6,3.2),flash('flash',S('SpellHit'),FH,.01,.26,2.8),em('fire',S('SpellHit',1),F1,22,26,.0,.70,.65,1.35,(0,-.2,0),(.25,.2,.25),4,(0,.22,0),(.18,.12,.18),sp=1.,a=.85,c2=F2,rot=.3),em('sparks',S('SpellHit',1),FH,18,55,0,.8,.26,.07,geo=(.1,.1,.1),F=6,dr=(0,.12,0),var=(.45,.40,.45),grav=(0,-.3,0),sp=1.2,c2=F2),em('smoke',S('SpellHit',1),(.10,.05,.03),8,24,.15,.95,.6,1.5,(0,.1,0),(.25,.15,.25),2,(0,.35,0),sp=.7,a=.35,bm=5),lamp(S(''),F1,0,.7,7.)])
# shadows: dark burst when they leave the smoke, three claw marks on the target
def leave(k): L=S('SpellHit'); return [ring('ring',L,M1,.0,.42,.4*k,2.4*k),em('smoke',S('SpellHit',1),(.10,.03,.09),12,24,.0,.70,.55*k,1.3*k,(0,-.3*k,0),(.3*k,.3*k,.3*k),2,(0,.25,0),(.2,.1,.2),sp=.9,a=.55,bm=5,rot=.2),em('motes',S('SpellHit',1),M1,14,55,0,.7,.24*k,.06*k,geo=(.3*k,.4*k,.3*k),F=4,dr=(0,.25,0),var=(.2,.2,.2),sp=1.2,c2=MH)]
def claw(k,L=None,p=(0,0,0)):
    L=L or S('SpellHit'); s=lambda n,t,r,z:board(n,'BB_PactFx_Slash',L,[(0,p)],[(0,(z*.7,)*3),(t+.001,(z*.7,)*3),(t+.08,(z,)*3),(t+.30,(z*1.1,)*3)],[(0,(0,0,0)),(t+.001,(0,0,0)),(t+.02,MH),(t+.10,M1),(t+.32,(0,0,0))],r)
    return [s('claw',.0,0.,2.3*k),s('claw2',.12,1.9,2.0*k),flash('flash',L,MH,.01,.18,1.5*k,p),em('drops',S(L['slot'],1),M1,14,55,0,.7,.26*k,.08*k,p,(.1,.1,.1),5,(0,.1,0),(.4*k,.35*k,.4*k),(0,-.3,0),sp=1.3,c2=M2)]
put('Reaper_Start','effect_shadowassasin_ml_initial',leave(.9)); put('Reaper_Hit','effect_shadowassasin_ml_hit',claw(1.))
put('Wing_Start','effect_shadowflyer_ml_initial',leave(1.2)); put('Wing_Hit','effect_shadowflyer_ml_hit',claw(1.2))
put('Devourer_Start','effect_shadowdestroyer_ml_initial',leave(1.8)); put('Devourer_Impact','effect_shadowdestroyer_ml_impact',[decal('rune',M1,.0,.70,6.0,turn=.5)]+claw(2.2,S(''),(0,1.1,0))+[ring('wave',S(''),M1,.0,.50,.8,6.0,(0,.6,0))])
# Rift Weaver (163): opens a rift for her brood
TT='tail_tip'; rw=lambda k:[em('tail',S(TT),V1,6,4,0,.95,.5*k,.8*k,a=.8,sp=.6),em('tailmotes',S(TT),VH,12,55,0,.95,.05,.22*k,geo=(.4,.4,.4),F=2,sp=.8,c2=V1),em('hand',S(HL),V1,5,4,0,.95,.45*k,.7*k,a=.7,sp=.6),lamp(S(''),V1,0,.95,6.)]
put('Rift_Cast','rts_demonicassistance_cast',rw(1.)+[ring('gather',S(TT),V1,.05,.55,1.8,.2),ring('gather2',S(TT),V1,.42,.95,1.8,.2)]); put('Rift_Resolve','rts_demonicassistance_resolve',rw(1.3)+[flash('flash',S(TT),VH,.02,.30,2.2),ring('ring',S(TT),V1,.0,.45,.4,2.8)])
put('Rift_Open','rts_demonicassistance_summon',[decal('rune',V1,.0,.98,5.0),mesh('hole','ME_PactFx_Hole',S(''),[(0,(0,.0,0))],[(0,Z3),(.25,(2.0,.5,2.0)),(.75,(2.2,.6,2.2)),(.98,Z3)],t=1.),ring('ring',S(''),V1,.15,.85,.8,4.2,(0,.8,0)),flash('flash',S(''),VH,.20,.55,3.0,(0,.9,0)),em('motes',S('',1),V1,24,55,0,.95,.30,.06,(0,.1,0),(1.1,.05,1.1),4,(0,.45,0),(.05,.1,.05),sp=.7,c2=VH),lamp(S(''),V1,0,.98,8.,(0,1.6,0))])
# Void Spire with the Abyss Crown (175): the gaze that uncovers hidden units
put('Gaze_Resolve','effect_uncovershadow_tower_resolve',[ring('ring',S(''),V1,.0,.55,.8,5.0,(0,5.8,0)),ring('ring2',S(''),VH,.15,.75,.6,3.6,(0,5.8,0)),flash('flash',S(''),VH,.02,.35,3.4,(0,5.8,0)),lamp(S(''),V1,0,.7,9.,(0,5.8,0))],(0,0,0))
put('Gaze_Flight','effect_uncover_shadow_trajectory',[nn(tr(ELT('effect_uncover_shadow_trajectory','name="Glow"'),Start_Color=V1,End_Color=V2,Start_Size=.9),24),nn(tr(ELT('effect_uncover_shadow_trajectory','name="Sparks"'),Start_Color=VH,End_Color=V1,Shape=55,Shape2=55,Shape3=55),40),mesh('hole','ME_PactFx_Hole',S(''),[(0,(0,0,0))],[(0,(.42,)*3)],t=1.)])
put('Gaze_Hit','effect_uncovershadow_tower_hit',[lamp(S('SpellHit'),V1,0,.8,6.,(0,.6,0)),ring('ring',S('SpellHit'),VH,.0,.50,3.0,.6),ring('ring2',S('SpellHit'),V1,.15,.70,.6,3.4),flash('flash',S('SpellHit'),VH,.02,.35,2.0),em('motes',S('SpellHit',1),VH,16,55,0,.9,.26,.06,geo=(.5,.6,.5),F=2,dr=(0,.3,0),sp=.9,c2=V1)])
print({f[14:-4]:sum(int(x) for x in re.findall(r'particles="(\d+)"',open(D+'/'+f,encoding='latin1').read())) for f in sorted(os.listdir(D)) if f.endswith('.xml')}); print('files',len([f for f in os.listdir(D) if not f.endswith('.png')]))
