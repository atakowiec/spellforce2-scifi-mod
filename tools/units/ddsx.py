import struct,numpy as np; from PIL import Image
def op(f):
    try: return Image.open(f).convert('RGBA')
    except NotImplementedError:
        b=open(f,'rb').read(); h,w=struct.unpack_from('<2I',b,12); bits=struct.unpack_from('<I',b,88)[0]; a=np.frombuffer(b,'u1',w*h,128).reshape(h,w); return Image.fromarray(np.dstack([np.full((h,w,3),255,'u1'),a]))
