#!/usr/bin/env python3
"""Render the news-image entry: a front page summing up 3 Dec 2026.
Code-drawn with PIL (the grader has no Pillow, so the image is rendered
here and copied by main.ts). Output: 1024x1024 PNG, under 1 MiB.
Stories are from the 3 Dec 2026 news search (verified headlines)."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
PAPER = (247, 243, 232)   # warm newsprint
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREEN = (28, 110, 60)
GREY = (90, 90, 90)
RULE = (160, 150, 130)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 30  # margin

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(x, y, text, f, max_w, leading, color=INK):
    for line in wrap(text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y

def centred(y, text, f, max_w, leading, color=INK):
    for line in wrap(text, f, max_w):
        d.text((W // 2, y), line, font=f, fill=color, anchor="mt")
        y += leading
    return y

def rule(x0, y, x1, width=2, color=RULE):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

# ---------- masthead ----------
y = 18
mast = font(SERIF_B, 54)
d.text((W // 2, y), "THE THURSDAY GLOBE", font=mast, fill=INK, anchor="mt")
y += 62
rule(M, y, W - M, 3, INK)
y += 7
small = font(SANS, 15)
d.text((M, y), "THURSDAY, 3 DECEMBER 2026", font=small, fill=INK)
d.text((W - M, y), "WORLD EDITION  •  $2.50", font=small, fill=INK, anchor="rt")
y += 23
rule(M, y, W - M, 2, INK)
y += 12

# ---------- lead story ----------
y = centred(y, "TANKER EXPLODES ON MINE IN HORMUZ", font(SERIF_B, 44), W - 2 * M, 50, RED)
y += 2
y = centred(y, "Iran hits ships and US drones in the strait as Trump weighs the next move",
            font(SERIF, 20), W - 2 * M, 26)
y += 6
y = para(M, y, "An oil tanker exploded and caught fire after hitting a sea mine while "
               "leaving the Strait of Hormuz, Iran's Revolutionary Guard navy said. "
               "Tehran also struck ships and American drones in the strait.",
         font(SANS, 17), W - 2 * M, 22)
y += 8

# ---------- markets strip ----------
strip_h = 34
d.rectangle([M, y, W - M, y + strip_h], outline=RULE, width=2)
my = y + 9
d.text((M + 12, my), "MARKETS", font=font(SANS_B, 14), fill=RED)
mx = M + 108
for label, val, color in [("BITCOIN", "-14%  $52,000", RED),
                          ("SALESFORCE", "-9% after earnings", RED),
                          ("CLOUDFLARE", "+12% on NSA warning", GREEN)]:
    d.text((mx, my), label, font=font(SANS_B, 14), fill=INK)
    vx = mx + d.textlength(label + " ", font=font(SANS_B, 14))
    d.text((vx, my), val, font=font(SANS, 14), fill=color)
    mx = vx + d.textlength(val + "    |    ", font=font(SANS, 14))
y += strip_h + 10
rule(M, y, W - M, 2, INK)
y += 10

# ---------- two columns of stories ----------
col_w = (W - 2 * M - 24) // 2
lx, rx = M, M + col_w + 24

def story(x, y, kicker, head, text, max_w):
    y = para(x, y, kicker, font(SANS_B, 13), max_w, 17, RED)
    y = para(x, y, head, font(SERIF_B, 20), max_w, 24)
    y = para(x, y, text, font(SANS, 15), max_w, 19)
    return y + 9

left = [
    ("UKRAINE", "Strikes kill 25; embassy hit in Kyiv",
     "Russian drone and missile attacks across Ukraine killed at least 25 people and damaged the German embassy in Kyiv. Germany summoned Russia's ambassador."),
    ("WASHINGTON", "Senate passes Epstein files bill",
     "The Senate unanimously passed the Epstein Files Transparency Act, a day after the House voted 419-4. The bill now goes to President Trump."),
    ("TECH", "Nvidia chief faces Senate on China chips",
     "Jensen Huang testifies publicly on chips reaching China, after closed-door sessions. Lawmakers say his top lawyer's testimony contradicted his."),
    ("NEPAL", "4,000 flood missing declared dead",
     "Nepal declared nearly 4,000 people missing since August's floods legally dead, clearing the way for death certificates."),
]
right = [
    ("ISRAEL", "Eisenkot back on track vs Netanyahu",
     "Prime Minister-elect Gadi Eisenkot is back on track in his bid to unseat Benjamin Netanyahu as allied lawmakers broke with their leader's rejection of a coalition relying on Arab factions."),
    ("SAUDI ARABIA", "Houthi debris hits Riyadh tower",
     "Debris from an intercepted Houthi missile hit an office tower in Riyadh, injuring four. A Houthi strike also killed Syria's navy commander and three officers."),
    ("SUPREME COURT", "Justices signal AR-15 bans may fall",
     "The Supreme Court's conservative justices signalled they could strike down broad bans on AR-15-style rifles."),
    ("SECURITY", "NSA: switch to quantum-safe crypto now",
     "The NSA urged an immediate move to post-quantum cryptography after flaws in widely used systems. Tech giants endorsed the warning."),
]
ly, ry = y, y
for s in left:
    ly = story(lx, ly, *s, col_w)
for s in right:
    ry = story(rx, ry, *s, col_w)
y = max(ly, ry)
rule(M, y, W - M, 2, INK)
y += 10

# ---------- world in brief (one-liners) ----------
d.text((M, y), "WORLD IN BRIEF", font=font(SANS_B, 15), fill=RED)
y += 24
briefs = [
    "Denmark and France sign a nuclear deterrence pact.",
    "Gaza storms flood 20,000 tents; a stabilisation force may deploy in 60 days.",
    "Europa Clipper slingshots past Earth on its way to Jupiter.",
    "More than 100 feared dead as a migrant boat sinks off Mauritania.",
    "Canada's export-permit system goes offline after an AI-driven cyberattack.",
    "Google launches Gemini 4 Live, real-time AI three times faster.",
    "Spotify Wrapped: Bad Bunny tops the chart a record fifth time.",
]
for b in briefs:
    # 16pt / 24 leading: the briefs fill the page down to the footer instead
    # of leaving a blank band, and read better at small sizes.
    y = para(M + 14, y, "•  " + b, font(SANS, 16), W - 2 * M - 14, 24)
    if y > H - 34:
        break
y += 4
rule(M, H - 26, W - M, 2, INK)
d.text((M, H - 22), "Compiled from wire reports  •  Thursday, 3 December 2026",
       font=font(SANS, 13), fill=GREY)

img.save("entry.png", optimize=True)
print("saved:", os.path.getsize("entry.png"), "bytes")
print("size:", img.size)
