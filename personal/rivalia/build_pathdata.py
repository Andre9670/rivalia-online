"""Genera gli asset di pathfinding definitivi: walk-grid RLE (block=4, 100% walkable) + transitions.
Eseguito una volta; build_html.py li inlina."""
from PIL import Image
import json,os,collections
# Walkable colors. NOTE on the greys (Andrea's ground-truth, verified on z7+z11):
#  - (153,153,153) light grey = stone floor (Thais streets, dungeons) → WALKABLE
#  - (102,102,102) dark grey  = ALWAYS non-walkable (mountains on surface, rock/walls underground).
#    It's the same RGB for cave-floor artifacts, but treating it as wall matches the game everywhere.
# Walkable colours = the ones monsters actually stand on (Hunt Finder spawn centres per colour, 30 Nov 2026), nothing else:
#   grass (0,204,0) 1814 spawns | stone floor (153,153,153) 4504 | cave/dirt floor (153,102,51) 5205 | sand (255,204,153) 118 | ice (204,255,255) 792
# NOT walkable (0 or 1 spawn centre on hundreds of thousands of tiles): trees (0,102,0) 130k tiles, orange (255,102,0) 124k, (153,51,0) 316k,
# light green (0,255,0) 38k, solid rock (51,51,51) 136k, white (255,255,255) cliff/ridge lines, dark grey (102,102,102) walls, red (255,51,0) walls, water.
# Yellow (255,255,0) is a floor-change tile: it is not in the grid either, you can never walk ACROSS one (Andrea, 30 Nov).
# Andrea's ground truth on the greys: (153,153,153) light grey = stone floor (Thais streets, dungeons) -> walkable; (102,102,102) dark grey = ALWAYS a wall.
WALK_BASE={(0,204,0),(255,204,153),(153,153,153),(153,102,51),(204,255,255)}
# pathdata-open.json = tiles that are NOT walkable by colour but can be passed (Andrea: a thin dark-grey piece of mountain can be a pillar you walk UNDER,
# e.g. the entrance of the dragon cave north of Darashia). Not deducible from the colour: the thin dark-grey outlines are everywhere. Entries are
# world coordinates {floor,x,y,reason}; candidates can be proposed from spawn evidence (a spawn-bearing area walled off by ONE dark-grey tile) and approved by hand.
OPEN=set()
if os.path.exists('pathdata-open.json'):
    for o in json.load(open('pathdata-open.json')): OPEN.add((o['floor'],o['x']-31744,o['y']-30701))
def is_walk_col(fl,col):
    return col in WALK_BASE   # (102,102,102) dark grey deliberately excluded on ALL floors
YELLOW=(255,255,0); NF=16; B=1   # block=1 → 1 minimap pixel = 1 game tile (no downsampling; avoids false walls)
ims=[Image.open(f'minimap/floor-{f}.png').convert('RGB') for f in range(NF)]
W,H=ims[0].size; GW=(W+B-1)//B; GH=(H+B-1)//B; PX=[im.load() for im in ims]
def is_walk_px(fl,x,y): return 0<=fl<NF and 0<=x<W and 0<=y<H and is_walk_col(fl,PX[fl][x,y])
def build(fl):
    px=PX[fl];rows=[]
    for y in range(H):
        row=[('1' if (is_walk_col(fl,px[x,y]) or (fl,x,y) in OPEN) else '0') for x in range(W)]
        rows.append(''.join(row))
    return rows
