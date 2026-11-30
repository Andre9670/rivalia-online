#!/usr/bin/env python3
"""Refresh hunt-spots.json from the live Hunt Finder (rivaliaonline.com/layout/huntmap/).

What it does (one command, no manual steps):
  1. downloads meta.json, spawns.json, outfits.json  (or reads them from --local DIR)
  2. converts spawns.json -> hunt-spots.json  ({slug: [{x,y,z,amount,radius,time}]}, sorted by slug)
     NOTE: live rows are [x, y, z, amount, time, radius]  (time BEFORE radius)
  3. rows outside the live floor image (meta width x height) go to hunt-spots-offmap.json instead
     (they could not be drawn); with the 5003-wide map (28 Nov 2026) nothing is off-map any more
  4. if the image size changed, re-downloads the 16 floors to minimap/floor-N.png and rebuilds
     img-b64.json (these are plain copies of the live floor_N.png)
  5. downloads sprites for creatures that have an outfit and no sprite yet (creatures/<slug>.gif)
  6. saves the live meta as hunt-meta.json (gen_map.py reads the image size from it)

Then run:  python3 gen_map.py && python3 build_insights.py && INLINE=1 python3 build_html.py
Usage:     python3 refresh_spawns.py [--local DIR] [--no-floors]
"""
import base64, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://rivaliaonline.com/layout/huntmap/'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
OX, OY = 31744, 30701


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return urllib.request.urlopen(req, timeout=90).read()


def load(name, local):
    if local:
        return json.load(open(os.path.join(local, name)))
    return json.loads(fetch(BASE + name))


def p(name):
    return os.path.join(HERE, name)


def main():
    args = sys.argv[1:]
    local = args[args.index('--local') + 1] if '--local' in args else None
    meta, spawns, outfits = load('meta.json', local), load('spawns.json', local), load('outfits.json', local)
    W, H = meta['width'], meta['height']
    assert meta['minX'] == OX and meta['minY'] == OY, 'origin changed: update OX/OY everywhere'

    inmap, off = {}, {}
    for name, rows in sorted(spawns.items()):
        slug = name.replace(' ', '-')
        for x, y, z, amount, time, radius in rows:
            d = dict(x=x, y=y, z=z, amount=amount, radius=radius, time=time)
            (inmap if 0 <= x - OX < W and 0 <= y - OY < H else off).setdefault(slug, []).append(d)
    json.dump(inmap, open(p('hunt-spots.json'), 'w'), separators=(',', ':'))
    json.dump(off, open(p('hunt-spots-offmap.json'), 'w'), separators=(',', ':'))
    print(f"hunt-spots.json: {len(inmap)} creatures, {sum(map(len, inmap.values()))} spawns | off-map: {sum(map(len, off.values()))}")

    # floors: only when the live image size differs from what we ship
    old = json.load(open(p('hunt-meta.json'))) if os.path.exists(p('hunt-meta.json')) else {}
    if (old.get('width'), old.get('height')) != (W, H) and '--no-floors' not in args and not local:
        os.makedirs(p('minimap'), exist_ok=True)
        b64 = {}
        for z in meta['floors']:
            raw = fetch(f'{BASE}floor_{z}.png')
            open(p(f'minimap/floor-{z}.png'), 'wb').write(raw)
            b64[str(z)] = 'data:image/png;base64,' + base64.b64encode(raw).decode()
        json.dump(b64, open(p('img-b64.json'), 'w'))
        print(f'floors re-downloaded at {W}x{H} -> minimap/floor-N.png + img-b64.json')
    json.dump(meta, open(p('hunt-meta.json'), 'w'))

    # sprites for creatures that have an outfit but no sprite yet
    idx_path = p('creatures/_index.json')
    idx = json.load(open(idx_path))
    new = []
    for name in spawns:
        slug = name.replace(' ', '-')
        q = outfits.get(name)
        if q and slug not in idx and not local:
            try:
                raw = fetch('https://rivaliaonline.com/creature_image.php?' + q)
                open(p(f'creatures/{slug}.gif'), 'wb').write(raw)
                idx[slug] = f'{slug}.gif'
                new.append(slug)
            except Exception as e:
                print('sprite failed', slug, e)
    if new:
        json.dump(dict(sorted(idx.items())), open(idx_path, 'w'))
    print('new sprites:', new or 'none', '| creatures without outfit:', sorted(n for n in spawns if not outfits.get(n)))


if __name__ == '__main__':
    main()
