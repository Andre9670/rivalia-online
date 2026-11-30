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
- **Transizioni v2 (30 nov 2026, regole di Andrea sui pallini gialli; `build_pathdata.py`, ~20 s):** un pallino giallo = tile che cambia piano (scala/ladder/rope spot/buco), **1 pixel = 1 tile**; **più pixel gialli insieme = scale** (anche blocchi grandi, es. le due barre 2×9 di Nivarya), nessun filtro di dimensione. Regole: **(0)** pixel gialli che **coincidono** su due piani adiacenti (offset ≤ 1, l'85% è esattamente 0) = scala, due direzioni, costo 8; se un pallino ha un compagno è comunque un passaggio usabile. **(1)** pallino **orfano** (nessun compagno né sopra né sotto: es. piano 6 niente, 7 pallino, 8 niente) con terreno camminabile sopra = ladder/rope spot che sale → **buco nascosto** sopra (tombini di Thais, buco da scavare a Demona, buco di Nivarya): si può anche **scendere** lì senza pallino, costo 10 su / 14 giù. Il buco sta fino a **3 tile** dal pallino (Demona 2, Edron 3, Nivarya 3) e si sceglie il **pixel di colore diverso dall'intorno** (es. il puntino azzurro nel pavimento grigio di Nivarya, `odd_pixel`), altrimenti il terreno più vicino. **(2)** orfano senza terreno sopra (es. all'aperto) = buco che scende, un solo senso, costo 10. Dati: `pathdata-trans.json` = `[[floor,x,y,toFloor,toX,toY,kind]]` (12.356: 11.616 scale, 740 buchi nascosti); il JS aggiunge l'inverso per kind 0 e 1; i passi con buco nascosto sono annotati ("probable hidden hole").
  - **COLORI CAMMINABILI = solo quelli su cui stanno gli spawn** (30 nov, misurato sui 12,5k spawn del Hunt Finder): erba `(0,204,0)` 1814, pavimento `(153,153,153)` 4504, grotta `(153,102,51)` 5205, sabbia `(255,204,153)` 118, ghiaccio `(204,255,255)` 792. NON camminabili (0-1 spawn su centinaia di migliaia di tile): alberi `(0,102,0)` 130k, `(153,51,0)` 316k (bordo/muro dei corridoi delle grotte: nel labirinto sotterraneo è il muro rosso-marrone attorno al pavimento), arancione `(255,102,0)` 124k (lava), verde chiaro `(0,255,0)`, roccia `(51,51,51)` 136k (110k al piano 8: prima i percorsi attraversavano la roccia tra le grotte), bianco, grigio scuro `(102,102,102)`, rosso `(255,51,0)`, acqua. Il giallo non è nella griglia (vedi sotto). Prima dell'1 dic i colori sbagliati facevano sbucare le rotte su alberi (es. l'atterraggio del primo "buco giù" di Nivarya era un albero) e attraversare i muri: la raggiungibilità apparente scese dal 67% al 62% ma era gonfiata da falsi collegamenti.
  - **Un pallino orfano senza terreno sopra NON implica nulla** (niente "buco giù", kind 2 eliminato): può essere una scala che sale verso una zona non mappata. Restano: coppie (kind 0) e buchi nascosti sopra un orfano con terreno sopra (kind 1/3).
  - **`(255,255,255)` bianco NON è camminabile** (Andrea, 30 nov: la rotta A fuori da Nivarya attraversava una diagonale bianca di 12 tile): è la linea di cresta/bordo dei piani rialzati (14k tile, soprattutto piani 4-7; solo 2 centri di spawn su 12,5k), stesso ruolo del grigio scuro `(102,102,102)`. Spostamento della raggiungibilità: nullo (67,7%).
  - **REGOLA CHIAVE (Andrea, 30 nov): una tile gialla cambia piano appena ci metti il piede, quindi NON si attraversa mai camminando.** Il giallo non è nella walk-grid (`pathdata-grid.json`); è raggiungibile solo tramite la sua transizione. Nell'A* (`findPath`) un nodo "dot" (tile gialla raggiunta a piedi) può solo prendere le sue transizioni, e l'atterraggio sull'altro piano (anche su una tile gialla, `arr=1`) può camminare normalmente. Il percorso contiene il nodo dot tra la tile precedente e l'atterraggio. Controllo automatico: su 57 rotte a caso 633 tile gialle, tutte usate come scala, 0 attraversate. **Questo era il vero errore della rotta "fuori da Nivarya"**: dopo la torre nord il percorso camminava sopra i blocchi gialli del ghiaccio, che in gioco ti portano all'isolotto dei 2 winter wolf (piano 5, vicolo cieco); con la regola la scorciatoia si chiude da sola e resta la rotta delle grotte.
  - **`pathdata-blocked.json`** (vuoto, `[]`) = meccanismo per conoscenza di gioco che la minimap non può dare (porte chiuse, scale che portano a un vicolo cieco): `[{floor,x,y,r,reason}]` in coordinate mondo; `build_pathdata.py` scarta ogni transizione che parte o arriva entro `r` tile da un punto elencato. Prima di aggiungere una voce, controllare che non sia un'altra violazione di una regola generale (come successe con la torre nord di Nivarya, che avevo bloccato a mano per errore).
  - **`pathdata-open.json`** = tile NON camminabili per colore ma che si passano (Andrea, 30 nov: un pezzo sottile di montagna grigio scuro può essere una **colonna sotto cui si passa**, es. l'ingresso della grotta dei draghi a nord di Darashia, tile (33201,32195-32196) piano 7). **Non è deducibile dal colore**: i contorni grigio scuro da 1-3 tile sono ovunque (bordi di falesie e colline). Segnale utile: **lo spawn** — un'area con mostri che il grafo non raggiunge, murata da UN solo tile grigio scuro, ha quasi certamente un ingresso lì. Su 2.201 aree con spawn, 1.044 oggi risultano irraggiungibili (molte per altri motivi: pozze scollegate, accessi con teleport/quest), quindi non aprire i varchi in automatico: proporli (lista ordinata per numero di spawn + immagine) e farli approvare ad Andrea. Permettere la diagonale tra due tile bloccati cambia poco (+1,6 punti di raggiungibilità).
  - **Storia/errori da non ripetere:** (d) camminare sopra le tile gialle come se fossero pavimento (corretto: sono transizioni); (a) il vecchio filtro scartava i pixel gialli singoli (80% dei sotterranei); (b) la prima v2 trattava ogni pallino senza partner sopra come buco nascosto → discese in punti sbagliati; (c) filtro "blob giallo > 4 px = decorazione" sbagliato: sono scale.
  - **Validazione (rifare dopo cambi):** spawn del Hunt Finder collegati a una landmass di superficie: regola originale 31% → v2 68% (la versione permissiva sbagliata arrivava all'88% con falsi collegamenti). Il resto: teleport/quest (Souleater, hub BK nascosto, Glacial Wyrm, Shadow Drake, tombe) e isole. 70 mete a caso: 58 trovate. **Caso di test di Andrea (Nivarya → castello dei Jothun):** buco nascosto nella città (piano 6, puntino azzurro ≈ (32596,31365), giallo sotto al piano 7 a 3 tile) → neve del piano 7 verso est → buco nascosto a (32637,31375) (pallino giallo orfano al piano 8, grotta dei frost troll) → grotte verso ovest (scale 8→9→8) → risalita al castello (32588,31307). Rimuovendo la scorciatoia delle rampe 2×2 a (32552,31277) piani 6↔7, il pathfinder produce proprio questa rotta; con la scorciatoia trova una via più corta (neve → torre ovest del castello a (32588,31311)) che in gioco potrebbe non essere percorribile (porta/cancello che la minimap non mostra): chiedere ad Andrea.
  - Buchi reali documentati ritrovati: Demona (`127.0/123.136`, giallo solo al piano 8, ora l'ingresso è (32512,31622)), Edron Bog Raider (`130.22/124.43`, ingresso (33303,31784), discesa z7→z11), Hellgate exit e Mintwallin (coppie esatte).
  - **Ghiaccio `(204,255,255)` è walkable** (792 spawn ci stanno sopra; mancava). Il resto del grigio scuro `(102,102,102)` resta muro.
  - **Barche non modellate:** la superficie è frammentata in isole (acqua = muro), quindi da un'isola all'altra serve una barca → "no route"; non è un errore delle transizioni. Se si vuole, aggiungere archi barca/teleport da un file dati (coordinate da Andrea).
  - Se `refresh_spawns.py` riscarica i piani, rieseguire `python3 build_pathdata.py` (grid + transizioni) prima di `build_html.py`.
- **Danger-weighting**: costo A* extra sui tile vicino a mob 🔴 letali PER IL PG (toggle "Avoid lethal mobs"). Solo additivo, non rompe percorsi.
- **Limiti onesti residui:** copertura minimap sparsa in profondità (pozze isolate → "no path"); passaggi action-gated (shovel/leva/parcels/barca) esistono nel grid ma richiedono l'azione in-game.

## FORMULA COORDINATE → PIXEL MAPPA
Dal sito: `px = x − 31744`, `py = y − 30701`. Immagini piano 1685×2827. In Leaflet CRS.Simple va flippato: `lat = IMGH − py`.

## VERIFICA VISIVA
Controlla l'HTML con Chromium headless (in questo ambiente: `/opt/pw-browsers/chromium`) o Playwright se serve un check visivo prima di pubblicare.
