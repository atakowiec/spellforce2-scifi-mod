import struct
def parse(data):
    magic,ver,info_off,hier_off,count=struct.unpack_from('<iiiiI',data,0)
    assert magic==-981667554
    infos=[]
    for i in range(count):
        m,ident,off,size=struct.unpack_from('<iiii',data,info_off+32*i); infos.append(dict(magic=m,id=ident,off=off,size=size,spacer=data[info_off+32*i+16:info_off+32*i+32]))
    # hierarchy: root then nodes; we keep raw bytes from hier_off to end-of-hierarchy (find by parsing)
    o=hier_off; nodes=[]
    # root node: generic parse: read until we can; we store raw hierarchy blob up to file end or to min payload offset after it
    ends=[x['off'] for x in infos if x['off']>hier_off]
    hend=min(ends) if ends else len(data)
    return dict(ver=ver,info_off=info_off,hier_off=hier_off,count=count,infos=infos,hier=data[hier_off:hend],hend=hend,
                payload={i:data[x['off']:x['off']+x['size']] for i,x in enumerate(infos) if x['size']>0})
def names(p):
    import re
    return [m.group().decode() for m in re.finditer(rb'(?:root node|C[A-Z][A-Za-z]+|placementShape|collisionShape|AnimationSet|DrwResourceMeta|EffectSet)',p['hier'])]
def build(p,payload):
    # layout: header | infos | hierarchy | payloads
    count=p['count']; info_off=20; hier_off=info_off+32*count; data_off=hier_off+len(p['hier'])
    body=bytearray(); infos=[]
    for i,x in enumerate(p['infos']):
        pl=payload.get(i,b'')
        off=data_off+len(body) if pl else x['off'] if x['size']==0 else data_off+len(body)
        if x['size']==0 and not pl: off=x['off'] if i==0 else data_off+len(body)
        infos.append(struct.pack('<iiii',x['magic'],x['id'],off,len(pl))+x['spacer']); body+=pl
    return struct.pack('<iiiiI',-981667554,p['ver'],info_off,hier_off,count)+b''.join(infos)+p['hier']+bytes(body)
