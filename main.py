#!/usr/bin/env python3
"""The Night Desk - the world after dark, Friday 27 November 2026.

A night-desk dark editorial front page summing up the day's world news:
near-black paper, white serif type, a red lead banner for the top story,
three columns of stories grouped by continent, and a ticker footer strip.
Draws /output/entry.png (1024x1024, under 1 MiB) with stdlib + PIL only.
Deterministic: the same bytes on every run.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# --- palette: night-desk dark editorial -------------------------------------
INK = (13, 13, 15)          # near-black paper
PAPER_LINE = (58, 58, 64)   # hairline rules
WHITE = (244, 244, 240)     # white serif type
GREY = (178, 178, 172)      # secondary type
RED = (179, 18, 31)         # lead red
RED_BRIGHT = (226, 38, 52)  # kicker red
RED_DARK = (94, 8, 16)      # ticker strip

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def spaced(draw, xy, text, fnt, fill, tracking=2):
    """Draw text with manual letter tracking (for small-caps labels)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


# --- the 38 stories of Friday 27 November 2026 ------------------------------
# (headline, one-line summary) -- all from the shared research file.
NORTH_AMERICA = [
    ("Nor'easter batters US East Coast",
     "250,000+ without power from New Jersey to North Carolina."),
    ("Judge: FCC violated ABC's free speech",
     "Court rules against the regulator in a free-speech case."),
    ("Trump asks Putin to \u201cpull back\u201d",
     "Zelensky questions the US focus on Europe's security."),
    ("Musk: every US child gets SpaceX shares",
     "Two shares for every child in the US, Musk says."),
    ("Army detonates Iowa explosives stockpile",
     "Lead-based stockpile destroyed; Army declares success."),
    ("Apple enters the AI agent race",
     "Takes on OpenAI, Anthropic and Meta."),
]
EUROPE = [
    ("UK net migration lowest since 1997",
     "Lowest on record excluding the pandemic years."),
    ("Depardieu to stand trial for alleged rape",
     "Court rules over an alleged 2018 attack on an actress."),
    ("Diesel tanker capsizes off Ibiza",
     "Up to 7,000 tonnes aboard; one person killed."),
    ("Lille hand Bayern first defeat of season",
     "2\u20131 win ends Bayern Munich's unbeaten run."),
    ("EU leaders discuss Ukraine aid",
     "Financial help weighed amid security worries."),
    ("UK to pay fee to deliver EU deals",
     "A \u201cparticipation\u201d fee agreed with Brussels."),
    ("France's mainstream faces election debacle",
     "No clear presidential candidate in sight."),
]
ASIA = [
    ("Two Italians killed in Kuwait drone strike",
     "Iran denies responsibility for the attack."),
    ("Gukesh, Sindarov draw marathon Game 3",
     "World Chess Championship level at 1.5\u20131.5."),
    ("Kim vows to build more nuclear weapons",
     "North Korea ignores Trump's overture."),
    ("Massive fire at Bangkok oil refinery",
     "Several injured; Bangchak shuts all units."),
    ("India top court: judge needed for PMLA",
     "Judicial member must confirm attachments."),
    ("Top court quashes Anand Mohan release",
     "Ex-MP's premature release ruled illegal."),
    ("Cabinet backs \u20b911,000-cr equipment plan",
     "Boost for domestic construction machinery."),
    ("Sri Lanka A reach Rising Stars final",
     "Beat India A in the Asia Cup semi-final."),
    ("India\u2013China border \u201cgenerally stable\u201d",
     "Beijing's assessment of the border areas."),
    ("Murder-accused politician's huge wedding",
     "Indian politician hosts a 400,000-guest wedding."),
    ("Mecca-alliance talks open in Islamabad",
     "Pakistan, Saudi Arabia, Turkey meet 27\u201328 Nov."),
]
MIDDLE_EAST = [
    ("Hamas weighs reply after Gaza killings",
     "Israel kills 10 people in Gaza."),
    ("Shin Bet \u201ctortures Palestinians\u201d",
     "Israeli rights group alleges forced confessions."),
    ("Iraq blocks two Kurdistan crossings",
     "Borders adjacent to Syria and Iran shut."),
]
AFRICA = [
    ("300+ Russians killed backing Mali junta",
     "Moscow's support for the junta tallied."),
    ("Ramaphosa wins impeachment-report bid",
     "Court overturns the report against the president."),
    ("DRC Ebola passes 12,000 cases",
     "More than 5,900 deaths confirmed."),
]
SOUTH_AMERICA = [
    ("US, Qatar to help Venezuela clear arrears",
     "Bridge loans for development-bank debts."),
    ("Argentina Senate suspends 2027 primaries",
     "Congress bars central bank funding the state."),
]
OCEANIA = [
    ("NZ final election results revealed",
     "~400,000 special votes decide a slim majority."),
    ("Barrett to captain All Blacks first time",
     "Leads Sunday's rematch against England."),
    ("Sinner out of Australian Open 2027",
     "Knee injury rules him out of the tournament."),
    ("NZ v India 2nd Test starts in Christchurch",
     "Gurnoor Brar makes his Test debut."),
    ("Black Friday warning in New Zealand",
     "One in three retailers raising prices first."),
]
SCIENCE = [
    ("Giant planet may lurk beyond Neptune",
     "New evidence raises the possibility."),
]

COLUMNS = [
    [("NORTH AMERICA", NORTH_AMERICA), ("EUROPE", EUROPE)],
    [("ASIA", ASIA), ("MIDDLE EAST", MIDDLE_EAST)],
    [("AFRICA", AFRICA), ("SOUTH AMERICA", SOUTH_AMERICA),
     ("OCEANIA", OCEANIA), ("SCIENCE", SCIENCE)],
]

