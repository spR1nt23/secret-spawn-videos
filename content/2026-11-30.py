# Secret Spawn - 30 Nov 2026 content (Monday, Cyber Monday)
# Sources (checked 29 Nov 2026; devforum, create.roblox.com and sportskeeda were not fetchable from this machine,
# so web search snippets were used):
#  Fisch Minor Update (Nov 28, 2026): two new masteries (Black Fairy: "dispel the fog", Record Breaker: "become the life
#    of the party"), pin important rods in the equipment bag (highest sort priority), Advent Calendar timer started,
#    calendar available Dec 1, 2026; Riskometer 9000 in the Shark Shop. Black Fairy / Record Breaker rods came with
#    Venue Encore (2.08, Oct 31). Daily calendar rewards for 2026 not announced (not given):
#    sportskeeda.com/roblox-news/fisch-minor-update-patch-notes-november-28-2026 ;
#    treyexgaming.com/fisch-new-masteries-update/ ; fischipedia.org/wiki/2.08 ; fischipedia.org/wiki/2.09
#    Fischgiving ends Dec 1 17:00 UTC = 12 PM ET (see 2026-11-26.py)
#  Welcome to Bloxburg Winter season (live Nov 26, 2026 13:00 UTC = 8 AM ET -> Jan 11, 2027 09:00 UTC = 4 AM ET;
#    version 1.45.0): new Skating Spotlight minigame, snow storms give a money boost for Snow Plowing (clear roads to
#    reach the rink and sledding hill), returning winter items / foods / minigames. Winter Carriage only on the fan
#    wiki (not given):
#    roblox.com/events/4677907941014241948 ; heybloxburg.com ; welcome-to-bloxburg.fandom.com/wiki/Changelog ;
#    mobilegaminghub.com/roblox-christmas-events-2026/ ; funsoft.app/roblox-christmas/
#  [Full Release] New APIs to Get Users' In-Game/In-Server Friends Lists (Creator Updates, Nov 23, 2026):
#    Player:GetFriendsInServerAsync (friends in the same server), Player:GetFriendsInUniverseAsync (friends in any place
#    of the experience, with place + server); friends in other games are not included; empty array = none:
#    devforum.roblox.com/t/full-release-new-apis-to-get-users%E2%80%99-in-gamein-server-friends-lists/5002678 ;
#    create.roblox.com/updates
#  List: Fischgiving ends + Fisch Advent Calendar Dec 1; Pass Free Trials Dec 2; Incubator applications due Dec 7;
#    Bloxburg Winter ends Jan 11
#  Codes:
#    Overflow THEUNDERTOW (50 Rolls + 25 Race Rerolls + 2x Mastery; new with the Nov 28 boss update; on the official
#      DevForum update log): destructoid.com/overflow-codes/ (Nov 28) ; overflowcodes.wiki ;
#      progameguides.com/roblox/roblox-overflow-codes/ ;
#      devforum.roblox.com/t/overflow-beta-update-log-nov-28-2026/5008383
#    Racket Rivals TOYS, TURKEY (750 Yen each; new Nov 28): beebom.com/racket-rivals-codes/ ;
#      twinfinite.net/codes/racket-rivals-codes/
#    Survive Your Ideas CHRISTMASSOON (5 Lucky Spins; newest): gamesradar.com/games/survival/survive-your-ideas-codes/ ;
#      destructoid.com/survive-your-ideas-codes/ (Nov 28) ; progameguides.com/roblox/survive-your-ideas-codes/ ;
#      robloxden.com/game-codes/survive-your-ideas
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("FISCH ADVENT", "white"), ("CALENDAR SOON", "yellow")], "tag": "NEW UPDATE",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Fisch* just started a *countdown*, and here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "FISCH", "icon": "gift", "badge": "DEC 1",
    "title": "ADVENT CALENDAR",
    "vo": "Number *one*. The *Advent Calendar* opens on *December first*, and the timer is *live*."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "pink", "game": "FISCH", "icon": "fish", "badge": "NEW",
    "title": "2 NEW MASTERIES",
    "vo": "Number *two*. The *Black Fairy* and *Record Breaker* rods got new *masteries*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "FISCH", "icon": "tag", "badge": "QOL",
    "title": "PIN YOUR RODS",
    "vo": "Number *three*. You can now *pin* your best rods to the *top* of your bag."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT'S YOUR", "white"), ("FAVORITE ROD?", "yellow")],
    "vo": "What's your *favorite* rod right now? Tell me in the *comments*."},
  ]},
 "short2": {
  "title_lines": [("3 CYBER MONDAY", "white"), ("ROBLOX CODES", "yellow")], "tag": "NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* brand new Roblox codes that cost *zero* Robux. Grab them *now*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "green", "game": "OVERFLOW", "icon": "dice", "badge": "NEW BOSS",
    "title": "50 FREE ROLLS", "code": "THEUNDERTOW",
    "vo": "First, *Overflow*. Code *the undertow* gives *fifty* rolls and *race* rerolls."},
   {"type": "item", "n": 2, "bg": "red", "acc": "yellow", "game": "RACKET RIVALS", "icon": "racket", "badge": "NEW",
    "title": "750 FREE YEN", "code": "TURKEY",
    "vo": "Next, *Racket Rivals*. Code *turkey* gives *seven hundred fifty* yen."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "SURVIVE YOUR IDEAS", "icon": "gift", "badge": "NEW",
    "title": "5 LUCKY SPINS", "code": "CHRISTMASSOON",
    "vo": "And *Survive Your Ideas*. Code *christmas soon* gives *five* lucky *spins*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("WORKED?", "yellow")],
    "vo": "Codes can *expire* fast. Which one *worked* for you?"},
  ]},
 "short3": {
  "title_lines": [("BLOXBURG", "white"), ("WINTER IS LIVE", "yellow")], "tag": "NEW SEASON",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Bloxburg* just turned on *winter*. Here are *three* things to *try*."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "BLOXBURG", "icon": "snowflake", "badge": "JAN 11",
    "title": "WINTER UNTIL JAN 11",
    "vo": "Number *one*. The *winter* season is live now and runs until *January eleventh*."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "pink", "game": "BLOXBURG", "icon": "trophy", "badge": "NEW",
    "title": "SKATING SPOTLIGHT",
    "vo": "Number *two*. Try *Skating Spotlight*, a brand new *ice skating* minigame."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "BLOXBURG", "icon": "car", "badge": "BONUS",
    "title": "SNOW STORM CASH",
    "vo": "Number *three*. During *snow storms*, *snow plowing* pays you *extra* money."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("SKATING OR", "white"), ("PLOWING?", "yellow")],
    "vo": "Are you *skating* or *plowing* first? Tell me *below*."},
  ]},
}

