import sys; sys.path.insert(0,'/home/claude/pkg/_modding_work/toolkit/units'); from prev2 import *; from PIL import ImageFilter,ImageDraw
T='/home/claude/pkg/_modding_work/toolkit/units/'; D=T+'out/magma'; EX='/home/claude/pkg/_modding_work/extracted/dwarf_'
De=U2(D,'figure_realm_magmadefender',[('weapon_realm_magmahammer','palm_r'),('weapon_realm_magmashield','lower_arm_attach_l')]); El=U2(D,'figure_realm_magmaelite',[('weapon_realm_magmasaw','palm_l'),('weapon_realm_magmasaw','palm_r')]); Ca=U2(D,'figure_realm_magmamortar',[])
A=lambda u,n:Anim(rd(EX+f'{u}/figure_dwarf_{u}_{n}.ska')); CA=lambda n:Anim(rd(D+f'/figure_realm_magmamortar_{n}.ska'))
def glow(tx):
    r={}
    for n,t in tx.items():
        a=t[...,:3].astype(int); m=(a[...,0]>150)&(a[...,2]<115)&(a[...,0]>a[...,1]*1.25); h,w=t.shape[:2]; m[:h//2,w*3//4:]=False; x=np.zeros_like(t); x[m]=t[m]; x[...,3]=np.where(m,255,0); r[n]=np.ascontiguousarray(x)
    return r
for u in(De,El,Ca): u.gx=glow(u.tx)
def scene(w,h,L,**k):
    c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); g.shadow=lambda *a:None
    for u,an,t,o,y in L: u.draw(c,an,t,o,y); g.shadow=lambda *a:None; tx=u.tx; u.tx=u.gx; u.draw(g,an,t,o,y); u.tx=tx
    a=np.asarray(c.img()).astype(float); q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype(float)*f for r,f in((3,.3),(9,.35),(24,.4))); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
if __name__=='__main__':
    K=dict(az=35,el=22,dist=40); W=Image.new('RGB',(2100,1400))
    for i,(u,n,ts) in enumerate(((De,'defender',(('idle',.2),('run',.3),('attackright1',.45),('attackright1',.6),('emote_taunt',.5),('die',.9))),(El,'elite',(('idle',.2),('run',.3),('attackleft',.45),('attackspecial',.5),('attackspecial',.7),('die',.9))))):
        for j,(a,t) in enumerate(ts): W.paste(scene(350,440,[(u,A(n,a),t,(0,0,0),0)],fov=4.4,target=(0,1.05,0),**K),(j*350,i*440))
    for j,(a,t) in enumerate((('idle',.2),('run',.4),('aim',1.),('shoot',.05),('shoot',.95))): W.paste(scene(420,520,[(Ca,CA(a),t,(0,0,0),0)],fov=9,target=(0,1.2,0),**K),(j*420,880))
    W.save('/tmp/mu2.png')
