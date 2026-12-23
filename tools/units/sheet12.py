"""sheet12.py units|base|army : labelled sheets of the Void Cult"""
import sys; sys.path.insert(0,__file__.rpartition('/')[0] or '.'); from PIL import Image,ImageDraw,ImageFont; k=sys.argv[1]; W,H=520,480
fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
if k=='units':
    from pv import *
    N=[('shadowblade','Shadow Blade'),('sorceress','Sorceress'),('necromancer','Necromancer'),('deathknight','Death Knight'),('arachnis','Arachnis'),('drone','Thrall drone (worker)'),('assassin','Shadow Assassin'),('nightmare','Shadow Nightmare'),('ravage','Shadow Ravage'),('fire','Fire Gargoyle'),('frost','Frost Gargoyle'),('stone','Stone Gargoyle'),('titan','Titan')]; N=[x for x in N if len(sys.argv)<4 or x[0] in sys.argv[3:]]
    def one(n):
        if n=='drone': u=U2(PD+'/voidelf_slave','figure_voidelf_slave',[('weapon_voidelf_slave_hammer','palm_r')],race('elf')); A=Anim(rd(PD+'/voidelf_slave/figure_voidelf_slave_idle.ska'))
        else: u,o=unit(n); A=an(o,'idle')
        return scene(W,H,[(u,A,.1,(0,0,0),0)],bloom=.8,**fit(u,A,.1,W,H,28,14))
    c=5
else:
    import pvb; H_='headquarter_main'; T='tower_main'
    N=dict(base=[(H_,(35,22,12.5,4),'Headquarters'),(H_+'+headquarter_upgrade_darkelves',(35,22,12.5,4),'HQ: dark elves'),(H_+'+headquarter_upgrade_gargoyles',(35,22,12.5,4),'HQ: gargoyles'),(H_+'+headquarter_upgrade_shadows',(35,18,13.5,5),'HQ: shadows'),(T,(35,16,9,3.6),'Tower'),(T+'+tower_upgrade_darkelves',(35,16,9,3.6),'Tower: dark elves'),(T+'+tower_upgrade_gargoyles',(35,16,9,3.6),'Tower: gargoyles'),(T+'+tower_upgrade_shadows',(35,16,9.6,4.3),'Tower: shadows'),('stonemason_main+stonemason_addon',(35,26,9.4,2.4),'Stonemason'),('smeltery_main+smeltery_main_addon',(20,24,9.4,2.4),'Smeltery'),('beetle_breeder_main+beetle_breeder_addon',(20,28,7.8,1.8),'Farm (beetle breeder)'),('beetle_breeder_main+beetle_breeder_upgrade',(20,20,8.4,3),'Farm upgrade')],
     army=[('alchemist_main+alchemist_addon',(35,22,8.8,2.9),'Alchemist'),('hall_of_heroes_main',(26,20,10.4,3.4),'Hall of Heroes'),('dark_fortress_main',(25,20,11.2,3.3),'Dark Fortress'),('training_grounds_main',(35,24,8.4,1.8),'Training Grounds'),('training_grounds_main+training_grounds_upgrade',(35,20,8.8,3.3),'Academy upgrade'),('onyx_temple_main',(55,20,9,2.7),'Onyx Temple'),('onyx_temple_main+onyx_temple_upgrade',(55,20,9,3.1),'Silver Dome upgrade'),('bloodfire_main',(25,28,12.8,2),'Bloodfire'),('bloodfire_main+bloodfire_upgrade_main+bloodfire_upgrade_addon_1',(25,24,12.8,3),'Magma Forge upgrade'),('tower_of_faces_main',(30,12,9.4,4),'Tower of Faces'),('shadow_crystal_main',(30,14,9,3.6),'Shadow Crystal'),('spire_of_negation_main+spire_of_negation_addon',(-20,18,10,3.5),'Spire of Negation'),('spire_of_negation_main+spire_of_negation_upgrade_main+spire_of_negation_upgrade_addon',(-20,16,10.4,4),'Shadow Cathedral upgrade')])[k]; N=[((a,v),n) for a,v,n in N]; c=4 if k=='base' else 5
    def one(q): n,v=q; return pvb.shot(n,W,H,az=v[0],el=v[1],fov=v[2],target=(0,v[3],0),dist=60,ss=2)
S=Image.new('RGB',(W*c,H*((len(N)+c-1)//c)),(74,88,90)); D=ImageDraw.Draw(S)
for i,(a,t) in enumerate(N): x,y=W*(i%c),H*(i//c); S.paste(one(a),(x,y)); D.text((x+14,y+12),t,fill=(235,232,245),font=fo)
S.save(sys.argv[2],quality=88)
