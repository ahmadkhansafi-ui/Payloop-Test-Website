#!/usr/bin/env python3
"""Capture per-section screenshots of the Payloop homepage with headless Chrome.

Strategy: Chrome only screenshots the viewport, so we (1) measure each section's
isolated height in a single --dump-dom pass, then (2) screenshot each section in
isolation with the window sized to that height. No image cropping needed.
"""
import json, os, re, subprocess, sys

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = os.path.dirname(os.path.abspath(__file__))
INDEX = "file://" + os.path.join(SITE, "index.html")
OUT = os.path.abspath(os.path.join(SITE, "..", ".tmp", "screenshots"))
WIDTH = 1440
SCALE = 2          # retina-crisp output
PAD = 6            # safety so nothing clips at the seam

# spec section id -> output filename (S1..S13, in order)
SECTIONS = [
    ("s1",  "01-hero"),
    ("s2",  "02-press-marquee"),
    ("s3",  "03-payroll"),
    ("s4",  "04-ai-workflows"),
    ("s5",  "05-hr-onboarding"),
    ("s6",  "06-benefits"),
    ("s7",  "07-customer-pullquote"),
    ("s8",  "08-chip-grid"),
    ("s9",  "09-stat-bar"),
    ("s10", "10-pricing-tease"),
    ("s11", "11-get-started-steps"),
    ("s12", "12-help-tiles"),
    ("s13", "13-footer"),
]

COMMON = [
    "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
    "--force-color-profile=srgb", "--virtual-time-budget=8000",
]


def run(args):
    return subprocess.run([CHROME] + args, capture_output=True, text=True, timeout=120)


def measure():
    # MUST measure at the final render width so responsive reflow matches the shot
    r = run(COMMON + [f"--window-size={WIDTH},2000", "--dump-dom", INDEX + "?measure=1"])
    m = re.search(r"PLMEAS=(\{.*?\})=ENDPLMEAS", r.stdout)
    if not m:
        sys.exit("Could not read section heights from --dump-dom output.")
    return json.loads(m.group(1))


def shoot(sid, name, height):
    h = int(height) + PAD
    out = os.path.join(OUT, name + ".png")
    n = sid[1:]  # 's3' -> '3'
    run(COMMON + [
        f"--force-device-scale-factor={SCALE}",
        f"--window-size={WIDTH},{h}",
        f"--screenshot={out}",
        f"{INDEX}?only={n}",
    ])
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Measuring section heights...")
    heights = measure()
    print("Capturing 13 sections ->", OUT)
    for sid, name in SECTIONS:
        h = heights.get(sid, 900)
        path = shoot(sid, name, h)
        ok = os.path.exists(path) and os.path.getsize(path) > 0
        print(f"  {'OK ' if ok else 'ERR'} {name}.png  (css {WIDTH}x{int(h)+PAD})")
    print("done.")


if __name__ == "__main__":
    main()
