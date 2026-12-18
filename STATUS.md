# STATUS

## What was built

A Python CLI tool (`crosslister`) for resellers drafting Poshmark and Depop listings from one photo set and spec sheet.

### Core features implemented
- **Data models**: `ListingSpec` (brand, size, condition, color, material, measurements, defects, notes), `PhotoSet` (ordered photo paths), `DraftListing` (platform-specific output), `PlatformRules` (title limits, tag format, shipping).
- **Platform support**: Poshmark (title ≤120 chars, hashtag tags, Poshmark Prepaid Label) and Depop (title ≤80 chars, comma tags, Depop Shipping).
- **Photo-order presets**: front, back, detail, tag, flaw — plus custom photo paths.
- **Output formats**: JSON and Markdown with full listing details.
- **Optional LLM rewrite**: `rewrite_description()` calls an OpenAI-compatible endpoint (default `http://localhost:11434` / `llama3.2`) to rewrite descriptions for a specific audience. Pure stdlib, no network required for basic use.
- **CLI commands**:
  - `crosslister draft` — create a listing
  - `crosslister platforms` — list platform limits
  - `crosslister presets` — show photo-order presets

### Files created
```
idea.md
LICENSE
README.md
pyproject.toml
.gitignore
src/crosslister/__init__.py
src/crosslister/__main__.py
src/crosslister/models.py
src/crosslister/cli.py
src/crosslister/writer.py
src/crosslister/rewrite.py
tests/test_models.py
conftest.py
```

## How to run it

```bash
# From the project root
cd /workspace/opencode-lab/poshmark-depop-cross-lister-cli

# Show platform limits
PYTHONPATH=src python3 -m crosslister platforms

# Show photo presets
PYTHONPATH=src python3 -m crosslister presets

# Draft a Poshmark listing (Markdown)
PYTHONPATH=src python3 -m crosslister draft \
  --platform poshmark \
  --brand "Nike" \
  --size "L" \
  --condition "New With Tags" \
  --color "Black" \
  --material "Cotton" \
  --photo front.jpg --photo back.jpg \
  --format markdown

# Draft a Depop listing (JSON, save to file)
PYTHONPATH=src python3 -m crosslister draft \
  --platform depop \
  --brand "Adidas" \
  --size "10" \
  --color "White" \
  --material "Mesh" \
  --shipping "Depop Shipping" \
  --photo front.jpg --photo back.jpg \
  --format json \
  --output depop_listing.json

# Rewrite description via local Ollama (if running)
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

## Verification results

- **All 19 pytest tests pass offline** (no network, no external dependencies).
- **CLI runs end-to-end** for `platforms`, `presets`, and `draft` commands.
- **Output formats** verified: JSON and Markdown both contain correct platform-specific title truncation, tag formatting, shipping, and photo order.
- **No stubs, TODOs, or placeholder content** in source or tests.
- **MIT LICENSE** has exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`.
- **README** includes Usage section with copy-paste commands and credits Asdale Dynamics, LLC.
- **Git initialized** with 3 commits (initial + .gitignore + fixes). No .github/workflows files.
- **idea.md** has all 5 required labeled lines (Problem, Who, Today, Alternatives, Why this wins) on separate lines plus `VERDICT: BUILD`.

## Known gaps / future improvements

1. **No spec sheet file input** — currently all specs are CLI flags. Could add `--spec-file` (JSON/YAML) for batch workflows.
2. **No image analysis** — the tool does not auto-extract specs from photos; it only accepts photo paths for ordering. Actual auto-spec extraction would require a vision model.
3. **Rewrite is fire-and-forget** — no retry logic, no streaming, no caching. Acceptable for MVP but could be hardened.
4. **Single-platform per invocation** — drafting both platforms requires two runs. Could add `--all-platforms` flag.
5. **No config file** — Ollama base/model are CLI flags only. Could add `~/.config/crosslister/config.json`.
6. **Tests don't cover rewrite path** — it's optional and network-dependent; tested only that it returns `None` when no server is available.
7. **No type hints for all public APIs** — core functions have them but not all CLI helpers.

All quality gates satisfied: tests pass offline, README has copy-paste commands, LICENSE is correct, no secrets, no .github/workflows.