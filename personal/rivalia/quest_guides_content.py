"""Content of the 📜 Quest guides (Ape City · Explorer Society · Queen of the Banshees).

Source: Tibialatin Wiki (Fandom, Spanish; CC BY-SA) pages printed to PDF by Andrea on 11 Dec 2026
(last wiki edits: Ape City 2016-02-26 · Explorer Society 2016-02-26 · Queen of the Banshees 2020-05-30).
Translated/condensed to English (the map UI is English). THE SOURCE IS TIBIA LATINA, NOT RIVALIA:
every Rivalia statement in the guide is computed by build_quest_guides.py from the repo's own data
(npcs.json / items-data.json / insights-data.json) and nothing else.

Step dict keys
  t     text (tiny HTML allowed: <b> <i> <code>)
  say   list of chat messages to type, in order (rendered as  hi → mission → yes)
  img   list of (image id, caption)
  risk  'time' | 'noreturn' | 'loot' | 'fight' | 'warn'   (+ rt = the warning text)
  stop  {'npc': name} | {'area': name}  -> candidate map stop (coordinates come from the repo data, never invented)
  who   NPC names the step relies on (checked against the Rivalia NPC directory)
  miss  True = the wiki shows a map/photo here but it was blank in the printed PDF
"""

QUESTS = []

