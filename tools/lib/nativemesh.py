import struct
def split_mesh(mf, p):
    """parse one mesh starting at p; return dict with byte ranges for the material section (-86061054 layout)"""
    s=p
    vc,fc=struct.unpack_from('<ii',mf,p); p+=8+6*fc
    sc=mf[p]; p+=1
    streams=[]
    for _ in range(sc):
        rev,vsz=struct.unpack_from('<ii',mf,p); p+=8; streams.append((rev,vsz)); p+=vc*vsz
    p+=24
    mid,mpar=struct.unpack_from('=hi',mf,p); mat_start=p; p+=6
    assert mpar in (-86061054,-86061053,-86061055), mpar
    p+=4  # bool_parameter
    tex_start=p; n=struct.unpack_from('<i',mf,p)[0]; p+=4; texs=[]
    for _ in range(n):
        ident,L=struct.unpack_from('<ii',mf,p); p+=8; name=mf[p:p+L].decode(); p+=L; sp=struct.unpack_from('<i',mf,p)[0]; p+=4; texs.append((ident,name,sp))
    tex_end=p
    return dict(start=s,vc=vc,fc=fc,streams=streams,mat_start=mat_start,mpar=mpar,tex_start=tex_start,tex_end=tex_end,texs=texs)
