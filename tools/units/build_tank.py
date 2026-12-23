from makeunit import *; import tank as T
D=OUT+'/tank'; os.makedirs(D,exist_ok=True); sk=T.use()
c=parts.Parts(); T.body(c); figure(D,'figure_realm_missiletank','figure_realm_missiletank',c,None,sk,T.skeleton(),1024)
w=parts.Parts(); T.pod(w); static(D,'weapon_realm_missilepod','weapon_realm_missilepod',w,512)
