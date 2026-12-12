# Secret Spawn - 13 Dec 2026 content (Sunday)
# Panel note: code Shorts perform best -> short1 + short3 are code Shorts (hook = FREE + reward in the first line,
# outro asks viewers to comment if a code doesn't work); short2 is the news Short (Fischmas is live).
# Long title follows the best performer pattern: concrete game + concrete update + code count.
# Sources (checked 12 Dec 2026; devforum.roblox.com, destructoid, rocodes and most code sites were not fetchable
# from this machine, so web search snippets were used):
#  Fischmas: roblox.com/events/3934954371988718352 ("Fischmas - Fisch [ADVENT]", official event card) + funsoft.app/roblox-christmas/fisch/
#    + beebom.com/fisch-fischmas-2026-update-countdown/ + voxelupdates.com/articles/fisch-fischmas-2026-preview/ :
#    Dec 12 17:00 UTC = 12 PM ET -> Jan 9 2027 17:00 UTC; North Pole area reached by the Northstar Express, limited Fischmas
#    fish, limited-time rods, Christmas rewards. Fish/rod names and prices NOT confirmed -> not named. Advent Calendar runs
#    Dec 1-31 (2026-12-06 set).
#  Free-form creation 16+: devforum.roblox.com/t/weekly-recap-december-7-december-11-2026/5027988 (announced Dec 10):
#    games that let players publish free-form creation (incl. AssetService:PromptCreatePlatformContentAsync) are limited to
#    players 16+; creators must disclose it in the maturity questionnaire or remove the feature; Roblox is exploring stronger
#    moderation, update early next year. + create.roblox.com/docs/production/promotion/content-ratings (definition:
#    freehand drawing/painting/writing/spray paint; building houses or outfits from 3D assets does NOT count).
#  2D tools: x.com/RobloxCreators/status/2130351031502487969 (Dec 8: AnimatedImage, 2D Particles, Orthographic Camera
#    "now in Studio Beta") + devforum "Be Part of What's Next for 2D on Roblox" + Weekly Recap Dec 7-11. Studio only.
#  List: reserved-server friend joins Dec 14 (2026-12-12 set), Brookhaven Winter Festival Dec 18 2 PM ET (2026-12-12 set),
#    RIVALS Festive Dec 11 9 PM ET -> Jan 8 (roblox.com/events/8780362138716471913), Fischmas end Jan 9 12 PM ET.
#  Codes:
#    Toilet Tower Defense ChristmasXP (2x Level XP boost; progameguides says 2x Luck -> said "XP boost" only as most sources),
#      200FreePresents (200 Presents, first 10,000 uses): progameguides.com/roblox/roblox-toilet-tower-defense-codes/ (Dec 9),
#      mrguider.org/roblox-codes/toilet-tower-defense-codes-wiki/ (added Dec 8), gamemonday.com. Case-sensitive.
#    Roll a Username BUGFIX2 (1,000 Luck Tickets + 3 Bonus Daily Spins + money boost): ggrecon.com (redeemed in-game Dec 11),
#      robloxden.com/game-codes/roll-a-username, mrguider.org (Dec 11).
#    Voxel Gun 1MVISITS (Coins + Gems + Spins; new Dec 10): destructoid.com/voxel-gun-codes-roblox/ (Dec 11), twinfinite,
#      mrguider; CHRISTMAS (50 Coins + 25 Gems): robloxden (confirmed by users), destructoid, bloxarchive. Enter in the chest menu;
#      play your first online match first.
#    Not used: Volleyball Legends Update 100 codes (update Dec 12 11:30 AM ET, code names not out yet), Fisch SCARLET/CARBON
#      (old codes), Hunty Zombie Frostess!/FieryQueen! (reward from one source), Sailor Piece (level 12,500), RIVALS FREE209 (one source).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("200 FREE", "white"), ("PRESENTS", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Two hundred* free *presents* and *a thousand* luck tickets! *Three* new Roblox codes."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "TOILET TOWER DEFENSE", "icon": "gift", "badge": "LIMITED",
    "title": "200 FREE PRESENTS", "code": "200FreePresents",
    "vo": "First, *Toilet Tower Defense*. Code *two hundred free presents*. Only the *first ten thousand* get it."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "TOILET TOWER DEFENSE", "icon": "bolt", "badge": "XMAS",
    "title": "FREE XP BOOST", "code": "ChristmasXP",
    "vo": "Next, *Christmas X P* gives a free *X P* boost. Capital *C*, capital *X P*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "ROLL A USERNAME", "icon": "dice", "badge": "NEW",
    "title": "1,000 LUCK TICKETS", "code": "BUGFIX2",
    "vo": "And *Roll a Username*. Code *bug fix two* gives *a thousand* luck tickets and *three* bonus spins."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which one *first*? If a code *doesn't* work, *comment* below."},
  ]},
 "short2": {
  "title_lines": [("FISCHMAS", "white"), ("IS LIVE", "yellow")], "tag": "FISCH",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "A *secret train* to the *North Pole* just opened in *Fisch*, and it's only here for *four weeks*."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "FISCHMAS", "icon": "train", "badge": "LIVE",
    "title": "NEW NORTH POLE AREA",
    "vo": "*Fischmas* is live. Ride the *Northstar Express* to the new *North Pole* area."},
   {"type": "item", "n": 2, "bg": "green", "acc": "pink", "game": "LIMITED TIME", "icon": "fish", "badge": "LIMITED",
    "title": "NEW FISH + RODS",
    "vo": "It brings *limited* Fischmas *fish*, *limited-time* rods, and *Christmas* rewards."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "ENDS JAN 9", "icon": "snowflake", "badge": "12 PM ET",
    "title": "FOUR WEEKS ONLY",
    "vo": "It ends *January ninth* at *noon* Eastern. The *Advent* calendar runs *all* month too."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("WILL YOU", "white"), ("PLAY IT?", "yellow")],
    "vo": "Are you playing *Fischmas* tonight? Comment *yes* or *no*!"},
  ]},
 "short3": {
  "title_lines": [("FREE GEMS", "white"), ("+ SPINS", "yellow")], "tag": "VOXEL GUN",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Free *gems*, *coins* and *spins*! *Two* brand new *Voxel Gun* codes you can use *right now*."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "green", "game": "VOXEL GUN", "icon": "crosshair", "badge": "NEW",
    "title": "COINS + GEMS + SPINS", "code": "1MVISITS",
    "vo": "First, code *one M visits*. You get *coins*, *gems*, and *spins*."},
   {"type": "item", "n": 2, "bg": "red", "acc": "yellow", "game": "VOXEL GUN", "icon": "gift", "badge": "XMAS",
    "title": "50 COINS + 25 GEMS", "code": "CHRISTMAS",
    "vo": "Next, code *Christmas* gives *fifty* coins and *twenty five* gems."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "HOW TO REDEEM", "icon": "mystery", "badge": "TIP",
    "title": "OPEN THE CHEST MENU",
    "vo": "Play *one* online *match* first. Then open the *chest* menu and tap *enter code*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Got your *gems*? What should I find codes for *next*? And *comment* if a code *doesn't* work."},
  ]},
}

