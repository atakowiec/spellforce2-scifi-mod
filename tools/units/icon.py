"""Unit icon 50x50 TGA in the original style. Header, footer and rounded-corner alpha are copied from the original icon."""
import bpy; from cfg import *; import prev,rend,cairocffi as cairo; from model import *; from PIL import Image,ImageFilter,ImageEnhance
from asm import make,fixw; D=OUT+'/step3'; os.makedirs(D,exist_ok=True); S=800
# portrait, transparent background
import types; keep=rend.reset
def rs(w,h,spp): keep(w,h,spp,ground=False); bpy.context.scene.render.film_transparent=True; bpy.context.scene.render.image_settings.color_mode='RGBA'
rend.reset=rs
prev.scene(OUT+'/step2',[('idlewar',0)],WORK+'/bust.png',az=-22,el=4,dist=3.4,lens=108,res=(1111,S),spp=48,team=(.03,.10,.45),target=(.02,0,1.86))
bust=Image.open(WORK+'/bust.png').convert('RGBA')
# background glow like the other Realm icons
y,x=np.mgrid[0:S,0:S]/S; g=np.exp(-(((x-.42)/.30)**2+((y-.50)/.42)**2)); bg=np.dstack([g*10,18+g*95,70+g*185]); 
# rifle silhouette, side view
k=fixw(make()[2]); V=k['V']; P=np.c_[V[:,1],-V[:,2]]; a=np.radians(52); R=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); P=(P-[-.22,-.06])@R; P=P*S*.60+[S*.25,S*.36]
sf=cairo.ImageSurface(cairo.FORMAT_A8,S,S); c=cairo.Context(sf); c.set_source_rgba(0,0,0,1); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND)
for f in k['F']: c.move_to(*P[f[0]]); c.line_to(*P[f[1]]); c.line_to(*P[f[2]]); c.close_path(); c.stroke_preserve(); c.fill()
m=Image.fromarray(np.ndarray((S,sf.get_stride()),'u1',sf.get_data())[:,:S].copy()); gl=np.array(m.filter(ImageFilter.GaussianBlur(34)))/255.; gl2=np.array(m.filter(ImageFilter.GaussianBlur(14)))/255.
bg=bg+np.clip(gl*1.7,0,1)[...,None]*np.array([0,150,120])+gl2[...,None]*np.array([0,90,60]); bg=bg*(1-np.array(m)[...,None]/255.)+np.array([2,5,12])*(np.array(m)[...,None]/255.)
im=Image.fromarray(np.clip(bg,0,255).astype('u1')).convert('RGBA')
bust=ImageEnhance.Brightness(bust).enhance(.80); off=(int(S*.27)-155,int(S*.02)); al=Image.new('L',(S,S)); al.paste(bust.split()[3],off); edge=al.filter(ImageFilter.MaxFilter(15)); im.paste((4,8,16,255),(0,0),edge); im.paste(bust,off,bust)
s=im.convert('RGB').resize((50,50),Image.LANCZOS); s=ImageEnhance.Contrast(s).enhance(1.12).filter(ImageFilter.UnsharpMask(.7,70,0))
o=rd(X+'icon_unit_realm_scout_up.tga'); oi=np.array(Image.open(X+'icon_unit_realm_scout_up.tga')); px=np.dstack([np.array(s)[...,::-1],oi[...,3]])[::-1]; out=o[:18]+px.astype('u1').tobytes()+o[18+10000:]; assert len(out)==len(o)
open(D+'/icon_unit_realm_scout_up.tga','wb').write(out); n=Image.open(D+'/icon_unit_realm_scout_up.tga'); assert (np.array(n)[...,3]==oi[...,3]).all()
W=Image.new('RGB',(1500,560),(60,60,60)); W.paste(n.convert('RGB').resize((500,500),Image.NEAREST),(0,0)); W.paste(Image.open(X+'icon_unit_realm_scout_up.tga').convert('RGB').resize((500,500),Image.NEAREST),(500,0)); W.paste(im.convert('RGB').resize((500,500)),(1000,0))
for i,q in enumerate(('paladin','scout','guard')): W.paste(n.convert('RGB') if q=='scout' else Image.open(X+f'icon_unit_realm_{q}_up.tga').convert('RGB'),(20+60*i,505))
W.save(WORK+'/icon_check.png')
