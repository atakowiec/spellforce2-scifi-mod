"""Plays the finished effect files of build_fx16.py on the units: python preview_fx16.py out.jpg [row ...] or  film out.mp4 row
Same player as preview_fx14.py, but billboards are drawn at twice their Scale (see fxkit.board). Light and particle motion are approximations of the engine; positions, times, sizes, colours and pictures come from the files."""
import sys,re,math,os; sys.path.insert(0,__file__.rpartition('/')[0] or '.')
from mil import *; from pose import *; from fast import Canvas; from prev2 import U2; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from sf2fig import load_static; from ddsx import op
GAME=os.environ.get('SF2_GAME',os.path.join(HERE,'..','..','..')); G=GAME+'/base/gfx/figures/fraction_1/'; X_=os.path.join(HERE,'..','..','extracted')+'/'
R_=dict(tech=('figure_realm_fieldtech',[('weapon_realm_emitterstaff','palm_r')],X_+'druid/figure_elf_druid_%s.ska'),gunship=('figure_realm_hovergunship',[('weapon_realm_arccoil','palm_r')],G+'figure_realm_hovergunship_%s.ska'),breacher=('figure_realm_breacher',[('weapon_realm_breachsaw','palm_r'),('weapon_realm_breachsaw','palm_l')],X_+'dwarf_elite/figure_dwarf_elite_%s.ska'),
 star=('figure_realm_livingstar',[('weapon_realm_starblade','palm_r'),('weapon_realm_starblade','palm_l')],G+'figure_realm_livingstar_%s.ska'))
