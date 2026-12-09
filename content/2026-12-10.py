# Secret Spawn - 10 Dec 2026 content (Thursday)
# Panel note: code Shorts perform best -> all 3 Shorts are code Shorts (hook = FREE + reward in the first line,
# outro asks viewers to comment if a code doesn't work). Long video leads with the Riot Games launch.
# Sources (checked 9 Dec 2026; devforum.roblox.com, about.roblox.com, techcrunch, progameguides, destructoid,
# beebom, ggrecon, robloxden were not fetchable from this machine, so web search snippets were used):
#  Riot Games on Roblox: about.roblox.com/newsroom/2026/12/new-riot-games-titles-now-available-on-roblox ;
#    x.com/riotgames/status/2130029674566947321 ; esports.gg/news/roblox-league-tft-games-riot/ ;
#    invenglobal.com/articles/29676/... ; pocketgamer.biz/riot-games-brings-league-of-legends-and-teamfight-tactics-to-roblox/
#    (built with Twin Atlas, out Wed Dec 9, free, mobile/PC/console. Wreck the Nexus: ARAM-style, one smaller lane,
#    automatic scaling, 12 champions incl. Jinx, Vi, Ahri, Lux, Garen, Yasuo; Nexus floats to the middle if nobody
#    breaks through. Spatula Smackdown: simplified TFT auto battler, no items, carousel is the only shop, giant spatula.
#    Riot: no long-term decision on the future yet.)
#  Roblox Build (AI game maker) US rollout Dec 8: techcrunch.com/2026/12/08/roblox-brings-its-ai-game-creation-tool-build-to-the-us/ ;
#    unite.ai ; ai.info/news/roblox-build-ai-game-creation-us-rollout ; thebrief.news (age-verified players 9+, phased,
#    global rollout planned 2027; focuses on 2D / 2.5D, 3D later; 1.3M players published 300K+ games in test countries).
#  List: RIVALS Festive Dec 11 9 PM ET (2026-12-07.py), Dandy's World Christmas Dec 11 (2026-12-08.py),
#    99 Nights Christmas Dec 12 1 PM ET (2026-12-07.py), Fischmas Dec 12 12 PM ET (2026-12-09.py).
#  Codes:
#    Last Stop ITSBEGINNINGTOLOOKALOTLIKECHRISTMAS (700 Tickets, NEW Dec 6): tryhardguides.com/last-stop-codes/ ;
#      progameguides.com/roblox/last-stop-codes/ [Christmas Event]. ILOVELASTSTOP (700), THEOCEANISBACK! (600),
#      CUTIES! (500): progameguides, tryhardguides, ofzenandcomputing.com/last-stop-codes/ . Level 5 needed.
#    Hide & Block MERRYCHRISTMAS, 5MVISITS: listed on the game's own Roblox page (Christmas update notes) +
#      ggrecon.com/guides/all-hide-block-codes-to-redeem-free-rewards/ + thebasedotaku.com/codes/hide-block/
#      (250 / 200 Coins per one source only -> said "free coins"). Join the Hide & Block group first.
#    Roll a Stickman RANKED: ggrecon (redeemed in game Dec 3), destructoid, supercheats, gamesradar, pockettactics
#      (roll count differs 400-1,700 -> said "free rolls"; all agree on 5 Trait Rerolls + 10 Card Tomes + potions + 2 crates).
#    Chasing GoodbyeOldShadow (3 Rolls, NEW), UPD7 (5 Rolls): progameguides.com/roblox/roblox-chasing-codes/ (Dec 4) ;
#      destructoid.com/roblox-chasing-codes/ ; tryhardguides.com/chasing-codes/ (Upd 7).
#    Not used: Overflow 7777LIKES (expired Dec 4), Kizuna SNOWUPDATE (expires Dec 10), The Forge HOTFIXDUNGEONS (status conflicting).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("3 FREE CHRISTMAS", "white"), ("ROBLOX CODES", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Free* tickets, *coins*, and *rerolls*. *Three* new Christmas *codes* just dropped."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "LAST STOP", "icon": "ticket", "badge": "NEW",
    "title": "700 FREE TICKETS", "code": "ITSBEGINNINGTOLOOKALOTLIKECHRISTMAS",
    "vo": "First, *Last Stop*. Type *it's beginning to look a lot like Christmas*, as one word, for *seven hundred* tickets."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "HIDE & BLOCK", "icon": "blocks", "badge": "XMAS",
    "title": "FREE COINS", "code": "MERRYCHRISTMAS",
    "vo": "Next, *Hide and Block*. Code *merry Christmas* gives free *coins*. Join the *group* first."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "ROLL A STICKMAN", "icon": "dice", "badge": "HUGE",
    "title": "5 TRAIT REROLLS", "code": "RANKED",
    "vo": "And *Roll a Stickman*. Code *ranked* gives free *rolls*, *potions*, and *five* trait rerolls."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "If a code *doesn't* work, *comment* below and I'll *check* it."},
  ]},
 "short2": {
  "title_lines": [("3 CODES YOU", "white"), ("MISSED", "yellow")], "tag": "FREE ROLLS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Free* rolls and *coins*! These *three* Roblox codes are *easy* to miss."},
   {"type": "item", "n": 1, "bg": "violet", "acc": "pink", "game": "CHASING", "icon": "binoculars", "badge": "CASE MATTERS",
    "title": "3 FREE ROLLS", "code": "GoodbyeOldShadow",
    "vo": "First, *Chasing*. Code *goodbye old shadow* gives *three* free *rolls*."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "yellow", "game": "CHASING", "icon": "bolt", "badge": "UPDATE 7",
    "title": "5 MORE ROLLS", "code": "UPD7",
    "vo": "Next, code *U P D seven* gives *five* more *rolls*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "green", "game": "HIDE & BLOCK", "icon": "blocks", "badge": "5M VISITS",
    "title": "FREE COINS", "code": "5MVISITS",
    "vo": "And *Hide and Block*. Code *five M visits* gives free *coins*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did you *catch* these? If a code *doesn't* work, tell me in the *comments*."},
  ]},
 "short3": {
  "title_lines": [("1,800 FREE", "white"), ("TICKETS", "yellow")], "tag": "LAST STOP",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Eighteen hundred* free *tickets*! These *three* Last Stop codes *still* work."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "LAST STOP", "icon": "ticket", "badge": "BEST ONE",
    "title": "700 FREE TICKETS", "code": "ILOVELASTSTOP",
    "vo": "First, code *I love Last Stop* gives *seven hundred* tickets."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "green", "game": "LAST STOP", "icon": "fish", "badge": "ADD !",
    "title": "600 FREE TICKETS", "code": "THEOCEANISBACK!",
    "vo": "Next, *the ocean is back*, with an *exclamation mark*, gives *six hundred*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "LAST STOP", "icon": "gift", "badge": "ADD !",
    "title": "500 FREE TICKETS", "code": "CUTIES!",
    "vo": "And *cuties*, with an *exclamation mark*, gives *five hundred*. You need *level five*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "What will you *buy* first? *Comment* if a code *doesn't* work."},
  ]},
}

