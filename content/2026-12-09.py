# Secret Spawn - 9 Dec 2026 content (Wednesday)
# Panel note: code Shorts perform best -> all 3 Shorts are code Shorts (hook = FREE + reward in the first line,
# outro asks viewers to comment if a code doesn't work).
# Sources (checked 8 Dec 2026; devforum.roblox.com, roblox.com, beebom, pockettactics, ggrecon were not fetchable
# from this machine, so web search snippets were used):
#  Spawn Effects: DevForum Announcements "Introducing Spawn Effects" devforum.roblox.com/t/introducing-spawn-effects/5022561
#    (free or paid Plus; 3 Roblox-made effects at launch: Sunring, Violet Vortex, Rising Phoenix; equip in Marketplace >
#    Customize > Animations; free Plus (from Plus Days) must upgrade to paid to keep using them after Dec 9; on by default,
#    devs can turn off per game with Enable Spawn Effects in Studio Avatar Settings; creator-made Spawn Effects to sell on
#    Marketplace planned "in the future") ; leak: x.com/r4y319/status/2122854675254788460
#  Fischmas 2026: Roblox event page (Dec 12 17:00 UTC -> Jan 9 17:00 UTC) per funsoft.app/roblox-christmas/fisch/ ,
#    endgametools.com/en/roblox/news/roblox-christmas-2026 , mobilegaminghub.com/roblox-christmas-events-2026/ ;
#    new North Pole area reached on the Northstar Express, limited Fischmas fish + limited-time rods (u7buy / funsoft).
#    Fisch Advent Calendar Dec 1-31 (progameguides.com/roblox/complete-fisch-advent-calendar-rewards-for-2026/).
#  Sol's RNG x Ado: concert 2 on Sat Dec 12, 17:00-17:10 JST (= ~3 AM ET); bloxodes.com/articles/sols-rng-ado-takeover ,
#    ofzenandcomputing.com/sols-rng-x-ado-collaboration-event/ (5 limited Ado auras tied to the concerts; 4 dates
#    Nov 28, Dec 12, Dec 26, Jan 9) -> said "about three A M Eastern".
#  List: RIVALS Festive Dec 11 9 PM ET (2026-12-07.py), 99 Nights Christmas Dec 12 1 PM ET (2026-12-07.py),
#    Fischmas Dec 12 12 PM ET, DTI Winter Dec 12 11 AM ET (2026-12-08.py).
#  Codes:
#    Overflow WINTERTIME (25 Style Rolls + 25 Passive Rolls + 100 Snowflakes), FROSTFAIR (20 Style + 20 Passive Rolls):
#      progameguides.com/roblox/roblox-overflow-codes/ (Dec 4, [CHRISTMAS]) ; destructoid.com/overflow-codes/ (Dec 5) ;
#      robloxden.com/game-codes/overflow ; techwiser.com/roblox-overflow-codes/ ; overflow.wiki (FROSTFAIR, Dec 5).
#      SORRY4DELAY reported expired ~Dec 4-5 -> not used.
#    Ishin SANTA (75 Rerolls), SNOWY (12,500 Yen), snowman (30 Rerolls); join the Luure group (+ ~1 h playtime):
#      progameguides.com/roblox/ishin-codes/ (Dec 7) ; beebom.com/roblox-ishin-codes/ (Dec 7) ; destructoid.com/ishin-codes/ (Dec 6)
#    Roll a Plant HOHOHO (11x Luck, 5 min), 1KCCU ($20K + 1.5x Luck): destructoid.com/roll-a-plant-codes/ (Dec 5) ;
#      progameguides.com/roblox/roll-a-plant-codes/ (Dec 2026)
#    Eat 1 Million Cookies HAPPYHOLIDAYS (2 Christmas Rolls): ggrecon.com/guides/all-eat-1-million-cookies-codes-to-redeem-free-christmas-rolls/
#      (redeemed in game Dec 1) ; robloxden.com/game-codes/eat-1-million-cookies (code checker active)
#    KILLSTREAK 150KFAVORITES (3 Random Cases; limited redemptions): destructoid.com/killstreak-codes-roblox/ ;
#      gamertweak.com ; techwiser.com/roblox-killstreak-codes/
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("3 FREE WINTER", "white"), ("ROBLOX CODES", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Free* rolls, *luck*, and *Christmas* spins. *Three* new Roblox *codes* just dropped."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "OVERFLOW", "icon": "snowflake", "badge": "NEW",
    "title": "50 FREE ROLLS", "code": "WINTERTIME",
    "vo": "First, *Overflow*. Code *winter time* gives *fifty* free rolls, plus *snowflakes*."},
   {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "ROLL A PLANT", "icon": "dice", "badge": "NEW",
    "title": "11X LUCK BOOST", "code": "HOHOHO",
    "vo": "Next, *Roll a Plant*. Code *ho ho ho* gives *eleven times* luck for *five* minutes."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "EAT 1 MILLION COOKIES", "icon": "cake", "badge": "XMAS",
    "title": "2 CHRISTMAS ROLLS", "code": "HAPPYHOLIDAYS",
    "vo": "And *Eat a Million Cookies*. Code *happy holidays* gives *two* free *Christmas* rolls."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "If a code *doesn't* work, *comment* below and I'll *check* it."},
  ]},
 "short2": {
  "title_lines": [("3 FREE ISHIN", "white"), ("CODES", "yellow")], "tag": "FREE REROLLS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Over *one hundred* free *rerolls* and *yen*! *Ishin* just dropped *three* Christmas codes."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "ISHIN", "icon": "swords", "badge": "BEST ONE",
    "title": "75 FREE REROLLS", "code": "SANTA",
    "vo": "First, code *Santa* gives *seventy five* rerolls."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "ISHIN", "icon": "snowflake", "badge": "NEW",
    "title": "12,500 FREE YEN", "code": "SNOWY",
    "vo": "Next, code *snowy* gives *twelve thousand five hundred* yen."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "ISHIN", "icon": "gift", "badge": "LOWERCASE",
    "title": "30 MORE REROLLS", "code": "snowman",
    "vo": "And *snowman*, in *lowercase*, gives *thirty* more rerolls. Join the game's *group* first."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "What did *you* roll? If a code *doesn't* work, tell me in the *comments*."},
  ]},
 "short3": {
  "title_lines": [("3 CODES STILL", "white"), ("WORKING NOW", "yellow")], "tag": "STILL ACTIVE",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Free* cases, rolls, and *cash*. These *three* Roblox codes *still* work right now."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "orange", "game": "KILLSTREAK", "icon": "crosshair", "badge": "LIMITED",
    "title": "3 FREE CASES", "code": "150KFAVORITES",
    "vo": "First, *Killstreak*. Code *one fifty K favorites* gives *three* random *cases*, but uses are *limited*."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "green", "game": "OVERFLOW", "icon": "fish", "badge": "WINTER",
    "title": "40 FREE ROLLS", "code": "FROSTFAIR",
    "vo": "Next, *Overflow*. Code *frost fair* gives *forty* free *rolls*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "yellow", "game": "ROLL A PLANT", "icon": "tree", "badge": "ACTIVE",
    "title": "$20K + LUCK", "code": "1KCCU",
    "vo": "And *Roll a Plant*. Code *one K C C U* gives *twenty thousand* cash and a *luck* boost."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which one *worked* for you? *Comment* if a code *doesn't*."},
  ]},
}

