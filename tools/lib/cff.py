import struct, zlib, re
def load(path):
    d=open(path,'rb').read(); hdr=d[:20]; off=20; blocks=[]
    while off<len(d):
        h=list(struct.unpack_from('<HHHIHI',d,off)); j=off+16
        raw=zlib.decompress(d[j:j+h[3]]); assert len(raw)==h[5]
        blocks.append([h,bytearray(raw)]); off=j+h[3]
    assert off==len(d)
    return hdr,blocks
def save(path,hdr,blocks,lvl=9):
    out=bytearray(hdr)
    for h,raw in blocks:
        c=zlib.compress(bytes(raw),lvl); h2=h[:]; h2[3]=len(c); h2[5]=len(raw)
        out+=struct.pack('<HHHIHI',*h2)+c
    open(path,'wb').write(out); return len(out)
def table(blocks,tid):
    for h,raw in blocks:
        if h[0]==tid: return raw
def unit_records(raw):
    st=[m.start() for m in re.finditer(rb'(?s)(....)\x02\x00\x00\x00\x01(..)(..)(..)\x00\x00\x80\x3f',raw)]
    return [(struct.unpack_from('<I',raw,s)[0],s,(st[i+1] if i+1<len(st) else len(raw))) for i,s in enumerate(st)]
