"""Simple flat icons with thick dark outlines, drawn at 4x then downsampled."""
from PIL import Image, ImageDraw
import math

OUT = (27, 24, 44)
S = 4  # supersample


def _canvas(n=512):
    im = Image.new('RGBA', (n * S, n * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def _fin(im, size):
    return im.resize((size, size), Image.LANCZOS)


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def B(box):
    return [v * S for v in box]


W = 14  # outline width (in 512 space)


def poly(d, pts, fill, w=W):
    d.polygon(P(pts), fill=fill)
    d.line(P(pts + [pts[0]]), fill=OUT, width=w * S, joint='curve')
    for x, y in pts:
        r = w / 2
        d.ellipse(B([x - r, y - r, x + r, y + r]), fill=OUT)


def ell(d, box, fill, w=W):
    d.ellipse(B(box), fill=fill, outline=OUT, width=w * S)


def rrect(d, box, r, fill, w=W):
    d.rounded_rectangle(B(box), radius=r * S, fill=fill, outline=OUT, width=w * S)


def swords(size):
    im, d = _canvas()
    for flip in (1, -1):
        def T(x, y):
            return (256 + flip * (x - 256), y)
        blade = [T(118, 96), T(150, 80), T(370, 300), T(352, 336), T(330, 342)]
        blade = [T(110, 70), T(150, 78), T(372, 300), T(340, 332), T(118, 110)]
        poly(d, blade, (214, 226, 240))
        d.line(P([T(130, 90), T(350, 312)]), fill=(255, 255, 255), width=6 * S)
        guard = [T(318, 352), T(388, 282), T(408, 302), T(338, 372)]
        poly(d, guard, (255, 196, 46))
        grip = [T(372, 338), T(392, 318), T(440, 366), T(420, 386)]
        poly(d, grip, (140, 78, 40))
        ell(d, [T(424, 372)[0] - 26, 372, T(424, 372)[0] + 26, 424], (255, 196, 46))
    return _fin(im, size)


def flame(size):
    im, d = _canvas()
    outer = []
    for i in range(0, 361, 6):
        a = math.radians(i)
        r = 150
        x = 256 + r * math.sin(a) * (0.95)
        y = 330 - r * math.cos(a) * 1.0
        if math.cos(a) > 0:
            y = 330 - (r + 110 * math.cos(a) ** 3) * math.cos(a)
            x = 256 + r * math.sin(a) * (1 - 0.55 * math.cos(a) ** 2)
        outer.append((x, y))
    poly(d, outer, (255, 102, 36))
    inner = []
    for i in range(0, 361, 8):
        a = math.radians(i)
        r = 82
        x = 256 + r * math.sin(a) * (1 - 0.5 * max(0, math.cos(a)) ** 2)
        y = 372 - (r + (70 * math.cos(a) ** 3 if math.cos(a) > 0 else 0)) * math.cos(a)
        inner.append((x, y))
    poly(d, inner, (255, 214, 64), w=10)
    return _fin(im, size)


def moon(size):
    im, d = _canvas()
    ell(d, [86, 86, 426, 426], (244, 232, 190))
    for (x, y, r) in [(200, 190, 34), (300, 300, 26), (190, 320, 18), (320, 170, 16)]:
        d.ellipse(B([x - r, y - r, x + r, y + r]), fill=(214, 198, 150))
    # bat-like simple wing shape
    for (x, y, r) in [(70, 90, 16), (440, 120, 12), (450, 420, 14), (60, 400, 10)]:
        st = []
        for i in range(8):
            a = math.radians(-90 + 45 * i); rr = r if i % 2 == 0 else r * 0.4
            st.append((x + rr * math.cos(a), y + rr * math.sin(a)))
        d.polygon(P(st), fill=(255, 255, 255))
    return _fin(im, size)


def binoculars(size):
    im, d = _canvas()
    rrect(d, [196, 150, 316, 260], 26, (70, 76, 110))
    for cx in (166, 346):
        rrect(d, [cx - 80, 130, cx + 80, 330], 40, (86, 94, 140))
        ell(d, [cx - 92, 270, cx + 92, 454], (60, 66, 100))
        ell(d, [cx - 62, 300, cx + 62, 424], (120, 200, 255), w=10)
        d.ellipse(B([cx - 30, 318, cx + 4, 352]), fill=(255, 255, 255))
    return _fin(im, size)


def frame(size):
    im, d = _canvas()
    rrect(d, [60, 90, 452, 422], 30, (255, 196, 46))
    rrect(d, [104, 134, 408, 378], 12, (120, 200, 255), w=10)
    poly(d, [(110, 372), (210, 250), (290, 372)], (90, 200, 120), w=8)
    poly(d, [(220, 372), (310, 280), (402, 372)], (60, 160, 100), w=8)
    ell(d, [312, 160, 370, 218], (255, 236, 120), w=8)
    # avatar silhouette
    ell(d, [226, 178, 286, 238], (255, 255, 255), w=8)
    rrect(d, [212, 244, 300, 340], 20, (255, 255, 255), w=8)
    return _fin(im, size)


def trophy(size):
    im, d = _canvas()
    for cx in (130, 382):
        ell(d, [cx - 56, 120, cx + 56, 250], (0, 0, 0, 0))
    poly(d, [(140, 90), (372, 90), (352, 250), (306, 300), (206, 300), (160, 250)], (255, 196, 46))
    rrect(d, [228, 296, 284, 360], 8, (230, 160, 30))
    rrect(d, [160, 356, 352, 420], 14, (140, 78, 40))
    d.line(P([(180, 110), (196, 230)]), fill=(255, 240, 170), width=12 * S)
    # star
    st = []
    for i in range(10):
        a = math.radians(-90 + 36 * i); r = 46 if i % 2 == 0 else 20
        st.append((256 + r * math.cos(a), 185 + r * math.sin(a)))
    poly(d, st, (255, 255, 255), w=8)
    return _fin(im, size)


def gem(size):
    im, d = _canvas()
    top = [(150, 150), (362, 150), (430, 230), (82, 230)]
    poly(d, top, (130, 230, 255))
    poly(d, [(82, 230), (430, 230), (256, 440)], (60, 170, 240))
    d.line(P([(190, 150), (160, 230), (256, 440)]), fill=OUT, width=8 * S)
    d.line(P([(322, 150), (352, 230), (256, 440)]), fill=OUT, width=8 * S)
    d.line(P([(256, 150), (256, 230)]), fill=OUT, width=8 * S)
    d.polygon(P([(170, 165), (240, 165), (215, 215), (125, 215)]), fill=(220, 248, 255))
    return _fin(im, size)


def mystery(size):
    im, d = _canvas()
    rrect(d, [96, 96, 416, 416], 40, (255, 196, 46))
    rrect(d, [126, 126, 386, 386], 24, (255, 222, 110), w=0)
    # question mark
    d.arc(B([186, 150, 326, 290]), start=180, end=420, fill=OUT, width=44 * S)
    d.rounded_rectangle(B([234, 272, 278, 320]), radius=8 * S, fill=OUT)
    d.ellipse(B([234, 336, 278, 380]), fill=OUT)
    return _fin(im, size)


def fruit(size):
    im, d = _canvas()
    ell(d, [96, 130, 416, 446], (176, 92, 236))
    for i, cx in enumerate((176, 256, 336)):
        d.arc(B([cx - 60, 150, cx + 60, 430]), start=250, end=290, fill=(120, 50, 180), width=10 * S)
    swirl = [(150, 250), (200, 220), (250, 260), (300, 220), (350, 250)]
    d.line(P(swirl), fill=(120, 50, 180), width=12 * S, joint='curve')
    swirl2 = [(150, 330), (200, 300), (250, 340), (300, 300), (350, 330)]
    d.line(P(swirl2), fill=(120, 50, 180), width=12 * S, joint='curve')
    rrect(d, [244, 80, 270, 150], 10, (110, 70, 40), w=8)
    poly(d, [(268, 110), (340, 70), (380, 100), (310, 136)], (90, 200, 110), w=8)
    d.ellipse(B([150, 180, 196, 226]), fill=(235, 200, 255))
    return _fin(im, size)


def shield(size):
    im, d = _canvas()
    pts = [(256, 70), (420, 130), (406, 290), (256, 450), (106, 290), (92, 130)]
    poly(d, pts, (79, 179, 255))
    poly(d, [(256, 110), (380, 156), (370, 280), (256, 404)], (50, 140, 230), w=0)
    d.line(P([(180, 260), (238, 318), (340, 196)]), fill=(255, 255, 255), width=34 * S, joint='curve')
    return _fin(im, size)


def tag(size):
    im, d = _canvas()
    pts = [(90, 160), (330, 160), (430, 256), (330, 352), (90, 352)]
    poly(d, pts, (255, 154, 60))
    ell(d, [326, 232, 374, 280], (255, 255, 255), w=10)
    for y in (220, 256, 292):
        d.line(P([(130, y), (280 - (0 if y == 256 else 50), y)]), fill=OUT, width=14 * S)
    return _fin(im, size)


def calendar(size, mon='NOV', day='14'):
    return None  # drawn in renderer with fonts


ICONS = dict(swords=swords, flame=flame, moon=moon, binoculars=binoculars, frame=frame, trophy=trophy,
             gem=gem, mystery=mystery, fruit=fruit, shield=shield, tag=tag)


def pyramid(size):
    im, d = _canvas()
    poly(d, [(256, 80), (440, 400), (72, 400)], (240, 196, 90))
    poly(d, [(256, 80), (440, 400), (300, 400)], (205, 160, 60), w=0)
    for y in (200, 280, 350):
        x0 = 256 - (y - 80) * 0.575; x1 = 256 + (y - 80) * 0.575
        d.line(P([(x0 + 12, y), (x1 - 12, y)]), fill=OUT, width=8 * S)
    rrect(d, [226, 330, 286, 400], 8, (60, 40, 30), w=8)
    ell(d, [380, 60, 452, 132], (255, 220, 90), w=8)
    return _fin(im, size)


def bolt(size):
    im, d = _canvas()
    poly(d, [(300, 50), (130, 290), (240, 290), (200, 460), (390, 200), (275, 200), (330, 50)], (255, 214, 40))
    d.line(P([(290, 80), (175, 260)]), fill=(255, 250, 200), width=10 * S)
    return _fin(im, size)


def scroll(size):
    im, d = _canvas()
    rrect(d, [120, 90, 392, 420], 18, (250, 238, 205))
    ell(d, [96, 66, 176, 116], (230, 205, 160), w=10)
    ell(d, [336, 394, 416, 444], (230, 205, 160), w=10)
    for i, y in enumerate((160, 205, 250, 295)):
        d.line(P([(165, y), (350 - (60 if i == 3 else 0), y)]), fill=OUT, width=12 * S)
    ell(d, [290, 300, 370, 380], (230, 50, 60), w=10)
    return _fin(im, size)


def car(size):
    im, d = _canvas()
    poly(d, [(60, 330), (80, 250), (170, 240), (220, 170), (340, 170), (400, 240), (452, 260), (452, 330)], (230, 60, 60))
    poly(d, [(235, 185), (330, 185), (375, 240), (205, 240)], (150, 220, 255), w=8)
    d.line(P([(285, 185), (285, 240)]), fill=OUT, width=8 * S)
    for cx in (150, 370):
        ell(d, [cx - 52, 290, cx + 52, 394], (50, 50, 60))
        ell(d, [cx - 22, 320, cx + 22, 364], (200, 200, 210), w=8)
    d.text((0, 0), '')
    return _fin(im, size)


def drill(size):
    im, d = _canvas()
    rrect(d, [80, 150, 330, 270], 30, (255, 196, 46))
    rrect(d, [150, 250, 240, 430], 20, (60, 60, 80))
    poly(d, [(330, 170), (400, 190), (400, 230), (330, 250)], (160, 160, 175))
    poly(d, [(400, 195), (470, 210), (400, 225)], (200, 200, 215), w=8)
    for x in (110, 150):
        d.line(P([(x, 180), (x, 240)]), fill=OUT, width=8 * S)
    return _fin(im, size)


def bucket(size):
    im, d = _canvas()
    poly(d, [(110, 170), (402, 170), (370, 430), (142, 430)], (79, 179, 255))
    ell(d, [104, 140, 408, 200], (60, 140, 230))
    poly(d, [(150, 175), (210, 175), (205, 300), (175, 330), (150, 300)], (255, 90, 160), w=8)
    d.arc(B([130, 40, 382, 250]), start=200, end=340, fill=OUT, width=14 * S)
    return _fin(im, size)


def pause(size):
    im, d = _canvas()
    ell(d, [66, 66, 446, 446], (230, 70, 90))
    rrect(d, [180, 160, 236, 352], 12, (255, 255, 255), w=8)
    rrect(d, [276, 160, 332, 352], 12, (255, 255, 255), w=8)
    return _fin(im, size)


def fish(size):
    im, d = _canvas()
    ell(d, [90, 160, 370, 352], (255, 170, 60))
    poly(d, [(350, 256), (452, 170), (452, 342)], (255, 130, 40))
    poly(d, [(200, 165), (250, 110), (290, 170)], (255, 130, 40), w=10)
    ell(d, [140, 220, 184, 264], (255, 255, 255), w=8)
    d.ellipse(B([156, 234, 176, 254]), fill=OUT)
    d.arc(B([200, 190, 300, 320]), start=300, end=60, fill=OUT, width=8 * S)
    return _fin(im, size)


def hammer(size):
    im, d = _canvas()
    poly(d, [(250, 210), (290, 190), (420, 440), (380, 460)], (140, 78, 40))
    poly(d, [(120, 160), (300, 70), (350, 170), (170, 260)], (170, 175, 190))
    poly(d, [(300, 70), (330, 55), (380, 155), (350, 170)], (130, 135, 150), w=10)
    return _fin(im, size)


def ball(size):
    im, d = _canvas()
    ell(d, [70, 70, 442, 442], (255, 255, 255))
    pent = []
    for i in range(5):
        a = math.radians(-90 + 72 * i)
        pent.append((256 + 62 * math.cos(a), 256 + 62 * math.sin(a)))
    d.polygon(P(pent), fill=OUT)
    for i in range(5):
        a = math.radians(-90 + 72 * i)
        x0, y0 = 256 + 62 * math.cos(a), 256 + 62 * math.sin(a)
        x1, y1 = 256 + 160 * math.cos(a), 256 + 160 * math.sin(a)
        d.line(P([(x0, y0), (x1, y1)]), fill=OUT, width=10 * S)
        r = 34
        d.ellipse(B([x1 - r, y1 - r, x1 + r, y1 + r]), fill=OUT)
    return _fin(im, size)


ICONS.update(pyramid=pyramid, bolt=bolt, scroll=scroll, car=car, drill=drill, bucket=bucket,
             pause=pause, fish=fish, hammer=hammer, ball=ball)


def camera(size):
    im, d = _canvas()
    rrect(d, [70, 150, 442, 400], 40, (90, 96, 140))
    rrect(d, [180, 110, 300, 170], 16, (70, 76, 110))
    ell(d, [176, 190, 336, 350], (40, 44, 70))
    ell(d, [206, 220, 306, 320], (120, 200, 255), w=10)
    d.ellipse(B([226, 236, 256, 266]), fill=(255, 255, 255))
    rrect(d, [360, 180, 410, 215], 8, (255, 210, 63), w=8)
    return _fin(im, size)


def gamepad(size):
    im, d = _canvas()
    poly(d, [(110, 180), (402, 180), (452, 330), (420, 380), (360, 370), (320, 310), (192, 310), (152, 370), (92, 380), (60, 330)], (120, 90, 220))
    rrect(d, [130, 236, 210, 260], 6, (255, 255, 255), w=0)
    rrect(d, [158, 208, 182, 288], 6, (255, 255, 255), w=0)
    for (x, y, c) in [(350, 225, (91, 227, 125)), (390, 255, (255, 90, 110)), (350, 285, (79, 179, 255)), (310, 255, (255, 210, 63))]:
        ell(d, [x - 18, y - 18, x + 18, y + 18], c, w=6)
    return _fin(im, size)


def phone(size):
    im, d = _canvas()
    rrect(d, [150, 60, 362, 452], 36, (50, 54, 80))
    rrect(d, [172, 100, 340, 400], 12, (91, 227, 125), w=8)
    for i, h in enumerate((60, 110, 170, 230)):
        x = 196 + i * 36
        d.rectangle(B([x, 380 - h, x + 24, 380]), fill=OUT)
    rrect(d, [226, 418, 286, 430], 6, (200, 200, 210), w=0)
    return _fin(im, size)


def taco(size):
    im, d = _canvas()
    d.pieslice(B([60, 140, 452, 520]), start=180, end=360, fill=(255, 196, 70), outline=OUT, width=W * S)
    for i, (x, c) in enumerate([(130, (91, 200, 90)), (200, (230, 60, 60)), (270, (91, 200, 90)), (340, (230, 60, 60))]):
        ell(d, [x - 36, 170, x + 36, 240], c, w=8)
    d.pieslice(B([96, 176, 416, 520]), start=180, end=360, fill=(255, 214, 110), outline=OUT, width=10 * S)
    d.line(P([(60, 330), (452, 330)]), fill=OUT, width=W * S)
    return _fin(im, size)


def cake(size):
    im, d = _canvas()
    rrect(d, [90, 260, 422, 420], 20, (255, 160, 200))
    rrect(d, [130, 180, 382, 270], 18, (255, 220, 235))
    d.line(P([(100, 330), (412, 330)]), fill=(255, 255, 255), width=14 * S)
    for x in (190, 256, 322):
        rrect(d, [x - 10, 110, x + 10, 185], 4, (120, 200, 255), w=6)
        poly(d, [(x, 70), (x + 14, 100), (x, 112), (x - 14, 100)], (255, 196, 46), w=6)
    return _fin(im, size)


def top(size):
    im, d = _canvas()
    poly(d, [(256, 450), (90, 260), (130, 200), (382, 200), (422, 260)], (79, 179, 255))
    poly(d, [(130, 200), (382, 200), (340, 150), (172, 150)], (255, 90, 110))
    rrect(d, [236, 70, 276, 160], 10, (255, 210, 63), w=10)
    for a in (0, 1):
        d.arc(B([40 + a * 30, 300, 180 + a * 30, 420]), start=200, end=300, fill=(255, 255, 255), width=8 * S)
    return _fin(im, size)


def soap(size):
    im, d = _canvas()
    rrect(d, [80, 230, 400, 400], 50, (190, 140, 255))
    d.line(P([(130, 280), (230, 280)]), fill=(240, 220, 255), width=14 * S)
    for (x, y, r) in [(330, 160, 50), (420, 100, 34), (220, 120, 30), (450, 210, 22)]:
        ell(d, [x - r, y - r, x + r, y + r], (210, 240, 255), w=8)
        d.ellipse(B([x - r * 0.5, y - r * 0.6, x - r * 0.1, y - r * 0.2]), fill=(255, 255, 255))
    return _fin(im, size)


ICONS.update(camera=camera, gamepad=gamepad, phone=phone, taco=taco, cake=cake, top=top, soap=soap)


def egg(size):
    im, d = _canvas()
    # egg shape: ellipse body with narrower top
    ell(d, [126, 60, 386, 456], (240, 236, 250))
    # storm stripe + spots
    poly(d, [(150, 250), (230, 220), (280, 270), (362, 236), (372, 300), (284, 330), (232, 286), (140, 316)],
         (120, 170, 255), w=10)
    for (x, y, r) in [(210, 150, 18), (300, 130, 14), (250, 390, 20), (330, 380, 14)]:
        ell(d, [x - r, y - r, x + r, y + r], (180, 200, 255), w=8)
    d.ellipse(B([170, 100, 210, 170]), fill=(255, 255, 255))
    return _fin(im, size)


def hat(size):
    im, d = _canvas()
    # baseball cap: dome + brim + button
    d.pieslice(B([110, 120, 400, 410]), 180, 360, fill=(230, 60, 70), outline=OUT, width=W * S)
    d.line(P([(110, 265), (400, 265)]), fill=OUT, width=W * S)
    poly(d, [(250, 265), (470, 265), (470, 300), (250, 300)], (200, 40, 55))
    d.line(P([(255, 140), (255, 262)]), fill=OUT, width=8 * S)
    ell(d, [238, 104, 272, 138], (200, 40, 55), w=8)
    d.arc(B([150, 150, 250, 300]), start=200, end=260, fill=(255, 140, 150), width=12 * S)
    return _fin(im, size)


ICONS.update(egg=egg, hat=hat)


def dice(size):
    im, d = _canvas()
    # tilted die: front face + top + side, white pips
    poly(d, [(110, 190), (330, 190), (330, 440), (110, 440)], (230, 60, 90))
    poly(d, [(110, 190), (200, 90), (420, 90), (330, 190)], (255, 120, 140))
    poly(d, [(330, 190), (420, 90), (420, 340), (330, 440)], (170, 30, 60))
    for (x, y) in [(165, 245), (220, 315), (275, 385), (165, 385), (275, 245)]:
        ell(d, [x - 22, y - 22, x + 22, y + 22], (255, 255, 255), w=6)
    ell(d, [244, 122, 286, 156], (255, 255, 255), w=6)
    for (x, y) in [(360, 170), (390, 300)]:
        ell(d, [x - 16, y - 16, x + 16, y + 16], (255, 255, 255), w=6)
    return _fin(im, size)


def card(size):
    im, d = _canvas()
    # payment-style card with chip and stripe (generic, no brand)
    rrect(d, [60, 130, 452, 382], 34, (70, 200, 140))
    d.rectangle(B([67, 180, 445, 222]), fill=OUT)
    rrect(d, [100, 250, 170, 300], 10, (255, 210, 63), w=8)
    for i, x in enumerate([200, 250, 300]):
        d.rounded_rectangle(B([x, 320, x + 40, 338]), radius=6 * S, fill=(220, 255, 235))
    for r in (20, 40, 60):
        d.arc(B([330 - r, 275 - r, 330 + r, 275 + r]), start=-50, end=50, fill=OUT, width=9 * S)
    return _fin(im, size)


def arrow(size):
    im, d = _canvas()
    # golden arrow pointing up-right with fletching
    poly(d, [(120, 420), (330, 210), (350, 230), (140, 440)], (255, 210, 63))
    poly(d, [(290, 180), (440, 70), (380, 270)], (255, 154, 60))
    poly(d, [(80, 400), (130, 360), (150, 400), (110, 450)], (197, 139, 255))
    poly(d, [(110, 450), (150, 400), (190, 420), (140, 470)], (150, 90, 230))
    return _fin(im, size)


def train(size):
    im, d = _canvas()
    # front of a train car: body, window, lights, wheels
    rrect(d, [120, 90, 392, 390], 40, (79, 179, 255))
    rrect(d, [160, 130, 352, 250], 20, (220, 245, 255), w=10)
    ell(d, [160, 290, 210, 340], (255, 210, 63), w=8)
    ell(d, [302, 290, 352, 340], (255, 210, 63), w=8)
    d.line(P([(150, 430), (110, 470)]), fill=OUT, width=W * S)
    d.line(P([(362, 430), (402, 470)]), fill=OUT, width=W * S)
    rrect(d, [150, 380, 362, 430], 14, (60, 80, 140))
    return _fin(im, size)


ICONS.update(dice=dice, card=card, arrow=arrow, train=train)


def flask(size):
    im, d = _canvas()
    # lab flask: neck + cone body + glowing liquid + bubbles
    poly(d, [(210, 70), (302, 70), (302, 200), (420, 430), (92, 430), (210, 200)], (225, 240, 255))
    poly(d, [(160, 300), (352, 300), (420, 430), (92, 430)], (120, 230, 150), w=10)
    rrect(d, [190, 50, 322, 90], 14, (180, 190, 220), w=10)
    for (x, y, r) in [(220, 360, 18), (290, 390, 12), (260, 240, 14), (240, 160, 10)]:
        ell(d, [x - r, y - r, x + r, y + r], (220, 255, 230), w=7)
    return _fin(im, size)


def globe(size):
    im, d = _canvas()
    # world globe with grid lines and a map pin
    ell(d, [70, 90, 410, 430], (79, 179, 255))
    d.ellipse(B([170, 90, 310, 430]), outline=OUT, width=9 * S)
    d.line(P([(240, 90), (240, 430)]), fill=OUT, width=9 * S)
    for y in (180, 260, 340):
        d.line(P([(84 if y != 260 else 70, y), (396 if y != 260 else 410, y)]), fill=OUT, width=9 * S)
    # pin
    d.pieslice(B([330, 40, 470, 180]), 180, 360, fill=(230, 60, 70), outline=OUT, width=W * S)
    poly(d, [(330, 110), (470, 110), (400, 250)], (230, 60, 70))
    ell(d, [378, 78, 422, 122], (255, 255, 255), w=8)
    return _fin(im, size)


def drumstick(size):
    im, d = _canvas()
    # cartoon roast drumstick (Thanksgiving)
    ell(d, [90, 80, 360, 330], (200, 120, 60))
    d.arc(B([130, 120, 300, 290]), start=200, end=260, fill=(240, 170, 100), width=16 * S)
    poly(d, [(290, 270), (330, 240), (420, 340), (380, 380)], (245, 240, 230))
    ell(d, [380, 320, 450, 390], (245, 240, 230))
    ell(d, [350, 360, 420, 430], (245, 240, 230))
    return _fin(im, size)


ICONS.update(flask=flask, globe=globe, drumstick=drumstick)

def brush(size):
    im, d = _canvas()
    # paintbrush with a paint splat (pet paints)
    ell(d, [250, 300, 460, 470], (255, 90, 160))
    ell(d, [400, 250, 450, 300], (255, 90, 160), w=10)
    poly(d, [(70, 110), (120, 60), (300, 240), (250, 290)], (200, 140, 80))
    poly(d, [(250, 290), (300, 240), (340, 280), (290, 330)], (200, 205, 220))
    poly(d, [(290, 330), (340, 280), (400, 330), (390, 400), (340, 390)], (255, 196, 46))
    return _fin(im, size)


def sparkles(size):
    im, d = _canvas()
    # three 4-point sparkles (UI particles)
    def star(cx, cy, r, col):
        k = r * 0.28
        poly(d, [(cx, cy - r), (cx + k, cy - k), (cx + r, cy), (cx + k, cy + k),
                 (cx, cy + r), (cx - k, cy + k), (cx - r, cy), (cx - k, cy - k)], col)
    star(220, 280, 170, (255, 214, 64))
    star(400, 130, 80, (120, 220, 255))
    star(400, 400, 60, (255, 120, 200))
    return _fin(im, size)


ICONS.update(brush=brush, sparkles=sparkles)


def basketball(size):
    im, d = _canvas()
    # orange basketball with seams
    ell(d, [70, 70, 442, 442], (245, 130, 40))
    d.line(P([(256, 76), (256, 436)]), fill=OUT, width=10 * S)
    d.line(P([(76, 256), (436, 256)]), fill=OUT, width=10 * S)
    d.arc(B([-60, 110, 190, 402]), start=-60, end=60, fill=OUT, width=10 * S)
    d.arc(B([322, 110, 572, 402]), start=120, end=240, fill=OUT, width=10 * S)
    return _fin(im, size)


def sandwich(size):
    im, d = _canvas()
    # stacked sandwich: bread, lettuce, tomato, turkey, bread
    rrect(d, [80, 330, 432, 400], 30, (235, 180, 95))
    rrect(d, [90, 290, 422, 340], 20, (230, 205, 170), w=10)
    rrect(d, [100, 255, 412, 300], 20, (230, 60, 60), w=10)
    poly(d, [(80, 240), (130, 215), (180, 245), (230, 215), (280, 245), (330, 215), (380, 245), (432, 220),
             (432, 270), (80, 270)], (91, 200, 90), w=10)
    d.pieslice(B([80, 90, 432, 330]), start=180, end=360, fill=(245, 196, 110), outline=OUT, width=W * S)
    d.line(P([(80, 210), (432, 210)]), fill=OUT, width=W * S)
    for x, y in [(190, 150), (256, 130), (320, 155)]:
        d.ellipse(B([x - 9, y - 6, x + 9, y + 6]), fill=(255, 240, 200))
    return _fin(im, size)


ICONS.update(basketball=basketball, sandwich=sandwich)


def paw(size):
    im, d = _canvas()
    # paw print (cat cards)
    ell(d, [140, 250, 372, 450], (255, 170, 190))
    ell(d, [70, 160, 160, 270], (255, 170, 190))
    ell(d, [165, 70, 255, 190], (255, 170, 190))
    ell(d, [257, 70, 347, 190], (255, 170, 190))
    ell(d, [352, 160, 442, 270], (255, 170, 190))
    return _fin(im, size)


def chart(size):
    im, d = _canvas()
    # rising bar chart with an arrow (trending games)
    rrect(d, [70, 330, 160, 450], 12, (120, 200, 255))
    rrect(d, [200, 250, 290, 450], 12, (91, 200, 90))
    rrect(d, [330, 160, 420, 450], 12, (255, 196, 46))
    d.line(P([(70, 250), (200, 170), (290, 190), (400, 70)]), fill=OUT, width=34 * S, joint='curve')
    d.line(P([(70, 250), (200, 170), (290, 190), (400, 70)]), fill=(240, 70, 80), width=16 * S, joint='curve')
    poly(d, [(340, 60), (440, 40), (420, 140)], (240, 70, 80), w=10)
    return _fin(im, size)


ICONS.update(paw=paw, chart=chart)


def blocks(size):
    im, d = _canvas()
    # stacked toy bricks forming a tower (community build event)
    cols = [(240, 70, 80), (255, 196, 46), (91, 200, 90), (120, 200, 255), (190, 120, 255)]
    rows = [(70, 360, 442, 450), (110, 270, 402, 360), (150, 180, 362, 270), (190, 90, 322, 180)]
    for i, (x0, y0, x1, y1) in enumerate(rows):
        rrect(d, [x0, y0, x1, y1], 12, cols[i % len(cols)])
        n = max(1, int((x1 - x0) // 90))
        step = (x1 - x0) / n
        for k in range(n):
            cx = x0 + step * (k + 0.5)
            rrect(d, [cx - 22, y0 - 26, cx + 22, y0 + 4], 6, cols[(i + 1) % len(cols)], w=10)
    rrect(d, [226, 40, 286, 92], 10, cols[4], w=10)
    return _fin(im, size)


def house(size):
    im, d = _canvas()
    # gingerbread house with icing roof
    rrect(d, [100, 230, 412, 450], 14, (190, 120, 60))
    poly(d, [(256, 60), (450, 250), (62, 250)], (245, 245, 250))
    poly(d, [(256, 100), (400, 240), (112, 240)], (170, 100, 50), w=10)
    rrect(d, [216, 330, 296, 450], 30, (240, 70, 80), w=10)
    rrect(d, [130, 280, 200, 340], 8, (255, 220, 120), w=10)
    rrect(d, [312, 280, 382, 340], 8, (255, 220, 120), w=10)
    for x, c in [(150, (91, 200, 90)), (256, (240, 70, 80)), (362, (120, 200, 255))]:
        ell(d, [x - 18, 380 if x != 256 else 160, x + 18, (416 if x != 256 else 196)], c, w=8)
    return _fin(im, size)


ICONS.update(blocks=blocks, house=house)


def gift(size):
    im, d = _canvas()
    # wrapped present with ribbon (advent calendar / holiday rewards)
    rrect(d, [80, 220, 432, 450], 16, (240, 70, 80))
    rrect(d, [60, 160, 452, 240], 16, (250, 95, 105))
    rrect(d, [226, 160, 286, 450], 6, (255, 210, 70), w=10)
    ell(d, [150, 70, 256, 170], (255, 210, 70), w=12)
    ell(d, [256, 70, 362, 170], (255, 210, 70), w=12)
    ell(d, [230, 130, 282, 182], (255, 190, 40), w=10)
    return _fin(im, size)


def snowflake(size):
    im, d = _canvas()
    # six-armed snowflake (winter events)
    c = 256
    for k in range(6):
        a = math.pi / 3 * k
        ex, ey = c + 200 * math.cos(a), c + 200 * math.sin(a)
        d.line(P([(c, c), (ex, ey)]), fill=OUT, width=44 * S)
        d.line(P([(c, c), (ex, ey)]), fill=(170, 225, 255), width=22 * S)
        for t, ln in [(0.62, 70)]:
            mx, my = c + 200 * t * math.cos(a), c + 200 * t * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.pi / 4
                fx, fy = mx + ln * math.cos(b), my + ln * math.sin(b)
                d.line(P([(mx, my), (fx, fy)]), fill=OUT, width=34 * S)
                d.line(P([(mx, my), (fx, fy)]), fill=(170, 225, 255), width=14 * S)
    ell(d, [206, 206, 306, 306], (235, 248, 255), w=12)
    return _fin(im, size)


def racket(size):
    im, d = _canvas()
    # paddle racket with ball (racket sports games)
    poly(d, [(200, 270), (260, 330), (170, 480), (110, 420)], (150, 95, 60))
    ell(d, [170, 60, 440, 330], (240, 70, 80))
    ell(d, [215, 105, 395, 285], (250, 110, 115), w=8)
    ell(d, [60, 90, 150, 180], (255, 230, 90), w=12)
    return _fin(im, size)


def friends(size):
    im, d = _canvas()
    # two simple round-head figures side by side (friends / social features)
    rrect(d, [60, 300, 260, 470], 90, (120, 200, 255))
    ell(d, [100, 140, 220, 260], (255, 220, 170))
    rrect(d, [252, 280, 452, 470], 90, (255, 196, 46))
    ell(d, [292, 110, 412, 230], (255, 220, 170))
    return _fin(im, size)


ICONS.update(gift=gift, snowflake=snowflake, racket=racket, friends=friends)


def music(size):
    im, d = _canvas()
    # double music note (concerts / music events)
    rrect(d, [180, 70, 430, 140], 10, (180, 120, 255))
    rrect(d, [180, 70, 228, 380], 8, (180, 120, 255))
    rrect(d, [382, 70, 430, 330], 8, (180, 120, 255))
    ell(d, [70, 320, 230, 450], (255, 110, 170))
    ell(d, [272, 270, 432, 400], (255, 110, 170))
    return _fin(im, size)


def ticket(size):
    im, d = _canvas()
    # event ticket with punched notches and a star (concert passes)
    poly(d, [(50, 150), (462, 150), (462, 220), (430, 256), (462, 292), (462, 362),
             (50, 362), (50, 292), (82, 256), (50, 220)], (255, 196, 46))
    d.line(P([(330, 170), (330, 342)]), fill=OUT, width=10 * S)
    cx, cy, R, r = 200, 256, 70, 30
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rad = R if k % 2 == 0 else r
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    poly(d, pts, (255, 110, 90), w=10)
    return _fin(im, size)


def temple(size):
    im, d = _canvas()
    # stepped temple with a dark eclipse disc above (dungeons)
    ell(d, [186, 30, 326, 170], (255, 210, 70))
    ell(d, [214, 40, 336, 162], (60, 40, 90), w=8)
    rrect(d, [60, 390, 452, 470], 8, (150, 140, 170))
    rrect(d, [110, 310, 402, 395], 8, (175, 165, 195))
    rrect(d, [160, 230, 352, 315], 8, (200, 190, 220))
    rrect(d, [220, 400, 292, 470], 30, (40, 30, 60), w=10)
    return _fin(im, size)


ICONS.update(music=music, ticket=ticket, temple=temple)


def tree(size):
    im, d = _canvas()
    # stacked triangle pine tree with a star and baubles (Christmas events / tree lots)
    rrect(d, [220, 400, 292, 480], 8, (150, 95, 60))
    poly(d, [(256, 230), (440, 420), (72, 420)], (40, 160, 90))
    poly(d, [(256, 150), (400, 310), (112, 310)], (55, 180, 100))
    poly(d, [(256, 80), (350, 210), (162, 210)], (70, 200, 115))
    cx, cy, R, r = 256, 70, 52, 22
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rad = R if k % 2 == 0 else r
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    poly(d, pts, (255, 210, 70), w=10)
    for bx, by, col in [(200, 280, (240, 70, 80)), (310, 360, (120, 200, 255)), (180, 385, (255, 196, 46)),
                        (300, 250, (255, 110, 170))]:
        ell(d, [bx - 22, by - 22, bx + 22, by + 22], col, w=8)
    return _fin(im, size)


def browser(size):
    im, d = _canvas()
    # browser window with tab bar, address bar and a play button (play in browser)
    rrect(d, [40, 80, 472, 440], 30, (235, 240, 250))
    rrect(d, [40, 80, 472, 170], 30, (120, 200, 255))
    for x in (90, 135, 180):
        ell(d, [x - 16, 109, x + 16, 141], (255, 255, 255), w=8)
    rrect(d, [220, 105, 440, 145], 18, (255, 255, 255), w=8)
    ell(d, [176, 210, 336, 370], (91, 227, 125))
    poly(d, [(232, 250), (232, 330), (298, 290)], (255, 255, 255), w=10)
    return _fin(im, size)


ICONS.update(tree=tree, browser=browser)


def wallet(size):
    im, d = _canvas()
    # leather wallet with a cash bill sticking out and a clasp (creator payouts / Roblox Wallet)
    rrect(d, [120, 90, 400, 250], 14, (120, 220, 140), w=12)
    ell(d, [225, 135, 295, 205], (90, 190, 110), w=10)
    rrect(d, [50, 170, 462, 440], 34, (150, 95, 60))
    rrect(d, [50, 170, 462, 240], 34, (180, 120, 80))
    rrect(d, [330, 270, 470, 350], 26, (120, 75, 45))
    ell(d, [370, 290, 410, 330], (255, 210, 70), w=8)
    return _fin(im, size)


def crosshair(size):
    im, d = _canvas()
    # scope crosshair (sniper / shooting games)
    ell(d, [56, 56, 456, 456], (240, 70, 80))
    ell(d, [116, 116, 396, 396], (255, 255, 255), w=12)
    ell(d, [206, 206, 306, 306], (240, 70, 80), w=12)
    for a, b in [((256, 20), (256, 150)), ((256, 362), (256, 492)), ((20, 256), (150, 256)), ((362, 256), (492, 256))]:
        d.line(P([a, b]), fill=OUT, width=30 * S)
    return _fin(im, size)


ICONS.update(wallet=wallet, crosshair=crosshair)


def mountain(size):
    im, d = _canvas()
    # two snowy peaks over rolling hills (terrain tools)
    poly(d, [(40, 430), (200, 140), (360, 430)], (120, 130, 160))
    poly(d, [(200, 140), (250, 230), (220, 215), (195, 245), (165, 215), (150, 230)], (255, 255, 255), w=10)
    poly(d, [(200, 430), (340, 200), (480, 430)], (95, 105, 140))
    poly(d, [(340, 200), (382, 270), (355, 258), (335, 282), (312, 260), (300, 268)], (255, 255, 255), w=10)
    d.pieslice(B([10, 360, 300, 520]), 180, 360, fill=(70, 190, 100), outline=OUT, width=W * S)
    d.pieslice(B([220, 380, 510, 520]), 180, 360, fill=(90, 210, 115), outline=OUT, width=W * S)
    d.rectangle(B([0, 450, 512, 512]), fill=(0, 0, 0, 0))
    return _fin(im, size)


def gear(size):
    im, d = _canvas()
    # cog wheel with a bouncing ball (physics / engine)
    cx, cy = 256, 256
    pts = []
    for k in range(8):
        base = k * math.pi / 4
        for da, rad in ((-0.22, 150), (-0.13, 205), (0.13, 205), (0.22, 150)):
            a = base + da
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    poly(d, pts, (255, 196, 46))
    ell(d, [cx - 95, cy - 95, cx + 95, cy + 95], (120, 200, 255))
    ell(d, [cx - 40, cy - 40, cx + 40, cy + 40], (240, 70, 80), w=10)
    return _fin(im, size)


ICONS.update(mountain=mountain, gear=gear)


def cloud(size):
    im, d = _canvas()
    # puffy cloud with a play button and stream arrows down to a phone (cloud gaming / Cloud Play)
    rrect(d, [180, 330, 332, 492], 22, (60, 60, 80))
    rrect(d, [196, 350, 316, 460], 10, (120, 200, 255), w=8)
    ell(d, [60, 150, 220, 300], (235, 240, 250))
    ell(d, [292, 150, 452, 300], (235, 240, 250))
    ell(d, [150, 60, 362, 272], (235, 240, 250))
    rrect(d, [100, 200, 412, 300], 50, (235, 240, 250))
    d.rectangle(B([110, 200, 402, 286]), fill=(235, 240, 250))
    ell(d, [206, 120, 306, 220], (240, 70, 80), w=10)
    poly(d, [(242, 145), (242, 195), (282, 170)], (255, 255, 255), w=8)
    for x in (226, 286):
        poly(d, [(x - 24, 292), (x + 24, 292), (x, 326)], (255, 196, 46), w=8)
    return _fin(im, size)


ICONS.update(cloud=cloud)


def firework(size):
    im, d = _canvas()
    # rocket trail + colourful burst (New Year events)
    cols = [(255, 214, 70), (255, 105, 160), (120, 200, 255), (110, 225, 130)]
    cx, cy = 256, 200
    d.line(P([(256, 490), (256, 250)]), fill=OUT, width=30 * S)
    d.line(P([(256, 484), (256, 250)]), fill=(255, 150, 60), width=12 * S)
    for k in range(12):
        a = math.pi / 6 * k
        x0, y0 = cx + 62 * math.cos(a), cy + 62 * math.sin(a)
        x1, y1 = cx + 142 * math.cos(a), cy + 142 * math.sin(a)
        d.line(P([(x0, y0), (x1, y1)]), fill=OUT, width=34 * S)
        d.line(P([(x0, y0), (x1, y1)]), fill=cols[k % 4], width=16 * S)
        ell(d, [x1 - 24, y1 - 24, x1 + 24, y1 + 24], cols[k % 4], w=9)
    ell(d, [cx - 44, cy - 44, cx + 44, cy + 44], (255, 255, 255), w=12)
    return _fin(im, size)


def snowman(size):
    im, d = _canvas()
    # three-ball snowman with top hat and scarf
    d.line(P([(150, 270), (60, 200)]), fill=OUT, width=16 * S)
    d.line(P([(362, 270), (452, 200)]), fill=OUT, width=16 * S)
    ell(d, [126, 290, 386, 500], (240, 247, 255))
    ell(d, [160, 190, 352, 360], (240, 247, 255))
    ell(d, [186, 84, 326, 224], (240, 247, 255))
    rrect(d, [180, 200, 332, 236], 14, (240, 70, 80), w=10)
    rrect(d, [288, 220, 322, 300], 8, (240, 70, 80), w=10)
    rrect(d, [206, 12, 306, 100], 8, (70, 75, 110), w=12)
    rrect(d, [166, 84, 346, 110], 8, (70, 75, 110), w=10)
    for x in (232, 280):
        d.ellipse(B([x - 9, 132, x + 9, 150]), fill=OUT)
    poly(d, [(252, 156), (320, 172), (252, 182)], (255, 150, 60), w=8)
    for y in (272, 320, 380, 430):
        d.ellipse(B([245, y - 11, 267, y + 11]), fill=OUT)
    return _fin(im, size)


ICONS.update(firework=firework, snowman=snowman)


def volleyball(size):
    im, d = _canvas()
    # three-panel volleyball: curved seams from the centre, coloured panels
    ell(d, [70, 70, 442, 442], (255, 255, 255))
    base = Image.new('RGBA', im.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(base)
    cols = [(255, 214, 64), (80, 178, 255), (255, 255, 255)]
    def seam(a0, off):  # spiral from the centre to the rim
        return [(256 + r * math.cos(a0 + r / 186 * 0.95 + off * r / 186), 256 + r * math.sin(a0 + r / 186 * 0.95 + off * r / 186))
                for r in range(0, 183, 6)]
    third = 2 * math.pi / 3
    for i in range(3):
        a, b = seam(i * third, 0), seam((i + 1) * third, 0)
        e0, e1 = i * third + 0.95, (i + 1) * third + 0.95
        rim = [(256 + 182 * math.cos(e0 + (e1 - e0) * k / 30), 256 + 182 * math.sin(e0 + (e1 - e0) * k / 30)) for k in range(31)]
        bd.polygon(P(a + rim + b[::-1]), fill=cols[i])
    im.alpha_composite(base); d = ImageDraw.Draw(im)
    for i in range(3):
        for off in (0, 0.62, 1.28):
            pts = seam(i * third, off)
            d.line(P(pts if off == 0 else pts[8:]), fill=OUT, width=10 * S, joint='curve')
    d.ellipse(B([70, 70, 442, 442]), outline=OUT, width=14 * S)
    return _fin(im, size)


def motorbike(size):
    im, d = _canvas()
    for x in (120, 392):
        ell(d, [x - 78, 262, x + 78, 418], (60, 62, 84))
        ell(d, [x - 32, 308, x + 32, 372], (200, 205, 225), w=10)
    d.line(P([(392, 340), (330, 150)]), fill=OUT, width=30 * S)
    d.line(P([(392, 340), (330, 150)]), fill=(200, 205, 225), width=14 * S)
    d.line(P([(335, 160), (278, 132)]), fill=OUT, width=24 * S)
    poly(d, [(120, 340), (190, 235), (330, 235), (290, 350)], (110, 115, 145))
    poly(d, [(205, 178), (330, 160), (356, 232), (300, 268), (190, 262)], (240, 60, 70))
    poly(d, [(60, 190), (205, 200), (225, 246), (110, 250)], (40, 36, 60))
    ell(d, [338, 150, 400, 212], (255, 226, 100), w=10)
    return _fin(im, size)


ICONS.update(volleyball=volleyball, motorbike=motorbike)


def halo(size):
    im, d = _canvas()
    # floating crown halo with firework sparks
    d.ellipse(B([66, 300, 446, 440]), outline=OUT, width=58 * S)
    d.ellipse(B([80, 314, 432, 426]), outline=(255, 214, 64), width=30 * S)
    poly(d, [(120, 330), (92, 170), (186, 236), (256, 110), (326, 236), (420, 170), (392, 330)], (255, 190, 50))
    rrect(d, [116, 300, 396, 352], 16, (255, 226, 110), w=12)
    for x, y, c in ((92, 160, (255, 90, 120)), (256, 98, (90, 200, 255)), (420, 160, (150, 240, 110))):
        ell(d, [x - 28, y - 28, x + 28, y + 28], c, w=11)
    for x, c in ((186, (255, 90, 120)), (256, (90, 200, 255)), (326, (150, 240, 110))):
        ell(d, [x - 15, 311, x + 15, 341], c, w=7)
    return _fin(im, size)


ICONS.update(halo=halo)


def planet(size):
    im, d = _canvas()
    # ringed planet with small stars (own design)
    ell(d, [116, 116, 396, 396], (150, 110, 240))
    for bb, c in (([170, 180, 230, 226], (120, 82, 210)), ([270, 160, 316, 194], (120, 82, 210)), ([290, 320, 340, 356], (120, 82, 210))):
        d.ellipse(B(bb), fill=c)
    # front half of the ring
    d.arc(B([24, 206, 488, 326]), 0, 180, fill=OUT, width=52 * S)
    d.arc(B([36, 218, 476, 314]), 0, 180, fill=(255, 206, 70), width=26 * S)
    for x, y, c in ((70, 110, (255, 226, 110)), (440, 90, (110, 230, 160)), (430, 420, (255, 110, 160))):
        ell(d, [x - 20, y - 20, x + 20, y + 20], c, w=9)
    return _fin(im, size)


ICONS.update(planet=planet)


def glasses(size):
    im, d = _canvas()
    # party glasses with star lenses and sparks (own design)
    def star(cx, cy, R1, R2):
        return [(cx + (R1 if k % 2 == 0 else R2) * math.sin(k * math.pi / 5),
                 cy - (R1 if k % 2 == 0 else R2) * math.cos(k * math.pi / 5)) for k in range(10)]
    d.line(P([(200, 262), (256, 240), (312, 262)]), fill=OUT, width=46 * S, joint='curve')
    d.line(P([(200, 262), (256, 240), (312, 262)]), fill=(255, 206, 70), width=20 * S, joint='curve')
    for cx, c in ((136, (255, 100, 160)), (376, (90, 190, 255))):
        poly(d, star(cx, 270, 128, 74), (255, 206, 70))
        poly(d, star(cx, 272, 78, 44), c, w=10)
    for x, y, c in ((256, 100, (255, 226, 110)), (180, 70, (110, 230, 160)), (336, 74, (255, 110, 160)),
                    (256, 410, (90, 190, 255))):
        ell(d, [x - 20, y - 20, x + 20, y + 20], c, w=9)
    return _fin(im, size)


def spear(size):
    im, d = _canvas()
    # diagonal spear with glowing tip (own design)
    d.line(P([(70, 442), (330, 182)]), fill=OUT, width=62 * S)
    d.line(P([(80, 432), (330, 182)]), fill=(176, 112, 62), width=34 * S)
    poly(d, [(462, 50), (420, 230), (352, 236), (276, 160), (282, 92)], (150, 110, 255))
    poly(d, [(462, 50), (352, 236), (314, 198)], (206, 180, 255), w=8)
    d.line(P([(276, 176), (336, 236)]), fill=OUT, width=52 * S)
    d.line(P([(282, 182), (330, 230)]), fill=(255, 206, 70), width=28 * S)
    for x, y, c in ((150, 150, (255, 226, 110)), (380, 380, (110, 230, 160)), (90, 260, (255, 110, 160))):
        ell(d, [x - 20, y - 20, x + 20, y + 20], c, w=9)
    return _fin(im, size)


def spellbook(size):
    im, d = _canvas()
    # closed spell book with a star on the cover (own design)
    rrect(d, [92, 70, 420, 450], 30, (240, 232, 210))
    rrect(d, [92, 70, 420, 408], 30, (112, 64, 200))
    rrect(d, [92, 70, 156, 408], 22, (80, 40, 156), w=12)
    pts = [(288 + (104 if k % 2 == 0 else 46) * math.sin(k * math.pi / 5),
            240 - (104 if k % 2 == 0 else 46) * math.cos(k * math.pi / 5)) for k in range(10)]
    poly(d, pts, (255, 206, 70))
    return _fin(im, size)


ICONS.update(glasses=glasses, spear=spear, spellbook=spellbook)


def rod(size):
    im, d = _canvas()
    # fishing rod with a spark tip, line and bobber (own design)
    d.line(P([(70, 446), (350, 86)]), fill=OUT, width=50 * S)
    d.line(P([(76, 438), (350, 86)]), fill=(255, 176, 60), width=26 * S)
    d.line(P([(64, 454), (150, 343)]), fill=OUT, width=70 * S)
    d.line(P([(70, 446), (144, 351)]), fill=(120, 70, 210), width=44 * S)
    ell(d, [150, 286, 236, 372], (110, 210, 255))
    ell(d, [180, 316, 206, 342], (255, 255, 255), w=6)
    d.line(P([(350, 86), (404, 290)]), fill=OUT, width=12 * S)
    ell(d, [352, 286, 460, 394], (240, 70, 80))
    d.pieslice(B([352, 286, 460, 394]), 180, 360, fill=(255, 255, 255), outline=OUT, width=12 * S)
    pts = [(350 + (62 if k % 2 == 0 else 26) * math.sin(k * math.pi / 5),
            88 - (62 if k % 2 == 0 else 26) * math.cos(k * math.pi / 5)) for k in range(10)]
    poly(d, pts, (255, 226, 80), w=10)
    return _fin(im, size)


def statue(size):
    im, d = _canvas()
    # marble bust on a pedestal (generic figure, own design)
    rrect(d, [110, 392, 402, 462], 14, (150, 156, 184))
    rrect(d, [150, 344, 362, 404], 10, (196, 202, 224))
    poly(d, [(128, 346), (152, 262), (222, 232), (290, 232), (360, 262), (384, 346)], (226, 230, 244))
    rrect(d, [222, 190, 290, 262], 12, (204, 210, 230))
    ell(d, [172, 52, 340, 226], (238, 241, 250))
    d.line(P([(286, 78), (268, 116), (296, 142)]), fill=(150, 156, 184), width=9 * S)
    d.line(P([(190, 300), (214, 326)]), fill=(150, 156, 184), width=9 * S)
    return _fin(im, size)


ICONS.update(rod=rod, statue=statue)


if __name__ == '__main__':
    rows = (len(ICONS) + 6) // 7
    sheet = Image.new('RGBA', (300 * 7, 300 * rows), (60, 40, 90, 255))
    for i, (k, f) in enumerate(ICONS.items()):
        sheet.alpha_composite(f(280), ((i % 7) * 300 + 10, (i // 7) * 300 + 10))
    import os, sys
    dst = sys.argv[1] if len(sys.argv) > 1 else 'icons.png'
    sheet.save(dst); print(dst)
