# Secret Spawn - 8 Dec 2026 content (Tuesday)
# Sources (checked 7 Dec 2026; devforum.roblox.com and endgametools.com were not fetchable from this machine, so web
# search snippets were used):
#  In-game private servers: DevForum Announcements "Offer Private Servers Right Inside Your Game"
#    devforum.roblox.com/t/offer-private-servers-right-inside-your-game/5014427 (MarketplaceService:PromptVIPServerPurchase();
#    turn on private servers in Creator Dashboard, add a lobby button / post-round prompt; price comes from the private
#    server settings, free or monthly Robux; existing private servers still accessed outside the game) ;
#    create.roblox.com/updates ; x.com/RobloxCreators ; DevForum "Weekly Recap: November 30 - December 4, 2026"
#    devforum.roblox.com/t/weekly-recap-november-30-december-4-2026/5016804
#  Advertising Integrations revenue share moved Jan 1 2027 -> Mar 1 2027: create.roblox.com/updates changelog + Weekly
#    Recap Nov 30 - Dec 4 2026; Viewability Tracking API required by then; per qualified visit, one visit per session;
#    brand-owned experiences exempt (devforum.roblox.com/t/new-advertising-policies-standards/4527365). Rate not public.
#    (help.roblox.com terms + docs still say Jan 1 -> not updated yet)
#  Dandy's World 2026 Christmas Event: official Roblox event page roblox.com/events/629883480181965428 (Fri Dec 11 ->
#    Fri Jan 15) ; x.com/TeamBlushCrunch/status/2129274607534579924 (developer: "starts next Friday, December 11th").
#    Start hour on the listing is shown in the viewer's time zone -> no hour given.
#  Dress to Impress Winter Update: Roblox event listing Dec 12 11 AM ET -> Dec 31 11 AM ET (mobilegaminghub.com/
#    roblox-christmas-events-2026/) ; x.com/TheDTINews/status/2128182487264403563 (new Winter Set in the Dec 12 Holiday
#    Update). Other contents not announced -> not given.
#  Jailbreak 2026 Winter Update: developer page "Coming December: The 2026 Winter Update"; first new robbery in over
#    three years (mobilegaminghub.com); Dec 22 start in two listings, Dec 20 in Namu wiki -> said "later in December".
#  List: Dandy's World Christmas Dec 11, RIVALS Festive Dec 11 9 PM ET (2026-12-07.py), DTI Winter Dec 12 11 AM ET,
#    Hide & Block Christmas update ends Dec 14 (17:00 UTC = 12 PM ET; tracker) -> list uses DTI end Dec 31 instead.
#  Codes:
#    Neighbors CHRISTMAS26 (75 Credits), WINTER26 (50 Credits; Dexerto says 50 Candies -> "50 Credits" per Destructoid +
#      RobloxDen; long only): dexerto.com/roblox/roblox-neighbors-codes-3296504/ (Dec 5) ; destructoid.com/roblox-neighbors-codes/ ;
#      robloxden.com/game-codes/neighbors-1 ; supercheats.com/neighbors-codes-tips
#    Throw An Egg Into Space CHRISTMAS (5 Super Lucky Tosses), TOSSCREW (+10% Luck; long only); finish the tutorial first:
#      progameguides.com/roblox/throw-an-egg-into-space-codes/ ; khelnow.com/gaming/roblox-throw-an-egg-into-space-codes-202612 ;
#      robloxden.com/game-codes/throw-an-egg-into-space ; games.gg
#    Stand Out COOLPATCHBRO (10 Mysterious Arrows; join the Studio Umbra: Europa group): beebom.com/stand-out-codes/ (Dec 2) ;
#      khelnow.com/gaming/latest-roblox-stand-out-codes-202611 ; games.gg/roblox/guides/stand-out-codes/ ; gamesradar.com
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("PRIVATE SERVERS", "white"), ("IN GAME", "yellow")], "tag": "NEW",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "You can now buy *private servers* without *leaving* the game. Here are *three* things to *know*."},
   {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "ROBLOX", "icon": "ticket", "badge": "NEW",
    "title": "BUY RIGHT IN GAME",
    "vo": "Number *one*. Games can now show a *private server* prompt right *inside* the game."},
   {"type": "item", "n": 2, "bg": "green", "acc": "green", "game": "ROBLOX", "icon": "friends", "badge": "LOBBY",
    "title": "BUTTON IN THE LOBBY",
    "vo": "Number *two*. Devs can put it on a *lobby button*, or pop it up *after* a round."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "ROBLOX", "icon": "tag", "badge": "SAME PRICE",
    "title": "SAME PRICE AS BEFORE",
    "vo": "Number *three*. The *price* stays the *same*, free or *monthly* Robux, set by the *creator*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("DO YOU USE", "white"), ("PRIVATE SERVERS?", "yellow")],
    "vo": "Do *you* play in *private servers*? Tell me in the *comments*."},
  ]},
 "short2": {
  "title_lines": [("3 CHRISTMAS", "white"), ("ROBLOX CODES", "yellow")], "tag": "NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* festive Roblox *codes* just dropped. *Redeem* them *fast*."},
   {"type": "item", "n": 1, "bg": "green", "acc": "yellow", "game": "NEIGHBORS", "icon": "house", "badge": "NEW",
    "title": "75 FREE CREDITS", "code": "CHRISTMAS26",
    "vo": "First, *Neighbors*. Code *Christmas twenty six* gives *seventy five* credits."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "THROW AN EGG INTO SPACE", "icon": "egg", "badge": "NEW",
    "title": "5 SUPER LUCKY TOSSES", "code": "CHRISTMAS",
    "vo": "Next, *Throw an Egg into Space*. Code *Christmas* gives *five* super lucky *tosses*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "STAND OUT", "icon": "arrow", "badge": "JOIN GROUP",
    "title": "10 FREE ARROWS", "code": "COOLPATCHBRO",
    "vo": "And *Stand Out*. Join the group, then *cool patch bro* gives *ten* mysterious *arrows*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("FIRST?", "yellow")],
    "vo": "Codes can *expire* fast. Which one are you *redeeming* first?"},
  ]},
 "short3": {
  "title_lines": [("CHRISTMAS", "white"), ("UPDATES COMING", "yellow")], "tag": "COMING UP",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Three* big Roblox games are getting *Christmas* updates. Here's *when*."},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "DANDY'S WORLD", "icon": "snowflake", "badge": "DEC 11",
    "title": "CHRISTMAS EVENT",
    "vo": "Number *one*. *Dandy's World* starts its *Christmas* event on *Friday*, *December eleventh*."},
   {"type": "item", "n": 2, "bg": "violet", "acc": "pink", "game": "DRESS TO IMPRESS", "icon": "hat", "badge": "DEC 12",
    "title": "NEW WINTER SET",
    "vo": "Number *two*. *Dress to Impress* gets its *winter* update on the *twelfth*, at *eleven A M* Eastern, with a new *winter set*."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "blue", "game": "JAILBREAK", "icon": "car", "badge": "LATER IN DEC",
    "title": "NEW ROBBERY",
    "vo": "Number *three*. *Jailbreak's* winter update comes *later* this month, with its first *new robbery* in over *three years*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH ONE", "white"), ("ARE YOU PLAYING?", "yellow")],
    "vo": "Which one are *you* playing? Tell me *below*."},
  ]},
}

