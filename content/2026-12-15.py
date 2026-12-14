# Secret Spawn - 15 Dec 2026 content (Tuesday)
# Panel note: hook = code or FREE in the first frame and first sentence says what you win; codes from sources updated in the
# last 48 h, outro asks viewers to comment if a code doesn't work; popular games (RIVALS, Grow a Garden, Blox Fruits,
# Brookhaven, Adopt Me) + event calendar. short1 + short3 are code Shorts, short2 is the event-calendar Short.
# Long title follows the best performer pattern: concrete game + concrete update + code count.
# Sources (checked 14 Dec 2026; devforum, destructoid, endgametools, timesaver were not fetchable from this machine
# (WebFetch DNS block), so web search snippets were used):
#  RIVALS RIVALSMAS / Festive Event 2026 (follow-up): official Roblox event card "RIVALSMAS" (roblox.com/games/17625359962)
#    + rivalswiki.wiki/updates/festive-event + stealthygaming + timesaver.gg: live Dec 12 02:00 UTC (Dec 11 9 PM ET) with
#    Update 26, ends early January (Jan 8/9 conflicting -> "early January"); Advent Calendar: win one duel a day -> Advent Key;
#    Festive Skin Case (10 Skin Tickets; Reindeer Ride, Red Nose...); two mystery "???" event cards Dec 16 17:00 UTC
#    (12 PM ET) and Dec 17 18:00 UTC (1 PM ET).
#  Grow a Garden Christmas Part 2: growagarden.fandom.com Grow_a_Garden_Wiki (version 1.80.0, Dec 12 2026; next weekly
#    update Dec 19 21:30 UTC = 4:30 PM ET) + wiki Christmas_Event_2026 (Advent calendar Dec 5-25, Christmas Garden only
#    takes Christmas plants) + wiki Amrillylias (Mythical crop, added Dec 12 2026, Festive seed 14,000 Jingle Bells).
#    Said "the wiki lists". 2025 Part 2 articles (Yeti, Christmas Egg...) ignored.
#  Studio Beta object interactions: devforum.roblox.com/t/studio-beta-grab-throw-and-use-objects-with-the-character-
#    controller-library/5026502 + Weekly Recap Dec 7-11 (5027988): Grab and Hold, Aim and Throw, Orient and Position,
#    Trigger; opt-in via tags/events; R15 only; AuthorityMode = Server; Studio Beta only.
#  Brookhaven Winter Festival Dec 18 2 PM ET + Adopt Me week 3 Dec 18: already sourced in 2026-12-12 / 2026-12-14 files.
#  Codes:
#    RIVALS FREE209 (3 Keys), roblox_rtc (5 Keys), BONUS (1 Key), BOOST (1 Key), COMMUNITY29 (1 Community Wrap):
#      progameguides (COMMUNITY29 = latest update code) + hypewire/newgamescout ("five codes working per two trackers, Dec 13")
#      + gamesradar/robloxden (FREE209 added Dec 6, ends at next like goal) + pcgamer (roblox_rtc/BONUS/BOOST).
#      Like RIVALS + join Nosniy Games group + follow devs. Shop > More > Codes.
#    Grow a Garden FREESEED (3 Uncommon Seed Packs): robloxden (added Nov 19) + stealthygaming (checked Dec 10)
#      + next-stage.fr (Dec 10); RDCAward (RDC Award trophy cosmetic), BEANORLEAVE10 (Green Bean Chamber cosmetic):
#      beebom + lolga + mmoculture + dexerto (Dec 2026, "no new codes this month"). Settings > code box.
#    Blox Fruits SUB2GAMERROBOT_EXP1 (30 min 2x EXP), Sub2UncleKizaru (stat refund): beebom + twinfinite + gamerbolt
#      (Dec 2026). No Fourth Sea / Update 32 date (timesaver: unconfirmed) -> said "no date yet".
#    Not used: Anime Vanguards EternalPuppet/Union/YouSayRun (ended Dec 13), The Forge DUNGEONSHOTFIX/HOTFIXDUNGEONS
#      (conflicting), Blox Fruits LIGHTNINGABUSE (conflicting), Grow a Garden torigate (conflicting), DTI codes (conflicting).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("10 FREE", "white"), ("RIVALS KEYS", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Ten* free *keys* in *RIVALS*! Here are *four* codes that work *right now*."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "RIVALS", "icon": "crosshair", "badge": "NEWEST",
    "title": "3 FREE KEYS", "code": "FREE209",
    "vo": "First, code *free two oh nine* gives *three* keys. It ends at the next *like goal*, so be *fast*."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "RIVALS", "icon": "ticket", "badge": "5 KEYS",
    "title": "5 FREE KEYS", "code": "roblox_rtc",
    "vo": "Next, *roblox underscore R T C*, all *lowercase*. That's *five* more keys."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "RIVALS", "icon": "gem", "badge": "+1 +1",
    "title": "2 MORE KEYS", "code": "BONUS + BOOST",
    "vo": "And codes *bonus* and *boost* give *one* key each. *Like* the game and join the *group* first."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which *case* are you opening? If a code *doesn't* work, *comment* below."},
  ]},
 "short2": {
  "title_lines": [("EVENTS", "white"), ("THIS WEEK", "yellow")], "tag": "DEC 16-19",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "*Four* big Roblox events drop *this week*, and *RIVALS* has a *mystery* one. Here's *when*."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "RIVALS", "icon": "mystery", "badge": "DEC 16 + 17",
    "title": "MYSTERY EVENTS",
    "vo": "*RIVALS* has *two* mystery event cards, *December sixteenth* at *noon* and the *seventeenth* at *one P M* Eastern."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "pink", "game": "BROOKHAVEN + ADOPT ME", "icon": "house", "badge": "DEC 18",
    "title": "WINTER FEST + WEEK 3",
    "vo": "On *December eighteenth*, *Brookhaven's* Winter Festival starts at *two P M*, and *Adopt Me* week *three* lands."},
   {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "GROW A GARDEN", "icon": "tree", "badge": "DEC 19",
    "title": "NEXT XMAS UPDATE",
    "vo": "And the wiki lists *Grow a Garden's* next *Christmas* update for *December nineteenth*."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("WHICH EVENT", "white"), ("ARE YOU PLAYING?", "yellow")],
    "vo": "Which event are *you* playing first? Tell me in the *comments*!"},
  ]},
 "short3": {
  "title_lines": [("FREE GARDEN", "white"), ("CODES", "yellow")], "tag": "GROW A GARDEN",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Free *seed packs* and *two* free *cosmetics*! *Three Grow a Garden* codes you can use *today*."},
   {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "GROW A GARDEN", "icon": "gift", "badge": "FREE",
    "title": "3 SEED PACKS", "code": "FREESEED",
    "vo": "First, code *free seed* gives *three* uncommon *seed packs*."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "orange", "game": "GROW A GARDEN", "icon": "trophy", "badge": "COSMETIC",
    "title": "RDC AWARD TROPHY", "code": "RDCAward",
    "vo": "Next, *R D C award* gives a *trophy* cosmetic for your garden."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "green", "game": "GROW A GARDEN", "icon": "flask", "badge": "COSMETIC",
    "title": "GREEN BEAN CHAMBER", "code": "BEANORLEAVE10",
    "vo": "And *bean or leave ten* gives the *Green Bean Chamber*. Type them *exactly*, capitals *matter*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "What are you *growing* for *Christmas*? And *comment* if a code *doesn't* work."},
  ]},
}

