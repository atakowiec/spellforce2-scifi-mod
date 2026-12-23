import sys; from cfg import *
import pickle,os; from sf2fig import *; import dds_tools; from PIL import Image
from asm import mirror,g,place_gun,LR
D=pickle.load(open(WORK+'/model.pkl','rb'))
def conv(k): return dict(V=g(k['V']).astype('f4'),N=g(k['N']).astype('f4'),UV=k['UV'],F=k['F'][:,::-1],b=k['b'],lowV=g(k['lowV']),lowF=k['lowF'][:,::-1],lowb=k['lowb'])
def out(d,mode,off=(0,0,0)):
    os.makedirs(d,exist_ok=True); c,r,l=conv(D['center']),conv(D['right']),conv(mirror(D['right']))
    write_figure(X+'figure_human_scout.drs',d+'/figure_human_scout.drs',[c,r,l],'figure_realm_mech_col','figure_realm_mech_spec')
    k=dict(D['rifle']); V,N=place_gun(k,mode,off); lv,_=place_gun(dict(V=k['lowV'],N=k['lowV']),mode,off)
    write_static(X+'weapon_human_scout_crossbow.drs',d+'/weapon_human_scout_crossbow.drs',dict(V=V.astype('f4'),N=N.astype('f4'),UV=k['UV'],F=k['F'][:,::-1],lowV=lv,lowF=k['lowF'][:,::-1]),'weapon_realm_mech_rifle_col','weapon_realm_mech_rifle_spec')
    for s,t in (('mech','figure_realm_mech'),('rifle','weapon_realm_mech_rifle')):
        for x in ('_col','_spec'): dds_tools.write_dds(Image.open(f'{WORK}/{s}{x}.png').convert('RGBA'),f'{d}/{t}{x}.dds','DXT3')
def check(d):
    sk,fig=load_fig(d+'/figure_human_scout.drs'); wp=load_static(d+'/weapon_human_scout_crossbow.drs')
    for k in fig+wp:
        a,b,c=(k['V'][k['F'][:,i]] for i in range(3)); cr=np.cross(b-a,c-a); nn=k['N'][k['F']].sum(1); ar=np.linalg.norm(cr,axis=1)>1e-9; print(len(k['V']),'v',len(k['F']),'t outward',((cr*nn).sum(1)>0)[ar].mean().round(4),'nlen',np.linalg.norm(k['N'],axis=1).min().round(3),k['tex'][0][1])
    o=rd(X+'figure_human_scout.drs'); n=rd(d+'/figure_human_scout.drs'); a,b=[{c[0]:c[2] for c in drrs_parse(q)[1]} for q in (o,n)]; print('skeleton identical',a['skel']==b['skel'],'size',len(n)); w,bi=skin_parse(b['skin']); F,V,_=geom_parse(b['geom']); print('geom',V.shape,F.shape,'skin',w.shape,bi.max(),join_parse(b['join'])[0],[len(x) for x in join_parse(b['join'])[1]])
    for f in sorted(os.listdir(d)):
        if f.endswith('.dds'): h=open(f'{d}/{f}','rb').read(128); im=Image.open(f'{d}/{f}'); print(f,im.size,h[84:88],'mips',struct.unpack_from('<I',h,28)[0],os.path.getsize(f'{d}/{f}'))
if __name__=='__main__':
    out(OUT+'/step1','orig'); check(OUT+'/step1')
