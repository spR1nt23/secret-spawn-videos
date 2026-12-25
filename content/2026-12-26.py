# Secret Spawn - 26 Dec 2026 content (Saturday)
# Panel note: hook = code or FREE in the first frame, first sentence says what you win; "comment if a code doesn't
# work" at the end of code videos; popular games; best title pattern "Roblox News Today: A, B & N New Codes".
# short1 news/freebie (Blox Fruits hourly free fruit), short2 codes (Jailbreak, RIVALS, The Forge), short3 freebie
# (Giftsplosion Unwrapping Day 2).
# Sources (checked 25 Dec 2026; sites were not fetchable from this machine, so web search snippets were used):
#  Blox Fruits: nerdschalk (update log 12/24 + Free Fruit Every Hour guide: Dec 25 12 AM ET -> Dec 26 10 PM ET) +
#    puffermeme guide (quotes the Roblox event page: 12/25 05:00 -> 12/27 03:00 UTC, same moment) + bloxodes; big tree on
#    the Christmas island (all three seas): beebom, ofzenandcomputing, bloxodes. Venom rework live Dec 24, Permanent Venom
#    3,500 Robux, Crawler form: nerdschalk + allthings.how + ofzenandcomputing. Event ends Jan 4 12 AM ET.
#    Some guides only mention Dec 25 -> told as "the event page says".
#  Jailbreak Winter Update: official Roblox event page (Dealership robbery: cut the glass or smash your car through;
#    limited Stardust vehicle; Winter Map; code winter26 = 15,000 cash) + wiki + kidspeak. Stardust 5,000,000 -> 1,250,000
#    on Day 6 (Dec 27): outputlag + jailbreakchangelogs. Robbery payout conflicting -> not said.
#  Giftsplosion: official Roblox event page "Unwrapping Day 2" (Sat Dec 26 5 PM PT = 8 PM ET, 24 h) + games.gg + joytify +
#    beebom + bloxodes: wrap one gift a day at Roblox HQ, each unwrapping day opens up to five gifts, 29 partner games.
#  Codes: winter26 (official page + robloxden + tryhardguides + wiki). FREE211 = 3 Keys (rivals wiki + rivalswiki 24 Dec +
#    gamer-guides + happygamer + techysnoop; follow a developer). FORGEMASS = 15 Rerolls (theforge.gg + robloxden +
#    gamesradar + timesaver). FORGEXMAS = 15 Rerolls + 1,000 Snow Stars (same; GamesRadar: expires Dec 26 -> long only).
#    KOSHINSAYSHI = 10 Rerolls + 10 Weapon Molds + 10 Armor Molds (theforge.gg + robloxden/wiki).
#  Not used: Texas settlement / FTC case (legal), Hide & Block and Supes codes (conflicting), RIVALS FREE212 (not out).
from palette import PAL, ACC  # noqa: F401