LONG = {
 "thumb": [("FISCH ADVENT", "white"), ("+ 4 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "NOV 30",
   "vo": "Here's today's *Roblox news*. *Fisch* started an *advent* countdown, *Bloxburg* turned on *winter*, creators got new *friends* tools, and I've got *four new codes*. Let's go."},
  {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "FISCH", "icon": "gift", "badge": "DEC 1",
   "title": "ADVENT CALENDAR",
   "bullets": ["ADVENT CALENDAR OPENS DEC 1", "BLACK FAIRY + RECORD BREAKER MASTERIES", "PIN RODS IN YOUR BAG", "FISCHGIVING ENDS DEC 1, 12 PM ET"],
   "vo": "Number *one*. A new *Fisch* update on *November twenty eighth* started the *Advent Calendar* timer, and the calendar opens *December first*. The *Black Fairy* and *Record Breaker* rods got new *masteries*. You can also *pin* your best rods to the *top* of your bag, and there's a new *Riskometer nine thousand* in the *Shark Shop*. And *Fischgiving* ends *December first* at *noon* Eastern."},
  {"type": "item", "n": 2, "bg": "blue", "acc": "pink", "game": "BLOXBURG", "icon": "snowflake", "badge": "LIVE",
   "title": "WINTER SEASON",
   "bullets": ["LIVE UNTIL JAN 11", "NEW SKATING SPOTLIGHT MINIGAME", "SNOW STORMS: PLOWING PAYS MORE", "WINTER ITEMS ARE BACK"],
   "vo": "Number *two*. *Bloxburg's* winter season is *live*, and it runs until *January eleventh*. There's a new *Skating Spotlight* minigame on the *ice*. During *snow storms*, *snow plowing* pays *extra*. And classic *winter* items are *back*. Clear the snowy *roads*, and you can reach the *ice rink* and the *sledding hill*."},
  {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "ROBLOX STUDIO", "icon": "friends", "badge": "CREATORS",
   "title": "NEW FRIENDS APIS",
   "bullets": ["FRIENDS IN YOUR SERVER", "FRIENDS ANYWHERE IN YOUR GAME", "FULL RELEASE: NOV 23"],
   "vo": "Number *three*, for *creators*. Two new *APIs* are now fully *released*. One finds a player's friends in the same *server*. The other finds friends anywhere in your *game*, so games can show which *friends* are *playing*. If nobody is there, you simply get an *empty* list."},
  {"type": "item", "n": 4, "bg": "navy", "acc": "green", "game": "OVERFLOW", "icon": "dice", "badge": "1 CODE",
   "title": "50 FREE ROLLS", "code": "THEUNDERTOW",
   "bullets": ["THEUNDERTOW: 50 ROLLS + 25 RACE REROLLS"],
   "vo": "Now, *codes*. Number *four*. *Overflow* has *the undertow* for *fifty* rolls, *race* rerolls, and a *mastery* boost. It dropped with the new *boss* update."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "yellow", "game": "RACKET RIVALS", "icon": "racket", "badge": "2 CODES",
   "title": "1,500 FREE YEN", "code": "TURKEY",
   "bullets": ["TOYS: 750 YEN", "TURKEY: 750 YEN"],
   "vo": "Number *five*. *Racket Rivals* has *toys* and *turkey*, for *seven hundred fifty* yen each. That's *fifteen hundred* yen in total."},
  {"type": "item", "n": 6, "bg": "violet", "acc": "pink", "game": "SURVIVE YOUR IDEAS", "icon": "gift", "badge": "1 CODE",
   "title": "5 LUCKY SPINS", "code": "CHRISTMASSOON",
   "bullets": ["CHRISTMASSOON: 5 LUCKY SPINS"],
   "vo": "And number *six*. *Survive Your Ideas* has *christmas soon* for *five* lucky *spins*. It's the game's *newest* code, so be *quick*."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("FISCH ADVENT CALENDAR", "DEC 1"), ("PASS FREE TRIALS GO LIVE", "DEC 2"),
            ("INCUBATOR DEADLINE", "DEC 7"), ("BLOXBURG WINTER ENDS", "JAN 11")],
   "vo": "Coming up. The *Fisch* advent calendar opens *December first*, pass *free trials* go live *December second*, *Incubator* applications close *December seventh*, and *Bloxburg* winter ends *January eleventh*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT DO YOU WANT", "white"), ("IN THE CALENDAR?", "yellow")],
   "vo": "That's *today's* news. What do you want in the *Fisch* calendar? Tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Overflow: THEUNDERTOW (50 Rolls + 25 Race Rerolls + 2x Mastery boost)\n"
              "Racket Rivals: TOYS (750 Yen), TURKEY (750 Yen)\n"
              "Survive Your Ideas: CHRISTMASSOON (5 Lucky Spins)")

