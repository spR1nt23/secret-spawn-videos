# Secret Spawn - 2 Jan 2027 content (Saturday)
# Panel note: code or FREE in the first frame; reward in the first sentence; popular games + calendar; outro asks for codes that don't work.
# short1 codes (3 games, Driving Empire first), short2 free things that end Jan 3-4 (3 deadlines), short3 Anime Guardians X (3 codes, 11,000 Gems).
# Publish times in ET: short1 Jan 2 11 AM, long Jan 2 3 PM, short2 Jan 2 5 PM, short3 Jan 2 7 PM.
# Sources (checked 1 Jan 2027; sites were not fetchable from this machine, so web search snippets were used; no code was tried in game):
#  Driving Empire HAPPYNEWYEAR2027 (2027 Firework Car): developer's Discord post of Dec 31, 2026 quoted in github.com/henryhaseo6/kodegg issue 228; beebom (Jan 1). No expiry given.
#    HAPPYNEWYEAR2026 is last year's code -> not used.
#  Pixel Odyssey HAPPYNEWYEARS! (10 free rerolls + 3 Second Winds): roblox.com game page (updated Dec 31), ggrecon (Dec 31). Finish the tutorial first (one guide, older codes).
#  Power Lifters MERRYCHRISTMAS (15 Gene Rolls + 15 Presents): robloxden (added Dec 26), destructoid, beebom (Jan 1).
#  Anime Guardians X NEWYEAR (3,000 Gems, 10 Season Tickets, 5,000 Gold), REPLAY (3,000 Gems, 15 Trait Crystals, 15 Stat Rerolls, 20 Strawberry Shortcakes),
#    RELEASE (5,000 Gems, 25 Trait Crystals, 25 Stat Rerolls, 10 Season Tickets): beebom (Jan 1), sportskeeda, clashiverse. REROLL (20 Trait Crystals, 20 Stat Rerolls, 10 Stat Locks): beebom, clashiverse, aprasi.
#    Level 5 before redeeming: one guide -> "one guide says".
#  Steal An Egg biome Jan 2, 10 AM ET, glowing crystal cavern: roblox.com event 6799094475846189650 (text), outputlag, eggstock, timesaver. Speed, pets, odds not announced. Listing runs to Jan 7, 10 AM ET.
#  Grow a Garden next update Sat Jan 2, 1:30 PM PT = 4:30 PM ET: roblox.com game page; fandom wiki. Aquatic Event, Aquatic Egg: only the fan wiki -> attributed.
#  Blox Fruits last free fruits: player.one (last drop Jan 3, 8 PM ET), endgametools, allthings.how (event ends Jan 4, 12 AM ET; gacha to ~Jan 15).
#  Firecracker Sim free 2027 firecracker until Jan 3, 5:55 PM ET, New Year board, one per player: player.one, outputlag.
#  Adopt Me Christmas ends Jan 4, 10:45 AM ET, Winter Wagon to Jan 8: adoptme fandom, outputlag, timesaver, bloxb.
#  Dress to Impress HAPPY2027 until Jan 15 (list only, code already given Jan 1): games.gg, player.one.
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("FREE 2027", "yellow"), ("FIREWORK CAR", "white")], "tag": "3 GAMES, 3 CODES", "code": "HAPPYNEWYEAR2027",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "One code gets you a *free* firework *car* in *Driving Empire*! And two more games have *free rolls*."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "yellow", "game": "DRIVING EMPIRE", "icon": "car", "badge": "NEW",
    "title": "2027 FIREWORK CAR", "code": "HAPPYNEWYEAR2027",
    "vo": "Open *settings*, then codes, and type *happy new year twenty twenty seven*. All one word."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "green", "game": "PIXEL ODYSSEY", "icon": "dice", "badge": "FREE",
    "title": "10 FREE REROLLS", "code": "HAPPYNEWYEARS!",
    "vo": "In *Pixel Odyssey*, it's *happy new years*, with an *S* and an *exclamation mark*. You get *ten* rerolls."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "POWER LIFTERS", "icon": "gift", "badge": "+ PRESENTS",
    "title": "15 GENE ROLLS", "code": "MERRYCHRISTMAS",
    "vo": "And in *Power Lifters*, *merry Christmas* gives *fifteen* gene rolls."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did a code *fail*? *Comment* which one. Now go grab that *car*!"},
  ]},
 "short2": {
  "title_lines": [("FREE STUFF", "yellow"), ("ENDING SOON", "white")], "tag": "3 GAMES, 3 DEADLINES",
  "scenes": [
   {"type": "intro", "bg": "maroon", "acc": "yellow",
    "vo": "*Free* fruits, a *free* firecracker, and *Adopt Me* Christmas. All *over* in less than *two days*!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "orange", "game": "FIRECRACKER SIM", "icon": "firework", "badge": "JAN 3",
    "title": "FREE 2027 FIRECRACKER",
    "vo": "*Firecracker Sim*. Find the *New Year* board and claim yours by *Sunday*, five fifty five PM Eastern."},
   {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "BLOX FRUITS", "icon": "fruit", "badge": "JAN 3",
    "title": "LAST FREE FRUITS",
    "vo": "*Blox Fruits* drops one every *four hours* on Christmas Island. The *last* one is listed for Sunday, *eight* PM."},
   {"type": "item", "n": 3, "bg": "blue", "acc": "pink", "game": "ADOPT ME", "icon": "paw", "badge": "JAN 4",
    "title": "CHRISTMAS EVENT ENDS",
    "vo": "And *Adopt Me* Christmas ends *Monday* morning, so spend that *gingerbread*!"},
   {"type": "outro", "bg": "maroon", "acc": "yellow", "q": [("WHICH ONE DO", "white"), ("YOU STILL NEED?", "yellow")],
    "vo": "Which one do you *still* need? *Comment* it, before it's *gone*!"},
  ]},
 "short3": {
  "title_lines": [("11,000", "yellow"), ("FREE GEMS", "white")], "tag": "ANIME GUARDIANS X", "code": "RELEASE",
  "scenes": [
   {"type": "intro", "bg": "violet", "acc": "yellow",
    "vo": "*Three* codes, *eleven thousand* free gems in *Anime Guardians X*!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "ANIME GUARDIANS X", "icon": "gem", "badge": "BIGGEST",
    "title": "5,000 FREE GEMS", "code": "RELEASE",
    "vo": "Start with *release*. That's *five thousand* gems, plus *twenty five* stat rerolls."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "ANIME GUARDIANS X", "icon": "firework", "badge": "NEW",
    "title": "3,000 GEMS + GOLD", "code": "NEWYEAR",
    "vo": "Next, *new year*, no space. *Three thousand* more, plus *gold* and season *tickets*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "ANIME GUARDIANS X", "icon": "cake", "badge": "+ REROLLS",
    "title": "3,000 GEMS + CAKES", "code": "REPLAY",
    "vo": "Then *replay*, for another *three thousand*, and *twenty* strawberry shortcakes to level up your *units*."},
   {"type": "outro", "bg": "violet", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "One guide says you need *level five* first. Code not working? *Comment* which one of the *three*!"},
  ]},
}

