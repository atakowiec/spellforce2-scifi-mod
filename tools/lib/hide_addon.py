"""Make an (animated/skinned) .drs model invisible without breaking it: every mesh keeps its vertex count,
streams, skin and skeleton; only the triangle index list is zeroed (degenerate triangles draw nothing).
python hide_addon.py in.drs out.drs"""
import struct,sys,os; sys.path.insert(0,os.path.dirname(__file__)); import drsc
def hide(src,dst):
    p=drsc.parse(open(src,'rb').read()); mi=[i for i,x in enumerate(p['infos']) if x['magic']==-1900395636][0]
    mf=bytearray(p['payload'][mi]); mc=struct.unpack_from('<i',mf,8)[0]; o=36
    for m in range(mc):
        vc,fc=struct.unpack_from('<ii',mf,o); mf[o+8:o+8+6*fc]=bytes(6*fc); q=o+8+6*fc; sc=mf[q]; q+=1
        for _ in range(sc): rev,vs=struct.unpack_from('<ii',mf,q); q+=8+vc*vs
        if m==mc-1: break
        for c in range(q,len(mf)-20):   # scan for next mesh header (vc,fc,...,stream rev 133121)
            v2,f2=struct.unpack_from('<ii',mf,c)
            if 0<v2<70000 and 0<f2<70000 and c+9+6*f2+4<=len(mf) and mf[c+8+6*f2] in (1,2,3) and struct.unpack_from('<i',mf,c+9+6*f2)[0]==133121: o=c; break
        else: break
    pl=dict(p['payload']); pl[mi]=bytes(mf); open(dst,'wb').write(drsc.build(p,pl))
if __name__=='__main__': hide(sys.argv[1],sys.argv[2])
