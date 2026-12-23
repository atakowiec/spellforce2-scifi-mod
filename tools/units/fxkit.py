"""Builder for spell effects: meshes along z (class G) and effect elements copied from original files. Taken out of build_fx14.py so that other spell sets can use it.
Set D (output folder), PF (originals), TX (palette texture) and PRE (picture prefix) through setup() first.
Flight between caster and target: Link span="1" stretches local z from 0 (caster) to 1 (target); x and y stay metres. Time of a key = index * track length."""
from fx import *; import fx; from sf2fig import *; import dds_tools; from PIL import Image,ImageFilter
D=OUT+'/fx16'; PF=os.path.join(HERE,'..','..','extracted','realmfx')+'/'; TX='TX_RealmFx'; PRE='BB_RealmFx_'; os.makedirs(D,exist_ok=True); fx.FX=PF; TAU=2*np.pi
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
        V=np.array(s.V,'f4'); F=np.array(s.F); write_static(PF+'me_arrow.drs',f'{D}/{f}.drs',dict(V=V,N=np.array(s.N,'f4'),UV=np.clip(np.array(s.U,'f4'),.02,.98),F=F,lowV=V,lowF=F),TX+'_col',TX+'_spec')
        w=load_static(f'{D}/{f}.drs')[0]; a,b,c=(w['V'][w['F'][:,q]] for q in range(3)); print(f,'tris',len(w['F']),'winding ok',((np.cross(b-a,c-a)*w['N'][w['F'][:,0]]).sum(1)>0).mean(),w['V'].min(0).round(2),w['V'].max(0).round(2))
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
def mesh(n,f,L,Tk,Sk,spin=0,rot=(0,0,0),t=.5,turn=0):
    """spin = around z, turn = around y (upright things), radians per t seconds"""
    b=nm(lk(ME.replace('ME_Spirale.drs',f+'.drs'),**L),n); b=key(b,'Translate',Tk); b=key(b,'Scale',Sk); b=key(b,'Color',[(0,(1,1,1))]); return key(b,'Rotate',[(0,rot),(.99,(rot[0],rot[1]+turn,rot[2]+spin))],t,'Loop' if spin or turn else 'Clamp')
def board(n,f,L,Tk,Sk,Ck,rot=0,upright=0):
    """upright=1: AlignY 0, turns only around the vertical axis (original rays, candles, lightning); 0: AlignY 1, always faces the camera (original flashes).
    Sk = full width and height in metres. The game takes HALF of that in the Scale track (heal rays, tower ray and lightning of the original only reach the ground that way)."""
    Sk=[(t,tuple(q/2 for q in x)) for t,x in Sk]; b=nm(lk(BB.replace('BB_Skull.dds',f+'.dds'),**L),n); b=tr(b,Shape=0,Rotate=(0,0,rot),AlignY=1-upright); return key(key(key(b,'Translate',Tk),'Scale',Sk),'Color',Ck)
def ring(n,L,c,t0,t1,s0,s1,p=(0,0,0),k=1.): return board(n,PRE+'Ring',L,[(0,p)],[(0,(s0,)*3),(t0,(s0,)*3),(t1,(s1,)*3)],[(0,(0,0,0)),(t0,(0,0,0)),(t0+.02,mu(c,k)),(t0+(t1-t0)*.4,mu(c,k*.8)),(t1,(0,0,0))])
def flash(n,L,c,t0,t1,s,p=(0,0,0)): return board(n,PRE+'Star',L,[(0,p)],[(0,(s*.4,)*3),(t0,(s*.4,)*3),(t0+.05,(s,)*3),(t1,(s*.55,)*3)],[(0,(0,0,0)),(max(t0-.01,.001),(0,0,0)),(t0+.02,c),(t1,(0,0,0))])
def decal(n,f,c,t0,t1,size,p=(0,0,0),floor=0,turn=1.5): b=nm(lk(DE.replace('DE_Lifetap.dds',f+'.dds'),floor=floor),n); b=tr(b,Color=c,Translate=p); b=key(b,'Rotate',[(0,(0,0,0)),(.99,(0,-turn,0))]); b=key(b,'Alpha',[(0,0.),(max(t0,.001),0.),(t0+.10,1.),(t1-.2,1.),(t1,0.)]); return key(b,'Size',[(0,size*.35),(t0+.18,size),(.99,size)])
def lamp(L,c,t0,t1,rng,p=(0,1.2,0)): b=tr(lk(LI,**L),Color=c,Translate=p,Radiance=1.); b=re.sub(r'range="[^"]*"',f'range="{rng:.8f}"',b,1); q='Light Range' if 'type="Light Range"' in b else None; return key(b,q,[(0,0.),(max(t0,.001),0.),(t0+.06,rng),(t1,0.)]) if q else b
def em(n,L,c,num,sh,t0,t1,s0,s1,p=(0,0,0),geo=(.02,.02,.02),F=0,dr=(0,0,0),var=(0,0,0),grav=(0,0,0),a=1.,sp=.9,bm=1,c2=None,rot=0,Tk=None,trail=0,res='std_particles.dds',div=3,sizes=None):
    """num particles; visible only between t0 and t1"""
    b=nm(lk(EM.replace('std_particles.dds',res),**L),n); b=re.sub(r'particles="\d+"',f'particles="{num}"',b,1)
    b=tr(b,Particles=num,Start_Color=c,End_Color=c2 or c,Shape=sh,Shape2=sh,Shape3=sh,Particle_Texture_Division=div,Particle_BlendMode=bm,Start_Size=s0,End_Size=s1,Force=F,Force_Direction=dr,Force_Variance=var,Force_Gravity=grav,Emitter_Geometry=geo,Speed_Factor=sp,Rotation_Speed=rot,Trail_Length=trail,Translate=p)
    b=key(b,'Start Alpha ',[(0,0. if t0>0 else a)]+([(t0,0.),(t0+.02,a)] if t0>0 else [])+[((t0+t1)/2,a),(t1,0.),(.99,0.)] if t1<9 else [(0,a)]); return key(b,'Translate',Tk) if Tk else b
def put(name,orig,els,root=None):
    s=raw(orig); h=s[:s.index('<Element')]
    if root: h,c=re.subn(r'(<Track type="Translate"[^>]*>\s*)<Entry [^>]*/>',lambda m:m[1]+'<Entry index="0.00000000" '+' '.join(f'value{i+1}="{q:.8f}"' for i,q in enumerate(root))+' />',h); assert c==1
    o=h+'\r\n  '.join(els)+'\r\n</Effect>'; M.parseString(o.encode('latin1')); open(f'{D}/Effect_RealmFx_{name}.xml','w',encoding='latin1',newline='').write(o)
def stretch(name,k):
    """an effect that lasts k seconds instead of 1: every key moves with it"""
    q=f'{D}/Effect_RealmFx_{name}.xml'; h=open(q,encoding='latin1',newline='').read(); open(q,'w',encoding='latin1',newline='').write(re.sub(r'length="([\d.]+)" (dim="TimeElapsed")',lambda m:f'length="{float(m[1])*k:.8f}" {m[2]}',h))
