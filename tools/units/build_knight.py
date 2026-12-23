from makeunit import *; import knight as K
D=OUT+'/knight'; os.makedirs(D,exist_ok=True); sk=K.use(); tex.PAL[ORNG]=((206,158,62),46)
c,r=parts.Parts(),parts.Parts(); K.center(c); K.right(r); figure(D,'figure_realm_cyberpaladin','figure_realm_cyberpaladin',c,r,sk,fig_chunks(K.SRC)['skel'],1024)
w=parts.Parts(); K.shield(w); static(D,'weapon_realm_kiteshield','weapon_realm_kiteshield',w,256)
tex.PAL[GLOW]=((196,250,255),10); w=parts.Parts(); K.saber(w); static(D,'weapon_realm_longsaber','weapon_realm_longsaber',w,128)
