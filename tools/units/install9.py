"""Military elves (74 walker, 75 stealth sniper, 76 field tech) and dwarves (77 siege guard, 78 breacher, 79 howitzer): collects the files and edits only these six records.  install9.py <source GameData.cff> <output folder> <folder with the current mech files>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD; import numpy as np
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,PK,CUR=sys.argv[1:4]; U='military_elves_dwarves'; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'; I='base/gfx/ui/icon/units/realm/'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(rel,data):
    p=f'{PK}/{U}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
cp=lambda src,rel:put(rel,rd(src))
for d in('stalker','fieldtech','strider','siege','howitzer'):
    for f in sorted(os.listdir(f'{OUT}/{d}')):
        if f.endswith(('.drs','.dds','.ska')): cp(f'{OUT}/{d}/{f}',(FX_ if f.startswith(('ME_','TX_')) else F)+f)
for f in sorted(os.listdir(OUT+'/fx11')): cp(f'{OUT}/fx11/{f}',FX_+f)
for f in sorted(os.listdir(OUT+'/snd8')): cp(f'{OUT}/snd8/{f}',W+f)
for n in('elven_archer','elven_druid','elven_treant','dwarven_defender','dwarven_elite','dwarven_onager'): cp(f'{OUT}/icons/icon_unit_realm_{n}_up.tga',I+f'icon_unit_realm_{n}_up.tga')
def ams(src,new,y=None,pre=None):
    a=rd(src).decode()
    if y: a,c=re.subn(r'(name="HealthBar">\s*<link xOffset="[^"]*" yOffset=")[^"]*',lambda m:m[1]+y,a); assert c==1
    if pre: assert pre[0] in a; a=a.replace(*pre)
    put(F+new+'.ams',a.encode())
N=dict(r='figure_realm_stalker',d='figure_realm_fieldtech',t='figure_realm_strider',g='figure_realm_siegeguard',b='figure_realm_breacher',h='figure_realm_howitzer')
ams(CUR+'/base/gfx/figures/fraction_1/figure_realm_mechs.ams',N['r'],'2.75'); ams(E0+'/druid/figure_elf_druid.ams',N['d'],'2.60'); ams(E0+'/treant/figure_elf_treant.ams',N['t'],'4.95'); ams(E0+'/dwarf_defender/figure_dwarf_defender.ams',N['g'],'2.20'); ams(E0+'/dwarf_elite/figure_dwarf_elite.ams',N['b'],'2.35'); ams(E0+'/dwarf_onager/figure_dwarf_onager.ams',N['h'],'3.65',('figure_dwarf_onager_',N['h']+'_'))
V=lambda p,n,k:''.join(f'\r\n            <variant weight="{100//k+(100%k if i==0 else 0)}">{W}realm_{p}_{n}{i+1 if k>1 else ""}.wav</variant>' for i in range(k))
def an(clip,key,p,n,k,vol,near,far): keys=key if isinstance(key,tuple) else(key,); return f'    <animation fn="./{F}{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">'+''.join(f'\r\n        <keyframe time="{t}">{V(p,n,k)}\r\n        </keyframe>' for t in keys)+'\r\n    </animation>\r\n'
wrap=lambda b:('<characterSoundSet version="2">\r\n'+''.join(b)+'</characterSoundSet>\r\n').encode()
s=rd(CUR+'/base/sound/figure_realm_mechtrooper.xml').decode()
for o,n,k,c_ in(('hit','hit',4,3),('die','down',2,1)): s,c=re.subn(r'(\s*<variant weight="\d+">base/sound/09_combat/unit_crossbowman_'+o+r'\d\.wav</variant>)+',V('mil',n,k),s); assert c==c_
put(f"base/sound/{N['r']}.xml",s.encode())
P='figure_elf_druid_'; put(f"base/sound/{N['d']}.xml",wrap([an(P+'attack1',.40,'crystal','swing',4,.9,8,57),an(P+'die',.004,'mil','down',2,.97,8,57)]+[an(P+f'hit{i}',0,'mil','hit',4,.9,8,57) for i in(1,2,3)]+[an(P+'cast',.02,'crystal','shimmer',3,.8,6,50)]))
P='figure_elf_treant_'; put(f"base/sound/{N['t']}.xml",wrap([an(P+c,t,'mil','smash',3,.98,9,58) for c,t in(('attackleft',.40),('attackright',.39),('attackspecial',.50))]+[an(P+'die',.004,'mil','collapse',1,.98,9,58)]+[an(P+f'hit{i}',0,'mil','hit',4,.95,9,58) for i in(1,2,3)]+[an(P+'idlespecial',.30,'mil','servo',2,.6,6,48),an(P+'walk',(.0218182,.508364),'mil','step',4,.62,7,53)]))
def dset(n,out,att):
    s=rd(f'{E0}/dwarf_{n}/figure_dwarf_{n}.xml').decode()
    for o,p,new,k,c_ in(('att','magma',att,4,3),('hit','mil','hit',4,3),('die','mil','down',2,1)): s,c=re.subn(r'(\s*<variant weight="\d+">base/sound/09_combat/unit_'+n+'_'+o+r'\d\.wav</variant>)+',V(p,new,k),s); assert c==c_,(n,o,c)
    put(f'base/sound/{out}.xml',s.encode())
dset('defender',N['g'],'hammer'); dset('elite',N['b'],'saw'); P=N['h']+'_'
put(f"base/sound/{N['h']}.xml",wrap([an(P+'aim',.10,'mil','servo',2,.8,9,58),an(P+'hit1',.0025,'magma','metal',3,.9,9,58),an(P+'hit2',.0024,'magma','metal',3,.9,9,58),an(P+'run',.004,'magma','treads',1,.5,3,53),an(P+'shoot',.007,'magma','mortar',4,.98,9,78)]))
put(S4+'effect_realm_mil_railshot.xml',('<fxSoundSet>\r\n'+''.join(f'  <variant weight="25">{W}realm_mil_rail{i}.wav</variant>\r\n' for i in range(1,5))+'</fxSoundSet>\r\n').encode())
# ---- launch points: muzzle of the rifle in the shooting pose, muzzle of the howitzer
from pose import *; from sf2skin import *; from model import load_fig,load_static
sk,_=load_fig(f"{OUT}/stalker/{N['r']}.drs"); w=world(sk,Anim(rd(CUR+'/base/gfx/figures/fraction_1/figure_realm_mech_shoot.ska')),0)[sk.idx['palm_l']]; V_=load_static(OUT+'/stalker/weapon_realm_railrifle.drs')[0]['V']@w[:3,:3]+w[3,:3]; LR=V_[np.argsort(V_[:,2])[:10]].mean(0); import howitzer as H; q=H.BAR+H.dirb(H.EL)*(H.LEN+.05); LH=np.array([0,q[2],q[1]]); LR=LR*[1,1,-1]; LH=LH*[1,1,-1]  # launch points: front = +z, opposite to the models
print('launch ranger',LR.round(2),'howitzer',LH.round(2))
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,parts_,o,n,launch=None):
    r=old[u]
    if launch: a=struct.pack('<3f',*launch[0]); assert r.count(a)==1,(u,r.count(a)); r=r.replace(a,struct.pack('<3f',*launch[1]))
    k=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; c=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(c): assert struct.unpack_from('<I',r,j)[0]==u; j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    r=r[:k]+struct.pack('<I',len(parts_))+b''.join(ent(u,s,p) for s,p in parts_)+r[j:]; r=swap(r,F+o,F+n); return swap(r,f'base/sound/{o}.xml',f'base/sound/{n}.xml')
X=lambda n:FX_+f'Effect_RealmMil_{n}.xml'; NB=(52,FX_+'Effect_NoEffect_NoSound.xml'); wp=lambda n:F+'weapon_realm_'+n; f3=lambda u,o:struct.unpack_from('<3f',old[u],o)
new={74:edit(74,[(5,F+N['t']),(5,X('Walker')),NB],'figure_realm_crystaltreant',N['t']),
     75:edit(75,[(5,F+N['r']),(7,wp('railrifle')),(7,X('Rifle')),(16,X('RailShot')),NB],'figure_realm_crystalranger',N['r'],(f3(75,585),LR)),
     76:edit(76,[(5,F+N['d']),(5,X('TechPack')),(8,wp('emitterstaff')),(8,X('Emitter')),NB],'figure_realm_crystaldruid',N['d']),
     77:edit(77,[(5,F+N['g']),(5,X('SiegeGuard')),(8,wp('powerhammer')),(8,X('Hammer')),(10,wp('blastshield')),NB],'figure_realm_magmadefender',N['g']),
     78:edit(78,[(5,F+N['b']),(5,X('Breacher')),(7,wp('breachsaw')),(7,X('SawL')),(8,wp('breachsaw')),(8,X('SawR')),NB],'figure_realm_magmaelite',N['b']),
     79:edit(79,[(5,F+N['h']),(5,X('Howitzer')),(16,X('Shell')),(24,F+N['h']+'_die'),NB],'figure_realm_magmamortar',N['h'],(f3(79,657),LH))}
for i,s,e in reversed(cff.unit_records(tab)):
    if i in new: tab[s:e]=new[i]
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks))
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0]==9006)
t2=cff.table(b2,9006); n2={i:bytes(t2[s:e]) for i,s,e in cff.unit_records(t2)}; assert list(n2)==list(old); print('changed records',[i for i in n2 if n2[i]!=old[i]])
allf=[os.path.relpath(os.path.join(d,f),f'{PK}/{U}') for d,_,fs in os.walk(f'{PK}/{U}') for f in fs]; pk={x.lower() for x in allf}; print(len(pk),'files',sum(os.path.getsize(f'{PK}/{U}/{x}') for x in allf)//1024,'KB'); need=set()
for f in allf:
    if f.endswith(('.xml','.ams')): need|={r.lower() for r in re.findall(r'base/[\w/.]+\.\w+',rd(f'{PK}/{U}/{f}').decode('latin1'))}|{FX_+r.lower() for r in re.findall(r'resource="(ME_\w+\.drs)"',rd(f'{PK}/{U}/{f}').decode('latin1'))}
    if f.endswith('.drs'): need|={os.path.dirname(f).lower()+'/'+r.decode().lower()+'.dds' for r in re.findall(rb'(?:figure|weapon|TX|building)_[Rr]ealm\w+?_(?:col|spec)\b',rd(f'{PK}/{U}/{f}'))}
for u in new: need|={(p+('' if p.endswith('.xml') else '.drs')).lower() for sl,p in re.findall(r'(.)(base/gfx/(?:effects|figures)/[\w/.]+)',n2[u].decode('latin1')) for p in[p]}
open(PK+'/need.txt','w').write('\n'.join(sorted(x for x in need if x not in pk))); print('not in this package (must exist in the game or the paks):',len([x for x in need if x not in pk]))
