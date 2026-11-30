import json
d=json.load(open('hunt-spots.json'))
OX,OY=31744,30701   # site origin: px = x-OX, py = y-OY
import os
IMGW,IMGH=1685,2827
if os.path.exists('hunt-meta.json'):      # written by refresh_spawns.py (live Hunt Finder image size)
    _m=json.load(open('hunt-meta.json')); IMGW,IMGH=_m['width'],_m['height']
# 'home' = bounding box of the biggest contiguous occupied block of the surface floor (floor 7): the initial view.
# (Since 28 Nov 2026 the floors are 5003 wide: the mainland + small dungeon strips far to the east.)
home=None
try:
    from PIL import Image
    import numpy as np
    _occ=np.array(Image.open('minimap/floor-7.png').convert('RGBA'))[:,:,3]>0
    _cols=_occ.any(axis=0); _runs=[]; _s=None
    for _x,_v in enumerate(_cols):
        if _v and _s is None: _s=_x
        if not _v and _s is not None: _runs.append([_s,_x-1]); _s=None
    if _s is not None: _runs.append([_s,len(_cols)-1])
    _m2=[]
    for _r in _runs:
        if _m2 and _r[0]-_m2[-1][1]<60: _m2[-1][1]=_r[1]
        else: _m2.append(_r)
    def _area(r):
        ys=np.where(_occ[:,r[0]:r[1]+1].any(axis=1))[0]; return (r[1]-r[0]+1)*(ys.max()-ys.min()+1), [r[0],int(ys.min()),r[1],int(ys.max())]
    home=max((_area(r) for r in _m2),key=lambda a:a[0])[1]
except Exception as _e:
    print('home bbox skipped:',_e)

names=sorted(d.keys())
idx={n:i for i,n in enumerate(names)}

# per-floor points: [creatureIdx, px, py, amount, radius, time]
byfloor={z:[] for z in range(16)}
counts={}  # creature -> total
floorcount={z:0 for z in range(16)}
crByFloor={}  # name -> {floor:count}
for n,sp in d.items():
    counts[n]=0
    crByFloor[n]={}
    for s in sp:
        z=s['z']; px=s['x']-OX; py=s['y']-OY
        byfloor[z].append([idx[n],px,py,s.get('amount',1),s.get('radius',0),s.get('time',0)])
        counts[n]+=1; floorcount[z]+=1
        crByFloor[n][z]=crByFloor[n].get(z,0)+1

display={n:n.replace('-',' ').title() for n in names}

data={
  'names':names,
  'display':[display[n] for n in names],
  'total':[counts[n] for n in names],
  'crFloors':[sorted(crByFloor[n].keys()) for n in names],
  'byfloor':{str(z):byfloor[z] for z in range(16)},
  'floorcount':floorcount,
  'imgw':IMGW,'imgh':IMGH,'home':home,
  'creaturesTotal':len(names),
  'spawnsTotal':sum(counts.values()),
}
json.dump(data,open('map-data.json','w'),separators=(',',':'))
print("data written. creatures",len(names),"spawns",data['spawnsTotal'])
print("floors with spawns:",{z:c for z,c in floorcount.items() if c})
