# Secret Spawn - 30 Dec 2026 content (Wednesday)
# Panel note: code or FREE in the first frame; reward in the first sentence; popular games + calendar; outro asks for codes that don't work.
# short1 codes (3 games), short2 Fish It New Year code (guides say Dec 31, not official), short3 Blox Fruits codes + free fruit.
# Sources (checked 29 Dec 2026; sites were not fetchable from this machine, so web search snippets were used; no code was tried in game):
#  Kizuna LATECHRISTMAS (120 Rerolls): kizunahigh.com/codes, destructoid, progameguides (Dec 28), supercheats.
#    MERRYCHRISTMAS/RIPMYWIFI: official page says expired -> not used.
#  Shinobi Origins 100KMEMBERS (100 Spins, 10K Candy Canes, 15 min 2x Luck + 2x Drops): dexerto (Dec 28), destructoid, timesaver, mrguider, progameguides.
#    700KVISITS (50 Spins, 30 min 2x Luck, 1 h 2x Drops, Kuromu Chakra, 15K Candy Canes; posted Dec 28): destructoid, progameguides, fan wiki.
#    Tutorial + Anime Core Studio group needed (dexerto).
#  Parasitized GRIPMAS (100 Rerolls, 100 Trait Rolls, 300 Cookies; ends Dec 31 11:59 PM ET = mrguider only), LATECHRISTMAS (50/25/200 Cookies),
#    HAPPYLATEBDAYCAM (50/25/50K Yen): destructoid, progameguides (Dec 28); GRIPMAS also bloxarchive, mrguider.
#  Fish It: NEWYEARS27 (2027 Firework Crown halo, redeemable from Dec 31): ofzenandcomputing, rosenberryrooms, two code blogs -> "guides say".
#    CHRISTMAS26 (Candy Cane Halo): gamingroute, pockettactics, robloxtools, outputlag. Level 10 (players report 11). Event ends Jan 9, 9 PM ET.
#  Blox Fruits: free fruit every 4 h from Dec 30 05:00 UTC = 12 AM ET until Jan 4 12 AM ET; gacha until Jan 15: gamingroute, ofzenandcomputing,
#    rosenberryrooms, timesaver, allthings.how. Codes EASTEREXP (20 min 2x EXP), KITT_RESET (stat reset): dexerto, destructoid, G2A, timesaver, games.gg.
#    UPD16/XMASEXP/XMASRESET: old codes, status disagrees -> not used.
#  Steal An Egg biome: listing moved Jan 1 -> Jan 2 10 AM ET on Dec 27 (gamertagmythras, outputlag, timesaver); stealanegg.net still shows Jan 1.
#  2027 avatar items: roblox.com catalog (Party Capybara: select retailers Jan 2027; Sparkler Headband: Amazon Robux gift card code from Jan 4 12 PM PST),
#    Rolimon's X, Roblox Fandom gift card timeline, vgtimes.
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("120 FREE", "yellow"), ("REROLLS", "white")], "tag": "3 GAMES, 3 CODES", "code": "LATECHRISTMAS",
  "scenes": [
   {"type": "intro", "bg": "maroon", "acc": "yellow",
    "vo": "*One* code, a *hundred twenty* free rerolls! And *two* more games are giving stuff away."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "KIZUNA", "icon": "dice", "badge": "NEW",
    "title": "120 FREE REROLLS", "code": "LATECHRISTMAS",
    "vo": "In *Kizuna*, type *late Christmas*, one word. That's your *hundred twenty* rerolls."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "orange", "game": "SHINOBI ORIGINS", "icon": "scroll", "badge": "FREE",
    "title": "100 SPINS + 2X LUCK", "code": "100KMEMBERS",
    "vo": "*Shinobi Origins*. *One hundred K members* gives a *hundred* spins, plus *double* luck."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "PARASITIZED", "icon": "flask", "badge": "HURRY",
    "title": "100 MORE REROLLS", "code": "GRIPMAS",
    "vo": "And in *Parasitized*, type *gripmas* for a *hundred* rerolls. One guide says it dies on *New Year's Eve*."},
   {"type": "outro", "bg": "maroon", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "If a code *doesn't* work, *comment* which one. Now go *reroll*!"},
  ]},
 "short2": {
  "title_lines": [("FREE 2027", "yellow"), ("CROWN CODE?", "white")], "tag": "GUIDES SAY DEC 31", "code": "NEWYEARS27",
  "scenes": [
   {"type": "intro", "bg": "blue", "acc": "yellow",
    "vo": "Guides say this *free* twenty twenty seven *crown* code goes live December *thirty first*!"},
   {"type": "item", "n": 1, "bg": "purple", "acc": "yellow", "game": "FISH IT", "icon": "halo", "badge": "NOT OFFICIAL YET",
    "title": "2027 FIREWORK CROWN", "code": "NEWYEARS27",
    "vo": "It's for *Fish It*. *New Years twenty seven* is listed as a *firework crown* halo, but that's *not* official yet."},
   {"type": "item", "n": 2, "bg": "red", "acc": "orange", "game": "FISH IT", "icon": "gift", "badge": "LISTED NOW",
    "title": "CANDY CANE HALO", "code": "CHRISTMAS26",
    "vo": "Can't wait? *Christmas twenty six* is already listed as *active*, for a *candy cane* halo."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "green", "game": "HOW TO REDEEM", "icon": "fish", "badge": "LEVEL 10+",
    "title": "SHOP, THEN CODE BOX",
    "vo": "Open the *shop* and scroll to the *code box*. You need *level ten*, and some players say *eleven*."},
   {"type": "outro", "bg": "blue", "acc": "yellow", "q": [("CROWN OR", "white"), ("CANDY CANE?", "yellow")],
    "vo": "*Crown* or *candy cane*? And *comment* if a code doesn't work!"},
  ]},
 "short3": {
  "title_lines": [("FREE 2X EXP", "yellow"), ("BLOX FRUITS", "white")], "tag": "2 CODES + FREE FRUIT", "code": "EASTEREXP",
  "scenes": [
   {"type": "intro", "bg": "green", "acc": "yellow",
    "vo": "*Free* double EXP, a *free* stat reset, and a *free* fruit in *Blox Fruits*!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "BLOX FRUITS", "icon": "bolt", "badge": "20 MIN",
    "title": "2X EXP", "code": "EASTEREXP",
    "vo": "Type *Easter* EXP, one word. It's an *old* code, still listed as *active*, for *twenty* minutes of double EXP."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "pink", "game": "BLOX FRUITS", "icon": "gear", "badge": "FREE",
    "title": "STAT RESET", "code": "KITT_RESET",
    "vo": "Messed up your build? *Kitt*, underscore, *reset*. Your stats start *over*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "CHRISTMAS TREE", "icon": "fruit", "badge": "UNTIL JAN 4",
    "title": "FREE FRUIT EVERY 4 HOURS",
    "vo": "No code for this one. The big *Christmas tree* drops a fruit every *four* hours, until January *fourth*."},
   {"type": "outro", "bg": "green", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Code *not* working? *Comment* which one. And tell me which *fruit* you got!"},
  ]},
}

