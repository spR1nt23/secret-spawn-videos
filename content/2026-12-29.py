# Secret Spawn - 29 Dec 2026 content (Tuesday)
# Panel note: code or FREE in the first frame; popular games; outro asks for codes that don't work.
# short1 codes (Volleyball Legends Update 102 x4), short2 New Year freebies calendar, short3 New Year codes.
# Sources (checked 28 Dec 2026; sites were not fetchable from this machine, so web search snippets were used):
#  Volleyball Legends Update 102 (Dec 26): DAILY_RETURNS, ENCHO_IS_BACK, SERVERS_ARE_SUFFERING (5 Lucky Style Spins each), BYE_2026
#    (5 Lucky Ability Spins; one of ~8 lists says Style): dexerto, twinfinite, destructoid, progameguides, fossbytes, techshout, roonby.
#    Level 15 needed. End date Jan 2: only allthings.how -> "one guide says".
#  Anime Incursions New Years update (Dec 27 12 PM ET, bloxarchive): NEWYEARS! (50 Rerolls + 2,000 Gems: supercheats, mrguider;
#    progameguides lists it), GILGBUFF (15K New Years Tokens, level 5+: supercheats, progameguides; robloxden "not tested yet").
#  Drop An Egg To The Core: 2027 (3 Super Lucky Drops + Firework Egg: ggrecon, updated Dec 27; clashiverse lists the code).
#  Fisch: ImSoGreen (Spectral Nevermoor skin), ImSoRed (Fire Nevermoor skin): official Fisch wiki (until Dec 31 17:00 UTC = 12 PM ET),
#    dexerto, beebom, robloxden, mobilegaminghub. Skins for the Rod of the Nevermoor only.
#  Sol's RNG XMAS update (Dec 26): rosenberryrooms, ofzenandcomputing, progameguides: nine limited auras, Snowy = default biome,
#    1-3 Snowflakes / 10 s (Aurora 5-10), Christmas Roulette, 3rd Anniversary potion (x2 Total Luck), no end date.
#    Codes XMAS2026 / WinterUPD: reward lists disagree -> not used.
#  Adopt Me: bonus weekend Jan 1 11:05 AM ET -> Jan 4 10:45 AM ET, +20% Gingerbread; Winter Wagon until Jan 8 (allthings.how, bloxultra,
#    fandom wiki, outputlag, questradar). Some older guides say Jan 2 -> "guides list".
#  Brookhaven: roblox.com event page "HAPPY NEW YEAR!" Dec 30 11 AM PT = 2 PM ET -> Jan 7: hourly ball drop + fireworks, FREE New Year
#    House Party, advent calendar with New Years 2027 items including a motorbike.
#  Giftsplosion finale Dec 31 12 PM ET (roblox event card, games.gg, joytify, outputlag): wrap one gift per day, final gifts open.
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("20 FREE", "yellow"), ("LUCKY SPINS", "white")], "tag": "4 NEW CODES", "code": "DAILY_RETURNS",
  "scenes": [
   {"type": "intro", "bg": "blue", "acc": "yellow",
    "vo": "*Twenty* free lucky *spins*! *Four* new codes just dropped in *Volleyball Legends*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "VOLLEYBALL LEGENDS", "icon": "volleyball", "badge": "NEW",
    "title": "5 STYLE SPINS", "code": "DAILY_RETURNS",
    "vo": "*Daily returns*. That's *five* lucky style spins."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "pink", "game": "VOLLEYBALL LEGENDS", "icon": "dice", "badge": "FREE",
    "title": "5 MORE STYLE SPINS", "code": "ENCHO_IS_BACK",
    "vo": "*Encho is back*. *Five* more."},
   {"type": "item", "n": 3, "bg": "red", "acc": "orange", "game": "VOLLEYBALL LEGENDS", "icon": "flame", "badge": "NEW",
    "title": "ANOTHER 5 SPINS", "code": "SERVERS_ARE_SUFFERING",
    "vo": "*Servers are suffering*. Yep, that's *real*. Another *five*."},
   {"type": "item", "n": 4, "bg": "green", "acc": "green", "game": "VOLLEYBALL LEGENDS", "icon": "bolt", "badge": "FREE",
    "title": "5 ABILITY SPINS", "code": "BYE_2026",
    "vo": "And *bye twenty twenty six*, for *five* ability spins. Type the *underscores*, and be *level fifteen*."},
   {"type": "outro", "bg": "blue", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did a code *not* work? *Comment* which one, then go use your *twenty* spins!"},
  ]},
 "short2": {
  "title_lines": [("FREE", "yellow"), ("NEW YEAR STUFF", "white")], "tag": "3 DATES TO SAVE",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Free* New Year stuff is coming to Roblox, but only on the *right day*!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "orange", "game": "BROOKHAVEN", "icon": "motorbike", "badge": "DEC 30",
    "title": "NEW YEAR MOTORBIKE",
    "vo": "December *thirtieth*, two PM Eastern. *Brookhaven* adds a *free* party house, and a *motorbike* in its advent calendar."},
   {"type": "item", "n": 2, "bg": "red", "acc": "yellow", "game": "GIFTSPLOSION", "icon": "gift", "badge": "DEC 31",
    "title": "LAST FREE GIFTS",
    "vo": "December *thirty first*, *noon* Eastern. Giftsplosion opens its *last* gifts. Wrap *one* a day until then."},
   {"type": "item", "n": 3, "bg": "green", "acc": "pink", "game": "ADOPT ME - NOT OFFICIAL YET", "icon": "paw", "badge": "GUIDES: JAN 1",
    "title": "20% MORE GINGERBREAD",
    "vo": "Guides list January *first* for *Adopt Me*: *twenty* percent more *gingerbread*. *Not* official yet."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH DAY", "white"), ("ARE YOU PLAYING?", "yellow")],
    "vo": "Which *day* are you showing up? *Comment* it!"},
  ]},
 "short3": {
  "title_lines": [("FREE NEW YEAR", "yellow"), ("CODES", "white")], "tag": "ALREADY LIVE", "code": "NEWYEARS!",
  "scenes": [
   {"type": "intro", "bg": "maroon", "acc": "yellow",
    "vo": "*Fifty* free *rerolls*, and it's not even *New Year* yet! These *three* codes came early."},
   {"type": "item", "n": 1, "bg": "violet", "acc": "yellow", "game": "ANIME INCURSIONS", "icon": "firework", "badge": "NEW",
    "title": "50 REROLLS + 2K GEMS", "code": "NEWYEARS!",
    "vo": "*Anime Incursions*. Type *New Years*, with the *exclamation mark*. You get *fifty* rerolls and *two thousand* gems."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "orange", "game": "ANIME INCURSIONS", "icon": "ticket", "badge": "LEVEL 5",
    "title": "15,000 EVENT TOKENS", "code": "GILGBUFF",
    "vo": "Same game, *Gilg buff*. That's *fifteen thousand* New Years tokens, from *level five*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "pink", "game": "DROP AN EGG TO THE CORE", "icon": "egg", "badge": "NEW",
    "title": "LISTED: FIREWORK EGG", "code": "2027",
    "vo": "And in *Drop An Egg To The Core*, type *twenty twenty seven*. It's listed as a *firework egg*."},
   {"type": "outro", "bg": "maroon", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "If a code *doesn't* work, *comment* which one. And happy *early* New Year!"},
  ]},
}

