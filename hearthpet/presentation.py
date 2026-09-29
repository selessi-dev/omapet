"""Small, stable JSON boundary for QML, CLI and future renderers."""
import html
from .model import SPECIES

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


def snapshot(p, history, now, message=None, roster=None):
    roster = roster_view(roster, now)
    adoption_species = [{"id": key, "label": value["label"], "price": 10}
                         for key, value in SPECIES.items() if value.get("adoptable")]
    if isinstance(p, dict):
        hatched = p["hatched_at"] is not None
        return {"protocol": 1, "kind": "egg", "id": p["id"], "name": "Hatched egg" if hatched else "Egg",
                "species": p["species"], "hatched": hatched, "hatch_at": p["hatch_at"],
                "hatch_in": max(0, round(p["hatch_at"] - now)), "line": message or
                ("A little name will help them come home." if hatched else "Warmly waiting to hatch."),
                "history": [], "roster": roster, "adoption_species": adoption_species,
                "mood": "egg", "sleeping": False, "walk_until": 0}
    if p.sleeping:
        mood, line = "sleep", "Curled up, dreaming of crumbs."
    elif p.health <= 50:
        mood, line = "sick", "Feeling a little wobbly. Some care would help."
    elif now < p.reaction_until:
        mood = p.reaction
        if p.reaction == "trick" and p.trick:
            line = TRICK_LINES[p.trick]
        elif p.reaction == "walk":
            line = WALK_LINES[p.personality]
        else:
            line = REACTION_LINES[p.personality]
    elif p.hunger >= 65:
        mood, line = "hungry", "A tiny tummy rumble."
    elif p.cleanliness <= 30:
        mood, line = "dirty", "Somehow covered in desktop dust."
    elif "attention" in p.calls and not p.calls["attention"]["missed"]:
        mood, line = "attention", "An imaginary ball lands beside your keyboard."
    elif p.happiness < 35:
        mood, line = "sad", "Could use a little company."
    elif p.energy < 25:
        mood, line = "sleepy", "Trying very hard to keep those eyes open."
    else:
        mood = "idle"
        line = ["Investigating a suspicious pixel.", "Keeping you company.", "Carefully collecting imaginary crumbs.",
                "Watching the cursor from a safe distance."][int(now // 180) % 4]
    return {
        "protocol": 1, "kind": "pet", "id": p.id, "name": p.name, "species": p.species,
        "age_days": round(max(0, now - p.born_at) / 86400, 2), "stage": p.stage, "personality": p.personality,
        "training": p.training, "trick": p.trick,
        "appearance": dict(p.appearance),
        "room": dict(p.room),
        "inventory": {"buttons": p.inventory["buttons"], "items": list(p.inventory["items"]),
                      "selected": p.inventory["selected"]},
        "mood": mood, "line": message or line, "sleeping": p.sleeping,
        "walk_until": p.walk_until,
        "needs": {k: round(getattr(p, k), 1) for k in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")},
        "calls": list(p.calls), "history": history, "settings": p.settings,
        "roster": roster, "adoption_species": adoption_species,
    }


def waybar(data):
    face = {"sleep": "·ᴗ· z", "hungry": "•﹏•", "sick": "×﹏×", "happy": "ᵔᴗᵔ"}.get(data["mood"], "•ᴗ•")
    return {"text": face, "tooltip": html.escape(f'{data["name"]} — {data["line"]}'), "class": data["mood"], "alt": data["mood"]}
