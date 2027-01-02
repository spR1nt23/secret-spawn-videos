# Secret Spawn - 3 Jan 2027 content (Sunday)
# Panel note: code or FREE in the first frame plus what you win; outro asks for codes that don't work; no New Year / Adopt Me / Brookhaven / Blox Fruits headline.
# short1 Anime Pixel Legends (3 codes), short2 free limited Fisch rod (how to), short3 3 games / 3 codes (RIVALS first).
# Publish times in ET: short1 Jan 3 11 AM, long Jan 3 3 PM, short2 Jan 3 5 PM, short3 Jan 3 7 PM.
# Sources (checked 2 Jan 2027; sites were not fetchable from this machine, so web search snippets were used; no code was tried in game):
#  Anime Pixel Legends codes, all level 25: MASKSANDREAPERS (100,000 Gems + 1,500 Awakening Stones), MERRYCHRISTMAS (250,000 Gems + 25,000 Ore + 2,500 Crest Tokens),
#    PIXELMAS (50,000 Gems + 15,000 Ore + 500 Crest Tokens), CONTRACTQUEEN (50,000 Gems + 500 Crest Tokens; ore disputed -> left out):
#    pockettactics, robloxden, gamsgo, dexerto, progameguides, gamertagmythras. mmoculture lists only CONTRACTQUEEN. Guides warn old codes may go off around the Jan 2 update.
#  ENTER THE RED GATE: roblox.com game page (Sat Jan 2, 8:00 AM PT = 11 AM ET), outputlag + abusetime (listed until Jan 16). Contents not announced before launch.
#  December average players (Anime Pixel Legends about 814,000, Steal An Egg 551,000, Blox Fruits 451,000): endgametools; rostats also has it first (734,788) -> "one tracker".
#  Fisch New Year: @FischOnROBLOX on X (until Jan 9, alongside Fischmas 3). Countdown Caster, 7 quests from Boomer in Moosewood, 6 launch tubes, New Year Nessie; until Jan 9, 17:00 UTC = 12 PM ET:
#    cixgaming, games.gg, techwiser, countdowncaster.com. Code Happy2027 (level 25+, until Jan 9, 12 PM ET): fischipedia, player.one, beebom.
#    ImSoGreen / ImSoRed expired Dec 31 per the Fisch wiki -> not used.
#  RIVALS HAPPYHOLIDAYSEVERYONEEE (1 Skin Ticket; developer post on X ~Dec 25, follow a developer first): robloxrivals fandom, robloxden, cfnboost. Festive Skin Case = 10 tickets: kikomii, rivalswiki.
#    RIVALSMAS ends Jan 8, 9 PM ET (could be extended; end date from the event listing): stealthygaming, timesaver, obbyhop, bloxb. Crystals go away with the event.
#  Thrift Off HAPPY2027 (2,027 cash), 3WEEKS (strawberry cake bag + 1,000 cash), GOLDENHOUR (gold party look): official Thrift Alchemy community post on roblox.com ("end of 7th January", UK); outputlag (Jan 7, 7 PM ET).
#  Build an AI 80KCCU (marble statue of your avatar): robloxden + beebom (checked Jan 1), pockettactics, dexerto, buildanai.org.
#  Sol's RNG last main Ado concert Jan 9, 08:10 UTC = 3:10 AM ET: solsrngado.wiki, outputlag (times from guides).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("100,000", "yellow"), ("FREE GEMS", "white")], "tag": "ANIME PIXEL LEGENDS", "code": "MASKSANDREAPERS",
  "scenes": [
   {"type": "intro", "bg": "violet", "acc": "yellow",
    "vo": "This one code gives you a *hundred thousand* free gems in *Anime Pixel Legends*. And the next one gives even *more*!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "ANIME PIXEL LEGENDS", "icon": "gem", "badge": "NEWEST",
    "title": "100,000 FREE GEMS", "code": "MASKSANDREAPERS",
    "vo": "Type *masks and reapers*, all one word. You also get *fifteen hundred* Awakening Stones."},
   {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "ANIME PIXEL LEGENDS", "icon": "gift", "badge": "BIGGEST",
    "title": "250,000 FREE GEMS", "code": "MERRYCHRISTMAS",
    "vo": "*Merry Christmas* is the *big* one. Two hundred *fifty thousand* gems, but it could go *any day* now."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "ANIME PIXEL LEGENDS", "icon": "halo", "badge": "+ TOKENS",
    "title": "50,000 FREE GEMS", "code": "CONTRACTQUEEN",
    "vo": "And *contract queen* adds *fifty thousand* more. You need *level twenty five*."},
   {"type": "outro", "bg": "violet", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did one *fail*? *Comment* which code, so everyone knows!"},
  ]},
 "short2": {
  "title_lines": [("FREE LIMITED", "yellow"), ("FISCH ROD", "white")], "tag": "ENDS JANUARY 9",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "*Fisch* is giving away a *free* limited rod, and you only have until *Saturday*!"},
   {"type": "item", "n": 1, "bg": "blue", "acc": "orange", "game": "FISCH", "icon": "firework", "badge": "MOOSEWOOD",
    "title": "FIND BOOMER",
    "vo": "Go to the *Moosewood* docks and find *Boomer*, next to the fireworks cart."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "green", "game": "FISCH", "icon": "scroll", "badge": "7 QUESTS",
    "title": "FINISH HIS QUESTS",
    "vo": "Finish all *seven* quests. One makes you hunt down *six* launch tubes, so start *early*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "yellow", "game": "FISCH", "icon": "rod", "badge": "FREE",
    "title": "COUNTDOWN CASTER", "code": "Happy2027",
    "vo": "The rod is the *Countdown Caster*. And at level *twenty five*, this code gives you *free* fireworks and coins too."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("WHICH QUEST", "white"), ("ARE YOU ON?", "yellow")],
    "vo": "It ends Saturday at *noon* Eastern. Which *quest* are you stuck on?"},
  ]},
 "short3": {
  "title_lines": [("FREE RIVALS", "yellow"), ("SKIN TICKET", "white")], "tag": "3 GAMES, 3 CODES", "code": "HAPPYHOLIDAYSEVERYONEEE",
  "scenes": [
   {"type": "intro", "bg": "maroon", "acc": "yellow",
    "vo": "Free *RIVALS* skin ticket! But look *closely*, because this code has *three* E's at the end."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "RIVALS", "icon": "ticket", "badge": "FREE",
    "title": "1 FREE SKIN TICKET", "code": "HAPPYHOLIDAYSEVERYONEEE",
    "vo": "*Ten* tickets open a *Festive Skin Case*. Follow one of the *developers* first, or it won't work."},
   {"type": "item", "n": 2, "bg": "green", "acc": "orange", "game": "THRIFT OFF", "icon": "wallet", "badge": "TO JAN 7",
    "title": "2,027 FREE CASH", "code": "HAPPY2027",
    "vo": "In *Thrift Off*, this code is *two thousand* and twenty seven *free* cash."},
   {"type": "item", "n": 3, "bg": "blue", "acc": "green", "game": "BUILD AN AI", "icon": "statue", "badge": "OF YOU",
    "title": "FREE MARBLE STATUE", "code": "80KCCU",
    "vo": "And *Build an AI* gives you a marble *statue*, of your *own* avatar!"},
   {"type": "outro", "bg": "maroon", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which one *didn't* work? *Comment* the game, and I'll look for a *new* one!"},
  ]},
}

