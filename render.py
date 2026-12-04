"""Draw the 3 December 2026 world-news broadsheet (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 22)
MUTED = (82, 80, 76)
RED = (179, 32, 44)
NAVY = (23, 52, 84)
TEAL = (13, 107, 105)
AMBER = (196, 110, 18)
PLUM = (104, 54, 112)
GREEN = (46, 112, 62)
RULE = (196, 188, 172)
CARD = (255, 253, 248)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, colour):
    draw.rectangle([x, y + 2, x + 22, y + 7], fill=colour)
    draw.text((x + 30, y - 4), label, font=font(SANS_B, 14), fill=colour)


def card(draw, box, colour):
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=RULE, width=2)
    x0, y0, x1, y1 = box
    draw.rounded_rectangle([x0, y0, x0 + 8, y1], radius=4, fill=colour)


def story(draw, box, colour, kick, head, deck, source):
    x0, y0, x1, y1 = box
    card(draw, box, colour)
    kicker(draw, x0 + 20, y0 + 15, kick, colour)
    draw.text((x1 - 14, y0 + 11), source, font=font(SANS_B, 10),
              fill=(150, 144, 132), anchor="ra")
    y = text_block(draw, (x0 + 20, y0 + 36), head, font(SERIF_B, 27), INK,
                   x1 - x0 - 40, 31)
    text_block(draw, (x0 + 20, y + 5), deck, font(SANS, 17), MUTED,
               x1 - x0 - 40, 21)


def mall_scene(draw, box):
    """Precise geometric panel: shattered atrium roof over escalators."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=8, fill=(24, 34, 52))
    # roof shards
    step = (x1 - x0 - 36) / 3
    for i in range(3):
        sx = x0 + 18 + i * step
        draw.polygon([(sx, y0 + 14), (sx + step - 8, y0 + 14),
                      (sx + step / 2, y0 + 52)],
                     fill=(96, 140, 178) if i % 2 else (64, 102, 140))
    # impact burst
    cx, cy = (x0 + x1) // 2, y0 + 62
    for dx, dy in [(-52, -16), (-30, 20), (0, -28), (34, 16), (54, -12), (10, 30)]:
        draw.line([cx, cy, cx + dx, cy + dy], fill=(240, 166, 60), width=5)
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(224, 72, 52))
    # escalator diagonals + floors
    for yy in (y0 + 104, y0 + 132):
        draw.line([x0 + 20, yy + 16, cx - 8, yy - 12], fill=(214, 222, 232), width=6)
        draw.line([cx + 8, yy - 12, x1 - 20, yy + 16], fill=(160, 178, 198), width=6)
    draw.rectangle([x0 + 18, y1 - 34, x1 - 18, y1 - 28], fill=(240, 166, 60))
    draw.text(((x0 + x1) // 2, y1 - 24), "OBOLON · 08:27", font=font(SANS_B, 14),
              fill=(255, 255, 255), anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([36, 22, 988, 28], fill=INK)
    d.text((36, 36), "THE WORLD IN ONE DAY", font=font(SERIF_B, 47), fill=INK)
    d.rounded_rectangle([716, 34, 988, 94], radius=8, fill=RED)
    d.text((736, 41), "THURSDAY", font=font(SANS_B, 16), fill=(255, 255, 255))
    d.text((736, 60), "3 DECEMBER 2026", font=font(SANS_B, 26), fill=(255, 255, 255))
    d.text((36, 94), "Kyiv struck again  ·  a hotter planet  ·  chips, hunger and homecomings",
           font=font(SERIF, 20), fill=MUTED)
    d.rectangle([36, 122, 988, 125], fill=INK)

    # Lead: Kyiv, text left and atrium panel right
    card(d, (36, 136, 626, 352), RED)
    kicker(d, 56, 152, "EUROPE · WAR", RED)
    y = text_block(d, (56, 176), "Russian strike guts Kyiv mall",
                   font(SERIF_B, 38), INK, 352, 42)
    text_block(d, (56, y + 6),
               "At least five killed, dozens wounded in Obolon — third day of daytime attacks.",
               font(SANS, 17), MUTED, 352, 22)
    mall_scene(d, (428, 152, 606, 336))

    # Right stack: climate + Nvidia
    card(d, (642, 136, 988, 240), AMBER)
    kicker(d, 662, 150, "CLIMATE · PLANET", AMBER)
    d.text((662, 172), "+2.05°C", font=font(SERIF_B, 42), fill=RED)
    d.text((838, 178), "November: first", font=font(SANS_B, 17), fill=INK)
    d.text((838, 200), "month past +2°C", font=font(SANS_B, 17), fill=INK)
    d.text((662, 220), "Strongest El Niño since 1950 — WMO", font=font(SANS, 15), fill=MUTED)

    card(d, (642, 252, 988, 352), NAVY)
    kicker(d, 662, 266, "TECH · WASHINGTON", NAVY)
    text_block(d, (662, 288), "Huang admits smuggling",
               font(SERIF_B, 24), INK, 310, 28)
    text_block(d, (662, 318), "Senate grills Nvidia chief for 3 hours.", font(SANS, 15), MUTED, 300, 19)

    stories = [
        (TEAL, "ASIA · DIPLOMACY", "Kim ends first China state visit",
         "Tianjin closes 1–3 Dec trip; Xi pledges closer ties.", "AP"),
        (PLUM, "INDIA · PARLIAMENT", "Lok Sabha ceiling rises to 850",
         "Delimitation backed 177–65; states must ratify.", "HINDU BL"),
        (RED, "GAZA · HUMANITARIAN", "Storm floods 22,500 tents",
         "67 sites inundated; a boy of five drowned.", "CARE"),
        (AMBER, "AFRICA · HUNGER", "Famine signs ‘flashing red’",
         "UN: 19m+ in Sudan acutely hungry.", "UN NEWS"),
        (NAVY, "NEPAL · DISASTER", "3,915 missing declared dead",
         "August glacier-flood toll passes 5,000.", "REUTERS"),
        (GREEN, "VENEZUELA · POLITICS", "González comes home from exile",
         "Election winner returns after 27 months.", "AP"),
        (GREEN, "BRAZIL · SECURITY", "Security written into constitution",
         "Unified policing enacted; faction penalties up.", "CÂMARA"),
        (PLUM, "MARKETS · CRYPTO", "Bitcoin sinks to 2-year low",
         "Down about 11% near $51,000.", "COINDESK"),
        (TEAL, "SPACE · NASA", "Europa Clipper swings by Earth",
         "3,228 km flyby, 20:14 UTC, toward Jupiter.", "NASA"),
    ]
    xs = [36, 358, 680]
    ys = [366, 532, 698]
    for i, (colour, kick, head, deck, source) in enumerate(stories):
        x, yy = xs[i % 3], ys[i // 3]
        story(d, (x, yy, x + 308, yy + 154), colour, kick, head, deck, source)

    # Briefs strip
    d.rounded_rectangle([36, 864, 988, 950], radius=10, fill=INK)
    d.text((56, 874), "ALSO ON THURSDAY", font=font(SANS_B, 14), fill=(240, 166, 60))
    briefs = [
        "EU curbs Russian tourist visas",
        "Japan alert after Chinese H-6 patrol",
        "Thousands flee DR Congo to Burundi",
        "M5.3 quake off Mackay, no tsunami",
    ]
    for i, brief in enumerate(briefs):
        bx = 56 + (i % 2) * 472
        by = 898 + (i // 2) * 25
        d.ellipse([bx, by + 6, bx + 8, by + 14], fill=(240, 166, 60))
        d.text((bx + 16, by), brief, font=font(SANS_B, 17), fill=(255, 255, 255))

    d.text((36, 962), "Thursday 3 December 2026, all time zones  ·  Reuters · AP · NASA · UN · Copernicus/WMO",
           font=font(SANS, 14), fill=MUTED)
    d.text((988, 962), "16 stories · 6 continents", font=font(SANS_B, 14), fill=INK, anchor="ra")
    d.rectangle([36, 990, 988, 996], fill=INK)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