SHORTS = {
 "short1": {
  "title_lines": [("FREE FRUIT", "yellow"), ("EVERY HOUR", "white")], "tag": "BLOX FRUITS",
  "scenes": [
   {"type": "intro", "bg": "green", "acc": "yellow",
    "vo": "You can grab a *free* fruit every *hour* in *Blox Fruits*, but the clock is *ticking*!"},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "BLOX FRUITS", "icon": "tree", "badge": "FREE",
    "title": "GO TO THE BIG TREE",
    "vo": "Go to the *Christmas* island and find the *giant tree* in the middle. It's in *all three* seas."},
   {"type": "item", "n": 2, "bg": "navy", "acc": "green", "game": "FREE FRUIT", "icon": "fruit", "badge": "RANDOM",
    "title": "ONE FRUIT PER HOUR",
    "vo": "Claim one *random* fruit, then come *back* an hour later for *another*."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "LAST CHANCE", "icon": "moon", "badge": "10 PM ET",
    "title": "ENDS DECEMBER 26",
    "vo": "The event ends *December twenty sixth* at *ten* PM Eastern. And *no*, there is no free fruit *code*."},
   {"type": "outro", "bg": "green", "acc": "yellow", "q": [("WHAT FRUIT", "white"), ("DID YOU GET?", "yellow")],
    "vo": "What fruit did *you* get? Tell me *below*, then go claim your *next* one!"},
  ]},
 "short2": {
  "title_lines": [("15,000", "yellow"), ("FREE CASH", "white")], "tag": "3 NEW CODES",
  "scenes": [
   {"type": "intro", "bg": "navy", "acc": "yellow",
    "vo": "*Fifteen thousand* free *cash*, free *keys*, and free *rerolls*! Here are *three* new Roblox codes."},
   {"type": "item", "n": 1, "bg": "blue", "acc": "yellow", "game": "JAILBREAK", "icon": "car", "badge": "NEW",
    "title": "15,000 FREE CASH", "code": "winter26",
    "vo": "*Jailbreak*. Type *winter twenty six* at any *ATM* for *fifteen thousand* cash."},
   {"type": "item", "n": 2, "bg": "red", "acc": "green", "game": "RIVALS", "icon": "crosshair", "badge": "FREE",
    "title": "3 FREE KEYS", "code": "FREE211",
    "vo": "*Rivals*. *Free two one one* gives *three* keys, but you have to *follow* a developer first."},
   {"type": "item", "n": 3, "bg": "maroon", "acc": "orange", "game": "THE FORGE", "icon": "hammer", "badge": "NEW",
    "title": "15 FREE REROLLS", "code": "FORGEMASS",
    "vo": "And *The Forge*. *Forge mass*, all one word, gives you *fifteen* rerolls."},
   {"type": "outro", "bg": "navy", "acc": "yellow", "q": [("CODE NOT", "white"), ("WORKING? COMMENT!", "yellow")],
    "vo": "Did a code *not* work? *Comment* which one, and go grab that *free* cash!"},
  ]},
 "short3": {
  "title_lines": [("FREE ROBLOX", "white"), ("ITEMS", "yellow")], "tag": "GIFTSPLOSION",
  "scenes": [
   {"type": "intro", "bg": "purple", "acc": "yellow",
    "vo": "*Free* Roblox *avatar items* are getting *unwrapped*, and you can open up to *five*!"},
   {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "GIFTSPLOSION", "icon": "gift", "badge": "8 PM ET",
    "title": "UNWRAPPING DAY 2",
    "vo": "*Unwrapping Day two* starts *December twenty sixth* at *eight* PM Eastern."},
   {"type": "item", "n": 2, "bg": "green", "acc": "orange", "game": "HOW IT WORKS", "icon": "friends", "badge": "DAILY",
    "title": "WRAP 1 GIFT A DAY",
    "vo": "In *Giftsplosion*, you wrap *one* gift a day for another *player*, and gifts come back to *you*."},
   {"type": "item", "n": 3, "bg": "navy", "acc": "blue", "game": "BONUS ITEMS", "icon": "gamepad", "badge": "FREE",
    "title": "29 GAMES, MORE FREE ITEMS",
    "vo": "Want *more*? *Twenty nine* games have quests with their *own* free item. The *finale* is December *thirty first*."},
   {"type": "outro", "bg": "purple", "acc": "yellow", "q": [("WHAT DID", "white"), ("YOU UNWRAP?", "yellow")],
    "vo": "What did *you* unwrap? Tell me *below*, and keep *wrapping* for more *free* items!"},
  ]},
}

