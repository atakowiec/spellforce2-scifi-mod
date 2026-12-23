from makeunit import *; import gunship as G
D=OUT+'/gunship'; os.makedirs(D,exist_ok=True); sk=G.use()
c,r=parts.Parts(),parts.Parts(); G.center(c); G.right(r); figure(D,'figure_realm_hovergunship','figure_realm_hovergunship',c,r,sk,G.skeleton(),1024)
tex.PAL[GLOW]=((150,240,255),10); w=parts.Parts(); G.emitter(w); static(D,'weapon_realm_arccoil','weapon_realm_arccoil',w,128)