LONG = {
 "thumb": [("PRIVATE SERVERS", "white"), ("+ 5 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "purple", "acc": "yellow",
   "lines": [("ROBLOX NEWS", "white"), ("TODAY", "yellow")], "tag": "DEC 8",
   "vo": "Here's today's *Roblox news*. Private servers move *inside* games, an ad *deadline* gets pushed back, three *Christmas* updates are coming, and I've got *five* new *codes* from *three* games. Let's go."},
  {"type": "item", "n": 1, "bg": "navy", "acc": "blue", "game": "ROBLOX", "icon": "ticket", "badge": "NEW",
   "title": "PRIVATE SERVERS IN GAME",
   "bullets": ["BUY WITHOUT LEAVING", "LOBBY BUTTON OR AFTER A ROUND", "SAME PRICE: FREE OR MONTHLY", "JOINING OLD ONES: STILL OUTSIDE"],
   "vo": "Number *one*. Games can now sell *private servers* right *inside* the game. Creators can add a *lobby button*, or show the prompt *after* a round. The price is the *same* as before, *free* or a *monthly* Robux fee. To join a private server you *already* have, you still go *outside* the game."},
  {"type": "item", "n": 2, "bg": "green", "acc": "yellow", "game": "ROBLOX ADS", "icon": "chart", "badge": "MAR 1, 2027",
   "title": "AD DEADLINE PUSHED BACK",
   "bullets": ["WAS JAN 1, NOW MAR 1, 2027", "CHARGED PER QUALIFIED VISIT", "NEEDS VIEWABILITY TRACKING", "RATE NOT ANNOUNCED YET"],
   "vo": "Number *two*. Roblox *delayed* its cut of *in game brand deals*. It now starts *March first*, *twenty twenty seven*, not *January*. It counts *qualified visits*, so games with ads need the new *viewability tracking* by then. The *rate* isn't public *yet*."},
  {"type": "item", "n": 3, "bg": "red", "acc": "pink", "game": "CHRISTMAS UPDATES", "icon": "snowflake", "badge": "DEC 11-12",
   "title": "DANDY'S WORLD + DTI",
   "bullets": ["DANDY'S WORLD: DEC 11 TO JAN 15", "DTI WINTER: DEC 12, 11 AM ET", "NEW DTI WINTER SET", "JAILBREAK: LATER IN DECEMBER"],
   "vo": "Number *three*. *Dandy's World* starts its *Christmas* event on *December eleventh*, and it runs to *mid January*. *Dress to Impress* gets a *winter* update on the *twelfth* at *eleven A M* Eastern, with a new *winter set*. And *Jailbreak's* winter update, with a *new robbery*, lands *later* this month."},
  {"type": "item", "n": 4, "bg": "maroon", "acc": "yellow", "game": "NEIGHBORS", "icon": "house", "badge": "2 CODES",
   "title": "125 FREE CREDITS", "code": "CHRISTMAS26",
   "bullets": ["CHRISTMAS26: 75 CREDITS", "WINTER26: 50 CREDITS"],
   "vo": "Now, *codes*. Number *four*. *Neighbors* has *Christmas twenty six* for *seventy five* credits, and *winter twenty six* for *fifty*."},
  {"type": "item", "n": 5, "bg": "blue", "acc": "green", "game": "THROW AN EGG INTO SPACE", "icon": "egg", "badge": "2 CODES",
   "title": "FREE LUCKY TOSSES", "code": "CHRISTMAS",
   "bullets": ["CHRISTMAS: 5 SUPER LUCKY TOSSES", "TOSSCREW: +10% LUCK", "FINISH THE TUTORIAL FIRST"],
   "vo": "Number *five*. *Throw an Egg into Space* has *Christmas* for *five* super lucky tosses, and *toss crew* for *ten percent* more *luck*."},
  {"type": "item", "n": 6, "bg": "violet", "acc": "orange", "game": "STAND OUT", "icon": "arrow", "badge": "JOIN GROUP",
   "title": "10 FREE ARROWS", "code": "COOLPATCHBRO",
   "bullets": ["COOLPATCHBRO: 10 MYSTERIOUS ARROWS", "JOIN STUDIO UMBRA: EUROPA"],
   "vo": "And number *six*. *Stand Out* has *cool patch bro* for *ten* mysterious *arrows*. Join the *game's group* first."},
  {"type": "list", "bg": "purple", "acc": "yellow", "head": "COMING UP",
   "rows": [("DANDY'S WORLD CHRISTMAS", "DEC 11"), ("RIVALS FESTIVE STARTS", "DEC 11"),
            ("DTI WINTER UPDATE", "DEC 12"), ("DTI WINTER ENDS", "DEC 31")],
   "vo": "Coming up. *Dandy's World* Christmas and *RIVALS Festive* both start *December eleventh*. The *Dress to Impress* winter update starts the *twelfth*, and runs to *December thirty first*."},
  {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHICH UPDATE", "white"), ("ARE YOU PLAYING?", "yellow")],
   "vo": "That's *today's* news. Which *Christmas* update are you playing first? Tell me in the *comments*, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Neighbors: CHRISTMAS26 (75 Credits), WINTER26 (50 Credits)\n"
              "Throw An Egg Into Space: CHRISTMAS (5 Super Lucky Tosses), TOSSCREW (+10% Luck); finish the tutorial first\n"
              "Stand Out: COOLPATCHBRO (10 Mysterious Arrows); join the Studio Umbra: Europa group first")

UPLOAD = {
 "short1": {"file": "SS_2026-12-08_1900_Short_PrivateServers", "schedule_ist": "2026-12-08 19:00",
            "title": "You Can Buy Private Servers IN GAME Now! 🔑 #roblox #shorts",
            "description": "Roblox games can now offer private servers right inside the game. Creators can add a lobby button or a prompt after a round, and the price stays the same as the game's private server settings: free or a monthly Robux fee. Private servers you already own are still joined outside the game.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
 "long": {"file": "SS_2026-12-08_2300_Long_NewsToday", "schedule_ist": "2026-12-08 23:00",
          "title": "Roblox News Today: In-Game Private Servers, Christmas Updates & 5 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: games can now sell private servers right inside the game (same price, free or monthly Robux), Roblox moved the start of its Advertising Integrations revenue share from January 1 to March 1, 2027, and Christmas updates are coming: the Dandy's World Christmas Event starts Dec 11 (runs to Jan 15), the Dress to Impress Winter Update starts Dec 12 at 11 AM ET with a new Winter Set, and Jailbreak's 2026 Winter Update with a new robbery lands later in December. Plus 5 new codes from 3 games.\n\nChapters:\n0:00 Intro\n0:13 Private Servers Inside Games\n0:31 Ad Revenue Share Moved to March 2027\n0:47 Dandy's World, DTI + Jailbreak Christmas\n1:04 Neighbors, Throw An Egg Into Space + Stand Out Codes\n1:27 Coming Up + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "roblox private servers", "roblox ads revenue share", "dandys world christmas event", "dress to impress winter update", "jailbreak winter update", "neighbors codes", "throw an egg into space codes", "stand out codes"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-09_0100_Short_ChristmasCodes", "schedule_ist": "2026-12-09 01:00",
            "title": "3 Christmas Roblox Codes That Just Dropped! 🎄 #roblox #shorts",
            "description": "3 Roblox codes:\nNeighbors: CHRISTMAS26 (75 Credits)\nThrow An Egg Into Space: CHRISTMAS (5 Super Lucky Tosses; finish the tutorial first)\nStand Out: COOLPATCHBRO (10 Mysterious Arrows; join the Studio Umbra: Europa group first)\n\nCodes may expire at any time, so redeem them fast!\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #shorts"},
 "short3": {"file": "SS_2026-12-09_0300_Short_ChristmasUpdates", "schedule_ist": "2026-12-09 03:00",
            "title": "3 Roblox Christmas Updates Are Coming! ❄️ #roblox #shorts",
            "description": "The Dandy's World Christmas Event starts Friday, Dec 11, the Dress to Impress Winter Update starts Dec 12 at 11 AM ET with a new Winter Set, and Jailbreak's Winter Update brings its first new robbery in over three years later in December. Times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #shorts"},
}
