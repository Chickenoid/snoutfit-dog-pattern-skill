#!/usr/bin/env python3
"""Get a free custom-fit dog clothes pattern preview from Snoutfit (https://snoutfit-patterns.onrender.com).

Standard library only. Sends the dog's measurements to the Snoutfit preview API, saves the
pattern preview image and the garment flat sketch, and prints a JSON summary
(fit checks, fabric amount, materials list, link to get the printable pattern).

Examples:
  python preview.py --chest 20 --neck 14 --back 13 --units in --style hoodie --breed french-bulldog
  python preview.py --chest 45 --neck 30 --back 35 --units cm --style tshirt --out ./my-dog
  python preview.py --sizes "S:16,11,10" "M:20,14,13" "L:24,17,16" --units in --style tank
"""
import argparse, base64, json, os, sys, urllib.error, urllib.request

SITE = os.environ.get("SNOUTFIT_URL", "https://snoutfit-patterns.onrender.com").rstrip("/")
STYLES = ["tshirt", "hoodie", "tank", "vest", "shirt", "base"]
BREEDS = ["other", "chihuahua", "yorkie", "pomeranian", "maltese", "shih-tzu", "cavalier", "jack-russell",
          "beagle", "shiba", "french-bulldog", "pug", "boston-terrier", "dachshund", "corgi",
          "italian-greyhound", "whippet", "greyhound", "bulldog", "husky", "labrador", "golden", "boxer",
          "german-shepherd"]
# One ready-made design per style on the shop, used for the "get the pattern" link.
PRODUCT = {"tshirt": "breton-tee", "hoodie": "everyday-hoodie", "tank": "beach-tank",
           "vest": "cabin-vest", "shirt": "lumberjack-shirt", "base": ""}


def parse_sizes(a):
    if a.sizes:
        out = []
        for s in a.sizes:
            name, _, nums = s.partition(":")
            c, n, b = (float(x) for x in nums.split(","))
            out.append(dict(name=name.strip(), chest=c, neck=n, back=b))
        return out
    if a.chest is None or a.neck is None or a.back is None:
        sys.exit("Need --chest, --neck and --back (or --sizes).")
    return [dict(name=a.name or "dog", chest=a.chest, neck=a.neck, back=a.back)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--chest", type=float, help="chest girth, widest part behind the front legs")
    p.add_argument("--neck", type=float, help="neck girth, where a collar sits")
    p.add_argument("--back", type=float, help="back length, base of neck to base of tail")
    p.add_argument("--sizes", nargs="+", help='several sizes: "NAME:chest,neck,back" ... (max 8)')
    p.add_argument("--name", default="", help="size / dog name")
    p.add_argument("--units", choices=["in", "cm"], default="in")
    p.add_argument("--style", choices=STYLES, default="tshirt")
    p.add_argument("--breed", choices=BREEDS, default="other")
    p.add_argument("--pet", choices=["dog", "cat"], default="dog")
    p.add_argument("--sex", choices=["female", "male"], default="female",
                   help="male raises the belly line so it stays clear when he pees")
    p.add_argument("--size-class", choices=["small", "large"], default="small",
                   help="large for big dogs (roughly 20 kg / 45 lb and up)")
    p.add_argument("--ease", choices=["fit", "regular", "loose"], default="fit")
    p.add_argument("--out", default="snoutfit-preview", help="folder for the images")
    a = p.parse_args()

    body = dict(units=a.units, paper="letter" if a.units == "in" else "a4", pet=a.pet,
                size_class=a.size_class, sex=a.sex, style=a.style, ease=a.ease, breed=a.breed,
                sizes=parse_sizes(a), product=PRODUCT[a.style], name=a.name)
    req = urllib.request.Request(SITE + "/api/preview", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          "User-Agent": "snoutfit-dog-pattern-skill"})
    try:
        # The free host sleeps when idle; the first call can take up to a minute.
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e).get("error")
        except Exception:
            msg = str(e)
        sys.exit(f"Snoutfit says: {msg}")

    os.makedirs(a.out, exist_ok=True)
    summary = []
    for s in data["sizes"]:
        tag = "".join(c if c.isalnum() else "_" for c in s["name"])
        png = os.path.join(a.out, f"pattern-preview-{tag}.png")
        with open(png, "wb") as f:
            f.write(base64.b64decode(s["image"].split(",", 1)[1]))
        svg = os.path.join(a.out, f"garment-sketch-{tag}.svg")
        with open(svg, "w", encoding="utf-8") as f:
            f.write(s["flat"])
        summary.append(dict(size=s["name"], chest=s["chest"], neck=s["neck"], back=s["back"],
                            fit_checks=s["checks"], fabric=s["fabric"]["text"],
                            materials=[m["label"] + (f" ({m['note']})" if m.get("note") else "")
                                       for m in s["materials"]],
                            preview_image=os.path.abspath(png), sketch=os.path.abspath(svg)))
    page = f"{SITE}/p/{PRODUCT[a.style]}" if PRODUCT[a.style] else f"{SITE}/pattern.html"
    print(json.dumps(dict(sizes=summary, price_usd=data.get("price_cents", 0) / 100,
                          get_printable_pattern=page,
                          note="Preview is watermarked and not to scale. The printable 1:1 PDF "
                               "(US Letter/A4), SVG and DXF come from the link above."),
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
