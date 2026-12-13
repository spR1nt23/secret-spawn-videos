# Secret Spawn - 14 Dec 2026 content (Monday)
# Panel note: code Shorts perform best -> short1 + short3 are code Shorts (hook = FREE + reward in the first line,
# outro asks viewers to comment if a code doesn't work); short2 is the news Short (Adopt Me Holiday Pix, popular game).
# Long title follows the best performer pattern: concrete game + concrete update + code count.
# Sources (checked 13 Dec 2026; devforum, destructoid, games.gg, playadopt.me were not fetchable from this machine
# (WebFetch DNS block), so web search snippets were used):
#  Volleyball Legends Update 100: roblox.com/events/1444415761694196311 ("UPDATE 100 - [UPD] Volleyball Legends", Sat Dec 12
#    8:30 AM PT = 11:30 AM ET) + games.gg (live Dec 12) + stevivor.
#  Adopt Me Holiday Pix (Christmas week 2): playadopt.me/news/christmas-holiday-pix-notes (official notes: Reindeer Dragon
#    150,000 Gingerbread Legendary, Snowshoe Hare 30,000 Rare, Pom Pom Lemming 14,000 Uncommon; Camera Chew Toy) +
#    sportskeeda patch notes + voxelupdates + elyxir.gg: live Fri Dec 11 11 AM ET, reindeer sleigh photo minigame earns
#    Gingerbread; next update Fri Dec 18 (official Roblox event). Frost Phoenix Flyer price conflicting -> not given.
#  99 Nights in the Forest Christmas Week 1: official Roblox event (Dec 12 1 PM ET, 2026-12-07 set) + progameguides
#    "Complete 99 Nights Christmas Event Guide [Week 1]" + sportskeeda Reindeer Wrangler class guide + ofzenandcomputing:
#    rescue reindeer by finishing tasks (ice skating, lights maze, snow piles, sled delivery) -> golden gifts; temporary
#    Reindeer Wrangler class; Candy Canes Christmas shop. Said "guides say". Next parts expected Dec 19/26 -> not said.
#  High-Fidelity Motion: devforum.roblox.com/t/studio-beta-high-fidelity-motion-leveling-up-roblox-character-movement/5023799
#    + Weekly Recap Dec 7-11 + create.roblox.com/updates: opt-in, Character Controller Library Studio Beta, Motion Matching +
#    Root Motion, 150+ new animation clips, planted feet; published games unchanged; Studio only.
#  Codes:
#    Volleyball Legends UPDATE_100 (5 Lucky Style Spins), TSH_IS_BACK (5 Lucky Style Spins), CLANS (5 Lucky Ability Spins):
#      destructoid.com/haikyuu-legends-codes/ (all three marked New) + games.gg (Update 100, Dec 12) + progameguides/stevivor.
#    Fisch MerryFischmas3 (Fischmas rewards, not itemised; level 25): fischipedia.org/wiki/2.14 (official wiki, new code in 2.14)
#      + progameguides + ofzenandcomputing + roonby; CARBON (Carbon Bobber), SCARLET (Scarlet skin; ends Dec 15 16:00 UTC =
#      11 AM ET): vgtimes (Dec 7), pocketgamer, g2a, gamingroute (Dec 9).
#    Hunty Zombie Frostess! (lucky spins + traits; robloxden: 30 weapon + 20 perk spins + 20 traits; level 5):
#      progameguides (headline code Dec 2026) + robloxden + savedelete.
#    Not used: RIVALS FREE209/FREE208 (conflicting), Hunty Zombie ManySpinsSorry! (unconfirmed), Grow a Garden FREESEED
#      (conflicting), 99 Nights codes (already given), Anime Vanguards EternalPuppet/Union/YouSayRun (ended Dec 13).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("15 FREE", "white"), ("SPINS", "yellow")], "tag": "FREE CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Fifteen* free *lucky spins*! *Volleyball Legends* Update *one hundred* just dropped *three* new codes."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "VOLLEYBALL LEGENDS", "icon": "dice", "badge": "NEW",
    "title": "5 STYLE SPINS", "code": "UPDATE_100",
    "vo": "First, code *update underscore one hundred*. That's *five* lucky *style* spins."},
   {"type": "item", "n": 2, "bg": "maroon", "acc": "green", "game": "VOLLEYBALL LEGENDS", "icon": "sparkles", "badge": "NEW",
    "title": "5 MORE STYLE SPINS", "code": "TSH_IS_BACK",
    "vo": "Next, *T S H underscore is underscore back*. *Five* more *style* spins."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "orange", "game": "VOLLEYBALL LEGENDS", "icon": "friends", "badge": "UPD 100",
    "title": "5 ABILITY SPINS", "code": "CLANS",
    "vo": "And code *clans* gives *five* lucky *ability* spins. Use *capitals* and *underscores*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "What style did *you* roll? If a code *doesn't* work, *comment* below."},
  ]},
 "short2": {
  "title_lines": [("REINDEER", "white"), ("DRAGON", "yellow")], "tag": "ADOPT ME",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "A *legendary Reindeer Dragon* just landed in *Adopt Me*, and you can't buy it with *Robux*."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "ADOPT ME", "icon": "camera", "badge": "WEEK 2",
    "title": "HOLIDAY PIX IS LIVE",
    "vo": "*Holiday Pix* is *live*. Ride the *reindeer sleigh* and *snap* photos of pets to earn *Gingerbread*."},
   {"type": "item", "n": 2, "bg": "green", "acc": "pink", "game": "LEGENDARY PET", "icon": "paw", "badge": "150K",
    "title": "REINDEER DRAGON",
    "vo": "The *Reindeer Dragon* costs *one hundred fifty thousand* Gingerbread. It's *legendary*."},
   {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "MORE PETS", "icon": "snowflake", "badge": "NEXT: DEC 18",
    "title": "HARE + LEMMING",
    "vo": "There's also a *Snowshoe Hare* and a *Pom Pom Lemming*. Week *three* drops *December eighteenth*."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("WILL YOU GET", "white"), ("THE DRAGON?", "yellow")],
    "vo": "Are you *grinding* for the *Reindeer Dragon*? Comment *yes* or *no*!"},
  ]},
 "short3": {
  "title_lines": [("FREE FISCH", "white"), ("CODES", "yellow")], "tag": "FISCHMAS",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "Free *Fischmas* rewards, a free *bobber*, and a free *skin*! *Three* Fisch codes, and *one* ends *tomorrow*."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "FISCH", "icon": "gift", "badge": "NEW",
    "title": "FISCHMAS REWARDS", "code": "MerryFischmas3",
    "vo": "First, the new code *Merry Fischmas three*. You need *level twenty five*."},
   {"type": "item", "n": 2, "bg": "green", "acc": "orange", "game": "FISCH", "icon": "fish", "badge": "FREE",
    "title": "CARBON BOBBER", "code": "CARBON",
    "vo": "Next, code *carbon* gives a free *Carbon Bobber*."},
   {"type": "item", "n": 3, "bg": "red", "acc": "yellow", "game": "FISCH", "icon": "swords", "badge": "ENDS DEC 15",
    "title": "SCARLET SKIN", "code": "SCARLET",
    "vo": "And code *scarlet* gives a *Scarlet* skin. It ends *December fifteenth*, so *hurry*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Which *rod* are you using for *Fischmas*? And *comment* if a code *doesn't* work."},
  ]},
}

