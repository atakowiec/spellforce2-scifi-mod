import json, copy
exec(open('/tmp/sf2/pc2_layouts.py').read().split("json.dump")[0])   # P, C main layouts
def g(name,items,ref,out,kind='main',tex=1024): return dict(name=name,items=items,ref=ref,out=out,kind=kind,tex=tex)
PG=[]; CG=[]
# ---------------- PACT ----------------
for k,v in P.items(): PG.append(g('pact_'+k,v,'pact_'+k,f'building_pact_{k}_main.drs'))
PG+= [
 g('pact_tower_up_darkelves',[['Sphere.001',1.7,0,1.8,0,2.0],['Sphere.001',-1.7,0,1.8,0,2.0]],'pact_tower','building_pact_tower_upgrade_darkelves.drs','overlay',512),
 g('pact_tower_up_gargoyles',[['Cube.002',x,y,2.2,r] for x,y,r in ((1.7,1.7,45),(-1.7,1.7,135),(-1.7,-1.7,225),(1.7,-1.7,315))],'pact_tower','building_pact_tower_upgrade_gargoyles.drs','overlay',512),
 g('pact_hq_up_darkelves',[['Circle.002',-4.4,-4.4,3.4,0],['Circle.002',4.4,-4.4,3.4,90]],'pact_headquarter','building_pact_headquarter_upgrade_darkelves.drs','overlay',512),
 g('pact_hq_up_gargoyles',[['Circle.001',-4.6,3.6,6.0,0],['Circle.001',4.6,3.6,6.0,0]],'pact_headquarter','building_pact_headquarter_upgrade_gargoyles.drs','overlay',512),
 g('pact_beetle_up',P['beetle_breeder']+[['Sphere',3.6,2.4,3.6,0],['Cube.005',-3.6,2.2,3.0,0]],'pact_beetle_breeder','building_pact_beetle_breeder_upgrade.drs','upgrade'),
 g('pact_onyx_up',P['onyx_temple']+[['Sphere',2.8,2.4,4.2,0],['Circle.002',-2.8,-2.4,3.2,0]],'pact_onyx_temple','building_pact_onyx_temple_upgrade.drs','upgrade'),
 g('pact_bloodfire_up',P['bloodfire']+[['Circle',3.4,1.6,4.0,0],['pipes_2',0,-3.4,4.2,90]],'pact_bloodfire','building_pact_bloodfire_upgrade_main.drs','upgrade'),
 g('pact_spire_up',P['spire_of_negation']+[['Circle.002',-3.0,-2.6,3.6,0],['Circle.002',3.0,-2.6,3.6,90],['Sphere.001',0,-3.2,2.2,0]],'pact_spire_of_negation','building_pact_spire_of_negation_upgrade_main.drs','upgrade'),
 g('pact_training_up',P['training_grounds']+[['Cube.011',-3.6,-2.8,3.6,0],['Circle.001',3.8,3.4,5.0,0]],'pact_training_grounds','building_pact_training_grounds_upgrade.drs','upgrade'),
]
# ---------------- CLANS ----------------
for k,v in C.items(): CG.append(g('clan_'+k,v,'clan_'+k,f'building_clan_{k}_main.drs'))
CG+= [
 g('clan_tower_up_barbarian',[['container',0,-3.3,4.2,0],['container',0,3.3,4.2,0],['container',3.3,0,4.2,90]],'clan_tower','building_clan_tower_upgrade_barbarian.drs','overlay',512),
 g('clan_tower_up_orc',[['roof_thing',0,0,1.4,0,7.0]],'clan_tower','building_clan_tower_upgrade_orc.drs','overlay',256),
 g('clan_tower_up_troll',[['tank_capsule',2.5,0,2.6,0],['tank_capsule',-2.5,0,2.6,0]],'clan_tower','building_clan_tower_upgrade_troll.drs','overlay',512),
 g('clan_hq_up_barbarian',[['container',-3.6,-5.6,5,0],['container',3.6,-5.6,5,0],['vent',0,-5.8,2.6,0]],'clan_headquarter','building_clan_headquarter_upgrade_barbarian.drs','overlay',512),
 g('clan_hq_up_orc',[['tower',5.6,4.6,9,0]],'clan_headquarter','building_clan_headquarter_upgrade_orc.drs','overlay',256),
 g('clan_hq_up_troll',[['tank_sphere_holder',-6.2,-1.6,3.6,0],['tank_sphere',-6.2,-1.6,3.8,0,2.8]],'clan_headquarter','building_clan_headquarter_upgrade_troll.drs','overlay',512),
 g('clan_arena_up',C['arena']+[['big_tank',0,0,6.2,0]],'clan_arena','building_clan_arena_upgrade.drs','upgrade'),
 g('clan_bowyer_up',C['bowyer']+[['tower_2',-3.4,2.8,5.0,0]],'clan_bowyer','building_clan_bowyer_upgrade_main.drs','upgrade'),
 g('clan_farm_up',C['farm']+[['container',-3.0,-3.2,4.2,0],['vent',3.2,-3.0,2.8,0]],'clan_farm','building_clan_farm_upgrade_main.drs','upgrade'),
 g('clan_mace_up',C['mace_carver']+[['tower_2',-3.4,2.8,5.2,0],['tank',3.2,2.8,3,0]],'clan_mace_carver','building_clan_mace_carver_upgrade.drs','upgrade'),
 g('clan_shrine_up',C['shrine_of_wrath']+[['chimney',-2.4,-2.0,6.2,0],['chimney',2.4,-2.0,6.2,0]],'clan_shrine_of_wrath','building_clan_shrine_of_wrath_upgrade_main.drs','upgrade'),
]
json.dump(PG,open('/tmp/sf2/g_pact.json','w'),indent=0); json.dump(CG,open('/tmp/sf2/g_clan.json','w'),indent=0)
json.dump([PG[2]],open('/tmp/sf2/g_test.json','w'))
print(len(PG),len(CG))
