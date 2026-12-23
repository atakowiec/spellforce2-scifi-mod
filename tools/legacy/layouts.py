import json, subprocess
L={
 'main':[('basemodule_C',0,0,0,0),('basemodule_E',0,0,1.0,180),
         ('basemodule_garage',-2.05,0.1,0,90),('roofmodule_solarpanels',-2.05,0.1,1.0,0),
         ('basemodule_A',2.05,0.1,0,-90),('roofmodule_solarpanels',2.05,0.1,1.0,45),
         ('structure_tall',0,-2.1,0,0),('landingpad_large',0,-2.1,2.0,0),('landingpad_small',0,2.15,0,0),
         ('lights',-1.05,1.4,0,0),('lights',1.05,1.4,0,0)],
 'human':[('cargodepot_A',-2.0,-2.15,0,0),('windturbine_tall',2.05,-2.25,0,0),('lights',-1.05,-1.2,0,45),('lights',1.05,-1.2,0,45),('containers_A',2.6,-1.4,0,0)],
 'elves':[('lander_A',2.05,2.05,0,30),('spacetruck_large',2.85,1.0,0,-60),('containers_A',1.35,2.75,0,0)],
 'dwarves':[('drill_structure',-2.05,2.05,0,0),('cargo_B_stacked',-2.9,1.2,0,15),('cargo_A_stacked',-1.25,2.85,0,-20)],
}
for k,v in L.items():
    r=subprocess.run(['python3','/tmp/hq/compose2.py','--',json.dumps(v),f'/tmp/hq/raw_{k}.npz'],capture_output=True,text=True)
    print(k,[l for l in r.stdout.splitlines() if 'RAW' in l] or r.stderr[-500:])
