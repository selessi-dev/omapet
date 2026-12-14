"""Small, stable JSON boundary for QML, CLI and future renderers."""
import html
from .appearance import ALL_PATTERNS, BREED_COATS, coat_label
from .model import SPECIES, TREATS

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
            views.append({"id": pet.id, "kind": "pet", "name": pet.name, "species": pet.species,
                          "sleeping": pet.sleeping})
        else:
            egg = member["egg"]
            views.append({"id": egg["id"], "kind": "egg", "species": egg["species"],
                          "hatched": egg["hatched_at"] is not None,
                          "hatch_at": egg["hatch_at"], "hatch_in": max(0, round(egg["hatch_at"] - now))})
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
        "total_patterns": len(ALL_PATTERNS) - 1,  # excludes legacy "classic"
    }


def snapshot(p, history, now, message=None, roster=None, codex=None):
    roster = roster_view(roster, now)
    codex_data = codex_view(codex)
    adoption_species = [{"id": key, "label": value["label"], "price": 10}
                         for key, value in SPECIES.items() if value.get("adoptable")]
    treats_catalog = [{"id": key, "label": value["label"]} for key, value in TREATS.items()]
    if isinstance(p, dict):
        hatched = p["hatched_at"] is not None
        return {"protocol": 1, "kind": "egg", "id": p["id"], "name": "Hatched egg" if hatched else "Egg",
                "species": p["species"], "hatched": hatched, "hatch_at": p["hatch_at"],
                "hatch_in": max(0, round(p["hatch_at"] - now)), "line": message or
                ("A little name will help them come home." if hatched else "Warmly waiting to hatch."),
                "history": [], "roster": roster, "adoption_species": adoption_species,
                "treats": treats_catalog, "codex": codex_data, "mood": "egg", "sleeping": False, "walk_until": 0}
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
        "age_days": round(max(0, now - p.born_at) / 86400, 2), "stage": p.stage, "personality": p.personality,
        "training": p.training, "trick": p.trick,
        "appearance": dict(p.appearance),
        "coat": coat_summary(p),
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
        "roster": roster, "adoption_species": adoption_species,
    }


def waybar(data):
    face = {"sleep": "·ᴗ· z", "hungry": "•﹏•", "happy": "ᵔᴗᵔ"}.get(data["mood"], "•ᴗ•")
    return {"text": face, "tooltip": html.escape(f'{data["name"]} — {data["line"]}'), "class": data["mood"], "alt": data["mood"]}
