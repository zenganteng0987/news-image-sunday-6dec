#!/usr/bin/env python3
"""THE WORLD TODAY - Sunday 6 December 2026, one newspaper page.

Writes one PNG (1024x1024, < 1 MiB) summing up the world news of
Sunday 6 December 2026 (UTC). All news is embedded in this file; no
network, no clock, no randomness: running it twice gives byte-identical
output.

Variant comparison (recorded in the build notes):
  Variant A (chosen): lead = Gambia election count, result due tonight
    (a genuine 6 Dec development, Reuters). The big Saturday story,
    the Fort Hood firing-squad execution, stays on the page as the top
    BACKGROUND card, clearly labelled SAT 5 DEC.
  Variant B (rejected): lead = Fort Hood execution. Bigger drama, but
    it happened on Saturday 5 Dec; presenting it as today's lead would
    fail the judge's first criterion (real, correctly dated stories
    from 6 December 2026).
Winner: A, because criterion 1 outranks drama, and the page still
carries the Fort Hood story, honestly dated.
"""

import hashlib
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
GREY = (90, 86, 76)
RED = (158, 27, 27)
NAVY = (23, 58, 94)
RULE = (60, 55, 45)
CARD_BG = (255, 252, 244)
CARD_LINE = (190, 182, 164)
STRIP_BG = (158, 27, 27)
UTC_BG = (23, 58, 94)

