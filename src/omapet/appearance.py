"""Coat genetics & randomized appearance engine (v2) with full v1 save compatibility.

Version 2 gives every pet:
- Visible phenotype: named coat, pattern, breed-harmonized primary hex color (with subtle
  UUID hue jitter so no two pets look identical), marking tint, collar accent, rarity, and
  a rare shimmer trait.
- Hidden recessive carrier genes (`genes`): 2-allele slots [expressed, carrier] for coat,
  pattern, color hex, marking hex, and shimmer — powering real Mendelian inheritance,
  RGB coat blending, recessive throwbacks, and harmony-boosted mutations in breeding.
"""
from hashlib import sha256
import re
from uuid import UUID

HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")

# Legacy v1 weighted pools (retained for backward compatibility & validation)
PALETTES = (("honey", 65, "common"), ("cocoa", 25, "uncommon"), ("silver", 10, "rare"))
PATTERNS = (("solid", 60, "common"), ("saddle", 30, "uncommon"), ("speckled", 10, "rare"))

ALL_PATTERNS = ("classic", "solid", "saddle", "speckled", "tabby", "calico", "tuxedo")
RARITIES = ("common", "uncommon", "rare", "mythic")
RARITY_RANK = {"common": 0, "uncommon": 1, "rare": 2, "mythic": 3}

COLLARS = (
    ("#d94f47", 35),  # classic red
    ("#3c9a8e", 20),  # cozy teal
    ("#4b7eb8", 18),  # sky cobalt
    ("#7c65b8", 12),  # soft plum
    ("#d98f3a", 10),  # warm amber
    ("#d95b7a", 5),   # berry rose
)

# Breed-authentic coat pools: (id, label, base_hex, marking_hex, weight, rarity)
# Weights per species total 100.
BREED_COATS = {
    "dog": (
        ("tricolor",  "Tricolor Chestnut", "#c6874b", "#f7efe0", 42, "common"),
        ("honey",     "Lemon & Honey",     "#dca45c", "#faf2df", 30, "common"),
        ("cocoa",     "Chocolate Tri",     "#8e5f4a", "#f1e3cf", 16, "uncommon"),
        ("silver",    "Blue-Tick Silver",  "#9eb0bd", "#f3f4f0", 9,  "rare"),
        ("lilac",     "Lilac Blush",       "#b89cb0", "#fbf2f6", 3,  "mythic"),
    ),
    "labrador": (
        ("yellow",    "Yellow Lab",        "#e3c584", "#f7ecd2", 34, "common"),
        ("cocoa",     "Chocolate Lab",     "#6e4736", "#d8c3ae", 28, "common"),
        ("obsidian",  "Midnight Lab",      "#434752", "#b4bac4", 22, "common"),
        ("foxred",    "Fox-Red Lab",       "#c97942", "#f2dcc2", 10, "uncommon"),
        ("silver",    "Silver Lab",        "#9aa4b2", "#e4e9ef", 4,  "rare"),
        ("champagne", "Champagne Mist",    "#ecdac0", "#fff9ee", 2,  "mythic"),
    ),
    "golden": (
        ("golden",    "Classic Gold",      "#dfa54d", "#fbf0d4", 40, "common"),
        ("honey",     "Honey Gold",        "#e8bb66", "#fdf5e0", 30, "common"),
        ("redgold",   "Deep Red-Gold",     "#c46c35", "#f3dbc0", 17, "uncommon"),
        ("cream",     "English Cream",     "#efe3c8", "#fffcf4", 10, "rare"),
        ("starlit",   "Starlit Amber",     "#f0b86e", "#fff7e2", 3,  "mythic"),
    ),
    "poodle": (
        ("cream",     "Cloud Cream",       "#f2ece2", "#ffffff", 32, "common"),
        ("apricot",   "Apricot Puff",      "#e39c62", "#fce7cf", 28, "common"),
        ("cocoa",     "Cocoa Curl",        "#6e4b3d", "#c7ab9b", 18, "uncommon"),
        ("silver",    "Silver Mist",       "#9ba6b4", "#e5ebf0", 12, "uncommon"),
        ("obsidian",  "Velvet Black",      "#3f3c4a", "#a6a2b5", 7,  "rare"),
        ("rose",      "Rose Apricot",      "#e3a1a8", "#fff0f2", 3,  "mythic"),
    ),
    "pug": (
        ("fawn",      "Fawn Mask",         "#dcc194", "#efe1c6", 44, "common"),
        ("apricot",   "Apricot Mask",      "#dfaa6b", "#f5dfbe", 25, "uncommon"),
        ("obsidian",  "Midnight Pug",      "#3f3b47", "#7d778a", 18, "uncommon"),
        ("silver",    "Silver-Fawn",       "#c8c5bc", "#eceae2", 10, "rare"),
        ("platinum",  "Platinum Frost",    "#dddbe3", "#f7f6fb", 3,  "mythic"),
    ),
    "cat": (
        ("ginger",    "Ginger Tabby",      "#df8b3e", "#faf2e4", 28, "common"),
        ("tuxedo",    "Tuxedo Night",      "#3d3a46", "#f7f5f0", 24, "common"),
        ("calico",    "Warm Calico",       "#f4e6cf", "#ffffff", 18, "uncommon"),
        ("silver",    "Russian Blue",      "#8e9dab", "#eef2f5", 14, "uncommon"),
        ("siamese",   "Siamese Cream",     "#efe2cb", "#faf5ea", 9,  "rare"),
        ("obsidian",  "Midnight Cat",      "#353240", "#c8c5d4", 4,  "rare"),
        ("lavender",  "Lavender Mist",     "#b8adc9", "#f8f4fc", 3,  "mythic"),
    ),
}