# --------------------------------------------------------------------------- BANSHEE
QUESTS.append(dict(
  id='ban', emoji='👻', title='The Queen of the Banshees Quest', short='Queen of the Banshees',
  src='Tibialatin Wiki · last edit 30 May 2020',
  meta=[('Level','60 (wiki). The TibiaWiki 7.4 reference in this repo says: required 60, recommended 80+, <b>no premium</b>'),
        ('Where','Carlin → Ghostlands → Isle of the Kings (underground)'),
        ('Fights','Demon Skeletons, Monks, Witches, Scorpions, Ghosts, Warlocks, Giant Spiders, Banshees, Dragon Lords'),
        ('Reward','Boots of Haste, Giant Sword, Tower Shield, Stealth Ring, Stone Skin Amulet, 100 platinum coins. The Queen\'s kiss also skips one step of the “Kissing a Pig Quest”.')],
  bring=['Rope','Pick','Shovel','Black Pearl','White Pearl','Vial of Blood'],
  needs_npcs=['The Queen of the Banshees','Dalbrect'],
  needs_items=[('Rope',['Rope']),('Pick',['Pick']),('Shovel',['Shovel']),('Black Pearl',['Black Pearl']),
               ('White Pearl',['White Pearl']),('Vial of Blood',['Vial of Blood']),
               ('Boots of Haste',['Boots of Haste']),('Giant Sword',['Giant Sword']),('Tower Shield',['Tower Shield']),
               ('Stealth Ring',['Stealth Ring']),('Stone Skin Amulet',['Stone Skin Amulet'])],
  danger=[
   ('time','Timed levers (start of the quest)','The two levers that remove the Magic Walls switch themselves off again after a short while. Pull them back to back, don\'t stop to fight on the way.'),
   ('warn','Don\'t walk back through the portal','After the teleport, keep walking south. Re-entering the portal sends you to the start and you must redo the levers.'),
   ('noreturn','POINT OF NO RETURN (last descent)','Once you go down into the final room you cannot climb back up. Go in only when you can kill everything (6 Banshees, 2 Dragon Lords, 2 Giant Spiders).'),
   ('loot','Take ALL the loot before leaving','The reward chests are 1 per corner + 2 in the south near the portals. If you leave through the portal you cannot re-enter and you lose whatever you did not take. Check your capacity BEFORE going down.'),
   ('fight','Two big waves','Each of the two “prepare yourself” descents spawns 4 Banshees + other monsters in one batch: kill the whole respawn.'),
  ],
  doubts=[
   'The wiki only numbers seals #2 and #3. The Queen confirms six seals (Sacrifice, Hidden, Plague, Demonrage, True Path, Logic) and her kiss opens the seventh; the walkthrough has six seal rooms (first flame, #2 levers, #3 tiles, blood, Warlocks + 5 levers, pearls) but never says which name belongs to which room.',
   '“27 steps south, then use the Pick” gives no start tile: the text just says “from where you are” after passing the teleport and walking south.',
   'Isle of the Kings: Tibia Latina says to “go down as many times as you can”, while the TibiaWiki 7.4 reference in this repo warns “do not enter the third floor on Isle of Kings or you will have to pay”. Unclear whether they mean the same floor — do not go deeper than the wiki\'s marked spots until you have checked in game.',
   'Level/premium differ between sources (Tibia Latina: level 60 + premium · TibiaWiki 7.4 reference: level 60, no premium). Rivalia\'s own rule is unknown — check in game.',
  ],
  parts=[
   dict(id='b0', title='Before you go', steps=[
     dict(t='Bring <b>Rope, Pick, Shovel</b> + <b>1 Black Pearl, 1 White Pearl, 1 Vial of Blood</b> (the pearls and the blood are used up in the seals). Tip from the wiki: do the <b>White Raven Monastery Quest</b> in the same run so you only remove the Magic Walls once.'),
   ]),
   dict(id='b1', title='Part 1 · Ghostlands: get in and open the Magic Walls', steps=[
     dict(t='From the <b>Carlin depot</b> follow the black route to the circled spot use your <b>Shovel</b> to open the hole and go down. Labels on the wiki map are Spanish: <i>Usa tu shovel</i> = use your shovel · <i>Baja</i> = go down.',
          img=[('ban-route','Carlin depot → first hole (Ghostlands)')], stop={'area':'Ghostlands'}),
     dict(t='Walk south and <b>climb up with the Rope</b>, then go south to the black box and <b>go down</b>. Then south again, go down once more at the marked spot.',
          img=[('ban-cave1','“Baja” — go down at the circle'),('ban-cave2','Next hole — circled in yellow')]),
     dict(t='Study the <b>info map</b>: you must pull <b>two levers (1 and 2)</b> to remove the <b>Magic Walls</b> (cyan circle). Any order — but they are timed.',
          img=[('ban-info','Info map: lever 1, lever 2 and the Magic Walls')], risk='time',
          rt='The walls come back after a short time. Do both levers quickly, then go straight to the wall spot.'),
     dict(t='<b>Lever 1:</b> go down at spot “1”, then to the marked place and down again. Down at the yellow square, climb <b>up</b>, walk to the centre where there are stairs, go <b>down</b> and pull the lever.'),
     dict(t='<b>Lever 2:</b> go down at spot “2”, then down again at the yellow-circled place. A <b>Giant Spider</b> is there: kill it, walk <b>east</b> and pull the lever.'),
     dict(t='Take the hole next to you down, go <b>west</b> and <b>up</b>, then return to the “Magic Walls” spot on the info map: the wall is gone, pass and <b>go down at the yellow arrow</b>.', miss=True),
     dict(t='Go <b>north</b>: there is a body — open it (it belongs to the White Raven Monastery Quest, skip if done). Walk to the marked spot and go down (pull the lever near you).', miss=True),
     dict(t='Walk <b>south</b>, pass the <b>teleport</b> and <b>keep walking south</b>. Do not use the portal again.',
          risk='warn', rt='Stepping back into the portal returns you to the beginning: you would have to pull the levers again.'),
     dict(t='From where you stand, walk <b>27 steps south</b> and <b>use the Pick</b>: a hole appears — go down.', miss=True),
   ]),
   dict(id='b2', title='Part 2 · The seals (each one breaks by walking through the blue flame)', steps=[
     dict(t='<b>First seal:</b> go to the blue spot and pass the flame — “Questlog updated”. Take the nearby portal, go to the yellow square and <b>up</b>; then south and <b>up</b> again.', miss=True),
     dict(t='<b>Seal #2 (levers):</b> go down twice and follow the route to the seal. Set the levers <b>exactly as the wiki picture shows</b> (picture missing in the PDF), then pass the flame and come back through the portal.', miss=True, risk='warn',
          rt='The lever layout is only in the wiki image, which did not load in your PDF — re-save the page with the images visible before attempting this seal.'),
     dict(t='Follow the route and go down: a few <b>Banshees</b> here. Go to the marked spot, down, then up.', miss=True),
     dict(t='<b>Seal #3 (tiles):</b> upstairs <b>step on the marked tiles</b> and pass the flame to break the seal.', miss=True),
     dict(t='Go out, take the stairs down, walk north-east and up; a little south and down; then east and up.', miss=True),
     dict(t='<b>Blood seal:</b> many <b>Ghosts</b> and <b>Demon Skeletons</b>. Go north to the marked spot, <b>pour your Vial of Blood</b> on the yellow tile and pass the blue flame.', miss=True, risk='fight',
          rt='Heavy fight. The Vial of Blood is consumed — don\'t die with it in the backpack.'),
     dict(t='<b>Warlock seal + 5 levers:</b> go north up the stairs, to the marked spot and down; then down the stairs to the west. When you step on the marked spot <b>2 Warlocks appear at once</b> — kill them. Go south: a trapped <b>Demon</b> and <b>5 levers</b>. Pull them in <b>ascending order 1 → 5</b>, then pass the blue flame.', miss=True),
     dict(t='Return to the stairs you came by and go down at the marked spot. Then north-west (<b>2 Giant Spiders</b>): use the <b>Pick</b> at the marked spot, go down, then west and up.', miss=True),
     dict(t='Go to the marked spot, use the <b>Pick</b>, go down (<b>lots of Demon Skeletons</b>) and walk north to the <b>two white squares</b>.', miss=True),
     dict(t='<b>Pearl seal:</b> place the <b>Black and White Pearl</b> as the wiki picture shows, take one of the nearby portals, then <b>walk north and pass the blue flame</b>.', miss=True),
     dict(t='Go south and <b>climb up with the Rope</b> at the marked spot, then follow the route.', miss=True),
     dict(t='<b>Get ready</b>: the next descent faces you with <b>4 Banshees + other creatures in one wave</b>. Kill the whole respawn.', risk='fight',
          rt='Big wave at once — go down only with full health/mana and an exit plan.'),
   ]),
   dict(id='b3', title='Part 3 · The Queen and her kiss', steps=[
     dict(t='Talk to <b>The Queen of the Banshees</b>. She asks about the seals one by one — answer <code>yes</code> every time. Order she confirms: Sacrifice · Hidden · Plague · Demonrage · True Path · Logic.',
          say=['hi','seventh seal','yes','yes','yes','yes','yes','yes','kiss','yes'], who=['The Queen of the Banshees']),
     dict(t='The kiss <b>teleports you automatically</b> to the place where you see your own dead body. From there go <b>up</b>, <b>north</b> and <b>down</b>; then north and <b>up</b> to the marked spot.', miss=True),
   ]),
   dict(id='b4', title='Part 4 · Isle of the Kings', steps=[
     dict(t='Upstairs you find <b>Dalbrect</b>, who ferries you to the Isle of the Kings (10 gp).', say=['hi','passage','yes'], who=['Dalbrect'], stop={'npc':'Dalbrect'}),
     dict(t='Go down and walk to the marked spot; cross the door and go down. Below: south, take the stairs down, then north and <b>go down as many times as you can</b>.', miss=True, stop={'area':'Isle of the Kings'}),
     dict(t='Walk to the marked spot and use the <b>Pick</b>; then to the yellow square and go down following the route. <b>4 Banshees + other creatures</b> come in one wave again: kill everything.', miss=True, risk='fight',
          rt='Same big wave as before. Careful with depth: the TibiaWiki 7.4 reference in this repo warns that entering the 3rd floor of the Isle of the Kings costs money, while this wiki says “go down as many times as you can” (see the inconsistencies list).'),
     dict(t='Pass the doors on your left and go to the marked spot — <b>this is the last descent</b>.', miss=True, risk='noreturn',
          rt='⛔ NO WAY BACK UP. Only go down if you can kill everything inside: 6 Banshees, 2 Dragon Lords, 2 Giant Spiders.'),
   ]),
   dict(id='b5', title='Part 5 · The final room and the rewards', steps=[
     dict(t='Inside: <b>6 Banshees, 2 Dragon Lords, 2 Giant Spiders</b>. Rewards are in the chests: <b>1 in every corner + 2 in the south near the portals</b>.', risk='loot',
          rt='🎒 Take ALL the loot before leaving by the portal: once you exit you cannot come back and you lose what you did not take. Make sure you have free capacity before going down.'),
   ]),
  ]))

