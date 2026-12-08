#!/usr/bin/env python3
"""Add stats for creatures that have spawns in hunt-spots.json but are missing from catalog-stats.json / stats-all.json.

Why: catalog-stats.json is a snapshot of the Bestiary (13 Oct 2026). New creatures added later (Winter Dragon, Rimewing,
Glacial Wyrm, Demon Overlord, Infernalist, Illusion ...) get spawns from refresh_spawns.py but no stats, so the map shows no verdict.

Source: https://rivaliaonline.com/creatures.php?creature=<slug>  (server-rendered).
Format written = the same as the existing entries ("Energy (420-300)" = (max-min)).
LIMITS of that page (do NOT invent what it does not give):
  * melee damage is shown as "—" (no number)  -> the attack is kept as plain "Melee" and the entry gets "melee_unknown": true
    (the engine's parseAtk ignores a Melee without a number, so the verdict is OPTIMISTIC for those creatures)
  * no corpse id / summonable / convinceable / pushable flags -> left false / 0
  * the page also lists elemental modifiers (e.g. "Fire 110% resistant"): stored as "resist" (meaning not confirmed:
    probably the damage multiplier, i.e. 110% = takes +10%)
Usage: python3 refresh_creature_stats.py [slug ...]     (no args = every slug with spawns and no stats)
Then:  python3 build_insights.py && INLINE=1 python3 build_html.py
"""
import html, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'


def p(n): return os.path.join(HERE, n)


def fetch(slug):
    req = urllib.request.Request(f'https://rivaliaonline.com/creatures.php?creature={slug}', headers={'User-Agent': UA})
    return urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')


def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def num(s):
    s = s.replace(',', '').strip()
    return int(s) if s.isdigit() else None


TYPE = {'lifedrain': 'Life Drain', 'manadrain': 'Mana Drain'}


def parse(slug, h):
    name = re.search(r'alt="([^"]+)">\s*</div>\s*<div class="cr-headline"', h)
    name = html.unescape(name.group(1)) if name else slug.replace('-', ' ').title()
    stat = {clean(k): clean(v) for k, v in re.findall(r'cr-stat-key">(.*?)</span><span class="cr-stat-val[^"]*">(.*?)</span>', h, flags=re.S)}
    badges = [clean(b) for b in re.findall(r'cr-badge">(.*?)</span>', h, flags=re.S)]
    imm = [TYPE.get(clean(t).lower(), clean(t)) for t in re.findall(r'cr-tag cr-tag-immune">(.*?)</span>', h, flags=re.S)]
    # resistances table = first cr-table inside the "Immunities & Resistances" panel
    res = {}
    m = re.search(r'Immunities &amp; Resistances</h3>(.*?)</div>\s*(?=<div class="cr-panel">|\s*</div>)', h, flags=re.S)
    if m:
        for k, v in re.findall(r'<td>(.*?)</td>\s*<td class="cr-num[^"]*">(.*?)</td>', m.group(1), flags=re.S):
            res[clean(k)] = clean(v)
    attacks, summons, melee_unknown = [], [], False
    m = re.search(r'<h3>Attacks</h3>(.*?)</table>', h, flags=re.S)
    if m:
        for k, v in re.findall(r'<td>(.*?)</td>\s*<td class="cr-num[^"]*">(.*?)</td>', m.group(1), flags=re.S):
            k, v = clean(k), clean(v)
            kk = TYPE.get(k.lower(), k)
            r = re.match(r'(\d+)\D+(\d+)$', v)
            if kk == 'Melee':
                if r: attacks.append(f'Melee (~{max(int(r.group(1)), int(r.group(2)))})')
                else: attacks.append('Melee'); melee_unknown = True
            elif r: attacks.append(f'{kk} ({max(int(r.group(1)), int(r.group(2)))}-{min(int(r.group(1)), int(r.group(2)))})')
            else: attacks.append(kk)
    m = re.search(r'<h3>Summons</h3>(.*?)</div>\s*</div>', h, flags=re.S)
    if m: summons = [clean(x) for x in re.findall(r'<td>(.*?)</td>', m.group(1), flags=re.S)][:3]
    loot = []
    for a in re.findall(r'cr-loot-item">.*?alt="([^"]+)"', h, flags=re.S):
        n = html.unescape(a).title().replace("'S", "'s")
        if n not in loot: loot.append(n)
    race = next((b.lower() for b in badges if b.lower() in ('blood', 'venom', 'undead', 'fire', 'energy')), 'blood')
    e = dict(name=name, health=num(stat.get('Hitpoints', '')), experience=num(stat.get('Experience', '')), speed=num(stat.get('Speed', '')),
             race=race, armor=num(stat.get('Armor', '')) or 0, defense=num(stat.get('Defense', '')) or 0, corpse=0,
             summonable=False, convinceable=False, pushable=False, immunities=imm, attacks=attacks, loot=loot)
    if summons: e['summons'] = summons
    if res: e['resist'] = res
    if melee_unknown: e['melee_unknown'] = True
    return e


def main():
    cat = json.load(open(p('catalog-stats.json')))
    allst = json.load(open(p('stats-all.json')))
    spawns = json.load(open(p('hunt-spots.json')))
    have = {k.lower().replace(' ', '-') for k in cat}
    todo = sys.argv[1:] or sorted(s for s in spawns if s not in have)
    for slug in todo:
        try:
            e = parse(slug, fetch(slug))
        except Exception as ex:
            print('FAILED', slug, ex); continue
        if not e['health']:
            print('no stats parsed for', slug); continue
        cat[e['name']] = e
        allst[slug] = e
        print(f"{slug}: HP {e['health']} exp {e['experience']} speed {e['speed']} armor {e['armor']} def {e['defense']} imm {e['immunities']} atk {e['attacks']} resist {e.get('resist')} loot {len(e['loot'])}{'  [melee unknown]' if e.get('melee_unknown') else ''}")
    # keep the existing on-disk formatting (indent=2; catalog keeps its original key order, new entries are appended) so diffs stay small
    json.dump(cat, open(p('catalog-stats.json'), 'w'), indent=2)
    json.dump(dict(sorted(allst.items())), open(p('stats-all.json'), 'w'), indent=2, ensure_ascii=False)


if __name__ == '__main__':
    main()
