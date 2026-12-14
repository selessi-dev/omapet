"""Small, stable JSON boundary for QML, CLI and future renderers."""
import html
from .appearance import ALL_PATTERNS, BREED_COATS, coat_label
from .model import HOUSES, MAX_HOUSE_SIZE, SPECIES, TREATS

REACTION_LINES = {
    "curious": "That was fascinating. What is next?",
    "cozy": "That was lovely. Staying close for a moment.",
    "bouncy": "Again! Again! That was the best.",
}

TRICK_LINES = {
    "inspect": "A very serious inspection is underway.",
    "snuggle": "A practiced snuggle, warm and proud.",
    "spin": "A tiny spin lands with perfect enthusiasm.",
}

WALK_LINES = {
    "curious": "Following every interesting scent together.",
    "cozy": "A quiet loop, staying close together.",
    "bouncy": "Trotting along with an eager little bounce.",
}

IDLE_LINES = {
    "curious": (
        "Investigating a suspicious pixel.",
        "Nosing around the room for something new.",
        "Watching the window, hoping for a visitor.",
        "Listening closely to a new sound today.",
    ),
    "cozy": (
        "Keeping you company from a cozy corner.",
        "Saving a warm little spot beside you.",
        "Watching your work from a peaceful perch.",
        "Resting softly nearby while you focus.",
    ),
    "bouncy": (
        "Ready to bounce into the next little adventure.",
        "Tail up, waiting for something fun to happen.",
        "Checking if anything shiny appeared.",
        "Practicing a tiny trick just for you.",
    ),
}


def bond_tier(affection):
    if affection >= 75:
        return "Heart companion"
    if affection >= 50:
        return "Best buddy"
    if affection >= 25:
        return "Cozy pal"
    return "Getting acquainted"


