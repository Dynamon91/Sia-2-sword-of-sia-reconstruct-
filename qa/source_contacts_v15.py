"""Audit source boot-to-terrain alignment; manual source observations."""
from pathlib import Path
import json
p=Path(__file__).parent
a=json.loads((p/'source-contact-v14.json').read_text())
for r in a['foot']:
    old=r['model_y'];offset=5 if r['surface']==49 else 0
    r['old_visual_anchor_y']=old
    r['new_visual_anchor_y']=old+offset
    r['new_difference_px']=abs(r['world_foot'][1]-(old+offset))
    r['collision_y_unchanged']=old
    assert r['new_difference_px']<=2
a['lower_terrace_observation']={'359.5':{'native_terrain_top_y':96,'native_boot_tip_y':104},'363.0':{'native_terrain_top_y':97,'native_boot_tip_y':103},'359.2':{'native_terrain_top_y':96,'native_boot_tip_y':104},'361.0':{'native_terrain_top_y':96,'native_boot_tip_y':104}}
a['note']='Source boot tips extend into visible top face of the platform. Local render anchor +5 px, not a global collision shift. Original source collision code unavailable.'
(p/'source-contact-v15.json').write_text(json.dumps(a,indent=2))
print([(r['seconds'],r['estimated_difference_px'],r['new_difference_px']) for r in a['foot']])
