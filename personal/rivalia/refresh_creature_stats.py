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
       python3 refresh_creature_stats.py --all [--dry]  (FULL RESCAN, 21 Dec 2026: every creature in catalog-stats.json + every slug with
                                                          spawns; existing entries are MERGED, a diff report is printed; --dry = report only)
Then:  python3 build_insights.py && INLINE=1 python3 build_html.py

Full-rescan merge rules (the live page gives LESS than the old Oct-13 snapshot for some fields, never overwrite with less):
  * from the page (authoritative, always overwritten): health, experience, speed, armor, defense, immunities, loot (+ new loot_detail), summons, resist
  * kept from the old entry (the page does not publish them): corpse, summonable, convinceable, pushable, race (if known)
  * attacks: taken from the page, but a Melee shown as "—" keeps the old "Melee (~N)" number, the page's "Speed" row (no number) is
    stored as "Paralyze" and its "Outfit" spell as "Illusion" (the old convention; the engine tests /paraly/i), ranges the page hides
    (max hit >= 1000) are restored from the old entry of the same type, and identical rows are merged
  * immunity names are normalised to the old vocabulary: Lifedrain -> Life Drain, Outfit -> Illusion (the page says Outfit, the Oct snapshot Illusion)
  * loot_detail = [[name, rarity, amount-or-null], ...] in the page order (rarity: Common, Uncommon, Semi-Rare, Rare, Very Rare, Extremely Rare,
    Almost Never; the same item can appear twice with different rarity, e.g. Gold Coin). The wiki does NOT publish the % of each label.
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
IMM = {'lifedrain': 'Life Drain', 'manadrain': 'Mana Drain', 'outfit': 'Illusion'}


def parse(slug, h):
    name = re.search(r'alt="([^"]+)">\s*</div>\s*<div class="cr-headline"', h)
    name = html.unescape(name.group(1)) if name else slug.replace('-', ' ').title()
    stat = {clean(k): clean(v) for k, v in re.findall(r'cr-stat-key">(.*?)</span><span class="cr-stat-val[^"]*">(.*?)</span>', h, flags=re.S)}
    badges = [clean(b) for b in re.findall(r'cr-badge">(.*?)</span>', h, flags=re.S)]
    imm = []
    for t in re.findall(r'cr-tag cr-tag-immune">(.*?)</span>', h, flags=re.S):
        t = IMM.get(clean(t).lower(), clean(t))
        if t not in imm: imm.append(t)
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
            if kk == 'Speed': kk = 'Paralyze'          # the page calls the paralyze spell "Speed" (no numbers)
            if kk == 'Outfit': kk = 'Illusion'         # same vocabulary as the immunities
            r = re.match(r'(\d+)\D+(\d+)$', v)
            if kk == 'Melee':
                if r: attacks.append(f'Melee (~{max(int(r.group(1)), int(r.group(2)))})')
                else: attacks.append('Melee'); melee_unknown = True
            elif r: attacks.append(f'{kk} ({max(int(r.group(1)), int(r.group(2)))}-{min(int(r.group(1)), int(r.group(2)))})')
            else: attacks.append(kk)
    m = re.search(r'<h3>Summons</h3>(.*?)</div>\s*</div>', h, flags=re.S)
    if m: summons = [clean(x) for x in re.findall(r'<td>(.*?)</td>', m.group(1), flags=re.S)][:3]
    loot, loot_detail = [], []
    for blk in re.findall(r'<div class="cr-loot-item">(.*?)</div>\s*</div>', h, flags=re.S):
        a = re.search(r'alt="([^"]+)"', blk)
        if not a: continue
        n = html.unescape(a.group(1)).title().replace("'S", "'s")
        rar = re.search(r'cr-loot-chance">(.*?)</span>', blk, flags=re.S)
        amt = re.search(r'<span>([^<]*)</span>', blk)
        amt = clean(amt.group(1)) if amt else None
        loot_detail.append([n, clean(rar.group(1)) if rar else None, amt or None])
        if n not in loot: loot.append(n)
    race = next((b.lower() for b in badges if b.lower() in ('blood', 'venom', 'undead', 'fire', 'energy')), 'blood')
    e = dict(name=name, health=num(stat.get('Hitpoints', '')), experience=num(stat.get('Experience', '')), speed=num(stat.get('Speed', '')),
             race=race, armor=num(stat.get('Armor', '')) or 0, defense=num(stat.get('Defense', '')) or 0, corpse=0,
             summonable=False, convinceable=False, pushable=False, immunities=imm, attacks=attacks, loot=loot, loot_detail=loot_detail)
    if summons: e['summons'] = summons
    if res: e['resist'] = res
    if melee_unknown: e['melee_unknown'] = True
    return e


KEEP_OLD = ('corpse', 'summonable', 'convinceable', 'pushable', 'race')      # the live page does not publish these
ORDER = ['name', 'health', 'experience', 'speed', 'race', 'armor', 'defense', 'corpse', 'summonable', 'convinceable', 'pushable',
         'immunities', 'attacks', 'summons', 'loot', 'loot_detail', 'resist', 'melee_unknown']


def slug_of(name): return re.sub(r"[',.]", '', name.lower()).replace(' ', '-')