LONG = {
 "thumb": [("BIOME DELAYED?", "white"), ("+ 6 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("NEW BIOME DELAYED?", "white"), ("+ 6 NEW CODES", "yellow")], "tag": "DEC 30",
   "vo": "*Steal An Egg* players, check your calendar, because the new *biome* just moved! Plus, *Blox Fruits* cut its free fruit, and I've got *six* new codes for you. Here's today's Roblox news."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "pink", "game": "STEAL AN EGG", "icon": "egg", "badge": "NEW DATE",
   "title": "BIOME MOVES TO JAN 2",
   "bullets": ["LISTED BEFORE: JANUARY 1", "LISTED NOW: JAN 2, 10 AM ET", "CRYSTAL CAVE, NEW EGGS AND PETS", "NO TRADING DATE YET"],
   "vo": "Number *one*. The next *Steal An Egg* biome was listed for January *first*. Update trackers say the Roblox listing changed, and it's now January *second*, at *ten* AM Eastern. You're getting a cave full of glowing *crystals*, with new eggs and new *pets*. Some sites still show the *old* date, so check the event page before you set an alarm. And there's still *no* date for trading."},
  {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "BLOX FRUITS", "icon": "fruit", "badge": "CHANGED",
   "title": "FREE FRUIT SLOWS DOWN",
   "bullets": ["CHRISTMAS DAY: EVERY HOUR", "FROM DEC 30: EVERY 4 HOURS", "EVENT ENDS JAN 4, 12 AM ET", "WINTER GACHA OPEN UNTIL JAN 15"],
   "vo": "Number *two*. *Blox Fruits* is still giving away free fruit at the big *Christmas tree*, just not as often. It started at one every *hour*. As of December *thirtieth*, guides say it's one every *four* hours. The event closes January *fourth*, at *midnight* Eastern. The winter *gacha* stays open until the *fifteenth*, but the other candy shops close with the event. So spend your *candy*."},
  {"type": "item", "n": 3, "bg": "blue", "acc": "orange", "game": "2027 AVATAR ITEMS", "icon": "halo", "badge": "2027",
   "title": "NEW YEAR ITEMS",
   "bullets": ["GUIDES SAY: FISH IT CODE ON DEC 31", "NEWYEARS27: LISTED AS A CROWN", "GIFT CARD ITEMS: JANUARY", "THOSE ONES ARE NOT FREE"],
   "vo": "Number *three*. Twenty twenty seven items are coming. A *free* one could be in *Fish It*. Guides say the code *New Years twenty seven* starts working on December *thirty first*, for a *firework crown*, but that's *not* official yet. Roblox also uploaded *five* New Year items for your avatar, like a party *capybara*. But those come with *gift cards* in January, so they're *not* free."},
  {"type": "item", "n": 4, "bg": "violet", "acc": "yellow", "game": "SHINOBI ORIGINS", "icon": "scroll", "badge": "2 CODES",
   "title": "150 FREE SPINS", "code": "700KVISITS",
   "bullets": ["100KMEMBERS: 100 SPINS + 2X LUCK", "700KVISITS: 50 SPINS + 2X LUCK", "JOIN ANIME CORE STUDIO FIRST"],
   "vo": "Now, *codes*. Number *four*. *Shinobi Origins* has *two*, for a *hundred fifty* spins in total, plus *double* luck. Join the developer's Roblox *group* first."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "green", "game": "PARASITIZED", "icon": "flask", "badge": "3 CODES",
   "title": "200 FREE REROLLS", "code": "GRIPMAS",
   "bullets": ["GRIPMAS: 100 REROLLS + 300 COOKIES", "LATECHRISTMAS: 50 REROLLS", "HAPPYLATEBDAYCAM: 50 REROLLS"],
   "vo": "Number *five*. *Parasitized* has *three* codes, and together they give *two hundred* rerolls. Use *gripmas* first, because one guide says it ends on *New Year's Eve*."},
  {"type": "item", "n": 6, "bg": "red", "acc": "yellow", "game": "KIZUNA", "icon": "dice", "badge": "1 CODE",
   "title": "120 FREE REROLLS", "code": "LATECHRISTMAS",
   "bullets": ["LATECHRISTMAS: 120 REROLLS", "STUDENT MENU, THEN CODES"],
   "vo": "Number *six*. *Kizuna* uses the same word, *late Christmas*, but here it's worth a *hundred twenty* rerolls. Open the *student menu* and tap *codes*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "THIS WEEK",
   "rows": [("GIFTSPLOSION FINALE", "DEC 31, 12 PM ET"), ("FISH IT CROWN CODE", "GUIDES SAY DEC 31"),
            ("STEAL AN EGG BIOME", "JAN 2, 10 AM ET"), ("BLOX FRUITS XMAS ENDS", "JAN 4, 12 AM ET")],
   "vo": "Save these *dates*. Giftsplosion ends on the *thirty first*, and guides list the *Fish It* crown for that day too. *Steal An Egg* is January *second*, and Blox Fruits *Christmas* closes on the *fourth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("BEST ROBLOX GAME", "white"), ("OF 2026?", "yellow")],
   "vo": "What was your *best* Roblox game of *twenty twenty six*? Comment it, and tell me if a code *doesn't* work. *Subscribe* to *Secret Spawn*, and see you *tomorrow*."},
 ]}

