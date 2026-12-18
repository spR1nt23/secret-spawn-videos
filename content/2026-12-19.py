# Secret Spawn - 19 Dec 2026 content (Saturday)
# Panel note: hook = code or FREE in the first frame and first sentence says what you win; Shorts 20-35 s; one easy
# question at the end; codes from sources updated in the last 48 h, outro asks viewers to comment if a code doesn't work;
# popular games + event calendar. short1 + short3 are code Shorts, short2 is the news Short (Roblox Reality).
# Long uses the "Everything Happening on Roblox This Week" pattern (good performer for long videos).
# Sources (checked 18 Dec 2026; about.roblox.com, devforum, beebom, progameguides, pcgamer, elyxir, adoptme.fandom were
# not fetchable from this machine (WebFetch DNS block), so web search snippets were used):
#  Roblox Reality first player preview: about.roblox.com/newsroom/2026/12/inside-roblox-realitys-first-player-preview
#    + beebom.com/roblox-ai-reality-mode-preview-out-now (Dec 17) + @Roblox_RTC / @RoUtilityNews on X + geekiki:
#    "early research preview", video world model turns engine frames photorealistic, streamed to player without changing
#    gameplay; select Roblox Plus subscribers in the U.S. aged 13+; several high-traffic experiences (names not listed);
#    expands to more players over the coming months; no wide-release date. 15-min session length = reports only (not used).
#  Third-party apps reminder: devforum.roblox.com/t/a-reminder-about-third-party-apps-launchers-and-extensions/5027773
#    (+ Weekly Recap Dec 7-11 "updated guidance for third-party apps and extensions" + doctorglitch): bootstrappers,
#    launchers and browser extensions are subject to the Terms of Use; modifying the app, files or memory, e.g. replacing
#    in-app assets (custom UI themes, cursors, fonts) is not allowed; no app named, no new detection/bans announced.
#  Adopt Me Christmas week 3 (Dec 18): bloxb.com + elyxir.gg preview + adoptme.fandom Christmas_Event_(2026): six new
#    pets, Snow Globe Box (4 pets, names TBA), Gingerbread Friend bought with Gingerbread, Lebkuchen Chinchilla (Robux,
#    price not confirmed -> not said), Christmas Furniture Frenzy returns. Said "previews list".
#  Fischmas 3 (fischipedia 2.14, Dec 12 17:00 UTC; Krampus-Kutter rod 10,000 Peppermints per sportskeeda/ofzen/rosenberry);
#    Fischmas end Jan 9 (see 2026-12-13 file).
#  99 Nights Christmas week 2: guides list Dec 19 (week 1 ends Dec 19 10:25 UTC) -> "guides list".
#  Brookhaven Winter Festival to Jan 1 (2026-12-12 file), RIVALSMAS to early January (2026-12-15 file).
#  Codes:
#    RIVALS FREE210 (3 Keys): robloxden + pockettactics + rivalspulse (Dec 16/17); follow a developer first;
#      FREE codes rotate at like milestones.
#    Fisch SaintNick (250 Peppermints, 30 Northstar Bait, 30 Gingerbread Grub, 30 Mistletoe Cluster, 30 Candy Cane Cluster,
#      Bag of Gifts Bobber, Saint Nick title): robloxden + voxelupdates + timesaver (beebom working). FFBooyah says
#      Snowglobe Bobber (outlier) -> majority used.
#    Blue Lock Rivals (Yukimiya update Dec 13): YUKIMIYAREVAMP (5 Lucky Style + 5 Lucky Flow Spins), CHRISTMASCOMING
#      (5 Lucky Spins; style/OG conflicting -> "lucky spins"), NEWTRAILERSOON (5 Lucky Flow Spins): progameguides
#      + tryhardguides + gamesradar + twinfinite (Dec 2026). Level 10 + official group.
#    Not used: 99 Nights codes (already given), Grow a Garden (no new codes; FREESEED is Grow a Garden 2 per gamer-guides),
#      Blox Fruits (no new codes), The Forge (conflicting), Kontra VISITS8M / Ro DXD / Deceive (small games, single source).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("3 NEW FREE", "white"), ("ROBLOX CODES", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Free *RIVALS* keys, a free *Fisch* bobber, and *ten* free *spins*! *Three* brand new codes."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "RIVALS", "icon": "crosshair", "badge": "NEWEST",
    "title": "3 FREE KEYS", "code": "FREE210",
    "vo": "First, *RIVALS* code *free two ten* gives *three* keys. Use it *before* the next like goal."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "FISCH", "icon": "fish", "badge": "FISCHMAS",
    "title": "FREE BOBBER + TITLE", "code": "SaintNick",
    "vo": "Next, *Fisch* code *Saint Nick* gives *two fifty* Peppermints, the *Bag of Gifts* bobber, and a *title*."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "NEW",
    "title": "10 FREE SPINS", "code": "YUKIMIYAREVAMP",
    "vo": "And *Blue Lock Rivals* code *Yukimiya revamp* gives *ten* lucky spins. You need *level ten*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which code are you using *first*? If one *doesn't* work, *comment* below."},
  ]},
 "short2": {
  "title_lines": [("ROBLOX", "white"), ("LOOKS REAL?", "yellow")], "tag": "AI PREVIEW",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "Roblox games can now look *real*, but only *some* players can see it."},
   {"type": "item", "n": 1, "bg": "violet", "acc": "yellow", "game": "ROBLOX REALITY", "icon": "sparkles", "badge": "LIVE NOW",
    "title": "AI REALITY MODE",
    "vo": "It's called *Roblox Reality*. An *AI* model makes game frames look *photorealistic* in *real time*."},
   {"type": "item", "n": 2, "bg": "red", "acc": "green", "game": "WHO GETS IT", "icon": "wallet", "badge": "PLUS ONLY",
    "title": "PLUS MEMBERS, US, 13+",
    "vo": "Right now it's only for *select* Roblox *Plus* members in the *U S*, aged *thirteen* and up."},
   {"type": "item", "n": 3, "bg": "blue", "acc": "orange", "game": "ROBLOX REALITY", "icon": "gamepad", "badge": "PREVIEW",
    "title": "SAME GAMEPLAY",
    "vo": "It runs in a *few* popular games, gameplay *doesn't* change, and *more* players get it in the coming *months*."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("WOULD YOU", "white"), ("TURN IT ON?", "yellow")],
    "vo": "Would *you* turn it on? *Yes* or *no*, tell me in the *comments*!"},
  ]},
 "short3": {
  "title_lines": [("20 FREE", "white"), ("BLUE LOCK SPINS", "yellow")], "tag": "BLUE LOCK RIVALS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Twenty* free spins in *Blue Lock Rivals*! *Three* codes that work *right now*."},
   {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "NEWEST",
    "title": "10 FREE SPINS", "code": "YUKIMIYAREVAMP",
    "vo": "First, *Yukimiya revamp* gives *five* lucky *style* spins and *five* lucky *flow* spins."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "green", "game": "BLUE LOCK RIVALS", "icon": "gift", "badge": "XMAS",
    "title": "5 FREE SPINS", "code": "CHRISTMASCOMING",
    "vo": "Next, *Christmas coming* gives *five* more lucky *spins*."},
   {"type": "item", "n": 3, "bg": "blue", "acc": "pink", "game": "BLUE LOCK RIVALS", "icon": "ticket", "badge": "+5",
    "title": "5 FLOW SPINS", "code": "NEWTRAILERSOON",
    "vo": "And *new trailer soon* adds *five* lucky *flow* spins. Be *level ten* and join the *group* first."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Who's your *main*? And *comment* if a code *doesn't* work."},
  ]},
}

