# Secret Spawn - 20 Dec 2026 content (Sunday)
# Panel note: hook = code or FREE in the first frame and first sentence says what you win; Shorts 20-35 s; big captions;
# the last line loops back to the first; one easy question at the end + "comment if a code doesn't work"; titles 40-60
# chars, no clickbait; popular games + Christmas event calendar. short1 + short3 are code Shorts, short2 is the news
# Short (Blox Fruits Christmas). Long uses "Roblox News Today: <big game update> & N Codes" (best performer pattern).
# Sources (checked 19 Dec 2026; pcgamesn, pockettactics, fandom, mobilegaminghub were not fetchable from this machine
# (WebFetch DNS block), so web search snippets were used):
#  Blox Fruits Bulletin #028 (Dec 16): beebom.com/blox-fruits-bulletin-28-patch-notes + bloxb.com (Christmas Update 2026)
#    + ofzenandcomputing + timesaver.gg/blog/blox-fruits-christmas-update + rosenberryrooms: free Fruit every hour on
#    Dec 25 at the big tree on Christmas Island (pool/odds not listed); Santa present deliveries across all three seas
#    earn Candy; Candy for Zioles' new holiday gacha + returning holiday accessories/sleighs; Venom full rework; Ice, Dark,
#    Light, Flame new visuals; Christmas launch window, no exact patch date/hour.
#  Jailbreak 2026 Winter Update: Roblox event listing (Tue Dec 22, 9 AM PT = 12 PM ET) + Badimo on X ("classic materials,
#    ice, and blizzards", Avatar Backgrounds day/night/winter, "Dec 22 '26") + allthings.how: "A New Robbery!" (name and
#    details not announced; "first new heist in 3+ years" disputed by wiki -> not said).
#  Dress to Impress Winter Update (Dec 12): @_Dress2Impress on X ("NEW CODE: SNOWBALL - valid through the entire update",
#    new VIP/free items, weekly boutique, seasonal currency items, Advent calendar) + progameguides winter guide +
#    dti fandom Winter/2026: Snowflakes currency, Cookie Carving + Snowman Shuffling minigames, Ice Skating back, find
#    Lana Elf daily for Advent rewards; SNOWBALL = puppy pet (appsapk tested Dec 15, twinfinite/beebom). Ends Dec 31
#    11 AM ET (event listing, see 2026-12-08 file).
#  Codes:
#    Anime Crusaders X Christmas Part 1 (Dec 18; sportskeeda patch notes: CHRISTMAS2026, CYBERPUNK, iCEQUEEN,
#      CHRISTMASPARTY; new units incl. Ruki (Ice Queen)): progameguides (Dec 18) + bloxinformer: each = 20 Stat Cubes,
#      100 Trait Remnants, 3k Snowflakes, 2.5k Gems; iCEQUEEN needs level 5. Case-sensitive.
#    99 Nights in the Forest awardwinner_yay (15 Diamonds + 3 random Flames): rocodes (3 active Dec 18) + pockettactics +
#      pocketgamer; flame set varies -> "three flames". Not new (Sep/Oct) but not given before on the channel.
#    Not used: Steal an Egg KRAMPUS/CHRISTMASWORLD (single source, others say no codes), Hide & Block CHRISTMAS/RANKED
#      (single source), ACX MAJORBUGFIXESCHRISTMAS (single source), Grow a Garden / Blox Fruits (no new codes),
#      Grow a Garden Christmas Part 3 2026 (only 2025 articles), 99 Nights Christmas week 2 details (2025 vs 2026 mixed).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("FREE PUPPY PET", "white"), ("+ 2 MORE CODES", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "A free *puppy* pet, free *gems*, and free *diamonds*! *Three* Roblox codes that work *right now*."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "pink", "game": "DRESS TO IMPRESS", "icon": "paw", "badge": "WINTER",
    "title": "FREE PUPPY PET", "code": "SNOWBALL",
    "vo": "First, *Dress to Impress* code *Snowball* gives a free *puppy* pet. It works all *Winter Update*."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "yellow", "game": "ANIME CRUSADERS X", "icon": "swords", "badge": "NEW",
    "title": "2,500 FREE GEMS", "code": "CHRISTMAS2026",
    "vo": "Next, *Anime Crusaders X* code *Christmas twenty twenty six* gives *twenty five hundred* gems and *twenty* stat cubes."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "99 NIGHTS IN THE FOREST", "icon": "flame", "badge": "STILL WORKS",
    "title": "15 FREE DIAMONDS", "code": "awardwinner_yay",
    "vo": "And *99 Nights* code *award winner yay* gives *fifteen* diamonds and *three* flames."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which one are you using *first*? *Comment* if a code *doesn't* work, and grab that *puppy*!"},
  ]},
 "short2": {
  "title_lines": [("FREE FRUIT", "white"), ("EVERY HOUR!", "yellow")], "tag": "BLOX FRUITS",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "*Blox Fruits* will give you a *free fruit* every *hour* on *Christmas Day*!"},
   {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "BLOX FRUITS", "icon": "tree", "badge": "DEC 25",
    "title": "FREE FRUIT EVERY HOUR",
    "vo": "On *December twenty fifth*, go to the big *tree* on *Christmas Island* for a free fruit every *hour*."},
   {"type": "item", "n": 2, "bg": "red", "acc": "green", "game": "CHRISTMAS EVENT", "icon": "gift", "badge": "CANDY",
    "title": "DELIVER GIFTS FOR CANDY",
    "vo": "Deliver *Santa's* presents across all *three* seas for *Candy*, then spend it on a *holiday* gacha."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "BULLETIN 28", "icon": "fruit", "badge": "REWORK",
    "title": "VENOM REWORK",
    "vo": "*Venom* gets a *full* rework, but there's *no* exact release *date* yet."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("WHICH FRUIT", "white"), ("DO YOU WANT?", "yellow")],
    "vo": "Which fruit do *you* want from the tree? Tell me, because that *free fruit* drops every *hour*!"},
  ]},
 "short3": {
  "title_lines": [("7,500 FREE", "white"), ("GEMS: 3 CODES", "yellow")], "tag": "ANIME CRUSADERS X",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Seven thousand five hundred* free *gems* in *Anime Crusaders X*! *Three* new Christmas codes."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "green", "game": "ANIME CRUSADERS X", "icon": "gift", "badge": "XMAS",
    "title": "2,500 FREE GEMS", "code": "CHRISTMASPARTY",
    "vo": "First, *Christmas party* gives *twenty five hundred* gems and *one hundred* trait remnants."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "pink", "game": "ANIME CRUSADERS X", "icon": "bolt", "badge": "NEW",
    "title": "20 STAT CUBES", "code": "CYBERPUNK",
    "vo": "Next, *Cyberpunk* gives the *same* pack, with *twenty* stat cubes and *three thousand* snowflakes."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "blue", "game": "ANIME CRUSADERS X", "icon": "snowflake", "badge": "LEVEL 5",
    "title": "2,500 MORE GEMS", "code": "iCEQUEEN",
    "vo": "And *ice queen* gives it *again*. You need *level five*, and type it *exactly*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Who are you *summoning*? *Comment* if a code *doesn't* work, and spend those *seventy five hundred* gems!"},
  ]},
}

