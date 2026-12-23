"""Pose engine: row-vector convention, v' = v @ R + t"""
import numpy as np
from sf2skin import *
def q2m(q):   # standard column rotation matrix
    x,y,z,w=q/np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
class Skel:
    def __init__(s,raw):
        k=skel_parse(raw); n=len(k['B']); s.n=n; s.par=[b[0][3] for b in k['B']]
        s.ib=np.zeros((n,4,4)); 
        for i,b in enumerate(k['B']): s.ib[i,:4,:3]=[r[:3] for r in b]; s.ib[i,3,3]=1
        s.bind=np.array([np.linalg.inv(m) for m in s.ib]); s.name=['']*n; s.hash=[0]*n; s.idx={}
        for h,i,nm,c in k['M']: s.name[i]=nm.replace('_tskel_a','').replace('Fig_',''); s.hash[i]=h; s.idx[s.name[i]]=i
        s.local=np.array([s.bind[i]@(s.ib[s.par[i]] if s.par[i]>=0 else np.eye(4)) for i in range(n)])
class Anim:
    def __init__(a,raw):
        k=ska_parse(raw); a.k=k; a.dur,a.rep=struct.unpack_from('<fi',(k['rest']+bytes(8))[:8],0); a.tr={}
        for tick,cnt,ty,h in k['H']: a.tr[(h,ty)]=(k['T'][tick:tick+cnt].astype(float),k['K'][tick:tick+cnt].astype(float))
    def ev(a,h,ty,t):
        T,K=a.tr[(h,ty)]
        if len(T)==1 or t<=T[0]: return K[0,:4]
        if t>=T[-1]:
            if not a.rep: return K[-1,:4]
            i,j,t0,t1=len(T)-1,0,T[-1],1.0+T[0]
        else: i=np.searchsorted(T,t,'right')-1; j=i+1; t0,t1=T[i],T[j]
        d=t1-t0; u=(t-t0)/d; p0,m0,p1,m1=K[i,:4],K[i,4:]*d,K[j,:4],K[j,4:]*d
        return (2*u**3-3*u**2+1)*p0+(u**3-2*u*u+u)*m0+(-2*u**3+3*u*u)*p1+(u**3-u*u)*m1
def world(sk,an,t):
    W=np.zeros((sk.n,4,4))
    for i in range(sk.n):
        L=sk.local[i].copy(); h=sk.hash[i]
        if (h,1) in an.tr: L[:3,:3]=q2m(an.ev(h,1,t))          # clips may leave bones out (mounted units): they keep the bind pose
        if (h,0) in an.tr: L[3,:3]=an.ev(h,0,t)[:3]
        W[i]=L@(W[sk.par[i]] if sk.par[i]>=0 else np.eye(4))
    return W
def skinned(V,wt,bi,sk,W):
    M=np.einsum('nij,njk->nik',sk.ib,W); Vh=np.c_[V,np.ones(len(V))]
    return np.einsum('vk,vj,vkjl->vl',wt,Vh,M[bi])[:,:3]
