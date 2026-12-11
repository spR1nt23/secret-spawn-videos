# Secret Spawn - 12 Dec 2026 content (Saturday)
# Panel note: code Shorts perform best -> short1 + short3 are code Shorts (hook = FREE + reward in the first line,
# outro asks viewers to comment if a code doesn't work); short2 is the news Short (Cloud Play).
# Long title follows the best performer pattern: concrete feature + concrete game + high code count.
# Sources (checked 11 Dec 2026; devforum.roblox.com, create.roblox.com, en.help.roblox.com, timesaver.gg and
# boundbyflame were not fetchable from this machine, so web search snippets were used):
#  Cloud Play: devforum.roblox.com/t/introducing-cloud-play-smoother-more-stable-gameplay-on-lower-end-devices/5026467
#    (Announcements, Dec 11 2026: small random group of players, runs most of the client on a cloud server, aims to cut
#    crashes / raise frame rates on lower-end devices, Roblox Plus subscribers in North America on specific Android
#    devices, subject to change) + en.help.roblox.com/hc/en-us/articles/56518775783444-Play-Roblox-with-Cloud-Play
#    (some Plus subscribers in the US and Canada; no way to turn it on or request it; tap Play, then
#    "Play with Cloud Play" if the option appears; needs fast stable internet).
#  Friend joins in reserved servers: devforum.roblox.com/t/beta-let-players-join-friends-in-reserved-servers/5025081
#    + create.roblox.com/updates (from Dec 14 2026 in enrolled places, joining a friend from the Friends list or profile
#    sends you to their reserved server if their join settings allow; Play button / matchmaking still go to public
#    servers; creators opt in to the beta, self-serve setting at full release).
#  Brookhaven RP Winter Festival: roblox.com/games/4924922222 event listing (Fri Dec 18, daily rewards) +
#    endgametools.com/en/roblox/news/roblox-christmas-2026 (19:00 UTC = 2 PM ET) + mobilegaminghub.com/roblox-christmas-events-2026/
#    (Dec 18 2 PM -> Jan 1). Ski mountain, ice rink, Advent calendar = third-party guides -> said "guides say".
#  List: Fischmas Dec 12 12 PM ET + 99 Nights Christmas Dec 12 1 PM ET (2026-12-07.py / 2026-12-09.py; event cards),
#    RIVALS Festive Dec 11 9 PM ET -> Jan 8 9 PM ET (mobilegaminghub; timesaver says ~Jan 9 UTC).
#  Codes:
#    The Forge IMOUTOFCODEIDEAS (15 Rerolls; robloxden + theforge.gg also list 1,000 Twilight Shards; one tracker says it may
#      end Dec 14), 34BBH65F (10 Rerolls + 5 Mastery Scrolls): progameguides.com/roblox/the-forge-codes/ (upd Dec 10),
#      robloxden.com/game-codes/the-forge, theforge.gg/codes, dexerto.com/roblox/the-forge-codes-3287134/ . Mailbox > Codes.
#    Blue Lock Rivals NELNAGIREWORK2 (5 Lucky Spins + 5 Lucky Flows), JUMPINGTURN (5 OG Lucky Spins), BIGTHINGSOON
#      (5 Lucky Flows): progameguides.com/roblox/blue-lock-rivals-codes/ (Dec 8), rocodes.gg/codes/blue-lock-rivals (Dec 9),
#      khelnow.com. Level 10 + join the group.
#    Run a Christmas Tree Lot PSYCHOSPIDER (5x Cash + Reputation for 15 min, added Dec 9), EGGNOG (1 free Tree Roll),
#      REINDEER (12 h Instant Delivery): robloxden.com/game-codes/run-a-christmas-tree-lot + progameguides.com/roblox/run-a-christmas-tree-lot-codes/ (Dec 9).
#    Not used: Volleyball Legends UPDATE_99 / SEASON_21 / LET_IT_SNOW (Update 100 lands Dec 12 11:30 AM ET, likely replaced),
#      Anime Vanguards EternalPuppet / Union / YouSayRun (said to end Dec 13), Fisch NorthstarCrashed (may be expired).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("25 FREE", "white"), ("REROLLS", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Twenty five* free *rerolls* and a *five X* cash boost! *Three* new Roblox codes."},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "orange", "game": "THE FORGE", "icon": "hammer", "badge": "NEW",
    "title": "15 FREE REROLLS", "code": "IMOUTOFCODEIDEAS",
    "vo": "First, *The Forge*. Code *I'm out of code ideas* gives *fifteen* rerolls."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "THE FORGE", "icon": "scroll", "badge": "COPY IT",
    "title": "10 REROLLS + 5 SCROLLS", "code": "34BBH65F",
    "vo": "Next, code *three four B B H six five F*. *Ten* rerolls and *five* mastery scrolls."},
   {"type": "item", "n": 3, "bg": "green", "acc": "yellow", "game": "CHRISTMAS TREE LOT", "icon": "tree", "badge": "5X BOOST",
    "title": "5X CASH FOR 15 MIN", "code": "PSYCHOSPIDER",
    "vo": "And *Run a Christmas Tree Lot*. Code *psycho spider* gives *five X* cash and reputation."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which game *first*? If a code *doesn't* work, *comment* below."},
  ]},
 "short2": {
  "title_lines": [("ROBLOX IN", "white"), ("THE CLOUD", "yellow")], "tag": "NEW TEST",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Roblox can now run your game in the *cloud* and *stream* it to your *phone*."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "CLOUD PLAY", "icon": "cloud", "badge": "TESTING",
    "title": "LESS LAG ON OLD PHONES",
    "vo": "It's called *Cloud Play*. It aims for *fewer crashes* and *higher* frame rates on *weaker* phones."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "green", "game": "WHO GETS IT", "icon": "phone", "badge": "ANDROID",
    "title": "SOME PLUS USERS IN U.S. + CANADA",
    "vo": "For now, only *some* Roblox *Plus* members in the *U S* and *Canada* get it, on *Android*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "HOW TO USE IT", "icon": "gamepad", "badge": "LOOK FOR IT",
    "title": "PLAY WITH CLOUD PLAY",
    "vo": "Tap *Play*, then *Play with Cloud Play*, if you see it. You *can't* turn it on yourself."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WOULD YOU", "white"), ("TRY IT?", "yellow")],
    "vo": "Would you *try* Cloud Play? *Yes* or *no*?"},
  ]},
 "short3": {
  "title_lines": [("FREE LUCKY", "white"), ("SPINS", "yellow")], "tag": "BLUE LOCK RIVALS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Ten* free *lucky spins* and *ten* lucky *flows*! *Three* Blue Lock Rivals codes."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "green", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "NEW",
    "title": "5 SPINS + 5 FLOWS", "code": "NELNAGIREWORK2",
    "vo": "First, code *Nel Nagi rework two*. *Five* lucky spins and *five* lucky flows."},
   {"type": "item", "n": 2, "bg": "red", "acc": "yellow", "game": "BLUE LOCK RIVALS", "icon": "bolt", "badge": "OG SPINS",
    "title": "5 OG LUCKY SPINS", "code": "JUMPINGTURN",
    "vo": "Next, *jumping turn* gives *five O G* lucky spins."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "BLUE LOCK RIVALS", "icon": "sparkles", "badge": "LEVEL 10",
    "title": "5 LUCKY FLOWS", "code": "BIGTHINGSOON",
    "vo": "And *big thing soon* gives *five* lucky flows. Reach *level ten* and join the *group* first."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Spins or *flows*? *Comment* if a code *doesn't* work."},
  ]},
}

