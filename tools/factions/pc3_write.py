import sys, os, json, math, struct, io, numpy as np
sys.path.insert(0,'/tmp/sf2'); sys.path.insert(0,'/tmp/toolkit/lib')
import sf2kit as k
from dds_tools import write_dds
from hide_addon import hide
from PIL import Image
PC='/mnt/user-data/uploads/Spellforce 2 Gold Edition/_modding_work/extracted/pact_clan/'
k.SRC.append(PC)
IDX=json.load(open('/tmp/sf2/pc_index.json'))
OUT='/mnt/user-data/outputs/pc/'; os.makedirs(OUT,exist_ok=True); k.OUTD=OUT
deploy=[]
def load(name):
    z=np.load(f'/tmp/sf2/bk/{name}.npz'); Vb,Nb,UVb,F=z['V'],z['N'],z['UV'],z['F']
    P=np.stack([-Vb[:,0],Vb[:,2],Vb[:,1]],1); N=np.stack([-Nb[:,0],Nb[:,2],Nb[:,1]],1); UV=np.stack([UVb[:,0],1-UVb[:,1]],1)
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; fl=(np.cross(b-a,c-a)*N[F].mean(1)).sum(1)<0; F=F.copy(); F[fl]=F[fl][:,[0,2,1]]
    return np.concatenate([P,N,UV],1).astype('<f4'),F
def fitparams(V,bb,hmax):
    x0,y0,z0,x1,y1,z1=bb; mn=V[:,:3].min(0); mx=V[:,:3].max(0); w=mx-mn
    s=min((x1-x0)/w[0],(z1-z0)/w[2])*0.95
    if w[1]*s>hmax: s=hmax/w[1]
    return dict(s=float(s),c=((mn+mx)/2).tolist(),miny=float(mn[1]),t=[(x0+x1)/2,(z0+z1)/2])
def apply(V,p):
    V=V.copy(); s=p['s']; c=p['c']
    V[:,0]=(V[:,0]-c[0])*s+p['t'][0]; V[:,2]=(V[:,2]-c[2])*s+p['t'][1]; V[:,1]=(V[:,1]-p['miny'])*s; return V
def spec(path): write_dds(Image.new('L',(64,64),40),path)
for fac in ('pact','clan'):
    G=json.load(open(f'/tmp/sf2/g_{fac}.json')); params={}; mainbb={}
    for g in G:
        V,F=load(g['name'])
        if g['kind']=='main':
            bb=IDX[g['out']]['bbox'] if isinstance(IDX[g['out']],dict) else IDX[g['out']]
            hmax=max(bb[4]*1.35,5.0)
            params[g['name']]=fitparams(V,bb,hmax)
        V=apply(V,params[g['ref']])
        V,F=k.merge((V,F)); tex=f'building_{fac}_{g["name"][len(fac)+1:]}'
        mn,mx=k.write(V,F,g['out'],g['out'],tex=tex); deploy.append(g['out'])
        if g['kind']=='main': mainbb[g['out']]=(mn,mx)
        im=Image.open(f'/tmp/sf2/bk/{g["name"]}.png').convert('RGB')
        write_dds(im,OUT+tex+'_col.dds'); spec(OUT+tex+'_spec.dds'); deploy+= [tex+'_col.dds',tex+'_spec.dds']
        np.savez(f'/tmp/sf2/bk/{g["name"]}_game.npz',V=V,F=F)
        # duplicates the game may reference
        for dup in {'building_clan_bowyer_upgrade_main.drs':'building_clan_bowyer_upgrade.drs','building_clan_shrine_of_wrath_upgrade_main.drs':'building_clan_shrine_of_wrath_upgrade.drs'}.items():
            if g['out']==dup[0]: k.write(V,F,dup[1],dup[1],tex=tex); deploy.append(dup[1])
    # scaffolds
    atlas=Image.open(f'/tmp/sf2/{fac}_atlas.png'); write_dds(atlas,OUT+f'building_{fac}_scaffold_col.dds'); spec(OUT+f'building_{fac}_scaffold_spec.dds')
    deploy+=[f'building_{fac}_scaffold_col.dds',f'building_{fac}_scaffold_spec.dds']
    for main,(mn,mx) in mainbb.items():
        fr=main.replace('_main.drs','_frame.drs')
        if not os.path.exists(PC+fr): print('no frame for',main); continue
        Vs,Fs=k.gen(mn[0]-0.3,mx[0]+0.3,mn[2]-0.3,mx[2]+0.3,max(3.2,mx[1]*0.8),crane_corner=1)
        k.write(np.array(Vs,'<f4'),np.array(Fs,int),fr,fr,tex=f'building_{fac}_scaffold'); deploy.append(fr)
    # ground pads
    sys.argv=['x']; import decal_paint
    col=(0.78,0.3,1.0) if fac=='pact' else (1.0,0.5,0.12)
    write_dds(decal_paint.paint(col),OUT+f'building_{fac}_scifi_decal_col.dds','DXT5'); write_dds(Image.new('RGBA',(256,256),(40,40,40,255)),OUT+f'building_{fac}_scifi_decal_spec.dds','DXT5')
    deploy+=[f'building_{fac}_scifi_decal_col.dds',f'building_{fac}_scifi_decal_spec.dds']
    for f in sorted(os.listdir(PC)):
        if f.startswith(f'building_{fac}_') and 'decal' in f and f.endswith('.drs'):
            try: k.decal(f,f,col=f'building_{fac}_scifi_decal_col',spec=f'building_{fac}_scifi_decal_spec'); deploy.append(f)
            except Exception as e: print('decal fail',f,e)
    # hide medieval animated parts
    hidel=[f for f in os.listdir(PC) if f.startswith(f'building_{fac}_') and (('addon' in f and f!='building_clan_headquarter_addon.drs') or f in ('building_pact_tower_upgrade_shadows.drs','building_pact_headquarter_upgrade_shadows.drs','building_pact_tower_of_faces_decoration.drs'))]
    for f in hidel: hide(PC+f,OUT+f); deploy.append(f)
    print(fac,'hidden:',len(hidel))
json.dump(sorted(set(deploy)),open('/tmp/sf2/pc_deploy.json','w')); print('files',len(set(deploy)))