# Breed-weighted pattern pools: (pattern_id, weight, rarity) — total 100
BREED_PATTERNS = {
    "dog":      (("saddle", 45, "common"), ("solid", 28, "common"), ("speckled", 18, "uncommon"), ("tuxedo", 9, "rare")),
    "labrador": (("solid", 70, "common"), ("speckled", 18, "uncommon"), ("tuxedo", 12, "rare")),
    "golden":   (("solid", 74, "common"), ("speckled", 16, "uncommon"), ("saddle", 10, "rare")),
    "poodle":   (("solid", 68, "common"), ("speckled", 20, "uncommon"), ("tuxedo", 12, "rare")),
    "pug":      (("classic", 68, "common"), ("solid", 22, "common"), ("speckled", 10, "rare")),
    "cat":      (("tabby", 34, "common"), ("tuxedo", 24, "common"), ("calico", 18, "uncommon"), ("solid", 14, "uncommon"), ("speckled", 10, "rare")),
}

COAT_LABELS = {entry[0]: entry[1] for pool in BREED_COATS.values() for entry in pool}
COAT_LABELS.update({"classic": "Classic", "honey": "Honey", "cocoa": "Cocoa", "silver": "Silver", "blended": "Blended"})


def classic_appearance():
    """Missing fields in legacy saves retain their species' original colors."""
    return {"version": 1, "palette": "classic", "pattern": "classic"}


def weighted_pick(pool, ticket):
    total = sum(entry[-2] for entry in pool)
    if not 0 <= ticket < total:
        raise ValueError("Appearance ticket outside pool")
    for entry in pool:
        weight = entry[-2]
        if ticket < weight:
            return entry[0] if len(entry) == 3 else entry
        ticket -= weight


def _hash_int(domain, identity_bytes):
    return int.from_bytes(sha256(domain + identity_bytes).digest(), "big")


def _clamp_byte(val):
    return max(0, min(255, int(round(val))))