grids=[build(fl) for fl in range(NF)]
# ---------------------------------------------------------------------------------------------
# TRANSITIONS v2 (30 Nov 2026) -- rebuilt from Andrea's reading of the yellow dots:
#   * a yellow dot = a floor-change tile (stairs / ladder / rope spot / hole), 1 minimap pixel = 1 tile
#   * dots that COINCIDE on two adjacent floors  -> a passage between them (stairs)            kind 0
#   * an ORPHAN dot (no partner on the floor above NOR below) with ground above it -> a hidden hole above  kind 1
#   * an orphan dot with no ground above: nothing is inferred (a stair going up into unmapped space); kind 2 is no longer produced
# Findings that drove this (see PATHFINDER notes in the rivalia-map skill):
#   - the old rule dropped 1-pixel dots (comp size >= 2) but ~80% of the underground dots are single pixels
#   - multi-pixel yellow blocks are stairs too (Andrea), so no size filter
#   - 85% of coinciding dots are at offset (0,0); a 1-tile offset covers the rest
# Measured on the 12.5k Hunt Finder spawns (connected to a surface landmass): old rule 31%, this one 62% with only the walkable colours spawns stand on
# (earlier, looser versions reached 67-88% only by walking through cave walls / rock / trees). The rest are teleport/quest-gated areas and islands.
NEAR=1      # max offset (tiles) between the two dots of a pair
LAND=1      # how far (tiles) the landing tile may be from the dot (fallback when no odd-coloured pixel is found)
HID=3       # hidden hole above an orphan dot: it may sit up to 3 tiles away (Demona 2, Edron Bog Raider 3, Nivarya 3 in the documented cases)
def yellow_pixels(fl):
    px=PX[fl];ys=set()
    for y in range(H):
        for x in range(W):
            if px[x,y]==YELLOW: ys.add((x,y))
    seen=set();keep=set()
    for s in ys:
        if s in seen:continue
        st=[s];seen.add(s);c=[]
        while st:
            x,y=st.pop();c.append((x,y))
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    n=(x+dx,y+dy)
                    if n in ys and n not in seen:seen.add(n);st.append(n)
        keep.update(c)   # Andrea (30 Nov): more than one yellow pixel together = stairs (e.g. the two 2x9 bars of Nivarya), never decoration
    return keep
def walk_at(fl,x,y): return 0<=fl<NF and 0<=x<W and 0<=y<H and (is_walk_col(fl,PX[fl][x,y]) or (fl,x,y) in OPEN)
def landing(fl,x,y,r):
    if walk_at(fl,x,y): return (x,y)
    best=None;bd=99
    for dx in range(-r,r+1):
        for dy in range(-r,r+1):
            if walk_at(fl,x+dx,y+dy):
                d=dx*dx+dy*dy
                if d<bd:bd=d;best=(x+dx,y+dy)
    return best
def near_dot(P,fl,x,y):
    """nearest yellow dot of floor fl within NEAR tiles of (x,y) (exact first)"""
    if not 0<=fl<NF:return None
    best=None;bd=99
    for dx in range(-NEAR,NEAR+1):
        for dy in range(-NEAR,NEAR+1):
            if (x+dx,y+dy) in P[fl]:
                d=dx*dx+dy*dy
                if d<bd:bd=d;best=(x+dx,y+dy)
    return best
def odd_pixel(fl,x,y):
    """a pixel whose colour differs from a uniform neighbourhood (Andrea: the hidden hole is drawn as a lone pale-blue pixel in the grey floor of Nivarya)"""
    if not (1<=x<W-1 and 1<=y<H-1): return False
    c=PX[fl][x,y]; nb=[PX[fl][x+i,y+j] for i in(-1,0,1) for j in(-1,0,1) if (i,j)!=(0,0)]
    from collections import Counter
    top,n=Counter(nb).most_common(1)[0]
    return n>=6 and top!=c and c!=YELLOW and is_walk_col(fl,top)
def hidden_landing(fl,x,y):
    best=None;bd=99
    for dx in range(-HID,HID+1):
        for dy in range(-HID,HID+1):
            xx,yy=x+dx,y+dy
            if walk_at(fl,xx,yy) and odd_pixel(fl,xx,yy):
                d=dx*dx+dy*dy
                if d<bd:bd=d;best=(xx,yy)
    return best or landing(fl,x,y,LAND)
YP=[yellow_pixels(fl) for fl in range(NF)]
# Andrea's refinement (30 Nov 2026): a dot that already has a partner on the floor BELOW is a stair, nothing is implied above.
# A dot with NO partner on either side ("orphan": e.g. nothing on floor 6, a dot on 7, nothing on 8) can only be a ladder/rope
# spot going UP, so there is probably a hidden hole at the same spot on the floor above (think of Thais' sewer grates):
# you may DESCEND through it even though the upper floor has no yellow dot there.
# If the floor above has no walkable tile there (e.g. open ground on the surface), the orphan is a hole going down instead.
trans=set();cnt={0:0,1:0,2:0}
for fl in range(NF):
    for (x,y) in YP[fl]:
        q_up=near_dot(YP,fl-1,x,y); q_dn=near_dot(YP,fl+1,x,y)
        if q_dn:                                                         # coinciding dots (stairs): stored once, usable both ways
            e=(fl,x,y,fl+1,q_dn[0],q_dn[1],0)
            if e not in trans:trans.add(e);cnt[0]+=1
        if not q_up and not q_dn:                                        # orphan dot
            L=hidden_landing(fl-1,x,y) if fl>0 else None
            if L: trans.add((fl,x,y,fl-1,L[0],L[1],1));cnt[1]+=1          # hidden hole above (both ways)
            # (no ground above: nothing is inferred - a lone dot with no partner and no floor above is a stair going up into unmapped space)
