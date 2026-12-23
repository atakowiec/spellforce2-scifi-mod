from makeunit import *; import soldier as S
D=OUT+'/soldier'; os.makedirs(D,exist_ok=True); sk=S.use()
c,r=parts.Parts(),parts.Parts(); S.center(c); S.right(r); figure(D,'figure_realm_bladetrooper','figure_realm_bladetrooper',c,r,sk,fig_chunks(S.SRC)['skel'])
tex.PAL[GLOW]=((196,250,255),10); w=parts.Parts(); S.saber(w); static(D,'weapon_realm_energyblade','weapon_realm_energyblade',w,128)
tex.PAL[GLOW]=((70,225,255),10); w=parts.Parts(); S.buckler(w); static(D,'weapon_realm_energybuckler','weapon_realm_energybuckler',w,256)
