"""Serializable domain state. Rendering and desktop APIs never enter this layer."""
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
import uuid

SPECIES = json.loads(Path(__file__).with_name("species.json").read_text())
PERSONALITIES = ("curious", "cozy", "bouncy")


def personality_for_id(pet_id):
    return PERSONALITIES[uuid.UUID(pet_id).int % len(PERSONALITIES)]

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
    sleeping: bool = False
    sleep_until: float = 0
    awake_until: float = 0
    next_attention: float = 0
    calls: dict = field(default_factory=dict)
    cooldowns: dict = field(default_factory=dict)
    reaction: str = "idle"
    reaction_until: float = 0
    last_notification: float = 0
    settings: dict = field(default_factory=lambda: {"notifications": True, "mode": "cozy"})

    def __post_init__(self):
        if self.personality not in PERSONALITIES:
            raise ValueError(f"Unknown personality: {self.personality}")

    @classmethod
    def create(cls, now, name="Biscuit", species="blob"):
        if species not in SPECIES:
            raise ValueError(f"Unknown species: {species}")
        if not name.strip() or len(name) > 40 or any(ord(c) < 32 for c in name):
            raise ValueError("Name must be 1–40 printable characters")
        pet_id = str(uuid.uuid4())
        return cls(pet_id, name.strip(), species, now, now, personality=personality_for_id(pet_id),
                   next_attention=now + 3 * 3600)

    def to_dict(self):
        return asdict(self)