LONG = {
 "thumb": [("FREE FISCH ROD!", "white"), ("+ 9 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "navy", "acc": "yellow",
   "lines": [("FREE FISCH ROD", "white"), ("+ 9 NEW CODES", "yellow")], "tag": "JAN 3",
   "vo": "There's a *free* limited rod in *Fisch*, *RIVALS* is in its *last* event week, and I've got *nine* codes, including *four hundred fifty thousand* gems."},
  {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "FISCH", "icon": "rod", "badge": "FREE",
   "title": "LIMITED NEW ROD", "code": "Happy2027",
   "bullets": ["THE COUNTDOWN CASTER", "7 QUESTS FROM BOOMER", "ENDS JAN 9, 12 PM ET", "CODE: FIREWORKS + 2,027 COINS"],
   "vo": "Number *one*. Fisch has a *free* rod, called the *Countdown Caster*. Find *Boomer* at the Moosewood docks and finish his *seven* quests. You'll hunt for launch tubes and meet a *New Year Nessie*. It all ends Saturday, at *noon* Eastern. And here's code one: *Happy twenty twenty seven*. Guides say you need *level twenty five*."},
  {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "ANIME PIXEL LEGENDS", "icon": "temple", "badge": "UPDATE",
   "title": "ENTER THE RED GATE",
   "bullets": ["SET FOR JAN 2, 11 AM ET", "LISTED UNTIL JAN 16", "DECEMBER: ABOUT 814,000 PLAYERS", "MORE THAN STEAL AN EGG"],
   "vo": "Number *two*. Anime Pixel Legends set its *Red Gate* update for Saturday morning. Before launch, the developers hadn't said what's *behind* that gate. But this game is *huge*. One tracker says it was the *most played* Roblox game of December, ahead of *Steal An Egg* and *Blox Fruits*."},
  {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "RIVALS", "icon": "ticket", "badge": "LAST WEEK",
   "title": "SPEND YOUR CRYSTALS", "code": "HAPPYHOLIDAYSEVERYONEEE",
   "bullets": ["EVENT ENDS JAN 8, 9 PM ET", "CRYSTALS DISAPPEAR AFTER", "1 DUEL WIN = 1 ADVENT KEY", "CODE: 1 SKIN TICKET"],
   "vo": "Number *three*. The RIVALS festive event is listed to end *Friday*, at *nine* PM Eastern. Guides say your *crystals* disappear with it, so *spend* them. Win *one* duel a day for an Advent Key. And this code is a free *skin ticket*. Follow a *developer* first, and count the *E's*."},
  {"type": "item", "n": 4, "bg": "violet", "acc": "yellow", "game": "ANIME PIXEL LEGENDS", "icon": "gem", "badge": "4 CODES",
   "title": "450,000 FREE GEMS", "code": "MASKSANDREAPERS",
   "bullets": ["MASKSANDREAPERS: 100,000", "MERRYCHRISTMAS: 250,000", "PIXELMAS: 50,000", "CONTRACTQUEEN: 50,000"],
   "vo": "More *codes*! Number *four*. These *four* add up to *four hundred fifty thousand* gems. You need level *twenty five*. The *Christmas* ones could switch off *any time*, so do those *first*."},
  {"type": "item", "n": 5, "bg": "red", "acc": "orange", "game": "THRIFT OFF", "icon": "wallet", "badge": "2 CODES",
   "title": "3,027 FREE CASH", "code": "HAPPY2027",
   "bullets": ["HAPPY2027: 2,027 CASH", "3WEEKS: 1,000 CASH + CAKE BAG", "BOTH END JAN 7"],
   "vo": "Number *five*. *Thrift Off* has *two*. That's over *three thousand* cash, plus a strawberry *cake bag*. Both end on *Thursday*."},
  {"type": "item", "n": 6, "bg": "purple", "acc": "blue", "game": "BUILD AN AI", "icon": "statue", "badge": "1 CODE",
   "title": "A STATUE OF YOU", "code": "80KCCU",
   "bullets": ["MARBLE STATUE", "OF YOUR OWN AVATAR"],
   "vo": "Number *six*. This *Build an AI* code is just for showing off. It's a *marble statue* of your *own* avatar."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "ENDING THIS WEEK",
   "rows": [("THRIFT OFF CODES", "JAN 7, 7 PM ET"), ("RIVALS FESTIVE EVENT", "JAN 8, 9 PM ET"),
            ("SOL'S RNG: LAST BIG ADO SHOW", "JAN 9, 3:10 AM ET"), ("FREE FISCH ROD", "JAN 9, 12 PM ET")],
   "vo": "Here's your *week*. Thrift Off codes end *Thursday*. RIVALS, *Friday* night. The last big *Ado* concert in Sol's RNG is *very* early Saturday. And the *Fisch* rod goes at *noon*."},
  {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("ANY CODE", "white"), ("NOT WORKING?", "yellow")],
   "vo": "If a code *doesn't* work, tell me *which one* in the comments. *Subscribe* to *Secret Spawn*, and see you *tomorrow*."},
 ]}

