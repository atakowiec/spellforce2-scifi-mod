import bpy,sys; from cfg import *; from cfg import *
from model import *; import rend; from PIL import Image
def scene(d,P,path,team=(.02,.10,.75),sp=1.7,adir=X,res=(1700,620),spp=20,weapon='weapon_human_scout_crossbow.drs',**kw):
    """renders the EXPORTED .drs/.dds/.ska files, not the design data"""
    sk,fig=load_fig(d+'/figure_human_scout.drs'); wp=load_static(d+'/'+weapon); rend.reset(*res,spp); mats={}
    def mt(tx,tm):
        c,s=tx[0][1],tx[1][1]
        if c not in mats:
            ps=[]; 
            for n in (c,s): p=f'/tmp/_{n}.png'; Image.open(f'{d}/{n}.dds').save(p); ps.append(p)
            im=np.array(Image.open(ps[0]).convert('RGB')).astype(int); gl=(im[...,2]>225)&(im[...,0]<120); Image.fromarray((im*gl[...,None]).astype('u1')).save(f'/tmp/_{c}_g.png'); mats[c]=rend.mat(*ps,tm,f'/tmp/_{c}_g.png')
        return mats[c]
    for i,(a,t,*o) in enumerate(P):
        W=world(sk,Anim(rd(f'{adir if "/" not in a else ""}'+(a if "/" in a else f'figure_human_scout_{a}.ska'))),t) if a else sk.bind; M=np.einsum('nij,njk->nik',sk.ib,W); off=((i-(len(P)-1)/2)*sp,0,0)
        for k in fig:
            V=skinned(k['V'],k['w'],k['b'],sk,W); N=np.einsum('vk,vj,vkjl->vl',k['w'],k['N'],M[k['b']][:,:,:3,:3]); rend.add(V,k['F'],k['UV'],mt(k['tex'],team),N,off)
        H=W[sk.idx['palm_r']]
        for k in wp: rend.add(k['V']@H[:3,:3]+H[3,:3],k['F'],k['UV'],mt(k['tex'],team),k['N']@H[:3,:3],off)
    rend.shot(path,**kw)
if __name__=='__main__':
    d=OUT+'/step1'
    scene(d,[('idle',0),('walk',.25),('run',.25),('aim',1),('shoot',.55)],'/tmp/p1.png',az=25,el=10,dist=11.5,lens=52,target=(0,0,1.1),spp=32)
    scene(d,[('idle',0)],'/tmp/p2.png',az=28,el=8,dist=4.6,lens=62,res=(850,1000),spp=48)
    scene(d,[('aim',1)],'/tmp/p3.png',az=205,el=18,dist=4.8,lens=60,res=(850,1000),spp=32)
