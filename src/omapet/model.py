"""Serializable domain state. Rendering and desktop APIs never enter this layer."""
from datetime import date
from dataclasses import asdict, dataclass, field
from hashlib import sha256
import json
import math
from pathlib import Path
import uuid
from .appearance import appearance_for_id, classic_appearance, validate_appearance

SPECIES = json.loads(Path(__file__).with_name("species.json").read_text())
PERSONALITIES = ("curious", "cozy", "bouncy")
SIGNATURE_TRICKS = {"curious": "inspect", "cozy": "snuggle", "bouncy": "spin"}
ROOM_STYLES = ("sunny", "cozy", "night")
KEEPSAKES = ("sprig", "teapot", "lamp")
TOYS = {
    "ball": {"label": "Ball", "price": 0},
    "rope": {"label": "Rope", "price": 2},
    "bell": {"label": "Bell", "price": 3},
    "feather": {"label": "Feather Wand", "price": 2},
    "squeaky": {"label": "Squeaky Plush", "price": 3},
    "yarn": {"label": "Yarn Ball", "price": 4},
}
# Former room-decor items, converted to toys when an old save loads.
LEGACY_FURNITURE_TO_TOY = {"cushion": "squeaky", "shelf": "feather", "stool": "yarn"}
TREATS = {
    "biscuit": {"label": "Peanut Biscuit"},
    "salmon": {"label": "Salmon Bite"},
    "bone": {"label": "Honey Bone"},
    "berry": {"label": "Sweet Berry"},
    "cheese": {"label": "Cheddar Cube"},
    "catnip": {"label": "Minty Leaf"},
}
DAILY_BUTTON_LIMIT = 3
MAX_HOUSE_SIZE = 4
HOUSES = {
    "cottage": {"label": "Sunny Cottage", "theme": "cottage", "price": 0},
    "cabin":   {"label": "Pine Cabin",    "theme": "cabin",   "price": 8},
    "garden":  {"label": "Sunlit Garden", "theme": "garden",  "price": 10},
    "loft":    {"label": "Starlight Loft","theme": "loft",    "price": 12},
}


def personality_for_id(pet_id):
    return PERSONALITIES[uuid.UUID(pet_id).int % len(PERSONALITIES)]


def preferences_for_id(pet_id, species="dog"):
    identity = uuid.UUID(pet_id).bytes
    treat_pool = ("salmon", "catnip", "cheese", "biscuit") if species == "cat" else ("biscuit", "bone", "cheese", "berry", "salmon")
    toy_pool = tuple(TOYS)
    treat_digest = int.from_bytes(sha256(b"omapet:pref:v1:treat:" + identity).digest(), "big")
    toy_digest = int.from_bytes(sha256(b"omapet:pref:v1:toy:" + identity).digest(), "big")
    return {
        "version": 1,
        "favorite_treat": treat_pool[treat_digest % len(treat_pool)],
        "favorite_toy": toy_pool[toy_digest % len(toy_pool)],
        "treat_known": False,
        "toy_known": False,
    }


def normalize_preferences(value, pet_id, species="dog"):
    if not value:
        return preferences_for_id(pet_id, species)
    if not isinstance(value, dict) or set(value) != {"version", "favorite_treat", "favorite_toy", "treat_known", "toy_known"}:
        raise ValueError("Invalid pet preferences")
    if type(value["version"]) is not int or value["version"] != 1:
        raise ValueError("Unsupported preferences version")
    if value["favorite_treat"] not in TREATS:
        raise ValueError(f"Unknown favorite treat: {value['favorite_treat']}")
    if value["favorite_toy"] not in TOYS:
        raise ValueError(f"Unknown favorite toy: {value['favorite_toy']}")
    if not isinstance(value["treat_known"], bool) or not isinstance(value["toy_known"], bool):
        raise ValueError("Preference discovery flags must be boolean")
    return dict(value)


def default_room():
    return {"version": 3, "style": "sunny", "keepsake": "none", "furniture": [], "placed": []}


def room_for_id(pet_id):
    return {"version": 3, "style": "sunny", "keepsake": KEEPSAKES[uuid.UUID(pet_id).int % len(KEEPSAKES)],
            "furniture": [], "placed": []}