LONG = {
 "thumb": [("9 LIMITED AURAS", "white"), ("+ 8 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("9 LIMITED AURAS", "white"), ("+ 8 NEW CODES", "yellow")], "tag": "DEC 29",
   "vo": "*Sol's RNG* just added *nine* limited auras, *Adopt Me* is down to its *final* Christmas weekend, and *eight* new codes are waiting for you! Here's today's Roblox news. Let's go."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "SOL'S RNG", "icon": "snowflake", "badge": "LIVE",
   "title": "9 LIMITED XMAS AURAS",
   "bullets": ["XMAS UPDATE: LIVE SINCE DEC 26", "COLLECT SNOWFLAKES, SPIN THE ROULETTE", "ANNIVERSARY POTION: 2X TOTAL LUCK", "NO END DATE ANNOUNCED"],
   "vo": "Number *one*. *Sol's RNG* got its Christmas update on December *twenty sixth*. Guides count *nine* limited auras. The whole map is *snowy* now, so you earn *snowflakes* just by playing, and you can spend them on the *Christmas Roulette*. It's also the game's *third* anniversary. Finish a short quest, and you get a potion with *double* total luck. There's *no* end date yet, so don't wait too long."},
  {"type": "item", "n": 2, "bg": "green", "acc": "pink", "game": "ADOPT ME", "icon": "paw", "badge": "LAST CHANCE",
   "title": "FINAL CHRISTMAS WEEKEND",
   "bullets": ["GUIDES LIST: JAN 1 TO JAN 4", "20% MORE GINGERBREAD", "WINTER WAGON SHOP UNTIL JAN 8"],
   "vo": "Number *two*. *Adopt Me* Christmas is almost over. Guides list the *final* weekend from January *first* to the *fourth*, and you'll earn *twenty* percent more *gingerbread*. After that, a shop called the *Winter Wagon* sells the last Christmas items until January *eighth*. So if you're saving up for a *pet*, that weekend is the time to *grind*."},
  {"type": "item", "n": 3, "bg": "red", "acc": "yellow", "game": "NEW YEAR EVENTS", "icon": "motorbike", "badge": "DEC 30",
   "title": "BROOKHAVEN MOTORBIKE",
   "bullets": ["BROOKHAVEN: DEC 30, 2 PM ET", "BALL DROP + FIREWORKS EVERY HOUR", "GIFTSPLOSION FINALE: DEC 31, 12 PM ET"],
   "vo": "Number *three*. *Brookhaven* starts its New Year event on December *thirtieth*, at *two* PM Eastern. The event page promises a *ball drop* and fireworks every *hour*, a *free* party house, and a *motorbike* in the advent calendar. Then on the *thirty first*, at *noon* Eastern, Giftsplosion opens its *last* free gifts."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "VOLLEYBALL LEGENDS", "icon": "volleyball", "badge": "4 CODES",
   "title": "20 LUCKY SPINS", "code": "DAILY_RETURNS",
   "bullets": ["ENCHO_IS_BACK: 5 STYLE SPINS", "SERVERS_ARE_SUFFERING: 5 STYLE SPINS", "BYE_2026: 5 ABILITY SPINS"],
   "vo": "Now, *codes*. Number *four*. *Volleyball Legends* has *four* new ones, and each gives *five* lucky spins. That's *twenty* in total. You need to be *level fifteen*."},
  {"type": "item", "n": 5, "bg": "violet", "acc": "orange", "game": "ANIME INCURSIONS", "icon": "firework", "badge": "2 CODES",
   "title": "50 FREE REROLLS", "code": "NEWYEARS!",
   "bullets": ["NEWYEARS!: 50 REROLLS + 2,000 GEMS", "GILGBUFF: 15,000 NEW YEARS TOKENS"],
   "vo": "Number *five*. In *Anime Incursions*, *New Years*, with an exclamation mark, gives *fifty* rerolls and *two thousand* gems. *Gilg buff* gives *fifteen thousand* event tokens."},
  {"type": "item", "n": 6, "bg": "maroon", "acc": "green", "game": "FISCH", "icon": "fish", "badge": "2 CODES",
   "title": "2 FREE ROD SKINS", "code": "ImSoRed",
   "bullets": ["ImSoRed: FIRE NEVERMOOR SKIN", "ImSoGreen: SPECTRAL NEVERMOOR SKIN", "WIKI: ENDS DEC 31, 12 PM ET"],
   "vo": "Number *six*. *Fisch* has *two* free skins for the *Nevermoor* rod. *I'm so red* gives the *fire* one, and *I'm so green* gives the *spectral* one. The wiki says they end December *thirty first*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "THIS WEEK",
   "rows": [("BROOKHAVEN NEW YEAR", "DEC 30, 2 PM ET"), ("GIFTSPLOSION FINALE", "DEC 31, 12 PM ET"),
            ("STEAL AN EGG NEW BIOME", "JAN 1, 10 AM ET"), ("GROW A GARDEN NEXT UPDATE", "JAN 2, 4:30 PM ET")],
   "vo": "Mark your *calendar*. *Brookhaven* on the *thirtieth*, Giftsplosion on the *thirty first*, the new *Steal An Egg* biome on January *first*, and the next *Grow a Garden* update on the *second*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHERE WILL YOU BE", "white"), ("AT MIDNIGHT?", "yellow")],
   "vo": "Which *game* will you be in at *midnight* on New Year's Eve? Comment if a code *doesn't* work, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Volleyball Legends: DAILY_RETURNS (5 Lucky Style Spins), ENCHO_IS_BACK (5 Lucky Style Spins), SERVERS_ARE_SUFFERING (5 Lucky Style Spins), BYE_2026 (5 Lucky Ability Spins) - level 15\n"
              "Anime Incursions: NEWYEARS! (50 Rerolls + 2,000 Gems), GILGBUFF (15,000 New Years Tokens, level 5+) - case-sensitive\n"
              "Fisch: ImSoRed (Fire Nevermoor skin), ImSoGreen (Spectral Nevermoor skin) - you need the Rod of the Nevermoor to use them; listed until December 31, 12 PM ET")
