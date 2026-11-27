#!/usr/bin/env python3
"""Draw the world-news broadsheet for Friday 27 November 2026.

A single-page newspaper front page, 1024x1024, drawn with PIL.
Deterministic: same input always produces the same PNG bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36
COL_W = (W - 2 * MARGIN - 24) // 2  # two columns with a 24px gutter

PAPER = (248, 245, 238)
INK = (22, 22, 22)
NAVY = (11, 30, 59)
RED = (163, 22, 33)
GOLD = (176, 141, 60)
GREY = (96, 96, 96)
RULE = (178, 172, 160)
LIGHT = (238, 233, 222)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_para(draw, x, y, text, font, max_w, fill, leading):
    """Draw wrapped paragraph; return the y after the last line."""
    for line in wrap_text(draw, text, font, max_w):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def centred(draw, y, text, font, fill):
    w = draw.textlength(text, font=font)
    draw.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y + font.size + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead: navy band with the paper name -------------------------
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.rectangle([0, 96, W, 100], fill=GOLD)
    title = load(SERIF_B, 58)
    centred(d, 14, "THE DAILY WORLD", title, (250, 247, 240))
    date_f = load(SANS_B, 15)
    centred(d, 104, "F R I D A Y ,  2 7  N O V E M B E R  2 0 2 6", date_f, RED)
    d.line([MARGIN, 132, W - MARGIN, 132], fill=RULE, width=1)

    # ---- Lead story ------------------------------------------------------
    y = 146
    kick = load(SANS_B, 16)
    d.rectangle([MARGIN, y + 2, MARGIN + 10, y + 16], fill=RED)
    d.text((MARGIN + 18, y), "LEAD STORY  —  MIDDLE EAST", font=kick, fill=RED)
    y += 30

    head = load(SERIF_B, 41)
    y = draw_para(d, MARGIN, y,
                  "Iranian drones kill two Italians in Kuwait strike \u2014 Tehran denies role",
                  head, W - 2 * MARGIN, INK, 48)
    y += 6

    body = load(SANS, 19)
    y = draw_para(d, MARGIN, y,
                  "Drones struck Kuwaiti military sites on Thursday, hitting an "
                  "air-defence station where two Italian technicians were working. "
                  "Rome and Kuwait City blame Iran. Tehran denies any role and "
                  "calls it a \u201cfalse flag\u201d by Kyiv.",
                  body, W - 2 * MARGIN, INK, 26)
    y += 8
    small = load(SANS, 13)
    d.text((MARGIN, y),
           "Verified: CNN  •  Reuters  •  BBC  •  Wall Street Journal  •  Fox News  •  NDTV",
           font=small, fill=GREY)
    y += 26
    d.line([MARGIN, y, W - MARGIN, y], fill=NAVY, width=3)
    y += 4
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=1)
    y += 14

    # ---- Section head ----------------------------------------------------
    band = load(SANS_B, 15)
    d.rectangle([MARGIN, y, W - MARGIN, y + 30], fill=NAVY)
    d.text((MARGIN + 12, y + 7), "MORE TOP STORIES", font=band, fill=(250, 247, 240))
    d.text((W - MARGIN - 12 - d.textlength("27 NOV 2026", font=band), y + 7),
           "27 NOV 2026", font=band, fill=(200, 190, 160))
    y += 44

    # ---- Two-column story grid -------------------------------------------
    left = [
        ("Israel kills nine in Gaza as Hamas weighs reply",
         "Third night of strikes despite a year-old ceasefire; a Hamas deputy "
         "minister and his wife among the dead."),
        ("UK net migration falls to 77,000",
         "Lowest since 1997, excluding the pandemic; down 62% in a year, "
         "official ONS figures show."),
        ("Macy\u2019s 100th parade postponed by storm",
         "First weather postponement in its history; the nor\u2019easter cuts "
         "power to 250,000+ on the US East Coast."),
        ("Tanker capsizes off Ibiza; one dead",
         "Diesel tanker carrying up to 7,000 tonnes goes down near the "
         "Spanish island."),
        ("Depardieu to stand trial over rape claim",
         "French court orders trial over an alleged 2018 assault on an actress."),
    ]
    right = [
        ("Gukesh, Sindarov draw marathon Game 3",
         "World Chess Championship stays level after three games in a long battle."),
        ("Trump demands probe into \u2018fake\u2019 GDP data",
         "US growth was revised up to 4.3% \u2014 the president calls the "
         "figures false."),
        ("Musk: every US child gets SpaceX shares",
         "Two shares each, the Tesla and SpaceX chief says."),
        ("US proposes tariffs on 14 partners",
         "Up to 20% on China, 25% on India, 35% on Vietnam; a hearing is "
         "set for January."),
        ("Iran claims tankers hit mines in Hormuz",
         "Tehran says a supertanker was struck near Khasab; Reuters could "
         "not verify the claim."),
    ]
    col_head = load(SERIF_B, 19)
    col_body = load(SANS, 14)
    start_y = y
    end_y = start_y
    for col_x, items in ((MARGIN, left), (MARGIN + COL_W + 24, right)):
        yy = start_y
        for headline, summary in items:
            yy = draw_para(d, col_x, yy, headline, col_head, COL_W, INK, 23)
            yy += 2
            yy = draw_para(d, col_x, yy, summary, col_body, COL_W, (60, 60, 60), 18)
            yy += 16
            d.line([col_x, yy - 6, col_x + COL_W, yy - 6], fill=RULE, width=1)
        end_y = max(end_y, yy)
    y = end_y + 2

    # ---- Also today ------------------------------------------------------
    d.line([MARGIN, y, W - MARGIN, y], fill=NAVY, width=3)
    y += 12
    d.text((MARGIN, y), "ALSO TODAY", font=load(SANS_B, 14), fill=RED)
    y += 24
    also_f = load(SANS, 14)
    y = draw_para(d, MARGIN, y,
                  "Cairo fuel truck fire kills 31  \u2022  Indonesia gold mine floods: "
                  "13 dead, 13 missing  \u2022  Houthi strike on Saudi refinery kills "
                  "one  \u2022  Russia hits Kyiv mall; seven hurt  \u2022  Earth passes "
                  "2\u00b0C above pre-industrial levels for six days \u2014 a first",
                  also_f, W - 2 * MARGIN, INK, 19)

    # ---- Footer ----------------------------------------------------------
    d.line([MARGIN, H - 44, W - MARGIN, H - 44], fill=RULE, width=1)
    foot = load(SANS, 12)
    centred(d, H - 36,
            "29 stories verified  •  Sources: Reuters, BBC, CNN, NYT, WSJ, AP, The Times, NDTV",
            foot, GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
