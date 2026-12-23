"""Plays the finished effect files of build_fx14.py on the units. Light and particle motion are approximations of the engine; positions, times, sizes, colours and pictures come from the files.
python preview_fx14.py out.jpg cols w h  caster:clip@time;effects;t ..."""
import sys,re,math,os; sys.path.insert(0,__file__.rpartition('/')[0] or '.')
from pv import *; from fast import Canvas; from PIL import ImageDraw,ImageFont,ImageFilter; from sf2fig import load_static; import pvb
FD=OUT+'/fx14/'; EXD=os.path.join(HERE,'..','..','extracted','pactfx')+'/'
from ddsx import op   # opens .dds, also alpha-only ones
_t={}; nr=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def pic(f):
    if f not in _t: p=FD+f if os.path.exists(FD+f) else EXD+f.lower().split('/')[-1]; _t[f]=np.asarray(op(p)).astype('f4')/255
    return _t[f]
def els(f): s=open(f if '/' in f else FD+f'Effect_PactFx_{f}.xml',encoding='latin1').read(); h=s[:s.index('<Element')]; return tv(h,'Translate',0),re.findall(r'<Element type="[^"]+".*?</Element>',s,re.S)
def tv(e,n,t):
    m=re.search(r'<Track type="'+re.escape(n)+r' ?" length="([^"]*)" dim="[^"]*" mode="([^"]*)">(.*?)</Track>',e,re.S)
    if not m: return None
    L=float(m[1]); K=[(float(i)*L,[float(x) for x in re.findall(r'value\d?="([^"]*)"',r)]) for i,r in re.findall(r'<Entry index="([^"]*)"([^>]*)/>',m[3])]; t=t%L if m[2]=='Loop' else t
    for (a,p),(b,q) in zip(K,K[1:]):
        if a<=t<b: k=(t-a)/(b-a); return np.array(p)*(1-k)+np.array(q)*k
    return np.array(K[0][1] if t<K[0][0] else K[-1][1])
