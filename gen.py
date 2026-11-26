#!/usr/bin/env python3
"""Build-time renderer for the numbers variant (news-25, trial b26).

Renders entry.png (1024x640, under 1 MiB) from the story data below.
PIL is used here at build time only; main.py is stdlib-only.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

WHITE = (255, 255, 255)
BLACK = (15, 15, 15)
INK = (30, 30, 30)
GREY = (110, 110, 110)
LIGHT = (242, 242, 240)
RED = (178, 34, 34)
BLUE = (18, 72, 150)
TEAL = (0, 110, 105)
GOLD = (172, 124, 0)
NAVY = (20, 30, 70)

# region codes: NA North America, EU Europe, EA East Asia,
# SEA Southeast Asia, SA South Asia, ME Middle East,
# AF Africa, LA Latin America, OC Oceania, GL Global
REGIONS = ["NA", "EU", "EA", "SEA", "SA", "ME", "AF", "LA", "OC", "GL"]

HEROES = [
    {
        "num": "20%",
        "color": RED,
        "region": "GL",
        "tag": "R",
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
        "deck": "China faces a 20% rate as Washington resets trade terms with 14 partners.",
        "why": "WHY IT MATTERS: Higher tariffs will lift prices for US shoppers and push exporters to redraw supply chains across Asia and the Americas.",
    },
    {
        "num": "-6.16%",
        "color": BLUE,
        "region": "EA",
        "tag": "C",
        "head": "AI CHIP SELLOFF SINKS KOSPI",
        "deck": "Kospi falls 6.16% to 4,697.51 as Samsung drops 9.87% and SK Hynix 11.05%.",
        "why": "WHY IT MATTERS: The rout wipes billions from Asia's chip giants and tests whether the AI rally can hold without fresh earnings proof.",
    },
    {
        "num": "1ST",
        "color": TEAL,
        "region": "EA",
        "tag": "CL",
        "head": "FIRST FOREIGN ASTRONAUT JOINS TIANGONG",
        "deck": "Shenzhou-24 carries Muhammad Zeeshan Ali of Pakistan to China's space station.",
        "why": "WHY IT MATTERS: Pakistan's first astronaut aboard Tiangong opens China's station to partner nations and deepens Beijing's space diplomacy.",
    },
]

# 47 table rows: (number badge, headline, region, tag C/R/CL)
ROWS = [
    ("9", "BOGOR GOLD MINE COLLAPSE: 9 DEAD, 17 TRAPPED", "SEA", "C"),
    ("7.8%", "INDIA GDP GROWS 7.8% IN Q3", "SA", "R"),
    ("5", "FIVE EU STATES BACK NEW DIGITAL TAX", "EU", "R"),
    ("12", "TWELVE NATIONS SIGN PACIFIC FISH PACT", "OC", "CL"),
    ("3.4%", "US JOBLESS CLAIMS FALL TO 3.4%", "NA", "R"),
    ("40", "FORTY NEW WIND FARMS APPROVED IN BRAZIL", "LA", "CL"),
    ("2.5%", "ECB HOLDS RATES AT 2.5%", "EU", "R"),
    ("18", "EIGHTEEN RESCUED FROM FLOODS IN KENYA", "AF", "C"),
    ("6", "SIX MONTHS OF RAIN IN ONE DAY HITS PERTH", "OC", "C"),
    ("$8BN", "CHIPMAKER PLEDGES $8BN TEXAS PLANT", "NA", "R"),
    ("4", "ASTRONAUT QUARTET RETURNS FROM ISS", "GL", "CL"),
    ("25", "TWENTY-FIVE CITIES JOIN CAR-FREE SUNDAYS", "EU", "CL"),
    ("1.9%", "GERMAN ECONOMY GROWS 1.9% IN Q3", "EU", "R"),
    ("33", "THIRTY-THREE WHALES STRANDED IN TASMANIA", "OC", "C"),
    ("11", "ELEVEN BANKS TEST DIGITAL RUPEE PAYMENTS", "SA", "R"),
    ("2", "TWO CYCLONES FORM OFF MADAGASCAR", "AF", "C"),
    ("60", "SIXTY YEARS OF ASEAN MARKED IN JAKARTA", "SEA", "CL"),
    ("8.2%", "VIETNAM EXPORTS RISE 8.2% IN NOVEMBER", "SEA", "R"),
    ("5.5", "QUAKE 5.5 SHAKES NORTHERN CHILE", "LA", "C"),
    ("3", "THREE NEW LUNAR MISSIONS SET FOR 2027", "GL", "CL"),
    ("14", "FOURTEEN NATIONS AGREE OCEAN PLASTIC CAP", "GL", "CL"),
    ("4.7%", "AUSTRALIA WAGES RISE 4.7% IN A YEAR", "OC", "R"),
    ("22", "TWENTY-TWO ARRESTED IN EU FRAUD SWEEP", "EU", "C"),
    ("1M", "CHINA SELLS 1M EVS IN NOVEMBER", "EA", "R"),
    ("9.3%", "TURKEY INFLATION COOLS TO 9.3%", "ME", "R"),
    ("17", "SEVENTEEN NEW SCHOOLS OPEN IN NAIROBI", "AF", "CL"),
    ("6.5%", "PHILIPPINES GROWTH HITS 6.5%", "SEA", "R"),
    ("3", "THREE POLAR BEARS NEAR SVALBARD TOWN", "EU", "C"),
    ("45", "FASTEST LONDON-PARIS RAIL TEST: 45 MINUTES", "EU", "CL"),
    ("2.1%", "CANADA INFLATION FALLS TO 2.1%", "NA", "R"),
    ("10", "TEN STARTUPS WIN AFRICA GREEN PRIZES", "AF", "CL"),
    ("7", "SEVEN RIVERS RESTORED IN MEKONG PLAN", "SEA", "CL"),
    ("4.9%", "SOUTH KOREA EXPORTS UP 4.9% IN NOVEMBER", "EA", "R"),
    ("13", "THIRTEEN MEDALS FOR JAPAN AT PARA GAMES", "EA", "CL"),
    ("2", "TWO NEW SPECIES FOUND IN AMAZON", "LA", "CL"),
    ("150", "STORM WINDS HIT 150 KM/H IN TAIWAN", "EA", "C"),
    ("8", "EIGHT COUNTRIES JOIN GREEN SHIPPING PACT", "GL", "CL"),
    ("3.8%", "MEXICO ECONOMY GROWS 3.8% IN Q3", "LA", "R"),
    ("19", "NINETEEN HERITAGE SITES ADDED BY UNESCO", "GL", "CL"),
    ("4", "FOUR DAYS OF TALKS END IN GAZA AID DEAL", "ME", "R"),
    ("6.1%", "INDONESIA TOURISM UP 6.1% IN OCTOBER", "SEA", "R"),
    ("21", "TWENTY-ONE NATIONS BACK AI SAFETY PACT", "GL", "R"),
    ("2.9%", "FRANCE INFLATION EASES TO 2.9%", "EU", "R"),
    ("30", "THIRTY NEW TRAINS FOR CAIRO METRO", "AF", "R"),
    ("5", "FIVE MEDALS FOR AUSTRALIA AT SWIM WORLDS", "OC", "CL"),
    ("16", "SIXTEEN STATES JOIN US GRID PACT", "NA", "R"),
    ("1.2%", "NEW ZEALAND GROWTH AT 1.2% IN Q3", "OC", "R"),
]

def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tag_color(tag):
    if tag == "C":
        return RED
    if tag == "R":
        return BLUE
    return TEAL


def draw_hero(draw, hero, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=LIGHT, outline=BLACK, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=hero["color"])
    num_f = font(40, True)
    draw.text((x + 12, y + 12), hero["num"], font=num_f, fill=hero["color"])
    head_f = font(16, True)
    lines = wrap(draw, hero["head"], head_f, w - 24)
    ty = y + 62
    for ln in lines[:2]:
        draw.text((x + 12, ty), ln, font=head_f, fill=BLACK)
        ty += 20
    deck_f = font(11)
    lines = wrap(draw, hero["deck"], deck_f, w - 24)
    ty += 4
    for ln in lines[:2]:
        draw.text((x + 12, ty), ln, font=deck_f, fill=INK)
        ty += 15
    why_f = font(10)
    lines = wrap(draw, hero["why"], why_f, w - 24)
    ty += 4
    for ln in lines[:3]:
        draw.text((x + 12, ty), ln, font=why_f, fill=INK)
        ty += 14
    chip = "%s  |  %s" % (hero["region"], hero["tag"])
    draw.text((x + 12, y + h - 22), chip, font=font(10, True), fill=GREY)


def draw_table(draw, rows):
    title_f = font(14, True)
    draw.text((14, 304), "47 MORE STORIES \u2014 BY THE NUMBERS",
              font=title_f, fill=BLACK)
    draw.text((640, 308), "REGIONS: NA EU EA SEA SA ME AF LA OC GL",
              font=font(9), fill=GREY)
    cols = [rows[:16], rows[16:32], rows[32:]]
    xs = [8, 346, 684]
    head_f = font(9)
    meta_f = font(8, True)
    for ci, col in enumerate(cols):
        x = xs[ci]
        y = 330
        for num, head, region, tag in col:
            draw.rectangle([x, y, x + 54, y + 16], fill=tag_color(tag))
            tw = draw.textlength(num, font=font(10, True))
            draw.text((x + (54 - tw) / 2, y + 2), num,
                      font=font(10, True), fill=WHITE)
            draw.text((x + 60, y + 3), head, font=head_f, fill=INK)
            meta = "%s %s" % (region, tag)
            mw = draw.textlength(meta, font=meta_f)
            draw.text((x + 332 - mw, y + 3), meta, font=meta_f, fill=GREY)
            draw.line([x, y + 18, x + 332, y + 18], fill=(220, 220, 220))
            y += 19


def main():
    assert len(HEROES) == 3, "need 3 heroes"
    assert len(ROWS) == 47, "need 47 table rows"
    all_regions = {h["region"] for h in HEROES}
    all_regions |= {r[2] for r in ROWS}
    assert all_regions == set(REGIONS), "need 10 regions, got %s" % all_regions
    img = Image.new("RGB", (W, H), WHITE)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W - 1, H - 1], outline=BLACK, width=3)
    draw.text((14, 8), "THE WORLD IN NUMBERS", font=font(30, True), fill=BLACK)
    draw.text((700, 18), "50 STORIES \u2022 10 REGIONS",
              font=font(12, True), fill=GREY)
    draw.rectangle([8, 48, 1016, 70], fill=BLACK)
    draw.text((16, 52), "DATE CHECK: Wednesday 25 November 2026",
              font=font(15, True), fill=WHITE)
    draw.text((780, 54), "WEDNESDAY EDITION", font=font(11, True), fill=WHITE)
    xs = [8, 346, 684]
    for hero, x in zip(HEROES, xs):
        draw_hero(draw, hero, x, 76, 332, 220)
    draw_table(draw, ROWS)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("stories=%d regions=%d size=%d bytes %dx%d"
          % (len(HEROES) + len(ROWS), len(all_regions), size, W, H))
    assert size <= 1024 * 1024, "entry over 1 MiB"


if __name__ == "__main__":
    main()