def jitter_hex(hex_color, seed_int, amplitude=9):
    """Apply subtle natural ±amplitude RGB variation so each pet's coat feels unique."""
    clean = hex_color.lstrip("#")
    r, g, b = int(clean[0:2], 16), int(clean[2:4], 16), int(clean[4:6], 16)
    dr = (seed_int % (amplitude * 2 + 1)) - amplitude
    dg = ((seed_int >> 8) % (amplitude * 2 + 1)) - amplitude
    db = ((seed_int >> 16) % (amplitude * 2 + 1)) - amplitude
    return f"#{_clamp_byte(r + dr):02x}{_clamp_byte(g + dg):02x}{_clamp_byte(b + db):02x}"


def blend_hex(hex_a, hex_b, weight_a=0.5):
    ca, cb = hex_a.lstrip("#"), hex_b.lstrip("#")
    ra, ga, ba = int(ca[0:2], 16), int(ca[2:4], 16), int(ca[4:6], 16)
    rb, gb, bb = int(cb[0:2], 16), int(cb[2:4], 16), int(cb[4:6], 16)
    wb = 1.0 - weight_a
    return f"#{_clamp_byte(ra * weight_a + rb * wb):02x}{_clamp_byte(ga * weight_a + gb * wb):02x}{_clamp_byte(ba * weight_a + bb * wb):02x}"


def _pick_from_weighted_tuples(pool, ticket):
    total = sum(item[1] for item in pool)
    ticket = ticket % total
    for value, weight in pool:
        if ticket < weight:
            return value
        ticket -= weight
    return pool[0][0]


def _highest_rarity(*rarities):
    return max(rarities, key=lambda r: RARITY_RANK.get(r, 0))


def appearance_for_id(pet_id, species="dog"):
    """Roll a deterministic, breed-authentic v2 genetic coat from a pet's UUID."""
    identity = UUID(pet_id).bytes
    coat_pool = BREED_COATS.get(species, BREED_COATS["dog"])
    pattern_pool = BREED_PATTERNS.get(species, BREED_PATTERNS["dog"])

    dom_coat = weighted_pick(coat_pool, _hash_int(b"omapet:gen:v2:coat:dom:", identity) % 100)
    rec_coat = weighted_pick(coat_pool, _hash_int(b"omapet:gen:v2:coat:rec:", identity) % 100)
    dom_pat_entry = _pick_pattern_entry(pattern_pool, _hash_int(b"omapet:gen:v2:pat:dom:", identity) % 100)
    rec_pat_entry = _pick_pattern_entry(pattern_pool, _hash_int(b"omapet:gen:v2:pat:rec:", identity) % 100)

    dom_color = jitter_hex(dom_coat[2], _hash_int(b"omapet:gen:v2:jitter:dom:", identity), amplitude=9)
    rec_color = jitter_hex(rec_coat[2], _hash_int(b"omapet:gen:v2:jitter:rec:", identity), amplitude=9)
    collar = _pick_from_weighted_tuples(COLLARS, _hash_int(b"omapet:gen:v2:collar:", identity))

    # Shimmer is a rare recessive trait: ~4% expressed on adoption, ~12% hidden carrier
    shimmer_roll = _hash_int(b"omapet:gen:v2:shimmer:", identity) % 100
    shimmer_expressed = shimmer_roll < 4
    shimmer_carrier = shimmer_expressed or (4 <= shimmer_roll < 16)

    rarity = _highest_rarity(dom_coat[5], dom_pat_entry[2], "mythic" if shimmer_expressed else "common")

    return {
        "version": 2,
        "palette": dom_coat[0],
        "pattern": dom_pat_entry[0],
        "color": dom_color,
        "marking": dom_coat[3],
        "collar": collar,
        "rarity": rarity,
        "shimmer": shimmer_expressed,
        "genes": {
            "coat": [dom_coat[0], rec_coat[0]],
            "pattern": [dom_pat_entry[0], rec_pat_entry[0]],
            "color": [dom_color, rec_color],
            "marking": [dom_coat[3], rec_coat[3]],
            "shimmer": [shimmer_expressed, shimmer_carrier],
        },
    }


