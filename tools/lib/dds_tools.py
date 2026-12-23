"""DDS writing that SpellForce 2 accepts (learned the hard way):
 - FULL mipmap chain is required (without it the model renders as a sliver/black).
 - Pillow's header must be fixed: dwPitchOrLinearSize = blocks*8 (DXT1) or blocks*16 (DXT3/5),
   RGBBitCount (offset 88) = 0, flags |= MIPMAPCOUNT|LINEARSIZE, caps |= COMPLEX|MIPMAP|TEXTURE.
 - Building textures must live in the SAME folder as the model (base\\gfx\\buildings\\realm\\), else black.
 - V texture coordinate runs top-down (image row 0 = v 0).
 - Keep the _spec texture LOW (~40 grey). High spec bleaches everything white in game.
 - Use DXT5 (RGBA) for ground decals so edges can fade out via alpha.
"""
import io, struct
from PIL import Image
def write_dds(img, path, fmt='DXT1'):
    img=img.convert('RGB' if fmt=='DXT1' else 'RGBA'); W,H=img.size; w,h=W,H; im=img; levels=[]
    while True:
        b=io.BytesIO(); im.save(b,'DDS',pixel_format=fmt); levels.append(b.getvalue())
        if w==1 and h==1: break
        w,h=max(1,w//2),max(1,h//2); im=img.resize((w,h),Image.LANCZOS)
    hdr=bytearray(levels[0][:128])
    struct.pack_into('<I',hdr,8,(struct.unpack_from('<I',hdr,8)[0]|0x20000|0x80000|0x1000|0x7)&~0x8)
    struct.pack_into('<I',hdr,20,((W+3)//4)*((H+3)//4)*(8 if fmt=='DXT1' else 16))
    struct.pack_into('<I',hdr,28,len(levels)); struct.pack_into('<I',hdr,88,0)
    struct.pack_into('<I',hdr,108,struct.unpack_from('<I',hdr,108)[0]|0x401008)
    open(path,'wb').write(bytes(hdr)+b''.join(l[128:] for l in levels))
def spec(path,size=(512,512),grey=40): write_dds(Image.new('L',size,grey),path)
