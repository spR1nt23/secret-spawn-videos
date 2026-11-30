# Secret Spawn - 1 Dec 2026 content (Tuesday)
# Sources (checked 30 Nov 2026; sportskeeda, roonby, 9to5gaming, newgame.co.jp were not fetchable from this machine,
# so web search snippets were used):
#  Sol's RNG x Ado "Ado's TAKEOVER" (live Nov 28, 2026; runs to Jan 23, 2027): 4 in-game avatar concerts every other
#    Saturday (Nov 28, Dec 12, Dec 26, Jan 9) at 8:10 AM UTC (= 3:10 AM ET; one guide gives 7:10 PM AEDT, same time);
#    5 limited auras named after Ado songs (Usseewa, Show, Odo, Vivarium, Monstruo), each tied to a concert, not from
#    normal rolling; Concert Ticket = x1.2 Total Luck during the show, VIP Concert Ticket = x1.5 Total Luck + x2 chance
#    for Ado auras; tickets from Lime's quests, the Season X Pass or Ado packages in the Robux shop:
#    sportskeeda.com/roblox-news/sol-s-rng-ado-s-takeover-event-guide ;
#    sportskeeda.com/roblox-news/how-get-ado-s-takeover-concert-tickets-sol-s-rng ; 9to5gaming.com/ado-s-takeover-event/ ;
#    beatcopgame.com/sols-rng-x-ado-collaboration-event/ ; newgame.co.jp/metaverse/en/roblox/15532962292/sol-s-rng/events/ ;
#    progameguides.com/roblox/sols-rng-x-ado-event-guide-roblox/ ;
#    bloxguidesgg.com/blog/sols-rng-ado-takeover-event-auras-odds-concerts-codes-november-2026
#  The Forge [SKILLS] Skills & Dungeons update (official Roblox event page, Nov 28 1 PM ET): new Eclipse Temple dungeon
#    with 4 difficulty tiers and bosses, accessories to collect, new skills unlocked through Weapon Mastery; achievements
#    reworked with mastery milestones; some old weapon progress converts to Mastery XP (guide):
#    roblox.com/events/328692652426003046 ; treyexgaming.com/the-forge-dungeons-skills-mastery-update-guide/ ;
#    allthings.how/the-forge-events-schedule/
#  Pass Free Trials (follow-up): go live for players Dec 2 (DevForum "Introducing Pass Free Trials", Weekly Recap
#    Nov 16-20): devforum.roblox.com/t/introducing-pass-free-trials/4995943 ;
#    devforum.roblox.com/t/weekly-recap-november-16%E2%80%9320-2026/4998199
#  List: Pass Free Trials Dec 2; Adopt Me Christmas update Dec 5 (12 PM ET; mobilegaminghub.com/roblox-christmas-events-2026/ ,
#    funsoft.app/roblox-christmas/); Incubator applications Dec 7 (see 2026-11-26.py); Sol's RNG concert #2 Dec 12
#  Codes:
#    Sol's RNG AdominAbuse (3 Miracle Roses), AdosTAKEOVER (Ado's TAKEOVER Package I Voucher), new Nov 28:
#      progameguides.com/roblox/roblox-sols-rng-codes/ (Nov 28) ; promptowy.com/en/roblox/codes/sols-rng/ (Nov 29) ;
#      beebom.com/sols-rng-codes/ ; bloxguidesgg.com (above)
#    The Forge FORGEANNIVERSARY (~Nov 28), DUNGEONSHOTFIX (Nov 29), MASTERY: all give free Rerolls (amounts differ:
#      FORGEANNIVERSARY 15-20 Rerolls (+ molds / Golem Snacks per progameguides); DUNGEONSHOTFIX 15 Rerolls; MASTERY 10-15):
#      progameguides.com/roblox/the-forge-codes/ ; beebom.com/roblox-the-forge-codes/ (Nov 29) ; theforge.gg/codes ;
#      forge-roblox.fandom.com/wiki/Codes
#    Blue Lock Rivals BIGQOL (7 Lucky Spins + 5 Lucky Flows; added Nov 29), CHRISTMASSOON (5 Lucky Spins); level 10 +
#      group per one guide: rocodes.gg/codes/blue-lock-rivals (Nov 29) ; twinfinite.net/roblox/blue-lock-rivals-codes/ ;
#      beebom.com/blue-lock-rivals-codes/ ; promptowy.com/en/roblox/codes/blue-lock-rivals/
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("SOL'S RNG", "white"), ("X ADO IS LIVE", "yellow")], "tag": "COLLAB",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Sol's R N G* just teamed up with the singer *Ado*. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "violet", "acc": "pink", "game": "SOL'S RNG", "icon": "sparkles", "badge": "LIMITED",
    "title": "5 ADO AURAS",
    "vo": "Number *one*. There are *five* limited *auras*, and you get them at the *concerts*, not from normal *rolls*."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "yellow", "game": "SOL'S RNG", "icon": "music", "badge": "DEC 12",
    "title": "4 LIVE CONCERTS",
    "vo": "Number *two*. There are *four* concerts, and the next one is *December twelfth*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "SOL'S RNG", "icon": "ticket", "badge": "VIP",
    "title": "TICKETS BOOST LUCK",
    "vo": "Number *three*. A *V I P* ticket gives *more luck* and a *double* chance at *Ado* auras."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH AURA", "white"), ("DO YOU WANT?", "yellow")],
    "vo": "Which *Ado* aura do you want *most*? Tell me in the *comments*."},
  ]},
 "short2": {
  "title_lines": [("3 NEW CODES", "white"), ("YOU MISSED", "yellow")], "tag": "NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* new Roblox codes you probably *missed*. Grab them *fast*."},
   {"type": "item", "n": 1, "bg": "violet", "acc": "pink", "game": "SOL'S RNG", "icon": "sparkles", "badge": "ADO",
    "title": "3 MIRACLE ROSES", "code": "AdominAbuse",
    "vo": "First, *Sol's R N G*. Code *Ado min abuse* gives *three* miracle *roses*."},
   {"type": "item", "n": 2, "bg": "red", "acc": "yellow", "game": "THE FORGE", "icon": "hammer", "badge": "NEW",
    "title": "FREE REROLLS", "code": "FORGEANNIVERSARY",
    "vo": "Next, *The Forge*. Code *forge anniversary* gives *free* rerolls."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "NEW",
    "title": "7 LUCKY SPINS", "code": "BIGQOL",
    "vo": "And *Blue Lock Rivals*. Code *big Q O L* gives *seven* lucky *spins*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("WORKED?", "yellow")],
    "vo": "Codes can *expire* fast. Which one *worked* for you?"},
  ]},
 "short3": {
  "title_lines": [("THE FORGE", "white"), ("DUNGEONS ARE HERE", "yellow")], "tag": "NEW UPDATE",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*The Forge* just added *dungeons*. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "yellow", "game": "THE FORGE", "icon": "temple", "badge": "NEW",
    "title": "ECLIPSE TEMPLE",
    "vo": "Number *one*. The new *Eclipse Temple* dungeon has *four* difficulty *tiers* and tough *bosses*."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "THE FORGE", "icon": "swords", "badge": "SKILLS",
    "title": "WEAPON MASTERY",
    "vo": "Number *two*. Level up *weapon mastery* to unlock brand new *skills*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "THE FORGE", "icon": "gem", "badge": "LOOT",
    "title": "NEW ACCESSORIES",
    "vo": "Number *three*. Team up in the dungeon to collect new *accessories*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("SOLO OR", "white"), ("SQUAD?", "yellow")],
    "vo": "Are you running it *solo* or with a *squad*? Tell me *below*."},
  ]},
}

