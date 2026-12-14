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

IDLE_LINES = {
    "curious": ("Investigating a suspicious pixel.", "Nosing around the hearth for something new.", "Watching the door, hoping for a visitor.", "Testing out a new sound I heard today."),
    "cozy": ("Keeping you company from a cozy corner.", "Saving a warm little spot beside the hearth.", "Watching your hands work from a safe distance.", "Purring softly while I rest near you."),
    "bouncy": ("Ready to bounce into the next little adventure.", "Tail up, waiting for something fun to happen.", "Checking if anything shiny appeared.", "Practicing my trick for your attention."),
}


def status_for(p, now):
    """Return presentation copy from existing state without changing simulation."""
    if p.sleeping:
        if p.energy < 35:
            return "sleep", "Tucked in early, gathering a little strength."
        if p.energy >= 75:
            return "sleep", "Napping peacefully, one ear still listening."
        return "sleep", "Curled up, dreaming of crumbs."
    if "health" in p.calls or p.health <= 50:
        missed = p.calls.get("health", {}).get("missed")
        return "sick", "Still moving slowly. A little medicine would help." if missed else "Keeping close and moving slowly. Some medicine would help."
    if "hunger" in p.calls or p.hunger >= 65:
        missed = p.calls.get("hunger", {}).get("missed")
        return "hungry", "Still thinking about dinner. The bowl would help." if missed else "Nosing the empty bowl. A meal would be lovely."
    if "cleanliness" in p.calls or p.cleanliness <= 30:
        missed = p.calls.get("cleanliness", {}).get("missed")
        return "dirty", "Still a little grubby. A wash would feel nice." if missed else "A little muddy after exploring. A wash would feel nice."
    if "attention" in p.calls:
        call = p.calls["attention"]
        if call.get("missed"):
            return "attention", "Still waiting by the toy basket for company!"
        remaining = max(0, int(call.get("deadline", now) - now))
        if 0 < remaining < 360:
            minutes = max(1, (remaining + 59) // 60)
            unit = "minute" if minutes == 1 else "minutes"
            return "attention", f"Just {minutes} {unit} until I drift off..."
        return "attention", "Waiting by the toy basket for a little company."
    if p.happiness < 35:
        return "sad", "Watching the window and hoping for company."
    if p.energy < 25:
        return "sleepy", "Trying very hard to keep those eyes open."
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
        "room": dict(p.room),
        "inventory": {"buttons": p.inventory["buttons"], "items": list(p.inventory["items"]),
                      "selected": p.inventory["selected"]},
        "mood": mood, "line": message or line, "sleeping": p.sleeping,
        "walk_until": p.walk_until,
        "needs": {k: round(getattr(p, k), 1) for k in ("hunger", "happiness", "energy", "cleanliness", "health", "affection")},
        "calls": list(p.calls),
        "missed_calls": [need for need, call in p.calls.items() if call.get("missed")],
        "history": history, "settings": p.settings,
        "roster": roster, "adoption_species": adoption_species,
    }


def waybar(data):
    face = {"sleep": "·ᴗ· z", "hungry": "•﹏•", "sick": "×﹏×", "happy": "ᵔᴗᵔ"}.get(data["mood"], "•ᴗ•")
    return {"text": face, "tooltip": html.escape(f'{data["name"]} — {data["line"]}'), "class": data["mood"], "alt": data["mood"]}