def merge(old, new):
    """Overwrite stats from the page, keep what the page does not publish (see docstring)."""
    e = dict(old)
    for k in ('name', 'health', 'experience', 'speed', 'armor', 'defense', 'immunities', 'loot', 'loot_detail'):
        e[k] = new[k]
    for k in ('summons', 'resist'):
        if k in new: e[k] = new[k]
        else: e.pop(k, None)
    for k in KEEP_OLD:
        if k not in e or e[k] is None: e[k] = new[k]
    # attacks: page, but (a) a Melee without a number keeps the old "Melee (~N)"; (b) the page prints no range for hits whose max is >= 1000
    # (Apocalypse "Energy (1500-500)" -> "Energy"): restore the old range for that type when the old max was >= 1000; (c) identical rows are
    # merged (the page lists e.g. Medusa's Life Drain 5 times; the engine would count every row as a separate attack)
    old_melee = next((a for a in old.get('attacks', []) if a.startswith('Melee (~')), None)
    big = [a for a in old.get('attacks', []) if (m := re.search(r'\((\d+)-\d+\)', a)) and int(m.group(1)) >= 1000]
    atks = []
    for a in new['attacks']:
        if a == 'Melee' and old_melee: a = old_melee
        elif '(' not in a:
            r = next((b for b in big if b.split(' (')[0] == a), None)
            if r: a = r; big.remove(r)
        if a not in atks: atks.append(a)
    e['attacks'] = atks
    mu = any(a == 'Melee' for a in atks)
    if mu: e['melee_unknown'] = True
    else: e.pop('melee_unknown', None)
    out = {k: e[k] for k in ORDER if k in e}
    out.update({k: v for k, v in e.items() if k not in out})
    return out


def diff(old, new):
    """Human readable list of what a rescan changed in one creature."""
    d = []
    for k in ('health', 'experience', 'speed', 'armor', 'defense'):
        if old.get(k) != new.get(k): d.append(f'{k} {old.get(k)} -> {new.get(k)}')
    oi, ni = set(old.get('immunities') or []), set(new.get('immunities') or [])
    if oi != ni: d.append(f"immunities +{sorted(ni - oi)} -{sorted(oi - ni)}")
    oa = [a for a in old.get('attacks', [])]; na = new.get('attacks', [])
    if oa != na: d.append(f'attacks {oa} -> {na}')
    ol, nl = set(old.get('loot', [])), set(new.get('loot', []))
    if ol != nl: d.append(f'loot +{sorted(nl - ol)} -{sorted(ol - nl)}')
    return d


def main():
    args = sys.argv[1:]
    full = '--all' in args; dry = '--dry' in args
    args = [a for a in args if not a.startswith('--')]
    cat = json.load(open(p('catalog-stats.json')))
    allst = json.load(open(p('stats-all.json')))
    spawns = json.load(open(p('hunt-spots.json')))
    have = {slug_of(k) for k in cat}
    if full:
        todo = sorted(set(spawns) | have)
    else:
        todo = args or sorted(s for s in spawns if s not in have)
    name_of = {slug_of(k): k for k in cat}
    results, failed = {}, []
    from concurrent.futures import ThreadPoolExecutor
    def job(slug):
        for attempt in range(3):
            try: return slug, parse(slug, fetch(slug)), None
            except Exception as ex: err = ex
        return slug, None, err
    with ThreadPoolExecutor(max_workers=6 if full else 1) as ex:
        for slug, e, err in ex.map(job, todo):
            if err or not e or not e['health']:
                failed.append((slug, str(err) if err else 'no stats parsed')); continue
            results[slug] = e
    changes = {}
    for slug, e in results.items():
        old = cat.get(name_of.get(slug) or e['name'])
        if old is None and e['name'] in cat: old = cat[e['name']]
        m = merge(old, e) if old else e
        if old:
            d = diff(old, m)
            if d: changes[e['name']] = d
        else:
            print(f"NEW {slug}: HP {e['health']} exp {e['experience']} speed {e['speed']} armor {e['armor']} def {e['defense']} imm {e['immunities']} atk {e['attacks']} resist {e.get('resist')} loot {len(e['loot'])}{'  [melee unknown]' if e.get('melee_unknown') else ''}")
        if dry: continue
        cat[m['name'] if not old else (name_of.get(slug) or m['name'])] = m
        if slug in allst or slug in spawns: allst[slug] = m      # stats-all = creatures on the map; bosses/uniques live only in the catalog
    print(f'\nscanned {len(results)} / {len(todo)} creatures, {len(changes)} with changes, {len(failed)} failed')
    for n, d in sorted(changes.items()):
        print('*', n); [print('    ', x) for x in d]
    for slug, why in failed: print('FAILED', slug, why)
    if dry: print('(dry run: nothing written)'); return
    # keep the existing on-disk formatting (indent=2; catalog keeps its original key order, new entries are appended) so diffs stay small
    json.dump(cat, open(p('catalog-stats.json'), 'w'), indent=2)
    json.dump(dict(sorted(allst.items())), open(p('stats-all.json'), 'w'), indent=2, ensure_ascii=False)


if __name__ == '__main__':
    main()
