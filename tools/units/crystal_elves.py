"""Ranger, druid and treant grown from crystal, on the original elf skeletons. python crystal_elves.py"""
from crystal import *; EX=os.path.join(HERE,'..','..','extracted')+'/'; D=OUT+'/elves'
SRC={'archer':EX+'archer/figure_elf_archer.drs','druid':EX+'druid/figure_elf_druid.drs','treant':EX+'treant/figure_elf_treant.drs'}
def skel(u): k=Skel(fig_chunks(SRC[u])['skel']); return k,{n:k.bind[i][3,[0,2,1]] for n,i in k.idx.items()}
SD=((1,'_l'),(-1,'_r')); TD='texture_realm_crystaldruid'
# in the game sun light turned pale, shiny crystals white: tips are darker and shine is lower than in the first version
TEAL={CRY:[(0,(4,40,56)),(.32,(8,104,112)),(.68,(34,180,164)),(1,(140,240,214))],OPAL:[(0,(26,66,78)),(.45,(74,150,152)),(1,(158,222,212))]}
VIOLET={CRY:[(0,(30,6,62)),(.32,(92,22,156)),(.68,(158,58,226)),(1,(222,150,255))],OPAL:[(0,(70,26,92)),(.45,(150,78,176)),(1,(226,170,240))],DEEP:[(0,(72,4,66)),(.5,(186,28,138)),(1,(255,120,204))],DARK:[(0,(22,10,34)),(1,(78,46,98))],GLOW:[(0,(255,110,236)),(1,(255,214,255))]}
SPEC={CRY:46,OPAL:34,DEEP:46,GOLD:50}
def head(m,c,s,bone='head',druid=False):
    c=A3(*c); m.shard(c+[0,.03*s,.20*s],c+[0,-.03*s,-.18*s],.108*s,OPAL,bone,6,.40,.70,.98); m.bip(c+[0,-.075*s,.03*s],c+[0,-.02*s,.44*s] if druid else c+[0,.20*s,.44*s],.062*s,CRY,bone,5,.3)
    m.shard(c+[0,.05*s,.02*s],c+[0,.17*s,.34*s],.085*s,DEEP,bone,5,.3,.7)
    for q,_ in SD:
        m.bip(c+[q*.004*s,-.098*s,.008*s],c+[q*.118*s,-.052*s,.080*s],.036*s,DARK,bone,4,.42,.8); m.bip(c+[q*.018*s,-.128*s,.016*s],c+[q*.106*s,-.082*s,.070*s],.021*s,GLOW,bone,4,.42,.8)
        m.bip(c+[q*.075*s,.0,.02*s],c+[q*.25*s,.17*s,.30*s],.046*s,OPAL,bone,4,.3,.5); m.bip(c+[q*.09*s,.05*s,-.05*s],c+[q*.21*s,.27*s,.06*s],.036*s,CRY,bone,4,.3,.5)
def arm(m,r=1.):
    for q,s in SD:
        u,e,w=m.P('upper_arm'+s),m.P('lower_arm'+s),m.P('wrist'+s); m.shard(u+(u-e)*.08,e+(e-u)*.06,.045*r,DARK,'upper_arm'+s,5,.4,.8); m.shard(e+(e-w)*.10,w+(w-e)*.16,.058*r,CRY,'lower_arm'+s,5,.28,.72); m.bip(e+[q*.01,.02,-.02],e+(e-w)*.75+[q*.05,.07,.02],.034*r,TEAM,'lower_arm'+s,4,.35); m.band(w+(e-w)*.18,w-e,.050*r,.014,'lower_arm'+s,GOLD,5)
        i2=m.P('index_2'+s); m.bip(w,i2+(i2-w)*.35,.040*r,DARK,'wrist'+s,4,.4,.7); t=m.P('thumb_3'+s); m.bip(m.P('thumb_1'+s),t+(t-w)*.15,.018*r,DARK,'wrist'+s,3,.4)
