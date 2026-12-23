"""Paint a round sci-fi ground pad (metal plates + glowing rings, alpha fade at edge) -> DXT5 DDS.
python decal_paint.py out_col.dds R G B      e.g. 0.25 0.85 1.0 (cyan) / 0.35 1.0 0.35 (green)"""
import cairocffi as cairo, math, random, numpy as np, sys
from PIL import Image
sys.path.insert(0,__import__('os').path.dirname(__file__)); from dds_tools import write_dds
def paint(glow,N=1024):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s); random.seed(3); c.set_source_rgb(0.17,0.18,0.20); c.paint(); P=N/12
    for i in range(12):
        for j in range(12):
            g=0.20+random.uniform(-0.035,0.035); c.set_source_rgb(g,g+0.01,g+0.025); c.rectangle(i*P+3,j*P+3,P-6,P-6); c.fill()
            c.set_source_rgba(1,1,1,0.06); c.rectangle(i*P+3,j*P+3,P-6,2); c.fill()
            if random.random()<0.25:
                c.set_source_rgba(0,0,0,0.25)
                for k in range(4): c.rectangle(i*P+12,j*P+14+k*12,P-24,4); c.fill()
            c.set_source_rgb(0.12,0.12,0.13)
            for (a,b) in ((10,10),(P-10,10),(10,P-10),(P-10,P-10)): c.arc(i*P+a,j*P+b,2.5,0,2*math.pi); c.fill()
    r,g,b=glow; cx=N/2
    def ring(rad,w,al): c.set_source_rgba(r,g,b,al); c.set_line_width(w); c.arc(cx,cx,rad,0,2*math.pi); c.stroke()
    for rad,w in ((N*0.44,10),(N*0.30,6),(N*0.12,5)): ring(rad,w*3,0.18); ring(rad,w,0.95)
    c.set_line_width(5)
    for k in range(8):
        a=k*math.pi/4; c.set_source_rgba(r,g,b,0.9); c.move_to(cx+math.cos(a)*N*0.12,cx+math.sin(a)*N*0.12); c.line_to(cx+math.cos(a)*N*0.30,cx+math.sin(a)*N*0.30); c.stroke()
        for d in (0.36,0.40): c.arc(cx+math.cos(a+math.pi/8)*N*d,cx+math.sin(a+math.pi/8)*N*d,6,0,2*math.pi); c.fill()
    buf=np.frombuffer(s.get_data(),np.uint8).reshape(N,N,4)[...,[2,1,0]].copy()
    yy,xx=np.mgrid[0:N,0:N]; rr=np.hypot(xx-cx,yy-cx)/(N/2); alpha=(np.clip((0.98-rr)/0.12,0,1)**1.5*255).astype(np.uint8)
    return Image.fromarray(np.dstack([buf,alpha]),'RGBA')
if __name__=='__main__': write_dds(paint(tuple(map(float,sys.argv[2:5]))),sys.argv[1],'DXT5')
