"""Clips of the Void Thrall: drone_anim.py with other names and slow turns of the ring (both ring halves turn together, the shards turn the other way)"""
import thrall,drone; from pactkit import *; drone.UD=PD+'/voidelf_slave'
s=open(HERE+'/drone_anim.py').read()
def sub(a,b,n=1):
    global s; assert s.count(a)>=1,a; s=s.replace(a,b)
sub('figure_realm_builderdrone_','figure_voidelf_slave_'); sub('sg=(1,-1,-1,1)[j]','sg=(1,1,-1,-1)[j]'); sub("m=drone_(); keep=[i for i,b in enumerate(m.B) if b in('spine_5',)]; VB=np.array(m.V)[keep][:,[0,2,1]]","VB=np.array([(x,z,y) for z,w,d in((1.0,.13,.12),(1.3,.32,.27),(1.55,.42,.33),(1.86,.3,.25),(1.93,.27,.22)) for x,y in((w*np.cos(a),.03+d*np.sin(a)) for a in np.arange(10)*np.pi/5)]+[(q*.34,2.42,.52) for q in(-1,1)]+[(.45*np.cos(a),.8,.03+.45*np.sin(a)) for a in np.arange(8)*np.pi/4])")
# whole or half turns: the ring is the same after half a turn
sub('m=max(2,int(turns*16)+1)','m=max(3,int(turns*16)+1)')
for a,b in(("idle,34,1,10","idle,34,1,1"),("special,60,1,10","special,60,1,2"),("war,34,1,10","war,34,1,1.5"),("carryidle,34,1,12","carryidle,34,1,1"),(",13,1,2)",",13,1,.5)"),(",11,1,2)",",11,1,.5)"),("build,25,1,2","build,25,1,1"),("drill,61,1,2","drill,61,1,1"),("lenya,49,1,6","lenya,49,1,1"),("attack,33,1,2","attack,33,1,1"),("hit(q),5,1,.25","hit(q),5,1,0"),("w=720;","w=200;")): sub(a,b)
exec(compile(s,'thrall_anim','exec'))
