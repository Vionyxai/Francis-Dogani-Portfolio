#!/usr/bin/env python3
"""
Builds index.html for francisdogani.com portfolio.

Reads template.html, replaces every {{TOKEN}} with a base64 data URI of the
matching file in assets/, and writes a single self-contained index.html.

Why single-file: the page must render with zero external requests. If an image
ever fails to load from a CDN or relative path, the page looks broken to an
agency that's evaluating him. Everything is inlined on purpose.

Run:  python3 build.py
"""

import base64
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(ROOT, "template.html")
OUTPUT = os.path.join(ROOT, "index.html")

# {{TOKEN}} in template.html  ->  file in assets/
ASSETS = {
    "HEADSHOT": "headshot_final2.jpg",       # hero photo, inside the free-throw lane frame

    # Selected Collaborations logos
    "LIFTOFF": "liftoff_sq.jpg",
    "KYRIE": "kyrieai_sq.jpg",
    "BLUEPRINTS": "blueprints_sq.jpg",
    "SAPHE": "saphe_sq.jpg",

    # Content grid thumbnails. Token = the Instagram post ID it links to.
    "DVlO_akjObc": "thumb_talkinghead.jpg",  # Talking Head
    "DacTARwtkw1": "thumb_kyrieai.jpg",      # Kyrie AI
    "DVqVYAdlzHB": "thumb_storytelling.jpg", # Storytelling
    "DWKt-BpjS54": "thumb_fitness.jpg",      # Fitness
    "DVc_AXSDLlC": "thumb_basketball.jpg",   # Basketball That Does Well
    "THUMB_SAPHE": "thumb_saphe.jpg",        # Saphe Clothing (still post, no play button)

    # "Off the Court & On It" lifestyle strip
    "LIFE_JUMPSHOT": "life_jumpshot.jpg",
    "LIFE_ROOFTOP": "life_rooftop.jpg",
    "LIFE_INTUIT": "life_intuit.jpg",
    "LIFE_FRANCHISE": "life_franchise.jpg",
}

# Post-build sanity checks. If one of these fails, something got broken —
# do NOT deploy. Fix it first.
CHECKS = [
    ("6 cards in the content grid",      lambda h: h.count('class="vcard"') == 6),
    ("5 play buttons (Saphe has none)",  lambda h: h.count('class="play"') == 5),
    ("Saphe card is still clickable",    lambda h: "/p/DaBJo3ZmthU/" in h),
    ("4 collaboration logos",            lambda h: h.count('class="collab"') == 4),
    ("4 lifestyle photos",               lambda h: h.count('class="lcard"') == 4),
    ("Instagram handle is _francis0_",   lambda h: "_francis0_" in h and "franchisefrancis" not in h),
    ("Email present",                    lambda h: "FrancisDogani0@gmail.com" in h),
    ("Location string",                  lambda h: "California, USA / Abroad" in h),
    ("Stat wording",                     lambda h: "Organic views in a month" in h),
    ("No unreplaced tokens",             lambda h: "{{" not in h),
]


def data_uri(filename):
    path = os.path.join(ROOT, "assets", filename)
    if not os.path.exists(path):
        sys.exit(f"ERROR: missing asset: assets/{filename}")
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


def main():
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()

    for token, filename in ASSETS.items():
        placeholder = "{{" + token + "}}"
        if placeholder not in html:
            sys.exit(f"ERROR: {placeholder} not found in template.html")
        html = html.replace(placeholder, data_uri(filename))

    failed = [name for name, check in CHECKS if not check(html)]
    if failed:
        for name in failed:
            print(f"FAIL  {name}")
        sys.exit("Build aborted — checks failed. Do not deploy.")

    for name, _ in CHECKS:
        print(f"OK    {name}")

    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\nBuilt index.html ({round(os.path.getsize(OUTPUT) / 1024)} KB)")


if __name__ == "__main__":
    main()
