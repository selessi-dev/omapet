"""Species-independent cosmetic identity. Colors and pixel masks live in assets.

Version 1 draws palette and pattern independently from domain-separated UUID
hashes. Persist the selected IDs, never re-roll them when loading a save.
"""
from hashlib import sha256
from uuid import UUID

# (stable ID, integer weight, rarity). Each pool totals 100.
PALETTES = (("honey", 65, "common"), ("cocoa", 25, "uncommon"), ("silver", 10, "rare"))
PATTERNS = (("solid", 60, "common"), ("saddle", 30, "uncommon"), ("speckled", 10, "rare"))


def classic_appearance():
    """Missing fields in older saves retain their species' original colors."""
    return {"version": 1, "palette": "classic", "pattern": "classic"}


def weighted_pick(pool, ticket):
    if not 0 <= ticket < sum(weight for _, weight, _ in pool):
        raise ValueError("Appearance ticket outside pool")
    for identifier, weight, _ in pool:
        if ticket < weight:
            return identifier
        ticket -= weight


def appearance_for_id(pet_id):
    identity = UUID(pet_id).bytes
    result = {"version": 1}
    for slot, pool in (("palette", PALETTES), ("pattern", PATTERNS)):
        digest = sha256(b"omapet:appearance:v1:" + slot.encode() + identity).digest()
        result[slot] = weighted_pick(pool, int.from_bytes(digest, "big") % sum(w for _, w, _ in pool))
    return result


def validate_appearance(value):
    if not isinstance(value, dict) or set(value) != {"version", "palette", "pattern"}:
        raise ValueError("Invalid appearance identity")
    if type(value["version"]) is not int or value["version"] != 1:
        raise ValueError("Unsupported appearance version")
    for slot, pool in (("palette", PALETTES), ("pattern", PATTERNS)):
        if value[slot] not in ("classic", *(entry[0] for entry in pool)):
            raise ValueError(f"Unknown appearance {slot}: {value[slot]}")
