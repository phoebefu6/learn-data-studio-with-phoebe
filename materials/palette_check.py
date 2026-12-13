"""Palette check for learn-data-studio-with-phoebe (2026-12-13).
Colours read 2026-12-13: the Looker Studio product icon https://ssl.gstatic.com/analytics-lego/svg/ic_looker_studio.svg
fills #4285F4, #5E97F6, #AECBFA; the renamed Data Studio icon ic_data_studio.svg fills #4285F4 and #9AA0A6. All four
blues sit in the estate's most crowded family, so the primary is pushed to blue-violet: --indigo #716DB0 came out of
a CIEDE2000 grid search (hue 222-292, white text >= 4.6:1) as the colour farthest from every sibling --indigo while
>= 10 from the four named blues. The icon's light and mid blues stay as the band (#AECBFA) and a figure fill (#5E97F6).
Prints WCAG contrast for every text-on-fill pair, and CIEDE2000 Delta E of --indigo, the band and --indigo-deep
against every sibling course's --indigo.
Run: python3 materials/palette_check.py   (exit 1 if any required pair is under its floor)"""
import glob, os, re, sys
import numpy as np
from skimage.color import rgb2lab, deltaE_ciede2000

P = {
    "sky": "#AECBFA",        # --cyan: Looker Studio product icon light blue, sampled from ic_looker_studio.svg: masthead band, chips, washes. Ink text only.
    "sun": "#5E97F6",        # --sun: Looker Studio icon mid blue, sampled: figure fills only, ink text.
    "indigo": "#716DB0",     # --indigo: blue-violet primary (hue 244), white-text fills, links
    "deep": "#48448A",       # --indigo-deep: accent TEXT on white and tints
    "mid": "#8A86C6",        # --indigo-mid: borders and figure strokes only
    "soft": "#DBDAF3",       # --indigo-soft: soft fills with ink text
    "t50": "#F5F4FC",        # --indigo-50 tint
    "sky50": "#EAF1FE",      # --cyan-50: brand wash
    "ink": "#1B1A29",
    "muted": "#4A4858",
    "faint": "#C9C8D4",
    "hair": "#E9E8F1",
    "warm": "#F3A6C4",       # contrast (--amber/--clay slot): petal pink FILL with ink text only (cool family, no orange)
    "warmink": "#99245A",    # contrast TEXT
    "warm50": "#FDF0F5",
    "white": "#FFFFFF",
}

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

PAIRS = [  # (text, fill, floor, where)
    ("white", "indigo", 4.5, "masthead, buttons, verdict pill, prompt-box label"),
    ("white", "deep", 4.5, "agenda a1, deep fills in figures"),
    ("ink", "sky", 4.5, "agenda a4, sky fills in figures, chips"),
    ("ink", "warm", 4.5, "agenda a3, the warm highlighted thing in a figure"),
    ("ink", "soft", 4.5, "soft fills"),
    ("ink", "t50", 4.5, "agenda a2, tints"),
    ("ink", "white", 4.5, "body"),
    ("muted", "white", 4.5, "muted text"),
    ("muted", "t50", 4.5, "muted on tint"),
    ("muted", "sky50", 4.5, "muted on sky wash"),
    ("deep", "white", 4.5, "accent text"),
    ("deep", "t50", 4.5, "accent text on tint"),
    ("deep", "sky50", 4.5, "accent text on sky wash"),
    ("deep", "warm50", 4.5, "accent text on warm tint"),
    ("indigo", "white", 4.5, "links / --indigo text on white"),
    ("indigo", "t50", 3.0, "NOT USED: every --indigo text rule in style.css was swapped to --indigo-deep"),
    ("warmink", "white", 4.5, "warm text"),
    ("warmink", "warm50", 4.5, "warm text on warm tint"),
    ("ink", "warm50", 4.5, "ink on warm tint"),
    ("ink", "sky50", 4.5, "ink on sky wash"),
    ("white", "sky", 4.5, "FORBIDDEN pair, printed for the record"),
    ("ink", "sun", 4.5, "sun (Google green) fills in figures"),
    ("deep", "sky50", 4.5, "accent text on brand wash"),
    ("ink", "mid", 4.5, "ink on mid (if ever used as a fill)"),
    ("white", "mid", 4.5, "FORBIDDEN pair, printed for the record"),
    ("sky", "white", 3.0, "FORBIDDEN as text on white: sky band is a fill, wash or band beside ink"),
    ("mid", "white", 3.0, "mid as a figure stroke on white (non-text 3:1)"),
]

def lab(h):
    a = np.array([[[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]]])
    return rgb2lab(a)[0, 0]

def siblings():
    out = {}
    for f in glob.glob(os.path.expanduser("~/Documents/Claude_Work/github_repo/learn-*/assets/style.css")):
        name = f.split("/")[-3]
        if name == "learn-data-studio-with-phoebe":
            continue
        m = re.search(r"--indigo:\s*(#[0-9A-Fa-f]{6})", open(f, encoding="utf-8", errors="ignore").read())
        if m:
            out[name] = m.group(1).upper()
    return out

def main():
    bad = 0
    print("CONTRAST (text on fill)")
    for t, f, floor, where in PAIRS:
        v = cr(P[t], P[f])
        forbidden = where.startswith("FORBIDDEN")
        ok = v >= floor
        flag = "forbidden" if forbidden else ("ok" if ok else "FAIL")
        if not ok and not forbidden:
            bad += 1
        print(f"  {t:8s} on {f:7s} {P[t]} / {P[f]}  {v:5.2f}  {flag:9s} {where}")
    sib = siblings()
    print(f"\nCIEDE2000 vs {len(sib)} sibling --indigo values")
    for key in ("indigo", "sky", "deep"):
        L = lab(P[key])
        d = sorted((float(deltaE_ciede2000(L, lab(h))), n, h) for n, h in sib.items())
        print(f"  {key} {P[key]}: nearest " + "; ".join(f"{n} {h} {de:.1f}" for de, n, h in d[:4]))
    for n in ("learn-gcp-with-phoebe", "learn-bigquery-with-phoebe", "learn-dashboard-design-with-phoebe", "learn-business-intelligence-with-phoebe", "learn-gitlab-with-phoebe", "learn-stress-control-with-phoebe", "learn-meditation-with-phoebe"):
        if n in sib:
            print(f"  named sibling {n} {sib[n]}: indigo {float(deltaE_ciede2000(lab(P['indigo']), lab(sib[n]))):.1f}, "
                  f"sky {float(deltaE_ciede2000(lab(P['sky']), lab(sib[n]))):.1f}, deep {float(deltaE_ciede2000(lab(P['deep']), lab(sib[n]))):.1f}")
    print("\nREQUIRED PAIRS FAILING:", bad)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