LEAD_HEADLINE = "Two Italians killed in Iranian drone strike in Kuwait"
LEAD_SUB = "Iran denies responsibility \u2014 the day's top story"

TICKER = ("KUWAIT DRONE STRIKE  \u25c6  NOR'EASTER BLACKOUT  \u25c6  UK MIGRATION "
          "LOWEST SINCE 1997  \u25c6  KIM VOWS MORE NUKES  \u25c6  EBOLA PASSES 12,000 "
          "CASES  \u25c6  SINNER OUT OF AUSTRALIAN OPEN  \u25c6  LILLE BEAT BAYERN  "
          "\u25c6  NZ ELECTION DECIDED  \u25c6  ")


def measure(draw, head_size, sum_size, col_w):
    """Total height each column needs at the given font sizes."""
    hf = font(SERIF_BOLD, head_size)
    sf = font(SERIF, sum_size)
    heights = []
    for sections in COLUMNS:
        total = 0
        for _name, stories in sections:
            total += 24  # section header block
            for head, summ in stories:
                hl = wrap(draw, head, hf, col_w - 12)
                sl = wrap(draw, summ, sf, col_w - 12)
                total += len(hl) * (head_size + 4) + len(sl) * (sum_size + 4) + 8
        heights.append(total)
    return heights


def draw_columns(draw, y0, head_size, sum_size, col_w, xs):
    hf = font(SERIF_BOLD, head_size)
    sf = font(SERIF, sum_size)
    kf = font(SANS_BOLD, 13)
    for ci, sections in enumerate(COLUMNS):
        x = xs[ci]
        y = y0
        for name, stories in sections:
            spaced(draw, (x, y), name, kf, RED_BRIGHT, tracking=2)
            draw.line([(x, y + 19), (x + col_w, y + 19)], fill=PAPER_LINE, width=1)
            y += 24
            for head, summ in stories:
                draw.rectangle([x, y + 4, x + 5, y + 9], fill=RED)
                hl = wrap(draw, head, hf, col_w - 12)
                ly = y
                for line in hl:
                    draw.text((x + 12, ly), line, font=hf, fill=WHITE)
                    ly += head_size + 4
                sl = wrap(draw, summ, sf, col_w - 12)
                for line in sl:
                    draw.text((x + 12, ly), line, font=sf, fill=GREY)
                    ly += sum_size + 4
                y = ly + 8
        draw.line([(x + col_w + 11, y0), (x + col_w + 11, y)], fill=PAPER_LINE, width=1)


def build():
    img = Image.new("RGB", (W, H), INK)
    draw = ImageDraw.Draw(img)

    # --- masthead -----------------------------------------------------------
    mast = font(SERIF_BOLD, 46)
    title = "THE NIGHT DESK"
    tw = draw.textlength(title, font=mast)
    draw.text(((W - tw) / 2, 20), title, font=mast, fill=WHITE)
    date_f = font(SANS_BOLD, 15)
    dateline = "FRIDAY 27 NOVEMBER 2026  \u00b7  THE WORLD AFTER DARK"
    dw = draw.textlength(dateline, font=date_f)
    draw.text(((W - dw) / 2, 76), dateline, font=date_f, fill=RED_BRIGHT)
    draw.line([(30, 102), (W - 30, 102)], fill=PAPER_LINE, width=1)

    # --- red lead banner: the top story -------------------------------------
    draw.rectangle([30, 114, W - 30, 178], fill=RED)
    lf = font(SERIF_BOLD, 23)
    lw = draw.textlength(LEAD_HEADLINE, font=lf)
    draw.text(((W - lw) / 2, 124), LEAD_HEADLINE, font=lf, fill=WHITE)
    sf2 = font(SERIF, 14)
    sw = draw.textlength(LEAD_SUB, font=sf2)
    draw.text(((W - sw) / 2, 154), LEAD_SUB, font=sf2, fill=(255, 226, 228))

    # --- three columns, grouped by continent -------------------------------
    margin, gutter = 30, 24
    col_w = (W - 2 * margin - 2 * gutter) // 3
    xs = [margin, margin + col_w + gutter, margin + 2 * (col_w + gutter)]
    y0, y1 = 196, 948
    head_size, sum_size = 16, 13
    while True:
        heights = measure(draw, head_size, sum_size, col_w)
        if max(heights) <= y1 - y0 or (head_size <= 11 and sum_size <= 9):
            break
        head_size -= 1
        sum_size -= 1
    draw_columns(draw, y0, head_size, sum_size, col_w, xs)

    # --- colophon line, centred in the breathing room above the ticker -----
    cf = font(SANS, 11)
    note = "38 stories \u00b7 six continents \u00b7 one day \u2014 Friday 27 November 2026"
    nw = draw.textlength(note, font=cf)
    draw.text(((W - nw) / 2, 956), note, font=cf, fill=GREY)

    # --- ticker footer strip -------------------------------------------------
    draw.rectangle([0, 982, W, 1012], fill=RED_DARK)
    tf = font(SANS_BOLD, 13)
    ticker = (TICKER * 3).strip()
    while draw.textlength(ticker, font=tf) < W + 40:
        ticker += TICKER
    draw.text((14, 991), ticker, font=tf, fill=(255, 214, 216))
    draw.line([(0, 982), (W, 982)], fill=RED_BRIGHT, width=1)

    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
