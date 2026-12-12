"""Separate test user directory with an absolute descriptor path into this checkout."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]; profile=ROOT/'TestProfile'; mods=profile/'mod'
if (profile/'dlc_load.json').exists(): raise SystemExit('Profile exists. Nothing overwritten.')
mods.mkdir(parents=True,exist_ok=True)
descriptor=(ROOT/'mod/RoadsAndReserves/descriptor.mod').read_text()
(mods/'RoadsAndReserves.mod').write_text(descriptor+'\npath="'+(ROOT/'mod/RoadsAndReserves').as_posix()+'"\n')
(profile/'dlc_load.json').write_text(json.dumps({'disabled_dlcs':[],'enabled_mods':['mod/RoadsAndReserves.mod']}))
print('Created isolated user directory:',profile)