CODES_DESC = ("Fisch: Happy2027 (2,027 Coins, 27 Fireworks, 27 Firecrackers, 500 Peppermints, 2027 Title; level 25+)\n"
              "RIVALS: HAPPYHOLIDAYSEVERYONEEE (1 Skin Ticket; follow a RIVALS developer first)\n"
              "Anime Pixel Legends (level 25): MASKSANDREAPERS (100,000 Gems, 1,500 Awakening Stones), MERRYCHRISTMAS (250,000 Gems, 25,000 Ore, 2,500 Crest Tokens), PIXELMAS (50,000 Gems, 15,000 Ore, 500 Crest Tokens), CONTRACTQUEEN (50,000 Gems, 500 Crest Tokens)\n"
              "Thrift Off: HAPPY2027 (2,027 Cash), 3WEEKS (1,000 Cash, Strawberry Cake Bag)\n"
              "Build an AI: 80KCCU (Marble Statue of your avatar)")
_F = "\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n"
_C = "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work."

UPLOAD = {
 "short1": {"file": "SS_2027-01-03_1900_Short_PixelLegendsGems", "schedule_ist": "2027-01-03 19:00",
            "title": "100,000 FREE Gems From 1 Code! Anime Pixel Legends 💎 #roblox #shorts",
            "description": "3 Anime Pixel Legends codes (level 25):\nMASKSANDREAPERS (100,000 Gems, 1,500 Awakening Stones)\nMERRYCHRISTMAS (250,000 Gems, 25,000 Ore, 2,500 Crest Tokens)\nCONTRACTQUEEN (50,000 Gems, 500 Crest Tokens)\n\nCodes and rewards come from current code lists. Older codes may be switched off after the January 2 update." + _C + _F + "#roblox #robloxcodes #animepixellegends #shorts",
            "tags": ["roblox", "roblox codes", "anime pixel legends codes", "anime pixel legends", "roblox free gems", "shorts"]},
 "long": {"file": "SS_2027-01-03_2300_Long_FreeFischRod", "schedule_ist": "2027-01-03 23:00",
          "title": "Roblox News Today: FREE Fisch Rod, RIVALS Final Week & 9 New Codes 🚨 #roblox",
          "description": "@@",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "fisch", "fisch codes", "countdown caster", "rivals", "rivals codes", "anime pixel legends", "anime pixel legends codes", "thrift off codes", "build an ai codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2027-01-04_0100_Short_FreeFischRod", "schedule_ist": "2027-01-04 01:00",
            "title": "FREE Limited Rod in Fisch! Get It Before January 9 🎣 #roblox #shorts",
            "description": "How to get the free Countdown Caster in Fisch:\n1. Find Boomer at the Moosewood docks, next to the fireworks cart\n2. Finish all 7 of his New Year quests\n3. Claim the Countdown Caster before January 9, 12 PM ET\n\nBonus code: Happy2027 (2,027 Coins, 27 Fireworks, 27 Firecrackers, 500 Peppermints, 2027 Title; guides say level 25+)\n\nQuest steps and times come from game guides and can change." + _C + _F + "#roblox #robloxnews #fisch #shorts",
            "tags": ["roblox", "roblox news", "fisch", "fisch codes", "countdown caster", "fisch free rod", "shorts"]},
 "short3": {"file": "SS_2027-01-04_0300_Short_RivalsSkinTicket", "schedule_ist": "2027-01-04 03:00",
            "title": "FREE RIVALS Skin Ticket! 3 Roblox Codes to Try 🎟️ #roblox #shorts",
            "description": "3 games, 3 codes:\nRIVALS: HAPPYHOLIDAYSEVERYONEEE (1 Skin Ticket; follow a RIVALS developer first)\nThrift Off: HAPPY2027 (2,027 Cash; until January 7)\nBuild an AI: 80KCCU (Marble Statue of your avatar)\n\nA Festive Skin Case costs 10 Skin Tickets, and the RIVALS festive event is listed to end January 8 at 9 PM ET. Type the codes exactly as shown." + _C + _F + "#roblox #robloxcodes #rivals #shorts",
            "tags": ["roblox", "roblox codes", "rivals codes", "roblox rivals", "thrift off codes", "build an ai codes", "shorts"]},
}
UPLOAD["long"]["description"] = (
 "Today's Roblox news: Fisch has a free limited rod, the Countdown Caster, until January 9 at 12 PM ET. Anime Pixel Legends set its Enter the Red Gate update for January 2, after one tracker put it first in December with about 814,000 average players. The RIVALS festive event is listed to end January 8 at 9 PM ET. Plus 9 new codes for Fisch, RIVALS, Anime Pixel Legends, Thrift Off and Build an AI.\n\n"
 "Chapters:\n0:00 Intro\n0:10 Fisch: Free Countdown Caster Rod\n0:28 Anime Pixel Legends: Enter the Red Gate\n0:46 RIVALS Festive Event Final Week\n1:03 Anime Pixel Legends, Thrift Off + Build an AI Codes\n1:29 Ending This Week\n\nCodes in this video:\n" + CODES_DESC + _C +
 " Event times are in Eastern Time, come from event pages and game guides, and can change." + _F +
 "#roblox #robloxnews #robloxcodes #robloxupdate")
