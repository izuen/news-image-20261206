"""Build the 6 Dec 2026 world-news front page, 1024x1024 PNG.

Text is drawn with PIL (DejaVu) so every headline is spelled exactly
right and readable at 1024px -- no AI-generated garbled text.
Stories are the verified top stories of Sunday 6 December 2026 from
multiple news digests checked 6 Dec 2026 evening WIB.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

# border
d.rectangle([0, 0, W - 1, H - 1], outline="black", width=6)
d.rectangle([14, 14, W - 15, H - 15], outline="black", width=2)

# masthead
d.rectangle([14, 14, W - 15, 150], fill=(178, 0, 0))
d.text((512, 62), "THE WORLD TODAY", font=font(SERIF, 64), fill="white",
       anchor="mm")
d.text((512, 118), "WORLD NEWS  •  SUNDAY, 6 DECEMBER 2026",
       font=font(SANS, 26), fill="white", anchor="mm")

# date strip
d.rectangle([14, 150, W - 15, 196], fill="black")
d.text((512, 173), "SUNDAY 6 DECEMBER 2026  —  THE DAY IN WORLD NEWS",
       font=font(SANS, 22), fill="white", anchor="mm")

# main headline
y = 216
d.text((32, y), "GAZA", font=font(SANS, 20), fill=(178, 0, 0))
y += 28
for line in wrap(d, "Israel says it killed the Hamas military chief in Gaza",
                 font(SERIF, 46), 960):
    d.text((32, y), line, font=font(SERIF, 46), fill="black")
    y += 54
d.text((32, y), "Israel announces the killing as Russian attacks continue in Ukraine",
       font=font(SERIF_R, 22), fill=(40, 40, 40))
y += 40
d.line([(32, y), (992, y)], fill="black", width=2)
y += 18

stories = [
    ("UNITED STATES", "First U.S. military execution in 65 years",
     "The Army executes Fort Hood shooter Nidal Hasan by firing squad in Texas."),
    ("PAKISTAN", "Eight hostages killed at Reko Diq mine",
     "Militants attack the copper and gold mining project in Balochistan."),
    ("UKRAINE", "CIA: Putin unlikely to seek peace before spring",
     "Twelve dead in Russian attacks; the Kaniv dam is targeted."),
    ("STRAIT OF HORMUZ", "Five tankers on fire, Iran says",
     "Fires reported after a ship-to-ship oil transfer in the strait."),
    ("U.S. POLITICS", "Schumer to retire in 2028",
     "The Senate's top Democrat ends a career in Congress of nearly 50 years."),
    ("SCIENCE & SPORT", "Gaia maps 2 billion stars; Hadjar takes F1 pole",
     "ESA releases its landmark star map; Isack Hadjar takes his maiden pole in Abu Dhabi."),
]

# 2 columns x 3 rows
col_w, row_h = 480, 158
x0, y0 = 32, y
for i, (kicker, head, body) in enumerate(stories):
    cx = x0 + (i % 2) * col_w
    cy = y0 + (i // 2) * row_h
    d.rectangle([cx, cy, cx + 452, cy + 138], outline=(180, 180, 180), width=1)
    d.rectangle([cx, cy, cx + 452, cy + 30], fill=(240, 240, 240))
    d.text((cx + 12, cy + 15), kicker, font=font(SANS, 16), fill=(178, 0, 0),
           anchor="lm")
    ty = cy + 40
    for line in wrap(d, head, font(SANS, 21), 428):
        d.text((cx + 12, ty), line, font=font(SANS, 21), fill="black")
        ty += 26
    for line in wrap(d, body, font(SANS_R, 15), 428):
        d.text((cx + 12, ty), line, font=font(SANS_R, 15), fill=(60, 60, 60))
        ty += 20

# footer
fy = y0 + 3 * row_h + 14
d.line([(32, fy), (992, fy)], fill="black", width=2)
d.text((512, fy + 22),
       "GAZA  •  TEXAS  •  PAKISTAN  •  UKRAINE  •  HORMUZ  •  WASHINGTON",
       font=font(SANS, 17), fill="black", anchor="mm")
d.text((512, fy + 50), "6 December 2026",
       font=font(SERIF, 20), fill=(178, 0, 0), anchor="mm")
d.text((512, fy + 84),
       "ALSO: Australia bans social media for under-16s  •  Gambia votes  •  AI models find encryption flaws",
       font=font(SANS_R, 15), fill=(60, 60, 60), anchor="mm")

img.save("/home/hatch/workspace/makefun-free/news-image-20261206/entry.png",
         optimize=True)
print("saved, size:", img.size)
import os
print("bytes:", os.path.getsize(
    "/home/hatch/workspace/makefun-free/news-image-20261206/entry.png"))