LONG = {
 "thumb": [("REINDEER DRAGON", "white"), ("+ 7 FREE CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 14",
   "vo": "*Seven* free *codes* and a *legendary Reindeer Dragon*! *Adopt Me* week *two* is live, *Ninety Nine Nights* wants you to save *reindeer*, and Roblox characters are getting *smoother* moves. Let's go."},
  {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "ADOPT ME", "icon": "camera", "badge": "WEEK 2",
   "title": "HOLIDAY PIX IS LIVE",
   "bullets": ["REINDEER SLEIGH PHOTO MINIGAME", "REINDEER DRAGON: 150K GINGERBREAD", "SNOWSHOE HARE + POM POM LEMMING", "WEEK 3: DEC 18"],
   "vo": "Number *one*. *Adopt Me's* Christmas week *two*, *Holiday Pix*, is live. Ride the *reindeer sleigh* and *photograph* pets to earn *Gingerbread*. The *legendary Reindeer Dragon* costs *one hundred fifty thousand* Gingerbread, plus a *Snowshoe Hare* and a *Pom Pom Lemming*. Week *three* lands *December eighteenth*."},
  {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "99 NIGHTS IN THE FOREST", "icon": "tree", "badge": "XMAS",
   "title": "SAVE THE REINDEER",
   "bullets": ["CHRISTMAS WEEK 1 IS LIVE", "RESCUE REINDEER = GOLDEN GIFTS", "REINDEER WRANGLER CLASS", "CANDY CANE SHOP"],
   "vo": "Number *two*. *Ninety Nine Nights in the Forest's* first *Christmas* update is live. Guides say you *rescue reindeer* by finishing tasks like *ice skating* and a *lights maze*, and each one opens a *golden gift*. There's a *limited* Reindeer Wrangler *class*, and a *Candy Cane* shop."},
  {"type": "item", "n": 3, "bg": "violet", "acc": "orange", "game": "ROBLOX STUDIO", "icon": "gear", "badge": "BETA",
   "title": "SMOOTHER MOVEMENT",
   "bullets": ["HIGH-FIDELITY MOTION", "150+ NEW ANIMATION CLIPS", "OPT-IN, PUBLISHED GAMES UNCHANGED", "STUDIO BETA ONLY"],
   "vo": "Number *three*. Roblox is testing *High-Fidelity Motion*. It uses over *one hundred fifty* new animation clips, so characters *start*, *stop*, and *turn* more naturally. Games have to *opt in*, and it's *Studio beta only*, not in *live* games yet."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "VOLLEYBALL LEGENDS", "icon": "dice", "badge": "3 CODES",
   "title": "15 FREE SPINS", "code": "UPDATE_100",
   "bullets": ["UPDATE_100: 5 STYLE SPINS", "TSH_IS_BACK: 5 STYLE SPINS", "CLANS: 5 ABILITY SPINS"],
   "vo": "Now, *codes*. Number *four*. *Volleyball Legends* Update *one hundred* is live, with *update underscore one hundred*, *T S H is back*, and *clans*. That's *fifteen* lucky spins."},
  {"type": "item", "n": 5, "bg": "green", "acc": "pink", "game": "FISCH", "icon": "fish", "badge": "3 CODES",
   "title": "FREE FISCHMAS CODES", "code": "MerryFischmas3",
   "bullets": ["MerryFischmas3: FISCHMAS REWARDS", "LEVEL 25 NEEDED", "CARBON: CARBON BOBBER", "SCARLET: SKIN (ENDS DEC 15)"],
   "vo": "Number *five*. *Fisch* has *Merry Fischmas three* for level *twenty five* players, *carbon* for a free *bobber*, and *scarlet* for a *skin* that ends *December fifteenth*."},
  {"type": "item", "n": 6, "bg": "maroon", "acc": "orange", "game": "HUNTY ZOMBIE", "icon": "crosshair", "badge": "NEW",
   "title": "FREE SPINS + TRAITS", "code": "Frostess!",
   "bullets": ["Frostess!: LUCKY SPINS + TRAITS", "LEVEL 5 NEEDED", "DON'T FORGET THE !"],
   "vo": "And number *six*. *Hunty Zombie* has *Frostess*, with an *exclamation* mark, for free lucky *spins* and *traits*. You need level *five*."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("RESERVED SERVER JOINS", "DEC 14"), ("FISCH SCARLET CODE ENDS", "DEC 15"),
            ("ADOPT ME WEEK 3", "DEC 18"), ("BROOKHAVEN WINTER FEST", "DEC 18")],
   "vo": "Coming up. Friend joins in reserved servers start *today*. The *Scarlet* code in Fisch ends *tomorrow*. And on *December eighteenth*, *Adopt Me* week *three* and *Brookhaven's* Winter Festival both arrive."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WILL YOU GET THE", "white"), ("REINDEER DRAGON?", "yellow")],
   "vo": "That's *today's* news. Will you get the *Reindeer Dragon*? If a code *doesn't* work, tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Volleyball Legends: UPDATE_100 (5 Lucky Style Spins), TSH_IS_BACK (5 Lucky Style Spins), CLANS (5 Lucky Ability Spins)\n"
              "Fisch: MerryFischmas3 (Fischmas rewards; level 25), CARBON (Carbon Bobber), SCARLET (Scarlet skin; ends Dec 15, 11 AM ET)\n"
              "Hunty Zombie: Frostess! (free Lucky Spins + Traits; level 5)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-14_1900_Short_VolleyballCodes", "schedule_ist": "2026-12-14 19:00",
            "title": "15 FREE Volleyball Legends Spins: 3 New Codes 🏐 #roblox #shorts",
            "description": "3 new Volleyball Legends codes from Update 100:\nUPDATE_100 (5 Lucky Style Spins)\nTSH_IS_BACK (5 Lucky Style Spins)\nCLANS (5 Lucky Ability Spins)\n\nType them exactly, with capitals and underscores.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #volleyballlegends #shorts"},
 "long": {"file": "SS_2026-12-14_2300_Long_NewsToday", "schedule_ist": "2026-12-14 23:00",
          "title": "Roblox News Today: Adopt Me Reindeer Dragon & 7 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Adopt Me Christmas week 2, Holiday Pix, is live with a reindeer sleigh photo minigame and the Legendary Reindeer Dragon for 150,000 Gingerbread. 99 Nights in the Forest's first Christmas update has you rescuing reindeer for golden gifts, and Roblox is testing High-Fidelity Motion for smoother character movement (Studio Beta only, not in live games yet). Plus 7 new codes from Volleyball Legends, Fisch and Hunty Zombie.\n\nChapters:\n0:00 Intro\n0:12 Adopt Me Holiday Pix + Reindeer Dragon\n0:30 99 Nights in the Forest Christmas\n0:48 High-Fidelity Motion (Studio Beta)\n1:03 Volleyball Legends, Fisch + Hunty Zombie Codes\n1:34 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "adopt me christmas", "reindeer dragon", "adopt me holiday pix", "99 nights in the forest christmas", "high-fidelity motion", "volleyball legends codes", "fisch codes", "hunty zombie codes", "roblox christmas"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-15_0100_Short_ReindeerDragon", "schedule_ist": "2026-12-15 01:00",
            "title": "Adopt Me Reindeer Dragon Is Here: Week 2 Pets 🦌 #roblox #shorts",
            "description": "Adopt Me Christmas week 2, Holiday Pix, is live! Ride the reindeer sleigh and photograph pets to earn Gingerbread. The Legendary Reindeer Dragon costs 150,000 Gingerbread, and there's also a Snowshoe Hare and a Pom Pom Lemming. Week 3 arrives December 18. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #adoptme #shorts"},
 "short3": {"file": "SS_2026-12-15_0300_Short_FischCodes", "schedule_ist": "2026-12-15 03:00",
            "title": "3 FREE Fisch Codes for Fischmas (1 Ends Soon) 🎣 #roblox #shorts",
            "description": "3 Fisch codes:\nMerryFischmas3 (Fischmas rewards; level 25 needed)\nCARBON (Carbon Bobber)\nSCARLET (Scarlet skin; ends December 15, 11 AM ET)\n\nRedeem them with the Codes button in the lobby.\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #fisch #shorts"},
}
