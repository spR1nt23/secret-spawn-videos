# Secret Spawn - 31 Dec 2026 content (Thursday, New Year's Eve)
# Panel note: code or FREE in the first frame; reward in the first sentence; popular games + calendar; outro asks for codes that don't work.
# short1 codes (3 games), short2 Build an Engine free firework skin + 2 codes, short3 three free New Year's Day rewards.
# Sources (checked 30 Dec 2026; sites were not fetchable from this machine, so web search snippets were used; no code was tried in game):
#  Mugen 2027SOON (15 Lucky Spins, 50K Yen): beebom (Dec 29), progameguides (Dec 28). ICEISCOMING (10 Lucky Spins, 25K Yen): destructoid, beebom, progameguides.
#    ITSICETIME (10 Lucky Spins, 20K Yen): beebom, progameguides. Pure Pure Roblox group needed (destructoid, games.gg, robloxden).
#    JAPANDAYZ3 (12 spins, 60K Yen): progameguides only -> not used.
#  Operation Z-Day 15KDC (2 Elite Implant Cases, 30,000 Credits): beebom, destructoid, games.gg, dexerto (Dec 28).
#    1MFAVORITES (1 Mythic + 1 Elite Implant Case): dexerto, games.gg, beebom.
#  Heaven Incremental NEWYEARSOON (150,000x Title Luck, 1 roll): beebom (Dec 29), gamerant, destructoid, progameguides, rosenberryrooms.
#  Build an Engine: roblox.com game page (event "New Year's Update, Firework Skin & 2x Cash", Dec 31; code HAPPYHOLIDAYS = 2x coins),
#    outputlag + buildanengine.wiki (play on Dec 31 = firework exhaust skin; 2x cash Jan 1; window Dec 31 6 AM ET - Jan 1 6 AM ET).
#    1MVISITS (Race Crate): ggrecon, destructoid, buildanengine.wiki (gamerant says 2x coins). 5MVISITS reward disagrees -> not used.
#  Toilet Tower Defense New Years event: roblox.com page (free crates, starts Dec 31, 11 AM PT = 2 PM ET), outputlag (ends Jan 1, 11:59 PM ET).
#  Grow a Planet: roblox.com event page "New Year 2027" + badge (free 2027 Celestial Aura), outputlag (Dec 31 12 PM ET - Jan 3 6:59 PM ET).
#  Grow a Garden: tree harvest Jan 1, 4:30 PM ET: outputlag (moved from Dec 26, "looks like"), fandom wiki. Next update Jan 2, 4:30 PM ET: roblox.com page, wiki, nerdschalk.
#  Brookhaven: roblox.com event page "HAPPY NEW YEAR!", nerdschalk, outputlag, endgametools: Dec 30 2 PM ET - Jan 7; hourly ball drop at the Winter Festival.
#  Steal An Egg biome Jan 2, 10 AM ET: roblox.com, outputlag.
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("15 FREE", "yellow"), ("LUCKY SPINS", "white")], "tag": "3 GAMES, 3 CODES", "code": "2027SOON",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "This *new* code gives you *fifteen* free lucky spins! And *two* more games have codes too."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "MUGEN", "icon": "ticket", "badge": "NEW",
    "title": "15 LUCKY SPINS", "code": "2027SOON",
    "vo": "In *Mugen*, join the *Pure Pure* group, then type *twenty twenty seven soon*, in numbers. You get *yen* too."},
   {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "OPERATION Z-DAY", "icon": "wallet", "badge": "FREE",
    "title": "30,000 CREDITS", "code": "15KDC",
    "vo": "*Operation Z Day*. Type *fifteen K D C* for *thirty thousand* credits."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "HEAVEN INCREMENTAL", "icon": "sparkles", "badge": "1 ROLL",
    "title": "150,000X TITLE LUCK", "code": "NEWYEARSOON",
    "vo": "And in *Heaven Incremental*, *new year soon* gives *one* roll with *huge* title luck."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "If a code *doesn't* work, *comment* which one. Now go *spin*!"},
  ]},
 "short2": {
  "title_lines": [("FREE SKIN", "yellow"), ("PLAY DEC 31", "white")], "tag": "BUILD AN ENGINE",
  "scenes": [
   {"type": "intro", "bg": "red", "acc": "yellow",
    "vo": "Play this game on *New Year's Eve* and you get a *free* firework skin!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "BUILD AN ENGINE", "icon": "firework", "badge": "DEC 31",
    "title": "FREE FIREWORK EXHAUST",
    "vo": "It's *Build an Engine*. Guides say you just *join* on December *thirty first*. Wait until tomorrow, and you could *miss* it."},
   {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "BUILD AN ENGINE", "icon": "bolt", "badge": "30 MIN",
    "title": "2X COINS", "code": "HAPPYHOLIDAYS",
    "vo": "While you're there, open *settings* and type *happy holidays*, one word, for *double* coins."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "BUILD AN ENGINE", "icon": "car", "badge": "FREE",
    "title": "RACE CRATE", "code": "1MVISITS",
    "vo": "Then *one M visits*. Most guides list that as a free *race crate*."},
   {"type": "outro", "bg": "red", "acc": "yellow", "q": [("DID YOU GET", "white"), ("THE SKIN?", "yellow")],
    "vo": "Did you get the *skin*? And *comment* if a code doesn't work!"},
  ]},
 "short3": {
  "title_lines": [("3 FREE", "yellow"), ("2027 REWARDS", "white")], "tag": "NEW YEAR'S DAY",
  "scenes": [
   {"type": "intro", "bg": "blue", "acc": "yellow",
    "vo": "*Free* crates, a *free* aura, and a giant tree full of *rewards*, all on *New Year's Day*!"},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "yellow", "game": "TOILET TOWER DEFENSE", "icon": "gift", "badge": "ENDS JAN 1",
    "title": "FREE CRATES",
    "vo": "*Toilet Tower Defense* is giving out *free* crates. One guide says it ends January *first*."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "pink", "game": "GROW A PLANET", "icon": "planet", "badge": "UNTIL JAN 3",
    "title": "FREE 2027 AURA",
    "vo": "*Grow a Planet* has a free *twenty twenty seven* aura. You've got until January *third*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "GROW A GARDEN", "icon": "tree", "badge": "JAN 1",
    "title": "HARVEST YOUR TREE",
    "vo": "And in *Grow a Garden*, guides expect the *Christmas tree* harvest January *first*. *Bigger* tree, *better* rewards."},
   {"type": "outro", "bg": "blue", "acc": "yellow", "q": [("HOW BIG IS", "white"), ("YOUR TREE?", "yellow")],
    "vo": "So, how *big* is your tree? *Comment* the size!"},
  ]},
}