LONG = {
 "thumb": [("GROW A GARDEN PART 2", "white"), ("+ 10 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 15",
   "vo": "*Ten* free *codes*, including *ten RIVALS keys*! *Grow a Garden's* Christmas *part two* is out, *RIVALS* has *mystery* events coming, and characters can now *grab* and *throw* things in Studio. Let's go."},
  {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "GROW A GARDEN", "icon": "tree", "badge": "PART 2",
   "title": "CHRISTMAS PART 2",
   "bullets": ["CHRISTMAS PART 2 IS OUT", "NEW MYTHICAL CROP: AMRILLYLIAS", "14,000 JINGLE BELLS", "NEXT UPDATE: DEC 19"],
   "vo": "Number *one*. *Grow a Garden's* Christmas *part two* is out. The wiki lists a new *mythical* crop, the *Amrillylias*, for *fourteen thousand* Jingle Bells. The *Advent calendar* runs until *Christmas*, and the next weekly update is listed for *December nineteenth*."},
  {"type": "item", "n": 2, "bg": "red", "acc": "green", "game": "RIVALS", "icon": "mystery", "badge": "RIVALSMAS",
   "title": "MYSTERY EVENTS",
   "bullets": ["WIN 1 DUEL A DAY = ADVENT KEY", "FESTIVE SKIN CASE", "??? CARD: DEC 16, 12 PM ET", "??? CARD: DEC 17, 1 PM ET"],
   "vo": "Number *two*. *RIVALSMAS* is live until *early January*. Win *one duel* a day to get an *Advent Key* for the calendar, and there's a *Festive* skin case. Two *mystery* event cards drop *December sixteenth* at *noon*, and the *seventeenth* at *one P M* Eastern."},
  {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "ROBLOX STUDIO", "icon": "gear", "badge": "BETA",
   "title": "GRAB AND THROW",
   "bullets": ["GRAB, HOLD, AIM + THROW", "NEW CHARACTER ABILITIES", "R15 AVATARS ONLY", "STUDIO BETA ONLY"],
   "vo": "Number *three*. Roblox is testing new *object* abilities. Characters can *grab*, *hold*, *aim*, and *throw* objects. Creators have to *opt in*, it only works on *R fifteen* avatars, and it's *Studio beta only*, not in *live* games yet."},
  {"type": "item", "n": 4, "bg": "navy", "acc": "yellow", "game": "RIVALS", "icon": "crosshair", "badge": "5 CODES",
   "title": "10 FREE KEYS", "code": "FREE209",
   "bullets": ["FREE209: 3 KEYS", "roblox_rtc: 5 KEYS", "BONUS + BOOST: 1 KEY EACH", "COMMUNITY29: COMMUNITY WRAP"],
   "vo": "Now, *codes*. Number *four*. *RIVALS* has *five*. *Free two oh nine*, *roblox R T C*, *bonus*, and *boost* add up to *ten* keys, and *community twenty nine* gives a free *wrap*."},
  {"type": "item", "n": 5, "bg": "green", "acc": "pink", "game": "GROW A GARDEN", "icon": "gift", "badge": "3 CODES",
   "title": "FREE SEED PACKS", "code": "FREESEED",
   "bullets": ["FREESEED: 3 UNCOMMON SEED PACKS", "RDCAward: TROPHY COSMETIC", "BEANORLEAVE10: GREEN BEAN CHAMBER"],
   "vo": "Number *five*. *Grow a Garden* has *free seed* for *three* seed packs, plus *R D C award* and *bean or leave ten* for *two* free cosmetics."},
  {"type": "item", "n": 6, "bg": "maroon", "acc": "orange", "game": "BLOX FRUITS", "icon": "fruit", "badge": "2 CODES",
   "title": "2X EXP + RESET", "code": "SUB2GAMERROBOT_EXP1",
   "bullets": ["SUB2GAMERROBOT_EXP1: 30 MIN 2X EXP", "Sub2UncleKizaru: STAT REFUND", "NO FOURTH SEA DATE YET"],
   "vo": "And number *six*. *Blox Fruits* still has no *Fourth Sea* date, but *sub two gamer robot E X P one* gives *thirty* minutes of *double* EXP, and *sub two uncle Kizaru* gives a free *stat* refund."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("RIVALS MYSTERY CARD", "DEC 16"), ("RIVALS MYSTERY CARD", "DEC 17"),
            ("BROOKHAVEN + ADOPT ME", "DEC 18"), ("GROW A GARDEN UPDATE", "DEC 19")],
   "vo": "Coming up. *RIVALS* mystery cards on *December sixteenth* and *seventeenth*. *Brookhaven's* Winter Festival and *Adopt Me* week *three* on the *eighteenth*. And *Grow a Garden* updates on the *nineteenth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT'S THE RIVALS", "white"), ("MYSTERY EVENT?", "yellow")],
   "vo": "That's *today's* news. What do *you* think the *RIVALS* mystery event is? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("RIVALS: FREE209 (3 Keys), roblox_rtc (5 Keys), BONUS (1 Key), BOOST (1 Key), COMMUNITY29 (1 Community Wrap)\n"
              "Grow a Garden: FREESEED (3 Uncommon Seed Packs), RDCAward (RDC Award trophy cosmetic), BEANORLEAVE10 (Green Bean Chamber cosmetic)\n"
              "Blox Fruits: SUB2GAMERROBOT_EXP1 (30 minutes of 2x EXP), Sub2UncleKizaru (stat refund)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-15_1900_Short_RivalsKeys", "schedule_ist": "2026-12-15 19:00",
            "title": "10 FREE RIVALS Keys: 4 Codes You Can Use Now 🔑 #roblox #shorts",
            "description": "4 RIVALS codes for 10 free Keys:\nFREE209 (3 Keys; ends at the next like goal)\nroblox_rtc (5 Keys; all lowercase)\nBONUS (1 Key)\nBOOST (1 Key)\nBonus: COMMUNITY29 (1 Community Wrap)\n\nLike RIVALS and join the Nosniy Games group first, then go to Shop > More > Codes.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #rivals #shorts"},
 "long": {"file": "SS_2026-12-15_2300_Long_NewsToday", "schedule_ist": "2026-12-15 23:00",
          "title": "Roblox News Today: Grow a Garden Part 2 & 10 Free Codes 🚨 #roblox",
          "description": "Today's Roblox news: Grow a Garden's Christmas Part 2 is out, and the wiki lists a new Mythical crop, the Amrillylias, with the next weekly update listed for December 19. RIVALSMAS is live with a daily Advent Calendar and two mystery event cards on December 16 (12 PM ET) and December 17 (1 PM ET). Roblox is also testing grab, hold and throw abilities for characters (Studio Beta only, not in live games yet). Plus 10 free codes from RIVALS, Grow a Garden and Blox Fruits.\n\nChapters:\n0:00 Intro\n0:13 Grow a Garden Christmas Part 2\n0:29 RIVALSMAS Mystery Events\n0:45 Grab and Throw (Studio Beta)\n1:02 RIVALS, Grow a Garden + Blox Fruits Codes\n1:37 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "grow a garden christmas", "grow a garden codes", "rivals codes", "rivalsmas", "rivals christmas event", "blox fruits codes", "brookhaven winter festival", "character controller library", "roblox christmas"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-16_0100_Short_EventsThisWeek", "schedule_ist": "2026-12-16 01:00",
            "title": "Roblox Events This Week: RIVALS Mystery Cards 📅 #roblox #shorts",
            "description": "Roblox events this week:\nDec 16, 12 PM ET: RIVALS mystery event card\nDec 17, 1 PM ET: RIVALS mystery event card\nDec 18, 2 PM ET: Brookhaven Winter Festival\nDec 18: Adopt Me Christmas week 3\nDec 19: Grow a Garden's next Christmas update (per the wiki)\n\nTimes are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #rivals #shorts"},
 "short3": {"file": "SS_2026-12-16_0300_Short_GardenCodes", "schedule_ist": "2026-12-16 03:00",
            "title": "3 FREE Grow a Garden Codes: Seeds + Cosmetics 🌱 #roblox #shorts",
            "description": "3 Grow a Garden codes:\nFREESEED (3 Uncommon Seed Packs)\nRDCAward (RDC Award trophy cosmetic)\nBEANORLEAVE10 (Green Bean Chamber cosmetic)\n\nRedeem them in Settings. Codes are case-sensitive.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #growagarden #shorts"},
}
