"""Generic unit builder: design functions -> baked, painted, exported game files"""
from cfg import *; import bpy,parts,tex; from tex import *; from sf2fig import *; import dds_tools
HALF=False      # buildings: bake shading at half size, paint at full size
def halfbake(o,size):
    from scipy.ndimage import zoom
    b,cv=bake([o],None,size//2,None,None); up=lambda a,o_:np.repeat(np.repeat(a,2,0),2,1) if o_==0 else zoom(a,2,order=1,grid_mode=True,mode='nearest'); q=np.dstack([up(b[...,i],1) for i in range(3)]); q[...,2][up(b[...,2],0)<=.01]=0; return q,up(cv,0)
def fin(p):
    k=finish(p); f0=k['F'].copy(); k=fixw(k); ed=list(getattr(p,'ed',()))
    if ed: bad=(f0!=k['F']).any(1); k['edges']=[(f,2-i,2-j,d) if bad[f] else (f,i,j,d) for f,i,j,d in ed]
    else: k['edges']=[]
    return k
def flat(k): return dict(k,isl=k['isl'])
def bakeset(k,size,name,occ=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.world=bpy.data.worlds.new('w'); uv,o=unwrap(k,.004,58)
    if occ is not None: me=bpy.data.meshes.new('occ'); me.from_pydata(occ['V'].tolist(),[],occ['F'].tolist()); bpy.context.scene.collection.objects.link(bpy.data.objects.new('occ',me))
    b,cv=halfbake(o,size) if HALF else bake([o],None,size,None,None); col,idm=paint(k,uv,size); finish_tex(col,idm,b,size,name,cv); return uv
def conv(k): return dict(V=g(k['V']).astype('f4'),N=g(k['N']).astype('f4'),UV=k['UV'],F=k['F'][:,::-1],b=k['b'],lowV=g(k['lowV']),lowF=k['lowF'][:,::-1],lowb=k['lowb'])
def mir(k,LR):
    S=np.array([-1,1,1]); return dict(k,V=k['V']*S,N=k['N']*S,F=k['F'][:,::-1],b=np.array([LR[i] for i in k['b']]),lowV=k['lowV']*S,lowF=k['lowF'][:,::-1],lowb=np.array([LR[i] for i in k['lowb']]))
def lrmap(sk): return {i:(sk.idx[n[:-2]+'_l'] if n.endswith('_r') and n[:-2]+'_l' in sk.idx else i) for n,i in sk.idx.items()}
def dds(src,dst,D):
    for x in('_col','_spec'): dds_tools.write_dds(Image.open(f'{WORK}/{src}{x}.png').convert('RGBA'),f'{D}/{dst}{x}.dds','DXT3')
def figure(D,name,texname,center,right,sk,skel_raw,size=512):
    """center: Parts on the middle, right: Parts mirrored to the left (may be None)"""
    C=fin(center); LR=lrmap(sk)
    if right is None: uv=bakeset(C,size,name); ms=[split(C,uv)]; ms[0].update(lowV=C['lowV'],lowF=C['lowF'],lowb=C['lowb'])
    else:
        R=fin(right); both=cat(C,R); n=len(C['F']); uv=bakeset(both,size,name,mir(R,LR)); ms=[]
        for a,b,k in((0,n,C),(n,None,R)): q=split(dict(both,F=both['F'][a:b]),uv[a:b]); q.update(lowV=k['lowV'],lowF=k['lowF'],lowb=k['lowb']); ms.append(q)
        ms.append(mir(ms[1],LR))
    write_figure(X+'figure_human_scout.drs',f'{D}/{name}.drs',[conv(m) for m in ms],texname+'_col',texname+'_spec',skel=skel_raw); dds(name,texname,D); print(name,'triangles',sum(len(m['F']) for m in ms),'verts',[len(m['V']) for m in ms])
def static(D,name,texname,p,size=256,xf=None):
    k=fin(p); uv=bakeset(k,size,name); q=split(k,uv); q.update(lowV=k['lowV'],lowF=k['lowF'],lowb=k['lowb']); m=conv(q)
    if xf is not None:
        for a in('V','lowV'): m[a]=(np.c_[m[a],np.ones(len(m[a]))]@xf)[:,:3].astype('f4')
        m['N']=(m['N']@xf[:3,:3]).astype('f4')
    write_static(X+'weapon_human_scout_crossbow.drs',f'{D}/{name}.drs',m,texname+'_col',texname+'_spec'); dds(name,texname,D); print(name,'triangles',len(m['F']))