LONG = {
 "thumb": [("CRYSTAL BIOME!", "white"), ("+ 6 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "violet", "acc": "yellow",
   "lines": [("CRYSTAL BIOME DAY", "white"), ("+ 6 NEW CODES", "yellow")], "tag": "JAN 2",
   "vo": "*Steal An Egg* has a *new biome* on the calendar for today, *Blox Fruits* is down to its *last* free fruits, and I've got *six* codes, including a *free car*."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "STEAL AN EGG", "icon": "gem", "badge": "JAN 2",
   "title": "GLOWING CRYSTAL BIOME",
   "bullets": ["SET FOR JAN 2, 10 AM ET", "NEW EGGS + NEW PETS", "SPEED NEEDED: NOT ANNOUNCED", "EVENT LISTED UNTIL JAN 7"],
   "vo": "Number *one*. The new Steal An Egg biome is set for *today*, at *ten* AM Eastern. Roblox's event page promises a cavern full of *glowing crystals*, mysterious eggs and brand new *pets*. Before launch, nobody had announced the *speed* you need or the odds. So check *in game* before you trust any pet list."},
  {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "GROW A GARDEN", "icon": "fish", "badge": "4:30 PM ET",
   "title": "WHAT COMES NEXT?",
   "bullets": ["CHRISTMAS ENDS TODAY", "NEXT UPDATE: 4:30 PM ET", "FAN WIKI: AQUATIC EVENT", "NOT CONFIRMED YET"],
   "vo": "Number *two*. Christmas is *ending* in Grow a Garden. The game page lists the next update for today, at *four thirty* PM Eastern. The fan wiki says it's an *Aquatic Event*, with a new *egg* and a diver who wants your *fruit*. I haven't seen the developers confirm that, so treat it as a *maybe*."},
  {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "BLOX FRUITS", "icon": "fruit", "badge": "LAST CHANCE",
   "title": "FINAL FREE FRUITS",
   "bullets": ["ONE EVERY 4 HOURS", "CHRISTMAS ISLAND, BIG TREE", "LAST DROP: JAN 3, 8 PM ET", "EVENT ENDS JAN 4, 12 AM ET"],
   "vo": "Number *three*. Blox Fruits is giving away its *final* free fruits. One lands every *four hours*, by the big tree on *Christmas Island*. Guides list the last drop for *tomorrow*, at *eight* PM Eastern. The event closes at *midnight*, so spend your *candy* too."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "DRIVING EMPIRE", "icon": "car", "badge": "1 CODE",
   "title": "FREE FIREWORK CAR", "code": "HAPPYNEWYEAR2027",
   "bullets": ["2027 FIREWORK CAR", "SETTINGS, THEN CODES"],
   "vo": "Now, *codes*. Number *four*, *Driving Empire*. This one gives you the *2027 Firework Car*, for free."},
  {"type": "item", "n": 5, "bg": "purple", "acc": "pink", "game": "ANIME GUARDIANS X", "icon": "sparkles", "badge": "4 CODES",
   "title": "11,000 FREE GEMS", "code": "RELEASE",
   "bullets": ["RELEASE: 5,000 GEMS", "NEWYEAR: 3,000 GEMS + 5,000 GOLD", "REPLAY: 3,000 GEMS + 15 REROLLS", "REROLL: 20 STAT REROLLS"],
   "vo": "Number *five*. *Anime Guardians X* has *four*. Together, that's *eleven thousand* gems and a pile of *rerolls*. One guide says you need *level five* first."},
  {"type": "item", "n": 6, "bg": "red", "acc": "green", "game": "PIXEL ODYSSEY", "icon": "dice", "badge": "1 CODE",
   "title": "10 FREE REROLLS", "code": "HAPPYNEWYEARS!",
   "bullets": ["10 REROLLS", "3 SECOND WINDS"],
   "vo": "Number *six*. *Pixel Odyssey* gives *ten* rerolls. Don't forget the *S*, and the *exclamation mark*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "ENDING SOON",
   "rows": [("FREE 2027 FIRECRACKER", "JAN 3, 5:55 PM ET"), ("LAST BLOX FRUITS DROP", "JAN 3, 8 PM ET"),
            ("ADOPT ME CHRISTMAS", "JAN 4, 10:45 AM ET"), ("DTI CODE HAPPY2027", "JAN 15")],
   "vo": "Here's what's *ending*. The free firecracker in *Firecracker Sim* and the last *Blox Fruits* drop, both tomorrow. *Adopt Me* Christmas, Monday morning. And yesterday's *Dress to Impress* code, on the *fifteenth*."},
  {"type": "outro", "bg": "violet", "acc": "yellow", "q": [("DID YOU FIND", "white"), ("A CRYSTAL PET?", "yellow")],
   "vo": "If you got into the *crystal* biome, tell me what you *found*. And comment if a code *doesn't* work. *Subscribe* to *Secret Spawn*, and see you *tomorrow*."},
 ]}

