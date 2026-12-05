# Secret Spawn - 6 Dec 2026 content (Sunday)
# Sources (checked 5 Dec 2026; devforum.roblox.com, beebom.com, timesaver.gg were not fetchable from this machine,
# so web search snippets were used):
#  Roblox Wallet rollout (follow-up to the Nov 9 newsroom story): DevForum "Introducing Roblox Wallet and Card: Get Paid
#    Faster" (Dec 3 2026 rollout update) devforum.roblox.com/t/introducing-roblox-wallet-and-card-get-paid-faster/4865505 ;
#    create.roblox.com/updates (changelog: rolling out to eligible US creators, paid in USD every business day, bank
#    transfer any time) ; DevForum "Weekly Recap: November 30 - December 4, 2026" (Wallet rollout update)
#    devforum.roblox.com/t/weekly-recap-november-30-december-4-2026/5016804 ; about.roblox.com/newsroom/2026/09/
#    rdc-2026-the-world-needs-more-play (US independent creators 18+, international later, Card 2027).
#    First wave: US independent sole proprietors 18+, invited + approved (email + Creator Hub notice, apply in
#    Creator Hub > Finances); opt-in; DevEx stays in the US until mid-2027. "30,000 Robux per month" claim (X only) -> not given.
#  Paid Access Demo Mode (Dec 1-2 2026): create.roblox.com/docs/production/monetization/paid-access-robux ;
#    create.roblox.com/docs/production/monetization/paid-access-local-currency (Enable Demo Mode in Access Settings;
#    anyone can join without paying; creators limit non-buyers via MarketplaceService:PlayerOwnsAssetAsync) ;
#    Weekly Recap Nov 30 - Dec 4 2026 ; roblox.fandom.com Timeline of Roblox history/2026 (Dec 2 paid access demos).
#    "one session" limit only in a summary -> not given.
#  Fisch Advent Calendar 2026 (follow-up to Nov 28 Minor Update story): Dec 1-31, 31 daily rewards, Tom Elf NPC near the
#    Moosewood Christmas tree; Day 1 Mistletoe Bobber, Day 2 Candy Cane Cluster bait x20, Day 3 Christmas Tree Lantern,
#    Day 4 Christmas Hat (companion hat), Day 5 Nutcracker Caster rod:
#    sportskeeda.com/roblox-news/all-advent-calendar-christmas-2026-rewards-fisch ; beebom.com/fisch-advent-calendar-2026/ ;
#    progameguides.com/roblox/complete-fisch-advent-calendar-rewards-for-2026/ ; u7buy.com/blog/fischmas-event-guide/
#    (Robux skip prices conflict -> not given; MMOExp list shifted by one day -> ignored)
#  List: Plus Days end Dec 7 (2026-12-05.py), Adopt Me week 1 ends Dec 11, Sol's RNG Ado concert Dec 12, Fisch Advent ends Dec 31
#  Codes:
#    Rooster Rivals 13MILLIONVISITS (13,000 Coins + 13M trophy + 1 hour 2x XP + "13M Legend" title):
#      destructoid.com/rooster-rivals-roblox-codes/ (Dec 1) ; ggrecon.com/roblox/codes/ (Dec 4) ;
#      progameguides.com/roblox/roblox-rooster-rivals-codes/
#    Snipe For Animals WINTERISCOMING (2x Money 5 min), R4NG3 (2x Training 5 min):
#      destructoid.com/snipe-for-animals-codes/ (Nov 30) ; supercheats.com/snipe-for-animals-codes (Nov 30) ;
#      tryhardguides.com/snipe-for-animals-codes/ ; pockettactics.com/snipe-for-animals-codes
#    Hide & Block 1MVISITS (200 Coins), GAMEMODES (150 Coins); join the Hide & Block group:
#      timesaver.gg/blog/hide-and-block-codes (Dec 4) ; mrguider.org/roblox/hide-and-block-codes/ (Dec 1) ;
#      ggrecon.com/guides/all-hide-block-codes-to-redeem-free-rewards/ (Nov 29)
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("ROBLOX WALLET", "white"), ("IS ROLLING OUT", "yellow")], "tag": "CREATORS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Roblox *Wallet* is rolling *out*. *Three* things to *know*."},
   {"type": "item", "n": 1, "bg": "green", "acc": "green", "game": "ROBLOX WALLET", "icon": "wallet", "badge": "US ONLY",
    "title": "ROLLING OUT NOW",
    "vo": "Number *one*. Roblox is inviting eligible *creators* in the *U S* to open a *wallet* right now."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "yellow", "game": "ROBLOX WALLET", "icon": "chart", "badge": "DAILY",
    "title": "PAID EVERY BUSINESS DAY",
    "vo": "Number *two*. Earnings get paid in *dollars* every *business day*, and you can move them to your *bank*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "ROBLOX WALLET", "icon": "shield", "badge": "18+",
    "title": "INVITE ONLY FOR NOW",
    "vo": "Number *three*. It's *invite only* for creators *eighteen* and up, and *DevEx* stays until *mid twenty twenty seven*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WOULD YOU", "white"), ("SWITCH?", "yellow")],
    "vo": "Would you switch to *Wallet* or keep *DevEx*? Tell me in the *comments*."},
  ]},
 "short2": {
  "title_lines": [("3 CODES YOU", "white"), ("PROBABLY MISSED", "yellow")], "tag": "NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* free Roblox *codes* you probably *missed*. Grab them *fast*."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "yellow", "game": "ROOSTER RIVALS", "icon": "trophy", "badge": "NEW",
    "title": "13,000 FREE COINS", "code": "13MILLIONVISITS",
    "vo": "First, *Rooster Rivals*. Code *thirteen million visits* gives *thirteen thousand* coins and *double* XP."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "blue", "game": "SNIPE FOR ANIMALS", "icon": "crosshair", "badge": "2X CASH",
    "title": "DOUBLE MONEY", "code": "WINTERISCOMING",
    "vo": "Next, *Snipe for Animals*. Code *winter is coming* gives *double* money for *five* minutes."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "HIDE & BLOCK", "icon": "blocks", "badge": "JOIN GROUP",
    "title": "200 FREE COINS", "code": "1MVISITS",
    "vo": "And *Hide and Block*. Join the *group*, then code *one M visits* gives *two hundred* coins."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("WORKED?", "yellow")],
    "vo": "Codes can *expire* fast. Which one *worked* for you?"},
  ]},
 "short3": {
  "title_lines": [("FISCH ADVENT", "white"), ("CALENDAR", "yellow")], "tag": "DEC 1-31",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Fisch* has a *free* gift *every* day this month. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "FISCH", "icon": "gift", "badge": "31 GIFTS",
    "title": "A GIFT EVERY DAY",
    "vo": "Number *one*. The *advent calendar* has *thirty one* daily gifts. Claim them from *Tom Elf* in *Moosewood*."},
   {"type": "item", "n": 2, "bg": "red", "acc": "orange", "game": "FISCH", "icon": "hat", "badge": "DAYS 1-4",
    "title": "BOBBER, BAIT + HAT",
    "vo": "Number *two*. The first gifts were a *mistletoe* bobber, *candy cane* bait, a *lantern* and a *Christmas hat*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "green", "game": "FISCH", "icon": "fish", "badge": "DAY 5",
    "title": "FREE NUTCRACKER ROD",
    "vo": "Number *three*. Day *five* is a new *rod*, the *Nutcracker Caster*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("BEST GIFT", "white"), ("SO FAR?", "yellow")],
    "vo": "What's the *best* gift so far? Tell me *below*."},
  ]},
}