def normalize_room(value):
    if not isinstance(value, dict):
        raise ValueError("Invalid room identity")
    if type(value.get("version")) is int and value["version"] == 1 and set(value) == {"version", "style"} and value["style"] in ROOM_STYLES:
        value = {"version": 2, "style": value["style"], "keepsake": "none"}
    if type(value.get("version")) is int and value["version"] == 2 and set(value) == {"version", "style", "keepsake"}:
        if value["style"] not in ROOM_STYLES:
            raise ValueError(f"Unknown room style: {value['style']}")
        if value["keepsake"] not in ("none", *KEEPSAKES):
            raise ValueError(f"Unknown hearth keepsake: {value['keepsake']}")
        value = {"version": 3, "style": value["style"], "keepsake": value["keepsake"], "furniture": [], "placed": []}
    if set(value) != {"version", "style", "keepsake", "furniture", "placed"}:
        raise ValueError("Invalid room identity")
    if type(value["version"]) is not int or value["version"] != 3:
        raise ValueError("Unsupported room version")
    if value["style"] not in ROOM_STYLES:
        raise ValueError(f"Unknown room style: {value['style']}")
    if value["keepsake"] not in ("none", *KEEPSAKES):
        raise ValueError(f"Unknown hearth keepsake: {value['keepsake']}")
    if not isinstance(value["furniture"], list) or not isinstance(value["placed"], list):
        raise ValueError("Room furniture must be a list")
    # Decor was retired in favour of toys; Pet.__post_init__ converts any
    # legacy ids into owned toys before this runs, so both lists end up empty.
    return {"version": 3, "style": value["style"], "keepsake": value["keepsake"],
            "furniture": [], "placed": []}


def default_inventory():
    return {"version": 1, "buttons": 0, "items": ["ball"], "selected": "ball", "last_button_day": "", "daily_buttons": 0}


def normalize_inventory(value):
    if not isinstance(value, dict):
        raise ValueError("Invalid inventory")
    base_keys = {"version", "buttons", "items", "selected", "last_button_day"}
    keys = set(value)
    if keys != base_keys and keys != (base_keys | {"daily_buttons"}):
        raise ValueError("Invalid inventory")
    if type(value["version"]) is not int or value["version"] != 1:
        raise ValueError("Unsupported inventory version")
    if type(value["buttons"]) is not int or not 0 <= value["buttons"] <= 99:
        raise ValueError("Inventory buttons must be between 0 and 99")
    if not isinstance(value["items"], list) or not value["items"] or len(value["items"]) != len(set(value["items"])):
        raise ValueError("Inventory items must be unique")
    if "ball" not in value["items"] or any(item not in TOYS for item in value["items"]):
        raise ValueError("Unknown inventory item")
    if value["selected"] not in value["items"]:
        raise ValueError("Selected inventory item is not owned")
    if not isinstance(value["last_button_day"], str):
        raise ValueError("Invalid button reward day")
    if value["last_button_day"]:
        try:
            date.fromisoformat(value["last_button_day"])
        except ValueError as exc:
            raise ValueError("Invalid button reward day") from exc
    if "daily_buttons" in value:
        daily_buttons = value["daily_buttons"]
        if type(daily_buttons) is not int or not 0 <= daily_buttons <= DAILY_BUTTON_LIMIT:
            raise ValueError("Invalid daily button count")
    else:
        daily_buttons = 1 if value["last_button_day"] else 0
    return {"version": 1, "buttons": value["buttons"], "items": list(value["items"]),
            "selected": value["selected"], "last_button_day": value["last_button_day"],
            "daily_buttons": daily_buttons}


def default_lineage(house_id="cottage"):
    return {"generation": 1, "parents": [], "birth_house": house_id}


