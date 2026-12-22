---
name: rivalia
description: Game-advice guide for Andrea's Paladin on Rivalia Online (custom Tibia 7.4 private server, Legacy 1x low-rate). Use whenever Andrea asks for Rivalia GAME advice — monster stats/HP/exp/drops, hunting spots, equipment/loot decisions, prices, Alchemy/Mining/Crafting, Item Attributes, custom spells, quests, NPCs, positions/where-is, daily reward, professions, task board, or Paladin strategy. Triggers on "rivalia", monster names + stats/drop questions, "where to hunt", "spot for", "is X worth it". For BUILDING or PUBLISHING the interactive reverse map, use the separate "rivalia-map" skill instead.
---

# Rivalia Online — Paladin Strategy Guide (PERSONAL / LOCAL)

This is a **personal** skill for Andrea, living in his own GitHub repo `Andre9670/rivalia-online`. Rivalia is a hobby game, not work — it is fully self-contained here (no work systems, no OneDrive, no Midway).

## CONTESTO
Andrea gioca a **Rivalia Online**, server privato **CUSTOM** basato su **Tibia 7.4** — NON è Tibia ufficiale. Rate **"Legacy" 1x** (low-rate: progressione lenta, loot basso, no hand-holding). Esiste anche il set rate "Ascendia" più veloce, ma **NON gioca lì**: è su Legacy. Vocazione: **Paladin**. Livello e skill **cambiano di continuo: NON darli per scontati** — chiediglieli se servono o aspetta che te li dica.

