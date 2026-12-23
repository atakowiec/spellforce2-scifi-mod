"""Icons for both new units (50x50 TGA). Header, footer and corner alpha come from the original icons."""
from prev2 import *; import cairocffi as cairo; from PIL import ImageFilter,ImageEnhance
from cfg import *; D=OUT+'/icons'; os.makedirs(D,exist_ok=True); S=800; E0=os.path.join(HERE,'..','..','extracted')
def shot(U,an,t,size=(S,S),yaw=0,**k):
    c=Canvas(*size,bg=(0,0,0),**k); sh=c.shadow; c.shadow=lambda *a:None; U.draw(c,an,t,yaw=yaw); rgb=c.img(); a=Image.fromarray(((c.z>0)*255).astype('u1')).resize(rgb.size,Image.BOX); im=rgb.convert('RGBA'); im.putalpha(a); return im
def shape(draw):
    sf=cairo.ImageSurface(cairo.FORMAT_A8,S,S); c=cairo.Context(sf); c.set_source_rgba(0,0,0,1); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); draw(c); return Image.fromarray(np.ndarray((S,sf.get_stride()),'u1',sf.get_data())[:,:S].copy())
def compose(name,orig,fig,dark,light,out):
    y,x=np.mgrid[0:S,0:S]/S; g=np.exp(-(((x-.38)/.32)**2+((y-.45)/.45)**2)); bg=np.dstack([g*8,16+g*70,60+g*185]); bl=lambda m,r:np.array(m.filter(ImageFilter.GaussianBlur(r)))[...,None]/255.
    bg=bg+np.clip(bl(dark,34)*1.7,0,1)*np.array([0,150,120])+bl(dark,14)*np.array([0,90,60]); k=np.array(dark)[...,None]/255.; bg=bg*(1-k)+np.array([2,5,12])*k
    if light is not None: bg=bg+np.clip(bl(light,38)*2.2,0,1)*np.array([20,150,150])+np.clip(bl(light,14)*1.3,0,1)*np.array([60,130,90]); k=np.array(light)[...,None]/255.; bg=bg*(1-k)+np.array([235,255,255])*k
    im=Image.fromarray(np.clip(bg,0,255).astype('u1')).convert('RGBA'); al=fig.split()[3]; edge=al.filter(ImageFilter.MaxFilter(15)); im.paste((4,8,16,255),(0,0),edge); im.paste(ImageEnhance.Brightness(fig).enhance(.85),(0,0),al)
    s=im.convert('RGB').resize((50,50),Image.LANCZOS); s=ImageEnhance.Contrast(s).enhance(1.12).filter(ImageFilter.UnsharpMask(.7,70,0)); o=rd(orig); oi=np.array(Image.open(orig).convert('RGBA')); assert oi.shape==(50,50,4)
    px=np.dstack([np.array(s)[...,::-1],oi[...,3]])[::-1]; b=o[:18]+px.astype('u1').tobytes()+o[18+10000:]; assert len(b)==len(o); open(f'{D}/{name}.tga','wb').write(b); n=Image.open(f'{D}/{name}.tga').convert('RGBA'); assert np.abs(np.array(n)[...,:3].astype(int)-np.array(s)).max()==0; return n,im
team=(.03,.10,.45)
U=U2(OUT+'/soldier','figure_realm_bladetrooper',[],team); an=Anim(rd(E0+'/guard/figure_human_guard_idlewar.ska')); W=world(U.sk,an,0); h=W[U.sk.idx['head']][3,:3]; print('head',h)
f=shot(U,an,0,az=12,el=4,dist=6,fov=7.6,target=(h[0]-.17,h[1]-.14,h[2]-.02))
def hilt(c): c.set_line_width(40); c.move_to(150,640); c.line_to(175,760); c.stroke(); c.set_line_width(26); c.move_to(110,650); c.line_to(190,632); c.stroke()
def blade(c): c.set_line_width(40); c.move_to(145,610); c.line_to(48,70); c.stroke()
a,_=compose('icon_unit_realm_guard_up',E0+'/guard/icon_unit_realm_guard_up.tga',f,shape(hilt),shape(blade),'a')
T=U2(OUT+'/tank','figure_realm_missiletank',[('weapon_realm_missilepod','palm_r')],team); an=Anim(rd(OUT+'/tank/figure_realm_missiletank_aim.ska')); t=shot(T,an,1,az=38,el=14,dist=16,fov=12.4,target=(-.05,1.55,0))
def missile(c):
    c.translate(270,190); c.rotate(-2.5); c.scale(.78,.85); c.move_to(230,0); c.curve_to(190,-42,150,-42,110,-42); c.line_to(-150,-42); c.line_to(-215,-105); c.line_to(-240,-105); c.line_to(-215,0); c.line_to(-240,105); c.line_to(-215,105); c.line_to(-150,42); c.line_to(110,42); c.curve_to(150,42,190,42,230,0); c.fill()
b,_=compose('icon_unit_realm_mounted_crossbowman_up',E0+'/mounted/icon_unit_realm_mounted_crossbowman_up.tga',t,shape(missile),None,'b')
W=Image.new('RGB',(1700,520),(60,60,60)); [W.paste(q.convert('RGB').resize((500,500),0),(520*i,0)) for i,q in enumerate((a,b,Image.open(OUT+'/step3/icon_unit_realm_scout_up.tga')))]; [W.paste(q.convert('RGB'),(1600,60*i)) for i,q in enumerate((a,b,Image.open(OUT+'/step3/icon_unit_realm_scout_up.tga')))]; W.save('/tmp/ic.png')