LONG = {
 "thumb": [("BALL DROPS HOURLY!", "white"), ("+ 7 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("FREE NEW YEAR STUFF", "white"), ("+ 7 NEW CODES", "yellow")], "tag": "DEC 31",
   "vo": "*Brookhaven* is dropping a New Year ball every *single* hour, *Grow a Garden* trees are almost ready, and I've got *seven* codes for you. Here's today's Roblox news."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "BROOKHAVEN", "icon": "firework", "badge": "UNTIL JAN 7",
   "title": "BALL DROP EVERY HOUR",
   "bullets": ["WINTER FESTIVAL, ON THE HOUR", "FIREWORKS AFTER EVERY DROP", "FREE NEW YEAR PARTY HOUSE", "MOTORBIKE IN THE CALENDAR"],
   "vo": "Number *one*. You don't have to stay up until *midnight*. Head to the *Winter Festival* in Brookhaven, and guides say the ball drops every *hour*, with *fireworks* right after. The party house is *free*, and the advent calendar has New Year items, including a *motorbike*. It's scheduled to run until January *seventh*."},
  {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "GROW A GARDEN", "icon": "tree", "badge": "JAN 1",
   "title": "TREE HARVEST DAY",
   "bullets": ["EXPECTED JAN 1, 4:30 PM ET", "IT ALREADY MOVED ONCE", "BIGGER TREE, BETTER REWARDS", "NEXT UPDATE: JAN 2, 4:30 PM ET"],
   "vo": "Number *two*. If you've been growing the *Christmas tree* in Grow a Garden, get ready. The harvest already moved *once*, and guides now expect it January *first*, at *four thirty* PM Eastern. A *bigger* tree means better rewards, so use your *Wonder Watering Cans* first. The next *update* is listed for the day after."},
  {"type": "item", "n": 3, "bg": "blue", "acc": "orange", "game": "FREE 2027 REWARDS", "icon": "gift", "badge": "FREE",
   "title": "3 GAMES, 3 FREEBIES",
   "bullets": ["TOILET TOWER DEFENSE: CRATES", "GROW A PLANET: 2027 AURA", "BUILD AN ENGINE: FIREWORK SKIN", "FOR THE SKIN: PLAY ON DEC 31"],
   "vo": "Number *three*, free stuff. *Toilet Tower Defense* has free *crates* in its New Year event. *Grow a Planet* has a twenty twenty seven *aura*, until January *third*. And *Build an Engine* has a *firework* skin. Guides say you have to play on December *thirty first* to get it, so do that one *today*."},
  {"type": "item", "n": 4, "bg": "violet", "acc": "yellow", "game": "MUGEN", "icon": "ticket", "badge": "3 CODES",
   "title": "35 LUCKY SPINS", "code": "2027SOON",
   "bullets": ["2027SOON: 15 SPINS + 50K YEN", "ICEISCOMING: 10 SPINS + 25K YEN", "ITSICETIME: 10 SPINS + 20K YEN"],
   "vo": "Now, *codes*. Number *four*. *Mugen* has *three*, for *thirty five* lucky spins in total. Join the *Pure Pure* group first, or they won't work."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "green", "game": "OPERATION Z-DAY", "icon": "wallet", "badge": "2 CODES",
   "title": "30,000 FREE CREDITS", "code": "15KDC",
   "bullets": ["15KDC: 30K CREDITS + 2 CASES", "1MFAVORITES: MYTHIC + ELITE CASE"],
   "vo": "Number *five*. *Operation Z Day* has *two*. The first gives *thirty thousand* credits, and the second gives a *mythic* implant case."},
  {"type": "item", "n": 6, "bg": "red", "acc": "yellow", "game": "BUILD AN ENGINE", "icon": "car", "badge": "2 CODES",
   "title": "2X COINS + RACE CRATE", "code": "HAPPYHOLIDAYS",
   "bullets": ["HAPPYHOLIDAYS: 2X COINS, 30 MIN", "1MVISITS: RACE CRATE"],
   "vo": "Number *six*. Grabbing that firework skin? *Build an Engine* has *two* codes. One is *double* coins, and most guides list the other as a *race crate*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "THIS WEEKEND",
   "rows": [("GROW A GARDEN TREE", "JAN 1, 4:30 PM ET"), ("TTD FREE CRATES END", "JAN 1, 11:59 PM ET"),
            ("STEAL AN EGG BIOME", "JAN 2, 10 AM ET"), ("GROW A GARDEN UPDATE", "JAN 2, 4:30 PM ET")],
   "vo": "Save these *dates*. The garden tree and the last *free crates* are January *first*. Then January *second* is big: the *Steal An Egg* biome in the morning, and *Grow a Garden* in the afternoon."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH GAME WINS", "white"), ("2027?", "yellow")],
   "vo": "Which game will be the *biggest* in *twenty twenty seven*? Comment it, and tell me if a code *doesn't* work. *Subscribe* to *Secret Spawn*, and see you next *year*."},
 ]}