def normalize_lineage(value, fallback_house="cottage"):
    if not value:
        return default_lineage(fallback_house)
    if not isinstance(value, dict):
        raise ValueError("Invalid pet lineage")
    gen = value.get("generation", 1)
    if type(gen) is not int or gen < 1:
        raise ValueError("Lineage generation must be >= 1")
    parents = value.get("parents", [])
    if not isinstance(parents, list) or len(parents) > 2:
        raise ValueError("Lineage parents must be a list of at most 2 entries")
    clean_parents = []
    for entry in parents:
        if not isinstance(entry, dict) or not isinstance(entry.get("id"), str) or not isinstance(entry.get("name"), str):
            raise ValueError("Invalid parent lineage entry")
        clean_parents.append({"id": entry["id"], "name": entry["name"]})
    birth_house = value.get("birth_house", fallback_house)
    if birth_house not in HOUSES:
        birth_house = fallback_house
    return {"generation": gen, "parents": clean_parents, "birth_house": birth_house}


def normalize_pair_bonds(value):
    if not value:
        return {}
    if not isinstance(value, dict):
        raise ValueError("Invalid pair bonds")
    result = {}
    for other_id, score in value.items():
        if not isinstance(other_id, str) or isinstance(score, bool) or not isinstance(score, (int, float)) or not math.isfinite(score):
            raise ValueError("Invalid pair bond entry")
        result[other_id] = max(0.0, min(100.0, float(score)))
    return result


