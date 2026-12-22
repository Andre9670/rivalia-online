# Pits of Inferno (PoI) — lo spawn da 28 Giant Spider e come ci si arriva

> ⚠️ Fonte: TibiaWiki (vanilla 7.9) + dati locali `hunt-spots.json`. **Su Rivalia non è verificato**: il wiki di Rivalia ha solo 5 questline e la PoI non c'è; nel bestiary mancano i mostri tipici della PoI (Hellfire Fighter, Dark Torturer, Phantasm), eppure terreno e spawn esistono a coordinate vanilla. Le coordinate "mapper" sono convertite dalla TibiaWiki, non misurate. Decisione di Andrea (dic 2026): "mi sa difficile, faremo PoH" → per i Giant Spider si va in superficie, non qui.

## Dove sta
- Sotto il Plains of Havoc (PoH), piani z13–15, riquadro x 32.751–32.860, y 32.285–32.349. TibiaWiki lo chiama **Pits of Inferno Dragon Lair** (centro 32.788, 32.335, z12). Dentro: Dragon Lord e Fire Devil ovunque.
- **Aggiornamento 22 dic 2026 (Andrea vuole la spawn con >10 GS):** sono i **14 GS a z15, x 32847–32860, y 32326–32347** (6 punti, respawn 360 s, con Demon Skeleton e Ghoul). Il wiki mette i "PoI Levers" a (32863, 32345, z12) "e i 3 piani sotto": la caverna sta esattamente sotto, quindi è quasi certamente l'**ultimo piano dell'area Levers** (Parte 3 della quest: Hall of the Five Ways → Levers), NON il labirinto (parte a (32806, 32328, z15), una caverna separata ~20 tile a ovest) e non l'hub. È un'inferenza: come si scende a z15 il wiki non lo dice. Nel vanilla servono 4 altri giocatori (uno per vocazione) solo per la Hall of the Five Ways; dopo aver finito la quest una volta, lo shortcut dalla Necromant House permette di cacciare ai Levers senza di loro.
- Guida passo-passo nella mappa: 📜 Quest guides → 🔥 Pits of Inferno (9 tappe ≈, tra cui la caverna dei ragni). Il check Rivalia calcolato: 7/7 oggetti ok (The Holy Tible incluso), ma solo 6/17 creature nel bestiary (mancano Hellfire Fighter, Diabolic Imp, Nightmare, Phantasm, Dark Torturer, Defiler, Destroyer, Plaguesmith, Blightwalker, Betrayed Wraith, Lost Soul): Rivalia ha ripopolato l'area o la quest è cambiata.
- Coordinate wiki: i Mapper del wiki ("128.20|126.79|12") si convertono con x = 256·a + b, y = 256·c + d (la parte decimale è l'offset in tile). Verificato: l'inizio del labirinto (32806, 32328, z15) cade su un labirinto z15 della minimap.
- I 28 Giant Spider NON sono un unico gruppo: **4** attorno al Dragon Lair · **14** nell'area PoI Levers (32.863, 32.345, z12 e i 3 piani sotto) dietro la Hall of the Five Ways (32.834, 32.333, z11) · **8 + 2** in due stanze sigillate (z14 x32.756–32.768 y32.284–32.296 · z15 x32.779–32.792 y32.275–32.308), probabilmente throneroom/teleport interni.
- Il pathfinder della mappa li vede "raggiungibili" ma sbaglia: i 3–4 buchi che deduce coincidono con i passaggi del walkthrough (Goshnar, magic wall…), che la minimap non può modellare.

## Cosa serve (vanilla)
La TibiaWiki dice che per arrivare al Dragon Lair si devono fare **le prime missioni della Pits of Inferno Quest** (Premium, parte da lv 80, consigliato 130+; tra i mostri "lungo la strada" ci sono i Giant Spider). Walkthrough ([spoiler](https://tibia.fandom.com/wiki/The_Pits_of_Inferno_Quest/Spoiler)):
1. Nel cimitero delle Plains of Havoc scavi una *Loose Stone Pile*.
2. Nella grotta usi un **Pick** nell'angolo nord-ovest di una stanza 3×4, a (32.775, 32.344, z7).
3. Sei nella tomba di Goshnar: usi *Blood* sulla lapide.
4. Passi il magic wall dello Shrine of Wonders con in zaino il **Holy Tible** (chest vicino alla Knightwatch Tower, 32.828, 32.340, z7). Gli account Free non passano.
5. Porta che richiede livello 30 di "expertise".
6. Olio sulla leva del ponte e rompi con il Pick la pietra sulla lava.
7. Scendi da uno dei 3 buchi che portano al lair (il primo è a (32.775, 32.268, z7), "west of the temple").
- **Hall of the Five Ways** (per i 14 spider): serve un giocatore per vocazione, ognuno nel suo sentiero di fuoco (300 danni a tile sul sentiero giusto, sul sbagliato il danno raddoppia a ogni passo fino a 13.100). Il Paladin va a sud-est; poi corda in una stanza con Spectre e Nightmare e leva.
- Scorciatoia verso l'Hub: dalla Necromant House (32.781, 32.330, z7) primo piano, solo se hai già visitato almeno un throneroom ([Realera](https://wiki.realera.org/Pits_of_Inferno_Quest) la descrive uguale).

## Alternative per i Giant Spider fuori dalla PoI (dati live, tempo ≈ 50% del tetto dei respawn)
PoH/Plains of Havoc wilds z7–8 (32.788, 32.296): 10 mostri, tetto 60/h · Port Hope z8 (32.753, 33.034 e 32.746, 33.112): 4+4 mostri, tetto 48/h ciascuno · Spider Queen's Tower z4–6 (32.740, 32.878): 6 mostri, tetto 72/h. Quindi 260 kill ≈ 6–9 ore: il Giant Spider NON è un task economico se non si fa la PoI.

Fonti: [Pits of Inferno Dragon Lair](https://tibia.fandom.com/wiki/Pits_of_Inferno_Dragon_Lair), [The Pits of Inferno Quest](https://tibia.fandom.com/wiki/The_Pits_of_Inferno_Quest), [Pits of Inferno](https://tibia.fandom.com/wiki/Pits_of_Inferno), [Necromant House](https://tibia.fandom.com/wiki/Necromant_House).