CODES_DESC = ("Driving Empire: HAPPYNEWYEAR2027 (2027 Firework Car)\n"
              "Anime Guardians X: RELEASE (5,000 Gems, 25 Trait Crystals, 25 Stat Rerolls, 10 Season Tickets), NEWYEAR (3,000 Gems, 10 Season Tickets, 5,000 Gold), REPLAY (3,000 Gems, 15 Trait Crystals, 15 Stat Rerolls, 20 Strawberry Shortcakes), REROLL (20 Trait Crystals, 20 Stat Rerolls, 10 Stat Locks)\n"
              "Pixel Odyssey: HAPPYNEWYEARS! (10 Rerolls, 3 Second Winds)")
_F = "\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n"
_C = "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work."

UPLOAD = {
 "short1": {"file": "SS_2027-01-02_1900_Short_FreeFireworkCar", "schedule_ist": "2027-01-02 19:00",
            "title": "FREE 2027 Car in Driving Empire! 3 Roblox Codes 🚗 #roblox #shorts",
            "description": "3 games, 3 codes:\nDriving Empire: HAPPYNEWYEAR2027 (2027 Firework Car)\nPixel Odyssey: HAPPYNEWYEARS! (10 Rerolls, 3 Second Winds)\nPower Lifters: MERRYCHRISTMAS (15 Gene Rolls, 15 Presents)\n\nType the codes exactly as shown. Codes and rewards come from developer posts and current code lists." + _C + _F + "#roblox #robloxcodes #drivingempire #shorts",
            "tags": ["roblox", "roblox codes", "driving empire codes", "driving empire", "pixel odyssey codes", "power lifters codes", "shorts"]},
 "long": {"file": "SS_2027-01-02_2300_Long_CrystalBiome", "schedule_ist": "2027-01-02 23:00",
          "title": "Roblox News Today: Steal An Egg Crystal Biome, Last Free Fruits & 6 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: the new Steal An Egg biome, a cavern of glowing crystals, is set for January 2 at 10 AM ET. Grow a Garden lists its next update for 4:30 PM ET; the fan wiki says it is an Aquatic Event, which is not confirmed. Blox Fruits is on its final free fruits, with the last drop listed for January 3 at 8 PM ET. Plus 6 new codes for Driving Empire, Anime Guardians X and Pixel Odyssey.\n\nChapters:\n0:00 Intro\n0:10 Steal An Egg Crystal Biome\n0:29 Grow a Garden: What Comes Next\n0:47 Blox Fruits Final Free Fruits\n1:03 Driving Empire, Anime Guardians X + Pixel Odyssey Codes\n1:27 Ending Soon\n\nCodes in this video:\n" + CODES_DESC + _C + " Event times are in Eastern Time, come from event pages and game guides, and can change." + _F + "#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "steal an egg", "steal an egg new biome", "grow a garden", "grow a garden update", "blox fruits", "blox fruits free fruit", "driving empire codes", "anime guardians x codes", "pixel odyssey codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2027-01-03_0100_Short_FreeStuffEnding", "schedule_ist": "2027-01-03 01:00",
            "title": "FREE Roblox Stuff Ending in 2 Days! Don't Miss It ⏰ #roblox #shorts",
            "description": "Ending soon on Roblox (Eastern Time):\nJan 3, 5:55 PM - Firecracker Sim: free 2027 firecracker at the New Year board, one per player\nJan 3, 8:00 PM - Blox Fruits: last scheduled free fruit drop on Christmas Island (one every 4 hours until then)\nJan 4, 10:45 AM - Adopt Me: Christmas event ends; the Winter Wagon is listed until January 8 for leftover Gingerbread\n\nTimes come from game guides, are in Eastern Time and can change." + _F + "#roblox #robloxnews #bloxfruits #shorts",
            "tags": ["roblox", "roblox news", "blox fruits free fruit", "blox fruits", "adopt me", "firecracker sim", "roblox free items", "shorts"]},
 "short3": {"file": "SS_2027-01-03_0300_Short_AnimeGuardiansXCodes", "schedule_ist": "2027-01-03 03:00",
            "title": "11,000 FREE Gems! 3 Anime Guardians X Codes 💎 #roblox #shorts",
            "description": "Anime Guardians X codes:\nRELEASE (5,000 Gems, 25 Trait Crystals, 25 Stat Rerolls, 10 Season Tickets)\nNEWYEAR (3,000 Gems, 10 Season Tickets, 5,000 Gold)\nREPLAY (3,000 Gems, 15 Trait Crystals, 15 Stat Rerolls, 20 Strawberry Shortcakes)\n\nOne guide says you need level 5 before you can redeem. Codes from the older Anime Guardians game do not work here." + _C + _F + "#roblox #robloxcodes #animeguardiansx #shorts",
            "tags": ["roblox", "roblox codes", "anime guardians x codes", "anime guardians x", "roblox free gems", "shorts"]},
}