# --------------------------------------------------------------------------- APE CITY
QUESTS.append(dict(
  id='ape', emoji='🦍', title='The Ape City Quest', short='Ape City',
  src='Tibialatin Wiki · last edit 26 Feb 2016',
  meta=[('Main NPC','<b>Hairycles</b> (Banuta). You report back to him 8+ times.'),
        ('Level','8 on the wiki, recommended 130+. TibiaWiki 7.6 reference in this repo: required 0, premium yes'),
        ('Where','Port Hope · Banuta · Carlin · Chor · Ankrahmun (Shadow Tomb) · Thais/Fibula · Forbidden Land'),
        ('Reward','Shaman Outfit, the three Monkey Statues, permission for the Forbidden Land and Deeper Banuta. Tibia Latina says bananas+statues for 65 gp; the Rivalia directory shows Hairycles selling Banana at 2 gp.')],
  bring=['Shovel','Rope','Crowbar','Cough Syrup','Hydra Egg','Dwarven Ring','Key 3940 (Wooden Key)'],
  needs_npcs=['Hairycles','Padreia','Dermot','The Blind Prophet'],
  needs_items=[('Whisper Moss',['Whisper Moss']),('Cough Syrup',['flask of cough syrup','Cough Syrup']),
               ('Hydra Egg',['Hydra Egg']),('Crowbar',['Crowbar']),('Dwarven Ring',['Dwarven Ring']),
               ('Snake Destroyer',['Snake Destroyer']),('Witches\' Cap',['Witches Cap Mushroom','Witches\' Cap']),
               ('Key 3940 = Wooden Key',['Wooden Key']),('Shovel',['Shovel']),('Rope',['Rope'])],
  danger=[
   ('time','Mission 9 · 7 timed levers','The 7 levers that open the secret door switch themselves off after a few minutes. Plan the loop on the map first and pull them back to back.'),
   ('warn','Mission 9 · 4 vases','Break all 4 vases (physical weapon: sword/mace) and run to the blue square: the portal to the depths of Banuta. Bring the <b>Dwarven Ring</b> and runes — the room is full of monsters.'),
   ('fight','Mission 8 · strong monsters, go alone','The route to the Giant Ape\'s hair crosses strong monsters; the wiki says be sure you can face them alone. Do not disturb Bong.'),
   ('warn','Mission 7 · casks respawn','Only 3 of the 7 casks must be broken. In a group, wait for the casks to respawn so everyone completes.'),
   ('warn','Prepare in advance','Mission 5 (Hydra Egg), 2 (Cough Syrup) and 6 (Key 3940) need items you must buy or farm before leaving.'),
  ],
  doubts=[
   'Hairycles\' greeting changes after mission 6 (“Be greeted, friend of the ape people…”) — normal, not a bug.',
   'Price: Tibia Latina says 65 gp for statues/bananas; Rivalia\'s NPC data lists Hairycles selling Banana at 2 gp (same as TibiaWiki vanilla). Trust Rivalia\'s number.',
   'Fibula: the wiki says to buy <b>Key 3940</b> from Dermot. Rivalia\'s directory has Dermot selling a <b>Wooden Key for 2,000 gp</b> (TibiaWiki: Key 3940 costs 2,000 gp at Dermot) and his pin lands on the Fibula island village on the map — even though the directory files him under “Rookgaard”.',
  ],
  parts=[
   dict(id='a0', title='Find Hairycles', steps=[
     dict(t='From the <b>Port Hope depot</b> follow the black route to the circled spot in Banuta. There are stairs: go up and you meet <b>Hairycles</b> on the upper floor of the tower. Learn this path well — you come back at least 8 times. Every mission starts with the same opening.',
          img=[('ape-hairycles','Port Hope depot → Hairycles\' tower')], say=['hi','mission','yes'], who=['Hairycles'], stop={'npc':'Hairycles'}),
   ]),
   dict(id='a1', title='Mission 1 · Whisper Moss', steps=[
     dict(t='Hairycles needs <b>whisper moss</b> for a cure. The dworcs hoard it in their underground lair, <b>east part of the upper level</b>, south of Port Hope.', say=['hi','mission','yes','yes']),
     dict(t='Go to the <b>southern hemisphere of Port Hope</b> and follow the yellow route to the circled spot.', img=[('ape-dworc-route','Route to the dworc cave')]),
     dict(t='The primitives have <b>hundreds of traps</b>. Go down the <b>hidden hole</b> at the marked spot, and with a <b>melee weapon</b> break the walls of the cages you get trapped in, then walk to the marked place.', img=[('ape-dworc-cage','Cave map: marked spot (yellow circle)')]),
     dict(t='There is a <b>door with a red knob</b>: open it and take the <b>Whisper Moss</b> (cyan box = the room).', img=[('ape-dworc-door','The red-knob door and the moss')]),
     dict(t='Report to Hairycles, then ask for the next mission.', say=['hi','mission','yes','mission'], who=['Hairycles']),
   ]),
   dict(id='a2', title='Mission 2 · The Cure', steps=[
     dict(t='You need <b>cough syrup</b> (human healers have it). Sail to <b>Carlin</b> and find the NPC that sells druid spells: <b>Padreia</b> (50 gp).',
          img=[('ape-padreia','Carlin: route to Padreia')], say=['hi','cough syrup','yes'], who=['Padreia'], stop={'npc':'Padreia'}),
     dict(t='Back to Hairycles to hand it over, then ask for the next mission.', say=['hi','mission','yes','mission'], who=['Hairycles']),
   ]),
   dict(id='a3', title='Mission 3 · Lizard Parchment', steps=[
     dict(t='Hairycles wants the <b>lizard magician\'s paper</b> in his hut in <b>Chor</b> (south-east of the jungle). Leave the tower and follow the route.', say=['mission','yes'],
          img=[('ape-chor-route','Route: Hairycles\' tower → Chor')]),
     dict(t='Lots of <b>Lizards</b> in Chor. At the marked spot go through the <b>red-knob door</b> and open the box for the parchment.', img=[('ape-chor-door','The hut and the box (cyan)')], risk='fight',
          rt='Many lizards at once; area runes help. A Stealth Ring/Invisible makes it much easier.'),
     dict(t='Return to Hairycles.', say=['hi','mission','yes'], who=['Hairycles']),
   ]),
   dict(id='a4', title='Mission 4 · Parchment Decyphering', steps=[
     dict(t='The scroll can\'t be read: you must read the signs in a hidden <b>tomb in the desert</b>. Sail to <b>Ankrahmun</b> and follow the black route to the <b>Shadow Tomb</b>.', say=['mission','yes'], miss=True),
     dict(t='Use the <b>Shovel</b> to open the secret hole — reference: <b>3 tiles east of the palm tree</b>.', miss=True),
     dict(t='Go <b>down 6 floors</b> to the sacrificial altar: you enter another dimension. Follow the route to the yellow spot.', img=[('ape-dimension','Other dimension: route to the yellow circle')]),
     dict(t='There are stones: <b>stand between the two red stones</b> to decipher the scroll. Then report to Hairycles (he reads your mind).', img=[('ape-stones','Stand between the stones')], say=['hi','mission','yes']),
   ]),
   dict(id='a5', title='Mission 5 · Hydra Egg', steps=[
     dict(t='You need a <b>Hydra Egg</b>: kill Hydras (lair next to a small lake south-east of Banuta), do the Hydra Egg Quest, or buy it from another player. Bring it to Hairycles.', say=['mission','yes','hi','mission','yes','mission'], who=['Hairycles']),
   ]),
   dict(id='a6', title='Mission 6 · Witches\' Cap Spot', steps=[
     dict(t='Go to <b>Thais</b>, follow the route to the tunnel that leads to <b>Fibula</b>, walk the passage to the town, then follow the marked path.', say=['mission','yes'], img=[('ape-fibula','Thais → tunnel to Fibula')]),
     dict(t='At the marked spot there is a <b>well</b> to descend. First buy <b>Key 3940</b> from <b>Dermot</b> (Rivalia directory: a <i>Wooden Key</i> for 2,000 gp).', who=['Dermot'], stop={'npc':'Dermot'}, miss=True),
     dict(t='Go down and follow the route to the marked box (the key may be needed here), go south and take one of the two stairs down.', miss=True),
     dict(t='Several <b>Bonelords</b> below: kill them and go south. Open the <b>red-knob door</b>, check the chest and take the <b>Witches\' Cap</b>.', miss=True, risk='fight', rt='Several Bonelords down here.'),
     dict(t='Report to Hairycles. After this mission his greeting changes (“Be greeted, friend of the ape people…”) — normal.', say=['hi','mission','yes'], who=['Hairycles']),
   ]),
   dict(id='a7', title='Mission 7 · Destroying Casks with the Crowbar', steps=[
     dict(t='Break <b>3 casks</b> with the <b>Crowbar</b> in the lizard temple under the city. From the tower go down the stairs, then the stairs <b>exactly in the centre</b> of the tower. Below are monkeys — kill them and follow the black route.', say=['hi','mission','yes'], miss=True),
     dict(t='Go down again and follow the route (kill everything) to the yellow area. <b>Behind the doors are 7 casks: break 3.</b>', miss=True, risk='warn',
          rt='In a group, wait for the casks to respawn so that everyone can finish.'),
     dict(t='Report to Hairycles.', say=['hi','mission'], who=['Hairycles']),
   ]),
   dict(id='a8', title='Mission 8 · Looking for a hair of the holy ape', steps=[
     dict(t='Hairycles sends you to the <b>Forbidden Land</b> (home of <b>Bong</b>, the giant holy ape — don\'t annoy him). From the tower follow the route to the cave in the mountains east of the north-east jungle: <b>The Blind Prophet</b> is there.', say=['mission','yes'], who=['The Blind Prophet'], stop={'npc':'The Blind Prophet'}, miss=True),
     dict(t='Tell him Hairycles sent you.', say=['hi','transport','yes'], who=['The Blind Prophet']),
     dict(t='Go down the stairs and follow the route. Strong monsters on the way — be sure you can handle them alone. You will find <b>two big footprints</b>: check the <b>first one, on your left</b>, to get the hair.', img=[('ape-hair','Footprints — the hair is in the left one')], risk='fight',
          rt='Strong monsters; the wiki says go alone only if you are sure you can handle them.'),
     dict(t='Report to Hairycles.', say=['hi','mission','yes'], who=['Hairycles']),
   ]),
   dict(id='a9', title='Mission 9 · The Deepest Catacombs', steps=[
     dict(t='Hairycles gives you the <b>Snake Destroyer</b> (hammer, 66 oz). Go down where the map shows, follow the route and down again.', say=['mission','yes'],
          img=[('ape-m9-a','Banuta: where to go down'),('ape-m9-b','Route and descent')]),
     dict(t='Walk to the marked spot and <b>step through the portal</b>. Bring the <b>Dwarven Ring</b> (one per person) and runes.', img=[('ape-m9-c','Route to the portal')]),
     dict(t='<b>Phase 1 — 4 vases.</b> Start at the black circle; each yellow circle holds a vase. Break all four (wiki: in the map order) with a physical weapon (sword/mace; the TibiaWiki reference adds that the Snake Destroyer cannot break them). Then <b>run to the blue square</b>: the portal to the depths of Banuta.',
          img=[('ape-vases','Vases (yellow) · start (black) · exit portal (blue)')], risk='warn', rt='Monsters keep coming while you break vases — arrive with the Dwarven Ring on and runes ready.'),
     dict(t='<b>Phase 2 — 7 levers.</b> You arrive at the black spot (a Serpent Spawn first, then Medusas, Hydras and more Serpent Spawns). Pull the <b>7 levers</b> (black-and-yellow circles) to open the <b>secret door</b> (“Entrada” on the map).',
          img=[('ape-levers','Levers (circles) and the secret door “Entrada”')], risk='time',
          rt='⏱ The levers switch off again after a few minutes. Make sure you can pull all 7 in time — plan the route before you start.'),
     dict(t='When the 7th lever is pulled the secret door opens.', img=[('ape-door','Wiki screenshot at the secret door')]),
     dict(t='<b>Phase 3 — the statue.</b> Go through the door, walk <b>north</b>: there is a <b>serpent statue</b>. Use the <b>Snake Destroyer</b> on it.', img=[('ape-statue','The serpent statue (circled)'),('ape-statue2','After using the hammer')]),
     dict(t='Go back to Hairycles through the entrance portal and report. For the reward ask for the outfit: you get the <b>Shaman Outfit</b> and can buy the 3 Monkey Statues.', say=['hi','mission','outfit','yes'], who=['Hairycles']),
   ]),
  ]))

