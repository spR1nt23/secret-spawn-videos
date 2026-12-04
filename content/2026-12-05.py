# Secret Spawn - 5 Dec 2026 content (Saturday)
# Sources (checked 4 Dec 2026; devforum.roblox.com, create.roblox.com, pocketgamer.biz, beebom.com were not fetchable
# from this machine, so web search snippets were used):
#  Adopt Me Christmas update (official Roblox event page "ADOPT ME XMAS UPDATE!", Dec 5 12:05 PM ET -> Dec 11 = week 1;
#    Gingerbread to collect, new games to play, new pets and items): roblox.com/events/3769386525643637299 (via
#    funsoft.app/roblox-christmas/) ; Admin Abuse 17:00 UTC = 12:00 PM ET, update 17:05 UTC = 12:05 PM ET:
#    timesaver.gg/blog/adopt-me-advent-calendar ; ssegold.com/adopt-me-christmas-2026 ;
#    mobilegaminghub.com/roblox-christmas-events-2026/ ; adoptme.fandom.com/wiki/Christmas_Event_(2026)
#    (pet names not revealed yet -> not given; Advent Calendar Dec 1-25 per timesaver.gg only)
#  Web Play public beta (DevForum Announcements "Web Play Public Beta Now Rolling Out", Dec 1 2026): "Play in browser"
#    button in Chrome on Windows, Mac and Android, rolling out to accounts gradually, only on devices above a minimum
#    spec; iPhone not supported (WebKit); voice chat, haptics, in-game video and video ads disabled; may freeze / use
#    more memory; more browsers planned in the coming months:
#    devforum.roblox.com/t/web-play-public-beta-now-rolling-out/5011667 ; beebom.com/roblox-browser-beta-launched/ ;
#    pocketgamer.biz/roblox-begins-public-beta-for-browser-based-game-access-on-chrome/ ;
#    trustedreviews.com/news/you-can-now-play-roblox-in-your-browser-but-theres-a-catch ;
#    mlq.ai/news/roblox-now-plays-in-chrome-with-no-install-on-windows-mac-and-android/ ;
#    promptowy.com/en/roblox-web-play-google-chrome-beta-no-install-requirements/
#  Plus Days Dec 3-7 (DevForum "Introducing Plus Days: December 3-7"; Roblox on X via RTC): accounts older than 7 days in
#    available regions can opt in to core Roblox Plus perks for free, no payment info; 10% off Robux purchases in games and
#    Marketplace (Roblox covers the discount, creators get full price); free private servers; profile frames/backgrounds/
#    themes; no Limited trading/reselling or publishing items; Robux sending capped at 100; does not auto-renew; daily
#    free items disputed -> not given: devforum.roblox.com/t/introducing-plus-days-december-3-7/5012637 ;
#    x.com/Roblox_RTC/status/2128568099507257618 ; doctorglitch.com/roblox-plus-days-free-roblox-plus/ ;
#    bloxodes.com/articles/roblox-plus-days-free-plus ; beebom.com/how-to-get-free-roblox-plus/
#  List: Sol's RNG Ado concert #2 Dec 12 (see 2026-12-01.py)
#  Codes:
#    Run a Christmas Tree Lot SNOWWOLF (2x Reputation for 30 min; added Nov 30): robloxden.com/game-codes/run-a-christmas-tree-lot
#      (checked Dec 3) ; beebom.com/run-a-christmas-tree-lot-codes/ (Dec 2) ; newgame.co.jp ... /codes/ (Dec 4)
#    RIVALS COMMUNITY28 (1 Community Wrap, random weapon; follow the developer to redeem):
#      progameguides.com/roblox/rivals-codes/ ; gamesradar.com/games/fps/roblox-rivals-codes/ ;
#      promptowy.com/en/roblox/codes/rivals/ (Dec 3) ; allthings.how (follow requirement)
#    Roblox Is Unbreakable RIUISUNBREAKABLE (EXP Booster 24h + Pure Arrows + Mastery DISCs; amounts differ by source):
#      pockettactics.com/roblox-is-unbreakable-codes (Dec 3) ; destructoid.com/roblox-is-unbreakable-codes/ ;
#      progameguides.com/roblox-is-unbreakable/roblox-is-unbreakable-codes/ ; robloxden.com
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("ADOPT ME", "white"), ("CHRISTMAS IS HERE", "yellow")], "tag": "DEC 5",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Adopt Me's* Christmas update drops *today*. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "ADOPT ME", "icon": "tree", "badge": "12:05 PM ET",
    "title": "DROPS AT NOON ET",
    "vo": "Number *one*. It's set for *twelve oh five* p m *Eastern*, right after an *admin abuse* party."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "ADOPT ME", "icon": "gift", "badge": "WEEK 1",
    "title": "COLLECT GINGERBREAD",
    "vo": "Number *two*. You collect *gingerbread*, play *new* minigames, and earn *new* pets and *items*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "ADOPT ME", "icon": "snowflake", "badge": "DEC 11",
    "title": "WEEK ONE ENDS DEC 11",
    "vo": "Number *three*. Week *one* runs until *December eleventh*, so more is *coming*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT PET", "white"), ("DO YOU WANT?", "yellow")],
    "vo": "What *Christmas pet* are you hoping for? Tell me in the *comments*."},
  ]},
 "short2": {
  "title_lines": [("3 FREE CODES", "white"), ("FOR THE WEEKEND", "yellow")], "tag": "NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* free Roblox *codes* for your *weekend*. Grab them *fast*."},
   {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "CHRISTMAS TREE LOT", "icon": "tree", "badge": "NEW",
    "title": "2X REPUTATION", "code": "SNOWWOLF",
    "vo": "First, *Run a Christmas Tree Lot*. Code *snow wolf* gives *double* reputation for *thirty* minutes."},
   {"type": "item", "n": 2, "bg": "red", "acc": "orange", "game": "RIVALS", "icon": "swords", "badge": "WRAP",
    "title": "FREE WEAPON WRAP", "code": "COMMUNITY28",
    "vo": "Next, *Rivals*. Code *community twenty eight* gives a *random* weapon *wrap*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "ROBLOX IS UNBREAKABLE", "icon": "arrow", "badge": "FREE",
    "title": "PURE ARROWS", "code": "RIUISUNBREAKABLE",
    "vo": "And *Roblox Is Unbreakable*. Code *R I U is unbreakable* gives pure *arrows* and an *EXP* boost."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("WORKED?", "yellow")],
    "vo": "Codes can *expire* fast. Which one *worked* for you?"},
  ]},
 "short3": {
  "title_lines": [("FREE ROBLOX PLUS", "white"), ("UNTIL DEC 7", "yellow")], "tag": "PLUS DAYS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Roblox is giving out *free* Roblox *Plus* right now. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "PLUS DAYS", "icon": "gem", "badge": "DEC 3-7",
    "title": "FREE UNTIL DEC 7",
    "vo": "Number *one*. *Plus Days* run until *December seventh*, and you just *opt in*, no *payment* needed."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "ROBLOX PLUS", "icon": "tag", "badge": "10% OFF",
    "title": "10% OFF ROBUX BUYS",
    "vo": "Number *two*. You get *ten percent* off things you buy with *Robux*, and creators still get *full* price."},
   {"type": "item", "n": 3, "bg": "blue", "acc": "blue", "game": "ROBLOX PLUS", "icon": "shield", "badge": "7+ DAYS",
    "title": "OLD ACCOUNTS ONLY",
    "vo": "Number *three*. Your account must be *older* than *seven* days, and it *won't* renew on its *own*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT WILL", "white"), ("YOU BUY?", "yellow")],
    "vo": "What are you buying with the *discount*? Tell me *below*."},
  ]},
}

