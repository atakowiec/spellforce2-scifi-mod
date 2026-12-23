import preview_magma_buildings as mg; from preview_magma_buildings import *; from base_kit import atlas_base; import base_kit
OB=OD+'base/'; bv.TD.insert(0,OB); _E=base_kit.DK._A['B'][1]; _em=mg.em
def em(n):
    if 'mechbase' in n and 'decal' not in n: return _E if '_spec' not in n else np.zeros_like(_E)
    return _em(n)
mg.em=em; AD={'stonemason_addon':'stonemason_addon_animation_1','smeltery_addon':'smeltery_addon_animation_1','smeltery_addon2':'smeltery_addon2_animation','blacksmith_upgrade_addon':'blacksmith_upgrade_addon_animation_1'}; _P=mg.P; TM=[.2]
def P2(n):
    if n in AD:
        sk,f=load_fig(f'{OB}building_realm_{n}.drs'); W=world(sk,Anim(rd(f'{OB}building_realm_{AD[n]}.ska')),TM[0]); M=np.einsum('nij,njk->nik',sk.ib,W); return [(dict(k,V=skinned(k['V'],k['w'],k['b'],sk,W),N=np.einsum('vk,vj,vkjl->vl',k['w'],k['N'],M[k['b']][:,:,:3,:3])),tex(k['tex'][0][1])) for k in f]
    p=f'{OB}building_realm_{n}.drs'; return bld(p) if os.path.exists(p) else _P(n)
mg.P=P2
L=dict(farm=['human_farm_decal','human_farm_main'],cattle=['human_farm_upgrade_decal','human_farm_upgrade'],stone=['stonemason_decal','stonemason_main','stonemason_addon'],smelt=['smeltery_decal','smeltery_main','smeltery_addon','smeltery_addon2'],alch=['alchemist_decal','alchemist_main'],smith=['blacksmith_decal','blacksmith_main'],work=['blacksmith_upgrade_decal','blacksmith_main','blacksmith_upgrade_main','blacksmith_upgrade_addon'],hall=['hall_of_heroes_decal','hall_of_heroes_main'])
def noground(x): return [n for n in x if 'decal' not in n]
