# Secret Spawn - 1 Jan 2027 content (Friday, New Year's Day)
# Panel note: code or FREE in the first frame; reward in the first sentence; popular games + calendar; outro asks for codes that don't work.
# short1 codes (3 games, Dress to Impress first), short2 Jan 2 schedule (3 events), short3 Fuse a Spell (3 codes from the game's own page).
# Publish times in ET: short1 Jan 1 11 AM, long Jan 1 3 PM, short2 Jan 1 5 PM, short3 Jan 1 7 PM.
# Sources (checked 31 Dec 2026; sites were not fetchable from this machine, so web search snippets were used; no code was tried in game):
#  Dress to Impress HAPPY2027 (2027 Balloons, 2027 Glasses, Star headpiece): beebom, DTI fandom wiki (Dec 29 - Jan 15), timesaver, @TheDTINews on X.
#    HAPPYNEWYEAR27 is only in one YouTube Short -> not used.
#  Anime Incursions MAJORAPOLOGY (50 Rerolls, 20K New Year Tokens): beebom, sportskeeda, progameguides (Dec 30). DOOMSDAY! (25 Rerolls, 20 Stat Cubes): gamsgo, earlier lists.
#    Official group needed.
#  Spear and Hatch PARTY (2x Power 30 min + 2 Void Throws): robloxden, beebom. ASCEND / POTIONS (2x Luck + 2x Cash, 15 min): progameguides (Dec 30), ggrecon (tested ASCEND), destructoid.
#    REALM reward disagrees -> not used.
#  Fuse a Spell RELEASE (2x coins 15 min + 3 rolls), HOLLOWVIOLET (2x luck 15 min), TURTLEWAVE (coins worth 10 rolls): roblox.com game page.
#  Throw An Egg Into Space New Year Admin Abuse Jan 2, 9-10 AM ET, x10 luck + free gifts: roblox.com event page 8528671863858135663, outputlag.
#  Pet Simulator 99 New Year: player.one (starts Dec 31 12 PM ET), outputlag (until Jan 2 12 PM ET). Update 109 Jan 2, 11 AM CT = 12 PM ET: biggames.io.
#  Grow a Garden: tree harvest "should be" Jan 1, 4:30 PM ET, Part 4 ends Jan 2 ~4 PM ET (outputlag); next update Jan 2, 4:30 PM ET (fandom wiki).
#  Adopt Me +20% Gingerbread Jan 1 11:05 AM ET - Jan 4 10:45 AM ET, Winter Wagon Jan 4 - Jan 8: allthings.how, outputlag, mobstersdaily.
#  Steal An Egg biome Jan 2, 10 AM ET: roblox.com game page ("Sat, Jan 2, 7:00 AM" PT), outputlag, gamertagmythras, gameful. Moved from Jan 1 on Dec 27; cached event page snippet still showed Jan 1.
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("FREE 2027", "yellow"), ("DTI ITEMS", "white")], "tag": "3 GAMES, 3 CODES", "code": "HAPPY2027",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "One code gets you *three* free New Year items in *Dress to Impress*! Then, *fifty* free rerolls."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "yellow", "game": "DRESS TO IMPRESS", "icon": "glasses", "badge": "NEW",
    "title": "3 FREE 2027 ITEMS", "code": "HAPPY2027",
    "vo": "Type *happy twenty twenty seven*, no space, for *balloons*, *glasses* and a *star* headpiece."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "ANIME INCURSIONS", "icon": "dice", "badge": "FREE",
    "title": "50 FREE REROLLS", "code": "MAJORAPOLOGY",
    "vo": "In *Anime Incursions*, join the *group*, then type *major apology*. You get New Year *tokens* too."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "SPEAR AND HATCH", "icon": "spear", "badge": "30 MIN",
    "title": "2X POWER", "code": "PARTY",
    "vo": "And in *Spear and Hatch*, *party* gives *double* power, plus two *void* throws."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did a code *fail*? *Comment* which one, and go get those *glasses*!"},
  ]},
 "short2": {
  "title_lines": [("FREE GIFTS", "yellow"), ("ON JAN 2", "white")], "tag": "3 GAMES, 3 TIMES",
  "scenes": [
   {"type": "intro", "bg": "blue", "acc": "yellow",
    "vo": "*Free* gifts and *ten times* luck, but only for *one hour* on January *second*!"},
   {"type": "item", "n": 1, "bg": "violet", "acc": "yellow", "game": "THROW AN EGG INTO SPACE", "icon": "egg", "badge": "9 AM ET",
    "title": "10X LUCK + FREE GIFTS",
    "vo": "*Nine* AM Eastern, *Throw An Egg Into Space*. Join *before* it starts, and stay until the *end*."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "PET SIMULATOR 99", "icon": "paw", "badge": "12 PM ET",
    "title": "UPDATE 109",
    "vo": "*Noon*, *Pet Simulator ninety nine* is due a new *update*. One guide says the New Year event *ends* then too."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "GROW A GARDEN", "icon": "tree", "badge": "4:30 PM ET",
    "title": "NEXT UPDATE",
    "vo": "And at *four thirty*, the next *Grow a Garden* update is listed. Spend your *Jingle Bells* before that!"},
   {"type": "outro", "bg": "blue", "acc": "yellow", "q": [("WHICH ONE ARE", "white"), ("YOU JOINING?", "yellow")],
    "vo": "So, which one gets your *alarm*? Tell me in the *comments*!"},
  ]},
 "short3": {
  "title_lines": [("FREE ROLLS", "yellow"), ("+ 2X LUCK", "white")], "tag": "FUSE A SPELL", "code": "RELEASE",
  "scenes": [
   {"type": "intro", "bg": "violet", "acc": "yellow",
    "vo": "*Free* rolls, *double* luck, and coins for *ten* more rolls! All from *three* codes."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "FUSE A SPELL", "icon": "spellbook", "badge": "FREE",
    "title": "3 FREE ROLLS", "code": "RELEASE",
    "vo": "The game is *Fuse a Spell*. Type *release* for *three* free rolls and *double* coins."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "FUSE A SPELL", "icon": "wallet", "badge": "COINS",
    "title": "COINS FOR 10 ROLLS", "code": "TURTLEWAVE",
    "vo": "Next, *turtle wave*, one word. That's enough *coins* for *ten* rolls."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "FUSE A SPELL", "icon": "bolt", "badge": "15 MIN",
    "title": "2X LUCK", "code": "HOLLOWVIOLET",
    "vo": "But *before* you roll, type *hollow violet*. That's *double* luck for *fifteen* minutes."},
   {"type": "outro", "bg": "violet", "acc": "yellow", "q": [("WHAT'S YOUR", "white"), ("BEST SPELL?", "yellow")],
    "vo": "All three are on the game's *own* page. So, what's the *best* spell you've rolled?"},
  ]},
}

