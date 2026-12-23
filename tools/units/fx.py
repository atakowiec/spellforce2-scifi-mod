"""Effect XML builder. Emitters are copied from original effects and only some tracks are changed.
Particle textures are grids: Division 3 = 8x8, 2 = 4x4; Shape = cell index (row*8+col). std: 4 glow, 6/7 smoke, 24/25 clouds, 26/27 fire; rgb: 4/5 smoke, 7 blast."""
from cfg import *; import re; import xml.dom.minidom as M
FX=os.path.join(HERE,'..','..','extracted','effects')+'/'
def src(f): return open(FX+f+'.xml',encoding='latin1',newline='').read()
def elements(s): return [m[0] for m in re.finditer(r'<Element type="[^"]+".*?</Element>',s,re.S)]
def el(f,name): r=[e for e in elements(src(f)) if f'name="{name}"' in e]; assert len(r)>=1,(f,name); return r[0]
def tr(b,**kw):
    for k,v in kw.items():
        n=k.replace('_',' '); v=v if isinstance(v,(tuple,list)) else (v,); e=' '.join(f'value{i+1}="{x:.8f}"' for i,x in enumerate(v)) if len(v)>1 else f'value="{v[0]:.8f}"'
        b,c=re.subn(r'(<Track type="'+re.escape(n)+r' ?"[^>]*>\s*)(?:<Entry [^>]*/>\s*)+',lambda m:m[1]+f'<Entry index="0.00000000" {e} />\r\n    ',b); assert c==1,(n,c)
    return b
def link(b,slot=None,world=0):
    b,c=re.subn(r'<Link [^>]*/>',f'<Link parent="{"Source" if slot else ""}" slot="{slot or ""}" destinationslot="None" world="{world}" floor="0" node="0" aim="0" span="0" />',b); assert c==1; return b
def effect(path,els,sound='',scale=1.,like='effect_blademaster_upgrade2',dmin=8,dmax=60):
    s=src(like); a=s.index('<Element'); h=s[:a]; h=re.sub(r'(type="SoundFilename" value=")[^"]*',lambda m:m[1]+sound,h); h=re.sub(r'(SoundDistanceMin" value=")[^"]*',lambda m:m[1]+str(dmin),h); h=re.sub(r'(SoundDistanceMax" value=")[^"]*',lambda m:m[1]+str(dmax),h)
    if scale!=1: h=re.sub(r'(<Track type="Scale"[^>]*>\s*<Entry index="0.00000000" )[^/]*/>',lambda m:m[1]+' '.join(f'value{i}="{scale:.8f}"' for i in(1,2,3))+' />',h)
    o=h+'\r\n  '.join(els)+'\r\n</Effect>'; M.parseString(o.encode('latin1')); open(path,'w',encoding='latin1',newline='').write(o)