LONG = {
 "thumb": [("LEAGUE ON ROBLOX", "white"), ("+ 6 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 10",
   "vo": "Here's today's *Roblox news*. *Riot Games* just launched *League of Legends* and *TFT* games on Roblox, the *AI* game maker *Build* hit the *U S*, and I've got *six* free *codes* from *three* games. Let's go."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "RIOT GAMES", "icon": "swords", "badge": "OUT NOW",
   "title": "WRECK THE NEXUS",
   "bullets": ["LEAGUE OF LEGENDS ON ROBLOX", "ARAM-STYLE, ONE SMALL LANE", "12 CHAMPIONS: JINX, AHRI, YASUO...", "FREE ON PHONE, PC + CONSOLE"],
   "vo": "Number *one*. *Riot Games* launched *League of Legends: Wreck the Nexus* on Roblox. It's an *ARAM* style mode with *one* smaller lane and *twelve* champions, like *Jinx*, *Ahri*, and *Yasuo*. If nobody breaks through, the *Nexus* floats to the *middle*, so every match *ends*."},
  {"type": "item", "n": 2, "bg": "violet", "acc": "yellow", "game": "RIOT GAMES", "icon": "trophy", "badge": "OUT NOW",
   "title": "SPATULA SMACKDOWN",
   "bullets": ["TEAMFIGHT TACTICS ON ROBLOX", "SIMPLE AUTO BATTLER, NO ITEMS", "CAROUSEL IS THE ONLY SHOP", "BUILT WITH TWIN ATLAS"],
   "vo": "Number *two*. The second Riot game is *Teamfight Tactics: Spatula Smackdown*. It's a *simpler* auto battler with *no items*, and you smack rivals with a *giant spatula*. Both games are *free*, and Riot says it hasn't decided their *long-term* future yet."},
  {"type": "item", "n": 3, "bg": "blue", "acc": "green", "game": "ROBLOX BUILD", "icon": "sparkles", "badge": "U.S.",
   "title": "AI GAME MAKER",
   "bullets": ["ROLLING OUT IN THE U.S.", "AGE-CHECKED PLAYERS 9+", "2D + 2.5D GAMES FOR NOW", "WORLDWIDE IN 2027"],
   "vo": "Number *three*. *Build*, Roblox's *AI* tool that makes a game from a *prompt*, started rolling out in the *United States*. You need a completed *age check*, and you must be *nine* or older. It makes *2D* games for now, and the *worldwide* launch is planned for *twenty twenty seven*."},
  {"type": "item", "n": 4, "bg": "red", "acc": "yellow", "game": "LAST STOP", "icon": "ticket", "badge": "2 CODES",
   "title": "1,400 FREE TICKETS", "code": "ITSBEGINNINGTOLOOKALOTLIKECHRISTMAS",
   "bullets": ["NEW XMAS CODE: 700 TICKETS", "ILOVELASTSTOP: 700 TICKETS", "REACH LEVEL 5 FIRST"],
   "vo": "Now, *codes*. Number *four*. *Last Stop* has the new Christmas code *it's beginning to look a lot like Christmas*, and *I love Last Stop*. Each one gives *seven hundred* tickets."},
  {"type": "item", "n": 5, "bg": "green", "acc": "orange", "game": "HIDE & BLOCK", "icon": "blocks", "badge": "2 CODES",
   "title": "FREE COINS", "code": "MERRYCHRISTMAS",
   "bullets": ["MERRYCHRISTMAS: FREE COINS", "5MVISITS: FREE COINS", "JOIN THE GAME'S GROUP"],
   "vo": "Number *five*. *Hide and Block* has *merry Christmas* and *five M visits* for free *coins*. Join the game's *group* first."},
  {"type": "item", "n": 6, "bg": "maroon", "acc": "pink", "game": "CHASING", "icon": "binoculars", "badge": "2 CODES",
   "title": "8 FREE ROLLS", "code": "GoodbyeOldShadow",
   "bullets": ["GoodbyeOldShadow: 3 ROLLS", "UPD7: 5 ROLLS"],
   "vo": "And number *six*. *Chasing* has *goodbye old shadow* for *three* rolls, and *U P D seven* for *five* more."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("RIVALS FESTIVE", "DEC 11"), ("DANDY'S WORLD CHRISTMAS", "DEC 11"),
            ("99 NIGHTS CHRISTMAS", "DEC 12"), ("FISCHMAS", "DEC 12")],
   "vo": "Coming up. *RIVALS Festive* and *Dandy's World* Christmas start *December eleventh*. Then *ninety nine nights* Christmas and *Fischmas* land on the *twelfth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WILL YOU PLAY", "white"), ("LEAGUE ON ROBLOX?", "yellow")],
   "vo": "That's *today's* news. Will you try *League* on Roblox? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Last Stop: ITSBEGINNINGTOLOOKALOTLIKECHRISTMAS (700 Tickets), ILOVELASTSTOP (700 Tickets); reach level 5 first\n"
              "Hide & Block: MERRYCHRISTMAS (free Coins), 5MVISITS (free Coins); join the Hide & Block group first\n"
              "Chasing: GoodbyeOldShadow (3 Rolls), UPD7 (5 Rolls)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-10_1900_Short_ChristmasCodes", "schedule_ist": "2026-12-10 19:00",
            "title": "3 FREE Christmas Roblox Codes Just Dropped 🎄 #roblox #shorts",
            "description": "3 new Roblox Christmas codes:\nLast Stop: ITSBEGINNINGTOLOOKALOTLIKECHRISTMAS (700 Tickets; level 5)\nHide & Block: MERRYCHRISTMAS (free Coins; join the group first)\nRoll a Stickman: RANKED (free Rolls, 2 Crates, Potions, 5 Trait Rerolls, 10 Card Tomes)\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "long": {"file": "SS_2026-12-10_2300_Long_NewsToday", "schedule_ist": "2026-12-10 23:00",
          "title": "Roblox News Today: League of Legends, Build AI & 6 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Riot Games launched two free Roblox games built with Twin Atlas: League of Legends: Wreck the Nexus, an ARAM-style mode with one smaller lane and 12 champions, and Teamfight Tactics: Spatula Smackdown, a simpler auto battler with no items. Both are out now on phone, PC and console. Roblox also started rolling out Build, its AI game maker, in the US for age-checked players 9 and up, with a worldwide launch planned for 2027. Plus 6 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:14 League of Legends: Wreck the Nexus\n0:31 TFT: Spatula Smackdown\n0:47 Roblox Build Comes to the US\n1:05 Last Stop, Hide & Block + Chasing Codes\n1:30 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "league of legends roblox", "wreck the nexus", "spatula smackdown", "tft roblox", "roblox build", "roblox ai", "last stop codes", "hide and block codes", "chasing codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-11_0100_Short_MissedCodes", "schedule_ist": "2026-12-11 01:00",
            "title": "3 Sneaky Roblox Codes You Missed This Week 👀 #roblox #shorts",
            "description": "3 Roblox codes you might have missed:\nChasing: GoodbyeOldShadow (3 Rolls)\nChasing: UPD7 (5 Rolls)\nHide & Block: 5MVISITS (free Coins; join the group first)\n\nCodes are case-sensitive.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-11_0300_Short_LastStopCodes", "schedule_ist": "2026-12-11 03:00",
            "title": "1,800 FREE Tickets With These Last Stop Codes 🎟️ #roblox #shorts",
            "description": "3 Last Stop codes that still work:\nILOVELASTSTOP (700 Tickets)\nTHEOCEANISBACK! (600 Tickets)\nCUTIES! (500 Tickets)\n\nYou need to reach level 5 to redeem codes. Type the ! exactly.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
}
