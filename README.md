# crosslister

A Python CLI for resellers drafting Poshmark and Depop listings from one photo set and spec sheet. Handles platform-specific title limits, tag formats, and shipping templates. Outputs platform-ready JSON or Markdown with photo-order presets. Optional local LLM rewriting of descriptions for each audience (default Ollama — no data leaves your machine unless you choose to configure it otherwise).

Built by Asdale Dynamics, LLC — plain English tools for resellers, authors, and AI educators.

---

## What it does

If you resell clothing or accessories on Poshmark and Depop, you probably do this by hand:

1. Take photos of an item.
2. Type a title for Poshmark — then type a shorter one for Depop.
3. Add tags one way for Poshmark (`#hashtag`) and another for Depop (`keyword, keyword`).
4. Pick a shipping option from a dropdown.
5. Write a description — sometimes rewriting it slightly for each platform.

**crosslister** takes your item details once and produces a ready-to-paste listing for either platform. You get:

- **Title limits enforced** — Poshmark allows up to 120 characters, Depop up to 80. crosslister trims automatically.
- **Correct tag format** — hashtags for Poshmark (`#nike #black #jacket`), comma-separated for Depop (`nike, black, jacket`).
- **Shipping defaults** — Poshmark Prepaid Label for Poshmark, Depop Shipping for Depop.
- **Photo-order presets** — front, back, detail, tag, flaw — plus your own custom order.
- **JSON or Markdown output** — paste directly into the listing UI or feed into automation.
- **Optional description rewriting** via your local Ollama server (default `http://localhost:11434`) so your listing copy matches each platform's audience without sending data to a cloud AI service.

No subscription. No account required. Data stays on your machine.

---

## Installation

### Option 1: Run directly from source (no install)

If you already have Python 3.9+, you can run crosslister without installing anything:

```bash
cd /path/to/crosslister
PYTHONPATH=src python3 -m crosslister platforms
```

### Option 2: Install with pip

```bash
pip install -e .
```

Then the `crosslister` command is available everywhere:

```bash
crosslister platforms
```

---

## Usage

### See supported platforms and their limits

```bash
PYTHONPATH=src python3 -m crosslister platforms
```

Expected output:

```
Poshmark: title_max=120, tag_format=hashtag, default_shipping=Poshmark Prepaid Label
Depop: title_max=80, tag_format=comma, default_shipping=Depop Shipping
```

### See photo-order presets

```bash
PYTHONPATH=src python3 -m crosslister presets
```

Expected output:

```
Photo-order presets:
  1. front
  2. back
  3. detail
  4. tag
  5. flaw
```

### Draft a Poshmark listing (Markdown output)

```bash
PYTHONPATH=src python3 -m crosslister draft \
  --platform poshmark \
  --brand "Nike" \
  --size "L" \
  --condition "New With Tags" \
  --color "Black" \
  --material "Cotton" \
  --measurements "Chest 22in, Length 28in" \
  --photo front.jpg \
  --photo back.jpg \
  --photo detail.jpg \
  --format markdown
```

Example output:

```markdown
# Nike L Black Cotton

Brand: Nike
Size: L
Condition: New With Tags
Color: Black
Material: Cotton
Measurements: Chest 22in, Length 28in

## Tags
#nike, #black, #cotton, #newwithtags

## Shipping
Poshmark Prepaid Label

## Photo Order
front.jpg, back.jpg, detail.jpg
```

### Draft a Depop listing (JSON output)

```bash
PYTHONPATH=src python3 -m crosslister draft \
  --platform depop \
  --brand "Adidas" \
  --size "10" \
  --condition "Good" \
  --color "White" \
  --material "Mesh" \
  --shipping "Depop Shipping" \
  --photo front.jpg \
  --photo back.jpg \
  --photo sole.jpg \
  --format json
```

Example output:

```json
{
  "platform": "depop",
  "title": "Adidas 10 White Mesh",
  "description": "Brand: Adidas\nSize: 10\nCondition: Good\nColor: White\nMaterial: Mesh",
  "tags": ["adidas", "white", "mesh", "good"],
  "shipping": "Depop Shipping",
  "photo_order": ["front.jpg", "back.jpg", "sole.jpg"]
}
```

### Save output to a file

Instead of printing to the screen, save to a file:

```bash
PYTHONPATH=src python3 -m crosslister draft \
  --platform poshmark \
  --brand "Levi's" \
  --size "32x30" \
  --condition "Used - Good" \
  --color "Blue" \
  --material "Denim" \
  --output levi_jacket.md
```

### Rewrite your description with local Ollama

If you have Ollama running locally, crosslister can rewrite your description for each platform's audience. Nothing goes to the cloud.

First, start Ollama and pull a model:

```bash
ollama serve
ollama pull llama3.2
```

Then draft with the `--rewrite` flag:

```bash
PYTHONPATH=src python3 -m crosslister draft \
  --platform poshmark \
  --brand "Levi's" \
  --size "32x30" \
  --condition "Used - Good" \
  --color "Blue" \
  --material "Denim" \
  --rewrite \
  --ollama-base http://localhost:11434 \
  --ollama-model llama3.2 \
  --audience "streetwear buyers looking for vintage fit"
```

If Ollama is not running, crosslister still works — it just uses the plain description you provided.

---

## Command reference

| Command | Purpose |
|---------|---------|
| `crosslister platforms` | Show title limits, tag formats, and shipping defaults for Poshmark and Depop |
| `crosslister presets` | List the default photo-order presets |
| `crosslister draft` | Create a listing for one platform (see flags below) |

### `draft` flags

| Flag | Default | Description |
|------|---------|-------------|
| `--platform` | *(required)* | `poshmark` or `depop` |
| `--brand` | `""` | Item brand |
| `--size` | `""` | Item size |
| `--condition` | `""` | Item condition |
| `--color` | `""` | Item color |
| `--material` | `""` | Item material |
| `--measurements` | `""` | Item measurements |
| `--defects` | `""` | Any defects to disclose |
| `--notes` | `""` | Additional notes |
| `--photo` | *(none)* | Photo file path. Repeat for multiple photos. |
| `--shipping` | platform default | Shipping template |
| `--format` | `markdown` | `markdown` or `json` |
| `--rewrite` | off | Rewrite description via Ollama |
| `--ollama-base` | `http://localhost:11434` | Ollama/OpenAI-compatible base URL |
| `--ollama-model` | `llama3.2` | LLM model name |
| `--audience` | `""` | Audience hint for description rewrite |
| `--output` | `-` (stdout) | File path, or `-` to print to screen |

---

## Platform limits at a glance

| Platform   | Title max | Tag format   | Default shipping          |
|------------|-----------|--------------|---------------------------|
| Poshmark   | 120 chars | `#hashtag`   | Poshmark Prepaid Label    |
| Depop      | 80 chars  | `comma`      | Depop Shipping            |

---

## Requirements

- Python 3.9 or newer
- (Optional) [Ollama](https://ollama.com) for local description rewriting: `ollama serve` + `ollama pull llama3.2`

crosslister uses only Python standard library modules. No `pip install` needed for core functionality.

---

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

See [LICENSE](LICENSE) for the full text.

---

## Credits

Built by Asdale Dynamics, LLC, founded by Dylan Asdale — registered nurse turned AI author. Asdale Dynamics focuses on beginner-friendly AI education, local-first tools, and practical software for small businesses and resellers. Learn more at dylanasdale.github.io.