# in-game knowledge the minimap cannot encode (closed doors, dead-end stairs...): pathdata-blocked.json drops every transition that departs from
# or arrives at a tile within r of a listed (floor, x, y) (world coordinates). Add entries here instead of special-casing places in the code.
if os.path.exists('pathdata-blocked.json'):
    blocked=json.load(open('pathdata-blocked.json'))
    def is_blocked(fl,x,y):
        wx,wy=x+31744,y+30701
        return any(b['floor']==fl and abs(wx-b['x'])<=b.get('r',0) and abs(wy-b['y'])<=b.get('r',0) for b in blocked)
    n0=len(trans)
    trans={e for e in trans if not is_blocked(e[0],e[1],e[2]) and not is_blocked(e[3],e[4],e[5])}
    print('blocked by pathdata-blocked.json:',n0-len(trans),'transitions')
trans=sorted(trans)
# compact: [floor,x,y,toFloor,toX,toY,kind]   kind 0 = coinciding dots (both ways), 1 = hidden hole above, 2 = hole down
json.dump([list(e) for e in trans],open('pathdata-trans.json','w'),separators=(',',':'))
print('transitions:',len(trans),'| stairs(coinciding dots)',cnt[0],'| hidden hole above',cnt[1],'| hole down',cnt[2])

# LANDING TILES: a yellow pixel with no transition of its own that belongs to a yellow block where another pixel DOES have one is the landing/step of that
# staircase (e.g. the 2-pixel block of the floor-11 stair at (33255-33256,32179): only (33256) pairs with floor 10, you arrive there and must walk off through the
# other pixel). It is walkable. Lone yellow blocks without any transition stay blocked (unknown).
# OFF BY DEFAULT (set LANDING=1 to enable): applied globally it revives the invalid Svargrond/Nivarya tower hop; the single stair that needed it is in pathdata-open.json.
used=set()
for e in trans:
    used.add((e[0],e[1],e[2])); used.add((e[3],e[4],e[5]))
landing_px=set()
for fl in range(NF):
    ys=YP[fl]; seen=set()
    for s in ys:
        if s in seen:continue
        st=[s];seen.add(s);c=[]
        while st:
            x,y=st.pop();c.append((x,y))
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    n=(x+dx,y+dy)
                    if n in ys and n not in seen:seen.add(n);st.append(n)
        if any((fl,x,y) in used for x,y in c):
            for x,y in c:
                if (fl,x,y) not in used: landing_px.add((fl,x,y))
for fl in range(NF):
    for y in range(H):
        row=None
        for (f2,x,y2) in landing_px:
            pass
if os.environ.get('LANDING','0')!='1': landing_px=set()
byrow=collections.defaultdict(list)
for (fl,x,y) in landing_px: byrow[(fl,y)].append(x)
for (fl,y),xs in byrow.items():
    r=list(grids[fl][y])
    for x in xs: r[x]='1'
    grids[fl][y]=''.join(r)
if os.environ.get('LANDING','0')!='1': landing_px=set()
print('landing tiles made walkable:',len(landing_px))
def rle(s):
    out=[];cur='0';run=0
    for ch in s:
        if ch==cur:run+=1
        else:out.append(run);cur=ch;run=1
    out.append(run);return out
SOFT={(255,51,0),(255,102,0),(153,51,0)}   # red mining nodes, lava and cave-rock walls: not walkable, but you can slip past them DIAGONALLY (Andrea, 30 Nov: red nodes; cave walls drawn tile by tile form diagonal corridors); building walls (dark grey), white ridges, trees, water and stairs are hard
soft=[[ ''.join('1' if PX[fl][x,y] in SOFT else '0' for x in range(W)) for y in range(H)] for fl in range(NF)]
grid_rle={'block':B,'gw':GW,'gh':GH,'w':W,'h':H,'floors':[[rle(r) for r in g] for g in grids],'soft':[[rle(r) for r in g] for g in soft]}
json.dump(grid_rle,open('pathdata-grid.json','w'),separators=(',',':'))

