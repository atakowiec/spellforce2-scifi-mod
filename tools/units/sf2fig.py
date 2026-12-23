"""Write SpellForce 2 skinned figures (drrs) and static weapons (DRS), templated on an original file."""
import sys; from cfg import *
from model import *; import drsc
def _tex(names):
    out=struct.pack('<i',len(names))
    for ident,n in names: out+=ident+struct.pack('<i',len(n))+n.encode()+struct.pack('<i',0)
    return out
def mesh_bytes(tmpl,meshes,col,spec):
    """tmpl = mesh_parse() of the original; meshes = [dict(V,N,UV,F,(w,lb))]; material bytes and trailers are kept from the template"""
    T=tmpl['meshes']; A=np.concatenate([m['V'] for m in meshes]); out=(tmpl['head'] or b'')+struct.pack('<i',len(meshes))+struct.pack('<6f',*A.min(0),*A.max(0))
    for i,m in enumerate(meshes):
        t=T[-1] if i==len(meshes)-1 else T[0]; n=len(m['V']); assert n<65535 and m['F'].max()<n
        out+=struct.pack('<ii',n,len(m['F']))+m['F'].astype('<u2').tobytes()
        S=[(133121,32,np.c_[m['V'],m['N'],m['UV']].astype('<f4').tobytes())]
        if 'lb' in m: S.append((12,8,np.c_[m['lw'],m['lb']].astype('u1').tobytes()))
        assert [(a,b) for a,b,_ in t['S']]==[(a,b) for a,b,_ in S]
        out+=bytes([len(S)])+b''.join(struct.pack('<ii',a,b)+d for a,b,d in S)+struct.pack('<6f',*m['V'].min(0),*m['V'].max(0))+t['matraw']+_tex([(b'sffd',col),(b'lcps',spec)])+t['postraw']
    return out
def write_figure(template,path,meshes,col,spec,skel=None):
    """meshes: V,N,UV,F (game coords), b = one bone index per vertex (rigid); low mesh: lowV,lowF,lowb. Skeleton chunk stays byte-identical."""
    ver,ch,tail=drrs_parse(rd(template)); C={c[0]:c[2] for c in ch}; tm=mesh_parse(C['mesh']); join=[]
    if skel is not None: C['skel']=skel
    for m in meshes:
        u=np.unique(m['b']); assert len(u)<=24,len(u); join.append(u); m['lb']=np.zeros((len(m['V']),4),int); m['lb'][:,0]=np.searchsorted(u,m['b']); m['lw']=np.tile([255,0,0,0],(len(m['V']),1))
    C['mesh']=mesh_bytes(tm,meshes,col,spec)
    C['join']=struct.pack('<ii',1,len(join))+b''.join(struct.pack('<i',len(u))+u.astype('<i2').tobytes() for u in join)
    LV=np.concatenate([m['lowV'] for m in meshes]); o=np.cumsum([0]+[len(m['lowV']) for m in meshes]); LF=np.concatenate([m['lowF']+a for m,a in zip(meshes,o)]); LB=np.concatenate([m['lowb'] for m in meshes])
    C['geom']=struct.pack('<ii',1,LF.size)+LF.astype('<u2').tobytes()+struct.pack('<i',len(LV))+np.c_[LV,np.zeros(len(LV))].astype('<f4').tobytes()
    sk=np.zeros((len(LV),8),'<u4'); sk[:,0]=struct.unpack('<I',struct.pack('<f',1))[0]; sk[:,4]=LB; C['skin']=struct.pack('<ii',1,len(LV))+sk.tobytes()
    open(path,'wb').write(drrs_build(ver,[[t,f,C[t]] for t,f,_ in ch],tail))
def write_static(template,path,m,col,spec):
    p=drsc.parse(rd(template)); ix=lambda g:[i for i,x in enumerate(p['infos']) if x['magic']==g][0]; pl=dict(p['payload']); i=ix(-1900395636)
    pl[i]=mesh_bytes(mesh_parse(pl[i]),[m],col,spec); LV,LF=m['lowV'],m['lowF']
    pl[ix(100449016)]=struct.pack('<ii',1,LF.size)+LF.astype('<u2').tobytes()+struct.pack('<i',len(LV))+np.c_[LV,np.zeros(len(LV))].astype('<f4').tobytes()
    o=ix(-933519637); ob=pl[o]; mg,v,_=struct.unpack_from('<iii',ob,0); mn,mx=LV.min(0),LV.max(0); c,h=(mn+mx)/2,(mx-mn)/2
    pl[o]=struct.pack('<iii',mg,v,1)+struct.pack('<12f',0,0,-h[2],h[0],0,0,0,-h[1],0,*c)+bytes(12)+struct.pack('<ii',len(LF),len(LF))+LF.astype('<u2').tobytes()
    open(path,'wb').write(drsc.build(p,pl))
