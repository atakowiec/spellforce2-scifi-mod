"""pvb.py out.jpg cols item...   item = name+name+..[@az[,el[,fov[,ty]]]]  (names without building_pact_)"""
import sys,math; sys.path.insert(0,__file__.rpartition('/')[0] or '.')
from fast import *; from PIL import ImageFilter; import os
from pose import *; from sf2skin import *; PB=OUT+'/pactb'; TX={}; GL=[(150,46,255),(222,150,255),(80,240,150),(205,255,222),(255,112,24),(255,206,96),(96,206,255),(222,248,255),(255,40,140),(255,176,214)]
SKA=dict(stonemason_addon='stonemason_animation_1',smeltery_main_addon='smeltery_main_addon_animation',alchemist_addon='alchemist_addon_animation',beetle_breeder_addon='beetle_breeder_addon_animation',spire_of_negation_addon='spire_of_negation_addon_animation_1',spire_of_negation_upgrade_addon='spire_of_negation_upgrade_addon_animation',shadow_crystal_main='shadow_crystal_animation_1',tower_upgrade_shadows='tower_upgrade_shadows_animation',headquarter_upgrade_shadows='headquarter_upgrade_shadows_animation',bloodfire_upgrade_addon_1='bloodfire_upgrade_addon_animation_1')
def tx(n):
    if n not in TX:
        a=np.array(Image.open(f'{PB}/{n}.dds').convert('RGBA')); g=np.zeros(a.shape[:2],bool)
        for c in GL: g|=np.abs(a[...,:3].astype(int)-np.array(c)).max(2)<22
        TX[n]=(np.ascontiguousarray(np.dstack([a[...,:3],g*255]).astype('u1')),np.ascontiguousarray(np.dstack([np.where(g[...,None],a[...,:3],0),np.full(g.shape,255)]).astype('u1')))
    return TX[n]
def load(n):
    f=f'{PB}/building_pact_{n}.drs'
    if n in SKA: sk,F=load_fig(f); W=world(sk,Anim(rd(f'{PB}/building_pact_{SKA[n]}.ska')),.12); return [(skinned(k['V'],k['w'],k['b'],sk,W),k['N'],k) for k in F]
    return [(k['V'],k['N'],k) for k in load_static(f)]
def shot(names,w=900,h=800,**k):
    it=[q for n in names.split('+') for q in load(n)]; c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)})
    for V,N,m in it: c.shadow(V,m['F'])
    for V,N,m in it: t=tx(m['tex'][0][1]); c.mesh(V,N,m['UV'],m['F'],t[0]); g.mesh(V,N,m['UV'],m['F'],t[1])
    a=np.asarray(c.img()).astype('f4'); q=g.img(); s=q.resize((w//4,h//4),Image.BOX); b=np.asarray(q.filter(ImageFilter.GaussianBlur(2))).astype('f4')*.18+sum(np.asarray(s.filter(ImageFilter.GaussianBlur(r)).resize((w,h),Image.BILINEAR)).astype('f4')*.24 for r in(2,5)); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
if __name__=='__main__':
    L=[]
    for a in sys.argv[3:]:
        n,*o=a.split('@'); o=[float(x) for x in o[0].split(',')] if o else []; o=o+[35,28,12.5,3.2][len(o):]; L.append(shot(n,700,640,az=o[0],el=o[1],fov=o[2],target=(0,o[3],0),dist=60,ss=2))
    k=int(sys.argv[2]); W=Image.new('RGB',(700*k,640*((len(L)+k-1)//k))); [W.paste(q,(700*(i%k),640*(i//k))) for i,q in enumerate(L)]; W.save(sys.argv[1],quality=88)