CODES_DESC = ("Mugen: 2027SOON (15 Lucky Spins, 50,000 Yen), ICEISCOMING (10 Lucky Spins, 25,000 Yen), ITSICETIME (10 Lucky Spins, 20,000 Yen) - join the Pure Pure Roblox group first\n"
              "Operation Z-Day: 15KDC (2 Elite Implant Cases, 30,000 Credits), 1MFAVORITES (1 Mythic Implant Case, 1 Elite Implant Case)\n"
              "Build an Engine: HAPPYHOLIDAYS (2x Coins for 30 minutes), 1MVISITS (Race Crate, according to most guides)")
_F = "\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n"
_C = "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work."

UPLOAD = {
 "short1": {"file": "SS_2026-12-31_1900_Short_2027SoonCode", "schedule_ist": "2026-12-31 19:00",
            "title": "15 FREE Lucky Spins! 3 New Year Roblox Codes 🎆 #roblox #shorts",
            "description": "3 games, 3 codes:\nMugen: 2027SOON (15 Lucky Spins, 50,000 Yen) - join the Pure Pure Roblox group first\nOperation Z-Day: 15KDC (2 Elite Implant Cases, 30,000 Credits)\nHeaven Incremental: NEWYEARSOON (150,000x Title Luck for 1 roll)\n\nType the codes exactly as shown. Codes and rewards come from current code lists." + _C + _F + "#roblox #robloxcodes #mugen #shorts",
            "tags": ["roblox", "roblox codes", "mugen codes", "operation z-day codes", "heaven incremental codes", "roblox new year", "shorts"]},
 "long": {"file": "SS_2026-12-31_2300_Long_BrookhavenBallDrop", "schedule_ist": "2026-12-31 23:00",
          "title": "Roblox News Today: Brookhaven Ball Drop, Grow a Garden Tree & 7 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Brookhaven's New Year event has a ball drop every hour and a free party house, scheduled until January 7. Guides expect the Grow a Garden Christmas tree harvest on January 1 at 4:30 PM ET (the date already moved once). Toilet Tower Defense, Grow a Planet and Build an Engine have free New Year rewards. Plus 7 new codes for Mugen, Operation Z-Day and Build an Engine.\n\nChapters:\n0:00 Intro\n0:11 Brookhaven Ball Drop\n0:30 Grow a Garden Tree\n0:50 Free 2027 Rewards\n1:07 Mugen, Operation Z-Day + Build an Engine Codes\n1:34 This Weekend\n\nCodes in this video:\n" + CODES_DESC + _C + " Event times are in Eastern Time, come from event pages and game guides, and can change." + _F + "#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "brookhaven", "brookhaven new year", "grow a garden", "grow a garden christmas tree", "toilet tower defense", "build an engine codes", "mugen codes", "operation z-day codes", "roblox new year 2027"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2027-01-01_0100_Short_FreeFireworkSkin", "schedule_ist": "2027-01-01 01:00",
            "title": "FREE Firework Skin If You Play on Dec 31! 🎇 #roblox #shorts",
            "description": "Build an Engine New Year's update: guides say you get the firework exhaust skin by playing on December 31 (the event is listed until January 1, 6 AM ET). Players who join on December 31 also get 2x cash on January 1.\n\nCodes (Settings menu):\nHAPPYHOLIDAYS (2x Coins for 30 minutes)\n1MVISITS (Race Crate, according to most guides)" + _C + _F + "#roblox #robloxcodes #buildanengine #shorts",
            "tags": ["roblox", "roblox codes", "build an engine codes", "build an engine", "roblox new year", "shorts"]},
 "short3": {"file": "SS_2027-01-01_0300_Short_Free2027Rewards", "schedule_ist": "2027-01-01 03:00",
            "title": "3 FREE Roblox Rewards for New Year's Day 🎁 #roblox #shorts",
            "description": "Free New Year rewards:\nToilet Tower Defense: free crates in the New Year event (one guide lists the end as January 1, 11:59 PM ET)\nGrow a Planet: free 2027 aura (until January 3, 6:59 PM ET)\nGrow a Garden: Christmas tree harvest expected January 1 at 4:30 PM ET (date from guides; it already moved once)\n\nTimes are in Eastern Time and can change." + _F + "#roblox #robloxnews #growagarden #shorts",
            "tags": ["roblox", "roblox news", "grow a garden", "toilet tower defense", "grow a planet", "roblox new year", "shorts"]},
}
