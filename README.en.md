<div align="center">

# MiniNote Cover Design

**A mint-teal tech cover generator for technical articles, knowledge bases and tutorials.**

[![License: MIT](https://img.shields.io/badge/License-MIT-0b887e.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.9%2B-157f9d.svg)
![Themes](https://img.shields.io/badge/Themes-9-7c4dff.svg)
![Output](https://img.shields.io/badge/Output-2560×1440%20Lossless%20WebP-0a8d70.svg)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-ffb23c.svg)

[中文](README.md) · [English](README.en.md)

<img src="assets/poster.webp" alt="MiniNote Cover Design poster" width="100%">

</div>

## What it is

**Give it a title, get a publish-ready 2560×1440 lossless WebP cover.**

MiniNote Cover Design packages a consistent tech visual system — saturated theme background, top tech decoration strip, oversized centered title, keyword chips, four side cards and six chapter step cards — into a JSON-driven HTML template and a headless-browser renderer. It ships with **9 full color themes** (three groups of three) and uses **mint-teal (`teal`) as the default** when no theme is specified.

It works both as an **Agent Skill** (read the article → extract copy → choose theme/icons → render → inspect → deliver) and as a standalone **CLI tool**.

## Preview

![Kimi K3.2 Flash cover example](examples/kimi-k3.2-flash.webp)

> Example config: [`examples/kimi-k3.2-flash.json`](examples/kimi-k3.2-flash.json)

## Color themes

The default theme is **mint-teal `teal`**. Eight additional themes — three groups of three in total — switch the entire system: background, typography, chips, cards, top symbols and icon accents, rather than only changing the background color.

| Mint-teal `teal` (default) | Ocean blue `ocean` | Nebula violet `violet` |
|:---:|:---:|:---:|
| [![teal](assets/themes/teal.webp)](assets/themes/teal.webp) | [![ocean](assets/themes/ocean.webp)](assets/themes/ocean.webp) | [![violet](assets/themes/violet.webp)](assets/themes/violet.webp) |
| **Sunset orange `sunset`** | **Forest green `forest`** | **Rose pink `rose`** |
| [![sunset](assets/themes/sunset.webp)](assets/themes/sunset.webp) | [![forest](assets/themes/forest.webp)](assets/themes/forest.webp) | [![rose](assets/themes/rose.webp)](assets/themes/rose.webp) |
| **Midnight black-gold `midnight`** | **Lemon gold `lemon`** | **Crimson red `crimson`** |
| [![midnight](assets/themes/midnight.webp)](assets/themes/midnight.webp) | [![lemon](assets/themes/lemon.webp)](assets/themes/lemon.webp) | [![crimson](assets/themes/crimson.webp)](assets/themes/crimson.webp) |

Set `"theme": "ocean"` in the config or pass `--theme ocean` on the CLI. When omitted, `teal` is used.

## Features

- **9 full color themes** — `teal`, `ocean`, `violet`, `sunset`, `forest`, `rose`, `midnight`, `lemon`, `crimson`; default is mint-teal.
- **Consistent series look** — every theme shares the same layout skeleton and adapts all colors together.
- **Oversized centered titles** — automatic sizing for mixed Chinese/English titles, with two-line wrapping for long Chinese titles.
- **Truly lossless output** — 1600×900 design canvas rendered at 1.6x to **2560×1440**, encoded as lossless WebP (`lossless=True, quality=100, method=6`).
- **JSON-driven** — change titles, tags, side cards, chapter steps and badge copy without touching HTML.
- **18 dual-tone icons × 8 color themes** — rounded linear icons in teal/blue/green with amber or coral accents.
- **Built-in size validation** — rendering fails if the output is not exactly 2560×1440.
- **Agent-friendly** — a complete [`SKILL.md`](SKILL.md) is included at the repository root.

## Quick start

### Requirements

- Python 3.9+
- Pillow (`pip install -r requirements.txt`)
- Chrome / Edge / Chromium installed locally

### Install

```bash
git clone https://github.com/cosolar/mininote-cover-design.git
cd mininote-cover-design
pip install -r requirements.txt
```

### Prepare fonts

For copyright reasons, the repository **does not bundle** these two fonts:

| File | Font | How to get it |
|---|---|---|
| `FZCuYuan-M03S.otf` | FounderType FZCuYuan (方正粗圆简体) | Obtain a license via [FounderType](https://www.foundertype.com/) |
| `FacetedSilkenDisplay.ttf` | Faceted Silken Display | [Mixfont notes](https://www.mixfont.com/blog/what-it-takes-to-generate-a-chinese-font) / [Maoken page](https://www.maoken.com/freefonts/63027.html) (free for personal and commercial use per author) |

Place them in `assets/fonts/` with the exact filenames, or point to any folder with `--font-dir`. JetBrains Mono Bold is bundled under the SIL Open Font License 1.1.

See [`assets/fonts/README.md`](assets/fonts/README.md) for details.

### Render a cover

```bash
python scripts/build_cover.py \
  --config examples/kimi-k3.2-flash.json \
  --out out/kimi-k3.2-flash.webp
```

Switch the theme (defaults to `teal` when neither config nor CLI specifies one):

```bash
python scripts/build_cover.py \
  --config examples/theme-gallery.json \
  --theme ocean \
  --out out/ocean.webp
```

With a custom font folder:

```bash
python scripts/build_cover.py \
  --config examples/skill-poster.json \
  --out out/poster.webp \
  --font-dir /path/to/fonts
```

If Chrome or Edge cannot be found automatically, set `CHROME_PATH` to the browser executable.

## Configuration

| Field | Purpose | Recommendation |
|---|---|---|
| `theme` | Cover theme, default `teal` | `teal` / `ocean` / `violet` / `sunset` / `forest` / `rose` / `midnight` / `lemon` / `crimson` |
| `kicker` | Small label above the title | `ENGLISH TOPIC · CATEGORY` |
| `title_en` | English main title | ≤ 12 characters |
| `title_cn` | Chinese main title | 6–10 characters |
| `subtitle` | One-line value proposition | 12–20 characters |
| `tags` | Keyword chips | Exactly 6, 2–5 characters each |
| `nodes` | Four side cards | Top-left, bottom-left, top-right, bottom-right |
| `badges` | Circular badges on both sides | Two short lines each |
| `micro_tags` | Dashed micro labels | Short English or numbers |
| `pills` | 5–6 bottom chapter step cards | 4–5 characters, in reading order |
| `tech_labels` | Four top tech labels | Chip, node, API, storage |

Full schema, icon set and theme list: [`docs/configuration.md`](docs/configuration.md) (Chinese).

Icons: `team` · `memory` · `graph` · `api` · `compass` · `play` · `sliders` · `blocks` · `chip` · `code` · `book` · `layers` · `shield` · `flow` · `spark` · `target` · `rocket` · `terminal`

Themes: `teal` · `blue` · `green` · `aqua` · `amber` · `coral` · `sea` · `leaf`

## Use as an Agent Skill

[`SKILL.md`](SKILL.md) at the repository root is a complete Agent Skill specification. Install it at user level:

```bash
git clone https://github.com/cosolar/mininote-cover-design.git \
  ~/.agents/skills/mininote-cover-design
```

Or at project level:

```bash
git clone https://github.com/cosolar/mininote-cover-design.git \
  .user_skills/mininote-cover-design
```

Then ask the agent to use `mininote-cover-design` with an article title or topic. The agent will extract the cover copy, write a JSON config, render the WebP, inspect the result and deliver it.

## Design specification

- Theme: `teal` by default; also `ocean`, `violet`, `sunset`, `forest`, `rose`, `midnight`, `lemon`, `crimson`.
- Canvas: 1600×900 design, rendered at 1.6x to 2560×1440.
- Background: saturated mint-teal gradient, dark teal edge glows, soft white center glow, 42px grid and circuit traces.
- Top: chip, node graph, four JetBrains Mono capsule labels, database, gear, and `01 / 10`, `</>`, `{ }`, `0101`.
- Center: kicker → 6 tags → oversized title → subtitle, all horizontally centered.
- Sides: 4 rounded knowledge cards with dual-tone icon badges and bold rounded labels.
- Bottom: 5–6 chapter step cards connected by arrows.
- No footer, page number, bottom caption or "references" section.

See [`docs/design-spec.md`](docs/design-spec.md) (Chinese) for layout coordinates, colors, type scale and the QA checklist.

## License and font notes

- Code, HTML template and documentation: [MIT License](LICENSE).
- Bundled `JetBrainsMono-Bold.ttf`: [SIL Open Font License 1.1](assets/fonts/JetBrainsMono-OFL.txt).
- **FZCuYuan** is a commercial font and is not bundled. Obtain a license from FounderType before use.
- **Faceted Silken Display** is published by Mixfont and declared free for personal and commercial use, but may not be used for AI training or competing font services. Refer to the original author's terms.
- Generated cover images belong to you, but glyph usage remains subject to the licenses of the fonts used.

## Contributing

Issues and pull requests are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) first. Do not commit commercial font files.