class Who:
    """a figure on the field: slots of the .ams as frames"""
    def __init__(s,n,clip,t,off,yaw):
        s.u,o=unit(n); s.a=an(o,clip); s.t=t; s.off=np.array(off,float); s.yaw=yaw; W=world(s.u.sk,s.a,t); y=math.radians(yaw); R=np.eye(4); R[:3,:3]=[[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]; R[3,:3]=off; s.R=R; s.S={}
        for n_,b in re.findall(r'name="([^"]*)">\s*<link bone="([^"]*)"',open(f'{PU}figure_{o}.ams').read()):
            c=[x for x in(b,re.sub(r'^Fig_|_tskel_a$','',b)) if x in s.u.sk.idx]
            if c: s.S[n_]=W[s.u.sk.idx[c[0]]]@R
        for b,i in s.u.sk.idx.items(): s.S.setdefault(b,W[i]@R); s.S.setdefault(f'Fig_{b}_tskel_a',W[i]@R)
        s.S['']=R
    def job(s): return (s.u,s.a,s.t,tuple(s.off),s.yaw)
def spr(a,c,p,sz,T,cell,div,col,al,dark=False,rot=0,asp=(1,1)):
    n=2**int(div); g=T.shape[0]//n; q=T[(cell//n)*g:(cell//n+1)*g,(cell%n)*g:(cell%n+1)*g]; m=(q[...,3] if q[...,:3].min()>.99 or 1 else q[...,0]); x,y,w=c.proj(np.array([p]))[0]; k=c.ss; r=sz*c.k*w/k; x/=k; y/=k; R=int(max(r,2)); 
    if R>1600: return
    im=Image.fromarray((m*255).astype('u1')).resize((max(2,int(R*asp[0])),max(2,int(R*asp[1]))),Image.BILINEAR); im=im.rotate(math.degrees(rot),Image.BICUBIC,expand=True) if rot else im; m=np.asarray(im).astype('f4')/255; h_,w_=a.shape[:2]; X,Y=int(x-m.shape[1]/2),int(y-m.shape[0]/2); x0,y0,x1,y1=max(X,0),max(Y,0),min(X+m.shape[1],w_),min(Y+m.shape[0],h_)
    if x0>=x1 or y0>=y1: return
    m=m[y0-Y:y1-Y,x0-X:x1-X,None]*al; a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+np.array(col)*m if dark else a[y0:y1,x0:x1]+np.array(col)*m
def play(w,h,who,fx,t,base=None,**k):
    """who: [caster,target]; fx: [(effect, frames of its source, target frame or None, start time)]"""
    ME,SP,DC,LT=[],[],[],[]
    for f,src,dst,t0 in fx:
        root,E=els(f); tt=t-t0
        if tt<0: continue
        for ei,e in enumerate(E):
            ty=re.match(r'<Element type="([^"]*)"',e)[1]; res=(re.search(r'<Element [^>]*resource="([^"]*)"',e) or[0,''])[1]; L=dict(re.findall(r'(\w+)="([^"]*)"',re.search(r'<Link [^>]*>',e)[0])); H=(src.get(L['slot']) if L['slot'] else None)
            if L['slot'] and H is None: print('slot missing',f,L['slot']); continue
            if H is None: H=src[''].copy(); H[3,:3]+=root
            H=H.copy(); H[:3,:3]/=np.linalg.norm(H[:3,:3],axis=1)[:,None]
            if L['span']=='1': o=H[3,:3]; d=dst['SpellHit'][3,:3]-o; l=np.linalg.norm(d); z=d/l; x=nr(np.cross([0,1,0],z)); H=np.eye(4); H[:3,:3]=[x,np.cross(z,x),d]; H[3,:3]=o
            if ty in('Billboard','Emitter') and L['slot']=='' and not f.endswith('Flight') and L['span']=='0': H[:3,:3]=np.eye(3)
            T=tv(e,'Translate',tt); P_=lambda q:(np.r_[q,1.]@H)[:3]
            if ty=='Mesh':
                q=load_static(FD+res)[0]; s=tv(e,'Scale',tt); r=tv(e,'Rotate',tt); cz,sz=math.cos(r[2]),math.sin(r[2]); Rz=np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]]); V=((q['V']*s)@Rz+T); 
                if s.max()>.002: Nn=(q['N']@Rz)@np.linalg.inv(H[:3,:3]).T; Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-9; ME.append((np.ascontiguousarray((V@H[:3,:3]+H[3,:3]).astype('f4')),Nn.astype('f4'),q))
            elif ty=='Billboard': SP.append((P_(T),tv(e,'Scale',tt)*2,pic(res),0,0,tv(e,'Color',tt),1.,False,tv(e,'Rotate',tt)[2]))
            elif ty=='Decal': DC.append((P_(T),tv(e,'Size',tt)[0],pic(res),tv(e,'Color',tt),tv(e,'Alpha',tt)[0],tv(e,'Rotate',tt)[1]))
            elif ty=='Light': LT.append((P_(T),tv(e,'Color',tt),(tv(e,'Light Range',tt) if tv(e,'Light Range',tt) is not None else [6.])[0]))
            elif ty=='Emitter':
                n=int(tv(e,'Particles',tt)[0]); rng=np.random.default_rng(ei+7); sp=tv(e,'Speed Factor',tt)[0]; geo,F,dr,va,gr=(tv(e,x,tt) for x in('Emitter Geometry','Force','Force Direction','Force Variance','Force Gravity')); sc=tv(e,'Scale',tt); tl=tv(e,'Trail Length',tt)[0]; A0=tv(e,'Start Alpha',tt)[0]
                for i in range(n):
                    u=((i+rng.random())/n+tt*sp)%1; p=T+geo*(rng.random(3)*2-1)*(1 if L['span']=='0' else 0)*sc+((dr+va*(rng.random(3)*2-1))*F*u*.75+gr*F*u*u*.6)*(1 if L['span']=='0' else 0)
                    if tl or f.endswith('Flight'): p=p+np.array([0,0,(u*2.6 if L['world']=='1' else 0)])
                    al=A0*(1-u)+tv(e,'End Alpha',tt)[0]*u; al*=min(1,2.6/n**.5) if n>40 else 1
                    if al>.01: SP.append((P_(p),np.full(3,tv(e,'Start Size',tt)[0]*(1-u)+tv(e,'End Size',tt)[0]*u),pic(res),int(tv(e,'Shape',tt)[0]),tv(e,'Particle Texture Division',tt)[0],tv(e,'Start Color',tt)*(1-u)+tv(e,'End Color',tt)*u,al,tv(e,'Particle BlendMode',tt)[0]==5,tv(e,'Rotation Speed',tt)[0]*u*6))
    if '_m' not in _t: _t['_m']=np.ascontiguousarray(np.dstack([np.asarray(op(FD+'TX_PactFx_col.dds'))[...,:3],np.full((64,128),255)]).astype('u1'))
    tx=_t['_m']; c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); g.shadow=lambda *a:None
    if base: base(c,g)
    for q in who: u,a_,tm,o,y=q.job(); u.draw(c,g,a_,tm,o,y)
    for V,N,q in ME: c.mesh(V,N,q['UV'],q['F'],tx); g.mesh(V,N,q['UV'],q['F'],tx)
    a=np.asarray(c.img()).astype('f4')/255; q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype('f4')*f for r,f in((2,.22),(8,.30),(20,.30)))/255; a=1-(1-a)*(1-np.clip(b,0,1))
    X,Y=np.meshgrid((np.arange(w)+.5)*c.ss-c.W/2,c.H/2-(np.arange(h)+.5)*c.ss); ray=c.f+X[...,None]*c.r/c.k+Y[...,None]*c.u/c.k; s=np.where(ray[...,1]<-1e-3,-c.eye[1]/np.minimum(ray[...,1],-1e-3),0); G_=c.eye+ray*s[...,None]; zb=c.z[c.ss//2::c.ss,c.ss//2::c.ss][:h,:w]; fr=(1/np.maximum((G_-c.eye)@c.f,1e-6)>=zb*.997)
    for p,col,r in LT:
        if r>.05: a+=(np.clip(1-np.linalg.norm(G_-p,axis=2)/r,0,1)**2*fr)[...,None]*np.array(col)*.34
    for p,sz,T,col,al,ro in DC:
        d=G_-p; cx,sx=math.cos(ro),math.sin(ro); U_=(d[...,0]*cx+d[...,2]*sx)/sz+.5; V_=(-d[...,0]*sx+d[...,2]*cx)/sz+.5; ok=(U_>0)&(U_<1)&(V_>0)&(V_<1)&fr; m=np.where(ok,T[(np.clip(V_,0,.999)*T.shape[0]).astype(int),(np.clip(U_,0,.999)*T.shape[1]).astype(int),3],0)[...,None]*al; a=a*(1-m)+np.array(col)*m
    for p,sz,T,ce,dv,col,al,dk,ro in sorted(SP,key=lambda s:not s[7]): spr(a,c,p,sz[0],T,ce,dv,col,al,dk,ro,(1,sz[1]/max(sz[0],1e-6)))
    return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
def duel(n,clip,ct,fx,t,w=640,h=470,gap=7.5,fov=11.5,tgt='shadowblade',az=62,el=30,hitdelay=0,ty=1.1,tw=None,cx=0,side=(0,0)):
    A_=Who(n,clip,ct,(0,0,gap/2),0) if n else None; B_=Who(tgt,'idle',.1,(side[0],0,-gap/2+side[1]),180); base=None; src=A_.S if A_ else None
    if tw:
        R=np.eye(4); R[3,2]=gap/2; src={'':R}; it=[q for m in tw.split('+') for q in pvb.load(m)]
        def base(c,g):
            for V,N,m in it: c.shadow(np.ascontiguousarray((V+[0,0,gap/2]).astype('f4')),m['F'])
            for V,N,m in it: tt_=pvb.tx(m['tex'][0][1]); V=np.ascontiguousarray((V+[0,0,gap/2]).astype('f4')); c.mesh(V,N,m['UV'],m['F'],tt_[0]); g.mesh(V,N,m['UV'],m['F'],tt_[1])
    fo=None
    if 'Flight' in fx: p0,p1=src['SpellCast'][3,:3],B_.S['SpellHit'][3,:3]; z=-nr(p1-p0); x=nr(np.cross([0,1,0],z)); fo=np.eye(4); fo[:3,:3]=[x,np.cross(z,x),z]; fo[3,:3]=p0+(p1-p0)*.6+[0,.25,0]; fo={'':fo}
    F=[(f,fo if 'Flight' in f else B_.S if ('Hit' in f or 'Impact' in f or 'Open' in f) else src,B_.S,0) for f in fx.split('+') if f]
    return play(w,h,[q for q in(A_,B_) if q],F,t,base,az=az,el=el,dist=60,target=(cx,ty,0),fov=fov)
if __name__=='__main__':
    print('ok')
    from multiprocessing import Pool
    J=[('Void Oracle: void bolt','sorceress','resolve_enemy',.3,'Oracle_Resolve+Void_Hit',.13,dict(fov=8.2)),('Void bolt hits','sorceress','resolve_enemy',.4,'Oracle_Resolve+Void_Hit',.31,dict(fov=8.2)),
    ('Void Spire','','',0,'Spire_Resolve+Spire_Hit',.15,dict(gap=10,fov=14,ty=2.3,tw='tower_main')),('Void Spire with Rune Ring','','',0,'SpirePlus_Resolve+SpirePlus_Hit',.17,dict(gap=10,fov=14,ty=2.3,tw='tower_main+tower_upgrade_darkelves')),
    ('Soul Binder: soul fire','necromancer','resolve_enemy',.3,'Soul_Resolve+Soul_Hit',.44,dict(fov=8.2)),('Soul Binder: raise the dead','necromancer','resolve_enemy',.4,'Raise_Resolve+Raise_Hit',.35,dict(fov=8.8)),
    ('Rime Fiend: frost shards','frost','resolve',.3,'Frost_Resolve+Frost_Hit',.17,dict(fov=9.2,ty=.6)),('Frost shards hit','frost','resolve',.4,'Frost_Resolve+Frost_Hit',.42,dict(fov=9.2,ty=.6)),
    ('Ember Fiend: ember bolt','fire','resolve',.35,'Ember_Resolve+Ember_Flight',.20,dict(fov=9.2,ty=.6)),('Ember bolt hits','fire','resolve',.45,'Ember_Hit',.15,dict(fov=9.2,ty=.6)),
    ('Void Herald: heavy void bolt','titan','special_resolve',.3,'Herald_Resolve+Herald_Hit',.17,dict(gap=11,fov=14,ty=1.6)),('Rift Weaver: opens a rift','arachnis','resolve_enemy',.4,'Rift_Resolve+Rift_Open',.45,dict(gap=8.5,fov=11.5,ty=.8)),
    ('Gloom Reaper: shadow claws','assassin','attackspecial',.3,'Reaper_Start+Reaper_Hit',.13,dict(gap=2.6,fov=5.6,ty=.7)),('Dread Wing','nightmare','attack1',.3,'Wing_Start+Wing_Hit',.20,dict(gap=3.4,fov=7,ty=.8)),('Abyss Devourer','ravage','attackspecial1',.3,'Devourer_Start+Devourer_Impact',.14,dict(gap=4.5,fov=9,ty=.8)),
    ('Void Spire with Abyss Crown','','',0,'Gaze_Resolve+Gaze_Hit',.35,dict(gap=10,fov=14,ty=2.3,tw='tower_main+tower_upgrade_shadows'))]
    def one(j): return duel(j[1] or None,*j[2:6],**{**dict(ty=.45,w=600,h=430),**j[6]})
    globals()['one']=one
    with Pool(4) as p: L=p.map(one,J,1)
    W=Image.new('RGB',(2400,430*4)); F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20); d=ImageDraw.Draw(W)
    for i,(q,j) in enumerate(zip(L,J)): W.paste(q,(i%4*600,i//4*430)); d.text((i%4*600+14,i//4*430+10),j[0],font=F_,fill=(240,232,255))
    W.save(sys.argv[1],quality=90)
