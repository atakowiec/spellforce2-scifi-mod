from preview_magma_units import U2,Canvas,Anim,rd,np,Image,ImageDraw,world; from PIL import ImageFilter; import os,math
T='/home/claude/pkg/_modding_work/toolkit/units/'; D=T+'out/titan'
def gl(tx):
    r={}
    for n,t in tx.items():
        h,w=t.shape[:2]; a=t[...,:3].astype(int); m=np.zeros((h,w),bool); m[h//2:,:w//4]=1; m[h//2:,3*w//4:]=1; m[h//2:,w//4:w//2]|=((a[...,0]>170)&(a[...,2]<150))[h//2:,w//4:w//2]; q=(a[...,0]>150)&(a[...,2]<110)&(a[...,0]>a[...,1]*1.25); m[h//2:3*h//4,5*w//8:3*w//4]|=q[h//2:3*h//4,5*w//8:3*w//4]; x=np.zeros_like(t); x[m]=t[m]; x[...,3]=np.where(m,255,0); r[n]=np.ascontiguousarray(x)
    return r
ST=U2(D,'figure_realm_livingstar',[('weapon_realm_starblade','palm_r'),('weapon_realm_starblade','palm_l')]); ST.gx=gl(ST.tx); SA=lambda n:Anim(rd(f'{D}/figure_realm_livingstar_{n}.ska'))
def scene(w,h,L,**k):
    c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); g.shadow=lambda *a:None
    for u,an,t,o,y in L: u.draw(c,an,t,o,y); tx=u.tx; u.tx=u.gx; u.draw(g,an,t,o,y); u.tx=tx
    a=np.asarray(c.img()).astype(float); q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype(float)*f for r,f in((3,.3),(9,.35),(24,.4))); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
if __name__=='__main__':
    W=Image.new('RGB',(2400,1650)); P=[('idle',.12),('idle',.5),('walk',.3),('run',.4),('attackright',.61),('attackleft',.45),('attackspecial',.6),('attackspecial',.8),('cast',.9),('resolve',.25),('die',.55),('die',1.)]
    for i,(a,t) in enumerate(P): W.paste(scene(600,550,[(ST,SA(a),t,(0,0,0),0)],fov=8.6,az=26,el=16,dist=60,target=(0,3.0,0)),((i%4)*600,(i//4)*550)); ImageDraw.Draw(W).text(((i%4)*600+8,(i//4)*550+8),f'{a} {t}',fill=(255,255,255))
    W.save('/tmp/st.png')
