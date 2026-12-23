from parts import *
def finish(p):
    return dict(V=np.array(p.V),N=np.array(p.N),F=np.array(p.F),m=np.array(p.fm),b=np.array(p.vb),isl=np.array([a*4+b for a,b in p.isl]),caps=p.caps,lowV=np.concatenate(p.lowV),lowF=np.array(p.lowF),lowb=np.array(p.lowb))
def make():
    c=Parts(); center(c); r=Parts(); right(r); g=Parts(); rifle(g); return finish(c),finish(r),finish(g)
if __name__=='__main__':
    for n,k in zip(('center','right','rifle'),make()):
        V,F=k['V'],k['F']; cr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); ok=((cr*k['N'][F].sum(1)).sum(1)>0); print(n,'verts',len(V),'tris',len(F),'outward',ok.mean(),'low tris',len(k['lowF']),k['V'].min(0).round(2),k['V'].max(0).round(2))
