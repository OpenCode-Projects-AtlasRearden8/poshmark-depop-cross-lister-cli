from __future__ import annotations

import argparse
import sys
from typing import Optional

from .models import ListingSpec, PhotoSet, PHOTO_PRESETS, rules_for
from .writer import draft_listing, write_json, write_markdown
from .rewrite import rewrite_description


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="crosslister",
        description="Draft Poshmark and Depop listings from a spec sheet and photo set.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    draft = sub.add_parser("draft", help="Draft a listing for one platform.")
    draft.add_argument("--platform", required=True, choices=["poshmark", "depop"])
    draft.add_argument("--brand", default="")
    draft.add_argument("--size", default="")
    draft.add_argument("--condition", default="")
    draft.add_argument("--color", default="")
    draft.add_argument("--material", default="")
    draft.add_argument("--measurements", default="")
    draft.add_argument("--defects", default="")
    draft.add_argument("--notes", default="")
    draft.add_argument("--photo", action="append", default=[], help="Photo path (repeatable).")
    draft.add_argument("--shipping", default="")
    draft.add_argument("--format", default="markdown", choices=["markdown", "json"])
    draft.add_argument("--rewrite", action="store_true", help="Rewrite description via Ollama/OpenAI-compatible endpoint.")
    draft.add_argument("--ollama-base", default="http://localhost:11434")
    draft.add_argument("--ollama-model", default="llama3.2")
    draft.add_argument("--audience", default="")
    draft.add_argument("--output", default="-", help="Output file path, or '-' for stdout.")

    sub.add_parser("platforms", help="List supported platforms and their limits.")
    sub.add_parser("presets", help="Show photo-order presets.")

    return parser


def title_for(spec: ListingSpec, platform: str) -> str:
    rules = rules_for(platform)
    parts = [p for p in [spec.brand, spec.size, spec.color, spec.material] if p]
    title = " ".join(parts)
    return title[: rules.title_max]


def tags_for(spec: ListingSpec, platform: str) -> list[str]:
    rules = rules_for(platform)
    parts = [p for p in [spec.brand, spec.color, spec.material, spec.condition] if p]
    if rules.tag_format == "hashtag":
        return [f"#{p.strip().lower().replace(' ', '')}" for p in parts]
    return [p.strip().lower() for p in parts]


def description_for(spec: ListingSpec, platform: str) -> str:
    lines: list[str] = []
    if spec.brand:
        lines.append(f"Brand: {spec.brand}")
    if spec.size:
        lines.append(f"Size: {spec.size}")
    if spec.condition:
        lines.append(f"Condition: {spec.condition}")
    if spec.color:
        lines.append(f"Color: {spec.color}")
    if spec.material:
        lines.append(f"Material: {spec.material}")
    if spec.measurements:
        lines.append(f"Measurements: {spec.measurements}")
    if spec.defects:
        lines.append(f"Defects: {spec.defects}")
    if spec.notes:
        lines.append(spec.notes)
    return "\n".join(lines)


def handle_draft(args: argparse.Namespace) -> int:
    spec = ListingSpec(
        brand=args.brand,
        size=args.size,
        condition=args.condition,
        color=args.color,
        material=args.material,
        measurements=args.measurements,
        defects=args.defects,
        notes=args.notes,
    )
    photos = PhotoSet()
    for p in args.photo:
        photos.add(p)

    platform = args.platform
    rules = rules_for(platform)

    title = title_for(spec, platform)
    description = description_for(spec, platform)

    if args.rewrite:
        rewritten = rewrite_description(
            description,
            platform=platform,
            audience_hint=args.audience,
            base_url=args.ollama_base,
            model=args.ollama_model,
        )
        if rewritten:
            description = rewritten

    tags = tags_for(spec, platform)
    shipping = args.shipping or rules.default_shipping

    listing = draft_listing(
        platform=platform,
        title=title,
        description=description,
        tags=tags,
        shipping=shipping,
        photo_order=photos.paths if photos.paths else PHOTO_PRESETS[:],
    )

    content = write_json(listing) if args.format == "json" else write_markdown(listing)

    if args.output == "-":
        print(content)
    else:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(content)
            f.write("\n")
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "platforms":
        for key in ("poshmark", "depop"):
            rules = rules_for(key)
            print(
                f"{rules.name}: title_max={rules.title_max}, tag_format={rules.tag_format}, "
                f"default_shipping={rules.default_shipping}"
            )
        return 0

    if args.command == "presets":
        print("Photo-order presets:")
        for i, p in enumerate(PHOTO_PRESETS, 1):
            print(f"  {i}. {p}")
        return 0

    if args.command == "draft":
        return handle_draft(args)

    return 1


if __name__ == "__main__":
    sys.exit(main())
