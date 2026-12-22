#!/usr/bin/env python3
"""Build the 📜 Quest guides data for the map.

  python3 build_quest_guides.py        -> quest-guides.json  (steps, checks, candidate stops)
                                          quest-guides-img.json (id -> data URI, embedded in the map)
                                          quest-img/<id>.webp (the photos, lossy WebP, committed so the build is reproducible without the PDFs)

Everything "Rivalia" in the output is COMPUTED from the repo data (npcs.json, items-data.json,
insights-data.json). Coordinates are never invented: a step gets a candidate stop only when the repo
already has a position for that NPC (Tibiantis-7.7 approx) or hunt-area entrance (Rivalia wiki).
The wiki photos come from the PDFs Andrea printed (extracted with `pdfimages -png`, see EXTRACT_DIR).
"""
import base64, hashlib, io, json, os, sys
from PIL import Image
from quest_guides_content import QUESTS

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT_DIR = os.environ.get('QG_EXTRACT_DIR',
    '/tmp/claude-0/-home-user-rivalia-online/1d29cdfa-aad8-5bc3-be84-f89cda061cf2/scratchpad/quests')
IMG_DIR = os.path.join(HERE, 'quest-img')

# image id -> extracted file (page-number, running-number from `pdfimages -p`)
SRC = {
 'ban-route':'ban/i-003-011','ban-cave1':'ban/i-003-012','ban-cave2':'ban/i-004-014','ban-info':'ban/i-004-015',
 'ape-hairycles':'ape/i-004-019','ape-dworc-route':'ape/i-005-022','ape-dworc-cage':'ape/i-006-025','ape-dworc-door':'ape/i-006-026',
 'ape-padreia':'ape/i-007-029','ape-chor-route':'ape/i-009-034','ape-chor-door':'ape/i-010-037','ape-dimension':'ape/i-012-042',
 'ape-stones':'ape/i-013-045','ape-fibula':'ape/i-015-050','ape-hair':'ape/i-022-065','ape-m9-a':'ape/i-024-070','ape-m9-b':'ape/i-024-071',
 'ape-m9-c':'ape/i-024-072','ape-vases':'ape/i-025-075','ape-levers':'ape/i-025-076','ape-door':'ape/i-026-081',
 'ape-statue':'ape/i-026-082','ape-statue2':'ape/i-027-087',
 'exp-northport':'exp/i-003-012','exp-porthope':'exp/i-003-013','exp-kaz':'exp/i-004-014','exp-keys':'exp/i-005-015',
 'exp-key3802':'exp/i-006-016','exp-hole':'exp/i-006-019','exp-brooch':'exp/i-007-020','exp-folda1':'exp/i-009-022',
 'exp-folda2':'exp/i-009-023','exp-folda3':'exp/i-009-024','exp-bf1':'exp/i-011-025','exp-bf1b':'exp/i-011-026',
 'exp-bf2':'exp/i-012-027','exp-bf3':'exp/i-012-028','exp-rose':'exp/i-015-029','exp-urn1':'exp/i-016-030','exp-urn2':'exp/i-016-031',
 'exp-orc1':'exp/i-019-039','exp-orc2':'exp/i-020-040','exp-poet1':'exp/i-021-041','exp-poet2':'exp/i-021-042',
 'exp-poet3':'exp/i-021-043','exp-poet4':'exp/i-022-044',
}

def load(p):
    return json.load(open(os.path.join(HERE, p), encoding='utf-8'))

def process_images(used):
    """Lossy WebP (q82): the wiki shots are small game screenshots; lossless was ~100 KB each (4.5 MB total)."""
    os.makedirs(IMG_DIR, exist_ok=True)
    out, total = {}, 0
    for iid in sorted(used):
        src = os.path.join(EXTRACT_DIR, SRC[iid] + '.png')
        keep = os.path.join(IMG_DIR, iid + '.webp')
        if os.path.exists(src):
            im = Image.open(src).convert('RGB')
            im.save(keep, 'WEBP', quality=82, method=6)
        elif not os.path.exists(keep):
            sys.exit('missing image %s (%s) - run on a machine that has the extracted PDF images' % (iid, src))
        raw = open(keep, 'rb').read()
        w, h = Image.open(keep).size
        out[iid] = {'u': 'data:image/webp;base64,%s' % base64.b64encode(raw).decode(), 'w': w, 'h': h}
        total += len(raw)
    return out, total