def shoulders(m,b='shoulder',k=1.):
    for q,s in SD:
        o=m.P('upper_arm'+s); m.shard(o+[-q*.05,0,-.07],o+[q*.24*k,.07,.25*k],.092*k,OPAL,b+s,5,.34,.78,.75); m.bip(o+[0,.02,-.09],o+[q*.29*k,.10,.06*k],.062*k,TEAM,b+s,5,.36,.75); m.bip(o+[-q*.05,.04,-.03],o+[q*.10*k,.13,.33*k],.045*k,CRY,b+s,4,.32)
def torso(m,s1,s2,s3):
    m.shard((0,-.02,1.03),(0,-.03,1.40),.118,DARK,'pelvis',6,.42,.8,.8); m.shard((0,-.035,1.18),(0,-.03,1.58),.108,DARK,s1,6,.45,.95,.75); m.shard((0,-.06,1.30),(0,-.02,1.76),.170,OPAL,s2,6,.56,.86,.64); m.bip((0,-.140,1.42),(0,-.150,1.66),.050,GLOW,s2,5,.5,.7); m.band((0,-.02,1.17),(0,0,1),.128,.026,'pelvis',GOLD,7)
    for q,_ in SD: m.bip((q*.05,-.12,1.36),(q*.155,-.115,1.68),.040,CRY,s2,4,.4,.6)
    m.shard((0,.0,1.66),(0,-.0,1.86),.040,DARK,s3,5,.5,.95)
def ranger():
    sk,J=skel('archer'); m=Cr(J); torso(m,'spine_2','spine_5','neck_1'); head(m,(0,-.01,1.895),.92); arm(m); shoulders(m)
    m.bip((0,-.105,1.19),(0,-.13,.74),.062,TEAM,'pelvis',4,.28,.35); m.bip((0,.08,1.18),(0,.15,.70),.070,TEAM,'pelvis',4,.28,.35)
    for q,s in SD:
        h,k,a,b=[m.P(n+s) for n in('hip','knee','ankle','ball')]; m.bip(h+[q*.05,.0,.06],h+[q*.17,.03,-.42],.070,CRY,'hip'+s,4,.3,.45); m.shard(h+[0,0,.05],k-[0,0,.03],.082,OPAL,'hip'+s,5,.26,.80); m.shard(k+[0,0,.06],a-[0,0,.06],.076,CRY,'knee'+s,5,.24,.66); m.bip(k+[0,-.03,-.10],k+[0,-.11,.17],.044,GOLD,'knee'+s,4,.4,.8); m.bip(k+[0,.03,-.04],k+[q*.02,.13,-.30],.040,TEAM,'knee'+s,4,.3)
        m.bip(a+[0,.06,.02],b+[0,-.14,-.01],.050,OPAL,'ankle'+s,4,.45,.8)
        for x,z,mt in((.13,.80,DEEP),(.24,.98,CRY),(.33,1.22,TEAM)): m.bip((q*x*.45,.09,1.66),(q*x*1.35,.30+.10*x,z),.066,mt,'spine_5',4,.28,.32,(q*.5,1,0))                 # shard cloak
        m.shard((q*.26,.20,1.80),(q*.34,.24,2.14),.040,GLOW,'spine_5',4,.45,.8)                                                                                       # hovering light crystals
    m.bip((0,.09,1.68),(0,.34,.86),.078,CRY,'spine_5',4,.28,.32,(0,1,0))
    for i in(-1,0,1): m.bip((.05+.03*i,.14,1.46),(.13+.055*i,.19,1.98+.05*(i==0)),.024,GLOW if i==0 else CRY,'special_1',4,.8)                                           # quiver of light
    save_fig(m,sk,SRC['archer'],D+'/figure_realm_crystalranger.drs',[['pelvis','spine_2','spine_5','neck_1','head','special_1'],[b+s for _,s in SD for b in('shoulder','upper_arm','lower_arm','wrist','hip','knee','ankle')]])
    b=Cr(); O=A3(0,0,0)                                                                                                                                                # bow: local x = towards the archer, y = along the bow
    b.shard((.005,-.20,0),(.005,.20,0),.030,GOLD,'b',5,.3,.95); b.bip((-.02,0,0),(-.17,0,0),.030,GLOW,'b',4,.4)
    for q in(1,-1): b.shard((0,q*.10,0),(-.055,q*.56,0),.040,DEEP,'b',4,.4,.85,.8,(0,0,1)); b.shard((-.06,q*.42,0),(.215,q*.98,0),.050,CRY,'b',5,.28,.66,.75,(0,0,1)); b.bip((-.05,q*.44,0),(-.20,q*.72,0),.028,TEAM,'b',4,.35,.6,(0,0,1)); b.bip((.02,q*.62,0),(.02,q*.92,0),.022,OPAL,'b',4,.3,.6,(0,0,1)); b.band((-.045,q*.45,0),(-.1,q,0),.046,.014,'b',GOLD,5)
    b.rod((.185,-.92,0),(.185,.92,0),.0075,GLOW,'b',3); save_static(b,D+'/weapon_realm_crystalbow.drs')