def _pick_pattern_entry(pool, ticket):
    for entry in pool:
        if ticket < entry[1]:
            return entry
        ticket -= entry[1]
    return pool[0]


def _genes_for(appearance, species="dog"):
    """Extract normalized 2-allele genes from either a v1 or v2 appearance dict."""
    if appearance.get("version") == 2:
        return appearance["genes"], appearance["collar"]
    coat_pool = BREED_COATS.get(species, BREED_COATS["dog"])
    by_id = {c[0]: c for c in coat_pool}
    match = by_id.get(appearance.get("palette"), coat_pool[0])
    pat = appearance.get("pattern", "solid")
    if pat == "classic":
        pat = "saddle" if species == "dog" else "solid"
    return {
        "coat": [match[0], match[0]],
        "pattern": [pat, pat],
        "color": [match[2], match[2]],
        "marking": [match[3], match[3]],
        "shimmer": [False, False],
    }, "#d94f47"


def inherit_appearance(parent_a, parent_b, child_id, species="dog", harmony=0.5):
    """Mendelian coat inheritance with RGB blending, recessive throwbacks, and harmony mutations."""
    identity = UUID(child_id).bytes
    genes_a, collar_a = _genes_for(parent_a, species)
    genes_b, collar_b = _genes_for(parent_b, species)
    coat_pool = BREED_COATS.get(species, BREED_COATS["dog"])
    pattern_pool = BREED_PATTERNS.get(species, BREED_PATTERNS["dog"])

    h = max(0.0, min(1.0, float(harmony)))
    seed_a = _hash_int(b"omapet:inherit:v2:a:", identity)
    seed_b = _hash_int(b"omapet:inherit:v2:b:", identity)
    seed_m = _hash_int(b"omapet:inherit:v2:mut:", identity)

    # Pick one allele from each parent (supports recessive throwbacks!)
    a_idx = seed_a % 2
    b_idx = seed_b % 2
    coat_alleles = [genes_a["coat"][a_idx], genes_b["coat"][b_idx]]
    color_alleles = [genes_a["color"][a_idx], genes_b["color"][b_idx]]
    marking_alleles = [genes_a["marking"][a_idx], genes_b["marking"][b_idx]]

    pat_a = genes_a["pattern"][(seed_a >> 4) % 2]
    pat_b = genes_b["pattern"][(seed_b >> 4) % 2]
    pat_alleles = [pat_a, pat_b]

    shim_a = bool(genes_a["shimmer"][(seed_a >> 8) % 2])
    shim_b = bool(genes_b["shimmer"][(seed_b >> 8) % 2])

    # Co-dominant color blend (45% chance to smoothly blend both inherited coat colors!)
    blend_roll = (seed_m >> 2) % 100
    if blend_roll < 45 and color_alleles[0] != color_alleles[1]:
        ratio = 0.35 + ((seed_m >> 10) % 31) / 100.0
        expressed_color = jitter_hex(blend_hex(color_alleles[0], color_alleles[1], ratio), seed_m, amplitude=6)
        expressed_coat = coat_alleles[0]
        expressed_marking = blend_hex(marking_alleles[0], marking_alleles[1], 0.5)
    else:
        pick = (seed_m >> 6) % 2
        expressed_coat = coat_alleles[pick]
        expressed_color = jitter_hex(color_alleles[pick], seed_m, amplitude=6)
        expressed_marking = marking_alleles[pick]

    expressed_pattern = pat_alleles[(seed_m >> 12) % 2]

    # Harmony boosts rare mutation chance (5% base -> up to 18% at max harmony!)
    mutation_chance = int(5 + round(13 * h))
    mutated = False
    if (seed_m >> 16) % 100 < mutation_chance:
        rare_coats = [c for c in coat_pool if c[5] in ("rare", "mythic")]
        if rare_coats:
            mut = rare_coats[(seed_m >> 24) % len(rare_coats)]
            expressed_coat = mut[0]
            expressed_color = jitter_hex(mut[2], seed_m, amplitude=6)
            expressed_marking = mut[3]
            coat_alleles[0] = mut[0]
            color_alleles[0] = expressed_color
            marking_alleles[0] = expressed_marking
            mutated = True

    # Two shimmer alleles express shimmer; high harmony also grants a small shimmer spark chance.
    shimmer_expressed = (shim_a and shim_b) or (((seed_m >> 30) % 100) < int(2 + round(8 * h)))
    shimmer_carrier = shimmer_expressed or shim_a or shim_b

    collar = collar_a if ((seed_m >> 20) % 2 == 0) else collar_b

    coat_rarity = next((c[5] for c in coat_pool if c[0] == expressed_coat), "common")
    pat_rarity = next((p[2] for p in pattern_pool if p[0] == expressed_pattern), "common")
    rarity = _highest_rarity(coat_rarity, pat_rarity, "mythic" if shimmer_expressed else ("rare" if mutated else "common"))

    return {
        "version": 2,
        "palette": expressed_coat,
        "pattern": expressed_pattern,
        "color": expressed_color,
        "marking": expressed_marking,
        "collar": collar,
        "rarity": rarity,
        "shimmer": shimmer_expressed,
        "genes": {
            "coat": coat_alleles,
            "pattern": pat_alleles,
            "color": color_alleles,
            "marking": marking_alleles,
            "shimmer": [shimmer_expressed, shimmer_carrier],
        },
    }