def main():
    npcs = {n['name']: n for n in load('npcs.json')['npcs']}
    items = load('items-data.json')['items']
    item_names = {i['n'].lower(): i for i in items}
    areas = {a['name']: a for a in load('insights-data.json')['areas']}
    bestiary = set(load('catalog-stats.json'))
    spawns = load('hunt-spots.json')
    OX, OY = 31744, 30701   # px = x - 31744, py = y - 30701

    used, quests = set(), []
    for q in QUESTS:
        # --- Rivalia check (computed, never assumed)
        chk_npc = []
        for nm in q['needs_npcs']:
            n = npcs.get(nm)
            chk_npc.append({'n': nm, 'ok': bool(n), 'city': n['city'] if n else None,
                            'sells': [s['item'] for s in (n or {}).get('sells', [])][:4]})
        chk_item = []
        for label, cands in q['needs_items']:
            hit = next((c for c in cands if c.lower() in item_names), None)
            chk_item.append({'n': label, 'ok': bool(hit), 'as': hit if hit and hit.lower() != label.lower() else None})
        chk_mob = [{'n': m, 'ok': m in bestiary} for m in q.get('needs_mobs', [])]
        steps_n = 0
        parts = []
        for p in q['parts']:
            st = []
            for s in p['steps']:
                steps_n += 1
                o = {'k': steps_n, 't': s['t']}
                for key in ('say', 'risk', 'rt', 'miss'):
                    if s.get(key): o[key] = s[key]
                if s.get('img'):
                    o['img'] = [[i, c] for i, c in s['img']]
                    used.update(i for i, _ in s['img'])
                if s.get('who'):
                    o['who'] = [{'n': w, 'ok': w in npcs} for w in s['who']]
                st_ = s.get('stop')
                if st_:
                    if 'npc' in st_ and st_['npc'] in npcs:
                        n = npcs[st_['npc']]
                        if n.get('px') is not None:
                            o['stop'] = {'label': n['name'], 'px': n['px'], 'py': n['py'], 'z': n['z'],
                                         'src': 'NPC directory (Tibiantis 7.7, approximate)'}
                    elif 'xyz' in st_:
                        x, y, z = st_['xyz']
                        o['stop'] = {'label': st_['label'], 'px': x - OX, 'py': y - OY, 'z': z,
                                     'src': 'TibiaWiki mapper coordinates (converted), approximate'}
                    elif 'spawn' in st_:
                        x0, y0, x1, y1 = st_['box']
                        pts = [p for p in spawns.get(st_['spawn'], []) if p['z'] == st_['z'] and x0 <= p['x'] <= x1 and y0 <= p['y'] <= y1]
                        if pts:
                            n = sum(p['amount'] for p in pts)
                            cx = round(sum(p['x'] * p['amount'] for p in pts) / n); cy = round(sum(p['y'] * p['amount'] for p in pts) / n)
                            o['stop'] = {'label': '%s ×%d' % (st_['label'], n), 'px': cx - OX, 'py': cy - OY, 'z': st_['z'],
                                         'src': 'Hunt Finder spawn data (centre of %d spawn points), approximate' % len(pts)}
                    elif 'area' in st_ and st_['area'] in areas:
                        a = areas[st_['area']]; e = a.get('entrance') or {}
                        if e.get('px') is not None:
                            o['stop'] = {'label': a['name'] + ' (entrance)', 'px': e['px'], 'py': e['py'], 'z': e['z'],
                                         'src': 'hunt-area entrance (Rivalia wiki data)'}
                st.append(o)
            parts.append({'id': p['id'], 'title': p['title'], 'steps': st})
        quests.append({
            'id': q['id'], 'emoji': q['emoji'], 'title': q['title'], 'short': q['short'], 'src': q['src'], 'srcn': q.get('srcn', 'Tibia Latina'),
            'meta': q['meta'], 'bring': q['bring'],
            'danger': [{'k': k, 'h': h, 't': t} for k, h, t in q['danger']],
            'doubts': q['doubts'], 'parts': parts, 'nsteps': steps_n,
            'check': {'npcs': chk_npc, 'items': chk_item, 'mobs': chk_mob},
        })
    imgs, total = process_images(used)
    json.dump({'quests': quests,
               'credit': 'Steps and photos adapted from the Tibialatin Wiki and the TibiaWiki (Fandom, CC BY-SA; images © their authors). '
                         'Wiki map labels are in Spanish (Baja = go down · Aqui = here · Comienzo = start · Destino = destination · Llave = key · Entrada = entrance).'},
              open(os.path.join(HERE, 'quest-guides.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({k: v for k, v in imgs.items()}, open(os.path.join(HERE, 'quest-guides-img.json'), 'w'), separators=(',', ':'))
    print('quests:', [(q['id'], q['nsteps']) for q in quests], '| images:', len(imgs), '| %.0f KB raw' % (total / 1024))
    for q in quests:
        c = q['check']
        print(' ', q['id'], 'NPC ok:', [x['n'] for x in c['npcs'] if x['ok']], '| NPC missing:', [x['n'] for x in c['npcs'] if not x['ok']])
        print('      items ok:', sum(x['ok'] for x in c['items']), '/', len(c['items']), '| missing:', [x['n'] for x in c['items'] if not x['ok']])
        if c['mobs']: print('      mobs ok:', [x['n'] for x in c['mobs'] if x['ok']], '| missing:', [x['n'] for x in c['mobs'] if not x['ok']])
        print('      stops:', [(s['k'], s['stop']['label']) for p in q['parts'] for s in p['steps'] if s.get('stop')])
    for a, b in (('ban/i-003-012', 'ban/i-004-013'), ('exp/i-016-031', 'exp/i-017-032')):
        if not all(os.path.exists(os.path.join(EXTRACT_DIR, x + '.png')) for x in (a, b)):
            continue   # PDF extraction not on this machine: duplicate check is only a dev aid
        h = [hashlib.md5(open(os.path.join(EXTRACT_DIR, x + '.png'), 'rb').read()).hexdigest() for x in (a, b)]
        print('duplicate check', a, b, 'IDENTICAL' if h[0] == h[1] else 'different')

if __name__ == '__main__':
    main()
