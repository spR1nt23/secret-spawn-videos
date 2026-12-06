# Secret Spawn - 7 Dec 2026 content (Monday)
# Sources (checked 6 Dec 2026; devforum.roblox.com, create.roblox.com and most news sites were not fetchable from this
# machine, so web search snippets were used):
#  Terrain Early Access: DevForum Announcements "Create Expansive, Immersive Worlds: Signed Distance Fields, Virtual
#    Texturing, and Projected Decals" devforum.roblox.com/t/create-expansive-immersive-worlds-signed-distance-fields-
#    virtual-texturing-and-projected-decals/5012799 ; DevForum "Weekly Recap: November 30 - December 4, 2026"
#    devforum.roblox.com/t/weekly-recap-november-30-december-4-2026/5016804 (apply to the program, opt in in account
#    settings, "Upgrade to SDF Terrain" button in the Terrain Editor) ; x.com/RobloxCreators/status/2128288626689913331
#    ("SDF for smoother terrain, Virtual Texturing for sharper materials at far distances, Projected Decals that follow
#    terrain's every curve") ; create.roblox.com/updates/roadmap (was planned for mid 2027, early access by end of 2026)
#    jkit.tools extra tools (Stamp / Fill Water / Mask) -> single third-party source, not given.
#  Next Generation Physics Solver: DevForum "[Studio Beta] Next Generation Physics Solver: A More Stable Foundation for
#    Physics" devforum.roblox.com/t/studio-beta-next-generation-physics-solver-a-more-stable-foundation-for-physics/5012672
#    (File > Beta Features + restart + Workspace property; Studio only, publishing does not switch live games;
#    live opt-in after beta; later phase makes it the default) ; Weekly Recap Nov 30 - Dec 4 2026 (Betas and Tests).
#  RIVALS Festive Event: official event card roblox.com/events/8780362138716471913 (Fri Dec 11 6:00 PM PT =
#    Dec 12 02:00 UTC = Dec 11 9:00 PM ET, until ~Jan 8/9) ; timesaver.gg/blog/roblox-rivals-festive-event
#    (event contents not announced -> not given; fandom "Dec 4" date ignored)
#  99 Nights in the Forest first Christmas update: official event card (Sat Dec 12 18:00 UTC = 1 PM ET, "Weekly
#    Christmas updates begin") ; timesaver.gg/blog/99-nights-in-the-forest-christmas-update ; roblox.com/games/
#    79546208627805 ("CHRISTMAS IS COMING" event). No Christmas code yet -> no 99 Nights code given.
#  Sol's RNG Ado concert Dec 12 (follow-up, 2026-12-01.py: 08:10 UTC = 3:10 AM ET per guides)
#  List: Plus Days end Dec 7 (2026-12-05.py), RIVALS Festive Dec 11 9 PM ET, Adopt Me week 1 ends Dec 11
#    (2026-12-05.py), 99 Nights Christmas Dec 12 1 PM ET
#  Codes:
#    Wanted WANTED (10,000 Cash), DEVV (10,000 Cash) (also FRAG / UZI / BOOM, not used); link the account via Bloxlink in
#      the official Discord first: gamingroute.com/wanted-codes/ (Dec 6, 5 working) ; beebom.com/roblox-wanted-codes/
#      (Dec 1) ; pockettactics.com/wanted-codes
#    Steal with Spider Arms HUSS (100K Strength + 1 Ice Crown Egg), CANDY (50K Strength + 300K Cash; one wiki says
#      unverified, Dexerto confirmed -> long only); finish the tutorial first:
#      dexerto.com/roblox/steal-with-spider-arms-codes-3431883/ ; sportskeeda.com/roblox-news/steal-spider-arms-codes ;
#      techwiser.com/roblox-steal-with-spider-arms-codes ; stealwithspiderarms.xyz
#    Break Apart: Mech Battles "BREAK APART" (1,000 Scrap): progameguides.com/roblox/break-apart-mech-battles-codes/
#      (Dec 4) ; gamerant.com/break-apart-mech-battles-codes-roblox/ ; tryhardguides.com/break-apart-mech-battles-codes/
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("ROBLOX TERRAIN", "white"), ("UPGRADE", "yellow")], "tag": "EARLY ACCESS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Roblox *terrain* just got a *huge* upgrade. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "green", "acc": "green", "game": "ROBLOX STUDIO", "icon": "mountain", "badge": "SDF",
    "title": "SMOOTHER TERRAIN",
    "vo": "Number *one*. New *S D F* terrain is way *smoother*, with no more *stair step* edges."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "ROBLOX STUDIO", "icon": "sparkles", "badge": "SHARPER",
    "title": "SHARP FROM FAR AWAY",
    "vo": "Number *two*. *Virtual texturing* keeps grass and rock *sharp*, even *far away*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "ROBLOX STUDIO", "icon": "brush", "badge": "EARLY ACCESS",
    "title": "DECALS FOLLOW CURVES",
    "vo": "Number *three*. *Decals* now wrap around *every curve*. It's *early access*, so builders have to *apply* first."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT WOULD", "white"), ("YOU BUILD?", "yellow")],
    "vo": "What would *you* build with it? Tell me in the *comments*."},
  ]},
 "short2": {
  "title_lines": [("3 FRESH", "white"), ("ROBLOX CODES", "yellow")], "tag": "NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* fresh Roblox *codes* for free *cash* and an *egg*. Go *fast*."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "WANTED", "icon": "gem", "badge": "LINK FIRST",
    "title": "10,000 FREE CASH", "code": "WANTED",
    "vo": "First, *Wanted*. Link your account, then code *wanted* gives *ten thousand* cash."},
   {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "STEAL WITH SPIDER ARMS", "icon": "egg", "badge": "NEW",
    "title": "FREE ICE CROWN EGG", "code": "HUSS",
    "vo": "Next, *Steal with Spider Arms*. Code *H U S S* gives strength and an *Ice Crown Egg*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "BREAK APART: MECH BATTLES", "icon": "hammer", "badge": "ALPHA",
    "title": "1,000 FREE SCRAP", "code": "BREAK APART",
    "vo": "And *Break Apart*. Code *break apart* gives *one thousand* scrap."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("FIRST?", "yellow")],
    "vo": "Codes can *expire* fast. Which one are you *redeeming* first?"},
  ]},
 "short3": {
  "title_lines": [("THIS WEEKEND", "white"), ("IS STACKED", "yellow")], "tag": "COMING UP",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*This weekend* is *stacked* on Roblox. Here are *three* events coming *Friday* and *Saturday*."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "RIVALS", "icon": "snowflake", "badge": "DEC 11 9PM ET",
    "title": "FESTIVE EVENT",
    "vo": "Number *one*. The *RIVALS Festive* event starts *December eleventh* at *nine P M* Eastern."},
   {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "99 NIGHTS IN THE FOREST", "icon": "tree", "badge": "1PM ET",
    "title": "FIRST CHRISTMAS UPDATE",
    "vo": "Number *two*. *Ninety nine Nights* gets its first *Christmas* update on the *twelfth*, at *one P M* Eastern."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "pink", "game": "SOL'S RNG", "icon": "music", "badge": "DEC 12",
    "title": "NEXT ADO CONCERT",
    "vo": "Number *three*. The next *Ado* concert in *Sol's R N G* is the same *day*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("ARE YOU PLAYING?", "yellow")],
    "vo": "Which one are *you* playing? Tell me *below*."},
  ]},
}

