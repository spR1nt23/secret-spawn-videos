# Secret Spawn - 21 Dec 2026 content (Monday)
# Panel note: hook = code or FREE in the first frame and the first sentence says what you win; Shorts 20-35 s; big
# captions; one easy question at the end + "comment if a code doesn't work" on code Shorts; popular games + Christmas
# events. Repeat the best pattern: concrete big-game update + code count ("Roblox News Today: A, B & N New Codes").
# short1 is the code Short (Volleyball Legends Update 101), short2 news (Roblox Replay 2026 top games),
# short3 news (Steal An Egg Krampus Castle + Trade Hub).
# Sources (checked 20 Dec 2026; about.roblox.com, beebom and most code sites were not fetchable from this machine
# (WebFetch DNS block), so web search snippets were used):
#  Roblox Replay 2026: Roblox Newsroom "The 2026 Roblox Replay: What Players Searched, Wore, and Watched, and What
#    Comes Next" (Dec 15) + beebom (stats + "when can I see my Replay", in app Fri Dec 18) + sportskeeda + inven global
#    + rosenberryrooms + ofzenandcomputing: most played by hours = Brookhaven RP, Steal An Egg, 99 Nights in the Forest,
#    Blox Fruits, Adopt Me!; Steal An Egg peak 14M+ concurrent on Sep 19; "shawarma" searches 240K -> 56M (85% played
#    Scary Shawarma Kiosk); Volleyball Legends = most played sports game.
#  Steal An Egg Update 17 Part 2 "Krampus Is Coming": timesaver.gg (wrath-of-krampus + trading) + stealanegg.net/updates
#    + stealaneggvalues trade hub + ofzenandcomputing Krampus guide: Dec 19 15:00 UTC (= 10 AM ET) Krampus Castle opens,
#    beat Krampus + free Santa -> Trade Hub unlocks; event window to Dec 23 19:00 UTC (= 2 PM ET). Item rules/fees not
#    confirmed -> not said. Told as "guides say".
#  Roblox buys Customuse + Flowstate (Dec 18): Roblox Newsroom + GamesBeat + gaming.net + dealroom: Customuse (AI 3D
#    asset creation) workflows "soon" in Studio and Build + Studio MCP server; Flowstate (video AI) team joins Foundation
#    AI; terms not disclosed.
#  Codes: Volleyball Legends Update 101 (Dec 19): UPDATE_101 (5 Lucky Style Spins), MERRY_CHRISTMAS (5 Lucky Style
#    Spins), LEAD_FEET_IS_BACK (5 Lucky Ability Spins): robloxden + respawnwise + roonby (Dec 19) + game-zoom.
#  Not used: RIVALS FREE211 (not found), Hide & Block CHRISTMAS/RANKED (single source), ACX DELAYDERSCHRISTMAS (spelling
#    conflict), Run a Christmas Tree Lot REINDEER/EGGNOG (single source), RENPO OOPS/12KLIKES (single source),
#    Practical Basketball CHRISTMAS2026 (not confirmed), Grow a Garden Christmas Part 3 2026 (only 2025 articles).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("15 FREE SPINS", "white"), ("3 NEW CODES", "yellow")], "tag": "VOLLEYBALL LEGENDS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Fifteen* free *spins* in *Volleyball Legends*! *Three* new Christmas codes just dropped."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "VOLLEYBALL LEGENDS", "icon": "ball", "badge": "UPDATE 101",
    "title": "5 LUCKY STYLE SPINS", "code": "UPDATE_101",
    "vo": "First, *update one oh one* gives *five* lucky *style* spins."},
   {"type": "item", "n": 2, "bg": "red", "acc": "green", "game": "VOLLEYBALL LEGENDS", "icon": "gift", "badge": "XMAS",
    "title": "5 MORE STYLE SPINS", "code": "MERRY_CHRISTMAS",
    "vo": "Next, *merry Christmas* gives *five* more lucky *style* spins."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "orange", "game": "VOLLEYBALL LEGENDS", "icon": "bolt", "badge": "NEW",
    "title": "5 ABILITY SPINS", "code": "LEAD_FEET_IS_BACK",
    "vo": "And *lead feet is back* gives *five* lucky *ability* spins. Type the *underscores* too."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which style are *you* rolling for? *Comment* if a code *doesn't* work, and grab those *fifteen* spins!"},
  ]},
 "short2": {
  "title_lines": [("MOST PLAYED", "white"), ("GAME OF 2026", "yellow")], "tag": "ROBLOX REPLAY",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "Roblox just revealed the *most played* game of *2026*, and it's *not* Blox Fruits!"},
   {"type": "item", "n": 1, "bg": "maroon", "acc": "yellow", "game": "ROBLOX REPLAY", "icon": "trophy", "badge": "#1",
    "title": "BROOKHAVEN RP WINS",
    "vo": "Number *one* by hours played is *Brookhaven RP*, with *Steal An Egg* in *second*."},
   {"type": "item", "n": 2, "bg": "green", "acc": "orange", "game": "TOP 5 GAMES", "icon": "chart", "badge": "TOP 5",
    "title": "99 NIGHTS, BLOX FRUITS, ADOPT ME",
    "vo": "*99 Nights in the Forest*, *Blox Fruits*, and *Adopt Me* round out the *top five*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "green", "game": "STEAL AN EGG", "icon": "egg", "badge": "RECORD",
    "title": "14 MILLION AT ONCE",
    "vo": "And *Steal An Egg* hit over *fourteen million* players at *once* in *September*."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("IS YOUR GAME", "white"), ("IN THE TOP 5?", "yellow")],
    "vo": "Is *your* favorite game in the *top five*? Tell me, and check *your* Roblox *Replay* in the app!"},
  ]},
 "short3": {
  "title_lines": [("KRAMPUS", "white"), ("UNLOCKS TRADING", "yellow")], "tag": "STEAL AN EGG",
  "scenes": [
   {"type": "intro", "bg": "red", "acc": "yellow",
    "vo": "Beat *Krampus* in *Steal An Egg*, and you unlock *trading*!"},
   {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "STEAL AN EGG", "icon": "temple", "badge": "DEC 19",
    "title": "KRAMPUS CASTLE",
    "vo": "The *Krampus* update was set for *December nineteenth* at *ten* AM Eastern, opening *Krampus Castle*."},
   {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "TRADE HUB", "icon": "friends", "badge": "NEW",
    "title": "FREE SANTA TO TRADE",
    "vo": "Guides say you *beat Krampus* and *free Santa* to unlock the new *Trade Hub*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "CHRISTMAS EVENT", "icon": "egg", "badge": "ENDS DEC 23",
    "title": "DON'T WAIT",
    "vo": "The event runs until *December twenty third* at *two* PM Eastern, so *don't* wait."},
   {"type": "outro", "bg": "red", "acc": "yellow", "q": [("TRADE OR", "white"), ("KEEP YOUR PETS?", "yellow")],
    "vo": "Will you *trade* your pets, or *keep* them? Tell me below, and go beat *Krampus*!"},
  ]},
}

