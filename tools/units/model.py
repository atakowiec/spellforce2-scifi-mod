import sys; from cfg import *
from pose import *; import drsc

def streams(k):
    a=np.frombuffer(k['S'][0][2],'<f4').reshape(-1,8); V,N,UV=a[:,:3],a[:,3:6],a[:,6:8]
    if len(k['S'])>1: b=np.frombuffer(k['S'][1][2],'u1').reshape(-1,8); return V,N,UV,b[:,:4]/255.,b[:,4:]
    return V,N,UV,None,None
NODE={'mesh':-1900395636,'join':-1340635850,'geom':100449016,'skin':-761174227,'skel':-2110567991}
def fig_chunks(p):
    """payloads of a skinned figure from either container (drrs chunks or DRS nodes)"""
    d=rd(p)
    if d[:4]==b'srrd': return {c[0]:c[2] for c in drrs_parse(d)[1]}
    q=drsc.parse(d); return {k:q['payload'][i] for k,m in NODE.items() for i,x in enumerate(q['infos']) if x['magic']==m and x['size']>0}
def load_fig(p):
    C=fig_chunks(p); sk=Skel(C['skel']); jm=join_parse(C['join'])[1]; M=mesh_parse(C['mesh']); out=[]
    for k,j in zip(M['meshes'],jm):
        V,N,UV,w,b=streams(k); out.append(dict(V=V,N=N,UV=UV,F=k['F'],w=w/w.sum(1,keepdims=True),b=np.array(j)[b.astype(int).clip(0,len(j)-1)],tex=k['tex']))
    return sk,out
def load_static(p):
    out=[]
    for k in mesh_parse(fig_chunks(p)['mesh'])['meshes']:
        V,N,UV,_,_=streams(k); out.append(dict(V=V,N=N,UV=UV,F=k['F'],tex=k['tex']))
    return out