ORB=[b+s for b in('knee','ankle','ball') for _,s in SD]; ORT=[f'toe_in_0{i}'+s for i in range(3) for _,s in SD]                                                                                                                 # free leg bones of the druid: orbiting crystals
def druid():
    sk,J=skel('druid'); m=Cr(J); torso(m,'spine_1','spine_4','neck_1'); head(m,(0,-.01,1.895),.92,druid=True); arm(m,.92); shoulders(m,k=.9)
    m.shard((0,-.01,1.10),(0,.0,.16),.090,GLOW,'pelvis',5,.30,.72)
    for i in range(8):
        a=2*np.pi*(i+.5)/8; d=A3(np.sin(a),-np.cos(a),0); L=(.16,.28)[i%2]; bn='pelvis'
        if abs(np.sin(a))>.8: bn='special_2'+('_l' if np.sin(a)>0 else '_r')
        m.shard(A3(0,-.01,1.15)+d*.09,A3(0,-.01,L)+d*(.44 if i%2 else .38),.118,(CRY,TEAM)[i%2],bn,4,.40,.86,.30,d)
        a+=np.pi/8; d=A3(np.sin(a),-np.cos(a),0); m.bip(A3(0,-.01,1.20)+d*.10,A3(0,-.01,.80)+d*.36,.072,OPAL,'pelvis',4,.42,.32,d)
    for q,s in SD:                                                                                                                                                     # crystal wings on the cape bones
        for i in range(1,6):
            a=m.P(f'mantle_{i}'+s); e=m.P(f'mantle_{i+1}'+s) if i<5 else a+(a-m.P('mantle_4'+s))*1.1; d=e-a; o=A3(q*.05*i,.0,0); m.bip(a-d*.18+[0,.02,0],e+d*.42+o,.105-.008*i,(CRY,TEAM,DEEP,CRY,TEAM)[i-1],f'mantle_{i}'+s,4,.42,.22,(q*.25,1,.1)); m.bip(a+[q*.02,.03,0],a+d*.75+[q*(.20+.03*i),.05,.06],.050,(GLOW if i in(2,4) else OPAL),f'mantle_{i}'+s,4,.35,.3,(0,1,0))
    for i in range(9):                                                                                                                                                 # halo
        a=np.pi*(-.12+1.24*i/8); d=A3(np.cos(a),0,np.sin(a)); c=A3(0,.15,1.93); m.bip(c+d*.27,c+[0,.02,0]+d*(.53 if i%2==0 else .40),.030,GLOW if i%2==0 else GOLD,'neck_1',4,.35,.6)
    for i,b in enumerate(ORB): c=m.P(b); m.shard(c-[0,0,.13],c+[0,0,.17],.050,GLOW if i%2 else CRY,b,4,.44,.8)
    save_fig(m,sk,SRC['druid'],D+'/figure_realm_crystaldruid.drs',[['pelvis','spine_1','spine_4','neck_1','head','special_2_l','special_2_r']+ORB,[b+s for _,s in SD for b in('shoulder','upper_arm','lower_arm','wrist','mantle_1','mantle_2','mantle_3','mantle_4','mantle_5')]],TD)
    b=Cr(); b.shard((.02,.84,.0),(.02,-.80,.0),.026,DARK,'b',5,.3,1.)                                                                                                    # staff: head at -y
    for y in(.52,-.06,-.62): b.band((.02,y,0),(0,-1,0),.040,.018,'b',GOLD,5)
    b.shard((.02,-.74,0),(.02,-1.42,0),.098,GLOW,'b',6,.42,.72)
    for i in range(4): a=np.pi/2*i+.4; d=A3(np.cos(a),0,np.sin(a)); b.shard(A3(.02,-.60,0)+d*.02,A3(.02,-1.22,0)+d*.19,.038,(GOLD,OPAL)[i%2],'b',4,.42,.8,.6,d); b.bip(A3(.02,-.62,0)+d*.03,A3(.02,-.84,0)+d*.20,.030,CRY,'b',4,.4)
    b.bip((.02,.78,0),(.02,1.02,0),.034,CRY,'b',4,.35); save_static(b,D+'/weapon_realm_crystalstaff.drs',TD)
