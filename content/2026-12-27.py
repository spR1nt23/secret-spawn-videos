# Secret Spawn - 27 Dec 2026 content (Sunday)
# Panel note: code or FREE in the first frame, first sentence says what you win; "comment if a code doesn't work" at the
# end of code videos; popular games + event calendar; title pattern "Roblox News Today: A, B & N New Codes".
# short1 codes (Blue Lock Rivals, Find the Anomaly, Anime Crusaders X), short2 news (pre-roll video ads),
# short3 freebies (Brookhaven: daily gift, snowman prop, New Year party).
# Sources (checked 26 Dec 2026; sites were not fetchable from this machine, so web search snippets were used):
#  Brookhaven: brookhavenrp.com "Winter Festival Week 2" (first snowman unlocks a Snowman prop) + Roblox event pages
#    "WINTER FESTIVAL" / "SNOWMEN & MORE" (free mystery gift every day, ends Fri Jan 1; 2 PM ET per nerdschalk, endgametools)
#    + nerdschalk update log: "Happy New Year" Dec 30 2 PM ET -> Jan 7: hourly ball drop + fireworks, own fireworks, free New
#    Year House Party. Official Discord: a dedicated update is scheduled for New Year's Eve week. Date is from ONE tracker
#    -> told as "an update tracker lists".
#  Video ads: DevForum "Pre-Roll Ads: A New Way to Earn on Roblox" (Dec 14) + Weekly Recap Dec 14-18 + ppc.land + mmm-online +
#    playtoearn: from Dec 15, small share of mobile users, free-to-play games, skip after 5 s, not in Paid Access games or
#    for Roblox Plus, creators get 70% and cannot opt out; more games from Feb 15, 2027. No frequency cap published.
#  Adopt Me Christmas Celebrations (Dec 24, "final week"): playadopt.me notes + sportskeeda + allthings.how + roonby:
#    Angelic Mistletroll 75,000 Gingerbread (Ultra Rare), Holly Moth 36,000 (Rare), Aurelicorn 1,000 Robux (Legendary).
#    End date conflicting (Jan 2 / Jan 4) -> not said.
#  Codes: Blue Lock Rivals NEWTRAILER (5 Lucky Spins + 5 Lucky Flows, added Dec 21), WEXPERIMENT (5 Lucky Spins),
#    CHRISTMASHYPE (5 Lucky Flows): robloxden, progameguides, beebom, destructoid, gamesradar (level 10 + group).
#    Find the Anomaly CHRISTMAS (750 Coins + 300 Candy), HOHOHO (200 Candy + 2 Scanners): robloxden, beebom,
#    pockettactics, games.gg (checked Dec 24). Anime Crusaders X CHRISTMASSPIRITRUKIA (35 Trait Remnants + 6.7K Snowflakes;
#    most lists), MERRYCHRISTMASEVEAC (added Dec 24; amounts conflict -> amount not said): progameguides, timesaver, robloxden,
#    beebom (group may be needed).
#  List: Dress to Impress Winter Update ends Dec 31 11 AM ET (games.gg, endgametools); Giftsplosion finale Dec 31 12 PM ET
#    (outputlag, games.gg, joytify); Blox Fruits Christmas ends Jan 4 12 AM ET (allthings.how, nerdschalk).
#  Not used: Fisch MerryChristmas (expires Dec 27 12 PM ET), Hide & Block (conflicting), GAG Christmas Part 4 (no details).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("FREE", "yellow"), ("LUCKY SPINS", "white")], "tag": "3 NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "blue", "acc": "yellow",
    "vo": "*Free* lucky *spins*, free *coins*, and free *trait* remnants! Here are *three* new Roblox codes."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "green", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "NEW",
    "title": "5 SPINS + 5 FLOWS", "code": "NEWTRAILER",
    "vo": "*Blue Lock Rivals*. *New trailer* gives *five* lucky spins and *five* flows. You need *level ten* and the group."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "orange", "game": "FIND THE ANOMALY", "icon": "binoculars", "badge": "FREE",
    "title": "750 COINS + 300 CANDY", "code": "CHRISTMAS",
    "vo": "*Find the Anomaly*. Type *Christmas* for *seven hundred fifty* coins, plus *candy*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "pink", "game": "ANIME CRUSADERS X", "icon": "swords", "badge": "NEW",
    "title": "35 TRAIT REMNANTS", "code": "CHRISTMASSPIRITRUKIA",
    "vo": "And *Anime Crusaders X*. This *long* one gives *thirty five* trait remnants."},
   {"type": "outro", "bg": "blue", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did a code *not* work? *Comment* which one, and go use those *free* spins!"},
  ]},
 "short2": {
  "title_lines": [("FREE GAMES", "white"), ("NOW HAVE ADS", "yellow")], "tag": "ON MOBILE",
  "scenes": [
   {"type": "intro", "bg": "red", "acc": "yellow",
    "vo": "Your *free* Roblox games might soon start with a *video ad*. Here's *who* gets them."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "VIDEO ADS", "icon": "phone", "badge": "MOBILE",
    "title": "ONLY ON PHONES FOR NOW",
    "vo": "Roblox started on December *fifteenth*, with a *small* group of *mobile* players."},
   {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "HOW IT WORKS", "icon": "browser", "badge": "5 SEC",
    "title": "SKIP AFTER 5 SECONDS",
    "vo": "The ad plays while the game *loads*, and you can *skip* it after *five* seconds."},
   {"type": "item", "n": 3, "bg": "purple", "acc": "green", "game": "NO ADS HERE", "icon": "shield", "badge": "AD FREE",
    "title": "PAID GAMES + ROBLOX PLUS",
    "vo": "*Paid* games and Roblox *Plus* members don't get them. But game creators *can't* turn them off."},
   {"type": "outro", "bg": "red", "acc": "yellow", "q": [("SEEN AN AD", "white"), ("YET?", "yellow")],
    "vo": "So, did *your* free game start with an *ad* yet? *Yes* or *no*?"},
  ]},
 "short3": {
  "title_lines": [("3 FREE THINGS", "yellow"), ("IN BROOKHAVEN", "white")], "tag": "NEW YEAR",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "You can get *three* things for *free* in *Brookhaven* right around New Year, and one is a *party*!"},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "ADVENT CALENDAR", "icon": "gift", "badge": "DAILY",
    "title": "FREE MYSTERY GIFT",
    "vo": "*One*. Open a *free* mystery gift every *day*, until *January first*."},
   {"type": "item", "n": 2, "bg": "blue", "acc": "orange", "game": "WINTER FESTIVAL", "icon": "snowman", "badge": "FREE",
    "title": "FREE SNOWMAN PROP",
    "vo": "*Two*. Build your first *snowman*, and you unlock a *snowman* prop you can place *anywhere*."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "pink", "game": "HAPPY NEW YEAR", "icon": "firework", "badge": "DEC 30",
    "title": "FREE NEW YEAR PARTY",
    "vo": "*Three*. An update tracker lists a free *house party* and *hourly* fireworks for December *thirtieth*, two PM Eastern."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("PARTY OR", "white"), ("SNOWMAN?", "yellow")],
    "vo": "Which *free* thing are you getting first? *Party*, or *snowman*?"},
  ]},
}

