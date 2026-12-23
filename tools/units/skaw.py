"""Write .ska v3 (SpellForce 2). tracks: {(bone_hash,type):(times 0..1, values Nx4)}; tangents = Catmull-Rom like the originals"""
from pose import *
def tangents(T,P,loop):
    n=len(T); D=np.zeros_like(P)
    if n==1: return D
    for i in range(n):
        if loop: a,b=(i-1)%n,(i+1)%n; ta=T[a]-(1 if i==0 else 0); tb=T[b]+(1 if i==n-1 else 0); D[i]=(P[b]-P[a])/(tb-ta)
        else: a,b=max(i-1,0),min(i+1,n-1); D[i]=(P[b]-P[a])/(T[b]-T[a])
    return D
def write_ska(path,order,tracks,dur,loop):
    H=b'';Ts=[];Ks=[];k=0
    for h,ty in order:
        tk=tracks[(h,ty)]; T,P=tk[:2]; T=np.asarray(T,float); P=np.asarray(P,float).copy()
        if ty==1 and len(tk)<3:   # explicit tangents: signs are the caller's job
            for i in range(1,len(P)):
                if P[i]@P[i-1]<0: P[i]*=-1
        if len(T)>1 and np.abs(P-P[0]).max()<2e-5: T,P=T[:1]*0,P[:1]
        D=np.asarray(tk[2],float) if len(tk)>2 and len(T)>1 else tangents(T,P,loop)
        if ty==1 and loop and len(tk)<3 and len(T)>1 and P[0]@P[-1]<0: raise Exception('quat loop flip')
        H+=struct.pack('<IIII',k,len(T),ty,h); k+=len(T); Ts.append(T); Ks.append(np.c_[P,D])
    open(path,'wb').write(struct.pack('<iii',-1491828473,3,len(order))+H+struct.pack('<i',k)+np.concatenate(Ts).astype('<f4').tobytes()+np.concatenate(Ks).astype('<f4').tobytes()+struct.pack('<fi',dur,int(loop)))
def order_of(raw): return [(h[3],h[2]) for h in ska_parse(raw)['H']]
