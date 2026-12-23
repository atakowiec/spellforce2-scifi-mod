from mil import *; import sys
def sheet(u,C,path,fov,ty,k2=2.4,fov2=None,el=10):
    """C: clip function name->Anim, 3 big views + 5 poses"""
    I=C[0][0]; K=dict(dist=30); W=Image.new('RGB',(2100,1500))
    for i,az in enumerate((25,-60,205)): W.paste(scene(700,850,[(u,I,C[0][1],(0,0,0),0)],fov=fov,az=az,el=el,target=(0,ty,0),**K),(700*i,0))
    n=len(C)-1; W.paste(scene(2100,650,[(u,a,t,((i-(n-1)/2)*k2*.9,0,(i-(n-1)/2)*k2*-.42),0) for i,(a,t) in enumerate(C[1:])],fov=fov2 or fov*1.3,az=25,el=32,target=(0,ty*.9,0),**K),(0,850)); W.save(path)
if __name__=='__main__':
    import fieldtech as F; cl=lambda n:Anim(rd(EX+f'druid/figure_elf_druid_{n}.ska')); u=UM(OUT+'/fieldtech','figure_realm_fieldtech',[('weapon_realm_emitterstaff','palm_r')],F.GL)
    sheet(u,[(cl('idle'),.1),(cl('idlewar'),0),(cl('attack1'),.35),(cl('cast'),.8),(cl('resolve_enemy'),.3),(cl('run'),.2)],'/tmp/pv2.png',5.0,1.1,2.3)