LONG = {
 "thumb": [("CLOUD PLAY IS HERE", "white"), ("+ 8 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 12",
   "vo": "Here's today's *Roblox news*. Roblox started testing *Cloud Play*, friends can soon join you in *reserved* servers, *Brookhaven's* Winter Festival has a date, and I've got *eight* free *codes* from *three* games. Let's go."},
  {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "CLOUD PLAY", "icon": "cloud", "badge": "TESTING",
   "title": "ROBLOX IN THE CLOUD",
   "bullets": ["GAME RUNS ON A ROBLOX SERVER", "STREAMED TO YOUR PHONE", "FEWER CRASHES, HIGHER FPS", "SOME PLUS USERS, U.S. + CANADA"],
   "vo": "Number *one*. Roblox announced *Cloud Play*. Your game runs on a Roblox *server* and streams to your *phone*, for *fewer* crashes and *higher* frame rates on *weaker* devices. Right now it's only for *some* Roblox *Plus* members in the *U S* and *Canada*, on *Android*. If you get it, tap *Play*, then *Play with Cloud Play*."},
  {"type": "item", "n": 2, "bg": "violet", "acc": "green", "game": "RESERVED SERVERS", "icon": "friends", "badge": "DEC 14",
   "title": "JOIN FRIENDS ANYWHERE",
   "bullets": ["STARTS DEC 14 (BETA)", "JOIN FROM FRIENDS LIST OR PROFILE", "ONLY IN GAMES THAT OPT IN", "PLAY BUTTON STILL = PUBLIC"],
   "vo": "Number *two*. Starting *December fourteenth*, you can join a *friend* inside a *reserved* server, like a *lobby* or *dungeon* run. Just pick them from your *Friends* list or *profile*. It only works in games that join the *beta*, and the *Play* button still sends you to *public* servers."},
  {"type": "item", "n": 3, "bg": "navy", "acc": "orange", "game": "BROOKHAVEN RP", "icon": "snowflake", "badge": "DEC 18",
   "title": "WINTER FESTIVAL",
   "bullets": ["DEC 18, 2 PM ET", "RUNS UNTIL JAN 1", "DAILY REWARDS", "GUIDES: SKI MOUNTAIN + ICE RINK"],
   "vo": "Number *three*. *Brookhaven's* Winter Festival is on the game's *event* list for *December eighteenth*, at *two P M* Eastern, with *daily* rewards until *January first*. Guides say it brings a *ski* mountain, an *ice rink*, and an *Advent* calendar."},
  {"type": "item", "n": 4, "bg": "maroon", "acc": "yellow", "game": "THE FORGE", "icon": "hammer", "badge": "2 CODES",
   "title": "25 FREE REROLLS", "code": "IMOUTOFCODEIDEAS",
   "bullets": ["IMOUTOFCODEIDEAS: 15 REROLLS", "34BBH65F: 10 REROLLS + 5 SCROLLS", "MAILBOX > CODES"],
   "vo": "Now, *codes*. Number *four*. *The Forge* has *I'm out of code ideas* for *fifteen* rerolls, and *three four B B H six five F* for *ten* rerolls and *five* mastery scrolls."},
  {"type": "item", "n": 5, "bg": "green", "acc": "pink", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "3 CODES",
   "title": "10 FREE LUCKY SPINS", "code": "NELNAGIREWORK2",
   "bullets": ["NELNAGIREWORK2: 5 SPINS + 5 FLOWS", "JUMPINGTURN: 5 OG LUCKY SPINS", "BIGTHINGSOON: 5 LUCKY FLOWS", "LEVEL 10 + JOIN THE GROUP"],
   "vo": "Number *five*. *Blue Lock Rivals* has *Nel Nagi rework two*, *jumping turn*, and *big thing soon*. That's *ten* lucky spins and *ten* lucky flows."},
  {"type": "item", "n": 6, "bg": "red", "acc": "green", "game": "CHRISTMAS TREE LOT", "icon": "tree", "badge": "3 CODES",
   "title": "5X CASH BOOST", "code": "PSYCHOSPIDER",
   "bullets": ["PSYCHOSPIDER: 5X CASH + REP, 15 MIN", "EGGNOG: 1 FREE TREE ROLL", "REINDEER: 12H INSTANT DELIVERY"],
   "vo": "And number *six*. *Run a Christmas Tree Lot* has *psycho spider* for a *five X* boost, *eggnog* for a free *tree roll*, and *reindeer* for *twelve* hours of *instant* delivery."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("FISCHMAS + 99 NIGHTS XMAS", "LIVE"), ("RESERVED SERVER JOINS", "DEC 14"),
            ("BROOKHAVEN WINTER FEST", "DEC 18"), ("RIVALS FESTIVE ENDS", "JAN 8")],
   "vo": "Coming up. *Fischmas* and *ninety nine nights* Christmas are *live* now. Friend joins hit reserved servers on the *fourteenth*, *Brookhaven* follows on the *eighteenth*, and *RIVALS Festive* runs until *January eighth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WOULD YOU TRY", "white"), ("CLOUD PLAY?", "yellow")],
   "vo": "That's *today's* news. Would you try *Cloud Play*? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("The Forge: IMOUTOFCODEIDEAS (15 Rerolls), 34BBH65F (10 Rerolls + 5 Mastery Scrolls); redeem in Mailbox > Codes\n"
              "Blue Lock Rivals: NELNAGIREWORK2 (5 Lucky Spins + 5 Lucky Flows), JUMPINGTURN (5 OG Lucky Spins), BIGTHINGSOON (5 Lucky Flows); reach level 10 and join the group first\n"
              "Run a Christmas Tree Lot: PSYCHOSPIDER (5x Cash + Reputation for 15 minutes), EGGNOG (1 free Tree Roll), REINDEER (12 hours of Instant Delivery)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-12_1900_Short_RerollCodes", "schedule_ist": "2026-12-12 19:00",
            "title": "25 FREE Rerolls + a 5x Boost: New Roblox Codes 🎁 #roblox #shorts",
            "description": "3 new Roblox codes:\nThe Forge: IMOUTOFCODEIDEAS (15 Rerolls)\nThe Forge: 34BBH65F (10 Rerolls + 5 Mastery Scrolls)\nRun a Christmas Tree Lot: PSYCHOSPIDER (5x Cash + Reputation for 15 minutes)\n\nCodes are case-sensitive. In The Forge, redeem in Mailbox > Codes.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "long": {"file": "SS_2026-12-12_2300_Long_NewsToday", "schedule_ist": "2026-12-12 23:00",
          "title": "Roblox News Today: Cloud Play, Brookhaven Winter Festival & 8 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Roblox started testing Cloud Play, which runs your game on a Roblox server and streams it to your phone for fewer crashes and higher frame rates. For now it's only for some Roblox Plus members in the US and Canada on supported Android devices. From December 14, players can join friends in reserved servers in games that opt in to the beta (the Play button still sends you to public servers). Brookhaven RP's Winter Festival is listed for December 18 at 2 PM ET with daily rewards until January 1. Plus 8 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:14 Cloud Play\n0:34 Join Friends in Reserved Servers\n0:51 Brookhaven Winter Festival\n1:07 The Forge, Blue Lock Rivals + Christmas Tree Lot Codes\n1:39 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox cloud play", "cloud play", "reserved servers", "brookhaven winter festival", "brookhaven", "the forge codes", "blue lock rivals codes", "run a christmas tree lot codes", "roblox christmas"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-13_0100_Short_CloudPlay", "schedule_ist": "2026-12-13 01:00",
            "title": "Roblox Can Now Stream Games to Your Phone ☁️ #roblox #shorts",
            "description": "Roblox is testing Cloud Play: your game runs on a Roblox server and streams to your phone, aiming for fewer crashes and higher frame rates on weaker devices. For now it's only for some Roblox Plus members in the US and Canada on supported Android devices. You can't turn it on yourself: tap Play, then \"Play with Cloud Play\" if the option shows up.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "short3": {"file": "SS_2026-12-13_0300_Short_BlueLockCodes", "schedule_ist": "2026-12-13 03:00",
            "title": "3 Blue Lock Rivals Codes for FREE Lucky Spins ⚽ #roblox #shorts",
            "description": "3 Blue Lock Rivals codes:\nNELNAGIREWORK2 (5 Lucky Spins + 5 Lucky Flows)\nJUMPINGTURN (5 OG Lucky Spins)\nBIGTHINGSOON (5 Lucky Flows)\n\nReach level 10 and join the Blue Lock Rivals group first.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
}
