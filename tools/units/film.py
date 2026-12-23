import subprocess,sys; from fast import *; from PIL import ImageDraw,ImageFont
d=OUT+'/step2'; U=Unit(d); q=lambda n:Anim(rd(f'{d}/figure_human_scout_{n}.ska')); o=lambda n:Anim(rd(X+f'figure_human_scout_{n}.ska')); C={'shoot':q('shoot'),'walk':q('walk'),'run':q('run'),'aim':o('aim'),'idlewar':o('idlewar'),'idle':o('idle')}
bolt=load_static(d+'/projectile_human_scout_bolt.drs')[0]; bt=np.array(Image.open(d+'/projectile_realm_mech_bolt_col.dds').convert('RGBA')); bt[...,3]=255; bt=np.ascontiguousarray(bt)
fps=30; n=int(fps*(1.5+1.4167)*2); f0=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1440x640','-r',str(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
for i in range(n):
    t=i/fps; im=Image.new('RGB',(1440,640)); u=t%(1.5+1.4167)
    a=Canvas(720,640,az=62,el=12,dist=9,fov=17,target=(0,1.12,-.35)); 
    if u<1.5: U.draw(a,C['aim'],u/1.5)
    else:
        U.draw(a,C['shoot'],(u-1.5)/1.4167); z=-.9-(u-1.5)*22
        if z>-14: V=bolt['V']+np.array([-.05,1.72,z]); a.mesh(V,bolt['N'],bolt['UV'],bolt['F'],bt)
    im.paste(a.img(),(0,0))
    b=Canvas(360,640,az=32,el=14,dist=9,fov=17,target=(0,1.12,0)); U.draw(b,C['run'],(t/.6667)%1); im.paste(b.img(),(720,0))
    c=Canvas(360,640,az=32,el=14,dist=9,fov=17,target=(0,1.12,0)); U.draw(c,C['walk'],t%1); im.paste(c.img(),(1080,0))
    D=ImageDraw.Draw(im)
    for x,s in ((16,'aim (original) + shoot (new)'),(736,'run (new)'),(1096,'walk (new)')): D.text((x,606),s,fill=(225,232,235),font=f0)
    if i in (0,46,50,60,75): im.save(f'/tmp/fr{i}.png')
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