def status_for(p, now):
    """Return cozy presentation copy from existing state without changing simulation."""
    if p.sleeping:
        if p.energy < 35:
            return "sleep", "Tucked in early, gathering a little strength."
        if p.energy >= 75:
            return "sleep", "Napping peacefully, one ear still listening."
        return "sleep", "Curled up, dreaming of treats."
    if "hunger" in p.calls or p.hunger >= 65:
        return "hungry", "Nosing the bowl—a tasty bite would be lovely."
    if "cleanliness" in p.calls or p.cleanliness <= 35:
        return "dirty", "A little ruffled—a cozy brush would feel nice."
    if "attention" in p.calls:
        return "attention", "Wiggling by the toy basket, ready to hang out!"
    if p.energy < 25:
        return "sleepy", "Yawning softly—ready for a cozy nap soon."
    return "idle", IDLE_LINES[p.personality][int(now // 180) % len(IDLE_LINES[p.personality])]


def roster_view(roster, now):
    views = []
    for member in roster or []:
        if member["kind"] == "pet":
            pet = member["pet"]
            mood, _ = status_for(pet, now)
            views.append({
                "id": pet.id, "kind": "pet", "name": pet.name, "species": pet.species,
                "house_id": pet.house_id, "sleeping": pet.sleeping, "mood": mood,
                "appearance": dict(pet.appearance), "trick": pet.trick,
                "toy": pet.inventory["selected"],
            })
        else:
            egg = member["egg"]
            views.append({
                "id": egg["id"], "kind": "egg", "species": egg["species"],
                "house_id": egg.get("house_id", "cottage"),
                "hatched": egg["hatched_at"] is not None,
                "hatch_at": egg["hatch_at"], "hatch_in": max(0, round(egg["hatch_at"] - now)),
            })
    return views


def coat_summary(pet):
    app = pet.appearance
    genes = app.get("genes") or {}
    carrier_coat = ""
    carrier_pat = ""
    if "coat" in genes and len(genes["coat"]) == 2 and genes["coat"][1] != app.get("palette"):
        carrier_coat = coat_label(genes["coat"][1])
    if "pattern" in genes and len(genes["pattern"]) == 2 and genes["pattern"][1] != app.get("pattern"):
        carrier_pat = genes["pattern"][1]
    return {
        "label": coat_label(app.get("palette", "classic")),
        "pattern": app.get("pattern", "classic"),
        "rarity": app.get("rarity", "common"),
        "shimmer": bool(app.get("shimmer", False)),
        "carrier_coat": carrier_coat,
        "carrier_pattern": carrier_pat,
    }


def codex_view(codex):
    codex = codex or {"species": [], "coats": [], "patterns": [], "rarities": []}
    adoptable = [k for k, v in SPECIES.items() if v.get("adoptable")]
    total_coats = sum(len(BREED_COATS.get(sp, ())) for sp in adoptable)
    return {
        "species": list(codex.get("species", [])),
        "coats": list(codex.get("coats", [])),
        "patterns": list(codex.get("patterns", [])),
        "rarities": list(codex.get("rarities", [])),
        "total_species": len(adoptable),
        "total_coats": total_coats,
        "total_patterns": len(ALL_PATTERNS) - 1,
    }


def houses_view(houses_state, roster_views, fallback_house="cottage"):
    state = houses_state or {"selected": fallback_house, "unlocked": ["cottage"], "total_buttons": 0}
    unlocked = set(state.get("unlocked", ["cottage"]))
    selected_id = state.get("selected", fallback_house)
    counts = {hid: 0 for hid in HOUSES}
    for m in roster_views:
        hid = m.get("house_id", "cottage")
        if hid in counts:
            counts[hid] += 1
    catalog = []
    active = None
    for hid, info in HOUSES.items():
        entry = {
            "id": hid,
            "label": info["label"],
            "theme": info["theme"],
            "price": info["price"],
            "unlocked": hid in unlocked,
            "member_count": counts[hid],
            "capacity": MAX_HOUSE_SIZE,
        }
        catalog.append(entry)
        if hid == selected_id:
            active = entry
    if active is None:
        active = catalog[0]
    house_roster = [m for m in roster_views if m.get("house_id", "cottage") == active["id"]]
    return active, catalog, house_roster, state.get("total_buttons", 0)


def lineage_view(pet, roster):
    pets_only = [m["pet"] for m in (roster or []) if m.get("kind") == "pet"]
    my_parent_ids = {p["id"] for p in pet.lineage.get("parents", [])}
    children = [
        {"id": other.id, "name": other.name}
        for other in pets_only
        if any(parent["id"] == pet.id for parent in other.lineage.get("parents", []))
    ]
    siblings = [
        {"id": other.id, "name": other.name}
        for other in pets_only
        if other.id != pet.id and my_parent_ids and ({p["id"] for p in other.lineage.get("parents", [])} == my_parent_ids)
    ]
    birth_id = pet.lineage.get("birth_house", pet.house_id)
    return {
        "generation": pet.lineage.get("generation", 1),
        "parents": list(pet.lineage.get("parents", [])),
        "children": children,
        "siblings": siblings,
        "birth_house": HOUSES.get(birth_id, HOUSES["cottage"])["label"],
    }


def snapshot(p, history, now, message=None, roster=None, codex=None, houses_state=None):
    all_roster = roster_view(roster, now)
    fallback_house = (p.house_id if hasattr(p, "house_id") else (p.get("house_id", "cottage") if isinstance(p, dict) else "cottage"))
    active_house, houses_catalog, house_roster, total_buttons = houses_view(houses_state, all_roster, fallback_house)
    breeding = (houses_state or {}).get("breeding") or {
        "eligible": False, "ready": False, "harmony": 0, "pair": [], "species": "",
        "factors": [], "reason": "Share a house with two pets of the same breed to build Harmony.",
    }
    codex_data = codex_view(codex)
    adoption_species = [{"id": key, "label": value["label"], "price": 10}
                         for key, value in SPECIES.items() if value.get("adoptable")]
    treats_catalog = [{"id": key, "label": value["label"]} for key, value in TREATS.items()]

    if p is None:
        if (houses_state or {}).get("onboarding"):
            return {
                "protocol": 1, "kind": "onboarding", "id": "onboarding",
                "name": "Welcome to Omapet", "species": "dog",
                "house_id": active_house["id"], "house": active_house, "houses": houses_catalog,
                "house_roster": [], "roster": [], "total_buttons": 0,
                "line": message or "Pick your first companion and give them a cozy name!",
                "history": [], "adoption_species": adoption_species, "treats": treats_catalog,
                "codex": codex_data, "mood": "happy", "sleeping": False, "walk_until": 0,
                "room": {"version": 3, "style": "sunny", "keepsake": "teapot", "furniture": [], "placed": []},
                "inventory": {"buttons": 0, "items": ["ball"], "selected": "ball"},
                "settings": {"notifications": True, "mode": "cozy", "roaming": False, "roam_family": False},
            }
        return {
            "protocol": 1, "kind": "empty_house", "id": active_house["id"],
            "name": active_house["label"], "species": "dog",
            "house_id": active_house["id"], "house": active_house, "houses": houses_catalog,
            "house_roster": house_roster, "roster": all_roster, "total_buttons": total_buttons,
            "line": message or f"{active_house['label']} is cozy and ready for its first friend.",
            "history": [], "adoption_species": adoption_species, "treats": treats_catalog,
            "codex": codex_data, "mood": "idle", "sleeping": False, "walk_until": 0,
            "room": {"version": 3, "style": "sunny", "keepsake": "none", "furniture": [], "placed": []},
            "inventory": {"buttons": total_buttons, "items": ["ball"], "selected": "ball"},
            "settings": {"notifications": True, "mode": "cozy", "roaming": False, "roam_family": False},
        }

    if isinstance(p, dict):
        hatched = p["hatched_at"] is not None
        return {
            "protocol": 1, "kind": "egg", "id": p["id"], "name": "Hatched egg" if hatched else "Egg",
            "species": p["species"], "hatched": hatched, "hatch_at": p["hatch_at"],
            "hatch_in": max(0, round(p["hatch_at"] - now)), "line": message or
            ("A little name will help them come home." if hatched else "Warmly waiting to hatch."),
            "house_id": active_house["id"], "house": active_house, "houses": houses_catalog,
            "house_roster": house_roster, "roster": all_roster, "total_buttons": total_buttons,
            "history": [], "adoption_species": adoption_species,
            "treats": treats_catalog, "codex": codex_data, "mood": "egg", "sleeping": False, "walk_until": 0,
        }

    if now < p.reaction_until and not p.sleeping:
        mood = p.reaction
        if p.reaction == "trick" and p.trick:
            line = TRICK_LINES[p.trick]
        elif p.reaction == "walk":
            line = WALK_LINES[p.personality]
        else:
            line = REACTION_LINES[p.personality]
    else:
        mood, line = status_for(p, now)

    return {
        "protocol": 1, "kind": "pet", "id": p.id, "name": p.name, "species": p.species,
        "house_id": p.house_id, "house": active_house, "houses": houses_catalog,
        "house_roster": house_roster, "total_buttons": max(total_buttons, p.inventory["buttons"]),
        "age_days": round(max(0, now - p.born_at) / 86400, 2), "stage": p.stage, "personality": p.personality,
        "training": p.training, "trick": p.trick,
        "appearance": dict(p.appearance),
        "coat": coat_summary(p),
        "lineage": lineage_view(p, roster),
        "breeding": breeding,
        "codex": codex_data,
        "room": dict(p.room),
        "inventory": {"buttons": p.inventory["buttons"], "items": list(p.inventory["items"]),
                      "selected": p.inventory["selected"]},
        "bond": {"value": round(p.affection, 1), "tier": bond_tier(p.affection)},
        "preferences": {
            "favorite_treat": p.preferences["favorite_treat"] if p.preferences["treat_known"] else "",
            "favorite_toy": p.preferences["favorite_toy"] if p.preferences["toy_known"] else "",
            "treat_known": p.preferences["treat_known"],
            "toy_known": p.preferences["toy_known"],
        },
        "treats": treats_catalog,
        "mood": mood, "line": message or line, "sleeping": p.sleeping,
        "walk_until": p.walk_until,
        "needs": {k: round(getattr(p, k), 1) for k in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")},
        "calls": list(p.calls),
        "missed_calls": [],
        "history": history, "settings": p.settings,
        "roster": all_roster, "adoption_species": adoption_species,
    }


def waybar(data):
    face = {"sleep": "·ᴗ· z", "hungry": "•﹏•", "happy": "ᵔᴗᵔ"}.get(data["mood"], "•ᴗ•")
    return {"text": face, "tooltip": html.escape(f'{data["name"]} — {data["line"]}'), "class": data["mood"], "alt": data["mood"]}
