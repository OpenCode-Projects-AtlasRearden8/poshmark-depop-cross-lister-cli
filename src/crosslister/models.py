from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ListingSpec:
    """Raw item specs entered by the reseller before drafting."""

    brand: str = ""
    size: str = ""
    condition: str = ""
    color: str = ""
    material: str = ""
    measurements: str = ""
    defects: str = ""
    notes: str = ""


@dataclass
class PhotoSet:
    """Ordered list of photo paths, top photo first."""

    paths: list[str] = field(default_factory=list)

    def add(self, path: str) -> None:
        self.paths.append(path)


@dataclass
class DraftListing:
    """A fully drafted listing for a specific platform."""

    platform: str
    title: str
    description: str
    tags: list[str]
    shipping: str
    photo_order: list[str]


@dataclass
class PlatformRules:
    """Title limits, tag format, and shipping options per platform."""

    name: str
    title_max: int
    tag_format: str  # "hashtag" or "comma"
    default_shipping: str
    shipping_options: list[str]


# Default platform rules (Poshmark and Depop).
POSHMARK_RULES = PlatformRules(
    name="Poshmark",
    title_max=120,
    tag_format="hashtag",
    default_shipping="Poshmark Prepaid Label",
    shipping_options=["Poshmark Prepaid Label", "Seller Pays Shipping"],
)

DEPOP_RULES = PlatformRules(
    name="Depop",
    title_max=80,
    tag_format="comma",
    default_shipping="Depop Shipping",
    shipping_options=["Depop Shipping", "Self Ship", "Free Shipping"],
)

PHOTO_PRESETS = ["front", "back", "detail", "tag", "flaw"]


PLATFORM_RULES: dict[str, PlatformRules] = {
    "poshmark": POSHMARK_RULES,
    "depop": DEPOP_RULES,
}


def rules_for(platform: str) -> PlatformRules:
    key = platform.lower().strip()
    if key not in PLATFORM_RULES:
        raise ValueError(f"Unknown platform: {platform}. Use 'poshmark' or 'depop'.")
    return PLATFORM_RULES[key]