LONG = {
 "thumb": [("ROBLOX WALLET", "white"), ("+ 5 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 6",
   "vo": "Here's today's *Roblox news*. Roblox *Wallet* is rolling *out*, paid games can now have *demos*, *Fisch* is giving a gift *every day*, and I've got *five* new *codes*. Let's go."},
  {"type": "item", "n": 1, "bg": "green", "acc": "green", "game": "ROBLOX WALLET", "icon": "wallet", "badge": "ROLLING OUT",
   "title": "WALLET IS ROLLING OUT",
   "bullets": ["INVITES FOR US CREATORS", "PAID IN USD EVERY BUSINESS DAY", "18+ INDEPENDENT CREATORS FIRST", "DEVEX STAYS UNTIL MID-2027"],
   "vo": "Number *one*. Roblox *Wallet* has started rolling *out* to eligible creators in the *U S*. Earnings are paid in *dollars* every *business day*, and you can send them to your *bank*. The first wave is *invite only*, for independent creators *eighteen* and up. *DevEx* stays in the U S until *mid twenty twenty seven*."},
  {"type": "item", "n": 2, "bg": "blue", "acc": "blue", "game": "PAID ACCESS", "icon": "ticket", "badge": "NEW",
   "title": "DEMOS FOR PAID GAMES",
   "bullets": ["TRY BEFORE YOU BUY", "CREATORS TURN IT ON", "CREATORS PICK WHAT'S FREE"],
   "vo": "Number *two*. Games that cost *Robux* to enter can now turn on *demo mode*. That means *anyone* can join and *try* the game before *buying*. The creator decides what *non buyers* can do, so some parts may stay *locked*."},
  {"type": "item", "n": 3, "bg": "navy", "acc": "yellow", "game": "FISCH", "icon": "gift", "badge": "DEC 1-31",
   "title": "ADVENT CALENDAR",
   "bullets": ["31 DAILY GIFTS", "TOM ELF IN MOOSEWOOD", "DAY 4: CHRISTMAS HAT", "DAY 5: NUTCRACKER CASTER ROD"],
   "vo": "Number *three*. *Fisch's* advent calendar runs until *December thirty first*, with *thirty one* daily gifts from *Tom Elf* in *Moosewood*. So far you got a *mistletoe* bobber, *candy cane* bait, a *lantern* and a *Christmas hat*. Day *five* is a new *rod*, the *Nutcracker Caster*."},
  {"type": "item", "n": 4, "bg": "maroon", "acc": "orange", "game": "ROOSTER RIVALS", "icon": "trophy", "badge": "NEW CODE",
   "title": "13,000 FREE COINS", "code": "13MILLIONVISITS",
   "bullets": ["13MILLIONVISITS: 13,000 COINS,", "TROPHY, TITLE + 1 HR 2X XP"],
   "vo": "Now, *codes*. Number *four*. *Rooster Rivals* has *thirteen million visits* for *thirteen thousand* coins, a *trophy*, a *title* and *double* XP."},
  {"type": "item", "n": 5, "bg": "red", "acc": "yellow", "game": "SNIPE FOR ANIMALS", "icon": "crosshair", "badge": "2 CODES",
   "title": "DOUBLE MONEY", "code": "WINTERISCOMING",
   "bullets": ["WINTERISCOMING: 2X MONEY (5 MIN)", "R4NG3: 2X TRAINING (5 MIN)"],
   "vo": "Number *five*. *Snipe for Animals* has *winter is coming* for *double* money, and *R four N G three* for *double* training."},
  {"type": "item", "n": 6, "bg": "violet", "acc": "pink", "game": "HIDE & BLOCK", "icon": "blocks", "badge": "2 CODES",
   "title": "FREE COINS", "code": "1MVISITS",
   "bullets": ["1MVISITS: 200 COINS", "GAMEMODES: 150 COINS", "JOIN THE GAME'S GROUP FIRST"],
   "vo": "And number *six*. *Hide and Block* has *one M visits* for *two hundred* coins, and *game modes* for *one fifty*. Join the *group* first."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("PLUS DAYS END", "DEC 7"), ("ADOPT ME WEEK 1 ENDS", "DEC 11"),
            ("SOL'S RNG ADO CONCERT", "DEC 12"), ("FISCH ADVENT ENDS", "DEC 31")],
   "vo": "Coming up. Free *Plus Days* end *December seventh*, Adopt Me's Christmas week *one* ends *December eleventh*, the next *Ado* concert in *Sol's R N G* is *December twelfth*, and *Fisch's* calendar ends *December thirty first*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WOULD YOU TRY", "white"), ("A DEMO FIRST?", "yellow")],
   "vo": "That's *today's* news. Would you try a *demo* before buying a game? Tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Rooster Rivals: 13MILLIONVISITS (13,000 Coins, 13M trophy, title + 1 hour of 2x XP)\n"
              "Snipe For Animals: WINTERISCOMING (2x Money for 5 minutes), R4NG3 (2x Training for 5 minutes)\n"
              "Hide & Block: 1MVISITS (200 Coins), GAMEMODES (150 Coins); join the game's Roblox group first")

