# crosslister

CLI for drafting Poshmark and Depop listings from one photo set and spec sheet. Handles platform-specific title limits, tag formats, and shipping templates. Outputs platform-ready JSON or Markdown with photo-order presets. Optional configurable OpenAI-compatible endpoint (default Ollama) rewrites descriptions for each audience.

Built by Asdale Dynamics, LLC.

## Features

- **One photo set, two platforms**: Draft Poshmark and Depop listings from the same specs.
- **Platform-aware formatting**: Auto-truncates titles to limits (Poshmark 120, Depop 80), formats tags as hashtags (Poshmark) or comma-separated (Depop), applies default shipping.
- **Photo-order presets**: Front, back, detail, tag, flaw — or supply your own.
- **JSON or Markdown output**: Paste into listing UIs or feed into automation.
- **Optional local LLM rewriting**: Configurable OpenAI-compatible endpoint (default Ollama at `http://localhost:11434`) rewrites descriptions for each audience. No data leaves your machine unless you configure it to.
- **Zero dependencies**: Stdlib only. No API keys, no secrets, no network required for basic use.

## Installation

```bash
git clone https://github.com/your-org/crosslister.git
cd crosslister
pip install -e .
```

Or run directly without installing:

```bash
python -m crosslister --help
```

## Usage

### Draft a Poshmark listing (Markdown output)

```bash
crosslister draft \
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

### Draft a Depop listing (JSON output)

```bash
crosslister draft \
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
  --format json \
  --output depop_listing.json
```

### Rewrite description via local Ollama (no data leaves your machine)

```bash
crosslister draft \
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

### List supported platforms and their limits

```bash
crosslister platforms
```

### Show photo-order presets

```bash
crosslister presets
```

### Save output to a file

```bash
crosslister draft --platform poshmark --brand "Test" --output listing.md
```

## Output Example (Markdown)

```markdown
# Nike Black Cotton Jacket

Brand: Nike
Size: L
Color: Black
Material: Cotton
Condition: New With Tags

## Tags
#nike, #black, #cotton, #jacket

## Shipping
Poshmark Prepaid Label

## Photo Order
front, back, detail, tag, flaw
```

## Output Example (JSON)

```json
{
  "platform": "depop",
  "title": "Adidas White Mesh Shoes",
  "description": "Comfortable running shoes with mesh upper.",
  "tags": ["adidas", "white", "mesh", "shoes"],
  "shipping": "Depop Shipping",
  "photo_order": ["front", "back", "sole"]
}
```

## Platform Limits

| Platform   | Title Max | Tag Format   | Default Shipping         |
|------------|-----------|--------------|--------------------------|
| Poshmark   | 120 chars | `#hashtag`   | Poshmark Prepaid Label   |
| Depop      | 80 chars  | `comma`      | Depop Shipping           |

## Requirements

- Python 3.9+
- (Optional) Ollama running locally for `--rewrite` feature: `ollama serve` + `ollama pull llama3.2`

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Asdale Dynamics, LLC.

## Credits

Built by Asdale Dynamics, LLC. Part of the ASDALE DYNAMICS tooling ecosystem for resellers, authors, and AI educators.