@dataclass
class Pet:
    id: str
    name: str
    species: str
    born_at: float
    updated_at: float
    hunger: float = 20
    happiness: float = 75
    energy: float = 85
    cleanliness: float = 90
    health: float = 100
    affection: float = 15
    stage: str = "baby"
    personality: str = "curious"
    training: int = 0
    trick: str = ""
    sleeping: bool = False
    sleep_until: float = 0
    awake_until: float = 0
    next_attention: float = 0
    calls: dict = field(default_factory=dict)
    cooldowns: dict = field(default_factory=dict)
    reaction: str = "idle"
    reaction_until: float = 0
    walk_until: float = 0
    last_notification: float = 0
    settings: dict = field(default_factory=lambda: {"notifications": True, "mode": "cozy", "roaming": False, "roam_family": False})
    appearance: dict = field(default_factory=classic_appearance)
    room: dict = field(default_factory=default_room)
    inventory: dict = field(default_factory=default_inventory)
    preferences: dict = field(default_factory=dict)
    house_id: str = "cottage"
    lineage: dict = field(default_factory=dict)
    pair_bonds: dict = field(default_factory=dict)
    breed_cooldown_until: float = 0

    def __post_init__(self):
        def _finite_nonneg(value, field):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise ValueError(f"Invalid {field}: {value!r}")
            return value
        if not isinstance(self.id, str) or not self.id:
            raise ValueError("Invalid pet id")
        if not isinstance(self.name, str) or not self.name.strip() or len(self.name.strip()) > 40 or any(ord(c) < 32 for c in self.name):
            raise ValueError("Name must be 1–40 printable characters")
        if self.species not in SPECIES:
            raise ValueError(f"Unknown species: {self.species}")
        for field in ("born_at", "updated_at", "sleep_until", "awake_until", "next_attention", "reaction_until", "last_notification", "breed_cooldown_until", "walk_until"):
            _finite_nonneg(getattr(self, field), field)
        for field in ("hunger", "happiness", "energy", "cleanliness", "health", "affection"):
            value = _finite_nonneg(getattr(self, field), field)
            if value > 100:
                raise ValueError(f"Invalid {field}: {value!r}")
        valid_stages = {stage for _, stage in SPECIES[self.species]["stages"]}
        if self.stage not in valid_stages:
            raise ValueError(f"Unknown stage: {self.stage}")
        if not isinstance(self.sleeping, bool) or not isinstance(self.reaction, str):
            raise ValueError("Invalid pet state")
        for field in ("calls", "cooldowns"):
            value = getattr(self, field)
            if not isinstance(value, dict) or any(not isinstance(k, str) for k in value):
                raise ValueError(f"Invalid {field}")
            if field == "cooldowns" and any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in value.values()):
                raise ValueError("Invalid cooldowns")
            if field == "calls" and any(not isinstance(v, dict) or isinstance(v.get("opened_at"), bool) or not isinstance(v.get("opened_at"), (int, float)) or not math.isfinite(v.get("opened_at", float("nan"))) or isinstance(v.get("deadline"), bool) or not isinstance(v.get("deadline"), (int, float)) or not math.isfinite(v.get("deadline", float("nan"))) for v in value.values()):
                raise ValueError("Invalid call entry")
        validate_appearance(self.appearance)
        # Migrate retired decor: each owned legacy item becomes its toy
        # equivalent in the basket (once), then room furniture is cleared.
        if isinstance(self.room, dict) and isinstance(self.room.get("furniture"), list):
            legacy_toys = [LEGACY_FURNITURE_TO_TOY[i] for i in self.room["furniture"] if i in LEGACY_FURNITURE_TO_TOY]
            if legacy_toys:
                if isinstance(self.inventory, dict) and isinstance(self.inventory.get("items"), list):
                    for toy in legacy_toys:
                        if toy not in self.inventory["items"]:
                            self.inventory["items"].append(toy)
                self.room = {**self.room, "furniture": [], "placed": []}
        self.room = normalize_room(self.room)
        self.inventory = normalize_inventory(self.inventory)
        self.preferences = normalize_preferences(self.preferences, self.id, self.species)
        if self.personality not in PERSONALITIES:
            raise ValueError(f"Unknown personality: {self.personality}")
        if not isinstance(self.training, int) or not 0 <= self.training <= 3:
            raise ValueError("Training progress must be between 0 and 3")
        if self.trick not in ("", SIGNATURE_TRICKS[self.personality]):
            raise ValueError(f"Unknown trick: {self.trick}")
        if (self.training == 3) != bool(self.trick):
            raise ValueError("Completed training must have its signature trick")
        if not isinstance(self.settings, dict):
            raise ValueError("Invalid pet settings")
        self.settings = dict(self.settings)
        self.settings.setdefault("notifications", True)
        self.settings.setdefault("mode", "cozy")
        self.settings.setdefault("roaming", False)
        self.settings.setdefault("roam_family", False)
        if not isinstance(self.settings["roaming"], bool) or not isinstance(self.settings["roam_family"], bool):
            raise ValueError("Roaming setting must be boolean")
        if not isinstance(self.settings["notifications"], bool):
            raise ValueError("Notifications setting must be boolean")
        if self.settings["mode"] not in ("cozy",):
            raise ValueError(f"Unknown mode: {self.settings['mode']!r}")
        if set(self.settings) != {"notifications", "mode", "roaming", "roam_family"}:
            raise ValueError("Invalid pet settings keys")
        if not isinstance(self.house_id, str) or self.house_id not in HOUSES:
            raise ValueError(f"Unknown house: {self.house_id}")
        self.lineage = normalize_lineage(self.lineage, self.house_id)
        self.pair_bonds = normalize_pair_bonds(self.pair_bonds)
        if isinstance(self.breed_cooldown_until, bool) or not isinstance(self.breed_cooldown_until, (int, float)) or self.breed_cooldown_until < 0:
            raise ValueError("Invalid breeding cooldown")
        if isinstance(self.walk_until, bool) or not isinstance(self.walk_until, (int, float)) or self.walk_until < 0:
            raise ValueError("Invalid visual walk deadline")

    @classmethod
    def create(cls, now, name="Biscuit", species="dog", house_id="cottage", appearance=None, lineage=None, pet_id=None):
        if isinstance(now, bool) or not isinstance(now, (int, float)) or not math.isfinite(now) or now < 0:
            raise ValueError("Invalid timestamp")
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
        if species not in SPECIES:
            raise ValueError(f"Unknown species: {species}")
        if house_id not in HOUSES:
            raise ValueError(f"Unknown house: {house_id}")
        if not name.strip() or len(name) > 40 or any(ord(c) < 32 for c in name):
            raise ValueError("Name must be 1–40 printable characters")
        pet_id = pet_id or str(uuid.uuid4())
        return cls(pet_id, name.strip(), species, now, now, personality=personality_for_id(pet_id),
                   next_attention=now + 3 * 3600,
                   appearance=appearance if appearance is not None else appearance_for_id(pet_id, species),
                   room=room_for_id(pet_id), preferences=preferences_for_id(pet_id, species),
                   house_id=house_id,
                   lineage=lineage if lineage is not None else default_lineage(house_id))

    def to_dict(self):
        return asdict(self)