GLOW=dict(tech=(255,120,235),gunship=(70,225,255),breacher=(255,150,30),star=None)
class Star(U2):
    def __init__(s,*a,**k):
        super().__init__(*a,**k); s.gx={}
        for n,t in s.tx.items(): h,w=t.shape[:2]; m=np.zeros((h,w),bool); m[h//2:,:w//4]=1; m[h//2:,3*w//4:]=1; x=np.zeros_like(t); x[m]=t[m]; x[...,3]=np.where(m,255,0); s.gx[n]=np.ascontiguousarray(x)
    def draw(s,c,g,a,t,o,y): U2.draw(s,c,a,t,o,y); q=s.tx; s.tx=s.gx; U2.draw(s,g,a,t,o,y); s.tx=q
_u={}
def load(n,team):
    if (n,team) not in _u: f,w,_=R_[n]; _u[n,team]=Star(G,f,w,team=team) if n=='star' else UM(G,f,w,GLOW[n],team)
    return _u[n,team]
FD=OUT+'/fx16/'; EXD=os.path.join(HERE,'..','..','extracted','realmfx')+'/'
from ddsx import op   # opens .dds, also alpha-only ones
_t={}; nr=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def pic(f):
    if f not in _t: p=FD+f if os.path.exists(FD+f) else EXD+f.lower().split('/')[-1]; _t[f]=np.asarray(op(p)).astype('f4')/255
    return _t[f]
def els(f): s=open(f if '/' in f else FD+f'Effect_RealmFx_{f}.xml',encoding='latin1').read(); h=s[:s.index('<Element')]; return tv(h,'Translate',0),re.findall(r'<Element type="[^"]+".*?</Element>',s,re.S)
def tv(e,n,t):
    m=re.search(r'<Track type="'+re.escape(n)+r' ?" length="([^"]*)" dim="[^"]*" mode="([^"]*)">(.*?)</Track>',e,re.S)
    if not m: return None
    L=float(m[1]); K=[(float(i)*L,[float(x) for x in re.findall(r'value\d?="([^"]*)"',r)]) for i,r in re.findall(r'<Entry index="([^"]*)"([^>]*)/>',m[3])]; t=t%L if m[2]=='Loop' else t
    for (a,p),(b,q) in zip(K,K[1:]):
        if a<=t<b: k=(t-a)/(b-a); return np.array(p)*(1-k)+np.array(q)*k
    return np.array(K[0][1] if t<K[0][0] else K[-1][1])
class Who:
    """a figure on the field: slots of the .ams as frames"""
    def __init__(s,n,clip,t,off,yaw,team=None):
        f,w,d=R_[n]; s.u=load(n,team or (.05,.22,.95)); s.a=Anim(rd(d%clip)); s.t=t; s.off=np.array(off,float); s.yaw=yaw; W=world(s.u.sk,s.a,t); y=math.radians(yaw); R=np.eye(4); R[:3,:3]=[[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]; R[3,:3]=off; s.R=R; s.S={}
        for n_,b in re.findall(r'name="([^"]*)">\s*<link bone="([^"]*)"',open(f'{G}{f}.ams').read()):
            c=[x for x in(b,re.sub(r'^A?Fig_|_tskel_a$','',b)) if x in s.u.sk.idx]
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
                q=load_static(FD+res)[0]; s=tv(e,'Scale',tt); r=tv(e,'Rotate',tt); cz,sz=math.cos(r[2]),math.sin(r[2]); cy_,sy_=math.cos(r[1]),math.sin(r[1]); Rz=np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])@np.array([[cy_,0,-sy_],[0,1,0],[sy_,0,cy_]]); V=((q['V']*s)@Rz+T); 
                if s.max()>.002: Nn=(q['N']@Rz)@np.linalg.inv(H[:3,:3]).T; Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-9; ME.append((np.ascontiguousarray(np.maximum(V@H[:3,:3]+H[3,:3],[-1e9,0,-1e9]).astype('f4')),Nn.astype('f4'),q))
            elif ty=='Billboard': SP.append((P_(T),2*tv(e,'Scale',tt)*np.array([1,1 if tv(e,'AlignY',tt)[0] else math.cos(math.radians(k.get('el',12))),1]),pic(res),0,0,tv(e,'Color',tt),1.,False,tv(e,'Rotate',tt)[2]))
            elif ty=='Decal': DC.append((P_(T),tv(e,'Size',tt)[0],pic(res),tv(e,'Color',tt),tv(e,'Alpha',tt)[0],tv(e,'Rotate',tt)[1]))
            elif ty=='Light': LT.append((P_(T),tv(e,'Color',tt),(tv(e,'Light Range',tt) if tv(e,'Light Range',tt) is not None else [6.])[0]))
            elif ty=='Emitter':
                n=int(tv(e,'Particles',tt)[0]); rng=np.random.default_rng(ei+7); sp=tv(e,'Speed Factor',tt)[0]; geo,F,dr,va,gr=(tv(e,x,tt) for x in('Emitter Geometry','Force','Force Direction','Force Variance','Force Gravity')); sc=tv(e,'Scale',tt); tl=tv(e,'Trail Length',tt)[0]; A0=tv(e,'Start Alpha',tt)[0]
                for i in range(n):
                    u=((i+rng.random())/n+tt*sp)%1; p=T+geo*(rng.random(3)*2-1)*sc+(dr+va*(rng.random(3)*2-1))*F*u*(.75 if L['span']=='0' else 1)+gr*F*u*u*.6
                    if tl or f.endswith('Flight'): p=p+np.array([0,0,(u*2.6 if L['world']=='1' else 0)])
                    al=A0*(1-u)+tv(e,'End Alpha',tt)[0]*u; al*=min(1,2.6/n**.5) if n>40 else 1
                    if al>.01: SP.append((P_(p),np.full(3,tv(e,'Start Size',tt)[0]*(1-u)+tv(e,'End Size',tt)[0]*u),pic(res),int(tv(e,'Shape',tt)[0]),tv(e,'Particle Texture Division',tt)[0],tv(e,'Start Color',tt)*(1-u)+tv(e,'End Color',tt)*u,al,tv(e,'Particle BlendMode',tt)[0]==5,tv(e,'Rotation Speed',tt)[0]*u*6))
    if '_m' not in _t: _t['_m']=np.ascontiguousarray(np.dstack([np.asarray(op(FD+'TX_RealmFx_col.dds'))[...,:3],np.full((64,128),255)]).astype('u1'))
    tx=_t['_m']; c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); g.shadow=lambda *a:None
    if base: base(c,g)
    for q in who: u,a_,tm,o,y=q.job(); u.draw(c,g,a_,tm,o,y)
    for V,N,q in ME: c.mesh(V,N,q['UV'],q['F'],tx); g.mesh(V,N,q['UV'],q['F'],tx)
    a=np.asarray(c.img()).astype('f4')/255; q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype('f4')*f for r,f in((2,.22),(8,.30),(20,.30)))/255; a=1-(1-a)*(1-np.clip(b,0,1))
    X,Y=np.meshgrid((np.arange(w)+.5)*c.ss-c.W/2,c.H/2-(np.arange(h)+.5)*c.ss); ray=c.f+X[...,None]*c.r/c.k+Y[...,None]*c.u/c.k; s=np.where(ray[...,1]<-1e-3,-c.eye[1]/np.minimum(ray[...,1],-1e-3),0); G_=c.eye+ray*s[...,None]; zb=c.z[c.ss//2::c.ss,c.ss//2::c.ss][:h,:w]; fr=(1/np.maximum((G_-c.eye)@c.f,1e-6)>=zb*.997)
    for p,col,r in LT:
        if r>.05: a+=(np.clip(1-np.linalg.norm(G_-p,axis=2)/r,0,1)**2*fr)[...,None]*np.array(col)*.30
    for p,sz,T,col,al,ro in DC:
        d=G_-p; cx,sx=math.cos(ro),math.sin(ro); U_=(d[...,0]*cx+d[...,2]*sx)/sz+.5; V_=(-d[...,0]*sx+d[...,2]*cx)/sz+.5; ok=(U_>0)&(U_<1)&(V_>0)&(V_<1)&fr; m=np.where(ok,T[(np.clip(V_,0,.999)*T.shape[0]).astype(int),(np.clip(U_,0,.999)*T.shape[1]).astype(int),3],0)[...,None]*al; a=a*(1-m)+np.array(col)*m
    for p,sz,T,ce,dv,col,al,dk,ro in sorted(SP,key=lambda s:not s[7]): spr(a,c,p,sz[0],T,ce,dv,col,al,dk,ro,(1,sz[1]/max(sz[0],1e-6)))
    return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
RED=(.85,.06,.05)
def shot(who,clip,ct,fx,t,tgt='breacher',tclip='idle',team=RED,w=600,h=430,gap=6.5,fov=9.,az=62,el=27,ty=.7,cx=0,fly=0,more=()):
    """caster at the right, target at the left; fx: effect names joined by +, those with Hit or Impact or Sun_Beam start at the target"""
    A_=Who(who,clip,ct,(0,fly,gap/2),0); T_=[Who(tgt,tclip,.1,(0,0,-gap/2),180,team)]+[Who(tgt,tclip,.3+.2*i,(x,0,-gap/2+z),180,team) for i,(x,z) in enumerate(more)] if tgt else []
    F=[]
    for f in fx.split('+'):
        at=re.search('Hit|Impact|Sun_Beam',f)
        for q in (T_ if at and 'Hit' in f else T_[:1]) if at else [None]: F.append((f,q.S if q else A_.S,T_[0].S if T_ else None,0))
    return play(w,h,[A_]+T_,F,t,None,az=az,el=el,dist=60,target=(cx,ty,0),fov=fov)
OWN=(.05,.22,.95); T3=((1.7,.6),(-1.6,.9))
ROWS=dict(
 tech=[('Field Tech: charging','tech','cast',.6,'Repair_Cast',.60,dict(gap=5.5,fov=6.2,team=OWN)),('Repair beam','tech','resolve_enemy',.35,'Repair_Beam+Repair_Hit',.35,dict(gap=5.5,fov=6.2,team=OWN)),('Nanobots at work','tech','resolve_enemy',.6,'Repair_Beam+Repair_Hit',.72,dict(gap=5.5,fov=6.2,team=OWN)),('Repair scan','tech','idle',.1,'Repair_Hit',1.35,dict(gap=5.5,fov=6.2,team=OWN))],
 gunship=[('Arc Gunship: coil charging','gunship','cast',.7,'Arc_Cast',.80,dict(gap=8,fov=9,fly=1.6,ty=1.3)),('Forked arc','gunship','resolve',.10,'Arc_Bolt+Arc_Hit',.06,dict(gap=8,fov=9,fly=1.6,ty=1.3)),('Arc jumps','gunship','resolve',.25,'Arc_Bolt+Arc_Hit',.21,dict(gap=8,fov=9,fly=1.6,ty=1.3)),('Sparks crawl over the target','gunship','resolve',.6,'Arc_Bolt+Arc_Hit',.50,dict(gap=8,fov=9,fly=1.6,ty=1.3))],
 breacher=[('Breacher: saws overload','breacher','attackspecial',.35,'Slam_Start',.72,dict(gap=2.4,fov=5.2)),('Plasma slam','breacher','attackspecial',.62,'Slam_Hit+Slam_Impact',.09,dict(gap=2.4,fov=5.2)),('Ground breaks open','breacher','attackspecial',.8,'Slam_Hit+Slam_Impact',.26,dict(gap=2.4,fov=5.2)),('Molten cracks cool down','breacher','idle',.1,'Slam_Hit+Slam_Impact',.60,dict(gap=2.4,fov=5.2))],
 star=[('Living Star: gathers the light','star','special_cast',1.1,'Sun_Cast',1.2,dict(gap=11,fov=14.5,ty=2.6,more=T3)),('Sunbeam','star','special_resolve',.15,'Sun_Release+Sun_Beam+Sun_Hit',.13,dict(gap=11,fov=14.5,ty=2.6,more=T3)),('Solar shock wave','star','special_resolve',.4,'Sun_Release+Sun_Beam+Sun_Hit',.34,dict(gap=11,fov=14.5,ty=2.6,more=T3)),('Embers','star','special_resolve',.7,'Sun_Release+Sun_Beam+Sun_Hit',.66,dict(gap=11,fov=14.5,ty=2.6,more=T3))])
def one(j): return shot(*j[1:6],**j[6])
FILM=dict(tech=('cast',1.,'resolve_enemy',2.,1.),gunship=('cast',1.,'resolve',1.,1.),breacher=('attackspecial',1.,'attackspecial',1.,.55),star=('special_cast',2.,'special_resolve',1.,1.))   # clip and seconds before / after the spell goes off, clip time at that moment for the Breacher
def frame(j):
    """one picture of the film: row, seconds since the start"""
    r,t=j; c,T0,d,T1,k=FILM[r]; L=ROWS[r]; o=L[0][6]; t=min(t,T0+T1-.01)
    if t<T0: return shot(r,c,t*(.55 if r=='breacher' else 1),L[0][4],t,**o)
    t-=T0; return shot(r,d,(.55+min(t,.7)*.6) if r=='breacher' else min(t,.99),L[1][4],t,**o)
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='film':                                                    # all four side by side, 20 pictures per second
        import subprocess; n=64; J=[(r,i/20) for i in range(n) for r in ROWS]
        with Pool(4) as p: L=p.map(frame,J,4)
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1200x860','-r','20','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(n):
            W=Image.new('RGB',(1200,860)); [W.paste(L[4*i+q],(600*(q%2),430*(q//2))) for q in range(4)]; f.stdin.write(W.tobytes())
        f.stdin.close(); f.wait(); sys.exit()
    out,*rows=sys.argv[1:]; rows=rows or list(ROWS); J=[j for r in rows for j in ROWS[r]]
    with Pool(4) as p: L=p.map(one,J,1)
    W=Image.new('RGB',(1200,430*((len(L)+1)//2)) if len(rows)==1 else (2400,430*len(rows))); c=2 if len(rows)==1 else 4; q=ImageDraw.Draw(W); f_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
    for i,(j,m) in enumerate(zip(J,L)): W.paste(m,(600*(i%c),430*(i//c))); q.text((600*(i%c)+14,430*(i//c)+12),j[0],font=f_,fill=(235,242,246))
    W.save(out,quality=92)
