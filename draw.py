#!/usr/bin/env python3
"""Draw the Saturday 28 November 2026 news-image entry (PIL, flat vector art).

One 1024x1024 broadsheet: masthead, red three-story strip, 12 lead cards in
a 3x4 grid (each with its own code-drawn scene), 24 one-line briefs, and a
red DATE CHECK footer. Black ink on white, one red accent. Every fact comes
from the verified story list in stories.md (12 leads + 24 briefs); figures
and wording follow its fragile-date notes. No photos, no AI imagery.
"""
import math

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
EDGE = 14
OUT = "entry.png"

BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (18, 18, 18)
PAPER = (255, 255, 255)
RED = (178, 34, 34)
GREY = (105, 105, 105)
LIGHT = (228, 228, 226)
BAND = (240, 240, 240)
NAVY = (31, 56, 100)
OCEAN = (62, 105, 150)
AMBER = (214, 158, 32)
LEAF = (46, 125, 70)
BROWN = (120, 70, 30)


def bf(size):
    return ImageFont.truetype(BOLD_PATH, size)


def rf(size):
    return ImageFont.truetype(REG_PATH, size)


def wrap_lines(d, text, font, max_w):
    """Greedy word wrap measured with the real font."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


BADGE_FILL = {
    "CONFIRMED": (18, 18, 18),
    "OFFICIAL": (31, 56, 100),
    "REPORTED": (105, 105, 105),
    "CLAIM": (178, 34, 34),
}


def draw_badge(d, right, top, label):
    """Right-aligned badge chip; returns its left edge."""
    font = bf(9)
    w = int(d.textlength(label, font=font)) + 10
    left = right - w
    d.rectangle([left, top, right, top + 13], fill=BADGE_FILL[label])
    d.text((left + 5, top + 2), label, font=font, fill=PAPER)
    return left


# ---------------------------------------------------------------- scenes
# Each scene draws inside (x, y, w, h); the band is 24 px tall, so every
# scene is a few bold flat shapes plus, where it helps, one big figure.

def scene_drones(d, x, y, w, h):
    d.text((x + 2, y + 3), "1,246", font=bf(16), fill=RED)
    for cx in (x + 96, x + 156, x + 216):
        cy = y + 12
        d.rectangle([cx - 9, cy - 3, cx + 9, cy + 3], fill=INK)
        d.rectangle([cx - 2, cy - 7, cx + 2, cy + 7], fill=INK)
        d.line([cx - 17, cy - 9, cx + 17, cy - 9], fill=INK, width=2)
        d.line([cx - 17, cy + 9, cx + 17, cy + 9], fill=INK, width=2)
        d.ellipse([cx - 2, cy + 9, cx + 2, cy + 13], fill=RED)
    bx, by = x + w - 26, y + 12
    for ang in range(0, 360, 45):
        reach = 11 if ang % 90 == 0 else 6
        a = math.radians(ang)
        d.line([bx, by, bx + reach * math.cos(a), by + reach * math.sin(a)],
               fill=AMBER, width=3)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=AMBER)


def scene_ballot(d, x, y, w, h):
    d.rectangle([x + 10, y + 9, x + 62, y + 22], fill=LIGHT, outline=INK,
                width=2)
    d.rectangle([x + 26, y + 6, x + 46, y + 9], fill=INK)
    d.rectangle([x + 28, y - 1, x + 44, y + 6], fill=PAPER, outline=INK,
                width=1)
    d.line([x + 31, y + 3, x + 34, y + 5, x + 41, y - 1], fill=RED, width=2)
    d.line([x + 16, y + 17, x + 24, y + 21, x + 40, y + 11], fill=RED,
           width=3)
    fx = x + 96
    d.line([fx, y + 2, fx, y + 22], fill=INK, width=2)
    d.polygon([(fx, y + 2), (fx + 46, y + 6), (fx, y + 11)], fill=RED)
    d.polygon([(fx, y + 11), (fx + 46, y + 16), (fx, y + 21)], fill=NAVY)
    d.text((x + 168, y + 4), "DPP 10 \u00b7 KMT 11", font=bf(13), fill=INK)


def scene_parliament(d, x, y, w, h):
    d.polygon([(x + 8, y + 9), (x + 38, y + 1), (x + 68, y + 9)], fill=NAVY)
    d.rectangle([x + 10, y + 9, x + 66, y + 21], fill=LIGHT, outline=NAVY,
                width=2)
    for cx in (x + 18, x + 34, x + 50):
        d.rectangle([cx, y + 12, cx + 6, y + 19], fill=NAVY)
    d.rectangle([x + 6, y + 21, x + 70, y + 23], fill=NAVY)
    d.text((x + 96, y + 4), "49+ OF 88", font=bf(14), fill=RED)
    d.text((x + 196, y + 5), "LABOR ~5", font=bf(12), fill=GREY)


def scene_quake(d, x, y, w, h):
    pts = [(x + 6, y + 14), (x + 26, y + 14), (x + 36, y + 3),
           (x + 46, y + 21), (x + 56, y + 8), (x + 66, y + 17),
           (x + 78, y + 14), (x + 104, y + 14)]
    d.line(pts, fill=RED, width=3)
    d.line([x + 104, y + 14, x + 160, y + 14], fill=GREY, width=1)
    cx = x + 186
    d.line([cx, y + 2, cx + 8, y + 9, cx + 2, y + 15, cx + 10, y + 22],
           fill=INK, width=2)
    d.text((x + 224, y + 3), "M5.0", font=bf(16), fill=INK)


def scene_school(d, x, y, w, h):
    d.polygon([(x + 6, y + 11), (x + 32, y + 3), (x + 58, y + 11)], fill=NAVY)
    d.rectangle([x + 8, y + 11, x + 56, y + 22], fill=LIGHT, outline=INK,
                width=1)
    d.rectangle([x + 28, y + 15, x + 36, y + 22], fill=INK)
    cx, cy = x + 108, y + 11
    d.ellipse([cx - 30, cy - 5, cx - 4, cy + 8], fill=AMBER)
    d.ellipse([cx - 14, cy - 10, cx + 16, cy + 8], fill=AMBER)
    d.ellipse([cx + 4, cy - 5, cx + 30, cy + 8], fill=AMBER)
    d.rectangle([cx - 28, cy + 3, cx + 28, cy + 8], fill=AMBER)
    d.text((x + 172, y + 4), "7 KILLED", font=bf(13), fill=RED)


def scene_reflection(d, x, y, w, h):
    d.rectangle([x + 10, y + 9, x + 62, y + 22], fill=LIGHT, outline=INK,
                width=2)
    d.rectangle([x + 26, y + 6, x + 46, y + 9], fill=INK)
    d.rectangle([x + 76, y + 5, x + 81, y + 19], fill=RED)
    d.rectangle([x + 88, y + 5, x + 93, y + 19], fill=RED)
    d.text((x + 112, y + 4), "VOTE SUN 29 NOV", font=bf(13), fill=RED)


def scene_protest(d, x, y, w, h):
    for i, cx in enumerate((x + 22, x + 52, x + 82, x + 112, x + 142)):
        d.ellipse([cx - 6, y + 5, cx + 6, y + 13],
                  fill=INK if i % 2 == 0 else NAVY)
        d.rectangle([cx - 8, y + 14, cx + 8, y + 22], fill=LIGHT,
                    outline=INK, width=1)
    d.line([x + 168, y + 2, x + 168, y + 12], fill=INK, width=2)
    d.rectangle([x + 168, y + 2, x + 204, y + 11], fill=NAVY)
    for k in range(6):
        a = math.radians(k * 60)
        d.ellipse([x + 186 + 7 * math.cos(a) - 1, y + 6 + 5 * math.sin(a) - 1,
                   x + 186 + 7 * math.cos(a) + 1, y + 6 + 5 * math.sin(a) + 1],
                  fill=AMBER)


def scene_parade(d, x, y, w, h):
    for cx, col in ((x + 26, RED), (x + 76, NAVY), (x + 126, AMBER)):
        d.ellipse([cx - 16, y + 1, cx + 16, y + 15], fill=col)
        d.polygon([(cx - 4, y + 15), (cx + 4, y + 15), (cx, y + 19)],
                  fill=col)
        d.line([cx, y + 19, cx, y + 23], fill=INK, width=1)
    d.text((x + 168, y + 4), "100TH PARADE", font=bf(14), fill=INK)


def scene_football(d, x, y, w, h):
    cx, cy = x + 52, y + 12
    d.ellipse([cx - 36, cy - 9, cx + 36, cy + 9], fill=BROWN)
    d.line([cx - 18, cy, cx + 18, cy], fill=PAPER, width=2)
    for dx in (-10, -3, 4, 11):
        d.line([cx + dx, cy - 4, cx + dx, cy + 4], fill=PAPER, width=2)
    gx = x + 150
    d.line([gx, y + 2, gx, y + 22], fill=INK, width=3)
    d.line([gx + 40, y + 2, gx + 40, y + 22], fill=INK, width=3)
    d.line([gx, y + 4, gx + 40, y + 4], fill=INK, width=3)
    d.text((x + 214, y + 3), "45\u20130", font=bf(16), fill=INK)


def scene_flask(d, x, y, w, h):
    d.polygon([(x + 22, y + 2), (x + 38, y + 2), (x + 38, y + 9),
               (x + 56, y + 22), (x + 4, y + 22), (x + 22, y + 9)],
              fill=LIGHT, outline=INK, width=2)
    d.polygon([(x + 14, y + 16), (x + 46, y + 16), (x + 52, y + 22),
               (x + 8, y + 22)], fill=OCEAN)
    tx = x + 84
    d.rectangle([tx, y + 3, tx + 12, y + 22], fill=PAPER, outline=INK,
                width=1)
    d.rectangle([tx + 2, y + 14, tx + 10, y + 20], fill=OCEAN)
    d.text((x + 122, y + 4), "0.0 \u00b5g/m\u00b3", font=bf(13), fill=INK)
    d.text((x + 216, y + 5), "NO RISE", font=bf(12), fill=LEAF)


def scene_gavel(d, x, y, w, h):
    d.polygon([(x + 14, y + 16), (x + 62, y + 4), (x + 68, y + 12),
               (x + 20, y + 23)], fill=BROWN, outline=INK, width=1)
    d.polygon([(x + 58, y + 2), (x + 76, y - 2), (x + 80, y + 8),
               (x + 62, y + 12)], fill=BROWN, outline=INK, width=1)
    d.rectangle([x + 92, y + 16, x + 132, y + 21], fill=NAVY)
    d.rectangle([x + 88, y + 21, x + 136, y + 23], fill=NAVY)
    d.text((x + 158, y + 4), "18\u20133", font=bf(16), fill=RED)


def scene_flags(d, x, y, w, h):
    cols = [NAVY, RED, AMBER, OCEAN, LEAF, NAVY, RED, AMBER]
    for i, col in enumerate(cols):
        fx = x + 8 + i * 24
        d.line([fx, y + 2, fx, y + 22], fill=INK, width=2)
        d.polygon([(fx, y + 2), (fx + 18, y + 6), (fx, y + 10)], fill=col)
    d.text((x + 208, y + 4), "8 NATIONS", font=bf(13), fill=INK)


SCENES = [scene_drones, scene_ballot, scene_parliament, scene_quake,
          scene_school, scene_reflection, scene_protest, scene_parade,
          scene_football, scene_flask, scene_gavel, scene_flags]

# ---------------------------------------------------------------- data
# Condensed from stories.md; figures and fragile-date wording follow its
# notes exactly: L1 "overnight into Saturday" (attack began 18:00 Nov 27);
# L6 reflection day only, vote is Sunday; L10 results released Saturday,
# blast was Wednesday; L12 the election did not happen; L9 no rank.

LEADS = [
    ("1 \u00b7 UKRAINE \u00b7 WAR",
     "1,246 DRONES DOWNED; AT LEAST 10 KILLED",
     "Near-record swarm overnight into Saturday; 462 approached Moscow; "
     "strikes hit Kyiv and Nizhyn.", "AP, Ukrinform", "CONFIRMED"),
    ("2 \u00b7 TAIWAN \u00b7 ELECTIONS",
     "DPP DOUBLES TO 10 SEATS; NUCLEAR VOTE PASSES",
     "KMT 11, DPP 10, independent 1 of 22 mayor races; referendum No. 22 "
     "passed, 62.79% turnout.", "Focus Taiwan", "CONFIRMED"),
    ("3 \u00b7 VICTORIA \u00b7 ELECTIONS",
     "CONSERVATIVES WIPE OUT LABOR IN VICTORIA",
     "Coalition projected at least 49 of 88 seats; Labor down to ~5, "
     "ending 12 years of rule.", "Reuters, Nikkei", "CONFIRMED"),
    ("4 \u00b7 LOS ANGELES, USA \u00b7 DISASTER",
     "MAGNITUDE 5.0 QUAKE SHAKES LOS ANGELES",
     "Struck 09:30 PT off Manhattan Beach; 40+ aftershocks, largest 4.5; "
     "no major damage.", "CNN, AP", "CONFIRMED"),
    ("5 \u00b7 KUNAR \u00b7 DISASTER",
     "BLAST NEAR SCHOOL KILLS 7 PUPILS",
     "Accidental blast at an explosives store near Shagai school; up to 99 "
     "injured. Not an attack.", "Dawn, Reuters", "CONFIRMED"),
    ("6 \u00b7 SPAIN \u00b7 ELECTIONS",
     "SPAIN'S DAY OF REFLECTION BEFORE SUNDAY VOTE",
     "Campaigning banned on the quiet day; polls project PP+Vox could "
     "cross 176 seats. Vote Sunday.", "247 News Agency", "REPORTED"),
    ("7 \u00b7 TBILISI \u00b7 PROTEST",
     "TENS OF THOUSANDS RALLY FOR EU IN TBILISI",
     "Second anniversary of shelved EU talks; marchers demand fresh "
     "elections and freed detainees.", "Arab News", "CONFIRMED"),
    ("8 \u00b7 NEW YORK, USA \u00b7 CULTURE",
     "POSTPONED MACY'S PARADE GETS SATURDAY DO-OVER",
     "100th parade, delayed by Thursday's storm, steps off with 100 "
     "balloons and 1,000 clowns.", "AP", "CONFIRMED"),
    ("9 \u00b7 COLUMBUS, OHIO \u00b7 SPORT",
     "OHIO STATE CRUSHES MICHIGAN 45\u20130",
     "Biggest margin in rivalry history; first shutout since 1962; "
     "Jackson 170 yards, 3 touchdowns.", "Ohio State", "CONFIRMED"),
    ("10 \u00b7 IOWA, USA \u00b7 ENVIRONMENT",
     "EPA: NO LEAD RISE AFTER IOWA DETONATION",
     "First results released Saturday: no lead detected in drinking "
     "water; air lead 0.0 for 30 hours.", "EPA, Reuters", "OFFICIAL"),
    ("11 \u00b7 HAMBURG \u00b7 LAW",
     "UN COURT REJECTS ARGENTINA'S FALKLANDS BID",
     "Tribunal rules 18\u20133: Sea Lion oil drilling can proceed; UK says "
     "no drilling before Mar 2027.", "UN News, Reuters", "CONFIRMED"),
    ("12 \u00b7 MIDDLE EAST \u00b7 DIPLOMACY",
     "EIGHT NATIONS URGE PALESTINIAN ELECTIONS",
     "Joint call for votes by early 2027 after Abbas postponed the "
     "legislative poll due Saturday.", "Reuters", "OFFICIAL"),
]

BRIEFS = [
    ("Canary Islands: death toll from Friday's migrant boat rises to 14, "
     "minister confirms; 84 survivors ashore.", "Daily Sabah", "CONFIRMED"),
    ("EU delays plug-in hybrid emissions rating update to 1 Jan 2030; it "
     "was due 29 Nov.", "Reuters", "CONFIRMED"),
    ("Iran urges Iraq to reject US interference in cross-border trade "
     "after border-post closures.", "Reuters", "CONFIRMED"),
    ("India's monthly report, out Saturday: inflation may pick up on "
     "weather and supply worries.", "Reuters", "OFFICIAL"),
    ("US Supreme Court set to hear AR-15 ban cases on Wednesday 2 Dec; "
     "ruling expected by June.", "Reuters", "REPORTED"),
    ("DWP confirms Thursday's outage was a deliberate cyberattack; "
     "services still offline Saturday.", "Reuters", "OFFICIAL"),
    ("Adobe said Saturday Black Friday online sales totalled $13.1bn "
     "final, up 11.1% on last year.", "Reuters", "REPORTED"),
    ("Brentford humiliate Man Utd 4\u20130 at Old Trafford; Pochettino's "
     "first home game in charge.", "Reuters", "CONFIRMED"),
    ("NZ bowled out for 356; India close day two on 116/6, trailing by "
     "240, in Christchurch.", "ESPNcricinfo", "CONFIRMED"),
    ("Trump calls flooded East Potomac golf course an \u201cact of God\u201d; "
     "CNN saw only minor flooding.", "CNN", "REPORTED"),
    ("Marches across France largely peaceful; turnout sharply down \u2014 "
     "44,500 counted nationwide.", "Reuters", "CONFIRMED"),
    ("Earliest known cannabis high found in a Siberian tomb, ~2,800 years "
     "ago, study in Science says.", "Phys.org", "REPORTED"),
    ("Notre Dame 52\u201317 Syracuse; Miami 45\u201311 Boston College; "
     "Kentucky 24\u201321 Louisville; Clemson 21\u201317 S. Carolina.",
     "Bleacher Report", "CONFIRMED"),
    ("Real Madrid lose 1\u20132 to Alav\u00e9s; Bayern draw 0\u20130 with "
     "Hamburg; Inter 4\u20130 Genoa; Paderborn 8\u20131 Schalke.", "AP",
     "CONFIRMED"),
    ("Three USC band members arrested before the UCLA game; USC win "
     "45\u201310 at the Rose Bowl.", "NY Post", "CONFIRMED"),
    ("State funeral for ex-deputy president Phumzile Mlambo-Ngcuka, 71, "
     "in the Eastern Cape.", "The Citizen", "REPORTED"),
    ("Cargo ship MV Marsa Virgo hijacked off Yemen, then freed the same "
     "day; crew safe.", "Arab News", "CONFIRMED"),
    ("VAR debuts in Zimbabwean domestic football in the Chibuku Super Cup "
     "final at Kwekwe.", "ZBC News", "CONFIRMED"),
    ("Karthigai Deepam lit at Thiruparankundram hill at 5pm, first time "
     "in decades, under court order.", "The Hindu", "CONFIRMED"),
    ("AI teaches a 5-ton loader acrobatics \u2014 two-wheel balancing and "
     "soft landings, Science Robotics says.", "Tech Xplore", "REPORTED"),
    ("Springboks reshuffle team for Sunday's Nations final vs France: de "
     "Villiers starts at No 8.", "The South African", "CONFIRMED"),
    ("Braves re-sign Mauricio Dub\u00f3n for 3 years, $30m, and sign Tyler "
     "Mahle for 2 years, $40m.", "Reuters", "CONFIRMED"),
    ("Oxford study: the hippocampus helps people infer new relationships "
     "from familiar patterns.", "Medical Xpress", "REPORTED"),
    ("DMK backs delimitation bills; INDIA bloc opposes; President Murmu "
     "recommends the bill to Lok Sabha.", "The Wire", "CONFIRMED"),
]

EXCLUDED = (
    "NZ hung parliament \u00b7 Canary boat rescued, 8 dead \u00b7 Mashaba "
    "elected Joburg mayor \u00b7 Spain campaign closes \u00b7 Wall Street "
    "Black Friday rally \u00b7 UN hunger report \u00b7 Canada Bill 21 ruling "
    "\u00b7 Cloud One hack reported \u00b7 Karachi toll reaches 8 \u00b7 DWP "
    "services go offline \u00b7 Steelers 27\u20135 Broncos \u2014 all Fri 27 Nov "
    "\u00b7 Thanksgiving nor'easter \u2014 Thu 26 Nov \u00b7 Macy's parade "
    "postponed \u2014 Thu 26 Nov \u00b7 Cairo tanker fire, 31 dead \u2014 Wed 25 Nov"
)

FOOTER_LINE = ("Every story here happened, or was first reported, on "
               "Saturday 28 November 2026 (local time where it happened). "
               "Pictures drawn in code, not photos.")

LEGEND = ("BADGES \u2014 CONFIRMED: 2+ outlets \u00b7 OFFICIAL: on the "
          "record \u00b7 REPORTED: one outlet \u00b7 CLAIM: one side's word")

SUBHEAD = ("UKRAINE: 1,246 DRONES DOWNED  \u00b7  TAIWAN VOTES AS DPP "
           "DOUBLES TO 10  \u00b7  VICTORIA LANDSLIDE ENDS 12 YEARS OF LABOR")


# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)
    span = PAGE - 2 * EDGE
    x0 = EDGE

    # --- masthead ---
    d.text((x0, 8), "THE WORLD IN ONE DAY", font=bf(23), fill=INK)
    d.text((x0, 34), "SATURDAY, 28 NOVEMBER 2026", font=bf(44), fill=INK)
    d.text((x0, 82), "36 STORIES  \u00b7  14 REGIONS  \u00b7  14 FIELDS",
           font=bf(15), fill=INK)
    d.rectangle([x0, 102, PAGE - EDGE, 104], fill=INK)
    d.rectangle([x0, 106, PAGE - EDGE, 107], fill=INK)

    # --- red three-story strip ---
    strip_y = 112
    d.rectangle([x0, strip_y, PAGE - EDGE, strip_y + 28], fill=RED)
    sfont = bf(13)
    while (d.textlength(SUBHEAD, font=sfont) > span - 16
           and sfont.size > 8):
        sfont = bf(sfont.size - 1)
    sw = d.textlength(SUBHEAD, font=sfont)
    print("strip font size:", sfont.size, "width:", round(sw))
    d.text(((PAGE - sw) / 2, strip_y + 7), SUBHEAD, font=sfont, fill=PAPER)

    # --- lead grid: 3 columns x 4 rows, rows sized to their tallest card
    gap = 6
    col_w = (span - 2 * gap) // 3
    pad = 8
    inner = col_w - 2 * pad
    tag_f, head_f, sum_f, src_f = bf(10), bf(15), rf(12), rf(10)

    cards = []
    for tag, head, summ, src, badge in LEADS:
        hl = wrap_lines(d, head, head_f, inner)
        sl = wrap_lines(d, summ, sum_f, inner)
        assert len(hl) <= 2, f"headline overflows: {head}"
        assert len(sl) <= 2, f"summary overflows: {summ}"
        height = 50 + len(hl) * 15 + len(sl) * 13
        cards.append((tag, hl, sl, src, badge, height))

    row_h = [max(cards[r * 3 + c][5] for c in range(3)) for r in range(4)]
    grid_y = 146
    print("row heights:", row_h, "grid ends at",
          grid_y + sum(row_h) + 3 * gap)

    cy = grid_y
    for r in range(4):
        cx = x0
        for c in range(3):
            i = r * 3 + c
            tag, hl, sl, src, badge, _ = cards[i]
            rh = row_h[r]
            d.rectangle([cx, cy, cx + col_w, cy + rh],
                        outline=(150, 150, 150), width=1)
            d.rectangle([cx + 1, cy + 1, cx + col_w - 1, cy + 25], fill=BAND)
            SCENES[i](d, cx + 8, cy + 2, col_w - 16, 24)
            tag_y = cy + 29
            d.text((cx + pad, tag_y), tag, font=tag_f, fill=RED)
            badge_left = draw_badge(d, cx + col_w - pad, tag_y - 1, badge)
            shown = src
            while True:
                swd = d.textlength(shown, font=src_f)
                tag_w = d.textlength(tag, font=tag_f)
                if pad + tag_w + 8 + swd + 6 <= badge_left - cx:
                    break
                if "," in shown:
                    shown = shown.split(",")[0]
                    continue
                shown = ""
                swd = 0
                break
            if shown:
                d.text((badge_left - 6 - swd, tag_y + 1), shown, font=src_f,
                       fill=GREY)
            hy = cy + 43
            for j, line in enumerate(hl):
                d.text((cx + pad, hy + j * 15), line, font=head_f, fill=INK)
            sy = hy + len(hl) * 15 + 2
            for j, line in enumerate(sl):
                d.text((cx + pad, sy + j * 13), line, font=sum_f, fill=INK)
            cx += col_w + gap
        cy += row_h[r] + gap
    grid_end = cy - gap

    # --- briefs ---
    by = grid_end + 10
    d.text((x0, by), "THE REST OF THE DAY \u2014 24 BRIEFS", font=bf(15),
           fill=INK)
    lf = bf(10)
    lw = d.textlength(LEGEND, font=lf)
    d.text((PAGE - EDGE - lw, by + 3), LEGEND, font=lf, fill=GREY)
    by += 24
    d.rectangle([x0, by, PAGE - EDGE, by + 1], fill=INK)
    by += 6

    brief_f = rf(12)
    bcol_w = (span - 16) // 2
    rows = 12
    wrapped = []
    for text, src, badge in BRIEFS:
        full = f"{text}  \u2014 {src} \u00b7 {badge}"
        lines = wrap_lines(d, full, brief_f, bcol_w - 18)
        assert len(lines) <= 2, f"brief overflows: {full}"
        wrapped.append(lines)
    briefs_end = by + rows * 24
    print("briefs end at", briefs_end)
    for idx, lines in enumerate(wrapped):
        col, row = divmod(idx, rows)
        bx = x0 + col * (bcol_w + 16)
        bty = by + row * 24
        d.text((bx, bty), f"{idx + 1}.", font=bf(11), fill=RED)
        for j, line in enumerate(lines):
            d.text((bx + 20, bty + j * 13), line, font=brief_f, fill=INK)

    # --- DATE CHECK footer ---
    fy = briefs_end + 6
    excl = wrap_lines(d, EXCLUDED, rf(11), span - 20)
    fh = 20 + len(excl) * 13 + 6
    print("footer lines:", len(excl), "footer ends at", fy + fh)
    d.rectangle([x0, fy, PAGE - EDGE, fy + fh], fill=RED)
    d.text((x0 + 10, fy + 4),
           "DATE CHECK \u2014 LEFT OUT AS EARLIER DAYS' NEWS:",
           font=bf(12), fill=PAPER)
    for j, line in enumerate(excl):
        d.text((x0 + 10, fy + 20 + j * 13), line, font=rf(11), fill=PAPER)
    ly = fy + fh + 4
    fl = wrap_lines(d, FOOTER_LINE, rf(10), span)
    for j, line in enumerate(fl):
        d.text((x0, ly + j * 12), line, font=rf(10), fill=INK)
    print("page ends at", ly + len(fl) * 12)
    assert ly + len(fl) * 12 <= PAGE - 4, "page overflow"

    img.save(OUT, optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    build()