LONG = {
 "thumb": [("KRAMPUS TRADING", "white"), ("+ 15 FREE SPINS", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("15 FREE SPINS +", "white"), ("KRAMPUS TRADING", "yellow")], "tag": "DEC 21",
   "vo": "*Three* new codes for *fifteen* free spins, *Krampus* trading in *Steal An Egg*, and Roblox's *most played* game of *2026*! Here's today's Roblox news. Let's go."},
  {"type": "item", "n": 1, "bg": "maroon", "acc": "yellow", "game": "ROBLOX REPLAY 2026", "icon": "trophy", "badge": "TOP 5",
   "title": "MOST PLAYED GAME OF 2026",
   "bullets": ["#1 BROOKHAVEN RP", "#2 STEAL AN EGG", "99 NIGHTS, BLOX FRUITS, ADOPT ME", "STEAL AN EGG: 14M+ AT ONCE"],
   "vo": "Number *one*. Roblox posted its *2026 Replay*, and the *most played* game of the year by hours is *Brookhaven RP*. *Steal An Egg* is *second*, then *99 Nights in the Forest*, *Blox Fruits*, and *Adopt Me*. *Steal An Egg* also peaked at over *fourteen million* players at *once* in *September*. And searches for *shawarma* jumped to *fifty six million*, thanks to *Scary Shawarma Kiosk*. Your *own* Replay is in the *Roblox app* now."},
  {"type": "item", "n": 2, "bg": "red", "acc": "green", "game": "STEAL AN EGG", "icon": "egg", "badge": "KRAMPUS",
   "title": "KRAMPUS UNLOCKS TRADING",
   "bullets": ["DEC 19: KRAMPUS CASTLE OPENS", "BEAT KRAMPUS + FREE SANTA", "UNLOCKS THE TRADE HUB", "EVENT ENDS DEC 23, 2 PM ET"],
   "vo": "Number *two*. *Steal An Egg's* Christmas update *Part two* was set for *December nineteenth* at *ten* AM Eastern. It opens *Krampus Castle*, and guides say beating *Krampus* and freeing *Santa* unlocks the new *Trade Hub*. The rules for *what* you can trade aren't *confirmed* yet. This event runs until *December twenty third* at *two* PM Eastern."},
  {"type": "item", "n": 3, "bg": "navy", "acc": "blue", "game": "ROBLOX STUDIO", "icon": "sparkles", "badge": "AI",
   "title": "ROBLOX BUYS 2 AI COMPANIES",
   "bullets": ["CUSTOMUSE: AI 3D ASSETS", "COMING SOON TO STUDIO + BUILD", "FLOWSTATE TEAM JOINS ROBLOX", "PRICE NOT SHARED"],
   "vo": "Number *three*. Roblox *bought* two AI companies, *Customuse* and *Flowstate*. *Customuse* makes *3D* items with *AI*, and Roblox says its tools are coming *soon* to *Studio* and *Build*. The *Flowstate* team joins Roblox to improve its *3D* AI models. The *price* wasn't shared."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "VOLLEYBALL LEGENDS", "icon": "ball", "badge": "3 CODES",
   "title": "15 FREE SPINS", "code": "UPDATE_101",
   "bullets": ["UPDATE_101: 5 LUCKY STYLE SPINS", "MERRY_CHRISTMAS: 5 LUCKY STYLE SPINS", "LEAD_FEET_IS_BACK: 5 LUCKY ABILITY SPINS"],
   "vo": "Now, *codes*. Number *four*. *Volleyball Legends*, the *most played* sports game of the year, got *Update one oh one*. Code *update one oh one* and *merry Christmas* each give *five* lucky *style* spins, and *lead feet is back* gives *five* lucky *ability* spins. Type the *underscores* too."},
  {"type": "list", "bg": "violet", "acc": "orange", "head": "THIS WEEK",
   "rows": [("JAILBREAK WINTER UPDATE", "DEC 22"), ("STEAL AN EGG EVENT ENDS", "DEC 23"),
            ("BLOX FRUITS FREE FRUITS", "DEC 25"), ("DTI WINTER ENDS", "DEC 31")],
   "vo": "This *week*. *Jailbreak's* Winter Update is *December twenty second*, the *Steal An Egg* Krampus event ends *December twenty third*, *Blox Fruits* free fruits are on *Christmas Day*, and *Dress to Impress* Winter ends *December thirty first*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("IS YOUR GAME", "white"), ("IN THE TOP 5?", "yellow")],
   "vo": "Is *your* favorite game in the *top five*? Comment if a code *doesn't* work, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Volleyball Legends: UPDATE_101 (5 Lucky Style Spins), MERRY_CHRISTMAS (5 Lucky Style Spins), "
              "LEAD_FEET_IS_BACK (5 Lucky Ability Spins)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-21_1900_Short_VolleyballCodes", "schedule_ist": "2026-12-21 19:00",
            "title": "15 FREE Spins in Volleyball Legends: 3 New Codes 🏐 #roblox #shorts",
            "description": "3 new Volleyball Legends codes from Update 101:\nUPDATE_101 (5 Lucky Style Spins)\nMERRY_CHRISTMAS (5 Lucky Style Spins)\nLEAD_FEET_IS_BACK (5 Lucky Ability Spins)\n\nRedeem in the Shop > Codes. Type the underscores too.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #volleyballlegends #shorts"},
 "long": {"file": "SS_2026-12-21_2300_Long_KrampusTrading", "schedule_ist": "2026-12-21 23:00",
          "title": "Roblox News Today: Steal An Egg Krampus Trading, 2026 Replay & 3 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Roblox's 2026 Replay names Brookhaven RP the most played game of the year, ahead of Steal An Egg, 99 Nights in the Forest, Blox Fruits and Adopt Me, and Steal An Egg peaked at over 14 million players at once. Steal An Egg's Christmas Part 2 opens Krampus Castle, and guides say beating Krampus and freeing Santa unlocks the new Trade Hub (event ends December 23 at 2 PM ET). Roblox also bought AI companies Customuse and Flowstate, with Customuse tools coming soon to Studio and Build. Plus 3 new Volleyball Legends codes for 15 free spins.\n\nChapters:\n0:00 Intro\n0:12 Roblox Replay 2026: Most Played Games\n0:40 Steal An Egg Krampus Castle + Trade Hub\n1:01 Roblox Buys Customuse + Flowstate\n1:20 Volleyball Legends Update 101 Codes\n1:38 This Week + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox replay 2026", "steal an egg krampus", "steal an egg trading", "volleyball legends codes", "brookhaven", "roblox customuse", "roblox christmas", "most played roblox games 2026"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-22_0100_Short_MostPlayed2026", "schedule_ist": "2026-12-22 01:00",
            "title": "Roblox's Most Played Game of 2026 Is... 🏆 #roblox #shorts",
            "description": "Roblox's 2026 Replay is out. The most played games of the year by hours: 1. Brookhaven RP, 2. Steal An Egg, 3. 99 Nights in the Forest, 4. Blox Fruits, 5. Adopt Me! Steal An Egg also peaked at over 14 million players at once in September. Check your own Roblox Replay in the app.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #brookhaven #shorts"},
 "short3": {"file": "SS_2026-12-22_0300_Short_KrampusTrading", "schedule_ist": "2026-12-22 03:00",
            "title": "Steal An Egg: Beat Krampus to Unlock Trading! 🎅 #roblox #shorts",
            "description": "Steal An Egg's Christmas update Part 2 was set for December 19 at 10 AM ET and opens Krampus Castle. Guides say beating Krampus and freeing Santa unlocks the new Trade Hub (trade rules aren't confirmed yet). The event runs until December 23 at 2 PM ET.\n\nTimes are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #stealanegg #shorts"},
}
