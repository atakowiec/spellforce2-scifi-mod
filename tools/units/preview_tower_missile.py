from preview_tower_shot import *
DM=OD+'fx10/'; bv.TD.insert(0,DM)
def fly(p,d,back,w,h,ns,**k):
    c=Canvas(w,h,**k); R=basis(d); H=np.eye(4); H[:3,:3]=R; H[3,:3]=p; rng=np.random.default_rng(2); q=load_static(DM+'ME_RealmTower_Missile.drs')[0]; V=((q['V']+[0,0,-.6])@R+p).astype('f4'); t=bv.tex('TX_RealmTower_Missile_col')
    def ex(cv,g,s): s(V,q['F']); cv.mesh(np.ascontiguousarray(V),q['N']@R,q['UV'],q['F'],t)
    im=mg.shot(ns,w,h,extra=ex,**k); a=np.asarray(im).astype(float)/255; kk=c.ss
    sm=[]                                                                       # smoke is drawn over the picture, fire is added
    for i in range(70):
        u=(i+rng.random())/70; r=.13+u*.5; z=np.r_[rng.normal(0,.05+.16*u,2),.42+u*back]; P=(np.r_[z,1]@H)[:3]; x,y,iw=c.proj(np.array([P]))[0]; R_=r*c.k*iw/kk; x/=kk; y/=kk; X,Y=np.meshgrid(np.arange(w)-x,np.arange(h)-y); g=np.clip(1-np.hypot(X,Y)/R_,0,1)**1.1*.30*(1-u)**.8; col=np.array([.62,.60,.58])*(.75+.35*rng.random()); a=a*(1-g[...,None])+col*g[...,None]
    im=Image.fromarray((np.clip(a,0,1)*255).astype('u1')); fi=[((np.r_[0,0,.12+u*.95,1]@H)[:3],np.array([1,.78,.35])*(1-u)+np.array([.9,.2,.03])*u,.75*(1-u),.62*(1-u)+.16*u) for u in np.linspace(0,1,16)]; return pa.paint(im,c,fi)
if __name__=='__main__':
    W=Image.new('RGB',(1800,850)); d=A3(-1,-.34,-.25); W.paste(fly(A3(0,5.9,0)+nr(d)*5.2,d,3.2,900,850,TW('human'),fov=11,target=(-1.9,3.4,0),az=30,el=30,dist=60),(0,0)); W.paste(fly(A3(0,0,0),A3(-1,-.12,-.1),3.0,900,850,[],fov=3.4,target=(.45,-.05,0),az=30,el=28,dist=60),(900,0))
    q=ImageDraw.Draw(W); q.text((30,24),'Realm Tower with human upgrade: missile',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26),fill=(255,235,210)); W.save('/home/claude/realm_tower_missile.jpg',quality=93)
