---
name: rivalia-map
description: Operational runbook (single source of truth) for building, updating and PUBLISHING the Rivalia Online interactive reverse-hunt map (personal repo Andre9670/rivalia-online → GitHub Pages at map/index.html). Use whenever Andrea wants to rebuild/regenerate/refresh/republish the map, run the scrape→build pipeline, refresh the PK/relationship graph, work on the pathfinder / walkability grid, or debug the map build. Triggers on "aggiorna la mappa", "rebuild/regenerate the map", "ripubblica", "reverse map", "PK map refresh", "pathfinder", "walkgrid". For in-game advice (monster stats, spots, strategy) use the separate "rivalia" skill instead.
---

# Rivalia Reverse Map — Build & Publish Runbook

Unica fonte di verità per **costruire e pubblicare** la reverse map. Per i consigli di gioco → skill `rivalia`. Nessun overlap: qui stanno solo le operazioni.

Repo: `Andre9670/rivalia-online`. Sorgenti in `personal/rivalia/`. Deliverable pubblicato: **`map/index.html`** (radice repo), servito via **GitHub Pages** a https://andre9670.github.io/rivalia-online/map/ (il root `/` redirige a `/map/`).

## ⚠️ REGOLE VINCOLANTI (non violarle)
1. **La UI della mappa è in INGLESE.** Ogni testo user-facing (bottoni, label sidebar PLAYER/HUNT/NPC/MAP, tooltip `title=`, titoli/tab/note dei modal, placeholder, legenda, scanner, verdetti FARMABLE/RISKY/LETHAL, tab Insights, tabella PK, grafo relazioni, directory NPC, popup, pathfinder) deve essere in inglese. Feature NUOVE si scrivono in inglese da subito. Commenti/variabili/nomi-di-gioco restano come sono. (Standing instruction di Andrea, 28 ago 2026 — vedi `personal/rivalia/NOTES.md`.)
2. **Il crawl PK/relazioni filtra a `World==Destiny`** (il mondo di Andrea dal 27 nov 2026; prima Aeternum). `build_pkdata.py` e `build_relationships.py` usano l'env `PK_WORLD_FILTER` (default Destiny; il seed usa `PK_WORLD`, default 3). NON aggirare/disabilitare il filtro: senza, entrano player di altri mondi (Legacy/Ascendia) e sporcano i grafi. NON confondere "World Aeternum" col "rate set Legacy" (cose diverse). Vedi `NOTES.md`.
3. **Solo `INLINE=1` produce il file pubblicabile.** La build self-contained (base64) è l'unica che funziona come singolo file su GitHub Pages.
4. **Pubblicare = commit+push di `map/index.html` su `main`.** Niente OneDrive/S3/Midway (roba del vecchio setup PC-lavoro, rimossa).

## AGGIORNAMENTO RAPIDO "solo mappa" (dati di gioco invariati)
Dalla radice repo:
```bash
cd personal/rivalia
python3 build_insights.py          # rigenera insights-data.json (loot/quest/farm/hunt-areas dai dati reali)
INLINE=1 python3 build_html.py     # build self-contained → scrive ../../map/index.html
cd ../.. && git add map/index.html personal/rivalia/insights-data.json
git commit -m "Update Rivalia Reverse Hunt Map" && git push origin main
```
GitHub Pages ripubblica da solo in ~1 min (link stabile).

> Build "esterna" leggera per test locali: `python3 build_html.py` senza `INLINE` → scrive `rivalia-reverse-map.html` (git-ignored, sprite serviti da `creatures/`). NON pubblicare questa.

## REFRESH SPAWN DAL HUNT FINDER LIVE (quando Alex aggiunge respawn)
**Un comando:** `cd personal/rivalia && python3 refresh_spawns.py && python3 gen_map.py && python3 build_insights.py && INLINE=1 python3 build_html.py`, poi commit + `git pull --rebase origin main` + push. `refresh_spawns.py` scarica `layout/huntmap/{meta,spawns,outfits}.json` (righe `[x, y, z, amount, time, radius]` — **time prima di radius**), converte in `hunt-spots.json` (`{slug-con-trattini:[{x,y,z,amount,radius,time}]}`), salva `hunt-meta.json`, **riscarica i 16 piani quando la dimensione live cambia** (`minimap/floor-N.png` + `img-b64.json`) e scarica gli sprite mancanti (`creature_image.php?<outfit>` → `creatures/<slug>.gif`). Opzioni: `--local DIR`, `--no-floors`.
**La mappa mostra SOLO il continente (decisione di Andrea, 30 nov 2026: "i dungeon non servono nella nostra mappa").** Il 28–30 nov Alex ha allargato l'immagine live da 1685 a 5003 px aggiungendo a est le istanze del Dungeon System (1.541 spawn, 41 creature, x 34.2k–36.7k). `refresh_spawns.py` ritaglia i piani a `MAINLAND_W = 1685` e manda le righe oltre quel limite in `hunt-spots-offmap.json` (non sulla mappa, non nei conteggi). Se Andrea cambia idea basta alzare/togliere `MAINLAND_W` e rieseguire. `gen_map.py` calcola `home` (blocco più grande del piano 7) per la vista iniziale. Il pathfinder (`pathdata-*.json`) è stato rigenerato il 30 nov con le regole v2. Creature nuove senza stats in `stats-all.json`/`catalog-stats.json` mostrano "no-stats"; creature senza outfit (Rimewing, Demon Overlord) restano senza sprite.

