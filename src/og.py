"""OG image + touch icon for The Run: the back of a tour shirt, a list of dates, drawn in code. No brand marks."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("RUN_OUT", "/home/claude/run")
T = lambda n, s: ImageFont.truetype(f"{H}/ttf/{n}.ttf", s)
W, Hh = 1200, 630
BG, INK, HI, MUTED = (12, 11, 10), (240, 233, 220), (232, 255, 58), (163, 154, 140)
im = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(im)
dates = ["THU  BOISE", "FRI  SALT LAKE CITY", "SAT  DENVER", "MON  OMAHA", "TUE  DES MOINES", "WED  MINNEAPOLIS", "FRI  CHICAGO", "SAT  DETROIT", "SUN  COLUMBUS", "TUE  PITTSBURGH"]
for i, t in enumerate(dates):
    d.text((760, 70 + i * 48), t, font=T("ibm-plex-mono-latin-600-normal", 26), fill=INK if i % 3 else HI)
n_src = sys.argv[1] if len(sys.argv) > 1 else ""
d.text((60, 92), "COLD.FYI DEEP DIVE NO. 15", font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.text((56, 118), "THE", font=T("big-shoulders-display-latin-900-normal", 130), fill=INK)
d.text((56, 238), "RUN", font=T("big-shoulders-display-latin-900-normal", 130), fill=HI)
d.text((60, 412), "How touring works: the deals, the van,", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 452), "the settlement and who gets paid.", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 530), "RUN.COLD.FYI" + (f"  ·  {n_src} SOURCES" if n_src else ""), font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.rectangle([0, Hh - 6, W, Hh], fill=HI)
im.save(f"{OUT}/og.png", optimize=True)
ic = Image.new("RGB", (180, 180), BG); di = ImageDraw.Draw(ic)
di.rounded_rectangle([40, 14, 140, 166], 12, fill=HI)
di.ellipse([82, 24, 98, 40], fill=BG)
di.text((52, 70), "RUN", font=T("big-shoulders-display-latin-900-normal", 64), fill=BG)
ic.save(f"{OUT}/apple-touch-icon.png")
print("og ok")