def coat_label(palette_id):
    return COAT_LABELS.get(palette_id, str(palette_id).replace("_", " ").title())


def validate_appearance(value):
    if not isinstance(value, dict):
        raise ValueError("Invalid appearance identity")
    version = value.get("version")
    if type(version) is not int:
        raise ValueError("Unsupported appearance version")
    if version == 1:
        if set(value) != {"version", "palette", "pattern"}:
            raise ValueError("Invalid appearance identity")
        for slot, pool in (("palette", PALETTES), ("pattern", PATTERNS)):
            if value[slot] not in ("classic", *(entry[0] for entry in pool)):
                raise ValueError(f"Unknown appearance {slot}: {value[slot]}")
        return
    if version != 2:
        raise ValueError("Unsupported appearance version")
    expected = {"version", "palette", "pattern", "color", "marking", "collar", "rarity", "shimmer", "genes"}
    if set(value) != expected:
        raise ValueError("Invalid appearance identity")
    if not isinstance(value["palette"], str) or not value["palette"]:
        raise ValueError("Invalid appearance palette")
    if value["pattern"] not in ALL_PATTERNS:
        raise ValueError(f"Unknown appearance pattern: {value['pattern']}")
    for color_key in ("color", "marking", "collar"):
        if not isinstance(value[color_key], str) or not HEX_RE.match(value[color_key]):
            raise ValueError(f"Invalid appearance {color_key}")
    if value["rarity"] not in RARITIES:
        raise ValueError(f"Unknown appearance rarity: {value['rarity']}")
    if not isinstance(value["shimmer"], bool):
        raise ValueError("Invalid shimmer flag")
    genes = value["genes"]
    if not isinstance(genes, dict) or set(genes) != {"coat", "pattern", "color", "marking", "shimmer"}:
        raise ValueError("Invalid appearance genes")
    for key in ("coat", "pattern", "color", "marking", "shimmer"):
        if not isinstance(genes[key], list) or len(genes[key]) != 2:
            raise ValueError(f"Invalid gene pair: {key}")
    if any(not isinstance(c, str) or not c for c in genes["coat"]):
        raise ValueError("Invalid coat gene")
    if any(p not in ALL_PATTERNS for p in genes["pattern"]):
        raise ValueError("Invalid pattern gene")
    if any(not isinstance(c, str) or not HEX_RE.match(c) for c in (*genes["color"], *genes["marking"])):
        raise ValueError("Invalid color gene")
    if any(not isinstance(s, bool) for s in genes["shimmer"]):
        raise ValueError("Invalid shimmer gene")
