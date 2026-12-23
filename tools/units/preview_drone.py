from preview_magma_units import U2,Canvas,Anim,rd,np,Image,ImageDraw; import os
from PIL import ImageFilter
T='/home/claude/pkg/_modding_work/toolkit/units/'; D=T+'out/drone'
def glow(tx):
    r={}
    for n,t in tx.items(): h,w=t.shape[:2]; m=np.zeros((h,w),bool); m[h//2:,:w//4]=1; m[h//2:,3*w//4:]=1; x=np.zeros_like(t); x[m]=t[m]; x[...,3]=np.where(m,255,0); r[n]=np.ascontiguousarray(x)
    return r
def U(*w): u=U2(D,'figure_realm_builderdrone',list(w)); u.gx=glow(u.tx); return u
A=lambda n:Anim(rd(f'{D}/figure_realm_builderdrone_{n}.ska')); WG,DR,LC,CS=[(f'weapon_realm_{n}','palm_r') for n in('weldgun','rockdrill','lasercutter','chainsaw')]; GO=lambda n:(f'good_human_worker_{n}','palm_l')
def scene(w,h,L,**k):
    c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); g.shadow=lambda *a:None
    for u,an,t,o,y in L: u.draw(c,an,t,o,y); tx=u.tx; u.tx=u.gx; u.draw(g,an,t,o,y); u.tx=tx
    a=np.asarray(c.img()).astype(float); q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype(float)*f for r,f in((3,.3),(9,.35),(24,.4))); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
if __name__=='__main__':
    K=dict(az=35,el=18,dist=40); W=Image.new('RGB',(2100,1720)); P=[(WG,'idle',.2),(WG,'walk',.3),(WG,'run',.3),(WG,'build',.3),(DR,'chop_stone',.0),(DR,'chop_stone',.5),(LC,'pick_lenya',.25),(LC,'pick_lenya',.8),(WG,'attackright',.33),(WG,'idlewar',.3),(GO('stone'),'carryshoulder',.3),(GO('iron'),'carryshoulder',.3),(GO('lenya'),'idleshoulder',.3),(WG,'idlespecial',.76),(WG,'die',.2),(WG,'die',.35),(WG,'die',.45),(WG,'die',.6),(WG,'die',1.),(WG,'idlespecial',.25)]
    for i,(w,a,t) in enumerate(P): W.paste(scene(420,430,[(U(w),A(a),t,(0,0,0),0)],fov=4.5,target=(0,1.15,0),**K),((i%5)*420,(i//5)*430)); ImageDraw.Draw(W).text(((i%5)*420+8,(i//5)*430+8),f'{a} {t}',fill=(255,255,255))
    W.save('/tmp/dr.png')