LONG = {
 "thumb": [("FREE PARTY", "white"), ("+ 7 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("FREE NEW YEAR PARTY", "white"), ("+ 7 NEW CODES", "yellow")], "tag": "DEC 27",
   "vo": "A *free* New Year party in *Brookhaven*, video *ads* inside free Roblox games, and *seven* new codes for spins and coins! Here's today's Roblox news. Let's go."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "pink", "game": "BROOKHAVEN RP", "icon": "firework", "badge": "DEC 30",
   "title": "FREE NEW YEAR PARTY",
   "bullets": ["LISTED FOR DEC 30, 2 PM ET", "BALL DROP + FIREWORKS HOURLY", "FREE MYSTERY GIFT EVERY DAY", "BUILD A SNOWMAN, GET A PROP"],
   "vo": "Number *one*. *Brookhaven* is getting ready for New Year. An update tracker lists the next update for *December thirtieth* at *two* PM Eastern, with a *ball drop* every hour, *fireworks*, and a *free* house party. Until then, the Winter Festival gives you a *free* mystery gift every *day*. And if you build your first *snowman*, you unlock a snowman *prop*."},
  {"type": "item", "n": 2, "bg": "red", "acc": "yellow", "game": "ROBLOX", "icon": "browser", "badge": "MOBILE",
   "title": "VIDEO ADS IN FREE GAMES",
   "bullets": ["SMALL GROUP OF PHONE PLAYERS", "SKIP AFTER 5 SECONDS", "NOT IN PAID GAMES", "MORE GAMES FROM FEB 15"],
   "vo": "Number *two*. Some *free* Roblox games now start with a *video ad*. It began on December *fifteenth* for a *small* group of mobile players. The ad plays while the game *loads*, and you can skip it after *five* seconds. *Paid* games and Roblox *Plus* members don't get them. Creators earn *seventy* percent of the ad money, but they *can't* turn the ads off."},
  {"type": "item", "n": 3, "bg": "green", "acc": "orange", "game": "ADOPT ME", "icon": "paw", "badge": "LAST WEEK",
   "title": "SPEND YOUR GINGERBREAD",
   "bullets": ["ANGELIC MISTLETROLL: 75,000", "HOLLY MOTH: 36,000", "AURELICORN: 1,000 ROBUX"],
   "vo": "Number *three*. *Adopt Me* says this is the *final* week of its winter event, so don't sit on your *Gingerbread*. The Angelic *Mistletroll* costs *seventy five thousand*, and the *Holly Moth* costs *thirty six thousand*. The legendary *Aurelicorn* is Robux only."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "green", "game": "BLUE LOCK RIVALS", "icon": "ball", "badge": "3 CODES",
   "title": "10 LUCKY SPINS + 10 FLOWS", "code": "NEWTRAILER",
   "bullets": ["NEWTRAILER: 5 SPINS + 5 FLOWS", "WEXPERIMENT: 5 LUCKY SPINS", "CHRISTMASHYPE: 5 LUCKY FLOWS"],
   "vo": "Now, *codes*. Number *four*. *Blue Lock Rivals* has *three*. *New trailer*, *W experiment*, and *Christmas hype* add up to *ten* lucky spins and *ten* flows. You need *level ten*, and you have to join the *group*."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "orange", "game": "FIND THE ANOMALY", "icon": "binoculars", "badge": "2 CODES",
   "title": "FREE COINS + CANDY", "code": "CHRISTMAS",
   "bullets": ["CHRISTMAS: 750 COINS + 300 CANDY", "HOHOHO: 200 CANDY + 2 SCANNERS"],
   "vo": "Number *five*. In *Find the Anomaly*, *Christmas* gives *seven hundred fifty* coins and *three hundred* candy. *Ho ho ho* gives *two hundred* more candy and *two* scanners."},
  {"type": "item", "n": 6, "bg": "violet", "acc": "pink", "game": "ANIME CRUSADERS X", "icon": "swords", "badge": "2 CODES",
   "title": "FREE TRAIT REMNANTS", "code": "CHRISTMASSPIRITRUKIA",
   "bullets": ["35 REMNANTS + 6,700 SNOWFLAKES", "MERRYCHRISTMASEVEAC: MORE OF BOTH"],
   "vo": "Number *six*. *Anime Crusaders X* has *two* long codes. Copy them from the *description*, and get trait *remnants* and *snowflakes*."},
  {"type": "list", "bg": "navy", "acc": "yellow", "head": "THIS WEEK",
   "rows": [("BROOKHAVEN NEW YEAR (LISTED)", "DEC 30, 2 PM ET"), ("DRESS TO IMPRESS WINTER ENDS", "DEC 31, 11 AM ET"),
            ("GIFTSPLOSION FINALE", "DEC 31, 12 PM ET"), ("BLOX FRUITS CHRISTMAS ENDS", "JAN 4, 12 AM ET")],
   "vo": "Mark your *calendar*. *Brookhaven* New Year, December *thirtieth*. On the *thirty first*, *Dress to Impress* winter ends at *eleven* AM Eastern, and the *Giftsplosion* finale starts at *noon*. *Blox Fruits* Christmas ends *January fourth*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH GAME FOR", "white"), ("NEW YEAR'S EVE?", "yellow")],
   "vo": "Which game are *you* playing on New Year's Eve? Comment if a code *doesn't* work, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Blue Lock Rivals: NEWTRAILER (5 Lucky Spins + 5 Lucky Flows), WEXPERIMENT (5 Lucky Spins), CHRISTMASHYPE (5 Lucky Flows) - level 10 + group needed\n"
              "Find the Anomaly: CHRISTMAS (750 Coins + 300 Candy), HOHOHO (200 Candy + 2 Scanners)\n"
              "Anime Crusaders X: CHRISTMASSPIRITRUKIA (35 Trait Remnants + 6,700 Snowflakes), MERRYCHRISTMASEVEAC (Trait Remnants + Snowflakes) - you may need to join the group")

