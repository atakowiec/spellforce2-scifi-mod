"""SpellForce 2 skinned figures: drrs chunk container, skinned CDspMeshFile, CDspJointMap, CSkSkinInfo, CSkSkeleton, CGeoMesh, .ska v3"""
import struct, numpy as np
def rd(p): return open(p,'rb').read()
# ---------- drrs container
def drrs_parse(d):
    assert d[:4]==b'srrd'; ver=struct.unpack_from('<I',d,4)[0]; o=8; out=[]
    while d[o:o+4]!=b'.FOE':
        t=d[o:o+4]; L,fl=struct.unpack_from('<II',d,o+4); out.append([t[::-1].decode(),fl,d[o+12:o+12+L]]); o+=12+L
    return ver,out,d[o+4:]
def drrs_build(ver,ch,tail=b''):
    return b'srrd'+struct.pack('<I',ver)+b''.join(t.encode()[::-1]+struct.pack('<II',len(p),fl)+p for t,fl,p in ch)+b'.FOE'+tail
class R:
    def __init__(s,d,o=0): s.d=d; s.o=o
    def u(s,f):
        v=struct.unpack_from('<'+f,s.d,s.o); s.o+=struct.calcsize('<'+f); return v if len(v)>1 else v[0]
    def raw(s,n): b=s.d[s.o:s.o+n]; s.o+=n; return b
# ---------- mesh
def mesh_parse(d):
    r=R(d); m=dict(head=None,meshes=[])
    if struct.unpack_from('<i',d,0)[0]==1314189598: m['head']=r.raw(8)
    n=r.u('i'); m['bbox']=r.u('6f')
    for _ in range(n):
        vc,fc=r.u('ii'); F=np.frombuffer(r.raw(6*fc),'<u2').reshape(-1,3); S=[]
        for _ in range(r.u('B')):
            rev,vs=r.u('ii'); S.append((rev,vs,r.raw(vs*vc)))
        bb=r.u('6f'); s=r.o; mid,par=r.u('hi')
        k=dict(vc=vc,fc=fc,F=F,S=S,bbox=bb,mid=mid,par=par)
        # find texture section: scan for 'sffd'/lcps idents
        k['matoff']=s; m['meshes'].append(k)
        j=min([x for x in (d.find(b'sffd',s),d.find(b'lcps',s)) if x>0]); 
        k['matraw']=d[s:j-4]; r.o=j-4; k['tex']=[]
        for _ in range(r.u('i')):
            ident=r.raw(4); L=r.u('i'); nm=r.raw(L).decode(); k['tex'].append((ident,nm,r.u('i')))
        # extra after textures: until next plausible mesh
        k['aft']=r.o
        if _ is not None and len(m['meshes'])<n:
            b=r.o
            for x in range(b,min(b+400,len(d)-60)):
                v2,f2=struct.unpack_from('<ii',d,x)
                if 0<v2<70000 and 0<f2<70000 and x+9+6*f2+8<len(d) and d[x+8+6*f2] in (1,2,3) and struct.unpack_from('<i',d,x+13+6*f2)[0] in (32,) and np.frombuffer(d[x+8:x+8+6*f2],'<u2').max()<v2: r.o=x; break
            else: raise Exception('no next')
        else: r.o=len(d)
        k['postraw']=d[k['aft']:r.o]
    return m
def ska_parse(d):
    r=R(d); magic,ver,nh=r.u('iii'); assert ver in (2,3,4,5,6),ver
    H=[r.u('IIII') for _ in range(nh)]; nt=r.u('i'); T=np.frombuffer(r.raw(4*nt),'<f4'); K=np.frombuffer(r.raw(32*nt),'<f4').reshape(-1,8)
    return dict(ver=ver,H=H,T=T,K=K,rest=d[r.o:])
def skel_parse(d):
    r=R(d); magic,ver,n=r.u('iii'); B=[]
    for _ in range(n):
        rows=[r.u('3fi') for _ in range(4)]; B.append(rows)
    n2=r.u('i'); M=[]
    for _ in range(n2):
        h,i,L=r.u('IiI'); nm=r.raw(L).decode(); c=r.u('i'); M.append((h,i,nm,[r.u('i') for _ in range(c)]))
    return dict(ver=ver,B=B,M=M,rest=d[r.o:])
def skin_parse(d):
    r=R(d); ver,n=r.u('ii'); a=np.frombuffer(r.raw(32*n),'<f4').reshape(-1,8); b=np.frombuffer(d[8:8+32*n],'<i4').reshape(-1,8)
    assert r.o==len(d),(r.o,len(d)); return a[:,:4],b[:,4:]
def join_parse(d):
    r=R(d); ver,n=r.u('ii'); return ver,[ [r.u('h') for _ in range(r.u('i'))] if False else list(np.frombuffer(r.raw(2*r.u('i')),'<i2')) for _ in range(n)]
def geom_parse(d):
    r=R(d); v,n=r.u('ii'); F=np.frombuffer(r.raw(2*n),'<u2').reshape(-1,3); vc=r.u('i'); V=np.frombuffer(r.raw(16*vc),'<f4').reshape(-1,4); return F,V,d[r.o:]