LONG = {
 "thumb": [("SOL'S RNG X ADO", "white"), ("+ 7 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 1",
   "vo": "Here's today's *Roblox news*. *Sol's R N G* teamed up with *Ado*, *The Forge* added *dungeons*, pass *free trials* start *tomorrow*, and I've got *seven new codes*. Let's go."},
  {"type": "item", "n": 1, "bg": "violet", "acc": "pink", "game": "SOL'S RNG", "icon": "music", "badge": "COLLAB",
   "title": "ADO'S TAKEOVER",
   "bullets": ["5 LIMITED ADO AURAS", "4 CONCERTS, NEXT ONE DEC 12", "VIP TICKET: x1.5 LUCK", "EVENT RUNS UNTIL JAN 23"],
   "vo": "Number *one*. *Sol's R N G* is teaming up with the Japanese singer *Ado*, and the event runs until *January twenty third*. There are *five* limited *auras* named after her *songs*, and they come from the *concerts*, not normal *rolls*. The next concert is *December twelfth*, then *December twenty sixth* and *January ninth*. A *V I P* ticket gives more *luck* and a *double* chance at *Ado* auras."},
  {"type": "item", "n": 2, "bg": "navy", "acc": "yellow", "game": "THE FORGE", "icon": "temple", "badge": "NEW",
   "title": "SKILLS + DUNGEONS",
   "bullets": ["ECLIPSE TEMPLE DUNGEON", "4 DIFFICULTY TIERS", "SKILLS FROM WEAPON MASTERY", "NEW ACCESSORIES"],
   "vo": "Number *two*. *The Forge* got its *Skills and Dungeons* update. The new *Eclipse Temple* dungeon has *four* difficulty *tiers* and tough *bosses*. You unlock new *skills* by leveling up *weapon mastery*. And you can team up to collect new *accessories*."},
  {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "ROBLOX", "icon": "ticket", "badge": "DEC 2",
   "title": "PASS FREE TRIALS",
   "bullets": ["LIVE FOR PLAYERS DEC 2", "TRY A PASS FOR ONE SESSION", "ONE TRIAL PER PASS"],
   "vo": "Number *three*. Pass *free trials* go live *tomorrow*, *December second*. In games that turn them on, you can try a *game pass* for *one* session before you *buy* it. You only get *one* trial per *pass*."},
  {"type": "item", "n": 4, "bg": "maroon", "acc": "pink", "game": "SOL'S RNG", "icon": "sparkles", "badge": "2 CODES",
   "title": "ADO CODES", "code": "AdominAbuse",
   "bullets": ["AdominAbuse: 3 MIRACLE ROSES", "AdosTAKEOVER: PACKAGE VOUCHER"],
   "vo": "Now, *codes*. Number *four*. *Sol's R N G* has *Ado min abuse* for *three* miracle *roses*, and *Ado's takeover* for a package *voucher*."},
  {"type": "item", "n": 5, "bg": "red", "acc": "yellow", "game": "THE FORGE", "icon": "hammer", "badge": "3 CODES",
   "title": "FREE REROLLS", "code": "FORGEANNIVERSARY",
   "bullets": ["FORGEANNIVERSARY: REROLLS", "DUNGEONSHOTFIX: REROLLS", "MASTERY: REROLLS"],
   "vo": "Number *five*. *The Forge* has *forge anniversary*, *dungeons hot fix*, and *mastery*. All *three* give free *rerolls*."},
  {"type": "item", "n": 6, "bg": "blue", "acc": "green", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "2 CODES",
   "title": "FREE LUCKY SPINS", "code": "BIGQOL",
   "bullets": ["BIGQOL: 7 LUCKY SPINS + 5 LUCKY FLOWS", "CHRISTMASSOON: 5 LUCKY SPINS"],
   "vo": "And number *six*. *Blue Lock Rivals* has *big Q O L* for *seven* lucky spins and *five* lucky *flows*, plus *christmas soon* for *five* lucky *spins*."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("PASS FREE TRIALS GO LIVE", "DEC 2"), ("ADOPT ME CHRISTMAS UPDATE", "DEC 5"),
            ("INCUBATOR DEADLINE", "DEC 7"), ("SOL'S RNG ADO CONCERT", "DEC 12")],
   "vo": "Coming up. Pass *free trials* go live *December second*, the *Adopt Me* Christmas update is set for *December fifth*, *Incubator* applications close *December seventh*, and the next *Ado* concert is *December twelfth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WILL YOU GO TO", "white"), ("THE CONCERT?", "yellow")],
   "vo": "That's *today's* news. Will you go to the *Ado* concert? Tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Sol's RNG: AdominAbuse (3 Miracle Roses), AdosTAKEOVER (Ado's TAKEOVER Package I Voucher)\n"
              "The Forge: FORGEANNIVERSARY (Rerolls), DUNGEONSHOTFIX (Rerolls), MASTERY (Rerolls)\n"
              "Blue Lock Rivals: BIGQOL (7 Lucky Spins + 5 Lucky Flows), CHRISTMASSOON (5 Lucky Spins)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-01_1900_Short_SolsRNGAdo", "schedule_ist": "2026-12-01 19:00",
            "title": "Sol's RNG x Ado Is Here! 🎤 #roblox #shorts",
            "description": "Sol's RNG teamed up with the singer Ado for Ado's TAKEOVER, running until Jan 23. Five limited Ado auras come from the in-game concerts, not normal rolls. The next concerts are Dec 12, Dec 26 and Jan 9 (3:10 AM ET, per event guides), and a VIP Concert Ticket gives x1.5 luck plus a 2x chance at Ado auras. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "long": {"file": "SS_2026-12-01_2300_Long_NewsToday", "schedule_ist": "2026-12-01 23:00",
          "title": "Roblox News Today: Sol's RNG x Ado, The Forge Dungeons & 7 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Sol's RNG teamed up with Ado for Ado's TAKEOVER (until Jan 23) with 5 limited auras from in-game concerts on Dec 12, Dec 26 and Jan 9, The Forge's Skills & Dungeons update added the Eclipse Temple dungeon with 4 difficulty tiers, weapon mastery skills and new accessories, and Pass Free Trials go live for players on Dec 2. Plus 3 games have 7 new codes.\n\nChapters:\n0:00 Intro\n0:12 Sol's RNG x Ado's Takeover\n0:37 The Forge Skills + Dungeons\n0:51 Pass Free Trials Start Dec 2\n1:03 Sol's RNG, The Forge + Blue Lock Rivals Codes\n1:30 Coming Up\n1:45 Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "sols rng", "sols rng ado", "ado roblox concert", "the forge", "the forge dungeons", "pass free trials", "sols rng codes", "the forge codes", "blue lock rivals codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-02_0100_Short_CodesYouMissed", "schedule_ist": "2026-12-02 01:00",
            "title": "3 New Roblox Codes You Probably Missed 👀 #roblox #shorts",
            "description": "3 Roblox codes:\nSol's RNG: AdominAbuse (3 Miracle Roses)\nThe Forge: FORGEANNIVERSARY (free Rerolls)\nBlue Lock Rivals: BIGQOL (7 Lucky Spins + 5 Lucky Flows)\n\nCodes may expire at any time, so redeem them fast!\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-02_0300_Short_ForgeDungeons", "schedule_ist": "2026-12-02 03:00",
            "title": "The Forge Just Added Dungeons! ⚔️ #roblox #shorts",
            "description": "The Forge's Skills & Dungeons update adds the Eclipse Temple, a new dungeon with 4 difficulty tiers and tough bosses. Level up weapon mastery to unlock new skills, and team up to collect new accessories.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
}
