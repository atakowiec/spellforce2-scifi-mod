"""SpellForce 2 .pak archive tool (stdlib only).
PAK format: header <4I> = magic 0x014B4150, dir_offset, dir_uncompressed_len, dir_compressed_len.
Directory (zlib) = u32 count, then per entry: u32 name_len, name (latin1, backslash paths), u32 start, u32 stop.
File data is stored RAW (uncompressed) at [start:stop].  Loose files in the game folder override pak contents.
Usage:
  python pak_tool.py index  <game_dir> [out.json]          # index every pak (24 paks / ~47k files)
  python pak_tool.py find   <game_dir> <regex>               # list matching names
  python pak_tool.py extract <game_dir> <regex> <out_dir>    # extract matching files (flat, basename)
"""
import struct, zlib, os, re, sys, json
def read_dir(pak):
    f=open(pak,'rb'); magic,doff,dlen,dcs=struct.unpack('<4I',f.read(16)); assert magic==0x014B4150, hex(magic)
    f.seek(doff); d=zlib.decompress(f.read(dcs)); n=struct.unpack_from('<I',d,0)[0]; o=4; out=[]
    for _ in range(n):
        L=struct.unpack_from('<I',d,o)[0]; o+=4; name=d[o:o+L].decode('latin1'); o+=L; s,e=struct.unpack_from('<II',d,o); o+=8; out.append((name,s,e))
    return f,out
def paks(game):
    for sub in ('base/pak','addon1/pak','addon2/pak','addon3/pak'):
        p=os.path.join(game,sub)
        if os.path.isdir(p):
            for n in sorted(os.listdir(p)):
                if n.endswith('.pak'): yield os.path.join(p,n)
if __name__=='__main__':
    cmd,game=sys.argv[1],sys.argv[2]
    if cmd=='index':
        idx={pk:[e[0] for e in read_dir(pk)[1]] for pk in paks(game)}
        json.dump(idx,open(sys.argv[3] if len(sys.argv)>3 else 'pakindex.json','w')); print(sum(map(len,idx.values())),'files')
    else:
        rx=re.compile(sys.argv[3],re.I)
        for pk in paks(game):
            f,ents=read_dir(pk)
            for name,s,e in ents:
                if rx.search(name):
                    print(os.path.basename(pk),name,e-s)
                    if cmd=='extract':
                        os.makedirs(sys.argv[4],exist_ok=True); f.seek(s); open(os.path.join(sys.argv[4],name.split('\\')[-1]),'wb').write(f.read(e-s))