LONG = {
 "thumb": [("ADOPT ME XMAS", "white"), ("+ FREE ROBLOX PLUS", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 5",
   "vo": "Here's today's *Roblox news*. *Adopt Me's* Christmas update drops *today*, Roblox now runs in your *browser*, *Plus* is free for a few *days*, and I've got *three* new *codes*. Let's go."},
  {"type": "item", "n": 1, "bg": "maroon", "acc": "orange", "game": "ADOPT ME", "icon": "gift", "badge": "TODAY",
   "title": "XMAS UPDATE TODAY",
   "bullets": ["ADMIN ABUSE AT 12 PM ET", "UPDATE AT 12:05 PM ET", "GINGERBREAD + NEW MINIGAMES", "WEEK 1 RUNS TO DEC 11"],
   "vo": "Number *one*. *Adopt Me's* Christmas update is set for *today* at *twelve oh five* p m *Eastern*. An *admin abuse* party is planned five minutes *before*. You collect *gingerbread*, play *new* minigames, and earn *new* pets and *items*. Week *one* runs until *December eleventh*."},
  {"type": "item", "n": 2, "bg": "blue", "acc": "blue", "game": "WEB PLAY", "icon": "browser", "badge": "BETA",
   "title": "PLAY IN CHROME",
   "bullets": ["CHROME ON PC, MAC + ANDROID", "NO APP DOWNLOAD", "NO IPHONE YET", "NO VOICE CHAT IN BETA"],
   "vo": "Number *two*. Roblox's *web play* beta is *rolling out*. Some players now see a *play in browser* button in *Chrome* on *PC*, *Mac* and *Android*, with no *download*. *iPhone* isn't supported, and *voice chat* is turned off for now. More *browsers* are planned in the coming *months*."},
  {"type": "item", "n": 3, "bg": "navy", "acc": "yellow", "game": "PLUS DAYS", "icon": "tag", "badge": "DEC 3-7",
   "title": "FREE ROBLOX PLUS",
   "bullets": ["FREE UNTIL DEC 7", "10% OFF ROBUX PURCHASES", "ACCOUNT 7+ DAYS OLD", "NO AUTO RENEW"],
   "vo": "Number *three*. During *Plus Days*, until *December seventh*, you can opt in to Roblox *Plus* for *free*. You get *ten percent* off *Robux* purchases, and creators still get the *full* price. Your account must be older than *seven* days, and it *won't* renew."},
  {"type": "item", "n": 4, "bg": "green", "acc": "yellow", "game": "CHRISTMAS TREE LOT", "icon": "tree", "badge": "NEW CODE",
   "title": "2X REPUTATION", "code": "SNOWWOLF",
   "bullets": ["SNOWWOLF: 2X REPUTATION (30 MIN)"],
   "vo": "Now, *codes*. Number *four*. *Run a Christmas Tree Lot* has *snow wolf* for *double* reputation for *thirty* minutes."},
  {"type": "item", "n": 5, "bg": "red", "acc": "orange", "game": "RIVALS", "icon": "swords", "badge": "NEW CODE",
   "title": "FREE WEAPON WRAP", "code": "COMMUNITY28",
   "bullets": ["COMMUNITY28: RANDOM WEAPON WRAP"],
   "vo": "Number *five*. *Rivals* has *community twenty eight* for a *random* weapon *wrap*."},
  {"type": "item", "n": 6, "bg": "violet", "acc": "pink", "game": "ROBLOX IS UNBREAKABLE", "icon": "arrow", "badge": "NEW CODE",
   "title": "PURE ARROWS", "code": "RIUISUNBREAKABLE",
   "bullets": ["RIUISUNBREAKABLE: PURE ARROWS,", "MASTERY DISCS + EXP BOOSTER"],
   "vo": "And number *six*. *Roblox Is Unbreakable* has *R I U is unbreakable* for pure *arrows*, mastery *discs* and an *EXP* booster."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("ADOPT ME CHRISTMAS UPDATE", "DEC 5"), ("PLUS DAYS END", "DEC 7"),
            ("ADOPT ME WEEK 1 ENDS", "DEC 11"), ("SOL'S RNG ADO CONCERT", "DEC 12")],
   "vo": "Coming up. *Adopt Me's* Christmas update is *today*, *Plus Days* end *December seventh*, Adopt Me week *one* ends *December eleventh*, and the next *Ado* concert in *Sol's R N G* is *December twelfth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WILL YOU PLAY", "white"), ("IN CHROME?", "yellow")],
   "vo": "That's *today's* news. Will you try Roblox in your *browser*? Tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Run a Christmas Tree Lot: SNOWWOLF (2x Reputation for 30 minutes)\n"
              "RIVALS: COMMUNITY28 (1 random Community Weapon Wrap; follow the developer to redeem)\n"
              "Roblox Is Unbreakable: RIUISUNBREAKABLE (Pure Arrows, Mastery DISCs + 24h EXP Booster)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-05_1900_Short_AdoptMeChristmas", "schedule_ist": "2026-12-05 19:00",
            "title": "Adopt Me Christmas Update Drops Today! 🎄 #roblox #shorts",
            "description": "Adopt Me's Christmas update is set for today, Dec 5, at 12:05 PM ET, right after a Christmas Admin Abuse at 12 PM ET. Collect Gingerbread, play new minigames and earn new pets and items. Week 1 runs until Dec 11. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "long": {"file": "SS_2026-12-05_2300_Long_NewsToday", "schedule_ist": "2026-12-05 23:00",
          "title": "Roblox News Today: Adopt Me Christmas, Free Roblox Plus & 3 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Adopt Me's Christmas update is set for today, Dec 5, at 12:05 PM ET (Admin Abuse at 12 PM ET) with Gingerbread, new minigames and new pets and items, and week 1 runs until Dec 11. Roblox's Web Play public beta is rolling out, so some players can play in Chrome on PC, Mac and Android with no download (no iPhone or voice chat yet). And during Plus Days, until Dec 7, you can opt in to Roblox Plus for free and get 10% off Robux purchases. Plus 3 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:12 Adopt Me Christmas Update Today\n0:29 Play Roblox in Chrome (Web Play Beta)\n0:46 Free Roblox Plus Days\n1:02 Christmas Tree Lot, RIVALS + Roblox Is Unbreakable Codes\n1:24 Coming Up\n1:37 Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "adopt me christmas", "adopt me christmas update", "roblox web play", "roblox in browser", "roblox plus days", "free roblox plus", "run a christmas tree lot codes", "rivals codes", "roblox is unbreakable codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-06_0100_Short_WeekendCodes", "schedule_ist": "2026-12-06 01:00",
            "title": "3 Free Roblox Codes for Your Weekend 🎁 #roblox #shorts",
            "description": "3 Roblox codes:\nRun a Christmas Tree Lot: SNOWWOLF (2x Reputation for 30 minutes)\nRIVALS: COMMUNITY28 (random Weapon Wrap; follow the developer first)\nRoblox Is Unbreakable: RIUISUNBREAKABLE (Pure Arrows + EXP Booster)\n\nCodes may expire at any time, so redeem them fast!\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-06_0300_Short_FreeRobloxPlus", "schedule_ist": "2026-12-06 03:00",
            "title": "Roblox Plus Is FREE Until Dec 7! 💸 #roblox #shorts",
            "description": "During Plus Days (Dec 3-7), Roblox lets you opt in to core Roblox Plus perks for free, with no payment info. You get 10% off Robux purchases in games and the Marketplace, and creators still get the full price. Your account must be older than 7 days, and free Plus does not renew on its own.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
}