UPLOAD = {
 "short1": {"file": "SS_2026-12-27_1900_Short_LuckySpinsCodes", "schedule_ist": "2026-12-27 19:00",
            "title": "FREE Lucky Spins + 2 More New Roblox Codes! 🎁 #roblox #shorts",
            "description": "3 new Roblox codes:\nBlue Lock Rivals: NEWTRAILER (5 Lucky Spins + 5 Lucky Flows, level 10 + group needed)\nFind the Anomaly: CHRISTMAS (750 Coins + 300 Candy)\nAnime Crusaders X: CHRISTMASSPIRITRUKIA (35 Trait Remnants + 6,700 Snowflakes)\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #bluelockrivals #shorts"},
 "long": {"file": "SS_2026-12-27_2300_Long_BrookhavenNewYear", "schedule_ist": "2026-12-27 23:00",
          "title": "Roblox News Today: Brookhaven New Year, Video Ads & 7 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Brookhaven's New Year update is listed for December 30 at 2 PM ET (date from an update tracker) with an hourly ball drop, fireworks and a free house party. Skippable video ads are now showing before some free games for a small group of mobile players. Adopt Me is in the final week of its winter event. Plus 7 new codes for Blue Lock Rivals, Find the Anomaly and Anime Crusaders X.\n\nChapters:\n0:00 Intro\n0:11 Brookhaven New Year Party\n0:33 Video Ads in Free Games\n0:55 Adopt Me Final Week\n1:11 Blue Lock Rivals Codes\n1:24 Find the Anomaly Codes\n1:35 Anime Crusaders X Codes + This Week\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "brookhaven new year", "brookhaven update", "roblox video ads", "roblox ads", "adopt me christmas", "blue lock rivals codes", "find the anomaly codes", "anime crusaders x codes", "giftsplosion"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-28_0100_Short_VideoAds", "schedule_ist": "2026-12-28 01:00",
            "title": "FREE Roblox Games Are Getting Video Ads! 📱 #roblox #shorts",
            "description": "Roblox started showing skippable video ads before free games on December 15, for a small group of mobile players. The ad plays while the game loads and can be skipped after 5 seconds. Paid Access games and Roblox Plus members don't get them, and creators can't turn them off.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxupdate #shorts"},
 "short3": {"file": "SS_2026-12-28_0300_Short_BrookhavenFree", "schedule_ist": "2026-12-28 03:00",
            "title": "3 FREE Things to Get in Brookhaven for New Year! 🎆 #roblox #shorts",
            "description": "Free in Brookhaven RP: a mystery gift every day at the Advent Calendar (until January 1), a Snowman prop when you build your first snowman, and a New Year House Party with hourly fireworks. The New Year update is listed for December 30 at 2 PM ET by an update tracker, so the time can change.\n\nTimes are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #brookhaven #shorts"},
}