LONG = {
 "thumb": [("SMOOTHER TERRAIN", "white"), ("+ 5 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 7",
   "vo": "Here's today's *Roblox news*. Terrain gets *smoother*, physics gets a *new engine*, two big *Christmas* events are coming, and I've got *five* new *codes* from *three* games. Let's go."},
  {"type": "item", "n": 1, "bg": "green", "acc": "green", "game": "ROBLOX STUDIO", "icon": "mountain", "badge": "EARLY ACCESS",
   "title": "SMOOTHER TERRAIN",
   "bullets": ["SDF: NO MORE STAIR STEPS", "SHARPER MATERIALS FAR AWAY", "DECALS FOLLOW EVERY CURVE", "APPLY TO EARLY ACCESS"],
   "vo": "Number *one*. Roblox terrain got *three* upgrades in *early access*. *S D F* terrain is *smoother*, with no more *stair step* edges. *Virtual texturing* keeps materials *sharp* far away, and new *decals* follow *every curve*. Builders have to *apply* first, and this arrived ahead of the *twenty twenty seven* roadmap."},
  {"type": "item", "n": 2, "bg": "navy", "acc": "yellow", "game": "ROBLOX STUDIO", "icon": "gear", "badge": "STUDIO BETA",
   "title": "NEW PHYSICS SOLVER",
   "bullets": ["MORE STABLE PHYSICS", "TURN ON IN BETA FEATURES", "STUDIO ONLY FOR NOW", "LIVE GAMES LATER"],
   "vo": "Number *two*. A *next generation* physics solver is now in *Studio beta*. Roblox says it's *more stable*. You turn it on in *beta features*, but it's *Studio only* for now. *Live games* can opt in *after* the beta."},
  {"type": "item", "n": 3, "bg": "red", "acc": "pink", "game": "CHRISTMAS EVENTS", "icon": "snowflake", "badge": "DEC 11-12",
   "title": "RIVALS + 99 NIGHTS",
   "bullets": ["RIVALS FESTIVE: DEC 11, 9 PM ET", "RUNS TO EARLY JANUARY", "99 NIGHTS: DEC 12, 1 PM ET", "WEEKLY CHRISTMAS UPDATES"],
   "vo": "Number *three*. The *RIVALS Festive* event starts *December eleventh* at *nine P M* Eastern, and runs into *January*. Then *Ninety nine Nights* gets its first *Christmas* update on *December twelfth* at *one P M*. The devs say *weekly* Christmas updates follow."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "WANTED", "icon": "gem", "badge": "2 CODES",
   "title": "20,000 FREE CASH", "code": "WANTED",
   "bullets": ["WANTED: 10,000 CASH", "DEVV: 10,000 CASH", "LINK YOUR ACCOUNT FIRST"],
   "vo": "Now, *codes*. Number *four*. *Wanted* has *wanted* and *D E V V*, for *ten thousand* cash each. Link your account in the game's *Discord* first."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "green", "game": "STEAL WITH SPIDER ARMS", "icon": "egg", "badge": "2 CODES",
   "title": "FREE ICE CROWN EGG", "code": "HUSS",
   "bullets": ["HUSS: 100K STRENGTH + EGG", "CANDY: 50K STRENGTH + 300K CASH", "FINISH THE TUTORIAL FIRST"],
   "vo": "Number *five*. *Steal with Spider Arms* has *H U S S* for an *Ice Crown Egg*, and *candy* for strength and *cash*."},
  {"type": "item", "n": 6, "bg": "violet", "acc": "orange", "game": "BREAK APART: MECH BATTLES", "icon": "hammer", "badge": "NEW GAME",
   "title": "1,000 FREE SCRAP", "code": "BREAK APART",
   "bullets": ["BREAK APART: 1,000 SCRAP", "STORE TAB, THEN CODES"],
   "vo": "And number *six*. *Break Apart Mech Battles* has *break apart* for *one thousand* scrap."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("PLUS DAYS END", "DEC 7"), ("RIVALS FESTIVE STARTS", "DEC 11"),
            ("ADOPT ME WEEK 1 ENDS", "DEC 11"), ("99 NIGHTS CHRISTMAS", "DEC 12")],
   "vo": "Coming up. Free *Plus Days* end *today*, *RIVALS Festive* starts *December eleventh*, Adopt Me's Christmas week *one* ends the same day, and *Ninety nine Nights* Christmas is *December twelfth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH EVENT", "white"), ("ARE YOU PLAYING?", "yellow")],
   "vo": "That's *today's* news. Which *Christmas* event are you playing first? Tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Wanted: WANTED (10,000 Cash), DEVV (10,000 Cash); link your account through the game's official Discord first\n"
              "Steal with Spider Arms: HUSS (100K Strength + 1 Ice Crown Egg), CANDY (50K Strength + 300K Cash); finish the tutorial first\n"
              "Break Apart: Mech Battles: BREAK APART (1,000 Scrap)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-07_1900_Short_TerrainUpgrade", "schedule_ist": "2026-12-07 19:00",
            "title": "Roblox Terrain Just Got a HUGE Upgrade! 🏔️ #roblox #shorts",
            "description": "Roblox terrain has three new upgrades in Early Access: Signed Distance Fields (SDF) for smoother terrain without stair-step edges, Virtual Texturing for sharper materials at far distances, and Projected Decals that follow every curve. It's Studio Early Access, so builders have to apply first.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxstudio #shorts"},
 "long": {"file": "SS_2026-12-07_2300_Long_NewsToday", "schedule_ist": "2026-12-07 23:00",
          "title": "Roblox News Today: Smoother Terrain, New Physics & 5 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Roblox terrain got three Early Access upgrades (Signed Distance Fields for smoother terrain, Virtual Texturing for sharper far-away materials, and Projected Decals that follow every curve). The Next Generation Physics Solver is now in Studio Beta; it's Studio only for now, and live games can opt in after the beta. The RIVALS Festive event starts Dec 11 at 9 PM ET, and 99 Nights in the Forest gets its first Christmas update on Dec 12 at 1 PM ET. Plus 5 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:11 Smoother Terrain in Early Access\n0:31 Next Generation Physics Solver\n0:45 RIVALS Festive + 99 Nights Christmas\n1:01 Wanted, Steal with Spider Arms + Break Apart Codes\n1:24 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox terrain", "roblox sdf terrain", "roblox physics solver", "rivals festive event", "99 nights in the forest christmas", "wanted codes", "steal with spider arms codes", "break apart mech battles codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-08_0100_Short_FreshCodes", "schedule_ist": "2026-12-08 01:00",
            "title": "3 Fresh Roblox Codes for Free Cash & an Egg! 💰 #roblox #shorts",
            "description": "3 Roblox codes:\nWanted: WANTED (10,000 Cash; link your account through the game's official Discord first)\nSteal with Spider Arms: HUSS (100K Strength + 1 Ice Crown Egg; finish the tutorial first)\nBreak Apart: Mech Battles: BREAK APART (1,000 Scrap)\n\nCodes may expire at any time, so redeem them fast!\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-08_0300_Short_WeekendEvents", "schedule_ist": "2026-12-08 03:00",
            "title": "This Weekend Is STACKED on Roblox! 🎄 #roblox #shorts",
            "description": "The RIVALS Festive event starts Dec 11 at 9 PM ET, 99 Nights in the Forest gets its first Christmas update on Dec 12 at 1 PM ET, and the next Ado concert in Sol's RNG is also on Dec 12. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
}