LONG = {
 "thumb": [("FREE FRUIT", "white"), ("+ 5 NEW CODES", "yellow")],
 "scenes": [
  {"type": "intro", "bg": "green", "acc": "yellow",
   "lines": [("FREE BLOX FRUITS", "white"), ("+ 5 NEW CODES", "yellow")], "tag": "DEC 26",
   "vo": "*Free* fruit every *hour* in *Blox Fruits*, a brand new *Jailbreak* robbery, *free* avatar items, and *five* new codes! Here's today's Roblox news. Let's go."},
  {"type": "item", "n": 1, "bg": "red", "acc": "yellow", "game": "BLOX FRUITS", "icon": "fruit", "badge": "FREE",
   "title": "FREE FRUIT EVERY HOUR",
   "bullets": ["BIG TREE ON CHRISTMAS ISLAND", "1 RANDOM FRUIT PER HOUR", "ENDS DEC 26, 10 PM ET", "VENOM REWORK IS LIVE"],
   "vo": "Number *one*. *Blox Fruits* is giving away a *free* random fruit every *hour*. Go to the *giant tree* on the Christmas island, claim it, and come back an hour *later*. The event page says it ends *December twenty sixth* at *ten* PM Eastern. The *Venom* rework is live too, with a new *Crawler* form. But *permanent* Venom now costs *thirty five hundred* Robux."},
  {"type": "item", "n": 2, "bg": "navy", "acc": "blue", "game": "JAILBREAK", "icon": "car", "badge": "NEW",
   "title": "NEW DEALERSHIP ROBBERY",
   "bullets": ["CUT THE GLASS OR SMASH IN", "LIMITED STARDUST VEHICLE", "PRICE DROPS EVERY DAY", "5M DOWN TO 1.25M ON DEC 27"],
   "vo": "Number *two*. *Jailbreak's* Winter Update is out, and you can now rob the *Dealership*. *Cut* the glass to sneak in, or *smash* your car right through it. There's also a limited vehicle called *Stardust*, and its price *drops* every day. It started at *five million* cash, and trackers say it hits *one point two five million* on *December twenty seventh*. So *waiting* saves you a lot."},
  {"type": "item", "n": 3, "bg": "violet", "acc": "green", "game": "GIFTSPLOSION", "icon": "gift", "badge": "8 PM ET",
   "title": "FREE ITEMS UNWRAP DEC 26",
   "bullets": ["UNWRAPPING DAY 2: DEC 26", "OPEN UP TO 5 GIFTS", "WRAP 1 GIFT EVERY DAY", "29 GAMES WITH FREE ITEMS"],
   "vo": "Number *three*. Roblox's *Giftsplosion* event has its second *Unwrapping Day* on *December twenty sixth* at *eight* PM Eastern. You can open up to *five* gifts, and each one has a *free* avatar item. Wrap *one* gift a day to keep them coming, and check the *twenty nine* partner games for *more* free items."},
  {"type": "item", "n": 4, "bg": "blue", "acc": "yellow", "game": "JAILBREAK + RIVALS", "icon": "crosshair", "badge": "2 CODES",
   "title": "FREE CASH + KEYS", "code": "winter26",
   "bullets": ["JAILBREAK winter26: 15,000 CASH", "RIVALS FREE211: 3 KEYS", "RIVALS: FOLLOW A DEVELOPER FIRST"],
   "vo": "Now, *codes*. Number *four*. In *Jailbreak*, type *winter twenty six* at an *ATM* for *fifteen thousand* cash. In *Rivals*, *free two one one* gives *three* keys, but *follow* a developer first."},
  {"type": "item", "n": 5, "bg": "maroon", "acc": "orange", "game": "THE FORGE", "icon": "hammer", "badge": "3 CODES",
   "title": "40 FREE REROLLS", "code": "FORGEXMAS",
   "bullets": ["FORGEXMAS: 15 REROLLS + 1,000 SNOW STARS", "FORGEMASS: 15 REROLLS", "KOSHINSAYSHI: 10 REROLLS + MOLDS"],
   "vo": "Number *five*. *The Forge* has *three* codes for *forty* rerolls. Use *Forge X mas* first, because it may expire *December twenty sixth*. Then *Forge mass* for *fifteen* more, and *Koshin says hi* for *ten* rerolls and some *molds*."},
  {"type": "list", "bg": "purple", "acc": "pink", "head": "DON'T MISS",
   "rows": [("GIFTSPLOSION DAY 2", "DEC 26, 8 PM ET"), ("BLOX FRUITS FREE FRUIT ENDS", "DEC 26, 10 PM ET"),
            ("LOWEST STARDUST PRICE", "DEC 27"), ("GIFTSPLOSION FINALE", "DEC 31")],
   "vo": "*Don't* miss these. *Giftsplosion* opens at *eight* PM Eastern on the *twenty sixth*, free *fruit* ends at *ten*, *Stardust* hits its lowest price on the *twenty seventh*, and the Giftsplosion *finale* is *December thirty first*."},
  {"type": "outro", "bg": "green", "acc": "yellow", "q": [("WHAT FRUIT", "white"), ("DID YOU GET?", "yellow")],
   "vo": "What *fruit* did you get? Comment if a code *doesn't* work, and *subscribe* to *Secret Spawn*. See you *tomorrow*."},
 ]}

