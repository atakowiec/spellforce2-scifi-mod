import sys; sys.path.insert(0,'/tmp'); import bv; from bv import *; from PIL import ImageFilter
OD='/home/claude/pkg/_modding_work/toolkit/units/out/'; bv.TD[:0]=[OD+'mbuild/',OD+'mechup/',OD+'cbuild/']; C='/home/claude/bld/cur/building_realm_'; MB=OD+'mbuild/building_realm_'
def P(n):
    for d in('mbuild/','mechup/','cbuild/'):
        p=OD+d+'building_realm_'+n+'.drs'
        if os.path.exists(p) and 'addon' not in n: return bld(p)
    if n=='dwarven_forge_upgrade_addon': return addon_(0)
    return bld(C+n+'.drs')
def addon_(t):
    sk,f=load_fig(MB+'dwarven_forge_upgrade_addon.drs'); a=Anim(rd(MB+'dwarven_forge_upgrade_addon_animation_1.ska')); W=world(sk,a,t); M=np.einsum('nij,njk->nik',sk.ib,W); return [(dict(k,V=skinned(k['V'],k['w'],k['b'],sk,W),N=np.einsum('vk,vj,vkjl->vl',k['w'],k['N'],M[k['b']][:,:,:3,:3])),tex(k['tex'][0][1])) for k in f]
_g={}
def em(n):
    if n not in _g:
        t=tex(n); x=np.zeros_like(t); h,w=t.shape[:2]
        if 'magma' in n and 'decal' not in n: a=t[...,:3].astype(int); m=(a[...,0]>150)&(a[...,2]<110)&(a[...,0]>a[...,1]*1.25); m[:h//2,w*3//4:]=False; x[m]=t[m]
        elif 'realm_crystal' in n and 'decal' not in n: x[h//2:,:w//4]=t[h//2:,:w//4]
        elif 'mech' in n: a=t[...,:3].astype(int); m=(a[...,2]>225)&(a[...,0]<120); x[m]=(t[m]*.6).astype('u1')
        x[...,3]=np.where(x[...,:3].any(2),255,0); _g[n]=np.ascontiguousarray(x)
    return _g[n]
def shot(ns,w,h,off=None,extra=None,**k):
    c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); s=c.shadow; c.shadow=lambda *a:None; off=off or {}
    for n in ns:
        if 'decal' in n:
            B=P(n); drawb(c,B,off=off.get(n,(0,0,0)))
            if 'magma' in B[0][0]['tex'][0][1]: pass
    ob=[(P(n),np.array(off.get(n,(0,0,0)),float)) for n in ns if 'decal' not in n]
    for b,o in ob: [s(np.asarray(q['V']+o,'f4'),q['F']) for q,_ in b]
    if extra: extra(c,g,s)
    g.shadow=c.shadow
    for b,o in ob: drawb(c,b,off=o); drawb(g,[(q,em(q['tex'][0][1])) for q,_ in b],off=o)
    a=np.asarray(c.img()).astype(float); q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype(float)*f for r,f in((3,.3),(10,.4),(28,.5))); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
K_=dict(az=45,el=33,dist=60); FO=['dwarven_forge_decal','dwarven_forge_main']; AR=['dwarven_forge_decal','dwarven_forge_upgrade_main','dwarven_forge_upgrade_addon']; GU=['warrior_guild_decal','warrior_guild_main']
HQ=lambda *x:['headquarter_decal','headquarter_main']+['headquarter_upgrade_'+i for i in x]; TW=lambda *x:['tower_decal' if 'dwarves' not in x else 'tower_decal_dwarves','tower_main']+['tower_upgrade_'+i for i in x]
if __name__=='__main__':
    W=Image.new('RGB',(2400,1500)); W.paste(shot(FO,800,750,fov=11.5,target=(0,2.2,0),**K_),(0,0)); W.paste(shot(AR,800,750,fov=11.5,target=(0,2.4,0),**K_),(800,0)); W.paste(shot(GU,800,750,fov=16,target=(0,2.2,0),**K_),(1600,0))
    W.paste(shot(HQ('dwarves'),800,750,fov=17,target=(0,2.2,0),**K_),(0,750)); W.paste(shot(HQ('dwarves','human','elves'),700,750,fov=18,target=(0,2.5,0),**K_),(800,750)); W.paste(shot(TW('dwarves'),450,750,fov=12.5,target=(0,3.6,0),**K_),(1500,750)); W.paste(shot(TW('dwarves','human','elves'),450,750,fov=12.5,target=(0,4.1,0),**K_),(1950,750)); W.save('/tmp/mg.png')
    W=Image.new('RGB',(1500,700)); W.paste(shot(['headquarter_upgrade_dwarves'],700,700,fov=6,target=(-4.15,1.9,-4.0),**K_),(0,0)); W.paste(Image.open(OD+'mbuild/building_realm_magma_decal_col.dds').convert('RGB').resize((400,400)),(720,0)); W.paste(Image.open(OD+'mbuild/building_realm_magma_col.dds').convert('RGB').resize((760,380)),(720,320)); W.save('/tmp/mg2.png')
