"""Straight shots for bows, crossbows, the missile tank and arrow towers. Reads SpellForce2.exe, writes SpellForce2_straight.exe. The original is never changed.
CGdProjectileArrow and CGdProjectileTowerArrow call 0x8cd820(position, arc height 5.0, distance 50.0, first): height = line + arc * clamp(distance/50, .1, 2) * (1 - t*t). Arc height is set to 0."""
import hashlib,os,sys
SRC,DST='SpellForce2.exe','SpellForce2_straight.exe'; MD5='63511a9ed898dc00457c5fb588832b21'
PATCH=((0x4C973A,'680000a040','6800000000','every step of the flight'),(0x4C9CFF,'680000a040','6800000000','launch'),
 (0x4CC24A,'680000a040','6800000000','tower: every step'),(0x4CC3D8,'680000a040','6800000000','tower: launch'))
b=bytearray(open(SRC,'rb').read()); assert hashlib.md5(b).hexdigest()==MD5,'other version of the game: positions do not fit'
o=bytes(b)
for a,x,y,t in PATCH: assert b[a:a+5]==bytes.fromhex(x),hex(a); b[a:a+5]=bytes.fromhex(y); print(hex(a),x,'->',y,t)
assert not os.path.exists(DST) or '--force' in sys.argv,'already there'
open(DST,'wb').write(b); n=open(DST,'rb').read(); d=[i for i in range(len(o)) if o[i]!=n[i]]; assert len(o)==len(n)
print('changed bytes',[(hex(i),hex(o[i]),hex(n[i])) for i in d]); print(DST,hashlib.md5(n).hexdigest(),'original',hashlib.md5(open(SRC,'rb').read()).hexdigest())