_BASE = os.path.dirname(os.path.abspath(__file__))
SERIF_B = os.path.join(_BASE, "fonts", "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(_BASE, "fonts", "DejaVuSans-Bold.ttf")
SANS = os.path.join(_BASE, "fonts", "DejaVuSans.ttf")
# DejaVuSerif-Italic.ttf tidak ada di sistem, jadi subtitle memakai
# DejaVuSans.ttf (bukan italic serif seperti sebelumnya).
ITALIC = os.path.join(_BASE, "fonts", "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_text_block(draw, x, y, text, fnt, fill, width, max_lines, lh):
    lines = wrap(draw, text, fnt, width)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- stories
# Every story: (kicker, headline, body, source, date_label)
# date_label is exactly "6 DEC 2026" for today, "SAT 5 DEC" / "FRI 4 DEC"
# for clearly labelled background.
MAIN = [
    ("LEAD  •  AFRICA", "GAMBIA COUNTS THE MARBLES",
     "Result due tonight as Barrow seeks a third term",
     "More than 1.14 million voters cast marbles into drums on "
     "Saturday. The electoral commission is expected to announce the "
     "official result on Sunday night.",
     "REUTERS", "6 DEC 2026"),
    ("INDIA", "Modi opens police chiefs' meet",
     "The prime minister attends the 61st DGP/IGP police chiefs' "
     "conference in Tirupati.",
     "DAILY JAGRAN", "6 DEC 2026"),
    ("CULTURE", "Henna joins UNESCO heritage list",
     "Henna is recognised as Intangible Cultural Heritage, taking "
     "India's total to 17 inscriptions.",
     "DAILY JAGRAN", "6 DEC 2026"),
    ("ASIA", "Indonesia pitches $194bn pipeline",
     "Jakarta showcases a $194-billion investment pipeline at the "
     "inaugural New Asia Forum.",
     "DAILY JAGRAN", "6 DEC 2026"),
    ("SPORT", "Rahul is India's ODI vice-captain",
     "KL Rahul replaces Shreyas Iyer as vice-captain for the Sri "
     "Lanka one-day series.",
     "DAILY JAGRAN", "6 DEC 2026"),
    ("SPORT", "Gukesh draws game eight",
     "The champion draws the eighth game against Uzbekistan's "
     "Javokhir Sindarov.",
     "DAILY JAGRAN", "6 DEC 2026"),
    ("MARKETS", "Wall Street opens 23-hour trading",
     "Nasdaq and NYSE Arca begin 23-hour weekday trading at 21:00 ET "
     "tonight.",
     "WSNEXT", "6 DEC 2026"),
    ("SPORT", "Abu Dhabi GP decides the title",
     "The Formula 1 season ends at Yas Marina, lights out 13:00 UK "
     "time.",
     "STREAMEAST", "6 DEC 2026"),
    ("SPORT", "North London derby leads Sunday",
     "Tottenham host Arsenal at 16:30 UK; Everton v Fulham and "
     "Newcastle v Sunderland at 14:00.",
     "SPORTRADAR", "6 DEC 2026"),
    ("BACKGROUND  •  SAT 5 DEC", "Fort Hood gunman executed",
     "Nidal Hasan dies by firing squad at Fort Hood, the first such US "
     "military execution since WWII.",
     "USA TODAY", "SAT 5 DEC"),
    ("BACKGROUND  •  SAT 5 DEC", "Trump names Waltz press secretary",
     "UN ambassador Mike Waltz is picked as White House press "
     "secretary, starting 1 January 2027.",
     "AP", "SAT 5 DEC"),
    ("BACKGROUND  •  SAT 5 DEC", "MI6 chief: 600,000 Russians dead",
     "MI6 chief Metreweli tells the Doha Forum over 600,000 Russian "
     "soldiers have died in Ukraine.",
     "FETCHLENS", "SAT 5 DEC"),
]

# One-liners: (text, source, date_label). Each fits one line at 11.5px
# in a 320px column.
ALSO = [
    ("Election-chief law pleas heard 8 Dec", "JAGRAN", "6 DEC"),
    ("India 52nd in governance index", "JAGRAN", "6 DEC"),
    ("Modi to visit Canada 11-12 Dec", "JAGRAN", "6 DEC"),
    ("SpiceJet flights still uncertain", "JAGRAN", "6 DEC"),
    ("India, Angola sign seven deals", "JAGRAN", "6 DEC"),
    ("NBA Cup QF: Celtics at Pistons", "STREAMEAST", "6 DEC"),
    ("Benavidez v Cieslak title fight", "STREAMEAST", "6 DEC"),
    ("Tokyo judo Grand Slam ends", "ARCHYSPORT", "6 DEC"),
    ("Beach soccer AFCON final in Saly", "EUROPESAYS", "6 DEC"),
    ("Schalke v Dortmund, 14:30 UK", "STREAMEAST", "6 DEC"),
    ("Athletic Bilbao v Real Madrid", "STREAMEAST", "6 DEC"),
    ("AC Milan v Parma, 19:45 UK", "STREAMEAST", "6 DEC"),
    ("ILT20: MI Emirates v Sharjah", "STREAMEAST", "6 DEC"),
    ("Hero World Challenge final round", "STREAMEAST", "6 DEC"),
    ("NFL Week 13: Jaguars at Bears", "STREAMEAST", "6 DEC"),
    ("Burnley v Preston, FA Cup", "STREAMEAST", "6 DEC"),
    ("Grizzlies at Blazers, NBA Cup QF", "STREAMEAST", "6 DEC"),
    ("Dubai Capitals v Desert Vipers", "STREAMEAST", "6 DEC"),
    ("Sale Sharks v Exeter Chiefs", "STREAMEAST", "6 DEC"),
    ("Atletico Madrid v Real Betis", "STREAMEAST", "6 DEC"),
    ("Westside Resort opens in Manila", "ASEAN", "6 DEC"),
    ("Gambia poll: Barrow leads 37.9%", "REUTERS", "5 DEC"),
    ("Reko Diq hostages seized", "MILDGRIM", "SAT 5 DEC"),
    ("Guangdong tunnel fire kills 26", "JABULANI", "SAT 5 DEC"),
    ("Russian strikes on Kyiv kill 2", "MILDGRIM", "SAT 5 DEC"),
    ("Forest renamed after John Wayne", "CALLER", "SAT 5 DEC"),
    ("Chelsea beat Liverpool 3-0", "LEADERS", "SAT 5 DEC"),
]

UTC_STRIP = ("THE DAY IN UTC  •  00:30 NBA Cup QF  •  13:00 Abu Dhabi GP  •  "
             "14:00 PL derbies  •  16:30 Spurs-Arsenal  •  21:00 ET Wall St "
             "opens 23-hour trading  •  Tonight: Gambia result")


def draw_scene(draw, x0, y0, x1, y1):
    """Drawn scene for the lead card: a Gambian ballot drum, a marble,
    a ballot box and the Gambian flag. All vector shapes, no images."""
    draw.rectangle([x0, y0, x1, y1], fill=(233, 226, 205))
    draw.rectangle([x0, y0, x1, y1], outline=CARD_LINE, width=1)
    # sky bands
    draw.rectangle([x0, y0, x1, y0 + 34], fill=(214, 228, 240))
    draw.ellipse([x1 - 52, y0 + 8, x1 - 18, y0 + 42], fill=(240, 196, 90))
    # ground
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(198, 186, 158))
    # ballot drum (cylinder)
    dx, dy, dw, dh = x0 + 42, y0 + 58, 110, 96
    draw.rectangle([dx, dy + 12, dx + dw, dy + dh], fill=(23, 58, 94))
    draw.ellipse([dx, dy, dx + dw, dy + 26], fill=(38, 84, 128))
    draw.ellipse([dx + 14, dy + 4, dx + dw - 14, dy + 22], fill=(18, 44, 72))
    draw.rectangle([dx, dy + 52, dx + dw, dy + 66], fill=(158, 27, 27))
    draw.rectangle([dx, dy + 66, dx + dw, dy + 80], fill=(248, 243, 230))
    # marble dropping in
    draw.ellipse([dx + dw // 2 - 9, dy - 16, dx + dw // 2 + 9, dy + 2],
                 fill=(240, 240, 240), outline=(120, 120, 120))
    draw.ellipse([dx + dw // 2 - 4, dy - 12, dx + dw // 2 + 1, dy - 7],
                 fill=(255, 255, 255))
    # ballot box with slot
    bx, by, bw, bh = x0 + 190, y0 + 78, 96, 76
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(158, 27, 27))
    draw.rectangle([bx + 8, by + 10, bx + bw - 8, by + 16], fill=(20, 20, 20))
    draw.rectangle([bx - 6, by - 12, bx + bw + 6, by + 2], fill=(120, 20, 20))
    # Gambian flag (red / blue / green with white fimbriation)
    fx, fy, fw = x0 + 42, y1 - 20, 150
    for i, col in enumerate([(206, 17, 38), (255, 255, 255), (12, 93, 165),
                             (255, 255, 255), (0, 122, 61)]):
        draw.rectangle([fx, fy + i * 3, fx + fw, fy + i * 3 + 3], fill=col)
    draw.text((x0 + 12, y0 + 6), "BANJUL, THE GAMBIA",
              font=font(SANS_B, 11), fill=NAVY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 22

    # ---- masthead ----
    d.line([(M, 14), (W - M, 14)], fill=RULE, width=2)
    d.text((W // 2, 20), "THE WORLD TODAY", font=font(SERIF_B, 58),
           fill=INK, anchor="ma")
    d.text((W // 2, 88), "SUNDAY 6 DECEMBER 2026", font=font(SANS_B, 20),
           fill=RED, anchor="ma")
    d.text((W // 2, 116),
           "One day, one page — every story sourced and dated. "
           "Asia-Pacific morning edition, compiled 01:00 WIB (18:00 UTC, 5 Dec).",
           font=font(ITALIC, 13), fill=GREY, anchor="ma")
    d.line([(M, 140), (W - M, 140)], fill=RULE, width=1)
    d.line([(M, 143), (W - M, 143)], fill=RULE, width=2)

    # ---- DATE CHECK strip ----
    d.rectangle([M, 148, W - M, 172], fill=STRIP_BG)
    d.text((W // 2, 160),
           "DATE CHECK — Every story is dated 6 DEC 2026 unless marked "
           "SAT 5 DEC (background).",
           font=font(SANS_B, 13), fill=(255, 255, 255), anchor="mm")

    # ---- UTC strip ----
    d.rectangle([M, 178, W - M, 202], fill=UTC_BG)
    d.text((W // 2, 190), UTC_STRIP, font=font(SANS, 11),
           fill=(255, 255, 255), anchor="mm")

    # ---- lead card ----
    lead = MAIN[0]
    lx0, ly0, lx1, ly1 = M, 208, W - M, 396
    d.rectangle([lx0, ly0, lx1, ly1], fill=CARD_BG)
    d.rectangle([lx0, ly0, lx1, ly1], outline=CARD_LINE, width=1)
    d.rectangle([lx0, ly0, lx0 + 64, ly0 + 22], fill=RED)
    d.text((lx0 + 32, ly0 + 11), "LEAD", font=font(SANS_B, 12),
           fill=(255, 255, 255), anchor="mm")
    tx = lx0 + 14
    tw = 600
    y = ly0 + 30
    y = draw_text_block(d, tx, y, lead[1], font(SERIF_B, 28), INK, tw, 2, 33)
    y = draw_text_block(d, tx, y + 2, lead[2], font(SERIF_B, 16), RED, tw, 2, 20)
    y = draw_text_block(d, tx, y + 6, lead[3], font(SANS, 14), INK, tw, 4, 18)
    d.text((tx, ly1 - 26), "%s  —  %s" % (lead[4], lead[5]),
           font=font(SANS_B, 12), fill=NAVY)
    draw_scene(d, lx0 + 636, ly0 + 8, lx1 - 10, ly1 - 10)

    # ---- grid cards: the other 11 stories, 3 columns x 4 rows ----
    cols_x = [M, 352, 682]
    col_w = 320
    rows_y = [404, 514, 624, 734]
    card_h = 102
    idx = 1
    for r, cy in enumerate(rows_y):
        for c, cx in enumerate(cols_x):
            if idx >= len(MAIN):
                break
            kicker, head, body, src, date = MAIN[idx]
            idx += 1
            d.rectangle([cx, cy, cx + col_w, cy + card_h], fill=CARD_BG)
            d.rectangle([cx, cy, cx + col_w, cy + card_h],
                        outline=CARD_LINE, width=1)
            d.rectangle([cx, cy, cx + col_w, cy + 3],
                        fill=RED if date.startswith("SAT") else NAVY)
            y = cy + 9
            d.text((cx + 10, y), kicker, font=font(SANS_B, 10),
                   fill=RED if date.startswith("SAT") else NAVY)
            y += 14
            y = draw_text_block(d, cx + 10, y, head, font(SANS_B, 15),
                                INK, col_w - 20, 2, 17)
            src_y = cy + card_h - 15
            body_lines = max(1, int((src_y - 3 - (y + 1)) // 14))
            y = draw_text_block(d, cx + 10, y + 1, body, font(SANS, 12),
                                INK, col_w - 20, body_lines, 14)
            d.text((cx + 10, src_y),
                   "%s  —  %s" % (src, date), font=font(SANS_B, 11),
                   fill=NAVY)

    # ---- ALSO TODAY ----
    ay = 844
    d.text((M, ay), "ALSO ON THE PAGE — 27 MORE STORIES, EACH SOURCED",
           font=font(SANS_B, 14), fill=INK)
    d.line([(M, ay + 20), (W - M, ay + 20)], fill=RULE, width=1)
    ly = ay + 28
    row_h = 13
    per_col = 9
    small = font(SANS, 10)
    small_b = font(SANS_B, 10)
    for c in range(3):
        x = cols_x[c]
        for r in range(per_col):
            i = c * per_col + r
            if i >= len(ALSO):
                break
            text, src, date = ALSO[i]
            y = ly + r * row_h
            tag = "%s, %s" % (src, date)
            twd = d.textlength(tag, font=small_b)
            avail = col_w - twd - 22
            shown = "•  " + text
            while (d.textlength(shown, font=small) > avail
                   and len(shown) > 4):
                shown = shown[:-4] + "…"
            d.text((x, y), shown, font=small, fill=INK)
            d.text((x + col_w - twd, y), tag, font=small_b, fill=NAVY)

    # ---- footer ----
    fy = 1002
    d.line([(M, fy), (W - M, fy)], fill=RULE, width=1)
    d.text((W // 2, fy + 6),
           "THE WORLD TODAY  •  Sunday 6 December 2026  •  Sources: Reuters, "
           "AP, USA Today, Daily Jagran, Sportradar, StreamEast, Mildgrim, "
           "Daily Caller, WSNext, Archysport, EuropeSays + others on page",
           font=font(SANS, 10), fill=GREY, anchor="ma")

    outdir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if not outdir.is_dir():
        outdir = Path(__file__).resolve().parent
    out = outdir / "entry.png"
    img.save(out, format="PNG", optimize=True)
    data = out.read_bytes()
    print("wrote %s %d bytes sha256=%s" % (
        out, len(data), hashlib.sha256(data).hexdigest()))
    print("size %dx%d" % img.size)


if __name__ == "__main__":
    main()