def treant():
    sk,J=skel('treant'); m=Cr(J); r=np.random.default_rng(5); up=A3(0,0,1)
    m.shard((0,-.03,1.42),(0,-.03,2.30),.40,DARK,'spine00',6,.40,.85,.8); m.shard((0,-.03,1.85),(0,-.03,2.95),.43,DARK,'spine01',6,.45,.95,.8); m.shard((0,-.06,2.40),(0,-.06,3.45),.50,DARK,'spine02',7,.55,.80,.8)
    for i in range(9):
        a=2*np.pi*(i+.5)/9; d=A3(np.sin(a),-np.cos(a)*.82,0); fr=np.cos(a)>.8; h=r.uniform(-.10,.10); m.shard(A3(0,-.03,1.62+h)+d*.30,A3(0,-.03,(2.62 if fr else 3.12)+h)+d*(.50 if fr else .66),.205,(CRY,OPAL,CRY,TEAM,CRY,DEEP,TEAM,CRY,OPAL)[i],'spine01',5,.5,.84,.8,d)
    for i in range(6): a=2*np.pi*(i+.5)/6; d=A3(np.sin(a),-np.cos(a),0); m.bip(A3(0,-.03,1.95)+d*.30,A3(0,-.03,1.30)+d*.50,.15,(CRY,OPAL)[i%2],'spine00',4,.4,.6,d)
    for i in range(7):                                                                                                                                                 # collar
        a=2*np.pi*(i+.5)/7; d=A3(np.sin(a),-np.cos(a)*.85,0); m.bip(A3(0,-.10,2.98)+d*.30,A3(0,-.08,3.36+.10*(np.cos(a)<0))+d*.66,.155,(OPAL,CRY)[i%2],'spine02',4,.42,.55,d)
    m.shard((0,-.40,2.18),(0,-.50,3.06),.185,GLOW,'spine02',6,.46,.78,.8); m.band((0,-.03,1.72),(0,0,1),.46,.065,'spine00',GOLD,8)
    for q,s in SD:
        for z,x in((2.30,.30),(2.62,.36),(2.94,.38)): m.bip((q*x,-.40,z),(q*.10,-.66,z+.10),.060,GOLD,'spine02',4,.35)
        o=m.P('arm_up'+s)+[q*.22,0,.02]                                                                                                                               # shoulder crystals
        for v,l,rr,mt,bn in(((q*.55,.0,1),1.12,.215,CRY,'shoulder'),((q*1,-.10,.62),.86,.19,OPAL,'arm_up'),((q*.15,.30,1),1.0,.18,TEAM,'shoulder'),((q*.8,.55,.5),.74,.15,CRY,'arm_up'),((q*.55,-.65,.55),.66,.14,DEEP,'arm_up'),((q*.30,.05,1),1.38,.12,GLOW,'shoulder')): d=n_(v); m.shard(o-d*.22,o+d*l*.84,rr,mt,bn+s,5,.36,.78,.88)
        u,e,w,p=[m.P(n+s) for n in('arm_up','arm_low','wrist','palm')]; m.shard(u,e+(e-u)*.10,.205,DARK,'arm_up'+s,6,.45,.88); m.shard(e+(e-w)*.18,w+(w-e)*.16,.245,CRY,'arm_low'+s,6,.55,.72); m.bip(e+[0,.06,-.06],e+[q*.24,.36,.52],.115,TEAM,'arm_low'+s,5,.32); m.bip(e+(w-e)*.2+[q*.10,0,.05],e+(w-e)*.8+[q*.34,.05,.18],.090,OPAL,'arm_low'+s,4,.4); m.band(w+(e-w)*.16,w-e,.215,.05,'arm_low'+s,GOLD,7)
        m.shard(w+(w-p)*.7,p+(p-w)*1.0,.195,CRY,'wrist'+s,6,.5,.85); m.bip(p+[q*.05,.02,.10],p+[q*.36,.10,.34],.080,DEEP,'wrist'+s,4,.35)
        for f,rr in(('index',.105),('mid',.11),('pinky',.095),('thumb',.095)):
            a,b,c=[m.P(f'{f}0{i}'+s) for i in range(3)]; m.bip(a+(a-b)*.35,b+(b-a)*.30,rr,(CRY if f!='mid' else OPAL),f'{f}00'+s,5,.45,.95); m.bip(b+(b-c)*.25,c+n_(c-b)*.26,rr*.80,CRY,f'{f}01'+s,4,.3)
        h,k,a=[m.P(n+s) for n in('hip','knee','ankle')]; m.shard(h+[0,0,.18],k-[0,0,.10],.235,DARK,'hip'+s,6,.36,.84); m.shard(h+[q*.12,-.10,.16],k+[q*.12,-.20,.10],.17,OPAL,'hip'+s,5,.40,.8,.6,(q*.4,-1,0)); m.bip(h+[q*.14,.02,.12],h+[q*.40,.06,-.62],.16,TEAM,'hip'+s,4,.34,.6,(q,.2,0)); m.shard(k+[0,0,.20],a-[0,0,.12],.225,CRY,'knee'+s,6,.40,.80); m.shard(k+[0,-.10,-.20],k+[q*.03,-.32,.34],.11,OPAL,'knee'+s,5,.40,.75,.7); m.band(k+[0,.0,.03],h-a,.235,.045,'knee'+s,GOLD,7)
        for t,rr,mt in(('toe_in',.115,CRY),('toe_out',.125,OPAL),('toe_bck',.11,CRY)): x,y=m.P(t+'_00'+s),m.P(t+'_02'+s); m.shard(a+[0,0,.10]+(x-a)*[.3,.3,0],y*[1,1,0]+n_((y-x)*[1,1,0])*.12+[0,0,.02],rr,mt,'ankle'+s,4,.45,.8,.9)
        m.bip(a+[0,-.02,.12],A3(a[0]-q*.02,a[1]-.62,.02),.10,DEEP,'ankle'+s,4,.45)
        for x,z,l,rr,mt in((.16,2.95,1.05,.15,CRY),(.42,2.85,.85,.14,DEEP),(.30,2.45,.75,.13,OPAL)): d=n_((q*x*.55,.62,.75)); m.shard(A3(q*x,.20,z)-d*.1,A3(q*x,.20,z)+d*l,rr,mt,'spine02',5,.38,.76,.85)      # back crystals
    for i,b in enumerate(ORT): o=m.P(b); m.shard(o-[0,0,.24],o+[0,0,.34],.092,GLOW if i%2 else CRY,b,4,.44,.8)                                                               # orbit the crown
    c=A3(0,-.34,3.62); m.shard(c+[0,.10,.40],c+[0,-.06,-.46],.215,OPAL,'head',6,.42,.72,.92); m.shard(c+[0,-.16,.02],c+[0,.0,.66],.10,CRY,'head',5,.35,.7)
    for q,_ in SD: m.bip(c+[q*.01,-.17,-.02],c+[q*.24,-.08,.15],.075,DARK,'head',4,.42,.8); m.bip(c+[q*.04,-.235,.01],c+[q*.215,-.145,.13],.044,GLOW,'head',4,.42,.8); m.shard(c+[q*.10,.02,.10],c+[q*.52,.10,.62],.080,OPAL,'head',5,.3,.68); m.bip(c+[q*.10,-.04,-.18],c+[q*.20,-.14,-.62],.050,CRY,'head',4,.3); m.bip(c+[q*.04,-.10,-.26],c+[q*.07,-.20,-.74],.042,DEEP,'head',4,.3)
    for i in range(9):                                                                                                                                                 # crown: branches with floating leaves
        a=2*np.pi*i/9+.25; o=(.42,.95,.70)[i%3]; d=n_(A3(np.cos(a)*o,np.sin(a)*o*.9,1.)); b=A3(0,-.10,3.62); L=(1.28,1.05,1.32)[i%3]; m.bip(b+d*.05,b+d*L,.070,(DARK,GOLD)[i%2],'head',4,.22)
        for j in range(4):
            u=n_(d+r.normal(0,.6,3)*[1,1,.5]); p=b+d*L*(.66+.13*j)+n_(r.normal(0,1,3)*[1,1,.6])*(.15+.03*j); m.bip(p-u*.16,p+u*.36,.118,(CRY,GLOW,CRY,TEAM,CRY,OPAL)[(i+j*2)%6],'head',4,.42,.5)
    SS=[s for _,s in SD]; save_fig(m,sk,SRC['treant'],D+'/figure_realm_crystaltreant.drs',[['spine00','spine01','spine02','head']+[b+s for s in SS for b in('shoulder','hip','knee','ankle')]+ORT,[b+s for s in SS for b in('arm_up','arm_low','wrist')+tuple(f'{f}0{i}' for f in('index','mid','pinky','thumb') for i in(0,1))]])
