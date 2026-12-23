"""Realm base buildings: collects out/base and swaps the torch effect of eight building records in table 9008.  install8.py <source GameData.cff> <output folder>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff,drsc
rd=lambda p:open(p,'rb').read(); SRC,PK=sys.argv[1:3]; U='base_buildings'; FX_='base/gfx/effects/'; B='base/gfx/buildings/realm/'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
for f in sorted(os.listdir(OUT+'/base')):
    d=rd(f'{OUT}/base/{f}'); p=f"{PK}/{U}/{(FX_ if f.endswith('.xml') else B)+f}"; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(d)
    if f.endswith('.xml'): MD.parseString(d)
    if f.endswith('.drs'): drsc.parse(d)
hdr,blocks=cff.load(SRC); t8=cff.table(blocks,9008); T0=b'base/gfx/effects/Effect_Building_Torch.xml'
for main,fx in(('stonemason_main','Blue'),('smeltery_main','Amber'),('alchemist_main','Purple'),('tower_main','Blue'),('hall_of_heroes_main','Blue'),('blacksmith_main','Amber'),('human_farm_main','Blue'),('headquarter_main','Blue')):
    main='building_realm_'+main; low=bytes(t8).lower(); assert low.count(main.encode())>=1; i=low.index(main.encode()); j=bytes(t8).index(T0,i); k=low.find(b'_main',i+len(main)); assert j<k and j-i<1100 and t8[j-10:j-4][4]==0x2a and struct.unpack_from('<I',t8,j-4)[0]==len(T0),(main,i,j,k,low.count(main.encode()))
    p=(FX_+f'Effect_RealmBase_Lamp{fx}.xml').encode(); t8[j-4:j+len(T0)]=struct.pack('<I',len(p))+p; print('9008',main,'->',fx)
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks))
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0]==9008)
a,b=bytes(cff.table(b1,9008)),bytes(cff.table(b2,9008)); z=b
for n in('Blue','Amber','Purple'): q=(FX_+f'Effect_RealmBase_Lamp{n}.xml').encode(); z=z.replace(struct.pack('<I',len(q))+q,struct.pack('<I',len(T0))+T0)
assert z==a; print('only the eight torch paths differ')
tx={x.lower()[:-4] for x in os.listdir(OUT+'/base') if x.endswith('.dds')}
for f in os.listdir(OUT+'/base'):
    if f.endswith('.drs'):
        for r in set(re.findall(rb'building_realm_\w+?_(?:col|spec)\b',rd(f'{OUT}/base/{f}'))):
            if r.decode().lower() not in tx: print('texture from the game or an earlier set:',f,r.decode())
