"""Building sites (rune ribs that grow around a small rift) and ground circles for all Pact buildings"""
from pactb_kit import *
S=dict(alchemist=(-3.8,3.2,-3.2,3.7,4.6),beetle_breeder=(-2.5,3.1,-2.5,3.1,3.6),bloodfire=(-5,5,-5,5,4.6),dark_fortress=(-4.7,4.7,-3.4,4.7,5),hall_of_heroes=(-4.3,4.4,-3.4,4.3,5),headquarter=(-5.0,6.0,-3.4,5.5,5),onyx_temple=(-2.8,2.8,-2.8,2.8,4.4),shadow_crystal=(-1.6,1.6,-1.6,1.6,4.6),smeltery=(-2.9,4.9,-4,2.5,4.6),spire_of_negation=(-3.6,3.6,-3,3,5),stonemason=(-4.4,4,-3.4,3.5,4.4),tower=(-1.9,1.9,-1.9,1.9,5),tower_of_faces=(-2.3,1.6,-2.0,1.9,5),training_grounds=(-2.9,2.9,-2.9,2.9,3.4))
DC={'':['alchemist_decal','beetle_breeder_decal','dark_fortress_decal','hall_of_heroes_main_decal','headquarter_decal','headquarter_decal_darkelves','onyx_temple_decal','smeltery_decal','stonemason_decal','tower_decal','training_grounds_decal'],'_fire':['bloodfire_decal'],'_shadow':['shadow_crystal_decal','spire_of_negation_decal','tower_of_faces_decal']}
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n=='ground':
            for x,c in(('',(150,46,255)),('_fire',(255,112,24)),('_shadow',(255,40,140))): ground('building_pact_void_ground'+x,col=c); [decal(q,'building_pact_void_ground'+x) for q in DC[x]]
        else: site(n+'_frame',*S[n])
