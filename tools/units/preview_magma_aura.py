import sys, re; sys.path.insert(0,"/tmp"); from preview_magma_units import *; import preview_magma_buildings as mg; from fx import elements
FXD=T+'out/fx5/'; BONE={'SpellHit':{'De':'spine_3','El':'spine_3','Ca':'root'},'SpellCastEye_L':'eyelid_l_END','SpellCastHand_L':'palm_l','SpellCastHand_R':'palm_r','SpellCast':'throwing_arm_attatchment_stone'}
yy,xx=np.mgrid[-1:1:64j,-1:1:64j]; SP=np.clip(1-np.hypot(xx,yy),0,1)**2
def tv(e,n): m=re.search(r'<Track type="'+n+r' ?"[^>]*>\s*<Entry index="0.00000000" ([^/]*)/>',e); return [float(v) for v in re.findall(r'"([-\d.e]+)"',m[1])]
def parts(f,M,rng):
    s=open(FXD+f,encoding='latin1').read(); out=[]
    for e in elements(s):
        if 'type="Emitter"' not in e or 'Rauch' in e: continue
        slot=re.search(r'slot="([^"]*)"',e)[1]; H=M(slot); t,geo=np.array(tv(e,'Translate')),np.array(tv(e,'Emitter Geometry')); n=int(tv(e,'Particles')[0]); F=tv(e,'Force')[0]*np.array(tv(e,'Force Direction')); v=np.array(tv(e,'Force Variance'))*tv(e,'Force')[0] if F.any() else np.zeros(3); c0,c1=np.array(tv(e,'Start Color')),np.array(tv(e,'End Color')); a0,a1=tv(e,'Start Alpha')[0],tv(e,'End Alpha')[0]; s0,s1=tv(e,'Start Size')[0],tv(e,'End Size')[0]
        for i in range(n): u=(i+rng.random())/n; p=(np.r_[t+geo*rng.uniform(-1,1,3)*.8,1]@H)[:3]+(F+v*rng.uniform(-1,1,3))*u*.8; out.append((p,c0+(c1-c0)*u,a0+(a1-a0)*u,s0+(s1-s0)*u))
    return out
def paint(im,c,ps):
    a=np.asarray(im).astype(float)/255; k=c.ss
    for p,col,al,sz in ps:
        x,y,w=c.proj(np.array([p]))[0]; r=sz*.5*c.k*w/k; x/=k; y/=k
        if r<.6: r=.6
        R=int(r)+1; X,Y=int(x),int(y); h_,w_=a.shape[:2]; x0,x1,y0,y1=max(X-R,0),min(X+R,w_),max(Y-R,0),min(Y+R,h_)
        if x0>=x1 or y0>=y1: continue
        g=np.clip(1-np.hypot(*np.meshgrid(np.arange(x0,x1)-x,np.arange(y0,y1)-y))/r,0,1)**1.6; a[y0:y1,x0:x1]+=g[...,None]*np.array(col)*al*.8
    return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
def uscene(w,h,L,**k):
    im=scene(w,h,[(u,an,t,o,y) for u,n,an,t,o,y,fx in L],**k); c=Canvas(w,h,**k); ps=[]; rng=np.random.default_rng(4)
    for u,n,an,t,o,y,fx in L:
        W=world(u.sk,an,t); yw=math.radians(y); R=np.eye(4); R[:3,:3]=[[math.cos(yw),0,-math.sin(yw)],[0,1,0],[math.sin(yw),0,math.cos(yw)]]; R[3,:3]=o
        def M(s): b=BONE[s]; b=b[n] if isinstance(b,dict) else b; return W[u.sk.idx[b]]@R
        for f in fx: ps+=parts('Effect_RealmMagma_'+f+'.xml',M,rng)
    return paint(im,c,ps)
DF,EF,MF=['DefenderAura','Hammer'],['EliteAura','SawL','SawR'],['MortarAura']
def bscene(ns,w,h,locs,**k):
    im=mg.shot(ns,w,h,**k); c=Canvas(w,h,**k); rng=np.random.default_rng(5); ps=[]
    for p in locs: H=np.eye(4); H[3,:3]=p; ps+=parts('Effect_RealmDwarf_Lava.xml',lambda s:H,rng)
    return paint(im,c,ps)
def L17(n):
    from magma import drsc,idx,struct
    d=drsc.parse(open(T+'out/mbuild/building_realm_'+n+'.drs','rb').read()); b=d['payload'][idx(-196433635,d)]; return [struct.unpack_from('<3f',b,48+52*i) for i in range(struct.unpack_from('<i',b,8)[0]) if struct.unpack_from('<i',b,60+52*i)[0]==17]
if __name__=='__main__':
    K=dict(dist=40); W=Image.new('RGB',(2400,1500)); I_=lambda n,c='idle':A(n,c)
    W.paste(uscene(700,800,[(De,'De',I_('defender'),.2,(0,0,0),0,DF)],fov=4.2,az=25,el=14,target=(0,1.1,0),**K),(0,0)); W.paste(uscene(700,800,[(El,'El',I_('elite'),.2,(0,0,0),0,EF)],fov=4.2,az=25,el=14,target=(0,1.1,0),**K),(700,0)); W.paste(uscene(1000,800,[(Ca,'Ca',CA('idle'),.1,(0,0,0),0,MF)],fov=7.4,az=35,el=22,target=(0,1.4,0),**K),(1400,0))
    G=[(De,'De',I_('defender','run'),.1+.2*i,(-4.2+2.1*i,0,-3),0,DF) for i in range(4)]+[(El,'El',I_('elite','run'),.15+.2*i,(-3.2+2.1*i,0,0),0,EF) for i in range(4)]+[(Ca,'Ca',CA('run'),.3,(-2.3,0,4.2),0,MF),(Ca,'Ca',CA('aim'),.9,(2.6,0,4.2),0,MF)]
    W.paste(uscene(2400,700,[(u,n,a,t,(o[0]*1.0,o[1],o[2]),y,f) for u,n,a,t,o,y,f in G],fov=11.5,az=25,el=30,target=(0,.8,.4),**K),(0,800)); W.save('/tmp/final_units.png')
    KK=mg.K_; B=Image.new('RGB',(2400,1500)); LF,LG,LH,LT=[L17(n) for n in('dwarven_forge_main','warrior_guild_main','headquarter_upgrade_dwarves','tower_upgrade_dwarves')]
    for j,(ns,l,fv,ty) in enumerate(((mg.FO,LF,11.5,2.2),(mg.AR,LF,11.5,2.5),(mg.GU,LG,15,2.2))): B.paste(bscene(ns,800,750,l,fov=fv,target=(0,ty,0),**KK),(800*j,0))
    for ns,l,fv,ty,x,w in((mg.HQ('dwarves'),LH,16,2.2,0,750),(mg.HQ('dwarves','human','elves'),LH,17.5,2.5,750,750),(mg.TW('dwarves'),LT,12.5,3.6,1500,450),(mg.TW('dwarves','human','elves'),LT,12.5,3.6,1950,450)): B.paste(bscene(ns,w,750,l,fov=fv,target=(0,ty,0),**KK),(x,750))
    B.save('/tmp/final_buildings.png')