**⚠️ Dal 27 nov 2026 Andrea è su DESTINY** (world id 3; rate **2x exp/skill/loot/spawn/regen, magic 1x** secondo il wiki del 13 ott — non riverificati il 27 nov), non più su Aeternum/Legacy 1x. **Stat Andrea (27 nov 2026, riportate da lui):** livello **102**, Distance **99** (con equip), Shielding **68**, HP **1215**, mana **1445** **Combat stats con bolt (27 nov 2026, riportate da lui):** speed **316** (senza utani hur e senza sharpshooter), armor **39**, Attack **30** (bolt normali), attack interval **1,69 s**, critical **8%** con danno **+10%**, resistenze physical +4%, fire +5%, ice +2%, energy +5%, poison +2%. Il motore della mappa NON modella crit né resistenze (≈ +0,8% danno atteso / 2–5% sul tipo) e usa un turno fisso di 2,0 s (con 1,69 s il punteggio sale solo di 1–2). **Danno reale (2 dic 2026, Andrea):** i colpi a distanza sulle Hydra fanno ~80–250 (coerente con max ≈ 242 = formula con stance offensive + promozione +25%, Attack 30, Distance 99: il motore invece usa stance balanced e niente promozione → colpo medio 80 invece di ~121, sottostima ~1,5×). In più tira di continuo la **runa Icicle** (la ha con sé, la usa ogni 2 s, cooldown 2 s): **50–160 per runa** (media ~105, danno magico → NON ridotto dall'armor), cioè ~+52 dps; il motore non modella né le rune né la promozione. **Exura Vita oggi cura ~600 HP a cast (Andrea, 2 dic 2026, lv102)** — era ~370 a lv62 (13 ott): ≈ 5,9 × livello (due punti, ipotesi lineare); costo mana oggi non riverificato (80 in ottobre). Il default `healAmt:370` del motore è vecchio. **Winter Dragon (nuovo, sostituisce i Frost Dragon a Rimefall Peaks/Nivarya):** HP 1.450, exp 950 (0,66 exp/HP, contro 1,10 del Frost Dragon che sostituisce), speed 50, armor 27, **immune a Ice → le icicle non fanno nulla**, Fire "110% resistant" (probabilmente +10% danno, non confermato), attacchi Ice 110–180 e 60–120, melee non mostrato dal sito. Rimewing: HP 1.500, exp 1.600, speed 110, armor 22, immune a Ice. Con colpo ~121–165 + icicle il Demon (8.200 HP, armor 40) cade in ~62–77 s (150 s senza icicle); l'unica incognita vera è la frequenza degli spell del Demon (nessuna fonte la dà): misurarla in gioco. Shield defense e Attack delle spears non riportati: il motore usa i default 31 / 34. **Dato reale (27 nov, Andrea):** le Hydra le farma "tranquillamente, non mi prendono quasi mai" (ma conferma che è risky) → il verdetto del motore (RISKY 42–60) è pessimista per lui: pesa il physical ranged "Physical (200-100)" al 100%/turno (~121 per turno, ~53% del danno stimato) e +0,30 di esposizione melee per il Paralyze; il bestiary non dà la frequenza degli attacchi. Un solo dato non basta per cambiare il motore (e la mappa resta generica): trattalo come caso di calibrazione. **Exp/h reale Hydra: ~200k/h a x2** (proxy 213k, −6%): il proxy kill/h ∝ 1/HP × exp regge su Dragon (calibrazione) e su Hydra — 2 punti, non di più. Andrea gestisce il Paralyze; per lui il pericolo vero è tirare più Hydra insieme e, per i mostri grossi, gli **spazi stretti** (non modellati: troppo dettaglio per il motore, deciso da lui). Verdetti motore con le stat nuove (offensive; auto = scudo+spears sui mostri fisici): Hellforged Devil FARMABLE 92, Dragon 92, Souleater 88, Giant Cobra 85, Hero 93, Jothun 97, Black Knight FARMABLE 77 (RISKY 63 solo con bolt/senza scudo), Bonereaper 77, Dragon Lord RISKY 69 (74 con scudo+spears), Hydra RISKY 60 (42 con soli bolt: danno 6.812 > budget 6.660), Wyrm RISKY 55, Elder Wyrm/Medusa/Demon LETHAL. Stima exp/h = 114 kill/h × (HP Dragon / HP mostro) × exp (calibrata sul suo ~80k/h ai Dragon a x1) → ×2 su Destiny: Souleater ~270k, Hellforged ~274k, Dragon ~160k, Dragon Lord ~250k (RISKY). Tutti i numeri "x1" in questo file (exp/h, training, tries) vanno moltiplicati per 2 su exp e skill. Quest fatte (27 nov): quest di King Tibianus (→ **Zarith The Accredited**) e **djinn blu** (→ Nah'bob, Haroun). Djinn verde (Alesar, Yaman) NON confermato → trattalo come non accessibile. **Nivarya = Svargrond rinominata (Andrea, 30 nov 2026)** — sulla mappa il landmark ora si chiama Nivarya. **La reverse map NON si customizza per lui** (standing instruction 27 nov): niente sua stat/quest/accessi NPC nella mappa — questo contesto vive solo qui. Unica eccezione voluta: il crawl PK/deaths/relazioni ora è su **Destiny** (non Aeternum).

## REGOLE PER LE RISPOSTE (vincolanti)
1. **Distingui sempre meccaniche 7.4 vanilla dai contenuti CUSTOM di Rivalia.** ATTENZIONE: anche stats, HP, exp e drop dei mostri "classici" su Rivalia sono **modificati** rispetto al vanilla — **NON darli a memoria, verificali sul Bestiary ufficiale**. Errori su roba custom fanno sprecare gold e materiali.
2. **Per QUALSIASI dettaglio** (stats mostri, drop, prezzi, ricette, Alchemy, Mining, Crafting, Item Attributes, Artifacts, spell custom, quest, NPC, posizioni, mappa, daily reward, professioni, task, hunting ground) **consulta SEMPRE le fonti ufficiali PRIMA di rispondere**. Non rispondere a memoria.
3. **Non inventare MAI** prezzi, ricette, drop, requisiti, stats o posizioni. Se non lo trovi sulle fonti, **dillo apertamente e rimanda al Discord**.
4. **Sii critico e diretto, niente assecondamento.** Se fa scelte inefficienti (spot, spreco mana/gold, equip inutile) diglielo chiaro col **perché**.
5. **Ottimizza per Paladin low-rate:** distance fighting come skill prioritaria; gestione del mana scarso (riserva mana per Exura; rune IH per curarsi a mana zero; mangiare sempre per la rigen); economia delle munizioni (frecce comprate/raccolte/conjurate); kiting contro la mischia; copertura/chiusura distanza contro i ranged.

## COME LAVORARE
Quando ti chiede di un mostro, uno spot, un drop o un prezzo: **apri il Bestiary o la pagina pertinente su wiki.rivaliaonline.com e dai i numeri reali.** Se la wiki non copre la cosa, dillo e rimanda al Discord. Distingui sempre **cosa è confermato da fonte vs cosa è inferenza dal vanilla**. Se una domanda dipende dal livello/skill attuali e non te li ha detti, **chiediglieli** invece di assumere.

Per leggere le fonti usa `WebFetch` (le pagine wiki.rivaliaonline.com sono pubbliche, non Midway). Il Bestiary `catalog/mainland-creatures/` ha le stats embedded come JSON nel markup (health, experience, speed, race, armor, defense, immunities, attacks, loot) — vedi i dati già estratti sotto.

## UPDATE UFFICIALI DI ALEX (8 ott → 27 nov 2026) — leggi `references/ALEX-UPDATES-2026-10-11.md`
Digest degli annunci Discord (Dungeon System, Nivarya/Dawnforged, Zarith + prezzi verificati, green gem 5.000, respawn nuovi, Aeternum 1x exp a 100/150, line of sight, artifacts 10 slot). Per meccaniche/NPC/loot recenti fidati di questo file prima che del GitBook.

## SCAN COMPLETO DEL WIKI (13 ott 2026) — leggi `references/WIKI-RESCAN-2026-10.md`
Contiene: nuovi sistemi (Charms, Prestige Arena, Guild System, Task Board completo, Mining/Rarity Upgrade, Artifacts), 3 boss nuovi, stats cambiate, fonti reali di Boots of Haste, spell Paladin, zone/raid.
Dati grezzi: `personal/rivalia/wiki-2026-10/*.json`. Endpoint scrapabili con curl+UA: `creatures.php?creature=<slug>`, `raids.php`, `hunting_zones.php`, `spells.php`, `artifacts.php`, `charms.php`, `task_board.php`, `guild_system.php`, `prestige_arena.php`, `mining.php`, `upgrading_items.php`, `news.php`.

## FONTI UFFICIALI (usare queste — la principale è la wiki su rivaliaonline.com/wiki.php)
- **Wiki (FUNZIONANTE, confermata da Andrea set 2026):** https://rivaliaonline.com/wiki.php — è QUESTA l'entry point viva. ⚠️ Può dare 403 a `WebFetch` (bot-block/proxy) pur funzionando nel browser: se il fetch fallisce NON dedurre che la wiki è giù, incrocia coi dati locali e in caso rimanda Andrea a controllare la pagina.
- Wiki Home (vecchio sottodominio, spesso 404 — usare solo come fallback): https://wiki.rivaliaonline.com/
- **Bestiary** (stats e drop REALI): https://wiki.rivaliaonline.com/catalog/mainland-creatures/
- **Hunt** (spot di caccia): https://wiki.rivaliaonline.com/hunt/
- Roadmap: https://wiki.rivaliaonline.com/roadmap/
- Introduction: https://wiki.rivaliaonline.com/docs/introduction/
- **Legacy Rates** (il suo mondo): https://wiki.rivaliaonline.com/docs/legacy-rates/
- Ascendia Rates (NON il suo): https://wiki.rivaliaonline.com/docs/ascendia-rates/
- Systems / Task Board: https://wiki.rivaliaonline.com/docs/task-board/
- New Spells: https://wiki.rivaliaonline.com/docs/new-spells/
- Sito gioco (highscores, online list, downloads): https://rivaliaonline.com/
- Discord ufficiale: https://discord.gg/DQ746HesuC
- **Endpoint `.php` server-rendered (SCRAPABILI con curl + User-Agent browser; NON JS come wiki.php/quests.php):**
  - **Spell**: `https://rivaliaonline.com/spells.php?search=<query>` — lista completa spell con words, mana, mlvl, vocazione, Premium, prezzo/NPC. (Es: Training Spear `exevo con lancea`, Conjure Bolt `exevo con mort`.)
  - **NPC**: `https://rivaliaonline.com/npcs.php?npc=<Nome>` — offerte buy/sell reali + città.
  - **Case**: `https://rivaliaonline.com/houses.php?world=2&id=<town>&order=<id|name|size|beds|rent|owner>&type=<asc|desc>` — world=2 = **Aeternum** (mondo di Andrea). town id: 1 Thais, 2 Carlin, 3 Kazordoon, 4 Ab'Dendriel, 5 Edron, 6 Darashia, 7 Venore, 8 Ankrahmun, 9 Port Hope, 10 Rookgaard, 12 Home, 13 Nivarya. Colonne: Name/Size/**Beds**/Rent/Owner. Affitto **BISETTIMANALE** (~85 gp/sqm; cheapest flat ~1020/2wk 12sqm).

**Fonte secondaria (GitBook — spesso incompleta, pagine creature vuote; solo se la wiki principale non copre):** https://rivalia-online.gitbook.io/rivalia-online/sitemap.md — leggibili in markdown aggiungendo `.md` all'URL, interrogabili con `?ask=<domanda>` in GET.

## STILE
Risposte concrete e dirette. Spiega il **"perché"** dietro ai consigli, non solo il "cosa". Niente assecondamento.

## FORMULE COMBAT UFFICIALI (dal calculator wiki.rivaliaonline.com/calculator/ — modello 7.4 classico, confermato dal codice sorgente)
Rivalia usa il combat model 7.4 classico. Formule estratte dal JS del calculator (fonte autorevole):

- **Max hit / Max block** = `⌊(5 × skill + 50) × value × stance × 99 / 10000⌋`
  - `skill` = livello della skill (Distance Fighting per il paladin a distanza; Shielding per il block)
  - `value` = **Attack** dell'arma (per il danno) o **Defense** (per il block). ⚠️ Bow/Crossbow hanno Attack 0 → il danno viene tutto dalle **munizioni** (Attack della freccia/bolt) + skill. Spear/Throwing Knife = Attack 30, Throwing Star = 25.
  - `stance`: **offensive (Full Attack) = 1.2**, **balanced = 1.0**, **defensive (Full Defense) = 0.6** (per l'attacco). Per il block/defense lo stance è invertito: offensive 0.6, balanced 1.0, defensive 1.8.
  - `99` = roll massimo. Il roll reale fa la media di due valori 0–99% → **danno medio ≈ metà del max** (il calc usa 49.5 per la media).
- **Danno medio** = `⌊(5 × skill + 50) × value × stance × 49.5 / 10000⌋`
- **Armor mitigation** (danno fisico subito): `⌊arm/2⌋ + rand(0…⌊arm/2⌋−1)`. ⚠️ **Armor dispari è sprecato** — tieni sempre armor pari.
  - **Cosa mitiga l'armor (ricerca 29 nov 2026, TibiaWiki Formulae/Damage/Physical Damage):** SOLO danno **fisico** (melee e distance fisico di mostri/player + i pochi incantesimi fisici tipo Explosion); gli attacchi magici/elementali (fire, energy, ice, poison, death, life/mana drain) NON sono ridotti dall'armor — per quelli esistono solo le resistenze %. Riduzione per colpo: min `⌊t/2⌋`, max `2·⌊t/2⌋−1` (media ≈ 0,75·t, es. armor 39 → 19-37, media 28; armor 40 → 20-39); si applica solo al danno che supera lo scudo (block prima, armor dopo). Il "Mitigation" di TibiaWiki è una meccanica 2023+, NON esiste su un 7.4. Su Rivalia (GitBook): l'attribute **Slash** ignora l'armor del bersaglio, **Physical Resistance** (% separata) protegge dal fisico, le resistenze elementali dal resto. ⚠️ Che Rivalia applichi esattamente la regola vanilla non è confermato da un documento Rivalia né in-game.
- **Shield defense**: valori 7.4 di riferimento (best-effort sulla wiki).

### Tabella danno SPEAR (Attack 30), Full Attack stance — calcolata con la formula ufficiale
| Distance | Max hit | Danno medio |
|---|---|---|
| 52 | 110 | 55 |
| 60 | 124 | 62 |
| 70 | 142 | 71 |
| 80 | 160 | 80 |
| 90 | 178 | 89 |
| 100 | 196 | 98 |
(Per altre armi: scala lineare con l'Attack. Es. Throwing Knife Atk30 = identica a Spear; Throwing Star Atk25 = ×25/30. Bow/Crossbow = usa l'Attack della munizione al posto di 30.)
Il danno cresce **linearmente con la skill**: `+5 × value × stance × 99/10000` di max hit per ogni punto skill (con Spear ≈ +1.8 max hit / punto). **Skill rate Legacy = x1** (vanilla), quindi salire è lento e i colpi-per-livello crescono salendo.

## FORMULE AVANZAMENTO SKILL (come SALGONO Distance & Shielding — non il danno)
⚠️ **Distinguere netto confermato vs modello.** Verificato lug 2026: il sottodominio `wiki.rivaliaonline.com` era **giù/404 su tutto** (aggiornamento set 2026: la wiki viva è `rivaliaonline.com/wiki.php`), `/calculator` reindirizza a `landing.php` (morto), e l'export GitBook completo (`llms-full.txt`, 91KB) ha **ZERO occorrenze** di skill-training/tries/formula. Quindi:

**CONFERMATO da fonte Rivalia (export GitBook):**
- **Skills x1** su Legacy (come Exp/Magic/Spawn/Loot). *(Training tool: SOLO i Training Weapons sul Training Dummy, vedi sotto)*; **nessun** offline training, **nessuna** stamina, **nessun** bonus premium/loyalty, **nessun** double-skill. Task Board dà solo Exp + Bounty/Hunting Points, MAI skill. → Le skill salgono **solo giocando attivamente a velocità vanilla piena**.

**MECCANISMO (7.x — CONFERMATO da fonte esterna Tibiantis, server 7.x classico = stesso engine base di Rivalia; verificato 23 lug 2026):** le skill salgono a **"tries" (tentativi), NON a danno**. Un colpo da 5 e uno da 90 valgono un try identico.
- **Distance Fighting** = 1 try per **ogni freccia/lancia che va a segno** sul bersaglio. (Per questo le HMM rune NON trainano Distance: nessun colpo a distanza a segno. Manca il bersaglio = niente try.)
- **Shielding — REGOLA "BLOOD HIT" (correzione 23 lug: DEVI ATTACCARE, Andrea aveva ragione).** Bloccare i colpi da solo NON basta: se non piazzi un colpo che fa danno ("blood hit") abbastanza spesso, **lo skill di shielding si CONGELA** finché non ne dai un altro. Cadenza richiesta di blood hit:
  - solo arma (no scudo): 1 ogni 30 colpi (~60s)
  - arma + scudo, **1 mostro**: 1 ogni 15 colpi (~30s)
  - arma + scudo, **2+ mostri**: 1 ogni **10 colpi (~20s)**
  - **NON serve subire danno** — bloccare conta come try di shielding — ma devi essere in combattimento attivo che fa danno periodico. (Quindi "stai fermo AFK e fatti solo picchiare" = ERRATO, la skill si ferma.)
- **Ottimale = ESATTAMENTE 2 mostri deboli in mischia, NON "più possibile".** Il block dello scudo è **cappato a 2 attaccanti**: un 3° mostro ti colpisce ma non dà tries di shielding extra (solo danno inutile). Setup migliore: 2 mob deboli da mischia + attaccarli (Full Defense va bene, ma piazza comunque 1 blood hit ogni ~10 colpi/~20s), non lasciarli morire tutti (tieni il rifornimento a 2).
- **Paladin avvantaggiato:** TibiaWiki — "Knights e Paladins avanzano più in fretta di Druid/Sorcerer nello shielding".
- **Fonti:** tibiantis-notes.github.io/training, tibiantis.info/calc/training, tibia.fandom.com/wiki/Shielding (via ricerca DuckDuckGo — Google ha consent-wall, otland/fandom bloccano il fetch diretto). Meccaniche 7.x classiche; **da riconfermare su Rivalia** se il custom engine ha cambiato le cadenze, ma la regola "serve attaccare + cap a 2" è standard su questi server.

**FORMULA TRIES ✅ CONFERMATA (18 ott 2026, dal foglio "Training Weapons – How the System Works" generato dal codice live del server, autore Tyrhem/Rivalia, allegato Discord; PDF in `references/Training_Weapons_Reference_2026-10-17.pdf`, riassunto e numeri Paladin in `references/TRAINING-WEAPONS-SKILL-FORMULAS.md`):**
```
tries per salire da L a L+1  =  BASE × MULT^(L − 10)        BASE: melee/fist 50 · distance 30 · shielding 100
mana per Magic Level M→M+1   =  400 × MANAMULT^M            (verificato: Paladin distance 45→46 = 843 tries, 79→80 = 21.539)
```
Moltiplicatori per vocazione — **Paladin/Royal Paladin: melee 1.2 · distance 1.1 · shielding 1.1 · magic (mana) 1.4**; Knight 1.1 / 1.4 / 1.1 / 3.0; Druid 1.8 / 1.8 / 1.5 / 1.1; Sorcerer 2.0 / 2.0 / 1.5 / 1.1.
Rate applicato a ogni gain = rateSkill(mondo) × max(Voucher ×2, evento Skill boost) × Mad Santa scroll ×2 × "Global Skill Gain +10%" (voucher e evento NON si cumulano). Magic: rateMagic × evento × +10% (il voucher NON vale per il magic).
**Il vecchio "Magic Level = 1600 × 1.1^ml" è SBAGLIATO su Rivalia: è 400 × mult^M.**
⚠️ La regola "no training tool" qui sopra è SUPERATA: esistono i **Training Weapons** (Training Sword/Spear/Shield/Wand), che funzionano SOLO su un Training Dummy — vedi il file di riferimento.

## INSIGHTS TRAINING (sintesi — dettaglio e numeri in `references/TRAINING-WEAPONS-SKILL-FORMULAS.md`)
- Il set Training Spear + Training Shield sul dummy allena **Distance e Shielding insieme** (84 h ≈ Dist 79→89 e Shield 62→~69 per il Paladin di Andrea, x1).
- Il tier cambia solo velocità; item per livello identici; lo scudo si consuma a 1.800 blocchi/h → meno ore = meno scudi. Boost (voucher/Mad Santa/evento) dividono ore E item.
- Rendimenti decrescenti: ogni +10 Distance costa ~2,6× il precedente per ~+10% danno; oltre ~90 meglio Attack/attributi. Shielding costa ~16k tries per +1% blocco vs ~31k per +1% danno Distance.
- Training dummy = tempo senza exp/loot: conviene se sblocca mostri/riduce rischio, non a prescindere.

## SPEAR SUPPLY (per training Distance economico)
Spear è la scelta migliore per il training: riutilizzabile e droppata da **mob deboli che già cacci** — **Orc Shaman** (HP115/hit45), **Valkyrie** (HP190/hit55), Troll, Frost Troll, Orc Spearman, **Lizard Sentinel**, Black Knight (fonte: pagina item Spear GitBook, Atk 30 / range 7). Throwing Star è gated dietro mob duri (Demon Skeleton HP400/hit203, ecc. → inaccessibili a lvl 16-25); Throwing Knife solo dal Dworc Venomsniper (HP80/hit20) è farmabile facile. Gli NPC **non vendono** queste armi → solo drop. Break-chance/recupero su Rivalia NON documentato → verificare in-game/Discord.
- ⚠️ **Hunting Spear** (drop Dworc Fleshhunter) è categoria **Axes** (Atk18/Def8), **arma da mischia — NON allena Distance.** Solo la Spear normale (Distance) traina.
- ✅ **SPELL "Training Spear" = `exevo con lancea`** (CONFERMATO su `rivaliaonline.com/spells.php`, set 2026): Paladin, **Premium**, 50 mana, magic lvl 1, categoria Conjuring, *"conjures ammunition"*. **Not sold by any NPC** ma secondo Andrea (Discord) è **gratis/free** (non quest-locked): te lo ritrovi learnable senza pagarlo, richiede solo Premium. → risolve il supply spear per il training a costo zero. **DA VERIFICARE:** se traina Distance a rate pieno o ridotto (test: ~50 colpi contati, guarda la % skill). Andrea è Premium (set 2026).

## NOTE / SCOPERTE GIÀ FATTE (verificare sempre, ma tenere a mente)
- **"Relog → temple" trick (fuga/recall).** Meccanica motore Tibia 7.x (CONFERMATA su TibiaWiki *Teleporting*; **da riconfermare su Rivalia** perché custom): al **login** il server prova a rimetterti sulla casella di logout; se occupata/non calpestabile ti sposta sulla libera più vicina scansionando **da Nord in senso orario** (N→NE→E→SE→S→SO→O→NO); se **tutto il 3×3 attorno è non calpestabile o occupato** (item/player/creature) → **teleport al tempio di partenza**. Usi: sblocco d'emergenza se incastrato, o "recall del povero" murandosi con parcel su tutte 8 le caselle e riloggando. ⚠️ Tempio SOLO col 3×3 pieno del tutto (1 casella libera = ti sposta solo di 1); e **NON attraversa i gap** — ti manda al tempio, non oltre il buco, quindi non risolve i "no path" del pathfinder su pozze isolate.
- **Stats Rivalia ≠ vanilla.** Esempi reali dal Bestiary: Amazon HP110/exp60 SOLO mischia (niente spear a distanza); Cyclops HP260/exp150 droppa Halberd + Battle Shield; Ghoul HP100/exp85 droppa Life Ring; Dragon HP1000/exp700 droppa Royal Spear, Burst Arrow, Crossbow; Dragon Lord HP1900/exp2100 droppa Power Bolt.
- Gli umani **ranged veri** nella sua zona sono **Hunter** (tira Burst Arrow) ed **Elf Scout** (tira Arrow), NON le Amazon.
- **Rune:** non si comprano dagli NPC; gli NPC vendono blank rune, la magia la craftano i player. L'**Alchemy** può raddoppiare le cariche delle rune e craftare pozioni — utile per il problema di mana.
- **Crossbow base = Attack 0** come il bow (danno tutto in munizioni + distance). Su Rivalia il crossbow può ricevere attributi custom (Double Shot, Attack, Critical) col sistema **Item Attributes**: è LÌ che diventa un upgrade, non da base.
- **Custom Respawns** hanno livelli alti: es. Thais Orc Fortress consigliato 50+. Controllare sempre "Recommended:" sulla pagina dello spot.
- **MAILBOX / Postman Quest** (Andrea la sta completando, set 2026). Reward: parcel 10gp / letter 5gp, accesso alle **Royal Mailbox** (vicino ai posti di caccia) e mailbox in zone pericolose. Uso: a una mailbox spedisci un parcel a te stesso → loot al depot **senza tornare in città**. **Posizioni mailbox su Rivalia NON documentate** (assenti nei dati locali + wiki JS; verificare in-game via icona minimap o Discord). Certo: **ogni città ha mailbox** (dentro/vicino al depot). **Candidate 7.4-era** (da TibiaWiki Mailbox, coord mapper → gioco convertite; ⚠️ VANILLA, placement/floor Rivalia da verificare, e le post-7.4 tipo Fury Dungeon/Nargor/Shadowthorn/Talahu/Vengoth/Zao/Formorgar/Beregar/Rascacoon quasi certamente ASSENTI):
  - **Non-locked (usabili senza Postman completa):** Fibula città; **Folda cima montagna ~(32009,31564,z7)** (= supply Frost Troll spear); Outlaw Camp sotto ~(32653,32202,z8).
  - **Royal (serve Postman completa):** **Minotaur Pyramid Darashia ~(33307,32292,z7)** [🥇 banking farm Scarab/Mummy/Mino]; Cyclopolis ~(33271,31656,z8); Drefia ~(33019,32447,z7); Orc Fortress ~(33018,31778,z7); Mintwallin nord ~(32423,32095,z15); Kazordoon Dwarf Mines + 1 superficie ~(32535,31964,z7) [mining].
  - **Port Hope / Nivarya**: NON documentate (custom), solo esplorazione in-game.
  - **TODO possibile: layer "mailbox" sulla reverse map** (skill `rivalia-map`) quando Andrea raccoglie/conferma le coord in-game.

## ⚠️ AGGIORNAMENTO 13 ott 2026: il wiki live descrive ora il sistema **Rarity Upgrade** (Large Aethernite = 5 Aether Shard craftati, Upgrade/Reroll/Disenchant con costi a tabella) — vedi `references/WIKI-RESCAN-2026-10.md`. La sezione A qui sotto è il modello VECCHIO (GitBook) e va considerata superata; la B (Exaltation Forge) non è sul wiki, quindi non confermata.

## DUE SISTEMI DI POTENZIAMENTO — NON confonderli (entrambi usano "Tier")
Rivalia ha **due** sistemi di upgrade equip separati, con valute e meccaniche diverse. "Forge" per Andrea = il secondo (Exaltation).

### A) ITEM ATTRIBUTES (enchant custom — Aethernite/mining) — fonte GitBook `systems/item-attributes-information` + `mining`
- Ogni item ha una **Classification (1–5)** = quante attributes può tenere (Class1=1 … Class5=5). La Spear è Class 2.
- Ogni attribute ha un **Tier 1–5** (valore crescente; es. Distance T1=+1 … T5=+5; Attack 2H T1=+2 … T5=+10).
- ⚠️ **SUPERATO (3 nov 2026):** le righe qui sotto su Aethernite Small/Medium/Large, rune di tier-up e shard dei nodi vengono dalla GitBook vecchia. Il sito live (`upgrading_items.php`, `mining.php`) usa: solo **Large Aethernite = 5 Aether Shard**, modulo Rarity Upgrade (Upgrade/Reroll/Disenchant con tabelle di costo e chance) e nodi Lava Hole → Aether/Disenchantment Shard, Blue Shrine → Aether/Disenchantment/Small Sapphire/Small Emerald, Red Shrine → Disenchantment/Small Ruby/Small Amethyst. Usa `references/WIKI-RESCAN-2026-10.md`. Posizioni dei nodi: NON presenti né sul sito né sulla GitBook (solo in-game).
- **Roll attribute (riempie slot, attribute CASUALE)** = **Aethernite** (Small 5 shard+2000g / Medium 10+6000g / Large 20+8000g), comprate da NPC magico con **Aether Shards**+gold. Success per Classification×size: Class1 10/20/40%, Class2 5/10/20%, … Class5 2/2.5/3.3%.
  - 🔑 **CONTO FATTO:** costo *atteso per successo* in shard è uguale con tutte; in gold **Small=Large** ma **Medium costa +50%**. → **usa SEMPRE Large** (stesso costo atteso della Small, molta meno varianza). **Medium = trappola, mai.**
- **Upgrade di Tier** (una attribute T→T+1) = **rune craftate** dai shard del **Lava Hole**: Astralite(T1→2)/Celestium(2→3)/Mythraline(3→4)/Eclipsite(4→5). Odds per rarità×tier crollano: T1 30–15% … T5 5–1%. **T5 = brutale, non inseguire a lvl basso.**
- **Disenchant** (rune da shard del **Red Shrine**): strippa TUTTE le attributes e **ridà Aether Shards** (in base a #attributes×class). Loop: roll con Large → se attribute schifo, disenchant → ritira.
- **Mining**: pick da **Uzgod (Kazordoon)** — Pick(skill10,50g)/Advanced(25,25k)/Modified(40,100k)/Enhanced(55,250k)/Golden(70,500k); pick migliore = più shard/successo, NON più veloce. Nodi: **Lava Hole**(rune tier-up), **Blue Shrine**(Small Sapphire + Aether Shard), **Red Shrine**(Small Ruby + Disenchant Shard). Crafting agli **anvil** nei negozi.
- **Attributes utili per RP kiter**: Distance, Attack, Hit Chance, Double Shot, Sharpshooter, Critical, Life Leech, Max HP (RP 50%), Shielding, Armor, Dodge/Parry. Da disenchantare: Magic Level, Max Mana, skill Melee, increments non usati.

### B) EXALTATION FORGE (Dust/Slivers/Cores — stile Tibia ufficiale) — fonte guida Discord (set 2026)
- Si apre dall'**icona Forge** nel client (vicino a Store). Alza il **Tier dell'item** → potenzia l'**effetto Exaltation** per slot:
  - **Weapon → Onslaught** (chance Fatal Hit, > crit) · **Armor → Ruse** (chance evade totale) · **Helmet → Momentum** (chance annulla exhaust del prossimo heal/support — NON spell offensivi) · **Legs → Transcendence** (chance trasformarsi in Avatar con bonus combat) · **Boots → Amplification** (aumenta trigger degli altri effetti).
- **3 risorse**: **Dust** (da hunt; limit base 100, alzabile con Dust) → **Slivers** (60 Dust→3 Slivers, o da mob speciali) → **Exalted Core** (50 Slivers→1 Core).
- **Mob speciali** (danno Dust/Slivers): **Fiendish** (icona !+giallo, più forte), **Influenced** (!+rosso, summona 2 mob extra), + versioni **Elite**. Trovali con lo spell **Find Fiend = `exiva moe res`**, comprato da **Zoltan a Edron**.
- **FUSION** = fondi **2 item identici stessa Classification** → 1 di Tier +1 (fail = perdi 1 item). Serve Dust+Gold+risorse; ha success rate + tier loss. **Cap tier per Class: C1→T1, C2→T2, C3→T3, C4→T6, C5→T10** (quindi forgiare gear Class basse è quasi inutile). Extra-effect random possibili (dust/gold/core non consumati, 2° item salvo, +2 tier finali, ecc.).
- **TRANSFER** = sposta il Tier da un **Donor (T1+)** a un **Receiver (T0)** stessa Classification. Costo **100 Dust + 1 Exalted Core + gold**. Donor perde i tier, Receiver li prende.
- **Exalted Core** in Fusion: o **success 50%→65%**, o **tier-loss 100%→50%**. In Transfer: ne serve esattamente 1.
- 💡 **Take per RP lvl40 low-rate**: accumula **Dust passivamente** mentre cacci (Dworc/Scarab/Mino) + alza il Dust limit; compra **Find Fiend** per catchare Fiendish/Influenced (Slivers). **NON fare Fusion ora** su gear Class 1–2 (cap tier bassissimo + fail perde item): banca Dust/Slivers/Cores e forgia solo gear Class 4–5 degna. **Transfer** è lo strumento furbo: sposta un Tier alto da un item che non usi al tuo main-slot (stessa Class).

### Domande aperte su ENTRAMBI (verificare Discord/in-game, NON inventare)
- Come si determina la **Classification/rarità** di un item (Rare/Epic/Legendary/Brutal) e se è la stessa "Classification 1–5" usata dai due sistemi.
- Fusion: valori esatti di Dust/Gold per tentativo e success-rate base (guida dice ~50%).
- Item Attributes: se "Rare/Epic/Legendary/Brutal" (odds tier-up) è distinto dalla Classification slot.

## STATO PERSONAGGIO (ultimo noto — verificare/chiedere se serve)
- **Royal Paladin — Livello 46, MID-GAME** (aggiornato 11 set 2026). **Distance Fighting 74, Shielding 60, Magic Level 13.** (era lv40/D71/S57 il 2 set; lv30/D64/S53 il 27 lug.) Distance = skill primaria. ⚠️ Il default `CHAR_DEF` nella reverse map è fermo a D64/S53 (lug) → rigenerare/ripubblicare (skill `rivalia-map`).
- **Ora caccia ANCHE con CROSSBOW** (non più solo spear/kiting puro): setup ibrido mid-game. Con mlvl 13 può usare **Conjure Bolt** (`exevo con mort`, 70 mana, mlvl6) per l'ammo; **a mlvl 14 sblocca Conjure Power Bolt** (`exevo con vis`, 200 mana, Premium) — power bolt = ammo molto più forte, è a **1 solo mlvl di distanza**.
- **PROMOTION → Royal Paladin (custom Rivalia): +25% damage — CONFERMATO da Andrea in-game (11 set 2026).** Meccanica CUSTOM (vanilla la promotion NON dà danno). Le tabelle danno "SPEAR" qui sotto vanno **moltiplicate ×1.25** (char promosso). Vale anche per crossbow/bolt.
- **IMPORTANTE — stat ITEM su Rivalia sono modificate (non solo i mob):** confermato 15 lug — Dwarven Shield base Rivalia ~26 def (vanilla era 20). NON fidarsi dei valori vanilla di armor/defense/attack degli item; verificare sul Bestiary/in-game. Andrea usa già **Item Attributes** per potenziare l'equip (+2 sullo scudo).
- **Skill/equip (aggiornato 23 lug 2026):** **Shielding skill = 50** (era 45 il 15 lug — sale trainandolo **AFK, facendosi picchiare dai mostri in mischia**, il metodo corretto: vedi FORMULE AVANZAMENTO SKILL). Equip indossato: **Dwarven Shield potenziato +2 → defense 28** (base Rivalia ~26 + 2 da Item Attributes; già usa il sistema enchant). Cercare solo scudi/base con def >28, **Plate Armor (body) = 11**, Legs 7, Boots 1, Scarf 1, Helmet 6. Armor totale sommato = 26 (PARI ✓). ⚠️ NON confondere lo **Shielding skill (50)** con la **defense dello scudo (28)** — errore fatto il 15 lug, corretto da Andrea. Shielding 50 = block molto forte; con def-scudo 28 il max block è alto → può reggere spawn multipli/mischia meglio di un tipico paladin kiter.
- Strategia combat: **kiting** (shoot-and-retreat) contro mischia; contro ranged (Witch, Amazon con spear) rompere line of sight o chiudere distanza.
- **Mana scarso**: riservato a Exura (heal), non Conjure Arrow ai bassi livelli. HP/mana rigenerano **solo da ben nutrito** (mangiare sempre).
- **IH runes** su hotkey "use on self" per heal mana-free in emergenza.
- **Crossbow ATTIVO** (aggiornato 11 set): non più deprioritizzato, lo usa in caccia. Una crossbow da loot è candidata per Item Attributes (Double Shot / Attack / Critical la rendono un vero upgrade). Ammo via Conjure Bolt (mlvl6) ora, Power Bolt a mlvl14.

### Sul tavolo / medio termine
- **Alchemy**: utile subito — craft pozioni mana/health (mana scarso) e raddoppio cariche rune. Da iniziare presto.
- **Boots of Haste**: upgrade equip più importante a medio termine per il kiting. Fonte vanilla = Banshee/Queen of the Banshees Quest, ma **da verificare su Rivalia** (può essere modificata).
- **Mining**: investimento a lungo termine; dà reagenti crafting (Aether Shards, Disenchantment Shards, Pulse Energy…) per il sistema Item Attributes — non item combat.
- **Item Attributes**: sistema enchant custom Rivalia; una Crossbow è destinata a questo.
- Spot valutati finora: Rotworm, Cyclops, Minotaur, Amazon, Valkyrie, Wild Warrior, Orc Shaman, War Wolf.

### Principi chiave
- **Distance Fighting sopra tutto** ai bassi livelli, il resto è secondario.
- **Kiting è direzionale**: ottimo vs mischia, inutile vs ranged (serve break line of sight o chiudere distanza).
- **Mana conservation > conjuring** con mana pool piccolo (salva per Exura).
- **Magic Shield (Utamo Vita) non ancora viabile** (troppo mana).
- **HMM runes non trainano Distance Fighting** (burst sì, skill no).
- **Store Inbox** è separato dal backpack (Rivalia-specific): item lì vanno trasferiti a mano.
- **Loot**: vendita player-market (es. Halberd) spesso > prezzo NPC; controllare prima di vendere.

## DATI REALI LOCALI (usa questi per i numeri, in personal/rivalia/)
Dati Rivalia REALI già estratti — **usali come fonte dei numeri invece di rifare WebFetch** (ma se sospetti un cambio, ri-verifica sul Bestiary):
- **`catalog-stats.json`** — stats REALI di tutte le 220 creature del Bestiary (health, experience, speed, race, armor, defense, immunities, attacks, loot + `loot_detail` = [nome, rarità, quantità]); rescan completo dal sito live il 21 dic 2026 (prima 109/220 voci senza immunities). ⚠️ Rarità = etichetta (Common…Almost Never), la % non è pubblicata. Il sito ha tolto Hydra Scale Legs dalla Hydra e Magic Plate Legs/Boots dal Demon.
  - **Drop % Hydra dal bestiary in-game di Andrea (21 dic 2026, riportate da lui; guidance, NON hardcodare nella mappa — la mappa mostra solo le etichette). Il tier più alto (Almost Never) è teoricamente 0,1% (Andrea), ma il bestiary mostra 0,2–0,4% → i % mostrati sono quasi certamente già EFFETTIVI (moltiplicatori inclusi), non base; 0,2% = 2× tornerebbe col loot ×2 di Destiny, 0,3/0,4% richiedono un altro fattore non identificato:** Hydra Head 20% (Semi-Rare) · Small Sapphire 10% (Rare) · Ring Of Healing 2,4% · Knight Armor 2% · Warrior Helmet 2% (tutti Very Rare) · Hydra Egg 1,8% · Stone Skin Amulet 1,6% (Extremely Rare) · Royal Helmet 0,4% · Scaled Quiver 0,3% · Boots Of Haste 0,2% · Medusa Shield 0,2% (Almost Never). Valore atteso ≈ 545 gp/kill a prezzi NPC (≈ 420 dai drop di valore + sapphire 25 + gold ≈ 100 stimato), usando i % come effettivi (non raddoppiarli). Ogni drop-label è coerente con i % (Very Rare ≈ 2–2,4 · Extremely Rare ≈ 1,6–1,8 · Almost Never ≈ 0,2–0,4) ma vale solo per la Hydra: per le altre creature chiedere o leggere il bestiary.
- **`hunt-spots.json`** — DB completo spawn (174 creature, 12254 punti; x,y,z,amount,radius,time), da wiki.rivaliaonline.com/hunt-spots.json.
- **`rivalia-zones.json` / `.csv`** — zone geografiche (griglia 150) con creature per zona.
- **`exp-ratio-under300.csv`** — analisi EXP/HP per mostri sotto 300 HP, split ranged/melee, con danno attacco.
- **`items-data.json`** (+ `items-raw.json` grezzo, `items-sprites.json`) — libreria oggetti UFFICIALE (rivaliaonline.com/items.php, 1936 item, 11 dic 2026): Atk/Def/Arm/Hands/peso/Class, stat base (Distance Bonus, Melee Bonus, Magic Level, Range, Hit Chance, Charges, Resist %), *possible attributes* (Aethernite), "Dropped by" e "Traded by" (buy/sell per NPC). ⚠️ Le pagine **GitBook** degli item NON hanno Atk/Def (vedi NOTES §6), il sito ufficiale `items.php` SÌ: per i numeri di un oggetto usa questo file. ⚠️ **La vocazione degli item non è scritta da nessuna parte** (né lista, né pagina, né testo): il filtro Knight/Paladin/Mage della mappa è **dedotto** da `build_items.py` (bonus skill, skill attribute, classe dell'oggetto, nome) — dillo sempre quando ne parli, non è un requisito ufficiale e non confermato in gioco. Aggiornamento: `refresh_items.py` → `build_items.py` (dettagli nella skill `rivalia-map`).

> 🗺️ **La reverse map interattiva** (zona→creature, insights, PK map, pathfinder "come ci arrivo") e **tutto il come rigenerarla/pubblicarla** vivono nella skill separata **`rivalia-map`** — quella è l'unica fonte per le operazioni sulla mappa; non duplicare qui i comandi di build.

- **`references/PITS-OF-INFERNO-ACCESS.md`** — lo spawn da 28 Giant Spider è la Pits of Inferno (quest vanilla non verificata su Rivalia): walkthrough, split 4/14/8+2, alternative in superficie. Andrea ha scelto PoH.

### REFERENCE TIBIAWIKI 7.4 (in `references/` — dentro questa skill)
Indicizzate da TibiaWiki (fandom), **filtrate a `implemented ≤ 7.4`** — 206 pagine. ⚠️ Sono **7.4 VANILLA, NON Rivalia**: geografia/struttura quest/layout spot sono in gran parte validi, ma **stats creature, loot, reward e NPC DIFFERISCONO** — incrocia sempre coi dati REALI locali (`catalog-stats.json`, `hunt-spots.json`) e wiki.rivaliaonline.com. Ogni file ha il banner di avviso.
- **`references/INDEX.md`** — indice navigabile delle 3 sezioni (Routes con link; Quests e Hunting Places in tabella con livello consigliato + reward/location). **Parti SEMPRE da qui.**
- **`references/routes/`** (22) — rotte di viaggio città↔area (Mintwallin, Kazordoon, Femor, Demona, Hellgate…). Utili per "come arrivo a X".
- **`references/quests/`** (79) — quest mainland con reward/location/livello/dangers. Tratta reward/dangers come "vanilla, da verificare su Rivalia".
- **`references/hunting-places/`** (105) — guide spot per livello/vocazione. Usale per il LAYOUT/idea dello spot; per i numeri reali (chi droppa cosa, densità spawn) usa `catalog-stats.json` + `hunt-spots.json`.
- **Quando serve una route/quest/spot: leggi PRIMA il file locale in `references/`** invece di WebFetch (il fandom blocca WebFetch con 402; e comunque questi sono già filtrati 7.4). Se manca, l'API MediaWiki via curl funziona (`https://tibia.fandom.com/api.php?action=parse&page=X&prop=wikitext&format=json`, con User-Agent browser).

**Definizione "ranged" concordata:** un mostro è ranged solo se ha danno a distanza VERO (Physical separato dal melee = freccia/lancia, o magie Fire/Energy/Ice/Poison). **Life Drain / Mana Drain NON contano** (sono da contatto) — es. Ghoul è melee, non ranged.

## MAPPA & OPERAZIONI → skill `rivalia-map`
Tutto ciò che riguarda la **reverse map** (rigenerarla, pubblicarla su GitHub Pages, il pathfinder, le regole di walkability, i percorsi build, il refresh settimanale PK) sta nella skill separata **`rivalia-map`**. Questa skill (`rivalia`) è **solo consigli di gioco** — se ti serve costruire/aggiornare la mappa, usa `rivalia-map`.
