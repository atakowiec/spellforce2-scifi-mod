from export import *
def bolt(d):
    """plasma bolt: two crossed-taper hexagonal spindles along z, own tiny texture"""
    # head at -z: projectiles fly towards -z (the original has its feathers at +z)
    n=6; Z=[.55,.18,-.30,-.42]; R=[0,.030,.045,0]; V=[];N=[];U=[];F=[]
    for a in range(3):
        for i in range(n):
            q=[]
            for (z,r,v) in ((Z[a],R[a],a/3),(Z[a+1],R[a+1],(a+1)/3)):
                for j in (i,i+1): t=2*np.pi*j/n; q.append(((r*np.cos(t),r*np.sin(t),z),(j/n,v)))
            P=np.array([x[0] for x in q]); no=np.cross(P[1]-P[0],P[2]-P[0]) if a<2 and R[a]>0 else np.cross(P[3]-P[1],P[2]-P[3]) if a==0 else np.cross(P[1]-P[0],P[2]-P[0]); c=P.mean(0)*[1,1,0]; no=no/np.linalg.norm(no); no=no if no@c>0 else -no
            b=len(V); V+=list(P); N+=[no]*4; U+=[x[1] for x in q]
            for f in ((0,1,3),(0,3,2)):
                A,B,C=(P[k] for k in f); cr=np.cross(B-A,C-A)
                if np.linalg.norm(cr)<1e-9: continue
                F.append([b+k for k in (f if cr@no>0 else f[::-1])])
    V=np.array(V,'f4');F=np.array(F); m=dict(V=V,N=np.array(N,'f4'),UV=np.clip(np.array(U,'f4'),.02,.98),F=F,lowV=V,lowF=F)
    write_static(X+'projectile_human_scout_bolt.drs',d+'/projectile_human_scout_bolt.drs',m,'projectile_realm_mech_bolt_col','projectile_realm_mech_bolt_spec')
    y=np.linspace(0,1,64)[:,None,None]; col=np.array([20,120,255])*(1-y)**1.0+np.array([190,250,255])*y; a=np.broadcast_to(col,(64,64,3)); dds_tools.write_dds(Image.fromarray(np.dstack([a,np.full((64,64),255)]).astype('u1')),d+'/projectile_realm_mech_bolt_col.dds','DXT3'); dds_tools.write_dds(Image.fromarray(np.dstack([np.full((64,64,3),20),np.full((64,64),255)]).astype('u1')),d+'/projectile_realm_mech_bolt_spec.dds','DXT3')
    w=load_static(d+'/projectile_human_scout_bolt.drs')[0]; a,b,c=(w['V'][w['F'][:,i]] for i in range(3)); print('bolt',len(w['V']),len(w['F']),'outward',((np.cross(b-a,c-a)*w['N'][w['F'][:,0]]).sum(1)>0).mean(),w['tex'],w['V'].min(0),w['V'].max(0))
bolt(OUT+'/step2')
