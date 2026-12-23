"""python preview_mil_buildings.py out_dir figures_dir -- new buildings next to the units"""
from view_b import *; import sys; from mil import UM; from pose import *
import functools; O,FD=sys.argv[1],sys.argv[2]; os.makedirs(O,exist_ok=True); G1,G2=(130,255,224),(255,140,40)
def an(n):
    p=f'{FD}/{n}.ska'; return Anim(rd(p)) if os.path.exists(p) else None
class U:
    def __init__(s,fig,w,gl,clip=None): s.u=UM(FD,fig,w,gl); s.a=an(clip) if clip else None
    def draw(s,c,g,a,t,o,yaw): s.u.draw(c,g,s.a,.1 if s.a else 0,o,yaw)
mk=dict(strider=lambda:U('figure_realm_strider',[],G1),ranger=lambda:U('figure_realm_stalker',[('weapon_realm_railrifle','palm_l')],G1,'figure_realm_mech_idlewar'),druid=lambda:U('figure_realm_fieldtech',[('weapon_realm_emitterstaff','palm_r')],(255,120,226)),
 guard=lambda:U('figure_realm_siegeguard',[('weapon_realm_powerhammer','palm_r'),('weapon_realm_blastshield','lower_arm_attach_l')],G2),elite=lambda:U('figure_realm_breacher',[('weapon_realm_breachsaw','palm_r'),('weapon_realm_breachsaw','palm_l')],G2),how=lambda:U('figure_realm_howitzer',[],G2))
C={}
def u(n,x,z,yaw=45):
    if n not in C: C[n]=mk[n]()
    return (C[n],(x,0,z),yaw)
b=lambda n:(n,(0,0,0),0)
S={'elf_shrine':([b('elf_elen_shrine_decal'),b('elf_elen_shrine_main'),u('ranger',-2.6,-4.6),u('ranger',-4.2,-3.4),u('druid',-5.0,-1.8)],dict(fov=10.5,target=(-.6,2.5,-.6))),
'elf_grove':([b('elf_elen_shrine_decal'),b('elf_elen_shrine_main'),b('elf_elen_shrine_upgrade'),u('strider',-5.4,-3.2),u('druid',-2.6,-5.2)],dict(fov=13,target=(-.6,3.3,-.6))),
'elf_fortress':([b('elvenfortress_decal'),b('elvenfortress_main'),u('strider',-1.6,-6.4),u('ranger',-5.4,-2.2),u('ranger',-6.0,-1.0)],dict(fov=14,target=(-.6,3.4,-.6))),
'dwarf_forge':([b('dwarven_forge_decal'),b('dwarven_forge_main'),u('guard',-5.2,-2.0),u('guard',-5.9,-.7),u('elite',-1.2,-5.6)],dict(fov=11.5,target=(-.6,2.2,-.6))),
'dwarf_armory':([b('dwarven_forge_decal'),b('dwarven_forge_upgrade_main'),b('dwarven_forge_upgrade_addon'),u('how',-1.0,-6.6),u('elite',-5.6,-1.6)],dict(fov=12.5,target=(-.6,2.6,-.6))),
'dwarf_guild':([b('warrior_guild_decal'),b('warrior_guild_main'),u('guard',-5.6,-4.4),u('elite',-4.3,-5.7),u('guard',-6.6,-3.0),u('elite',-3.0,-6.8)],dict(fov=16,target=(-.8,2.6,-.8))),
'hq_all':([b('headquarter_decal'),b('headquarter_main')]+[b('headquarter_upgrade_'+x) for x in('human','elves','dwarves')],dict(fov=16,target=(0,2.4,0))),
'hq_all_right':([b('headquarter_decal'),b('headquarter_main')]+[b('headquarter_upgrade_'+x) for x in('human','elves','dwarves')],dict(fov=16,target=(0,2.4,0),az=-35)),
'tower_elves':([b('tower_main'),b('tower_upgrade_elves'),u('ranger',-3.6,-1.2)],dict(fov=11.5,target=(0,3.6,0))),
'tower_dwarves':([b('tower_decal_dwarves'),b('tower_main'),b('tower_upgrade_dwarves'),u('guard',-4.2,-1.8)],dict(fov=11.5,target=(0,3.4,0))),
'tower_all':([b('tower_decal_dwarves'),b('tower_main')]+[b('tower_upgrade_'+x) for x in('human','elves','dwarves')],dict(fov=11.5,target=(0,3.6,0))),
'tower_both':([b('tower_decal_dwarves'),b('tower_main')]+[b('tower_upgrade_'+x) for x in('elves','dwarves')],dict(fov=11.5,target=(0,3.6,0)))}
if __name__=='__main__':
    for k in(sys.argv[3:] or S): L,o=S[k]; shot(L,1000,900,**o).save(f'{O}/{k}.jpg',quality=93)
