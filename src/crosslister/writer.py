from __future__ import annotations

import json
from typing import Optional

from .models import DraftListing, PlatformRules, PHOTO_PRESETS, rules_for


def draft_listing(
    platform: str,
    title: str,
    description: str,
    tags: list[str],
    shipping: str,
    photo_order: Optional[list[str]] = None,
) -> DraftListing:
    if photo_order is None:
        photo_order = PHOTO_PRESETS[:]
    return DraftListing(
        platform=platform,
        title=title,
        description=description,
        tags=tags,
        shipping=shipping,
        photo_order=photo_order,
    )


def write_json(listing: DraftListing) -> str:
    data = {
        "platform": listing.platform,
        "title": listing.title,
        "description": listing.description,
        "tags": listing.tags,
        "shipping": listing.shipping,
        "photo_order": listing.photo_order,
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def write_markdown(listing: DraftListing) -> str:
    lines: list[str] = []
    lines.append(f"# {listing.title}")
    lines.append("")
    lines.append(listing.description)
    lines.append("")
    lines.append("## Tags")
    lines.append(", ".join(listing.tags))
    lines.append("")
    lines.append("## Shipping")
    lines.append(listing.shipping)
    lines.append("")
    lines.append("## Photo Order")
    lines.append(", ".join(listing.photo_order))
    lines.append("")
    return "\n".join(lines)


def format_for(
    platform: str,
    title: str,
    description: str,
    tags: list[str],
    shipping: str,
) -> str:
    rules = rules_for(platform)
    title = title[: rules.title_max]
    if rules.tag_format == "hashtag":
        formatted_tags = [f"#{t.strip().lower().replace(' ', '')}" for t in tags]
    else:
        formatted_tags = [t.strip().lower() for t in tags]
    listing = draft_listing(
        platform=platform,
        title=title,
        description=description,
        tags=formatted_tags,
        shipping=shipping,
    )
    return write_markdown(listing)