LONG = {
 "thumb": [("ROBLOX LOOKS REAL?", "white"), ("+ 5 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX THIS WEEK", "white"), ("+5 FREE CODES", "yellow")], "tag": "DEC 13-19",
   "vo": "*Five* free *codes*, and Roblox games can now look *real*! Here's *everything* happening on Roblox this week, from *Adopt Me* to *Fisch*. Let's go."},
  {"type": "item", "n": 1, "bg": "violet", "acc": "yellow", "game": "ROBLOX REALITY", "icon": "sparkles", "badge": "PREVIEW",
   "title": "GAMES LOOK REAL",
   "bullets": ["AI MAKES FRAMES PHOTOREALISTIC", "SELECT PLUS MEMBERS, US, 13+", "A FEW POPULAR GAMES", "MORE PLAYERS IN COMING MONTHS"],
   "vo": "Number *one*. Roblox started a preview of *Roblox Reality*. An *AI* model takes the game's frames and makes them look *photorealistic* in *real time*, without changing *gameplay*. For now it's only for *select Plus* members in the *U S*, aged *thirteen* and up, in a *few* popular games, with *more* players over the coming *months*."},
  {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "THIRD-PARTY APPS", "icon": "shield", "badge": "REMINDER",
   "title": "LAUNCHER RULES",
   "bullets": ["LAUNCHERS + EXTENSIONS: TERMS OF USE", "NO CHANGING APP FILES OR MEMORY", "CUSTOM FONTS, CURSORS, UI THEMES", "NO NEW BANS ANNOUNCED"],
   "vo": "Number *two*. Roblox posted a *reminder* about third-party *launchers* and browser *extensions*. They have to follow the *Terms of Use*, and tools that change the app's *files* or *memory*, like swapping *fonts*, *cursors*, or *UI themes*, are *not allowed*. Roblox didn't name any app, and didn't announce new *bans*."},
  {"type": "item", "n": 3, "bg": "maroon", "acc": "pink", "game": "ADOPT ME", "icon": "paw", "badge": "WEEK 3",
   "title": "SIX NEW PETS",
   "bullets": ["6 NEW CHRISTMAS PETS", "SNOW GLOBE BOX: 4 PETS", "GINGERBREAD FRIEND", "FURNITURE FRENZY IS BACK"],
   "vo": "Number *three*. *Adopt Me's* Christmas *week three* dropped on *December eighteenth*. Previews list *six* new pets, a *Snow Globe Box* with *four* of them, a *Gingerbread Friend* you buy with *Gingerbread*, and the return of *Furniture Frenzy*."},
  {"type": "item", "n": 4, "bg": "red", "acc": "yellow", "game": "RIVALS", "icon": "crosshair", "badge": "NEW CODE",
   "title": "3 FREE KEYS", "code": "FREE210",
   "bullets": ["FREE210: 3 KEYS", "FOLLOW A DEVELOPER FIRST", "ENDS AT THE NEXT LIKE GOAL"],
   "vo": "Now, *codes*. Number *four*. *RIVALS* has a new one, *free two ten*, for *three* keys. Follow a *developer* first, and use it *before* the next like goal."},
  {"type": "item", "n": 5, "bg": "blue", "acc": "green", "game": "FISCH", "icon": "fish", "badge": "FISCHMAS",
   "title": "FREE BOBBER + TITLE", "code": "SaintNick",
   "bullets": ["SaintNick: 250 PEPPERMINTS", "30 EACH OF 4 FESTIVE BAITS", "BAG OF GIFTS BOBBER + TITLE", "KRAMPUS-KUTTER: 10,000 PEPPERMINTS"],
   "vo": "Number *five*. *Fischmas* is live in *Fisch*, and code *Saint Nick* gives *two hundred fifty* Peppermints, *thirty* of four festive *baits*, the *Bag of Gifts* bobber, and a *title*. Save up, because the new *Krampus Kutter* rod costs *ten thousand* Peppermints."},
  {"type": "item", "n": 6, "bg": "green", "acc": "orange", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "3 CODES",
   "title": "20 FREE SPINS", "code": "YUKIMIYAREVAMP",
   "bullets": ["YUKIMIYAREVAMP: 5 STYLE + 5 FLOW", "CHRISTMASCOMING: 5 LUCKY SPINS", "NEWTRAILERSOON: 5 FLOW SPINS", "LEVEL 10 + GROUP"],
   "vo": "And number *six*. *Blue Lock Rivals* got the *Yukimiya* update, and *three* codes give *twenty* spins: *Yukimiya revamp*, *Christmas coming*, and *new trailer soon*. You need *level ten* and the *group*."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "THIS WEEKEND",
   "rows": [("99 NIGHTS XMAS WEEK 2", "DEC 19"), ("BROOKHAVEN WINTER FEST", "TO JAN 1"),
            ("FISCHMAS", "TO JAN 9"), ("RIVALSMAS", "EARLY JAN")],
   "vo": "This *weekend*. Guides list *99 Nights* Christmas *week two* for *December nineteenth*. *Brookhaven's* Winter Festival runs to *January first*, *Fischmas* to *January ninth*, and *RIVALSMAS* to early *January*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WOULD YOU TRY", "white"), ("ROBLOX REALITY?", "yellow")],
   "vo": "That's the *week*. Would *you* try *Roblox Reality*? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("RIVALS: FREE210 (3 Keys)\n"
              "Fisch: SaintNick (250 Peppermints, 30 Northstar Bait, 30 Gingerbread Grub, 30 Mistletoe Cluster, 30 Candy Cane Cluster, Bag of Gifts Bobber, Saint Nick title)\n"
              "Blue Lock Rivals: YUKIMIYAREVAMP (5 Lucky Style Spins + 5 Lucky Flow Spins), CHRISTMASCOMING (5 Lucky Spins), NEWTRAILERSOON (5 Lucky Flow Spins)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-19_1900_Short_NewCodes", "schedule_ist": "2026-12-19 19:00",
            "title": "FREE RIVALS Keys, Fisch Bobber & 10 Spins: 3 New Codes 🎁 #roblox #shorts",
            "description": "3 new Roblox codes:\nRIVALS: FREE210 (3 Keys; follow a developer first, ends at the next like goal)\nFisch: SaintNick (250 Peppermints, festive baits, Bag of Gifts Bobber + Saint Nick title)\nBlue Lock Rivals: YUKIMIYAREVAMP (5 Lucky Style + 5 Lucky Flow Spins; level 10 + group)\n\nCodes are case-sensitive, type them exactly.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #rivals #shorts"},
 "long": {"file": "SS_2026-12-19_2300_Long_ThisWeek", "schedule_ist": "2026-12-19 23:00",
          "title": "Everything Happening on Roblox This Week (Dec 13-19) 🚨 #roblox",
          "description": "Everything happening on Roblox this week: Roblox started an early preview of Roblox Reality, an AI model that makes game frames look photorealistic in real time without changing gameplay (select Roblox Plus members in the U.S., 13+, in a few popular games; more players over the coming months). Roblox also reminded players that third-party launchers and extensions must follow the Terms of Use, and Adopt Me's Christmas week 3 arrived on December 18 with six new pets (per previews). Plus 5 free codes from RIVALS, Fisch and Blue Lock Rivals.\n\nChapters:\n0:00 Intro\n0:09 Roblox Reality AI Preview\n0:30 Third-Party Apps Reminder\n0:51 Adopt Me Christmas Week 3\n1:06 RIVALS Code\n1:16 Fisch SaintNick Code\n1:31 Blue Lock Rivals Codes\n1:44 This Weekend\n1:58 Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox reality", "roblox ai", "roblox plus", "adopt me christmas", "rivals codes", "fisch codes", "fischmas", "blue lock rivals codes", "roblox christmas"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-20_0100_Short_RobloxReality", "schedule_ist": "2026-12-20 01:00",
            "title": "Roblox Games Can Now Look REAL (AI Preview) 🤯 #roblox #shorts",
            "description": "Roblox started an early research preview of Roblox Reality: an AI model that makes game frames look photorealistic in real time, without changing gameplay. Right now it's only for select Roblox Plus members in the U.S. aged 13+, in a few popular games, and Roblox says more players will get it over the coming months.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "short3": {"file": "SS_2026-12-20_0300_Short_BlueLockCodes", "schedule_ist": "2026-12-20 03:00",
            "title": "20 FREE Blue Lock Rivals Spins: 3 Codes ⚽ #roblox #shorts",
            "description": "3 Blue Lock Rivals codes:\nYUKIMIYAREVAMP (5 Lucky Style Spins + 5 Lucky Flow Spins)\nCHRISTMASCOMING (5 Lucky Spins)\nNEWTRAILERSOON (5 Lucky Flow Spins)\n\nYou need level 10 and to join the official group first.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #bluelockrivals #shorts"},
}
