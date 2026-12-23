"""Icons of the military elves and dwarves"""
import sys; from cfg import *; from mil import UM,Anim,EX; import stalker,fieldtech,strider,siege,howitzer
src_=open(HERE+'/icon2.py').read().split("team=(.03,.10,.45)")[0]; src_=src_.replace("def shot(","def shot_(").replace("bg=np.dstack([g*8,16+g*70,60+g*185])","bg=np.dstack([a_+g*b_ for a_,b_ in BGC])"); exec(src_); team=(.03,.10,.45); BLUE=((0,8),(16,70),(60,185)); EMB=((34,200),(8,62),(6,8)); VIO=((30,110),(8,40),(48,170)); BGC=BLUE; none=shape(lambda c:None)
def shot(U,an,t,**k):
    c=Canvas(S,S,bg=(0,0,0),**k); g=Canvas(S,S,bg=(0,0,0),**k); c.shadow=g.shadow=lambda *a:None; U.draw(c,g,an,t); rgb=c.img(); a=Image.fromarray(((c.z>0)*255).astype('u1')).resize(rgb.size,Image.BOX); im=rgb.convert('RGBA'); im.putalpha(a); return im
A_=lambda p:Anim(rd(p)); R=[]
def go(name,folder,U,an,t,bg,**k):
    global BGC; BGC=bg; o=f'{E0}/{folder}/{name}.tga'; q,_=compose(name,o,shot(U,an,t,**k),none,None,'x'); R.append(q)
M='/mnt/user-data/uploads/Spellforce 2 Gold Edition/base/gfx/figures/fraction_1/'
go('icon_unit_realm_elven_archer_up','archer',UM(OUT+'/stalker','figure_realm_stalker',[('weapon_realm_railrifle','palm_l')],stalker.GL,team),A_(M+'figure_realm_mech_idlewar.ska'),0,BLUE,az=24,el=4,dist=9,fov=6.2,target=(.22,1.60,-.25))
go('icon_unit_realm_elven_druid_up','druid',UM(OUT+'/fieldtech','figure_realm_fieldtech',[('weapon_realm_emitterstaff','palm_r')],fieldtech.GL,team),A_(EX+'druid/figure_elf_druid_idle.ska'),.1,VIO,az=26,el=6,dist=9,fov=6.4,target=(.0,1.80,0))
go('icon_unit_realm_elven_treant_up','treant',UM(OUT+'/strider','figure_realm_strider',[],strider.GL,team),A_(EX+'treant/figure_elf_treant_idle.ska'),.1,BLUE,az=26,el=6,dist=18,fov=8.8,target=(0,3.15,0))
go('icon_unit_realm_dwarven_defender_up','dwarf_defender',UM(OUT+'/siege','figure_realm_siegeguard',[('weapon_realm_powerhammer','palm_r'),('weapon_realm_blastshield','lower_arm_attach_l')],siege.GL,team),A_(EX+'dwarf_defender/figure_dwarf_defender_idle.ska'),.1,EMB,az=16,el=8,dist=9,fov=7.4,target=(.04,1.40,0))
go('icon_unit_realm_dwarven_elite_up','dwarf_elite',UM(OUT+'/siege','figure_realm_breacher',[('weapon_realm_breachsaw','palm_r'),('weapon_realm_breachsaw','palm_l')],siege.GL,team),A_(EX+'dwarf_elite/figure_dwarf_elite_idle.ska'),.1,EMB,az=14,el=8,dist=9,fov=7.6,target=(.0,1.42,0))
go('icon_unit_realm_dwarven_onager_up','dwarf_onager',UM(howitzer.D,howitzer.NAME,[],howitzer.GL,team),A_(f'{howitzer.D}/{howitzer.NAME}_idle.ska'),.1,EMB,az=38,el=12,dist=20,fov=11.5,target=(0,1.6,0))
W=Image.new('RGB',(1230,420),(60,60,60)); [W.paste(q.convert('RGB').resize((200,200),0),(5+205*i,5)) for i,q in enumerate(R)]; [W.paste(q.convert('RGB'),(5+60*i,230)) for i,q in enumerate(R)]; W.save('/tmp/ic8.png')
