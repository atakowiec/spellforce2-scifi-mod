"""Tower + shot in flight, seen like in game. Glow is drawn from the values in the effect files; the engine may look a little different."""
from preview_base import *; import preview_magma_aura as pa; from PIL import ImageDraw,ImageFont
D9=OD+'fx9/'; bv.TD.insert(0,D9); pa.FXD=D9
def basis(d): d=nr(d); z=-d; x=nr(np.cross([0,1,0],z)); y=np.cross(z,x); return np.array([x,y,z])
def trailp(f,H,rng):
    out=[]; 
    for e in pa.elements(open(D9+f,encoding='latin1').read()):
        if 'type="Emitter"' not in e: continue
        v=lambda n:pa.tv(e,n); n=int(v('Particles')[0]); L=v('Trail Length')[0]*(.42 if 'trail' in e[:120] else .12); t=np.array(v('Translate'))
        for i in range(n): u=(i+rng.random())/n; out.append(((np.r_[t+[0,0,u*L],1]@H)[:3],np.array(v('Start Color'))*(1-u)+np.array(v('End Color'))*u,v('Start Alpha')[0]*(1-u)*14/n**.75,v('Start Size')[0]*(1-u)+v('End Size')[0]*u))
    return out
def sc(ns,shots,w,h,**k):
    c=Canvas(w,h,**k); rng=np.random.default_rng(3); ps=[]; ob=[]
    for f,m,p,d in shots: R=basis(d); H=np.eye(4); H[:3,:3]=R; H[3,:3]=p; ps+=trailp(f,H,rng); q=load_static(D9+m+'.drs')[0]; ob.append((dict(q,V=(q['V']+[0,0,-.3])@R+p,N=q['N']@R),tex('TX_RealmTower_Shot_col')))
    def ex(cv,g,s):
        for q,t in ob:
            a=np.ascontiguousarray(q['V'].astype('f4')); t2=np.ascontiguousarray(np.dstack([t[...,:3],np.full(t.shape[:2],255)]).astype('u1')); cv.mesh(a,q['N'],q['UV'],q['F'],t2); g.mesh(a,q['N'],q['UV'],q['F'],t2)
    return pa.paint(mg.shot(ns,w,h,extra=ex,**k),c,ps)
L1=('effect_arrow_tower_trajectory.xml','ME_RealmTower_Lance'); L2=('effect_arrow_tower_improved_trajectory.xml','ME_RealmTower_Twin'); A3=lambda *a:np.array(a,float)
if __name__=='__main__':
    W=Image.new('RGB',(1800,1500)); d=A3(-1,-.34,-.25); K=dict(az=30,el=30,dist=60); T0=A3(0,6.2,0); 
    W.paste(sc(TW(),[(*L1,T0+nr(d)*4.6,d)],900,850,fov=11,target=(-1.9,3.2,0),**K),(0,0)); W.paste(sc(TW('human'),[(*L2,T0+nr(d)*4.6,d)],900,850,fov=11,target=(-1.9,3.4,0),**K),(900,0))
    s=A3(-1,-.12,-.1)
    W.paste(sc([],[(*L1,A3(0,0,0),s)],900,650,fov=3.6,target=(.55,0,0),az=30,el=28,dist=60),(0,850)); W.paste(sc([],[(*L2,A3(0,0,0),s)],900,650,fov=3.6,target=(.55,0,0),az=30,el=38,dist=60),(900,850))
    q=ImageDraw.Draw(W); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); q.text((30,24),'Realm Tower: ringed ion lance',font=f,fill=(225,240,255)); q.text((930,24),'With human upgrade: twin amber bolts',font=f,fill=(255,235,210)); W.save('/home/claude/realm_tower_shots.jpg',quality=93)