LONG = {
 "thumb": [("FREE FRUIT EVERY HOUR", "white"), ("+ 6 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("FREE FRUITS +", "white"), ("6 FREE CODES", "yellow")], "tag": "DEC 20",
   "vo": "*Six* free *codes*, a *free fruit* every hour in *Blox Fruits*, and a *new robbery* in *Jailbreak*! Here's today's Roblox news. Let's go."},
  {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "BLOX FRUITS", "icon": "tree", "badge": "BULLETIN 28",
   "title": "FREE FRUIT EVERY HOUR",
   "bullets": ["DEC 25: FREE FRUIT EVERY HOUR", "BIG TREE ON CHRISTMAS ISLAND", "DELIVER GIFTS FOR CANDY", "VENOM FULL REWORK"],
   "vo": "Number *one*. *Blox Fruits* posted *Bulletin twenty eight*. On *December twenty fifth*, the big tree on *Christmas Island* gives a *free fruit* every *hour*. You can deliver *Santa's* presents across all *three* seas for *Candy*, and spend it on a new *holiday* gacha. *Venom* also gets a *full* rework, but there's *no* exact update date yet."},
  {"type": "item", "n": 2, "bg": "navy", "acc": "orange", "game": "JAILBREAK", "icon": "car", "badge": "DEC 22",
   "title": "NEW ROBBERY",
   "bullets": ["TUESDAY DEC 22, 12 PM ET", "A BRAND NEW ROBBERY", "ICE + BLIZZARDS", "NEW AVATAR BACKGROUNDS"],
   "vo": "Number *two*. The *Jailbreak* Winter Update lands *Tuesday*, *December twenty second*, at *noon* Eastern. The event page promises a *new robbery*, and *Badimo* teased *ice*, *blizzards*, and new *avatar backgrounds*. The robbery's *name* isn't out yet."},
  {"type": "item", "n": 3, "bg": "maroon", "acc": "pink", "game": "DRESS TO IMPRESS", "icon": "paw", "badge": "WINTER",
   "title": "FREE PUPPY PET", "code": "SNOWBALL",
   "bullets": ["SNOWBALL: FREE PUPPY PET", "SNOWFLAKES SHOP", "COOKIE CARVING + ICE SKATING", "ENDS DEC 31"],
   "vo": "Number *three*. *Dress to Impress* is in its *Winter Update*. There's a *Snowflakes* shop, *Cookie Carving*, and *ice skating* is back. Code *Snowball* gives a free *puppy* pet, and it works until the update ends on *December thirty first*."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "ANIME CRUSADERS X", "icon": "swords", "badge": "4 CODES",
   "title": "10,000 FREE GEMS", "code": "CHRISTMAS2026",
   "bullets": ["CHRISTMAS2026 + CHRISTMASPARTY", "CYBERPUNK + iCEQUEEN (LV 5)", "EACH: 2.5K GEMS + 20 STAT CUBES"],
   "vo": "Now, *codes*. Number *four*. *Anime Crusaders X* got its *Christmas* update with *four* codes: *Christmas twenty twenty six*, *Christmas party*, *Cyberpunk*, and *ice queen*. Each one gives *twenty five hundred* gems and *twenty* stat cubes."},
  {"type": "item", "n": 5, "bg": "violet", "acc": "green", "game": "99 NIGHTS IN THE FOREST", "icon": "flame", "badge": "STILL WORKS",
   "title": "15 FREE DIAMONDS", "code": "awardwinner_yay",
   "bullets": ["awardwinner_yay: 15 DIAMONDS", "+ 3 RANDOM FLAMES", "ALL LOWERCASE"],
   "vo": "Number *five*. *99 Nights in the Forest* code *award winner yay* still gives *fifteen* diamonds and *three* flames. Type it in *lowercase*, with the *underscore*."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "THIS WEEK",
   "rows": [("JAILBREAK WINTER UPDATE", "DEC 22"), ("BLOX FRUITS FREE FRUITS", "DEC 25"),
            ("DTI WINTER ENDS", "DEC 31"), ("BROOKHAVEN WINTER FEST", "TO JAN 1")],
   "vo": "This *week*. *Jailbreak's* update is *December twenty second*, *Blox Fruits* free fruits are on *Christmas Day*, *Dress to Impress* Winter ends *December thirty first*, and *Brookhaven's* Winter Festival runs to *January first*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH FRUIT", "white"), ("DO YOU WANT?", "yellow")],
   "vo": "Which *fruit* do you want on *Christmas*? Comment if a code *doesn't* work, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Dress to Impress: SNOWBALL (free Puppy pet; valid through the Winter Update)\n"
              "Anime Crusaders X: CHRISTMAS2026, CHRISTMASPARTY, CYBERPUNK, iCEQUEEN (level 5) (each: 20 Stat Cubes, 100 Trait Remnants, 3,000 Snowflakes, 2,500 Gems)\n"
              "99 Nights in the Forest: awardwinner_yay (15 Diamonds + 3 Flames)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-20_1900_Short_PuppyPetCodes", "schedule_ist": "2026-12-20 19:00",
            "title": "FREE Puppy Pet, Gems & Diamonds: 3 Roblox Codes 🎁 #roblox #shorts",
            "description": "3 Roblox codes that work right now:\nDress to Impress: SNOWBALL (free Puppy pet; valid through the Winter Update)\nAnime Crusaders X: CHRISTMAS2026 (2,500 Gems, 20 Stat Cubes, 100 Trait Remnants, 3,000 Snowflakes)\n99 Nights in the Forest: awardwinner_yay (15 Diamonds + 3 Flames; lowercase)\n\nCodes are case-sensitive, type them exactly.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #dresstoimpress #shorts"},
 "long": {"file": "SS_2026-12-20_2300_Long_BloxFruitsXmas", "schedule_ist": "2026-12-20 23:00",
          "title": "Roblox News Today: Blox Fruits Christmas, Jailbreak & 6 Codes 🚨 #roblox",
          "description": "Today's Roblox news: Blox Fruits Bulletin 28 confirms a free fruit every hour on December 25 at the big tree on Christmas Island, Santa present deliveries for Candy, a new holiday gacha and a full Venom rework (no exact update date yet). Jailbreak's Winter Update lands Tuesday, December 22 at 12 PM ET with a new robbery, ice, blizzards and avatar backgrounds, and Dress to Impress's Winter Update has a free puppy pet code. Plus 6 codes from Dress to Impress, Anime Crusaders X and 99 Nights in the Forest.\n\nChapters:\n0:00 Intro + Blox Fruits Free Fruit Every Hour\n0:29 Jailbreak Winter Update\n0:45 Dress to Impress Winter + SNOWBALL Code\n0:59 Anime Crusaders X Codes\n1:14 99 Nights in the Forest Code\n1:25 This Week + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "blox fruits christmas", "blox fruits bulletin 28", "jailbreak winter update", "dress to impress codes", "anime crusaders x codes", "99 nights in the forest codes", "roblox christmas", "free fruit blox fruits"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-21_0100_Short_BloxFruitsFreeFruit", "schedule_ist": "2026-12-21 01:00",
            "title": "Blox Fruits: FREE Fruit Every Hour on Christmas Day 🎄 #roblox #shorts",
            "description": "Blox Fruits Bulletin 28 confirms a free fruit every hour on December 25 at the big tree on Christmas Island. You can also deliver Santa's presents across all three seas for Candy and spend it on a new holiday gacha, and Venom is getting a full rework. There's no exact date for the full Christmas update yet.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #bloxfruits #shorts"},
 "short3": {"file": "SS_2026-12-21_0300_Short_AnimeCrusadersCodes", "schedule_ist": "2026-12-21 03:00",
            "title": "7,500 FREE Gems in Anime Crusaders X: 3 New Codes ❄️ #roblox #shorts",
            "description": "3 new Anime Crusaders X Christmas codes:\nCHRISTMASPARTY\nCYBERPUNK\niCEQUEEN (level 5)\n\nEach one gives 2,500 Gems, 20 Stat Cubes, 100 Trait Remnants and 3,000 Snowflakes. Codes are case-sensitive, type them exactly.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #animecrusadersx #shorts"},
}
