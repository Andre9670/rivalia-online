#!/usr/bin/env python3
"""items-raw.json (refresh_items.py) -> items-data.json (compact, vocation-tagged) for the map's Items tab.

THE VOCATION FILTER IS INFERRED.  rivaliaonline.com states no vocation/level requirement for any item
(checked: list pages, detail pages, flavour text, wiki).  So each item gets a set of vocations it is
*tailored for* — "k" Knight, "p" Paladin, "m" Mage — and an empty set means "shared" (anyone can use it,
the data gives no preference).  Evidence, strongest first (all of them are shown in the UI as the reason):

  bonus  explicit skill stat on the item:  Distance Bonus -> p · Melee Bonus -> k · Magic Level -> m
  pool   its "possible attributes" (Aethernite enchants) include a SKILL attribute:
         Distance / Sharpshooter / Double Shot / Hit Chance -> p · Melee / Parry / Slash / Crushing Blow -> k
         · Magic Level / Critical Spell Chance -> m.   (Max Mana / Mana Regeneration / Clarity are NOT used:
         they roll on generic high-tier gear — Demon, Golden, Magic Plate… — so they say nothing about vocation.)
  type   item class: swords/axes/clubs -> k · distance weapons + ammunition -> p · wands/rods/staffs -> m ·
         spellbooks / spellscrolls -> m
  name   unambiguous word in the name: knight/melee -> k · paladin/amazon/archer/ranger/sniper/distance -> p ·
         mage/magician/wizard/sorcerer/druid/robe/spellbook -> m   (gear categories only)
  (flavour text is deliberately NOT used: Nightmare Shield "crafted by the order of the nightmare knights"
   is lore, not a restriction.)

Everything else (Plate Armor, Demon Armor, shields, food, loot…) stays shared.  Runes are shared too:
a Paladin throws Icicle/SD runes just like a Mage does.

Output items-data.json:
  {"cats":[{"s","n","g","sp","cols"}], "pools":[...attribute tables, deduped...], "items":[{...}]}
  item keys: n name · l official slug · c category idx · s sprite id · a atk · d def · r arm · h hands · w weight oz
             k class · na #attributes · p pool idx · v vocations ("kpm" subset, omitted = shared) · y reason text
             st extra stats [[k,v]] · ds flavour text · dr droppers [name] · tr traders [[npc,city,buy,sell]]
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'items-raw.json')
OUT = os.path.join(HERE, 'items-data.json')

STAT_SKILL = {'Distance Bonus': 'p', 'Melee Bonus': 'k', 'Magic Level': 'm'}
POOL_SKILL = {'Distance': 'p', 'Sharpshooter': 'p', 'Double Shot': 'p', 'Hit Chance': 'p',
              'Melee': 'k', 'Parry': 'k', 'Slash': 'k', 'Crushing Blow': 'k',
              'Magic Level': 'm', 'Critical Spell Chance': 'm'}
CAT_TYPE = {'swords': ('k', 'Melee weapon (sword)'), 'axes': ('k', 'Melee weapon (axe)'),
            'clubs': ('k', 'Melee weapon (club)'),
            'distance-weapons': ('p', 'Distance weapon'), 'ammunition': ('p', 'Distance ammunition'),
            'wands': ('m', 'Wand / rod / staff')}
NAME_RULES = [('k', re.compile(r'\b(knight|melee)')),
              ('p', re.compile(r'\b(paladin|amazon|archer|ranger|sniper|distance)')),
              ('m', re.compile(r'\b(mage|magician|wizard|sorcerer|druid|robe|spellbook|spellscroll)'))]
GEAR_CATS = {'helmets', 'armors', 'legs', 'boots', 'shields', 'amulets', 'rings', 'containers', 'artifacts'}
LABEL = {'k': 'Knight', 'p': 'Paladin', 'm': 'Mage'}
COLS_ORDER = [('atk', 'Atk'), ('def', 'Def'), ('arm', 'Arm'), ('hands', 'Hands'), ('w', 'Weight'),
              ('cls', 'Class'), ('nattr', 'Attr')]
EXTRA_SKIP = {'Attack', 'Defense', 'Armor'}      # already first-class columns


def infer(it):
    """-> (vocation letters, [reason strings])"""
    sig = {}                                     # letter -> [reasons]

    def add(l, why):
        sig.setdefault(l, [])
        if why not in sig[l]:
            sig[l].append(why)

    for k, v in it.get('stats', []):
        if k in STAT_SKILL:
            try:
                if float(v) > 0:
                    add(STAT_SKILL[k], f'{k} +{v}' if k != 'Magic Level' else f'Magic Level +{v}')
            except ValueError:
                pass
    for a in it.get('attrs', []):
        l = POOL_SKILL.get(a[0])
        if l and it['cat'] in GEAR_CATS:         # weapon pools are class-wide noise; gear pools are item-specific
            add(l, f'can roll {a[0]}')
    t = CAT_TYPE.get(it['cat'])
    if t:
        add(t[0], t[1])
    nm = it['name'].lower()
    if it['cat'] == 'shields' and re.search(r'spellbook|spellscroll', nm):
        add('m', 'Spellbook (replaces the shield)')
    if it['cat'] in GEAR_CATS:
        for l, rx in NAME_RULES:
            if rx.search(nm):
                add(l, f'name: "{it["name"]}"')
    # quiver / rune pouch are plain containers — they are caught by 'pool' (Distance / Magic Level)
    v = ''.join(l for l in 'kpm' if l in sig)
    why = '; '.join(f'{LABEL[l]}: ' + ', '.join(sig[l][:2]) for l in 'kpm' if l in sig)
    return v, why


def main():
    raw = json.load(open(RAW, encoding='utf-8'))
    cats = raw['categories']
    cat_idx = {c['slug']: i for i, c in enumerate(cats)}
    pools, pool_idx = [], {}
    items = []
    per_cat_cols = {}
    for it in raw['items']:
        for k in ('atk', 'def', 'arm', 'hands', 'w', 'cls', 'nattr'):
            if it.get(k) is not None:
                per_cat_cols.setdefault(it['cat'], set()).add(k)
    for it in raw['items']:
        o = {'n': it['name'], 'l': it['slug'], 'c': cat_idx[it['cat']]}
        if it.get('sprite'):
            o['s'] = it['sprite']
        for src, dst in (('atk', 'a'), ('def', 'd'), ('arm', 'r'), ('hands', 'h'), ('w', 'w'),
                         ('cls', 'k'), ('nattr', 'na')):
            if it.get(src) is not None:
                o[dst] = it[src]
        # weight from the detail badge when the list column is missing (e.g. loot)
        if 'w' not in o:
            for b in it.get('badges', []):
                m = re.match(r'^([\d.]+) oz$', b)
                if m:
                    o['w'] = float(m.group(1)) if '.' in m.group(1) else int(m.group(1))
        v, why = infer(it)
        if v:
            o['v'] = v
            o['y'] = why
        if it.get('attrs'):
            key = json.dumps(it['attrs'], separators=(',', ':'))
            if key not in pool_idx:
                pool_idx[key] = len(pools)
                pools.append(it['attrs'])
            o['p'] = pool_idx[key]
        st = [[k, v2] for k, v2 in it.get('stats', []) if k not in EXTRA_SKIP]
        if st:
            o['st'] = st
        if it.get('desc'):
            o['ds'] = it['desc']
        if it.get('drops'):
            o['dr'] = it['drops']
        if it.get('trades'):
            o['tr'] = [[t['npc'], t['city'], t['buy'], t['sell']] for t in it['trades']]
        items.append(o)
    out_cats = []
    for c in cats:
        cols = [k for k, _ in COLS_ORDER if k in per_cat_cols.get(c['slug'], ())]
        out_cats.append({'s': c['slug'], 'n': c['name'], 'g': c['group'],
                         'sp': int(c['sprite']) if c.get('sprite') else 0, 'cols': cols})
    data = {'cats': out_cats, 'pools': pools, 'items': items}
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    # ---- audit printout -------------------------------------------------------------------
    cnt = {l: 0 for l in 'kpm'}
    tailored = 0
    for o in items:
        if o.get('v'):
            tailored += 1
            for l in o['v']:
                cnt[l] += 1
    print(f'{len(items)} items, {len(pools)} attribute pools, {os.path.getsize(OUT) // 1024} KB')
    print(f'tailored: {tailored}  (Knight {cnt["k"]} · Paladin {cnt["p"]} · Mage {cnt["m"]}), '
          f'shared: {len(items) - tailored}')
    if '-v' in sys.argv:
        for l in 'kpm':
            print(f'\n## {LABEL[l]}')
            for o in items:
                if l in o.get('v', '') and cats[o['c']]['slug'] not in CAT_TYPE:
                    print(f"  {cats[o['c']]['slug'][:9]:9} {o['n'][:26]:26} {o['y'][:90]}")


if __name__ == '__main__':
    main()