UPLOAD = {
 "short1": {"file": "SS_2026-12-06_1900_Short_RobloxWallet", "schedule_ist": "2026-12-06 19:00",
            "title": "Roblox Wallet Is Rolling Out Now! 💵 #roblox #shorts",
            "description": "Roblox Wallet has started rolling out to eligible creators in the US. Earnings are paid in US dollars every business day and can be moved to a bank account. The first wave is invite-only for independent creators 18+, and DevEx stays available in the US until mid-2027.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxstudio #shorts"},
 "long": {"file": "SS_2026-12-06_2300_Long_NewsToday", "schedule_ist": "2026-12-06 23:00",
          "title": "Roblox News Today: Roblox Wallet, Paid Game Demos & 5 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Roblox Wallet has started rolling out to eligible US creators, with earnings paid in US dollars every business day (invite-only for independent creators 18+ at first; DevEx stays in the US until mid-2027). Paid access games can now turn on demo mode, so anyone can join and try the game before buying, while creators choose what non-buyers can do. And Fisch's 2026 Advent Calendar gives 31 daily gifts until Dec 31, including a free Nutcracker Caster rod on day 5. Plus 5 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:11 Roblox Wallet Is Rolling Out\n0:31 Demos for Paid Access Games\n0:45 Fisch Advent Calendar 2026\n1:02 Rooster Rivals, Snipe For Animals + Hide & Block Codes\n1:28 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox wallet", "roblox devex", "roblox paid access demo", "fisch advent calendar", "fisch nutcracker caster", "rooster rivals codes", "snipe for animals codes", "hide and block codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-07_0100_Short_MissedCodes", "schedule_ist": "2026-12-07 01:00",
            "title": "3 Roblox Codes You Probably Missed 👀 #roblox #shorts",
            "description": "3 Roblox codes:\nRooster Rivals: 13MILLIONVISITS (13,000 Coins + 2x XP)\nSnipe For Animals: WINTERISCOMING (2x Money for 5 minutes)\nHide & Block: 1MVISITS (200 Coins; join the game's group first)\n\nCodes may expire at any time, so redeem them fast!\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-07_0300_Short_FischAdvent", "schedule_ist": "2026-12-07 03:00",
            "title": "Fisch Advent Calendar Has a FREE Rod! 🎣 #roblox #shorts",
            "description": "Fisch's 2026 Advent Calendar runs Dec 1-31 with 31 daily gifts from Tom Elf in Moosewood. The first days gave a Mistletoe Bobber, Candy Cane bait, a Christmas Tree Lantern and a Christmas Hat, and day 5 is the Nutcracker Caster rod.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
}
