import json
from crosslister.models import ListingSpec, PhotoSet, DraftListing, PlatformRules, rules_for
from crosslister.writer import write_json, write_markdown, draft_listing
from crosslister.cli import title_for, tags_for, description_for
from crosslister.writer import format_for


def test_listing_spec_defaults() -> None:
    spec = ListingSpec()
    assert spec.brand == ""
    assert spec.size == ""
    assert spec.condition == ""
    assert spec.color == ""
    assert spec.material == ""
    assert spec.measurements == ""
    assert spec.defects == ""
    assert spec.notes == ""


def test_listing_spec_populated() -> None:
    spec = ListingSpec(
        brand="Nike",
        size="L",
        condition="New With Tags",
        color="Black",
        material="Cotton",
        measurements="20in chest",
        defects="Small snag on left sleeve",
        notes="Smoke-free home",
    )
    assert spec.brand == "Nike"
    assert spec.size == "L"
    assert spec.condition == "New With Tags"
    assert spec.color == "Black"
    assert spec.material == "Cotton"
    assert spec.measurements == "20in chest"
    assert spec.defects == "Small snag on left sleeve"
    assert spec.notes == "Smoke-free home"


def test_photo_set_empty() -> None:
    ps = PhotoSet()
    assert ps.paths == []
    ps.add("photo1.jpg")
    assert ps.paths == ["photo1.jpg"]


def test_photo_set_with_paths() -> None:
    ps = PhotoSet(paths=["front.jpg", "back.jpg"])
    assert ps.paths == ["front.jpg", "back.jpg"]


def test_platform_rules_poshmark() -> None:
    rules = rules_for("poshmark")
    assert rules.name == "Poshmark"
    assert rules.title_max == 120
    assert rules.tag_format == "hashtag"
    assert rules.default_shipping == "Poshmark Prepaid Label"
    assert "Poshmark Prepaid Label" in rules.shipping_options


def test_platform_rules_depop() -> None:
    rules = rules_for("depop")
    assert rules.name == "Depop"
    assert rules.title_max == 80
    assert rules.tag_format == "comma"
    assert rules.default_shipping == "Depop Shipping"
    assert "Depop Shipping" in rules.shipping_options


def test_unknown_platform_raises() -> None:
    try:
        rules_for("ebay")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass


def test_draft_listing_default_photo_order() -> None:
    listing = draft_listing(
        platform="poshmark",
        title="Nike Jacket",
        description="A nice jacket.",
        tags=["#nike", "#jacket"],
        shipping="Poshmark Prepaid Label",
    )
    assert listing.photo_order == ["front", "back", "detail", "tag", "flaw"]


def test_draft_listing_custom_photo_order() -> None:
    listing = draft_listing(
        platform="depop",
        title="Shoes",
        description="Running shoes.",
        tags=["#shoes", "#running"],
        shipping="Self Ship",
        photo_order=["front", "back", "sole"],
    )
    assert listing.photo_order == ["front", "back", "sole"]


def test_write_json() -> None:
    listing = DraftListing(
        platform="poshmark",
        title="Nike Jacket",
        description="A nice jacket.",
        tags=["#nike", "#jacket"],
        shipping="Poshmark Prepaid Label",
        photo_order=["front", "back"],
    )
    result = write_json(listing)
    data = json.loads(result)
    assert data["platform"] == "poshmark"
    assert data["title"] == "Nike Jacket"
    assert data["description"] == "A nice jacket."
    assert data["tags"] == ["#nike", "#jacket"]
    assert data["shipping"] == "Poshmark Prepaid Label"
    assert data["photo_order"] == ["front", "back"]


def test_write_markdown() -> None:
    listing = DraftListing(
        platform="depop",
        title="Adidas Shoes",
        description="Comfortable running shoes.",
        tags=["adidas", "running", "shoes"],
        shipping="Depop Shipping",
        photo_order=["front", "back"],
    )
    result = write_markdown(listing)
    assert "# Adidas Shoes" in result
    assert "Comfortable running shoes." in result
    assert "adidas, running, shoes" in result
    assert "Depop Shipping" in result
    assert "front, back" in result


def test_title_for_poshmark_limit() -> None:
    spec = ListingSpec(brand="Nike", size="L", color="Black", material="Cotton")
    title = title_for(spec, "poshmark")
    assert len(title) <= 120


def test_title_for_depop_limit() -> None:
    spec = ListingSpec(brand="Adidas", size="10", color="White", material="Mesh")
    title = title_for(spec, "depop")
    assert len(title) <= 80


def test_tags_for_poshmark_hashtags() -> None:
    spec = ListingSpec(brand="Nike", color="Black", material="Cotton")
    tags = tags_for(spec, "poshmark")
    assert all(t.startswith("#") for t in tags)
    assert "#nike" in tags


def test_tags_for_depop_comma() -> None:
    spec = ListingSpec(brand="Adidas", color="White", material="Mesh")
    tags = tags_for(spec, "depop")
    assert all(not t.startswith("#") for t in tags)


def test_description_for() -> None:
    spec = ListingSpec(
        brand="Nike",
        size="L",
        color="Black",
        material="Cotton",
        defects="Small snag",
    )
    desc = description_for(spec, "poshmark")
    assert "Brand: Nike" in desc
    assert "Size: L" in desc
    assert "Color: Black" in desc
    assert "Material: Cotton" in desc
    assert "Defects: Small snag" in desc


def test_write_json_with_full_listing() -> None:
    listing = DraftListing(
        platform="depop",
        title="Adidas Shoes Size 10 White",
        description="Comfortable running shoes with mesh upper. Great condition.",
        tags=["adidas", "running", "shoes", "white"],
        shipping="Depop Shipping",
        photo_order=["front", "back", "sole"],
    )
    result = write_json(listing)
    data = json.loads(result)
    assert data["platform"] == "depop"
    assert data["title"] == "Adidas Shoes Size 10 White"
    assert data["tags"] == ["adidas", "running", "shoes", "white"]
    assert data["shipping"] == "Depop Shipping"
    assert data["photo_order"] == ["front", "back", "sole"]


def test_format_for_poshmark_markdown() -> None:
    result = format_for(
        platform="poshmark",
        title="Nike Black Cotton Jacket",
        description="A nice jacket.",
        tags=["nike", "black", "cotton", "jacket"],
        shipping="Poshmark Prepaid Label",
    )
    assert "# Nike Black Cotton Jacket" in result
    assert "Poshmark Prepaid Label" in result


def test_format_for_depop_markdown() -> None:
    result = format_for(
        platform="depop",
        title="Adidas White Mesh Shoes",
        description="Comfortable running shoes.",
        tags=["adidas", "white", "mesh", "shoes"],
        shipping="Depop Shipping",
    )
    assert "# Adidas White Mesh Shoes" in result
    assert "Depop Shipping" in result
    assert "adidas, white, mesh, shoes" in result
