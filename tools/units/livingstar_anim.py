"""Original Titan clips; only free bones get new tracks: halo spin, three orbiting planets, and two effect bones (impact, flare) that wait far below the ground."""
from livingstar import *; from skaw import write_ska,order_of; from crystal_anim import quats
K_=Skel(skel_()); O_=SKT[0]; ID=K_.idx; G=lambda d:A3(d[0],d[2],d[1]); sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1)); s2=2*np.pi; PARK=A3(0,-30,0); inv=np.linalg.inv; hc,oc=G(HC),G(OC)
def H4(R,p): M=np.eye(4); M[:3,:3]=R; M[3,:3]=p; return M
def Ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,-s],[0,1,0],[s,0,c]])            # +a: front -> +x, same direction as pc()
def Rz_(a): c,s=np.cos(a),np.sin(a); return np.array([[c,s,0],[-s,c,0],[0,0,1]])
assert np.allclose((G(pc(0))-oc)@Ry(2*np.pi/3)*A3(1,1,1),G(pc(1))-oc,atol=1e-6) or np.allclose((G(pc(0))-oc)@Ry(-2*np.pi/3),G(pc(1))-oc,atol=1e-6)
SG=1 if np.allclose((G(pc(0))-oc)@Ry(2*np.pi/3),G(pc(1))-oc,atol=1e-6) else -1
# name: (planet turns, halo eighths, mode, impact windows [(t0,t1,hand)], flare window)
CFG=dict(idle=(1,8,'',[],None),idlespecial=(1,8,'',[],None),idlewar=(1,8,'',[],None),walk=(0,2,'trail',[],None),run=(0,2,'trail',[],None),attackleft=(1,6,'',[(.535,.57,'l')],None),attackright=(1,6,'',[(.595,.63,'r')],None),attackspecial=(1,10,'leap',[(.745,.80,'r')],(.42,.72)),cast=(1,12,'cast',[],(.50,.985)),resolve=(1,8,'res',[(.0,.075,'r')],None),special_cast=(1,10,'cast',[],(.50,.94)),special_resolve=(1,6,'res',[(.0,.16,'m')],None),hit1=(0,0,'',[],None),hit2=(0,0,'',[],None),hit3=(0,0,'',[],None),die=(0,3,'die',[(.775,.84,'c')],(.30,.52)))
def tip(W,s,y=3.3): return (np.array([0,0,-y,1])@W[ID['palm_'+s]])[:3]
for name,(turn,h8,mode,imp,fl) in CFG.items():
    raw=rd(f'{TD}figure_human_titan_{name}.ska'); a=Anim(raw); od=order_of(raw); tr={k:(T,V[:,:4],V[:,4:]) for k,(T,V) in a.tr.items()}; e=.9995 if a.rep else 1.; n=max(3 if 'hit' in name else 13,int(a.dur*13)+1); st=[x for w in imp for x in(w[0]-.0008,w[0],w[1],w[1]+.0008)]+([fl[0]-.0008,fl[0],fl[1],fl[1]+.0008] if fl else []); ts=np.array(sorted(set(np.round(np.linspace(0,e,n),5))|{round(x,5) for x in st if 0<=x<=e})); B=[HALO,*PLAN,'head_EFFECT_END','mouth_EFFECT_END']; Q={b:[] for b in B}; IM={}
    for w in imp:
        W=world(O_,a,min(w[0]+.004,1)); p={'l':lambda:tip(W,'l'),'r':lambda:tip(W,'r'),'m':lambda:(tip(W,'l')+tip(W,'r'))/2,'c':lambda:W[ID['spine_5']][3,:3]}[w[2]](); IM[w]=A3(p[0],.12,p[2])
    c0=world(O_,a,0)[ID['spine_5']][3,:3]
    for t in ts:
        W=world(O_,a,t); s5=inv(O_.bind[ID['spine_5']])@W[ID['spine_5']]; c=W[ID['spine_5']][3,:3]+A3(0,.08,0); NW={}
        NW[HALO]=H4(Rz_(s2/8*h8*t),hc)@s5
        for i,b in enumerate(PLAN):
            th=SG*s2*turn*t; r=1.; up=A3(.42,-.15,.12)[i]+.10*np.sin(s2*t+i*2.1); back=0.
            if mode=='trail': back=.35; up+=.06*np.sin(s2*2*t+i)
            if mode=='cast': g=sm(t/.75); r=1-.38*g; up+=1.25*g; th=SG*s2*(t**1.6)
            if mode=='leap': g=sm(t/.45)*(1-sm((t-.73)/.05)); b_=np.sin(np.pi*np.clip((t-.74)/.24,0,1)); r=1-.38*g+.55*b_; up+=1.0*g-.35*b_
            if mode=='res': g=1-sm(t/.10); b_=np.sin(np.pi*np.clip((t-.02)/.55,0,1)); r=1-.38*g+.60*b_; up+=1.25*g-.45*b_; th=SG*s2*(1-(1-t)**1.6)
            M=np.diag([r,1.,r]); off=(G(pc(i))-oc); w=Ry(th); pos=c+(off*A3(r,1,r))@w+A3(0,up,back*(.6 if i else 1.4))
            if mode=='die': f=np.clip((t-.22-.10*i)/.20,0,1)**2; bn=.35*abs(np.sin(np.pi*np.clip((t-.42-.10*i)/.13,0,1))); gp=A3(c0[0]+off[0]*1.15,PR[i]*.9,c0[2]+off[2]*1.15-.5); pos=(A3(c0[0]+off[0],c0[1]+up,c0[2]+off[2]))*(1-f)+gp*f+A3(0,bn,0); w=Ry(0)@Rz_(1.2*f*(1 if i%2 else -1))
            NW[b]=H4(np.eye(3),-off)@H4(w,pos)                                       # planet centre is the point 'off' in bone space
        p=PARK
        for q,x in IM.items():
            if q[0]-1e-6<=t<=q[1]+1e-6: p=x
        NW['head_EFFECT_END']=H4(np.eye(3),p); NW['mouth_EFFECT_END']=H4(np.eye(3),(W[ID['spine_5']][3,:3]+A3(0,.25,-.1)) if fl and fl[0]-1e-6<=t<=fl[1]+1e-6 else PARK)
        for b in B: Q[b].append(NW[b]@inv(W[O_.par[O_.idx[b]]]))
    for b in B:
        i=O_.idx[b]; P=np.array([np.r_[q[3,:3],1] for q in Q[b]]); R=np.array([quats(q[:3,:3]) for q in Q[b]])
        for j in range(1,len(R)):
            if R[j]@R[j-1]<0: R[j]*=-1
        z=b.endswith('END')
        for ty,v in((0,P),(1,R)): tr[(O_.hash[i],ty)]=(np.zeros(1),v[:1]) if np.abs(v-v[0]).max()<1e-6 else (ts,v,np.zeros_like(v) if z else np.gradient(v,ts,axis=0,edge_order=2))
    # children of the borrowed cloth bones are unused: park them on their parents
    for s in('_l','_r'):
        for q in(2,3,4): i=O_.idx[f'cloth_rear_{q}{s}']; tr[(O_.hash[i],0)]=(np.zeros(1),np.array([[0,0,0,1.]])); tr[(O_.hash[i],1)]=(np.zeros(1),np.array([[0,0,0,1.]]))
    assert set(od)==set(tr); f_=f'{UD}/figure_realm_livingstar_{name}.ska'; write_ska(f_,od,tr,a.dur,a.rep); N=Anim(rd(f_)); D_=0; own={O_.idx[b] for b in B}|{O_.idx[f'cloth_rear_{q}{s}'] for s in('_l','_r') for q in(2,3,4)}; o=[i for i in range(O_.n) if i not in own]
    for t in np.linspace(0,.999,31): D_=max(D_,np.abs(world(O_,a,t)[o]-world(O_,N,t)[o]).max())
    W0,W1=world(O_,N,0),world(O_,N,.9995); gap=max(np.abs((np.r_[G(pc(i)),1]@K_.ib[ID[b]]@W0[ID[b]])-(np.r_[G(pc(i)),1]@K_.ib[ID[b]]@W1[ID[b]])).max() for i,b in enumerate(PLAN)); print(f'{name:16s}{a.dur:.2f}s loop {int(a.rep)} keys {len(ts)} body diff {D_:.5f} planet gap {gap:.3f} {os.path.getsize(f_)//1024} KB')
