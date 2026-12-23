import sys; sys.path.insert(0,__file__.rpartition('/')[0] or '.')
import drone; from drone import *
drone.UD='goods'; os.makedirs(drone.UD,exist_ok=True); UD=drone.UD
textures(); [stat(f(),f'{UD}/good_human_worker_{n}.drs',UT+'_col',UT+'_spec') for n,f in GOODS.items()]