## REFRESH COMPLETO PK-MAP (settimanale)
Rigenera anche il grafo PK/relazioni ri-scrapando `rivaliaonline.com` (pubblico, no auth). Script canonico:
```bash
bash personal/rivalia/cron/pk-map-refresh.sh
```
Pipeline: `build_seed.py` → `crawl_pk.py` → `build_pkdata.py` → `build_relationships.py` → `build_insights.py` → `INLINE=1 build_html.py` → `git add/commit/push`. Log in `personal/rivalia/cron-pk-map-refresh.log`. Se il build fallisce (rete/parse), lo script NON pubblica e tiene la mappa precedente.

**Automazione:** gira come **GitHub Action schedulata** — `.github/workflows/refresh-map.yml`, lunedì 08:30 UTC (+ `workflow_dispatch` per lanciarla a mano dalla tab Actions). L'Action esegue la pipeline sui runner GitHub (hanno internet → lo scrape funziona) e committa `map/index.html` su `main` col `GITHUB_TOKEN`; Pages ripubblica. ⚠️ **Perché Action e non Claude Routine:** le sessioni Routine possono pushare solo su branch `claude/` (non su `main`, se `main` ha commit di altri autori — regola "Repositories and branch permissions" dei docs) e non hanno gli strumenti GitHub per mergiare una PR. L'Action non ha questi limiti. Lo script `cron/pk-map-refresh.sh` resta per esecuzione **manuale/locale** (da una sessione che può pushare su `main`).