LONG = {
 "thumb": [("FISCHMAS IS LIVE", "white"), ("+ 5 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 13",
   "vo": "Here's today's *Roblox news*. *Fischmas* is live with a *North Pole* train, drawing games are now *sixteen plus*, Roblox is building *2D* tools, and I've got *five* free *codes* from *three* games. Let's go."},
  {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "FISCHMAS", "icon": "train", "badge": "LIVE",
   "title": "NORTH POLE IS OPEN",
   "bullets": ["LIVE SINCE DEC 12, 12 PM ET", "NORTHSTAR EXPRESS TO THE NORTH POLE", "LIMITED FISH + LIMITED-TIME RODS", "ENDS JAN 9, 12 PM ET"],
   "vo": "Number *one*. *Fischmas* is live in *Fisch*. Hop on the *Northstar Express* to reach the new *North Pole* area. There are *limited* Fischmas *fish*, *limited-time* rods, and *Christmas* rewards. It runs until *January ninth* at *noon* Eastern."},
  {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "DRAWING GAMES", "icon": "brush", "badge": "16+",
   "title": "FREE-FORM CREATION 16+",
   "bullets": ["DRAWING, PAINTING, SPRAY PAINT", "GAMES THAT PUBLISH THEM = 16+", "BUILDING + OUTFITS DON'T COUNT", "MORE NEWS EARLY 2027"],
   "vo": "Number *two*. Roblox says games that let players *publish* free-form *drawings*, *paintings*, or *writing* are limited to players *sixteen* and *older*. Building with *3D* parts or making *outfits* doesn't count. Roblox is testing *stronger* moderation, with an update *early* next year."},
  {"type": "item", "n": 3, "bg": "violet", "acc": "green", "game": "ROBLOX STUDIO", "icon": "blocks", "badge": "BETA",
   "title": "NEW 2D GAME TOOLS",
   "bullets": ["ANIMATED IMAGE: SPRITE ANIMATIONS", "2D PARTICLES", "ORTHOGRAPHIC CAMERA", "STUDIO BETA ONLY"],
   "vo": "Number *three*. Roblox is making *2D* games easier. *Animated Image*, *2D particles*, and an *orthographic* camera for *top-down* games are in *Studio beta*. They're *Studio only* for now, not in *live* games yet."},
  {"type": "item", "n": 4, "bg": "red", "acc": "yellow", "game": "TOILET TOWER DEFENSE", "icon": "gift", "badge": "2 CODES",
   "title": "200 FREE PRESENTS", "code": "200FreePresents",
   "bullets": ["200FreePresents: 200 PRESENTS", "FIRST 10,000 USES ONLY", "ChristmasXP: XP BOOST", "CAPITALS MATTER"],
   "vo": "Now, *codes*. Number *four*. *Toilet Tower Defense* has *two hundred free presents* for *two hundred* presents, but only for the first *ten thousand* players, and *Christmas X P* for an *X P* boost."},
  {"type": "item", "n": 5, "bg": "navy", "acc": "pink", "game": "VOXEL GUN", "icon": "crosshair", "badge": "2 CODES",
   "title": "FREE GEMS + SPINS", "code": "1MVISITS",
   "bullets": ["1MVISITS: COINS + GEMS + SPINS", "CHRISTMAS: 50 COINS + 25 GEMS", "PLAY 1 ONLINE MATCH FIRST"],
   "vo": "Number *five*. *Voxel Gun* has *one M visits* for coins, gems, and *spins*, and *Christmas* for *fifty* coins and *twenty five* gems."},
  {"type": "item", "n": 6, "bg": "green", "acc": "orange", "game": "ROLL A USERNAME", "icon": "dice", "badge": "NEW",
   "title": "1,000 LUCK TICKETS", "code": "BUGFIX2",
   "bullets": ["BUGFIX2: 1,000 LUCK TICKETS", "+ 3 BONUS DAILY SPINS", "+ A MONEY BOOST"],
   "vo": "And number *six*. *Roll a Username* has *bug fix two* for *a thousand* luck tickets, *three* bonus daily spins, and a *money* boost."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("FISCHMAS + RIVALS FESTIVE", "LIVE"), ("RESERVED SERVER JOINS", "DEC 14"),
            ("BROOKHAVEN WINTER FEST", "DEC 18"), ("FISCHMAS ENDS", "JAN 9")],
   "vo": "Coming up. *Fischmas* and *RIVALS Festive* are *live*. Friend joins in reserved servers start *tomorrow*, the *fourteenth*. *Brookhaven's* Winter Festival lands on the *eighteenth*, and *Fischmas* ends *January ninth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("ARE YOU PLAYING", "white"), ("FISCHMAS?", "yellow")],
   "vo": "That's *today's* news. Are you playing *Fischmas*? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Toilet Tower Defense: 200FreePresents (200 Presents; first 10,000 uses), ChristmasXP (XP Boost)\n"
              "Voxel Gun: 1MVISITS (Coins + Gems + Spins), CHRISTMAS (50 Coins + 25 Gems); play one online match first, then use the chest menu\n"
              "Roll a Username: BUGFIX2 (1,000 Luck Tickets + 3 Bonus Daily Spins + a money boost)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-13_1900_Short_PresentCodes", "schedule_ist": "2026-12-13 19:00",
            "title": "200 FREE Presents: 3 New Roblox Codes 🎁 #roblox #shorts",
            "description": "3 new Roblox codes:\nToilet Tower Defense: 200FreePresents (200 Presents; first 10,000 uses only)\nToilet Tower Defense: ChristmasXP (XP Boost)\nRoll a Username: BUGFIX2 (1,000 Luck Tickets + 3 Bonus Daily Spins + a money boost)\n\nCodes are case-sensitive.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "long": {"file": "SS_2026-12-13_2300_Long_NewsToday", "schedule_ist": "2026-12-13 23:00",
          "title": "Roblox News Today: Fischmas Is Live, 16+ Drawing Games & 5 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Fischmas is live in Fisch, with the Northstar Express taking you to a new North Pole area, limited Fischmas fish and limited-time rods until January 9 at 12 PM ET. Roblox says games that let players publish free-form creations (drawing, painting, writing) are limited to players 16 and older, with more news on moderation early next year. Roblox also has new 2D tools (AnimatedImage, 2D Particles, Orthographic Camera) in Studio Beta, Studio only for now. Plus 5 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:14 Fischmas Is Live\n0:28 Free-Form Creation Games Go 16+\n0:46 New 2D Tools in Studio\n1:01 Toilet Tower Defense, Voxel Gun + Roll a Username Codes\n1:31 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "fischmas", "fisch", "fisch christmas", "roblox 16+", "roblox 2d", "toilet tower defense codes", "voxel gun codes", "roll a username codes", "roblox christmas"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-14_0100_Short_Fischmas", "schedule_ist": "2026-12-14 01:00",
            "title": "Fischmas Is Live: Fisch Opened the North Pole 🎄 #roblox #shorts",
            "description": "Fischmas is live in Fisch! Ride the Northstar Express to the new North Pole area for limited Fischmas fish, limited-time rods and Christmas rewards. It ends January 9 at 12 PM ET, and the Advent calendar runs all December. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "short3": {"file": "SS_2026-12-14_0300_Short_VoxelGunCodes", "schedule_ist": "2026-12-14 03:00",
            "title": "2 New Voxel Gun Codes for FREE Gems 💎 #roblox #shorts",
            "description": "2 new Voxel Gun codes:\n1MVISITS (Coins + Gems + Spins)\nCHRISTMAS (50 Coins + 25 Gems)\n\nPlay one online match first, then open the chest menu and tap Enter Code.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
}