CODES_DESC = ("Jailbreak: winter26 (15,000 Cash)\nRIVALS: FREE211 (3 Keys, follow a developer first)\n"
              "The Forge: FORGEXMAS (15 Rerolls + 1,000 Snow Stars, may expire December 26), FORGEMASS (15 Rerolls), "
              "KOSHINSAYSHI (10 Rerolls + 10 Weapon Molds + 10 Armor Molds)")

UPLOAD = {
 "short1": {"file": "SS_2026-12-26_1900_Short_FreeFruitHourly", "schedule_ist": "2026-12-26 19:00",
            "title": "FREE Blox Fruit Every Hour, But It Ends Soon! 🎄 #roblox #shorts",
            "description": "Blox Fruits is giving away one free random fruit every hour at the giant tree on the Christmas island (in all three seas). The event ends December 26 at 10 PM ET. There is no code for free fruit, so skip any site that promises one.\n\nTimes are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #bloxfruits #shorts"},
 "long": {"file": "SS_2026-12-26_2300_Long_FreeFruitJailbreak", "schedule_ist": "2026-12-26 23:00",
          "title": "Roblox News Today: FREE Blox Fruits, Jailbreak Robbery & 5 New Codes 🚨 #roblox",
          "description": "Today's Roblox news: Blox Fruits gives away a free random fruit every hour until December 26 at 10 PM ET, and the Venom rework is live. Jailbreak's Winter Update adds the Dealership robbery and the limited Stardust vehicle, with a price that drops every day. Giftsplosion's Unwrapping Day 2 starts December 26 at 8 PM ET with free avatar items. Plus 5 new codes for Jailbreak, RIVALS and The Forge.\n\nChapters:\n0:00 Intro\n0:10 Blox Fruits Free Fruit Every Hour\n0:32 Jailbreak Dealership Robbery\n0:55 Giftsplosion Unwrapping Day 2\n1:14 Jailbreak + RIVALS Codes\n1:27 The Forge Codes\n1:41 Don't Miss + Outro\n\nCodes in this video:\n" + CODES_DESC + "\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work. Event times are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #robloxcodes #robloxupdate",
          "tags": ["roblox", "roblox news", "roblox update", "roblox codes", "roblox studio", "secret spawn", "roblox news today", "blox fruits free fruit", "blox fruits christmas", "blox fruits venom rework", "jailbreak winter update", "jailbreak codes", "rivals codes", "the forge codes", "giftsplosion", "roblox free items"],
          "language": "English", "category": "Gaming"},
 "short2": {"file": "SS_2026-12-27_0100_Short_FreeCashCodes", "schedule_ist": "2026-12-27 01:00",
            "title": "15,000 FREE Cash in Jailbreak + 2 More New Codes 💰 #roblox #shorts",
            "description": "3 new Roblox codes:\nJailbreak: winter26 (15,000 Cash, redeem at any ATM)\nRIVALS: FREE211 (3 Keys, follow a developer first)\nThe Forge: FORGEMASS (15 Rerolls)\n\nCodes may expire at any time, so redeem them fast! Comment if a code doesn't work.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxcodes #jailbreak #rivals #shorts"},
 "short3": {"file": "SS_2026-12-27_0300_Short_GiftsplosionFreeItems", "schedule_ist": "2026-12-27 03:00",
            "title": "Open Up to 5 FREE Roblox Items on Dec 26! 🎁 #roblox #shorts",
            "description": "Roblox Giftsplosion's Unwrapping Day 2 starts December 26 at 8 PM ET. Open up to five of the gifts you received, each with a free avatar item. Wrap one gift a day at Roblox HQ, and finish quests in 29 partner games for more free items. The finale is December 31.\n\nTimes are in Eastern Time and can change.\n\nSubscribe to Secret Spawn for daily Roblox news!\n\n#roblox #robloxnews #giftsplosion #shorts"},
}
