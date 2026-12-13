"""Second-pass floating-island evidence audit (w1l1_next exposures).

Re-measures, directly from the supplied reference frames:
- the collectible recorded mid-air in the 175 s exposure (area 11 gap),
- the platform guard's recorded standing spot in the 178 s exposure (area 12),
and asserts that the committed manifest and the gameplay source constants
still describe exactly those measurements. Nothing here infers geometry that
the frames do not show.
"""
from pathlib import Path
import argparse, hashlib, json, re
import numpy as np
from PIL import Image
from scipy.ndimage import label

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'assets/island_next_manifest.json'

def palette(path):
    b=path.read_bytes()
    words=np.frombuffer(b[:512],dtype='<u2')
    return np.array([[(int(w)>>s&31)*255//31 for s in (0,5,10)] for w in words],dtype=np.uint8)

def template_best(frame,rgb,opaque,xr,yr):
    best=[]
    h,w=opaque.shape
    for y in yr:
        for x in xr:
            if y+h>frame.shape[0] or x+w>frame.shape[1]:continue
            patch=frame[y:y+h,x:x+w]
            best.append((float(np.abs(patch-rgb).mean(axis=2)[opaque].mean()),x,y))
    best.sort()
    return best[0],best[1]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--check',action='store_true')
    ap.add_argument('--output',type=Path,default=ROOT/'build/island-next-audit.json')
    args=ap.parse_args()
    manifest=json.loads(MANIFEST.read_text())

    room=palette(ROOT/'assets/room.bin')
    frames={name:np.asarray(Image.open(ROOT/name).convert('RGB')).astype(np.int16)
            for name in manifest['sources']}
    for name,expected in manifest['sources'].items():
        digest=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
        assert digest==expected,(name,'reference bytes changed')

    # 175 s exposure: collectible sprite origin inside the island gap.
    gb=(ROOT/'assets/ambient_gems.bin').read_bytes()
    gem_idx=np.frombuffer(gb[512:768],dtype=np.uint8).reshape(16,16)
    gem_rgb=room[gem_idx];gem_op=gem_idx>0
    gem=manifest['gem_gap_island']
    (best,runner_up)=template_best(frames[gem['source']],gem_rgb,gem_op,
                                   range(82,107),range(84,107))
    err,x,y=best
    measured={'origin':[x,y],'mae_rgb':round(err,4),'runner_up_mae_rgb':round(runner_up[0],4)}
    assert [x,y]==gem['sprite_origin'],('gem origin drifted',measured)
    assert abs(err-gem['template_mae_rgb'])<0.05,('gem match error changed',measured)
    assert runner_up[0]-err>20,('gem match not unique',measured)
    ys,xs=np.nonzero(gem_op)
    measured['opaque_bbox']=[int(xs.min())+x,int(ys.min())+y,int(xs.max())+x,int(ys.max())+y]

    # 178 s exposure: platform guard standing spot against the committed view.
    f178=frames['reference/w1l1_next/178.png']
    v12=room[np.frombuffer((ROOT/'assets/lever_entry_background.bin').read_bytes()[512:],
                           dtype=np.uint8).reshape(160,240)]
    diff=np.abs(f178-v12.astype(np.int16)).mean(axis=2)
    changed=(diff>12);changed[:14]=False;changed[:,204:]=False;changed[45:,204:]=False
    lab,n=label(changed,np.ones((3,3)))
    guard_box=None
    for i in range(1,n+1):
        ys_,xs_=np.nonzero(lab==i)
        box=(int(xs_.min()),int(xs_.max()),int(ys_.min()),int(ys_.max()))
        if len(ys_)>400 and box[0]<100 and box[1]<110:guard_box=box
    guard=manifest['guard_platform_area12']
    assert guard_box==tuple(guard['recorded_bbox']),('guard bbox drifted',guard_box)
    sb=(ROOT/'assets/guard2_sprite.bin').read_bytes()
    sp=np.frombuffer(sb,dtype=np.uint8).reshape(55,34);sp_op=sp>0
    sp_rgb=room[sp]
    (gbest,grunner)=template_best(f178,sp_rgb,sp_op,range(38,73),range(6,31))
    gerr,gx,gy=gbest
    assert [gx,gy]==guard['best_template_origin'],('guard origin drifted',[gx,gy])
    assert abs(gerr-guard['template_mae_rgb'])<0.05,('guard match error changed',gerr)
    measured['guard']={'best_template_origin':[gx,gy],'mae_rgb':round(gerr,4),
                       'runner_up_mae_rgb':round(grunner[0],4),
                       'position_variable_ex':gx+6}

    # Source constants must equal the measured configuration.
    game=(ROOT/'src/game.c').read_text()
    header=(ROOT/'src/game.h').read_text()
    main=(ROOT/'src/main.c').read_text()
    assert re.search(r'#define GEM_COUNT 6',header),'GEM_COUNT must stay 6'
    assert re.search(r'\{11,89,90,5\}',game),'area 11 collectible constants missing'
    assert re.search(r'kind==3\?52:',game),'guard patrol left bound must stay 52'
    assert 'big_digit' in main and 'game.gems<6' in main,'provisional pickup counter branch missing'

    report={'reference_only':True,'playable_content_added':True,
            'sources':{k:manifest['sources'][k] for k in manifest['sources']},
            'gem_gap_island':{k:v for k,v in measured.items() if k!='guard'},
            'guard_platform_area12':measured['guard'],
            'limits':manifest['limits']}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print('PASS island next evidence: collectible at',measured['origin'],
          'guard spot',guard['recorded_bbox'],'match manifest and source constants')

if __name__=='__main__':
    main()
