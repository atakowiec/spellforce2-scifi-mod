"""Showcase of the military elves and dwarves"""
from mil import *; import stalker,fieldtech,strider,siege,howitzer; from PIL import ImageDraw,ImageFont
M='/mnt/user-data/uploads/Spellforce 2 Gold Edition/base/gfx/figures/fraction_1/'; A_=lambda p:Anim(rd(p)); EA=lambda u,f,n:A_(f'{EX}{u}/figure_{f}_{n}.ska')
def units(team=(.05,.22,.95)): return dict(
 r=UM(OUT+'/stalker','figure_realm_stalker',[('weapon_realm_railrifle','palm_l')],stalker.GL,team),d=UM(OUT+'/fieldtech','figure_realm_fieldtech',[('weapon_realm_emitterstaff','palm_r')],fieldtech.GL,team),t=UM(OUT+'/strider','figure_realm_strider',[],strider.GL,team),
 g=UM(OUT+'/siege','figure_realm_siegeguard',[('weapon_realm_powerhammer','palm_r'),('weapon_realm_blastshield','lower_arm_attach_l')],siege.GL,team),b=UM(OUT+'/siege','figure_realm_breacher',[('weapon_realm_breachsaw','palm_r'),('weapon_realm_breachsaw','palm_l')],siege.GL,team),h=UM(howitzer.D,howitzer.NAME,[],howitzer.GL,team))
FT='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
def page(L,title,path):
    W=Image.new('RGB',(2100,1500)); q=ImageDraw.Draw(W)
    for i,(n,sub,u,a,t,fov,ty,az,dx) in enumerate(L):
        W.paste(scene(700,900,[(u,a,t,(0,0,0),0)],fov=fov,az=az,el=12,target=(dx,ty,0),dist=30),(700*i,0)); W.paste(scene(700,600,[(u,a,t,(0,0,0),0)],fov=fov*.80,az=az+165,el=16,target=(0,ty,0),dist=30),(700*i,900))
        q.text((700*i+28,64),n,font=ImageFont.truetype(FT%'-Bold',34),fill=(240,245,248)); q.text((700*i+28,108),sub,font=ImageFont.truetype(FT%'',21),fill=(200,212,216))
    q.text((28,16),title,font=ImageFont.truetype(FT%'-Bold',26),fill=(150,170,176)); W.save(path,quality=92)
if __name__=='__main__':
    u=units(); idw=A_(M+'figure_realm_mech_idlewar.ska')
    page([('Ranger','stealth sniper with a rail rifle',u['r'],idw,0,5.3,1.18,28,.05),('Druid','field tech with tool arms and emitter staff',u['d'],EA('druid','elf_druid','idle'),.1,5.5,1.12,25,0),('Treant','assault walker with a crystal reactor',u['t'],EA('treant','elf_treant','idle'),.1,10.6,2.25,25,0)],'ELVES: stealth and special forces','/home/claude/military_elves.jpg')
    page([('Defender','siege guard with blast shield and power hammer',u['g'],EA('dwarf_defender','dwarf_defender','idle'),.1,4.7,.95,-22,0),('Elite','breacher with two chain saws',u['b'],EA('dwarf_elite','dwarf_elite','idle'),.1,4.9,1.0,14,0),('Catapult','tracked howitzer, digs in when it stops',u['h'],A_(f'{howitzer.D}/{howitzer.NAME}_idle.ska'),.1,11.0,1.5,38,0)],'DWARVES: heavy siege engineers','/home/claude/military_dwarves.jpg')
    G=[('r',idw,x*1.5-3.2,-3.0) for x in range(4)]+[('d',EA('druid','elf_druid','idlewar'),x*2.2-1.2,-.7) for x in range(2)]; G=[(u[k],a,.1+.17*i,(x,0,z),0) for i,(k,a,x,z) in enumerate(G)]+[(u['t'],EA('treant','elf_treant','walk'),.1,(5.2,0,1.8),0)]+[(u['g'],EA('dwarf_defender','dwarf_defender','idlewar'),.1*i,(-6.2+1.5*i,0,.6+.3*i),0) for i in range(3)]+[(u['b'],EA('dwarf_elite','dwarf_elite','idlewar'),.2*i,(-6.6+1.9*i,0,3.4),0) for i in range(2)]+[(u['h'],A_(f'{howitzer.D}/{howitzer.NAME}_aim.ska'),1,(0,0,4.6),0)]
    scene(2100,1200,G,fov=15.5,az=25,el=34,target=(-.4,.8,1.0),dist=50).save('/home/claude/military_army.jpg',quality=92)