## PIPELINE — ruolo di ogni script (in personal/rivalia/)
- **`build_seed.py`** → seed player da highscores (`PK_WORLD`, default 3 = Destiny; roster cumulativo per mondo `known-players-w<id>.json`).
- **`crawl_pk.py`** → crawl ricorsivo dei profili fino a chiusura (`/tmp/pk_profiles.json`).
- **`build_pkdata.py`** → grafo who-kills-who + danger score → `pk-map-data.json` (filtra Destiny).
- **`build_relationships.py`** → grafo alleati/nemici/co-fazione → `relationships.json` (filtra Destiny).
- **`build_insights.py`** → `insights-data.json` (loot-value, quest fattibili, farming, hunt areas). Contiene il blocco `CHAR` (stat del PG di Andrea) editabile in cima.
- **`build_chests.py`** → `chests.json` + questline da rivaliaonline.com.
- **`build_npcs.py`** → `npcs.json` (directory NPC; opzionale, non nel cron settimanale).
- **`build_pathdata.py`** → `pathdata-grid.json` + `pathdata-trans.json` (walkgrid + transizioni A*, inlinati nell'HTML).
- **`build_html.py`** → assembla tutto nel singolo HTML. `INLINE=1` = base64 self-contained → `map/index.html`.

Dati di input principali (già presenti, real Rivalia): `map-data.json`, `img-b64.json`, `stats-all.json`, `catalog-stats.json`, `hunt-spots.json`, `creatures/_index.json` (+ sprite), `minimap/` (tiles). Immagini rotte: `.claude/skills/rivalia/references/routes/images/` (risolte relative dallo script).

## FUNZIONALITÀ DELLA MAPPA (cosa contiene)
- **Pannello "My PG" in cima:** Solo/Duo/Trio (1-3 PG), default = stat reali di Andrea in `CHAR_DEF`, salvato in localStorage. Tutti gli insight ripartono da qui (`refreshAll`→`buildDanger`).
- **Insights (modal, 5 tab):** Hunt areas · Loot-value (droppers cliccabili → highlight sulla mappa, pallino farmabilità 🟢🟡🔴 dal PG) · Quests (Fandom 79 / Questline Rivalia 5 / Chest 222) · Where to farm · Routes (14 walkthrough + immagini annotate).
- **Verdetto farmabilità:** motore `assess()` (FARMABLE/RISKY/LETHAL) dal PG, riusato ovunque.
- **Modal PK map** (☠️) e **Relationships** — dai grafi Destiny (la label del mondo viene dal campo `world` dei dati).
- **Layer toggle sulla mappa:** 🎯 Hunt areas · 🏰 Cities (13 landmark) · 🎁 Chests (222 geolocalizzate).
- **⚰️ Tombs (7 ingressi Ankrahmun):** pin ⚰️ uguali per tutti; il popup mostra SOLO: regola Scarab Coin/teleporter, insight generici (livelli interamente dopo il teleporter; livelli con parte senza e parte con teleporter, con cosa vive solo in ciascuna — da `wiki-2026-10/tomb-levels.json`, TibiaWiki) e TUTTI i mostri per zona `<Tomb> -1-2` / `-3-4` (da `wiki-2026-10/hunting-zones.json`). Niente ingresso/pala/location nel popup, niente roba specifica per un mostro (es. Gargoyle): la mappa resta generica (standing instruction di Andrea). Solo le coordinate dei pin sono scritte a mano in `build_html.py` (`TOMBS`, px=x−31744, py=y−30701).

## PATHFINDER "come ci arrivo" — walkability (GROUND TRUTH di Andrea, non cambiare a caso)
A* 3D multi-piano su walk-grid + transizioni (`build_pathdata.py` → `pathdata-grid.json` + `pathdata-trans.json`).
- **`block=1`**: 1 pixel minimap = 1 cella di gioco (trasformata 1:1). NIENTE downsampling — il vecchio `block=4` spezzava i corridoi. Rigen ~20s.
- **Grigio scuro `(102,102,102)` = SEMPRE muro, su TUTTI i piani** (montagna in superficie, roccia/parete sottoterra). NON reintrodurlo tra i walkable. Grigio chiaro `(153,153,153)` = pavimento calpestabile.
- **Transizioni v2 (30 nov 2026, regole di Andrea sui pallini gialli; `build_pathdata.py`, ~20 s):** un pallino giallo = tile che cambia piano (scala/ladder/rope spot/buco), **1 pixel = 1 tile** (non scartare i pallini da 1 pixel: sono l'80% di quelli sotterranei; i blob gialli > 4 px sono contorni di edifici/decorazione, non scale). Regole: **(0)** pallini che **coincidono** su due piani adiacenti (offset ≤ 1, l'85% è esattamente 0) = passaggio, due direzioni, costo 8; **(1)** pallino **solo sul piano di sotto** (niente giallo sopra) = buco/ladder **nascosto** sopra (es. il buco da scavare a Demona), costo 10 su / 14 giù; **(2)** pallino **solo sul piano di sopra** = buco che scende su un tile normale, costo 10 giù / 24 su (corda). Dati: `pathdata-trans.json` = `[[floor,x,y,toFloor,toX,toY,kind]]` (kind 0/1/2); il JS aggiunge la direzione inversa. **Regola di Andrea (30 nov, feedback sul percorso verso il castello dei Jothun): un passaggio può PARTIRE solo da un tile con pallino giallo** — niente discese in punti senza pallino. Quindi di default: k0 in due direzioni, k1 (lone dot sotto) solo SU dal pallino, k2 (lone dot sopra) solo GIÙ dal pallino. Le direzioni inverse (scendere in un "buco nascosto" k3, risalire con la corda da un tile non marcato k4) sono **opt-in** con la checkbox "Also allow hidden holes (inferred, no yellow dot at the entry)" nel pannello rotta (`allowHidden`, default off). Costo: raggiungibilità spawn 88% (tutto bidirezionale) → 58% in modalità stretta; su 70 mete a caso trovate 45/70 (stretta) vs 70/70 (con i buchi nascosti); le rotte di Demona e Dragon Lord a nord di Darashia richiedono l'opzione. Test automatico: ogni cambio piano di una rotta deve partire su un pixel giallo.
  - **Validazione (stesso metodo da rifare dopo cambi):** % di spawn del Hunt Finder collegati a una landmass di superficie: regola vecchia 31% → v2 87% (solo coppie 44%, + "buco nascosto" 79%, + "buco giù" 88%). Il resto sono accessi con teleport/quest (grotta Souleater, hub BK nascosto, Glacial Wyrm, Shadow Drake, tombe). Buchi reali documentati ritrovati: Demona (shovel, `127.0/123.136` → giallo solo al piano 8), Edron Bog Raider (`130.22/124.43` → giallo solo al piano 8, discesa z7→z11 in 4 transizioni), Hellgate exit e Mintwallin (coppie esatte).
  - **Ghiaccio `(204,255,255)` è walkable** (792 spawn ci stanno sopra; mancava). Il resto del grigio scuro `(102,102,102)` resta muro.
  - **Barche non modellate:** la superficie è frammentata in isole (acqua = muro), quindi da un'isola all'altra serve una barca → "no route"; non è un errore delle transizioni. Se si vuole, aggiungere archi barca/teleport da un file dati (coordinate da Andrea).
  - Se `refresh_spawns.py` riscarica i piani, rieseguire `python3 build_pathdata.py` (grid + transizioni) prima di `build_html.py`.
- **Danger-weighting**: costo A* extra sui tile vicino a mob 🔴 letali PER IL PG (toggle "Avoid lethal mobs"). Solo additivo, non rompe percorsi.
- **Limiti onesti residui:** copertura minimap sparsa in profondità (pozze isolate → "no path"); passaggi action-gated (shovel/leva/parcels/barca) esistono nel grid ma richiedono l'azione in-game.

## FORMULA COORDINATE → PIXEL MAPPA
Dal sito: `px = x − 31744`, `py = y − 30701`. Immagini piano 1685×2827. In Leaflet CRS.Simple va flippato: `lat = IMGH − py`.

## VERIFICA VISIVA
Controlla l'HTML con Chromium headless (in questo ambiente: `/opt/pw-browsers/chromium`) o Playwright se serve un check visivo prima di pubblicare.
