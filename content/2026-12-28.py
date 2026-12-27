# Secret Spawn - 28 Dec 2026 content (Monday)
# Panel note: code or FREE in the first frame; popular games; long title "Roblox News Today: A, B & N New Codes".
# short1 codes (Hunty Zombie x2, Stand Out), short2 news (Steal An Egg: showdown end + new biome), short3 codes (one code, 3 games).
# Sources (checked 27 Dec 2026; sites were not fetchable from this machine, so web search snippets were used):
#  Steal An Egg: roblox.com event listing "New Biome is Coming!" (Jan 1 7 AM PT = 10 AM ET -> Jan 7; cavern with glowing crystals, eggs,
#    new pets); the in-game countdown was read as Jan 2 (eggping) -> said "the event page says". Krampus Final Showdown Dec 25 -> Dec 29
#    17:00 UTC = 12 PM ET (allthings.how, eggnexo, timesaver, outputlag). Trading delayed Dec 18, no new date (timesaver).
#    No public codes (destructoid, games.gg, stealaneggindex); fake code videos can be account theft (allthings.how).
#  Grow a Garden Christmas Part 4: nerdschalk (Dec 26 4:30 PM ET -> Jan 2 4 PM ET, final part), outputlag, ggwtb, fandom wiki:
#    snowman = 3 snowballs + 2 Snowman Coal + 1 Festive Carrot -> Mr. Flurry -> 1 reward; coal 25-30% (conflict -> not said);
#    Frostipede 0.5% (wiki + ggwtb). Shovel hit count conflicts (12/20) -> not said. Tree harvest delay: one source -> not said.
#  Studio: DevForum "Studio Updates: Better Studio Performance and New MCP Capabilities" (Dec 17): up to 18% less memory at startup;
#    AI agents (MCP) can save edits during playtests, need permission.
#  Codes: Hunty Zombie HappyChristmasHuntyZombies! (added Dec 25; 200 + 200 spins; traits 100 or 200 -> "at least 100"),
#    DormeoGotFired (100 + 100 spins + 50 Traits): destructoid, beebom, bloxinformer, progameguides, robloxden. Level 5, lobby only.
#    Stand Out ITSCHRISTMAS (5 Bizarre Arrows + 5,000 Dalas), STEELBLOCKRUN (1 Corpse Part + 50 SBR Bucks): official Trello,
#    timesaver, destructoid, beebom (Studio Umbra: Europa group). Shinobi Origins MERRYCHRISTMAS (100 Spins + 15 min 2x Luck),
#    SNOWY (skill tree reset + stat reset + 25K Candy Canes): progameguides, lawod, virlan, mobstersdaily, shinobioriginscodes.wiki.
#    RENPO MERRYCHRISTMAS (100 BUX + 3 Saved Resurrection Stones + 2 accessories): renpo wiki + progameguides.
#    Four Blues MERRYCHRISTMAS (2 Race + 2 Clan Rerolls, Mystery Crate, 1,225 Beli): destructoid, progameguides, mrguider (ends Dec 30 7 PM EST).
#  Not used: Volleyball Legends Update 102 codes (two lists only, others disagree), RUNAWAYS XMAS (one source).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("600 FREE", "yellow"), ("LUCKY SPINS", "white")], "tag": "3 NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "red", "acc": "yellow",
    "vo": "*Six hundred* free lucky *spins*, from just *two* codes! Plus a *third* one for free arrows."},
   {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "HUNTY ZOMBIE", "icon": "crosshair", "badge": "NEW",
    "title": "400 LUCKY SPINS", "code": "HappyChristmasHuntyZombies!",
    "vo": "*Hunty Zombie*. This one gives *two hundred* weapon spins and *two hundred* perk spins."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "HUNTY ZOMBIE", "icon": "dice", "badge": "FREE",
    "title": "200 MORE SPINS", "code": "DormeoGotFired",
    "vo": "*Dormeo got fired* adds *two hundred* more. Be *level five*, and match the *capital* letters."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "STAND OUT", "icon": "arrow", "badge": "NEW",
    "title": "5 BIZARRE ARROWS", "code": "ITSCHRISTMAS",
    "vo": "And *Stand Out*. *It's Christmas* gives *five* arrows and *five thousand* Dalas. Join the *group* first."},
   {"type": "outro", "bg": "red", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did a code *not* work? *Comment* which one, and go use those *spins*!"},
  ]},
 "short2": {
  "title_lines": [("NEW BIOME", "yellow"), ("THIS WEEK", "white")], "tag": "STEAL AN EGG",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Steal An Egg* is getting a *new biome* this week, but something *ends* first!"},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "orange", "game": "FINAL SHOWDOWN", "icon": "flame", "badge": "ENDS SOON",
    "title": "KRAMPUS LEAVES DEC 29",
    "vo": "*One*. The *Krampus* Final Showdown ends December *twenty ninth*, at *noon* Eastern."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "NEW BIOME", "icon": "gem", "badge": "JAN 1",
    "title": "GLOWING CRYSTAL CAVE",
    "vo": "*Two*. The event page says January *first*, *ten* AM Eastern. It's a cave of *crystals*, with new *eggs* and *pets*."},
   {"type": "item", "n": 3, "bg": "red", "acc": "yellow", "game": "WATCH OUT", "icon": "shield", "badge": "SCAM ALERT",
    "title": "NO TRADING YET",
    "vo": "*Three*. *Trading* is delayed with *no* new date. So if someone sells early access, it's a *scam*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("BEST BIOME", "white"), ("SO FAR?", "yellow")],
    "vo": "Which biome is your *favorite* so far? Tell me in the *comments*!"},
  ]},
 "short3": {
  "title_lines": [("1 CODE", "yellow"), ("3 FREE REWARDS", "white")], "tag": "MERRYCHRISTMAS",
  "scenes": [
   {"type": "intro", "bg": "blue", "acc": "yellow",
    "vo": "*One* code gives you free stuff in *three* different Roblox games! It's *Merry Christmas*, one word."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "orange", "game": "SHINOBI ORIGINS", "icon": "scroll", "badge": "FREE",
    "title": "100 SPINS + 2X LUCK", "code": "MERRYCHRISTMAS",
    "vo": "In *Shinobi Origins*, you get *one hundred* spins and *fifteen* minutes of double *luck*."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "pink", "game": "RENPO", "icon": "snowman", "badge": "NEW",
    "title": "100 BUX + SNOWMAN", "code": "MERRYCHRISTMAS",
    "vo": "In *Renpo*, it's *one hundred* bux, plus a *snowman* and a *penguin* accessory."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "green", "game": "FOUR BLUES", "icon": "dice", "badge": "NEW",
    "title": "4 FREE REROLLS", "code": "MERRYCHRISTMAS",
    "vo": "And in *Four Blues*, *two* race rerolls, *two* clan rerolls, and a *mystery* crate."},
   {"type": "outro", "bg": "blue", "acc": "yellow", "q": [("WHERE ELSE", "white"), ("DOES IT WORK?", "yellow")],
    "vo": "Found *another* game where it works? *Comment* it, so everyone gets the *free* stuff!"},
  ]},
}