LONG = {
 "thumb": [("BONUS WEEKEND!", "white"), ("+ 6 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ADOPT ME BONUS", "white"), ("+ 6 NEW CODES", "yellow")], "tag": "JAN 1",
   "vo": "*Happy New Year*! Adopt Me has *extra* gingerbread, a big *Grow a Garden* harvest is expected today, and I've got *six* codes, including *free* items in *Dress to Impress*."},
  {"type": "item", "n": 1, "bg": "maroon", "acc": "orange", "game": "ADOPT ME", "icon": "paw", "badge": "UNTIL JAN 4",
   "title": "20% MORE GINGERBREAD",
   "bullets": ["BONUS: JAN 1 TO JAN 4", "EVENT ENDS JAN 4, 10:45 AM ET", "WINTER WAGON: JAN 4 TO JAN 8", "THEN LEFTOVERS ARE GONE"],
   "vo": "Number *one*. It's the *final weekend* of the Adopt Me Christmas event. Guides list *twenty percent* extra gingerbread, from today until January *fourth*. After that, the *Winter Wagon* shows up for a few days, so you can spend what's left. When it leaves on the *eighth*, your leftover gingerbread is *gone*."},
  {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "GROW A GARDEN", "icon": "tree", "badge": "TODAY",
   "title": "TREE HARVEST TIME",
   "bullets": ["EXPECTED TODAY, 4:30 PM ET", "SPEND JINGLE BELLS NOW", "CHRISTMAS ENDS JAN 2", "NEXT UPDATE: JAN 2, 4:30 PM ET"],
   "vo": "Number *two*. Guides expect the Grow a Garden *Christmas tree* harvest today, at *four thirty* PM Eastern. It's been *delayed* before, so don't panic if it's late. Christmas is set to end *tomorrow*, right before the next update. If you still have *Jingle Bells*, spend them *now*."},
  {"type": "item", "n": 3, "bg": "blue", "acc": "yellow", "game": "PET SIMULATOR 99", "icon": "firework", "badge": "ENDS SOON",
   "title": "NEW YEAR EVENT",
   "bullets": ["PARTY CROWN PETS", "FREE NEW YEAR GOODIES", "ONE GUIDE: ENDS JAN 2, NOON ET", "UPDATE 109: JAN 2, 12 PM ET"],
   "vo": "Number *three*. Pet Simulator ninety nine has a *New Year* event with *Party Crown* pets and free goodies. But don't wait. One guide says it ends *tomorrow* at *noon* Eastern, the same time *Update one oh nine* is due."},
  {"type": "item", "n": 4, "bg": "violet", "acc": "yellow", "game": "DRESS TO IMPRESS", "icon": "glasses", "badge": "1 CODE",
   "title": "3 FREE 2027 ITEMS", "code": "HAPPY2027",
   "bullets": ["2027 BALLOONS", "2027 GLASSES", "STAR HEADPIECE"],
   "vo": "Now, *codes*. Number *four*, *Dress to Impress*. One code, *three* items. The fan wiki says it works until January *fifteenth*."},
  {"type": "item", "n": 5, "bg": "navy", "acc": "green", "game": "ANIME INCURSIONS", "icon": "dice", "badge": "2 CODES",
   "title": "75 FREE REROLLS", "code": "MAJORAPOLOGY",
   "bullets": ["MAJORAPOLOGY: 50 REROLLS + 20K TOKENS", "DOOMSDAY!: 25 REROLLS + 20 STAT CUBES"],
   "vo": "Number *five*. *Anime Incursions* has *two*, for *seventy five* rerolls in total. Join the game's *group* first, and don't forget the *exclamation mark* on the second one."},
  {"type": "item", "n": 6, "bg": "red", "acc": "orange", "game": "SPEAR AND HATCH", "icon": "spear", "badge": "3 CODES",
   "title": "2X POWER, LUCK + CASH", "code": "PARTY",
   "bullets": ["PARTY: 2X POWER + 2 VOID THROWS", "ASCEND: 2X LUCK + 2X CASH", "POTIONS: 2X LUCK + 2X CASH"],
   "vo": "Number *six*. *Spear and Hatch* has *three*. They're *timed* boosts, so only use them when you're ready to *play*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "THIS WEEKEND",
   "rows": [("THROW AN EGG: 10X LUCK", "JAN 2, 9 AM ET"), ("STEAL AN EGG BIOME", "JAN 2, 10 AM ET"),
            ("PET SIM 99 UPDATE", "JAN 2, 12 PM ET"), ("GROW A GARDEN UPDATE", "JAN 2, 4:30 PM ET")],
   "vo": "Tomorrow is *packed*. *Ten times* luck in Throw An Egg Into Space at *nine* AM. The *Steal An Egg* biome is listed for *ten*. *Pet Sim* is at noon, and *Grow a Garden* is at four thirty."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT DID YOU", "white"), ("PLAY FIRST IN 2027?", "yellow")],
   "vo": "What's the *first* game you played in *twenty twenty seven*? Comment it, and tell me if a code *doesn't* work. *Subscribe* to *Secret Spawn*, and see you *tomorrow*."},
 ]}

