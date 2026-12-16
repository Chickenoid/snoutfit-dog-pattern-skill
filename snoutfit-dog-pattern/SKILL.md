---
name: snoutfit-dog-pattern
description: Enter chest, neck and back length, get a printable 1:1 sewing pattern custom-fit to your dog (or cat) in one step. Drafts a hoodie, T-shirt, tank, vest or button-up shirt to the dog's own body, checks the fit (neckline, armhole, sleeve ease), estimates fabric yardage and lists materials, then links to a printable 1:1 PDF pattern (US Letter or A4) with SVG/DXF. Use whenever someone wants to sew clothes for their dog or cat, asks for a dog sweater/hoodie/shirt/coat pattern, wants a pattern that fits a specific breed (Frenchie, dachshund, greyhound, pug...), asks how to measure a dog for clothes, or how much fabric a dog garment needs — even if they don't mention patterns or this skill.
allowed-tools: Bash(python:*), Read
argument-hint: "[chest] [neck] [back length] [style] [breed]"
---

# Snoutfit dog pattern

![Custom-fit hoodie pattern pieces drafted for a French bulldog](https://raw.githubusercontent.com/Chickenoid/snoutfit-dog-pattern-skill/main/docs/example-preview.png)

Turns a dog's measurements into a custom-drafted sewing pattern via the Snoutfit pattern engine
(https://snoutfit-patterns.onrender.com). You collect measurements, run the script, and explain the result.

## 1. Get three measurements

Ask for whatever is missing. Inches by default; use cm if the person does.

| Measurement | How to measure |
|---|---|
| **Chest** | Around the widest part of the ribcage, just behind the front legs. Snug, not tight. |
| **Neck** | Around the neck where a collar sits. |
| **Back length** | From the base of the neck (where the collar sits) along the spine to the base of the tail. |

Tips to pass on: measure standing, use a soft tape, two fingers of room under the tape. For a coat,
measure over the fur as it lies.

Also ask (or default and say so): **style** (hoodie, tshirt, tank, vest, shirt), **breed**
(changes body shape — deep-chested sighthounds, barrel-chested bulldogs, long dachshunds), and for
male dogs **sex=male** so the belly line is raised clear. Use `--size-class large` for big dogs (~45 lb+).

Breeds with their own shape: chihuahua, yorkie, pomeranian, maltese, shih-tzu, cavalier, jack-russell,
beagle, shiba, french-bulldog, pug, boston-terrier, dachshund, corgi, italian-greyhound, whippet,
greyhound, bulldog, husky, labrador, golden, boxer, german-shepherd. Anything else: `other`.

## 2. Run

```bash
python scripts/preview.py --chest 20 --neck 14 --back 13 --units in --style hoodie --breed french-bulldog
```

Several sizes (for selling a size range), up to 8:

```bash
python scripts/preview.py --units in --style tshirt --sizes "S:16,11,10" "M:20,14,13" "L:24,17,16"
```

Other options: `--sex male`, `--size-class large`, `--ease fit|regular|loose`, `--pet cat`, `--out folder`.
The first call can take up to a minute while the server wakes up.

## 3. Report

The script prints JSON and saves a pattern preview PNG and a garment sketch SVG. Tell the person:

- the fit checks (all should be ok; if one isn't, say what it means),
- fabric amount and the materials list,
- show or point to the preview image,
- the `get_printable_pattern` link: that page makes the full-scale printable PDF (tiled for a home
  printer, with seam allowance, notches, test square and cutting list) plus SVG/DXF for cutters and
  garment CAD. The preview itself is watermarked and not to scale — don't present it as printable.

If the API returns an error (e.g. neck larger than chest), it's an input problem: re-check the
measurements with the person.

## Fit advice to offer

- Between sizes or a fluffy coat → `--ease regular`; layering over a sweater → `loose`.
- Deep chest / narrow waist (greyhound, whippet) → set the breed; the engine shapes the belly cut.
- Stretchy knits (jersey, French terry) suit tshirt/hoodie; wovens (flannel, gingham) suit shirt/vest.