# --------------------------------------------------------------------------- EXPLORER SOCIETY
QUESTS.append(dict(
  id='exp', emoji='🧭', title='The Explorer Society Quest', short='Explorer Society',
  src='Tibialatin Wiki · last edit 26 Feb 2016',
  meta=[('Level','8 on the wiki, recommended 90+'),
        ('Bases','Mortimer (Northport) · Angus (Port Hope) · Berenice (Liberty Bay) · Lurik (Svargrond)'),
        ('Ranks','Novice → Journeyman → Relic Hunter → Explorer (+ extra missions)'),
        ('Reward','Ice Pick, Spectral Stone, 6 Orichalcum Pearls, Crown Backpack, Atlas / Helmet of the Deep purchases, astral portals Port Hope↔Northport and Liberty Bay↔Svargrond, trips to Calassa and the Frozen Trench')],
  bring=['Rope','Shovel','Pick','Levitate','Key 3802','Key 3012','Ice Islands Quest up to “Formorgar Mines 3”','Time Ring (Ice Delivery)'],
  needs_npcs=['Angus','Mortimer','Uzgod','Lurik','Berenice','Captain Max','Buddel'],
  needs_items=[('Dwarven Pickaxe',['Dwarven Pickaxe']),('Family Brooch',['Family Brooch']),('Ice Pick',['Ice Pick']),
               ('Butterfly Conservation Kit',['Butterfly Conservation Kit']),('Botanist\'s Container',['Botanist\'s Container']),
               ('Funeral Urn',['Funeral Urn']),('Wrinkled Parchment',['Wrinkled Parchment']),('Orc Powder',['Orc Powder']),
               ('Sheet of tracing paper',['Sheet of tracing paper','tracing paper']),('Ectoplasm Container',['Ectoplasm Container']),
               ('Spectral Dress',['Spectral Dress']),('Spectral Stone',['Spectral Stone']),('Orichalcum Pearl',['Orichalcum Pearl']),
               ('Helmet of the Deep',['Helmet of the Deep']),('Damaged Logbook',['Damaged Logbook']),
               ('Scale from a Frozen Dragon',['Scale from a Frozen Dragon']),('Resonance Crystal',['Resonance Crystal']),
               ('Skull of Ratha',['Skull of Ratha']),('Giant Smith Hammer',['Giant Smith Hammer']),('Time Ring',['Time Ring']),
               ('Crown Backpack',['Crown Backpack']),('Atlas',['Atlas']),('Explorer Brooch',['Explorer Brooch'])],
  danger=[
   ('warn','Contradiction: Key 3802','The wiki lists Key 3802 as a required item “from the Emperor\'s Cookie Quest” AND tells you to take the Key 3802 from a chest in the Dwacatra prison (Uzgod\'s brooch). Unclear which is right — check in game.'),
   ('warn','Contradiction: Island of Dragons reward','Wiki text says 50 platinum, the NPC dialogue says 5,000 gp.'),
   ('warn','Contradiction: Elven Poetry location','The wiki text says the book is in <b>Hellgate</b>; Angus\' dialogue says <b>Ab\'Dendriel</b>.'),
   ('time','Ice Delivery melts in 10 minutes','The ice melts 10 min after you take it. Go straight back to the NPC (a Time Ring helps). If it melts, ask the NPC again and retry.'),
   ('warn','Svargrond / Liberty Bay parts','Lurik, Berenice, Captain Max and Buddel are NOT in the Rivalia NPC directory (Angus, Mortimer and Uzgod are). Those missions may not exist on Rivalia.'),
  ],
  doubts=[
   'Rivalia\'s item library has Explorer-Society items (Butterfly Conservation Kit incl. a yellow butterfly that the wiki doesn\'t mention, Damaged Logbook, Explorer Brooch…), so the society probably exists in some form — but its missions, NPC lines and rewards on Rivalia are unverified.',
   'The wiki pages for most missions were last edited in 2016; keywords may have changed. If an NPC does not answer, check the NPC directory/in game.',
   'Several photos (Northport/Port Hope maps, Kazordoon, Dwacatra, Folda, butterflies, plants, urn, powder, poetry) are in the guide; the PDF lost the rest (see the 📷 markers).',
  ],
  parts=[
   dict(id='e0', title='0 · Joining the Society', steps=[
     dict(t='Go to <b>Angus</b> (Port Hope) or <b>Mortimer</b> (Northport). Either works.', img=[('exp-northport','Northport — Mortimer'),('exp-porthope','Port Hope — Angus')], who=['Angus','Mortimer'], stop={'npc':'Angus'}),
     dict(t='Ask to join. Your first task is a <b>Dwarven Pickaxe</b> (you can buy one on the Market to save time).', say=['hi','join','yes','yes']),
     dict(t='<b>Uzgod</b> (Kazordoon, below the depot) will trade the pickaxe for his stolen <b>Family Brooch</b>, which sits in the <b>Dwacatra</b> prison.', say=['hi','pickaxe','yes','yes'], who=['Uzgod'], stop={'npc':'Uzgod'}, img=[('exp-kaz','Kazordoon — Uzgod (arrow)')]),
     dict(t='<b>Three keys</b> open the prison (all near the throne room): <b>Key 3800</b> at the end of the secret corridor; <b>Key 3801</b> in a closed room near it (open with 3800, take it from the chest).', img=[('exp-keys','Dwacatra: Keys 3800 and 3801')], risk='warn', rt='Contradiction on the wiki about Key 3802 — see the warnings at the top.'),
     dict(t='<b>Key 3802</b>: room on the floor below. Open the door with 3801, go down 3 floors and north-west: a bed with a chest nearby — open the door with the key and take 3802 from the chest.', img=[('exp-key3802','Where Key 3802 is')]),
     dict(t='The prison entrance is near the entrance of Kazordoon. Mobs: Orcs, Orc Spearmen, Minotaurs/Archers, Dwarves/Soldiers/Guards (sometimes Minotaur Mage, Orc Berserker). <b>Use the Shovel on a hole</b>, go down: <b>2 Dwarf Soldiers + 2 Dwarf Guards</b>; pass the door and take the <b>Family Brooch</b>.', img=[('exp-hole','Route to the hole'),('exp-brooch','Brooch room')], risk='fight', rt='Dwacatra is crowded with orcs, minotaurs and dwarves.'),
     dict(t='Return the brooch to Uzgod (you get the pickaxe), then report to Angus: you are a member.', say=['hi','brooch','yes','yes','(then, to Angus)','hi','pickaxe','yes'], who=['Uzgod','Angus']),
   ]),
   dict(id='e1', title='1 · Novice (3 missions, any order)', steps=[
     dict(t='<b>Ice Delivery.</b> Get an Ice Pick and use it on an ice block in the caves under <b>Folda</b> (Ice Islands). The ice melts in 10 min — hurry back.', say=['ice delivery','yes'], risk='time', rt='⏱ The ice melts 10 minutes after you take it. A Time Ring is recommended. If it melts, speak to the NPC again and retry.',
          img=[('exp-folda1','Folda: start → destination'),('exp-folda2','Folda caves'),('exp-folda3','Ice block')], who=['Angus'], stop={'area':'Folda'}),
     dict(t='Deliver it.', say=['ice delivery','yes']),
     dict(t='<b>Butterfly Hunt</b> (3 butterflies, one at a time). You get a <b>Butterfly Conservation Kit</b> — use it on the <i>fresh</i> corpse, deliver, then ask for the next. Order: purple, blue, red. Lost kit: say <code>preparation kit</code> to the Explorer NPCs.', say=['butterfly hunt','yes']),
     dict(t='<b>Purple</b> butterfly: the garden of Cormaya (use Levitate / parcels).', img=[('exp-bf1','Cormaya garden spot'),('exp-bf1b','Purple butterfly')]),
     dict(t='<b>Blue</b> butterfly: also in the Cormaya garden.', img=[('exp-bf2','Blue butterfly')]),
     dict(t='<b>Red</b> butterfly: the hardest one — Tiquanda jungle and Yalahar. (All butterflies exist in Yalahar but you need The Way to Yalahar Quest to enter.)', img=[('exp-bf3','Red butterfly spot')]),
     dict(t='<b>Plant Collection</b> (3 plants, in order) with a <b>Botanist\'s Container</b>: 1) <b>Jungle Bells Plant</b> (Tiquanda), 2) <b>Witches Cauldron Plant</b>, 3) <b>Giant Jungle Rose</b>.', say=['plant collection','yes'], miss=True, img=[('exp-rose','Giant Jungle Rose')]),
   ]),
   dict(id='e2', title='2 · Journeyman (3 missions)', steps=[
     dict(t='<b>Lizard Urn</b>: the <b>Funeral Urn</b> under the new temple in <b>Chor</b> (south-east of Tiquanda). Lots of lizards: area runes + Stealth Ring/Invisible. Go down the stairs, north, door with the urn.', say=['lizard urn','yes'], risk='fight', rt='Many lizards — bring area attacks or invisibility.', img=[('exp-urn1','Route to Chor'),('exp-urn2','The urn door')]),
     dict(t='<b>Bonelord Secret</b>: <b>Wrinkled Parchment</b> in the <b>Dark Pyramid</b> (north-east of Darashia). Minotaurs of every kind. Go down one floor and follow the maps to the sealed door.', say=['bonelord secrets','yes'], miss=True, stop={'area':'Dark Pyramid'}),
     dict(t='<b>Orc Powder</b>: <b>Uldereks Rock</b> (Orc Fortress), black circle on the map. Climb every ramp to the top floor, pass the door and take the powder.', say=['orc powder','yes'], img=[('exp-orc1','Uldereks Rock — black circle'),('exp-orc2','The door and the powder')]),
   ]),
   dict(id='e3', title='3 · Relic Hunter (3 missions)', steps=[
     dict(t='<b>Elven Poetry</b>: book <b>“Songs of the Forest”</b>. You need <b>Key 3012</b>, then follow the maps to the door with the book. Deliver with <code>elven book</code>.', say=['elven poetry','yes'], risk='warn',
          rt='Contradiction: wiki text says Hellgate; Angus says Ab\'Dendriel.', img=[('exp-poet1','Hellgate cave route 1'),('exp-poet2','Route 2'),('exp-poet3','Route 3'),('exp-poet4','The book door')], stop={'area':'Hellgate'}),
     dict(t='<b>Memory Stone</b>: ruins north-west of <b>Edron</b> (road to the Demons). Demon Skeletons, Wild Warriors, Priestesses, Bonelords. Down the stairs, pass the door, take the stone.', say=['memory stone','yes'], miss=True),
     dict(t='<b>Rune Writings</b>: you get tracing paper. Go under <b>Banuta</b>, down at the black circle, follow the maps to a pillar. Use the paper in front of the <b>atypical structure</b>.', say=['rune writings','yes'], miss=True),
   ]),
   dict(id='e4', title='4 · Explorer', steps=[
     dict(t='<b>Ectoplasm</b>: you get an <b>Ectoplasm Container</b>; kill a <b>Ghost</b> and use it on the fresh corpse.', say=['mission','yes','yes']),
     dict(t='<b>Spectral Dress</b>: go to the <b>Queen of the Banshees</b> (Ghostlands) — the route is the other quest in this guide. Ask her; the dress is in a box in the room directly south of her. (Wiki says to hand it in to Mortimer.)', say=['hi','spectral dress'], who=['The Queen of the Banshees','Mortimer'], risk='warn', rt='Requires reaching the Queen of the Banshees — see the Banshee quest (point of no return rules apply).'),
     dict(t='<b>Spectral Stone</b>: ask Angus; he sends you to Northport for the research reports. Use the stone on the upper floor of the base you are in, then on “the tile” in the other base.', who=['Angus','Mortimer']),
     dict(t='<b>Astral Portals</b>: with an <b>Orichalcum Pearl</b> in your backpack you can travel Port Hope ↔ Northport.', say=['mission']),
     dict(t='<b>The Island of Dragons</b> (Svargrond): needs Ice Islands up to Formorgar Mines 3. <b>Lurik</b> sends you to <b>Okolnir</b> with <b>Buddel</b>; use the Pick on a tile, go down, kill the Frost Dragons and click the frozen Dragon Lord for the <b>Scale from a Frozen Dragon</b>.', say=['hi','mission','yes'], who=['Lurik','Buddel'], risk='warn', rt='Reward contradiction: 5,000 gp (NPC text) vs 50 platinum (wiki text).', miss=True),
     dict(t='<b>The Ice Music</b>: Lurik gives a <b>Resonance Crystal</b>; use it on the stalagmites in the cave north of <b>Krimhorn</b>. Reward: astral portal Liberty Bay ↔ Svargrond.', who=['Lurik'], miss=True),
   ]),
   dict(id='e5', title='5 · Extra missions', steps=[
     dict(t='<b>The Undersea Kingdom</b> (Calassa): rank Relic Hunter, a Pick and <b>5,000 gp</b> deposit for the <b>Helmet of the Deep</b>. <b>Berenice</b> (Liberty Bay): <code>mission → calassa → yes</code>. <b>Captain Max</b> takes you; never take the helmet off underwater. Pick on the wooden hatch of the wreck, kill the Quara and take the <b>Damaged Logbook</b> behind the door.', who=['Berenice','Captain Max'], miss=True),
     dict(t='<b>The Frozen Trench</b>: needs the Undersea Kingdom + Ice Islands up to Formorgar Mines 3, parcels or Levitate and the Helmet of the Deep. <b>Lurik</b>, then <b>Buddel</b> to <b>Tyrsung</b>; ship of the Venorean hunters, swim with the helmet on; Levitate down and go north-west to the frozen explorer. Reward: achievement <b>Sea Scout</b>.', who=['Lurik','Buddel'], miss=True),
     dict(t='<b>The Skull of Ratha</b> (works for free accounts): Green Claw Swamp → <b>Amazon Camp</b> (north of Venore). Up the stairs: 2 Witches and 2 chests — one holds the <b>White Pearl</b> and <b>Skull of Ratha</b>. Deliver to Mortimer for 250 gp.', say=['skull of ratha','yes'], who=['Mortimer'], stop={'area':'Green Claw Swamp'}, miss=True),
     dict(t='<b>The Giant Smith Hammer</b> (free accounts too): cyclops/minotaur camp at the <b>Plains of Havoc</b>. Go down and kill the monsters, south: 3 chests, one has the hammer. Deliver to Angus/Mortimer for 250 gp.', say=['giant smith hammer','yes'], who=['Angus','Mortimer'], miss=True),
   ]),
  ]))