LONG = {
 "thumb": [("NEW EGG BIOME", "white"), ("+ 6 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("NEW BIOME THIS WEEK", "white"), ("+ 6 NEW CODES", "yellow")], "tag": "DEC 28",
   "vo": "A *new biome* is coming to *Steal An Egg*, *Grow a Garden* wants you to build *snowmen*, and *six* codes give you *hundreds* of free spins! Here's today's Roblox news. Let's go."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "STEAL AN EGG", "icon": "egg", "badge": "JAN 1",
   "title": "NEW CRYSTAL BIOME",
   "bullets": ["EVENT PAGE: JAN 1, 10 AM ET", "GLOWING CRYSTALS, NEW PETS", "KRAMPUS ENDS DEC 29, 12 PM ET", "NO TRADING DATE YET"],
   "vo": "Number *one*. *Steal An Egg* has a new biome on the way. The event page says January *first*, at *ten* AM Eastern, and it describes a hidden *cavern* full of glowing *crystals*, mysterious eggs and *new* pets. Before that, the *Krampus* Final Showdown ends on December *twenty ninth*, at *noon* Eastern. *Trading* is still delayed, with no new date, so don't believe anyone selling *early* access."},
  {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "GROW A GARDEN", "icon": "snowman", "badge": "FINAL PART",
   "title": "BUILD A SNOWMAN",
   "bullets": ["DIG UP SNOW PILES", "3 SNOWBALLS + 2 COAL + 1 CARROT", "RAREST REWARD: FROSTIPEDE, 0.5%", "LISTED UNTIL JAN 2, 4 PM ET"],
   "vo": "Number *two*. *Grow a Garden* is on the *last* part of its Christmas event, and it's all about *snowmen*. Guides say you dig up *snow piles*, then bring Mister Flurry *three* snowballs, *two* pieces of coal, and *one* festive carrot. Every snowman gives you *one* random reward. The rarest is a pet called *Frostipede*, listed at just *half* a percent."},
  {"type": "item", "n": 3, "bg": "blue", "acc": "orange", "game": "ROBLOX STUDIO", "icon": "gear", "badge": "UPDATE",
   "title": "STUDIO USES LESS MEMORY",
   "bullets": ["UP TO 18% LESS AT STARTUP", "AI HELPERS CAN SAVE MID-TEST", "YOU APPROVE PERMISSIONS FIRST"],
   "vo": "Number *three*, for everyone who *builds* games. Roblox says Studio now uses up to *eighteen* percent less *memory* when it starts. And if you connect an *AI* helper, it can now *save* changes while you're still testing your game. It needs your *permission* first."},
  {"type": "item", "n": 4, "bg": "red", "acc": "yellow", "game": "HUNTY ZOMBIE", "icon": "crosshair", "badge": "2 CODES",
   "title": "600 LUCKY SPINS", "code": "HappyChristmasHuntyZombies!",
   "bullets": ["CHRISTMAS CODE: 400 SPINS + TRAITS", "DormeoGotFired: 200 SPINS + 50 TRAITS"],
   "vo": "Now, *codes*. Number *four*. *Hunty Zombie* has *two* big ones. The Christmas code gives *four hundred* lucky spins, and *Dormeo got fired* gives *two hundred* more. You need *level five*, and capital letters *matter*."},
  {"type": "item", "n": 5, "bg": "violet", "acc": "pink", "game": "STAND OUT", "icon": "arrow", "badge": "2 CODES",
   "title": "FREE BIZARRE ARROWS", "code": "ITSCHRISTMAS",
   "bullets": ["ITSCHRISTMAS: 5 ARROWS + 5,000 DALAS", "STEELBLOCKRUN: 1 CORPSE PART + 50 BUCKS"],
   "vo": "Number *five*. In *Stand Out*, *It's Christmas* gives *five* bizarre arrows and *five thousand* Dalas. *Steel block run* gives a *corpse part*. Join the developer's *group* first."},
  {"type": "item", "n": 6, "bg": "maroon", "acc": "orange", "game": "SHINOBI ORIGINS", "icon": "scroll", "badge": "2 CODES",
   "title": "100 SPINS + 2X LUCK", "code": "MERRYCHRISTMAS",
   "bullets": ["MERRYCHRISTMAS: 100 SPINS + 2X LUCK", "SNOWY: 2 RESETS + 25K CANDY CANES"],
   "vo": "Number *six*. In *Shinobi Origins*, *Merry Christmas* gives *one hundred* spins and *fifteen* minutes of double luck. *Snowy* gives *two* resets and *candy canes*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "THIS WEEK",
   "rows": [("STEAL AN EGG KRAMPUS ENDS", "DEC 29, 12 PM ET"), ("BROOKHAVEN NEW YEAR (LISTED)", "DEC 30, 2 PM ET"),
            ("STEAL AN EGG NEW BIOME", "JAN 1, 10 AM ET"), ("GROW A GARDEN CHRISTMAS ENDS", "JAN 2, 4 PM ET")],
   "vo": "Mark your *calendar*. *Krampus* ends December *twenty ninth*. *Brookhaven* New Year is listed for the *thirtieth*. The new *egg* biome is January *first*, and *Grow a Garden* Christmas ends January *second*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("NEW BIOME OR", "white"), ("SNOWMAN PET?", "yellow")],
   "vo": "What are *you* going for first, the new *biome* or the *snowman* pet? Comment if a code *doesn't* work, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Hunty Zombie: HappyChristmasHuntyZombies! (200 Lucky Weapon Spins + 200 Lucky Perk Spins + at least 100 Traits), DormeoGotFired (100 + 100 Lucky Spins + 50 Traits) - level 5, redeem in the lobby, case-sensitive\n"
              "Stand Out: ITSCHRISTMAS (5 Bizarre Arrows + 5,000 Dalas), STEELBLOCKRUN (1 Corpse Part + 50 SBR Bucks) - join the Studio Umbra: Europa group first\n"
              "Shinobi Origins: MERRYCHRISTMAS (100 Spins + 15 min 2x Luck), SNOWY (Skill Tree Reset + Stat Reset + 25K Candy Canes)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-28_1900_Short_600LuckySpins", "schedule_ist": "2026-12-28 19:00",
            "title": "600 FREE Lucky Spins! 3 New Roblox Codes 🎁 #roblox #shorts",
            "description": "3 new Roblox codes:\nHunty Zombie: HappyChristmasHuntyZombies! (200 Lucky Weapon Spins + 200 Lucky Perk Spins + Traits)\nHunty Zombie: DormeoGotFired (100 + 100 Lucky Spins + 50 Traits)\nStand Out: ITSCHRISTMAS (5 Bizarre Arrows + 5,000 Dalas)\n\nHunty Zombie codes need level 5 and are case-sensitive. For Stand Out, join the Studio Umbra: Europa group first.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #huntyzombie #shorts",
            "tags": ["roblox", "roblox codes", "hunty zombie codes", "stand out codes", "hunty zombie", "shorts"]},
 "long": {"file": "SS_2026-12-28_2300_Long_StealAnEggBiome", "schedule_ist": "2026-12-28 23:00",
          "title": "Roblox News Today: Steal An Egg New Biome, Grow a Garden & 6 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Steal An Egg's next biome, a cavern of glowing crystals, is on the event page for January 1 at 10 AM ET (an in-game countdown has pointed to January 2), and the Krampus Final Showdown ends December 29. Grow a Garden is on the final part of its Christmas event, where you build snowmen for rewards. Roblox Studio now uses up to 18% less memory at startup. Plus 6 new codes for Hunty Zombie, Stand Out and Shinobi Origins.\n\nChapters:\n0:00 Intro\n0:11 Steal An Egg New Biome\n0:36 Grow a Garden Snowmen\n0:58 Studio Uses Less Memory\n1:14 Hunty Zombie Codes\n1:27 Stand Out Codes\n1:38 Shinobi Origins Codes\n1:48 This Week\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "steal an egg", "steal an egg new biome", "steal an egg update", "grow a garden", "grow a garden snowman", "hunty zombie codes", "stand out codes", "shinobi origins codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-29_0100_Short_StealAnEggBiome", "schedule_ist": "2026-12-29 01:00",
            "title": "Steal An Egg Is Getting a NEW Biome! 🥚 #roblox #shorts",
            "description": "Steal An Egg's event page lists a new biome for January 1 at 10 AM ET: a hidden cavern with glowing crystals, mysterious eggs and new pets (an in-game countdown has pointed to January 2, so check both days). The Krampus Final Showdown ends December 29 at 12 PM ET. Trading is delayed with no new date, so don't trust anyone selling early access.\n\nTimes are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #stealanegg #shorts",
            "tags": ["roblox", "roblox news", "steal an egg", "steal an egg new biome", "steal an egg update", "shorts"]},
 "short3": {"file": "SS_2026-12-29_0300_Short_OneCode3Games", "schedule_ist": "2026-12-29 03:00",
            "title": "1 Code Works in 3 Roblox Games! FREE Rewards 👀 #roblox #shorts",
            "description": "Type MERRYCHRISTMAS in these 3 Roblox games:\nShinobi Origins: MERRYCHRISTMAS (100 Spins + 15 min 2x Luck)\nRENPO: MERRYCHRISTMAS (100 BUX + 3 Saved Resurrection Stones + Frosty the Snowfriend + Festive Penguin)\nFour Blues: MERRYCHRISTMAS (2 Race Rerolls + 2 Clan Rerolls + Mystery Crate + 1,225 Beli; one guide says it ends December 30)\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shinobiorigins #shorts",
            "tags": ["roblox", "roblox codes", "shinobi origins codes", "renpo codes", "four blues codes", "shorts"]},
}
