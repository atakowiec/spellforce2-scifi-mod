import sys; from cfg import *; src_=open(HERE+'/icon2.py').read().split("team=(.03,.10,.45)")[0]; exec(src_); team=(.03,.10,.45); DD=OUT+'/elves'
none=shape(lambda c:None)
def star(x,y,r):
    def d(c):
        for k in range(4):
            a=k*np.pi/2+.0; q=.16*r; c.move_to(x+np.cos(a)*r,y+np.sin(a)*r); c.line_to(x+np.cos(a+np.pi/4)*q,y+np.sin(a+np.pi/4)*q); c.line_to(x,y); c.line_to(x+np.cos(a-np.pi/4)*q,y+np.sin(a-np.pi/4)*q); c.close_path(); c.fill()
    return d
U=U2(DD,'figure_realm_crystalranger',[('weapon_realm_crystalbow','palm_l')],team); an=Anim(rd(E0+'/archer/figure_elf_archer_aim.ska')); f=shot(U,an,1,az=-38,el=4,dist=7,fov=10.5,target=(.0,1.80,-.38))
a,_=compose('icon_unit_realm_elven_archer_up',E0+'/archer/icon_unit_realm_elven_archer_up.tga',f,none,shape(star(660,640,95)),'a')
U=U2(DD,'figure_realm_crystaldruid',[('weapon_realm_crystalstaff','palm_r')],team); an=Anim(rd(DD+'/figure_realm_crystaldruid_idlewar.ska')); f=shot(U,an,.05,az=22,el=5,dist=7,fov=9.4,target=(-.06,1.76,0))
b,_=compose('icon_unit_realm_elven_druid_up',E0+'/druid/icon_unit_realm_elven_druid_up.tga',f,none,shape(star(120,620,100)),'b')
U=U2(DD,'figure_realm_crystaltreant',[],team); an=Anim(rd(DD+'/figure_realm_crystaltreant_idle.ska')); f=shot(U,an,.1,az=24,el=4,dist=16,fov=10.6,target=(0,3.45,0))
c,_=compose('icon_unit_realm_elven_treant_up',E0+'/treant/icon_unit_realm_elven_treant_up.tga',f,none,none,'c')
W=Image.new('RGB',(1700,520),(60,60,60)); Q=(a,b,c); [W.paste(q.convert('RGB').resize((500,500),0),(520*i,0)) for i,q in enumerate(Q)]; [W.paste(q.convert('RGB'),(1600,60*i)) for i,q in enumerate(Q)]; W.save('/tmp/ic4.png')
