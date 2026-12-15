# Snoutfit Dog Pattern — Claude Skill

[![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/chickenoid-snoutfit-dog-pattern/badge)](https://www.skillsdirectory.com/skills/chickenoid-snoutfit-dog-pattern)

**Custom-fit dog clothes sewing patterns, drafted by Claude from three measurements.**

Tell Claude your dog's chest, neck and back length, pick a style, and get a pattern drafted to
*your* dog — not S/M/L. Works for hoodies, T-shirts, tanks, vests and button-up shirts, with
breed-aware shaping for Frenchies, dachshunds, greyhounds, pugs, corgis and 20+ more breeds.

> "Make me a hoodie pattern for my French bulldog — chest 20 in, neck 14 in, back 13 in."

![Hoodie pattern preview for a French bulldog](docs/example-preview.png)

Claude replies with:

- a pattern preview and a sketch of the finished garment
- fit checks (neckline length, armhole, sleeve-cap ease)
- how much fabric to buy and a materials list
- a link to the full-scale **printable PDF** (US Letter or A4, tiled for a home printer, seam
  allowance, notches, 2" test square, cutting list) plus **SVG / DXF** for Cricut-style cutters,
  plotters and garment CAD

Powered by the Snoutfit pattern engine → **https://snoutfit-patterns.onrender.com**
(you can also use the site directly, no Claude needed).

## Install

### Claude app (claude.ai, desktop, mobile)

1. Download **`snoutfit-dog-pattern.zip`** from the [latest release](../../releases/latest).
2. In Claude: **Settings → Capabilities → Skills → Upload skill**, choose the zip.
3. Make sure code execution is turned on (same settings page).
4. Ask Claude for a dog clothes pattern.

### Claude Code — one-line install

macOS / Linux:

```bash
D=~/.claude/skills/snoutfit-dog-pattern; U=https://raw.githubusercontent.com/Chickenoid/snoutfit-dog-pattern-skill/main/snoutfit-dog-pattern; mkdir -p $D/scripts && curl -fsSL $U/SKILL.md -o $D/SKILL.md && curl -fsSL $U/scripts/preview.py -o $D/scripts/preview.py
```

Windows (PowerShell):

```powershell
$d="$HOME\.claude\skills\snoutfit-dog-pattern"; $u="https://raw.githubusercontent.com/Chickenoid/snoutfit-dog-pattern-skill/main/snoutfit-dog-pattern"; New-Item -ItemType Directory -Force "$d\scripts" | Out-Null; iwr "$u/SKILL.md" -OutFile "$d\SKILL.md"; iwr "$u/scripts/preview.py" -OutFile "$d\scripts\preview.py"
```

Then restart Claude Code and ask for a dog clothes pattern.

### Without Claude

The script runs on its own (Python 3, no extra packages):

```bash
python snoutfit-dog-pattern/scripts/preview.py --chest 20 --neck 14 --back 13 --units in --style hoodie --breed french-bulldog
```

## How to measure your dog

| | |
|---|---|
| **Chest** | Widest part of the ribcage, just behind the front legs |
| **Neck** | Where a collar sits |
| **Back length** | Base of the neck to base of the tail, along the spine |

Measure standing, soft tape, two fingers of room.

## Styles

| Style | Good for | Fabric |
|---|---|---|
| `hoodie` | Everyday warmth | French terry, sweatshirt fleece |
| `tshirt` | Light layer, sun cover | Cotton-spandex jersey |
| `tank` | Summer, dogs that hate sleeves | Jersey |
| `vest` | Button-front coat | Polar fleece, quilted |
| `shirt` | Collar + placket, dressy | Flannel, gingham |

Making several sizes to sell? Pass up to 8 sizes at once and the engine grades the range.

## Privacy

The script sends only the measurements and style options to the Snoutfit server to draft the
pattern. No account, no personal data.

## License

The skill files in this repo are MIT licensed. The Snoutfit pattern engine and the patterns it
produces are © Snoutfit, all rights reserved.

---

*Keywords: dog clothes pattern, dog hoodie pattern, dog sweater sewing pattern, custom dog coat,
pet clothing pattern, French bulldog clothes, dachshund sweater, greyhound coat, Claude skill,
Claude Code skill, Agent Skills.*
