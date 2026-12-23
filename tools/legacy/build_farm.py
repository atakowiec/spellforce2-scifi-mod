import sys; sys.path.insert(0,'/tmp/hq'); exec(open('/tmp/hq/hqlib.py').read())
build('/tmp/hq/raw_farm.npz','building_realm_human_farm_main.drs','building_realm_human_farm_main.drs','futurefarm')
build('/tmp/hq/raw_farmup.npz','building_realm_human_farm_upgrade.drs','building_realm_human_farm_upgrade.drs','futurefarm')
import io
from PIL import Image
exec(open('/tmp/hq/build_hq.py').read().split('# textures')[1].split('t=Image.open')[0])
dds_mip(Image.open('/tmp/hq/farm_atlas.png'),'/mnt/user-data/outputs/building_realm_futurefarm_col.dds')
dds_mip(Image.new('L',(1024,1024),40),'/mnt/user-data/outputs/building_realm_futurefarm_spec.dds')