LONG = {
 "thumb": [("SPAWN EFFECTS", "white"), ("+ 7 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 9",
   "vo": "Here's today's *Roblox news*. *Spawn effects* are here, *Fischmas* has a date, *Sol's RNG* has another *Ado* concert, and I've got *seven* free *codes* from *three* games. Let's go."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "ROBLOX PLUS", "icon": "sparkles", "badge": "NEW",
   "title": "SPAWN EFFECTS",
   "bullets": ["PLAYS WHEN YOU SPAWN IN", "SUNRING, VIOLET VORTEX, RISING PHOENIX", "MARKETPLACE > CUSTOMIZE > ANIMATIONS", "FREE PLUS: UPGRADE AFTER DEC 9"],
   "vo": "Number *one*. Roblox *Plus* members can now equip *spawn effects*, short animations that play when you *join* or *respawn*. There are *three* at launch: *Sunring*, *Violet Vortex*, and *Rising Phoenix*. Free Plus members have to *upgrade* to keep them after *December ninth*. And games can turn them *off*."},
  {"type": "item", "n": 2, "bg": "blue", "acc": "yellow", "game": "FISCH", "icon": "fish", "badge": "DEC 12",
   "title": "FISCHMAS IS COMING",
   "bullets": ["DEC 12, 12 PM ET", "NEW NORTH POLE AREA", "RIDE THE NORTHSTAR EXPRESS", "RUNS TO JAN 9"],
   "vo": "Number *two*. *Fischmas* starts *Saturday*, *December twelfth*, at *noon* Eastern. You ride the *Northstar Express* to a new *North Pole* area, with *limited* fish and rods. It runs until *January ninth*."},
  {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "SOL'S RNG", "icon": "music", "badge": "DEC 12",
   "title": "ADO CONCERT 2",
   "bullets": ["SAT DEC 12, ABOUT 3 AM ET", "LIMITED ADO AURAS", "NEXT: DEC 26 + JAN 9"],
   "vo": "Number *three*. *Sol's RNG* hosts its *second* *Ado* concert on *December twelfth*, at about *three A M* Eastern. The *limited* Ado auras are tied to these *concerts*."},
  {"type": "item", "n": 4, "bg": "green", "acc": "orange", "game": "OVERFLOW", "icon": "snowflake", "badge": "2 CODES",
   "title": "90 FREE ROLLS", "code": "WINTERTIME",
   "bullets": ["WINTERTIME: 50 ROLLS + 100 SNOWFLAKES", "FROSTFAIR: 40 ROLLS"],
   "vo": "Now, *codes*. Number *four*. *Overflow* has *winter time* for *fifty* rolls and *snowflakes*, and *frost fair* for *forty* more."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "yellow", "game": "ISHIN", "icon": "swords", "badge": "3 CODES",
   "title": "105 FREE REROLLS", "code": "SANTA",
   "bullets": ["SANTA: 75 REROLLS", "SNOWY: 12,500 YEN", "snowman: 30 REROLLS", "JOIN THE LUURE GROUP"],
   "vo": "Number *five*. *Ishin* has *Santa* for *seventy five* rerolls, *snowy* for *twelve thousand five hundred* yen, and *snowman* for *thirty* rerolls."},
  {"type": "item", "n": 6, "bg": "red", "acc": "green", "game": "ROLL A PLANT", "icon": "dice", "badge": "2 CODES",
   "title": "FREE LUCK BOOSTS", "code": "HOHOHO",
   "bullets": ["HOHOHO: 11X LUCK (5 MIN)", "1KCCU: $20K + 1.5X LUCK"],
   "vo": "And number *six*. *Roll a Plant* has *ho ho ho* for *eleven times* luck, and *one K C C U* for *twenty thousand* cash."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("RIVALS FESTIVE", "DEC 11"), ("99 NIGHTS CHRISTMAS", "DEC 12"),
            ("FISCHMAS", "DEC 12"), ("DTI WINTER UPDATE", "DEC 12")],
   "vo": "Coming up. *RIVALS Festive* starts *December eleventh*. Then on the *twelfth*, *ninety nine nights* Christmas, *Fischmas*, and the *Dress to Impress* winter update."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH SPAWN", "white"), ("EFFECT IS BEST?", "yellow")],
   "vo": "That's *today's* news. Which *spawn effect* would you pick? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Overflow: WINTERTIME (25 Style Rolls + 25 Passive Rolls + 100 Snowflakes), FROSTFAIR (20 Style Rolls + 20 Passive Rolls)\n"
              "Ishin: SANTA (75 Rerolls), SNOWY (12,500 Yen), snowman (30 Rerolls); join the Luure group first\n"
              "Roll a Plant: HOHOHO (11x Luck for 5 min), 1KCCU ($20K + 1.5x Luck)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-09_1900_Short_WinterCodes", "schedule_ist": "2026-12-09 19:00",
            "title": "3 FREE Winter Roblox Codes Just Dropped ❄️ #roblox #shorts",
            "description": "3 new Roblox codes:\nOverflow: WINTERTIME (25 Style Rolls + 25 Passive Rolls + 100 Snowflakes)\nRoll a Plant: HOHOHO (11x Luck for 5 min)\nEat 1 Million Cookies: HAPPYHOLIDAYS (2 Christmas Rolls)\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "long": {"file": "SS_2026-12-09_2300_Long_NewsToday", "schedule_ist": "2026-12-09 23:00",
          "title": "Roblox News Today: Spawn Effects, Fischmas & 7 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Roblox Plus members can now equip Spawn Effects (Sunring, Violet Vortex and Rising Phoenix) that play when you join or respawn, and free Plus members need to upgrade to keep them after Dec 9; Fischmas starts Saturday, Dec 12 at 12 PM ET with a new North Pole area reached on the Northstar Express and runs to Jan 9; and Sol's RNG hosts its second Ado concert on Dec 12 at about 3 AM ET. Plus 7 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:12 Spawn Effects for Roblox Plus\n0:31 Fischmas 2026 Date\n0:43 Sol\'s RNG Ado Concert 2\n0:54 Overflow, Ishin + Roll a Plant Codes\n1:19 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox spawn effects", "roblox plus", "fischmas 2026", "fisch christmas", "sols rng ado", "overflow codes", "ishin codes", "roll a plant codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-10_0100_Short_IshinCodes", "schedule_ist": "2026-12-10 01:00",
            "title": "3 FREE Ishin Codes for 105 Rerolls 🎅 #roblox #shorts",
            "description": "3 new Ishin codes:\nSANTA (75 Rerolls)\nSNOWY (12,500 Yen)\nsnowman (30 Rerolls; lowercase)\n\nJoin the Luure Roblox group first. Codes are case-sensitive.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-10_0300_Short_StillWorkingCodes", "schedule_ist": "2026-12-10 03:00",
            "title": "3 Roblox Codes That Still Work Right Now 🔥 #roblox #shorts",
            "description": "3 Roblox codes that are still active:\nKILLSTREAK: 150KFAVORITES (3 Random Cases; limited redemptions)\nOverflow: FROSTFAIR (20 Style Rolls + 20 Passive Rolls)\nRoll a Plant: 1KCCU ($20K + 1.5x Luck)\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
}
