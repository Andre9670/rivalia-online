#!/usr/bin/env python3
"""Scrape the official item library (rivaliaonline.com/items.php) -> items-raw.json.

Pipeline position:   refresh_items.py  ->  build_items.py  ->  build_html.py (Items tab)

What it does
  1. items.php                      -> category slugs (+ group titles)
  2. items.php?category=<slug>      -> every item row (name, sprite, Atk/Def/Arm/Hands/Weight/Class,
                                       "possible attributes" tooltip); pages are NOT paginated
  3. items.php?item=<slug>          -> description, base stats (Armor, Distance Bonus, Charges, Resist..),
                                       "Dropped by" creatures, "Traded by" NPCs (buy/sell)

  4. assets/items/<id>.png          -> items-sprites.json (base64, embedded in the map)

Raw detail HTML is cached in $ITEMS_CACHE (default /tmp/rivalia-items-cache) so a re-run only
fetches what is missing (FORCE=1 refetches everything).  The cache is NOT committed; the parsed
items-raw.json is (deterministic input for build_items.py).

NOTE: the site states NO vocation/level requirement anywhere — the Paladin/Mage/Knight filter is
inferred later in build_items.py.  Don't look for it here.

Usage:  python3 refresh_items.py            # ~1,940 detail pages, ~6 workers, polite delay
        FORCE=1 python3 refresh_items.py    # ignore the cache
"""
import json, os, re, sys, time, html, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup

BASE = 'https://rivaliaonline.com/'
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")
CACHE = os.environ.get('ITEMS_CACHE', '/tmp/rivalia-items-cache')
FORCE = os.environ.get('FORCE') == '1'
WORKERS = int(os.environ.get('WORKERS', '6'))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'items-raw.json')
OUT_SPR = os.path.join(HERE, 'items-sprites.json')


def get(url, cache_name=None):
    """GET with retries; optional on-disk cache of the body."""
    path = os.path.join(CACHE, cache_name) if cache_name else None
    if path and not FORCE and os.path.exists(path):
        return open(path, encoding='utf-8').read()
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            body = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
            if path:
                os.makedirs(CACHE, exist_ok=True)
                open(path, 'w', encoding='utf-8').write(body)
            time.sleep(0.15)                      # be polite
            return body
        except Exception as e:                    # noqa: BLE001
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f'{url}: {last}')


def num(s):
    if s in (None, ''):
        return None
    try:
        return float(s) if '.' in s else int(s)
    except ValueError:
        return None


def gp(x):
    x = x.replace('—', '').replace('gp', '').replace(',', '').strip()
    return int(x) if x.isdigit() else None


def parse_attrs(scope):
    """'Possible attributes' panel/tooltip -> [[name, pick%, [[amount, odds%], ...]], ...]"""
    out = []
    for e in scope.select('.it-ench'):
        nm = e.select_one('.it-ench-name')
        if not nm:
            continue
        pk = e.select_one('.it-ench-pick')
        pick = float(pk.get_text(strip=True).rstrip('%')) if pk else None
        amts = [[a.get_text(strip=True), o.get_text(strip=True)]
                for a, o in zip(e.select('.it-ench-amount'), e.select('.it-ench-odds'))]
        out.append([nm.get_text(strip=True), pick, amts])
    return out


def parse_category_index():
    soup = BeautifulSoup(get(BASE + 'items.php', 'index.html'), 'lxml')
    cats, group = [], None
    for el in soup.select('#main-content h2.wk-group-title, #main-content a.wk-tile'):
        if el.name == 'h2':
            group = el.get_text(strip=True)
        else:
            href = el.get('href', '')
            m = re.search(r'category=([^&]+)', href)
            if m:
                cats.append({'slug': m.group(1),
                             'name': el.select_one('.wk-tile-name').get_text(strip=True),
                             'group': group,
                             'sprite': (re.search(r'items/(\d+)\.png', el.select_one('img')['src']).group(1)
                                        if el.select_one('img') else None)})
    return cats


def parse_category(cat):
    soup = BeautifulSoup(get(f'{BASE}items.php?category={cat}', f'cat-{cat}.html'), 'lxml')
    heads = [th.get_text(strip=True) for th in soup.select('th.it-sort')]
    keymap = {'Atk': 'atk', 'Def': 'def', 'Arm': 'arm', 'Hands': 'hands',
              'Weight': 'w', 'Class': 'cls', 'Attribution': 'nattr'}
    rows = []
    for r in soup.select('tr.it-list-row'):
        slug = r['data-href'].split('item=')[1]
        link = r.select_one('a.it-name-link')
        name = link.find_all('span', recursive=False)[-1].get_text(strip=True)
        img = r.select_one('.it-list-art img')
        m = re.search(r'items/(\d+)\.png', img['src']) if img else None
        d = {'slug': slug, 'name': name, 'cat': cat, 'sprite': int(m.group(1)) if m else None}
        for h, td in zip(heads[1:], r.select('td')[1:]):
            v = num(td.get('data-value'))
            if v is not None and h in keymap:
                d[keymap[h]] = v
        rows.append(d)
    return rows