_F = "\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n"
_C = "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work."

UPLOAD = {
 "short1": {"file": "SS_2026-12-29_1900_Short_20LuckySpins", "schedule_ist": "2026-12-29 19:00",
            "title": "20 FREE Lucky Spins! 4 New Volleyball Legends Codes 🏐 #roblox #shorts",
            "description": "4 new Volleyball Legends codes (Update 102):\nDAILY_RETURNS (5 Lucky Style Spins)\nENCHO_IS_BACK (5 Lucky Style Spins)\nSERVERS_ARE_SUFFERING (5 Lucky Style Spins)\nBYE_2026 (5 Lucky Ability Spins)\n\nYou need to be level 15 to redeem. One guide lists January 2 as the end date." + _C + _F + "#roblox #robloxcodes #volleyballlegends #shorts",
            "tags": ["roblox", "roblox codes", "volleyball legends codes", "volleyball legends", "vbl codes", "shorts"]},
 "long": {"file": "SS_2026-12-29_2300_Long_SolsRNGXmas", "schedule_ist": "2026-12-29 23:00",
          "title": "Roblox News Today: Sol's RNG XMAS Auras, Adopt Me Finale & 8 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Sol's RNG has a Christmas update with nine limited auras and a 3rd anniversary luck potion. Adopt Me is heading into its final Christmas weekend with 20% more Gingerbread (guides list January 1 to 4). Brookhaven's New Year event starts December 30, and the Giftsplosion finale is December 31. Plus 8 new codes for Volleyball Legends, Anime Incursions and Fisch.\n\nChapters:\n0:00 Intro\n0:12 Sol's RNG XMAS Update\n0:36 Adopt Me Final Weekend\n0:57 New Year Events\n1:18 Volleyball Legends Codes\n1:28 Anime Incursions Codes\n1:39 Fisch Codes\n1:51 This Week\n\nCodes in this video:\n" + CODES_DESC + _C + " Event times are in Eastern Time and can change." + _F + "#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "sols rng", "sols rng xmas update", "adopt me", "adopt me christmas", "brookhaven new year", "volleyball legends codes", "anime incursions codes", "fisch codes", "giftsplosion"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-30_0100_Short_FreeNewYear", "schedule_ist": "2026-12-30 01:00",
            "title": "FREE Roblox New Year Stuff: 3 Dates to Save! 🎆 #roblox #shorts",
            "description": "3 Roblox dates to save:\nBrookhaven New Year: December 30, 2 PM ET (hourly ball drop, fireworks, free New Year House Party, and New Years 2027 items like a motorbike in the advent calendar)\nGiftsplosion finale: December 31, 12 PM ET (wrap one gift a day until then)\nAdopt Me bonus weekend: guides list January 1 to 4, with 20% more Gingerbread (no official confirmation found yet)\n\nTimes are in Eastern Time and can change." + _F + "#roblox #robloxnews #brookhaven #shorts",
            "tags": ["roblox", "roblox news", "roblox new year", "brookhaven", "giftsplosion", "adopt me", "shorts"]},
 "short3": {"file": "SS_2026-12-30_0300_Short_NewYearCodes", "schedule_ist": "2026-12-30 03:00",
            "title": "FREE Roblox New Year Codes Are Already Live! 🎁 #roblox #shorts",
            "description": "3 New Year codes:\nAnime Incursions: NEWYEARS! (50 Rerolls + 2,000 Gems)\nAnime Incursions: GILGBUFF (15,000 New Years Tokens, level 5+)\nDrop An Egg To The Core: 2027 (listed as 3 Super Lucky Drops + Firework Egg; reward from one guide)\n\nType the codes exactly, including the exclamation mark." + _C + _F + "#roblox #robloxcodes #animeincursions #shorts",
            "tags": ["roblox", "roblox codes", "roblox new year codes", "anime incursions codes", "drop an egg to the core codes", "shorts"]},
}