def arrow():
    m=Cr(); m.shard((0,.40,0),(0,-.42,0),.026,GLOW,'b',4,.25,.9); m.shard((0,-.16,0),(0,-.62,0),.062,CRY,'b',5,.36,.7)                                                    # flies towards -y
    for a in(90,210,330): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); m.bip((c*.01,.22,s*.01),(c*.13,.50,s*.13),.036,TEAM if a==90 else OPAL,'b',4,.4,.35,(-s,0,c))
    a=m.arrays(); write_static(X+'weapon_human_scout_crossbow.drs',D+'/fx/ME_RealmCrystal_Arrow.drs',a,'TX_RealmCrystal_Arrow_col','TX_RealmCrystal_Arrow_spec'); print('arrow tris',len(a['F']))
if __name__=='__main__':
    os.makedirs(D+'/fx',exist_ok=True); atlas(D,TEAL,SPEC); atlas(D,VIOLET,SPEC,TD); ranger(); druid(); treant(); arrow()
    im=Image.open(D+f'/{TX}_col.dds').convert('RGB').resize((256,128),Image.BOX); dds_tools.write_dds(im,D+'/fx/TX_RealmCrystal_Arrow_col.dds','DXT1'); dds_tools.write_dds(Image.new('RGBA',(256,128),(60,60,60,255)),D+'/fx/TX_RealmCrystal_Arrow_spec.dds','DXT3')