def parse_detail(slug):
    soup = BeautifulSoup(get(f'{BASE}items.php?item={slug}', f'item-{slug}.html'), 'lxml')
    main = soup.select_one('#main-content')
    d = {}
    desc = main.select_one('.it-desc')
    if desc:
        d['desc'] = desc.get_text(' ', strip=True)
    badges = [b.get_text(strip=True) for b in main.select('.it-badges .it-badge')]
    d['badges'] = badges
    stats = []
    for s in main.select('.it-stats .it-stat'):
        k = s.select_one('.it-stat-key').get_text(strip=True)
        v = s.select_one('.it-stat-val').get_text(strip=True)
        stats.append([k, v])
    if stats:
        d['stats'] = stats
    panel = None
    for p in main.select('.it-panel'):
        if p.select_one('.it-ench'):
            panel = p
            break
    if panel is not None:
        d['attrs'] = parse_attrs(panel)
    drops, trades = [], []
    for p in main.select('.it-columns .it-panel'):
        h3 = p.find('h3')
        title = h3.get_text(' ', strip=True) if h3 else ''
        if title.startswith('Dropped by'):
            drops = [html.unescape(a.get_text(strip=True)) for a in p.select('li a, a')]
            if not drops:                         # plain text list fallback
                drops = [x.get_text(strip=True) for x in p.select('li')]
        elif title.startswith('Traded by'):
            for tr in p.select('tbody tr'):
                tds = tr.select('td')
                if len(tds) >= 4:
                    trades.append({'npc': tds[0].get_text(strip=True), 'city': tds[1].get_text(strip=True),
                                   'buy': gp(tds[2].get_text(strip=True)), 'sell': gp(tds[3].get_text(strip=True))})
    d['drops'] = drops
    d['trades'] = trades
    return d


def fetch_sprites(items):
    """Every distinct item sprite (32x32 PNG, ~0.85 KB each) -> items-sprites.json {id: base64}.
    Embedded in the map so the Items tab works offline and never hotlinks the official site."""
    import base64
    ids = sorted({i['sprite'] for i in items if i.get('sprite')})

    def one(sid):
        path = os.path.join(CACHE, f'spr-{sid}.png')
        if not FORCE and os.path.exists(path):
            return sid, open(path, 'rb').read()
        for attempt in range(4):
            try:
                req = urllib.request.Request(f'{BASE}assets/items/{sid}.png', headers={'User-Agent': UA})
                b = urllib.request.urlopen(req, timeout=30).read()
                if b[:4] == b'\x89PNG':
                    os.makedirs(CACHE, exist_ok=True)
                    open(path, 'wb').write(b)
                    time.sleep(0.1)
                    return sid, b
            except Exception:                      # noqa: BLE001
                time.sleep(1.5 * (attempt + 1))
        return sid, None

    out, miss = {}, []
    with ThreadPoolExecutor(WORKERS) as ex:
        for sid, b in ex.map(one, ids):
            if b:
                out[str(sid)] = base64.b64encode(b).decode()
            else:
                miss.append(sid)
    json.dump(out, open(OUT_SPR, 'w'), separators=(',', ':'), sort_keys=True)
    print(f'sprites: {len(out)}/{len(ids)} -> {OUT_SPR} ({os.path.getsize(OUT_SPR)//1024} KB)'
          + (f'; missing {miss[:8]}' if miss else ''))


def main():
    cats = parse_category_index()
    print(f'{len(cats)} categories')
    items = []
    for c in cats:
        rows = parse_category(c['slug'])
        print(f"  {c['slug']:18} {len(rows)}")
        items.extend(rows)
    print(f'{len(items)} items; fetching detail pages ({WORKERS} workers)...')
    t0 = time.time()

    def work(it):
        try:
            return it['slug'], parse_detail(it['slug']), None
        except Exception as e:                    # noqa: BLE001
            return it['slug'], None, str(e)

    errs = []
    details = {}
    with ThreadPoolExecutor(WORKERS) as ex:
        for n, (slug, d, err) in enumerate(ex.map(work, items), 1):
            if err:
                errs.append((slug, err))
            else:
                details[slug] = d
            if n % 200 == 0:
                print(f'  {n}/{len(items)}  {time.time() - t0:.0f}s', flush=True)
    for it in items:
        d = details.get(it['slug'])
        if d:
            it.update(d)
    if errs:
        print(f'{len(errs)} errors, first: {errs[:3]}')
    json.dump({'categories': cats, 'items': items}, open(OUT, 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1, sort_keys=False)
    print('wrote', OUT, len(items), 'items')
    fetch_sprites(items)
    if errs:
        sys.exit(1)


if __name__ == '__main__':
    main()