CODES_DESC = ("Shinobi Origins: 100KMEMBERS (100 Spins, 10,000 Candy Canes, 15 min 2x Luck + 2x Drops), 700KVISITS (50 Spins, 30 min 2x Luck, 1 hour 2x Drops, 15,000 Candy Canes) - finish or skip the tutorial and join the Anime Core Studio group\n"
              "Parasitized: GRIPMAS (100 Rerolls, 100 Trait Rolls, 300 Cookies), LATECHRISTMAS (50 Rerolls, 25 Trait Rolls, 200 Cookies), HAPPYLATEBDAYCAM (50 Rerolls, 25 Trait Rolls, 50,000 Yen)\n"
              "Kizuna: LATECHRISTMAS (120 Rerolls)\n"
              "Not live yet - Fish It: NEWYEARS27 (guides say 2027 Firework Crown from December 31; no official confirmation found)")
_F = "\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n"
_C = "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work."

UPLOAD = {
 "short1": {"file": "SS_2026-12-30_1900_Short_120Rerolls", "schedule_ist": "2026-12-30 19:00",
            "title": "120 FREE Rerolls From 1 Code! 3 New Roblox Codes 🎲 #roblox #shorts",
            "description": "3 games, 3 codes:\nKizuna: LATECHRISTMAS (120 Rerolls)\nShinobi Origins: 100KMEMBERS (100 Spins, 10,000 Candy Canes, 15 min 2x Luck + 2x Drops) - join the Anime Core Studio group first\nParasitized: GRIPMAS (100 Rerolls, 100 Trait Rolls, 300 Cookies) - one guide lists December 31 as the end date\n\nType the codes exactly as shown." + _C + _F + "#roblox #robloxcodes #shinobiorigins #shorts",
            "tags": ["roblox", "roblox codes", "kizuna codes", "shinobi origins codes", "parasitized codes", "shorts"]},
 "long": {"file": "SS_2026-12-30_2300_Long_StealAnEggDate", "schedule_ist": "2026-12-30 23:00",
          "title": "Roblox News Today: Steal An Egg Date Change, Blox Fruits & 6 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: the new Steal An Egg biome is now listed for January 2 at 10 AM ET instead of January 1. Blox Fruits free fruit from the Christmas tree now comes every 4 hours, and the event ends January 4. New Year 2027 items are on the way, and guides say a Fish It crown code starts working on December 31 (no official confirmation found). Plus 6 new codes for Shinobi Origins, Parasitized and Kizuna.\n\nChapters:\n0:00 Intro\n0:11 Steal An Egg New Date\n0:35 Blox Fruits Free Fruit Change\n0:58 New Year 2027 Items\n1:22 Shinobi Origins Codes\n1:32 Parasitized + Kizuna Codes\n1:52 This Week\n2:04 Outro\n\nCodes in this video:\n" + CODES_DESC + _C + " Event times are in Eastern Time and can change." + _F + "#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "steal an egg", "steal an egg new biome", "blox fruits", "blox fruits christmas", "fish it codes", "shinobi origins codes", "parasitized codes", "kizuna codes", "roblox new year 2027"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-31_0100_Short_LockedCrownCode", "schedule_ist": "2026-12-31 01:00",
            "title": "Fish It's FREE 2027 Crown Code? Guides Say Dec 31 👑 #roblox #shorts",
            "description": "Fish It codes listed for 2 halos:\nNEWYEARS27 (2027 Firework Crown) - guides say it starts working on December 31; no official confirmation found, so the date and reward could change\nCHRISTMAS26 (Candy Cane Halo) - listed as active now\n\nOpen the Shop and scroll to the code box. You need level 10 (some players report level 11)." + _C + _F + "#roblox #robloxcodes #fishit #shorts",
            "tags": ["roblox", "roblox codes", "fish it codes", "fish it", "roblox new year", "shorts"]},
 "short3": {"file": "SS_2026-12-31_0300_Short_BloxFruits2xExp", "schedule_ist": "2026-12-31 03:00",
            "title": "FREE 2x EXP in Blox Fruits! 2 Codes + a Free Fruit 🍈 #roblox #shorts",
            "description": "Blox Fruits codes still listed as active:\nEASTEREXP (20 minutes of 2x EXP)\nKITT_RESET (free stat reset)\n\nNo code needed: the big tree on the Christmas island drops a free random fruit every 4 hours until the event ends on January 4, 12 AM ET (times from game guides)." + _C + _F + "#roblox #bloxfruits #robloxcodes #shorts",
            "tags": ["roblox", "roblox codes", "blox fruits codes", "blox fruits", "blox fruits christmas", "shorts"]},
}
