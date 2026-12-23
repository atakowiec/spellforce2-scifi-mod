import sys,os,re,collections
sys.path.insert(0,'_modding_work/toolkit/lib')
import pak_tool as P
F={}
allnames=set()
for pk in P.paks('.'):
    f,en=P.read_dir(pk)
    for n,s,e in en:
        k=n.replace('\\','/').lower().lstrip('./'); allnames.add(k)
        if k.endswith('.ams'): f.seek(s); F[os.path.basename(pk)+'|'+k]=f.read(e-s)
for r in('base','addon1','addon2','addon3'):
    for d,_,fs in os.walk(r):
        for x in fs:
            p=os.path.join(d,x).lower(); allnames.add(p)
            if p.endswith('.ams'): F['LOOSE|'+p]=open(os.path.join(d,x),'rb').read()
at=collections.Counter(); bad=[]; miss=[]
tot=0
for k,b in F.items():
    t=b.decode('latin1'); t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    for m in re.finditer(r'<animation\b([^>]*)>(.*?)</animation>',t,re.S):
        tot+=1
        vs=re.findall(r'<variant\b([^>]*?)(?:/>|>(.*?)</variant>)',m[2],re.S)
        w=[]
        for a,f in vs:
            for q in re.findall(r'(\w+)=',a): at[q]+=1
            x=re.search(r'(?:chance|prob\w*|weight|percent\w*|frequency)="([^"]*)"',a,re.I); w.append(x[1] if x else None)
            f=f.strip().lower().replace('\\','/').lstrip('./')
            if f not in allnames: miss.append((k,m[1].strip(),f))
        if len(vs)==0: bad.append((k,m[1].strip(),'EMPTY'))
        elif any(x is not None for x in w):
            s=sum(float(x or 0) for x in w)
            if s<99 or None in w: bad.append((k,m[1].strip(),w,s))
    for m in re.findall(r'<animation\b[^>]*/>',t): bad.append((k,m,'SELFCLOSED'))
print(len(F),'ams',tot,'anims',at)
print('BAD',len(bad)); [print(x) for x in bad]
print('MISSING',len(miss)); [print(x) for x in miss[:80]]