CODES_DESC = ("Dress to Impress: HAPPY2027 (2027 Balloons, 2027 Glasses, Star headpiece)\n"
              "Anime Incursions: MAJORAPOLOGY (50 Rerolls, 20,000 New Year Tokens), DOOMSDAY! (25 Rerolls, 20 Stat Cubes) - join the game's Roblox group first\n"
              "Spear and Hatch: PARTY (2x Power for 30 minutes, 2 Void Throws), ASCEND (2x Luck and 2x Cash for 15 minutes), POTIONS (2x Luck and 2x Cash for 15 minutes)")
_F = "\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n"
_C = "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work."

UPLOAD = {
 "short1": {"file": "SS_2027-01-01_1900_Short_DTIHappy2027", "schedule_ist": "2027-01-01 19:00",
            "title": "FREE 2027 Items in Dress to Impress! 3 Roblox Codes 🎉 #roblox #shorts",
            "description": "3 games, 3 codes:\nDress to Impress: HAPPY2027 (2027 Balloons, 2027 Glasses, Star headpiece) - listed until January 15 on the fan wiki\nAnime Incursions: MAJORAPOLOGY (50 Rerolls, 20,000 New Year Tokens) - join the game's Roblox group first\nSpear and Hatch: PARTY (2x Power for 30 minutes, 2 Void Throws)\n\nType the codes exactly as shown. Codes and rewards come from current code lists." + _C + _F + "#roblox #robloxcodes #dresstoimpress #shorts",
            "tags": ["roblox", "roblox codes", "dress to impress codes", "dti codes", "anime incursions codes", "spear and hatch codes", "shorts"]},
 "long": {"file": "SS_2027-01-01_2300_Long_AdoptMeBonus", "schedule_ist": "2027-01-01 23:00",
          "title": "Roblox News Today: Adopt Me Bonus, Pet Sim 99 New Year & 6 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: guides list 20% extra Gingerbread in Adopt Me from January 1 to January 4, followed by the Winter Wagon until January 8. The Grow a Garden Christmas tree harvest is expected today at 4:30 PM ET (it was delayed before). Pet Simulator 99 has a New Year event with Party Crown pets, and Update 109 is due January 2. Plus 6 new codes for Dress to Impress, Anime Incursions and Spear and Hatch.\n\nChapters:\n0:00 Intro\n0:12 Adopt Me Bonus Weekend\n0:30 Grow a Garden Tree Harvest\n0:47 Pet Simulator 99 New Year\n1:01 Dress to Impress, Anime Incursions + Spear and Hatch Codes\n1:27 This Weekend\n\nCodes in this video:\n" + CODES_DESC + _C + " Event times are in Eastern Time, come from event pages and game guides, and can change." + _F + "#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "adopt me", "adopt me gingerbread", "grow a garden", "grow a garden christmas tree", "pet simulator 99", "pet simulator 99 new year", "dress to impress codes", "anime incursions codes", "spear and hatch codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2027-01-02_0100_Short_FreeGiftsJan2", "schedule_ist": "2027-01-02 01:00",
            "title": "FREE Gifts + 10x Luck for 1 Hour on January 2! ⏰ #roblox #shorts",
            "description": "January 2 on Roblox (Eastern Time):\n9:00 AM - Throw An Egg Into Space: New Year Admin Abuse, 10x luck and free gifts, one hour (Roblox event page)\n12:00 PM - Pet Simulator 99: Update 109 (one guide lists the New Year event as ending at the same time)\n4:30 PM - Grow a Garden: next update (time from the fan wiki)\n\nTimes are in Eastern Time and can change." + _F + "#roblox #robloxnews #growagarden #shorts",
            "tags": ["roblox", "roblox news", "throw an egg into space", "pet simulator 99", "grow a garden", "admin abuse", "shorts"]},
 "short3": {"file": "SS_2027-01-02_0300_Short_FuseASpellCodes", "schedule_ist": "2027-01-02 03:00",
            "title": "FREE Rolls + 2x Luck! 3 Fuse a Spell Codes 🔮 #roblox #shorts",
            "description": "Fuse a Spell codes, listed on the game's own Roblox page:\nRELEASE (3 free rolls, 2x Coins for 15 minutes)\nTURTLEWAVE (Coins worth 10 rolls)\nHOLLOWVIOLET (2x Luck for 15 minutes)\n\nTip: use HOLLOWVIOLET first, then roll." + _C + _F + "#roblox #robloxcodes #fuseaspell #shorts",
            "tags": ["roblox", "roblox codes", "fuse a spell codes", "fuse a spell", "roblox free rolls", "shorts"]},
}
