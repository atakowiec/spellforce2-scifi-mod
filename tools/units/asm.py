from build import *
LR={i:(sk.idx[n[:-2]+'_l'] if n.endswith('_r') and n[:-2]+'_l' in sk.idx else i) for n,i in sk.idx.items()}
def fixw(k):
    V,F=k['V'],k['F'].copy(); cr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); bad=(cr*k['N'][F].sum(1)).sum(1)<0; F[bad]=F[bad][:,::-1]; k['F']=F; return k
def mirror(k):
    S=np.array([-1,1,1]); m=dict(k); m['V']=k['V']*S; m['N']=k['N']*S; m['F']=k['F'][:,::-1]; m['b']=np.array([LR[i] for i in k['b']]); m['lowV']=k['lowV']*S; m['lowF']=k['lowF'][:,::-1]; m['lowb']=np.array([LR[i] for i in k['lowb']]); return m
G=[0,2,1]
def g(a): return np.asarray(a)[:,G]
def gun_local(k,mode):
    """rifle design coords -> palm_r local (game, row vectors). mode 'orig': for the ORIGINAL animations (upright in the original aim pose); 'own': natural pistol grip"""
    if mode=='orig':
        up=np.array([0,-.633,-.774])
    else: up=np.array([0,0,-1.])
    fwd=np.array([-1.,0,0]); 
    # design: -y fwd, z up, x right... in LH game: x stays; right = design -x is the figure's right side
    M=np.zeros((3,3)); M[1]=-fwd; M[2]=up
    # design is right handed (x,y,z); game is left handed: (x,y,z)->(x,z,y). x_design = cross in RH
    r=np.cross(M[1],M[2]); M[0]=-r   # LH target
    return M
def place_gun(k,mode,off=(0,0,0)):
    M=gun_local(k,mode); return k['V']@M+np.asarray(off),k['N']@M
