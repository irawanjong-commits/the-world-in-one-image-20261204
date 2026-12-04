#!/usr/bin/env python3
"""Draw "The Evening Wire" — one image summing up Friday 4 December 2026.

Deterministic: no randomness, no clock, standard library + PIL only.
Writes entry.png next to this file.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

INK = (13, 21, 38)          # deep evening navy
PANEL = (22, 34, 58)        # lighter panel
PANEL2 = (18, 28, 48)
AMBER = (245, 166, 35)      # wire amber
EMBER = (255, 120, 71)      # ember orange
PAPER = (242, 237, 228)     # warm white
MUTE = (168, 178, 198)      # muted grey-blue
FAINT = (110, 122, 148)
HAIR = (58, 74, 104)


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, fill, width, leading):
    for ln in wrap(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def story(draw, x, y, width, head, body, head_size=21, body_size=17,
          head_leading=None, body_leading=None):
    y = text_block(draw, x, y, head, F(SERIF_B, head_size), PAPER, width,
                   head_leading or head_size + 5)
    y += 3
    y = text_block(draw, x, y, body, F(SANS, body_size), MUTE, width,
                   body_leading or body_size + 6)
    return y


def main():
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    # --- top wire tape -------------------------------------------------
    d.rectangle([0, 0, W, 34], fill=AMBER)
    tape = "WIRE COPY  //  FRIDAY EVENING EDITION  //  FILED FROM THE DAY'S REPORTS"
    f_tape = F(MONO_B, 17)
    d.text(((W - d.textlength(tape, font=f_tape)) / 2, 8), tape, font=f_tape, fill=(20, 16, 4))

    # --- masthead ------------------------------------------------------
    title = "THE EVENING WIRE"
    f_title = F(SERIF_B, 63)
    d.text(((W - d.textlength(title, font=f_title)) / 2, 50), title, font=f_title, fill=PAPER)
    d.line([36, 138, 988, 138], fill=AMBER, width=2)
    d.line([36, 143, 988, 143], fill=HAIR, width=1)
    date = "Friday 4 December 2026  ·  the world's day in one image"
    f_date = F(MONO, 19)
    d.text(((W - d.textlength(date, font=f_date)) / 2, 152), date, font=f_date, fill=MUTE)

    # --- lead story ----------------------------------------------------
    LX, LW = 36, 604
    y = 196
    d.text((LX, y), "UKRAINE — THE STRIKES GO ON", font=F(MONO_B, 19), fill=EMBER)
    y += 32
    y = text_block(d, LX, y,
                   "KYIV UNDER FIRE FOR A THIRD STRAIGHT DAY",
                   F(SERIF_B, 43), PAPER, LW, 50)
    y += 8
    y = text_block(d, LX, y,
                   "Russia struck Ukraine for a third day running. The opera house "
                   "and a shopping centre in Kyiv were hit, and at least 10 "
                   "civilians have been killed in this week's toll.",
                   F(SANS, 20), MUTE, LW, 27)
    # skyline silhouette with smoke, under the lead
    sy = 502
    d.rectangle([LX, sy, LX + LW, 566], fill=PANEL2)
    base = 566
    buildings = [(0, 34), (52, 48), (118, 28), (168, 56), (238, 38), (300, 60),
                 (372, 30), (424, 50), (486, 40), (548, 56)]
    for bx, bh in buildings:
        d.rectangle([LX + bx, base - bh, LX + bx + 44, base], fill=(6, 9, 16))
        for wy in range(base - bh + 8, base - 8, 13):
            for wx in range(LX + bx + 7, LX + bx + 38, 12):
                if (wx * 7 + wy * 13) % 5 == 0:
                    d.rectangle([wx, wy, wx + 4, wy + 6], fill=(214, 164, 60))
    for cx, cy, r in [(210, sy + 12, 11), (230, sy + 6, 14), (256, sy + 10, 9),
                      (470, sy + 9, 12), (490, sy + 5, 8)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 80, 100))
    d.text((LX + 10, sy + 4), "KYIV", font=F(MONO_B, 13), fill=FAINT)

    # --- right rail: in brief ------------------------------------------
    RX, RW = 664, 324
    d.rectangle([RX, 190, RX + RW, 566], fill=PANEL)
    d.rectangle([RX, 190, RX + RW, 224], fill=EMBER)
    d.text((RX + 14, 197), "IN BRIEF", font=F(MONO_B, 19), fill=(24, 10, 2))
    y = 238
    y = story(d, RX + 14, y, RW - 28,
              "KIM JONG UN ENDS HIS CHINA VISIT",
              "His state visit ended after talks with Xi Jinping, a Tianjin "
              "tour and a cruise.",
              head_size=17, body_size=14, head_leading=22, body_leading=19)
    y += 8
    d.line([RX + 14, y, RX + RW - 14, y], fill=HAIR, width=1)
    y += 10
    y = story(d, RX + 14, y, RW - 28,
              "NVIDIA CHIEF GRILLED IN THE SENATE",
              "CEO Jensen Huang faced a public grilling by US senators.",
              head_size=17, body_size=14, head_leading=22, body_leading=19)
    y += 8
    d.line([RX + 14, y, RX + RW - 14, y], fill=HAIR, width=1)
    y += 10
    y = story(d, RX + 14, y, RW - 28,
              "UN WARNS OF FAMINE IN THE HORN OF AFRICA",
              "The Secretary-General sought $2.8 billion in aid.",
              head_size=17, body_size=14, head_leading=22, body_leading=19)

    # --- lower grid: four stories --------------------------------------
    GY = 590
    boxes = [
        ("TRUMP TAKES AIM AT THE NOBEL CHAIR",
         "Trump called the committee \u201cpolitically controlled\u201d; Norway's "
         "ruling party moves to remove its chair."),
        ("STRONGEST EL NI\u00d1O ON RECORD TO PEAK",
         "The UN expects the strongest El Ni\u00f1o ever recorded to peak in "
         "December\u2013January."),
        ("RAINS FLOOD GAZA'S CAMPS",
         "Heavy rain flooded the refugee camps of Gaza, deepening the misery "
         "of the displaced."),
        ("HOUTHI STRIKE KILLS FOUR SYRIAN OFFICERS",
         "A naval commander was among the four officers killed in Saudi Arabia."),
    ]
    for i, (head, body) in enumerate(boxes):
        bx = 36 if i % 2 == 0 else 524
        by = GY if i < 2 else GY + 140
        d.rectangle([bx, by, bx + 464, by + 126], outline=HAIR, width=1)
        d.rectangle([bx, by, bx + 6, by + 126], fill=AMBER)
        story(d, bx + 20, by + 14, 428, head, body, head_size=20, body_size=16)

    # --- bottom strip: markets & chess ----------------------------------
    BY = 880
    d.rectangle([36, BY, 988, 950], fill=PANEL)
    d.text((56, BY + 14), "MARKETS", font=F(MONO_B, 17), fill=AMBER)
    text_block(d, 56, BY + 38,
               "India's RBI announces its monetary policy decision.",
               F(SANS, 14), MUTE, 420, 21)
    d.line([512, BY + 12, 512, BY + 58], fill=HAIR, width=1)
    d.text((532, BY + 14), "CHESS", font=F(MONO_B, 17), fill=AMBER)
    text_block(d, 532, BY + 38,
               "World Championship: Gukesh draws game 7 with Sindarov.",
               F(SANS, 14), MUTE, 436, 21)

    # --- footer ----------------------------------------------------------
    foot = "THE EVENING WIRE — one day, one image: Friday 4 December 2026"
    f_foot = F(MONO, 15)
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, 972), foot, font=f_foot, fill=FAINT)
    d.rectangle([0, 1006, W, 1024], fill=AMBER)

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