UPLOAD = {
 "short1": {"file": "SS_2026-11-30_1900_Short_FischAdvent", "schedule_ist": "2026-11-30 19:00",
            "title": "Fisch Advent Calendar Is Coming! 🎁 #roblox #shorts",
            "description": "Fisch's Nov 28 update started the Advent Calendar countdown (the calendar opens Dec 1), added new masteries for the Black Fairy and Record Breaker rods, and lets you pin your best rods to the top of your bag. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "long": {"file": "SS_2026-11-30_2300_Long_NewsToday", "schedule_ist": "2026-11-30 23:00",
          "title": "Roblox News Today: Fisch Advent Calendar, Bloxburg Winter & 4 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Fisch's Nov 28 update started the Advent Calendar countdown (the calendar opens Dec 1) and added Black Fairy and Record Breaker masteries plus rod pinning, Welcome to Bloxburg's Winter season is live until Jan 11 with the new Skating Spotlight minigame and extra snow plowing cash during snow storms, and creators got two new friends APIs (GetFriendsInServerAsync and GetFriendsInUniverseAsync). Plus 3 games have 4 new codes.\n\nChapters:\n0:00 Intro\n0:11 Fisch Advent Calendar + New Masteries\n0:34 Bloxburg Winter Season\n0:53 New Friends APIs for Creators\n1:08 Overflow, Racket Rivals + Survive Your Ideas Codes\n1:34 Coming Up + Outro\n\nCodes in this video:\nOverflow: THEUNDERTOW (50 Rolls + 25 Race Rerolls + 2x Mastery boost)\nRacket Rivals: TOYS (750 Yen), TURKEY (750 Yen)\nSurvive Your Ideas: CHRISTMASSOON (5 Lucky Spins)\n\nCodes may expire at any time, so redeem them fast! Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate #robloxstudio",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "fisch", "fisch advent calendar", "fisch update", "bloxburg", "bloxburg winter update", "roblox friends api", "overflow codes", "racket rivals codes", "survive your ideas codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-01_0100_Short_CyberMondayCodes", "schedule_ist": "2026-12-01 01:00",
            "title": "3 Free Roblox Codes for Cyber Monday 💻 #roblox #shorts",
            "description": "3 Roblox codes:\nOverflow: THEUNDERTOW (50 Rolls + 25 Race Rerolls + 2x Mastery boost)\nRacket Rivals: TURKEY (750 Yen)\nSurvive Your Ideas: CHRISTMASSOON (5 Lucky Spins)\n\nCodes may expire at any time, so redeem them fast!\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-01_0300_Short_BloxburgWinter", "schedule_ist": "2026-12-01 03:00",
            "title": "Bloxburg Winter Is Finally Here! ❄️ #roblox #shorts",
            "description": "Welcome to Bloxburg's Winter season is live until Jan 11 (4 AM ET). Try the new Skating Spotlight ice skating minigame, and plow snow during snow storms for extra money. Classic winter items are back too. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
}
